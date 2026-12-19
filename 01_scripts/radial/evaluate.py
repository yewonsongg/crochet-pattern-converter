"""Fixed commission protocol. Small evaluation only, not a production data loader."""
from collections import Counter, defaultdict
import json
from math import atan2, degrees
from pathlib import Path
import sys

import cv2
import numpy as np
from PIL import Image, ImageDraw

from .core import require
from .export import diagnostic, digest, encode, export
from .program import FAMILIES, Options


def analyze(root):
    hist = defaultdict(Counter)
    seen = defaultdict(set)
    accepted = []
    for line in (root / "manifest.jsonl").read_text().splitlines():
        row = json.loads(line)
        f = row["family"]
        hist["attempts"][f] += 1
        if row["failure"]:
            hist["rejects"][f + "/" + row["failure"]] += 1
            continue
        accepted.append(row)
        name, split = row["scene"], row["split"]
        png = (root / "images" / split / (name + ".png")).read_bytes()
        labels = (root / "labels" / split / (name + ".txt")).read_bytes()
        require(digest(png) == row["image"] and digest(labels) == row["annotation"], "digest")
        image = cv2.imdecode(np.frombuffer(png, np.uint8), 0)
        require(image.shape == (1280, 1280), "dimensions")
        lines = labels.splitlines()
        require(len(lines) == sum(row["classes"].values()), "count")
        coords = np.array([line.split() for line in lines], float)
        require(coords.shape[1] == 9 and np.isfinite(coords).all() and
                np.all((coords[:, 0] >= 0) & (coords[:, 0] <= 15)) and
                coords[:, 1:].min() >= 0 and coords[:, 1:].max() <= 1, "label")
        boxes = coords[:, 1:].reshape(-1, 4, 2).astype(np.float32)
        require(all(cv2.contourArea(box) > 0 for box in boxes), "area")
        for key in ("seed", "scene", "image"):
            require(row[key] not in seen[key], key)
            seen[key].add(row[key])
        hist["ink_percent"][round(float((image < 175).mean()) * 100, 1)] += 1
        hist["accepted"][f] += 1
        hist["classes"].update(row["classes"])
        hist["retries"][row["retry"]] += 1
        hist["objects"][len(lines)] += 1
        hist["sectors"][row["program"]["sectors"]] += 1
        rounds = row["program"]["rounds"]
        hist["rounds"][len(rounds)] += 1
        if "kind" in rounds[0]:
            hist["schedules"]["/".join(m["kind"] for m in rounds)] += 1
            for key in ("motifs","targets"):
                hist[key][row[key]] += 1
            continue
        hist["schedules"]["/".join("".join(map(str, m["word"])) for m in rounds)] += 1
        for m in rounds:
            hist["stitch_rounds"][m["stitch"]] += 1
            if m["links"]:
                hist["links"][m["links"]] += 1
                hist["bridge_selection"][str(m["word"])] += 1
            if max(m["word"]) > 1:
                hist["group_rounds"][max(m["word"])] += 1
        bridge = any(m["links"] for m in rounds)
        shared = any(m["accepts"] == "space" and m["word"][0] > 1 for m in rounds)
        hist["features"]["openwork"] += int(bridge)
        hist["features"]["shared_infill"] += int(shared)
        hist["features"]["fan3plus"] += int(any(max(m["word"]) >= 3 for m in rounds))
        for key in ("motifs", "targets"):
            hist[key][row[key]] += 1
        hist["stroke"][round(row["stroke"], 1)] += 1
        hist["rotation_quadrant"][int(degrees(atan2(*row["rotation"][::-1])) % 360 // 90)] += 1
    for folder in ("images", "labels"):
        require(len(list((root / folder).glob("*/*"))) == len(accepted), "extra files")
    stats = dict(histograms=hist, min_visibility=min(r["visibility"] for r in accepted),
                 max_error_px=max(r["residual"] for r in accepted),
                 bytes=sum(p.stat().st_size for p in root.rglob("*") if p.is_file()))
    (root / "evaluation.json").write_text(encode(stats))
    return accepted


def run(root):
    root.mkdir(parents=True)
    sheet = Image.new("RGB", (4*380, 7*410), "white")
    draw = ImageDraw.Draw(sheet)
    def add(i, path, title):
        x, y = i % 4 * 380, i // 4 * 410
        with Image.open(path) as im:
            sheet.paste(im.resize((380, 380), Image.Resampling.LANCZOS), (x, y))
        draw.text((x+12, y+380), title, fill="black", font_size=16)

    for i in range(4):
        path = root / f"P{i}"
        diagnostic(path, ref=path.name)
        add(i, path / "chart.png", path.name)
    for i, family in enumerate(FAMILIES):
        path = root / family
        options = Options(families=(family,))
        summary = export(path, 75, 101+i, options, mode="scene")
        require(summary["complete"], summary)
        rows = analyze(path)
        # First four, then lightest and heaviest remaining by detection count.
        ordered = sorted(rows[4:], key=lambda row: sum(row["classes"].values()))
        for j, row in enumerate(rows[:4] + [ordered[0], ordered[-1]]):
            image = path / "images" / row["split"] / (row["scene"] + ".png")
            add(4 + 4*j + i, image, f"{family}  #{row['ordinal']}    {sum(row['classes'].values())} objects")
        print(family, summary, flush=True)
    sheet.save(root / "gallery.png")
    for family in FAMILIES:
        rows = (root / family / "manifest.jsonl").read_text().splitlines()
        failure = next((json.loads(r) for r in rows if json.loads(r)["failure"]), None)
        if failure:
            diagnostic(root / ("retry-" + family), failure["seed"], Options(families=(family,)))


if __name__ == "__main__":
    run(Path(sys.argv[1]))
