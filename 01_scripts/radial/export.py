"""Seed-addressed rendering and restart-only, disk-indexed corpus export."""
from collections import Counter
from dataclasses import asdict, is_dataclass
from functools import lru_cache
from hashlib import sha256
import json
from pathlib import Path
import sqlite3
import subprocess
from time import perf_counter

import cv2
import numpy as np
import psutil
import yaml

from scene.seeds import derive_seed
from .core import require
from .glyphs import CONFIG
from .program import Options, reference, sample
from .render import Rejected, render


def encode(obj):
    return json.dumps(obj, sort_keys=True, allow_nan=False,
                      default=lambda x: asdict(x) if is_dataclass(x) else x.item())


def digest(data):
    return sha256(data).hexdigest()


@lru_cache(maxsize=1)
def revision():
    root = Path(__file__).resolve().parents[1]
    result = subprocess.run(["git", "rev-parse", "HEAD"], cwd=root, capture_output=True)
    files = sorted(p for folder in ("radial", "generation", "labeling", "rasterization", "scene")
                   for p in (root / folder).rglob("*.py") if "test" not in p.parts)
    return (result.stdout.decode().strip() or "unversioned") + "/" + digest(
        b"".join(str(p.relative_to(root)).encode() + p.read_bytes() for p in files))


def config_id(options, policy=None):
    if policy:
        return digest(encode([options,policy]).encode()+policy.path.read_bytes()+
                      (CONFIG/"ontology.yaml").read_bytes()+(CONFIG/"data.yaml").read_bytes())
    return digest(encode(options).encode() + b"".join((CONFIG / f).read_bytes()
                  for f in ("data.yaml", "ontology.yaml", "symbol_sampling.yaml")))


def attempts(seed, options=Options(), budget=12, ref=None, policy=None):
    require(type(seed) is int and 1 <= budget <= 100, "seed or budget")
    identity = config_id(options,policy)
    for retry in range(1 if ref else budget):
        key = derive_seed(seed, "program", retry // 4)
        family, program = (ref, reference(ref)) if ref else sample(key, options)
        if policy and not ref:
            from .morph import Morph
            if isinstance(policy,Morph):
                from .morph import draw
            else:
                from .calibration import draw
            family,program = draw(key,options,policy)
        style = 0 if ref else derive_seed(seed, "style", retry)
        pose = 0 if ref else derive_seed(seed, "geometry", retry)
        row = dict(scene=ref or digest(f"radial/{seed}".encode()), seed=seed, retry=retry,
                   config=identity, revision=revision(), family=family, program=program,
                   style_seed=style, pose_seed=pose, signature=program.signature,
                   split=None, image=None, annotation=None, failure=None)
        if policy:
            row.update(policy=policy, symbols_sha256=digest(policy.path.read_bytes()))
        try:
            result = render(program, style, pose, exact=bool(ref),policy=policy)
        except Rejected as error:
            row.update(failure=str(error))
            yield row, None
            continue
        row.update(image=digest(result.png), annotation=digest(result.labels.encode()))
        yield row, result
        return


def diagnostic(path, seed=0, options=Options(), ref=None, budget=12, policy=None):
    path = Path(path)
    path.mkdir(parents=True)
    history = []
    for row, result in attempts(seed, options, budget, ref,policy):
        history.append(row)
        (path / "attempts.json").write_text(encode(dict(options=options, history=history)))
        if result is None:
            continue
        save(path,result)
        return row
    raise Rejected(f"exhausted budget, see {path}")


def save(path,result):
    (path / "chart.png").write_bytes(result.png)
    (path / "chart.txt").write_text(result.labels)
    (path / "trace.json").write_text(encode(result.trace))
    image = cv2.imdecode(np.frombuffer(result.png, np.uint8), cv2.IMREAD_COLOR)
    overlay = image.copy()
    for j, p in enumerate(result.trace["placements"]):
        pts = np.rint(p["box"]).astype(np.int32)
        cv2.polylines(overlay, [pts], True, (180, 70, 20), 1, cv2.LINE_AA)
        cv2.putText(overlay, str(j), tuple(pts[0]), 0, .38, (60, 50, 210), 1, cv2.LINE_AA)
    for band in result.trace.get("bands",[]):
        cv2.circle(image,(640,640),round(band["radius"]), (225,210,180),1)
        caption = f"R{band['round']} {band['objects']} glyphs {band['occupancy']:.0%}"
        cv2.putText(image,caption,(8,20*band["round"]),0,.48,(90,60,20),1)
    for binding in result.trace.get("bindings",[]):
        a,b = [tuple(np.rint(binding[key]).astype(int)) for key in ("site","visible")]
        cv2.line(image,a,b,(0,150,250),3)
        cv2.circle(image,a,4,(180,0,160),1)
    for points in result.trace["paths"].values():
        cv2.polylines(image, [np.rint(points).astype(np.int32)], False, (200, 130, 0), 2)
    for t in result.trace["anchors"]:
        pos = tuple(np.rint(t["point"]).astype(int))
        color = (160, 0, 220) if t["target"].kind == "space" else (40, 160, 0)
        cv2.circle(image, pos, 5, color, 2)
    for p in result.trace["placements"][1:]:
        cv2.circle(image, tuple(np.rint(p["base"]).astype(int)), 2, (0, 50, 255), -1)
    for name, data in (("obb", overlay), ("anchors", image)):
        if not cv2.imwrite(str(path / (name + ".png")), data):
            raise IOError(name)


def partition(row, mode, val):
    group = row["signature" if mode == "group" else "scene"]
    return "val" if derive_seed(0, "split", group) / 2**64 < val else "train"


def export(path, count, namespace=0, options=Options(), mode="group", val=.2, budget=12, policy=None):
    require(mode in ("scene", "group") and 0 < val < 1 and count > 0
            and 1 <= budget <= 100, "export configuration")
    start = perf_counter()
    root = Path(path).resolve()
    root.mkdir(parents=True)
    run = dict(count=count, namespace=namespace, options=options, mode=mode, val=val,
               budget=budget, revision=revision(), config=config_id(options,policy),policy=policy)
    marker = root / "INCOMPLETE"
    marker.touch()
    (root / "run.json").write_text(encode(run))
    data = yaml.safe_load((CONFIG / "data.yaml").read_text())
    data.update(path=str(root), train="images/train", val="images/val")
    (root / "data.yaml").write_text(yaml.safe_dump(data))
    for folder in ("images", "labels"):
        for split in ("train", "val"):
            (root / folder / split).mkdir(parents=True)
    db = sqlite3.connect(root / "index.sqlite")
    db.execute("PRAGMA cache_size=-2048")
    db.execute("PRAGMA temp_store=FILE")
    db.execute("CREATE TABLE scenes(scene PRIMARY KEY,image UNIQUE,signature,split)")
    db.execute("CREATE INDEX groups_idx ON scenes(signature,split)")
    stats, failures, splits = Counter(), Counter(), Counter()
    process = psutil.Process()
    try:
        with (root / "manifest.jsonl").open("x") as log, (root / "resources.jsonl").open("x") as rss:
            for i in range(count):
                seed = derive_seed(namespace, "scene", i)
                for row, result in attempts(seed, options, budget,policy=policy):
                    stats["attempts"] += 1
                    row["ordinal"] = i
                    if result is not None:
                        split = partition(row, mode, val)
                        name = row["scene"]
                        if db.execute("SELECT 1 FROM scenes WHERE image=?", (row["image"],)).fetchone():
                            row["failure"] = "duplicate image"
                            stats["duplicates"] += 1
                        else:
                            db.execute("INSERT INTO scenes VALUES(?,?,?,?)",
                                       (name, row["image"], row["signature"], split))
                            (root / "images" / split / (name + ".png")).write_bytes(result.png)
                            (root / "labels" / split / (name + ".txt")).write_bytes(result.labels.encode())
                            t = result.trace
                            row.update(split=split, classes=Counter(p["name"] for p in t["placements"]),
                                       motifs=sum(len(s.instances) for s in t["stages"]),
                                       targets=len(t["anchors"]), visibility=t["min_visibility"],
                                       unit_px=t["unit_px"], stroke=t["prototypes"][next(iter(t["prototypes"]))]["stroke_width"],
                                       rotation=t["placements"][0]["factor"],
                                       residual=max(p["residual_px"] for p in t["placements"]))
                            if policy:
                                row.update(bands=t["bands"],prototypes=len(t["prototypes"]),
                                           distances={rel:dict(Counter(str(b["distance"]) for b in t["bindings"]
                                                      if b["relation"]==rel)) for rel in
                                                      ("top","foundation","link","endpoint","space","picot")},
                                           unexpected=sum(1 for a,b,n,m in t["contacts"] if n>m))
                            if "frontiers" in t:
                                row["heights"] = [(p["name"],p["height_px"],p["fit"]) for p in t["placements"] if "fit" in p]
                                row["contexts"] = [dict(Counter(p["name"] for p in t["placements"]
                                                      if p["op"].startswith(f"{i}."))) for i in range(1,len(t["stages"]))]
                            stats["accepted"] += 1
                            stats["pair_bytes"] += len(result.png) + len(result.labels)
                            splits[split] += 1
                    if row["failure"]:
                        failures[row["family"] + "/" + row["failure"]] += 1
                    print(encode(row), file=log, flush=True)
                if i == 0 or (i+1) % 25 == 0 or i+1 == count:
                    db.commit()
                    print(encode(dict(requested=i+1, seconds=perf_counter()-start,
                                      rss=process.memory_info().rss)), file=rss, flush=True)
        with (root / "signatures.tsv").open("x") as frequencies:
            for signature, frequency in db.execute("SELECT signature,count(*) FROM scenes GROUP BY signature"):
                print(signature, frequency, sep="\t", file=frequencies)
                stats["distinct"] += 1
                stats["max_frequency"] = max(stats["max_frequency"], frequency)
        overlap = {key: db.execute(f"SELECT count(*) FROM (SELECT {key} FROM scenes "
                    f"GROUP BY {key} HAVING count(DISTINCT split)>1)").fetchone()[0]
                   for key in ("scene", "image", "signature")}
    finally:
        db.close()
    shortfall = count - stats["accepted"]
    complete = not shortfall and len(splits) == 2 and not (mode == "group" and overlap["signature"])
    summary = dict(stats=stats, failures=failures, splits=splits, intersections=overlap,
                   duplicate_rate=stats["duplicates"]/max(1, stats["accepted"]+stats["duplicates"]),
                   shortfall=shortfall, complete=bool(complete), seconds=perf_counter()-start)
    (root / "summary.json").write_text(encode(summary))
    if complete:
        marker.unlink()
    return summary
