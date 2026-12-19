from dataclasses import replace
import json
from pathlib import Path
import sys

import cv2
import numpy as np
import pytest
import yaml

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from radial import export as corpus
from radial.core import Target
from radial.geometry import Rejected, audit, layout
from radial.glyphs import CONFIG, IDS, plan
from radial.program import FAMILIES, Options, construct, reference, sample, validate
from radial.render import render


@pytest.mark.parametrize("name,total", [("P0", 65), ("P1", 31), ("P2", 67), ("P3", 97)])
def test_reference(name, total):
    program = reference(name)
    stages = construct(program)
    result = render(program, 0, 0, exact=True)
    trace = result.trace
    assert trace["stages"] == stages
    assert trace["min_visibility"] >= .70
    image = cv2.imdecode(np.frombuffer(result.png, np.uint8), 0)
    assert image.shape == (1280, 1280)
    names = yaml.safe_load((CONFIG / "data.yaml").read_text())["names"]
    assert len(names) == 16 and all(names[v] == k for k, v in IDS.items())
    labels = result.labels.splitlines()
    assert len(labels) == len(trace["placements"]) == total
    anchors = {a["target"]: a["point"] for a in trace["anchors"]}
    ops = {op.id: op for stage in stages for op in stage.operations}
    for p, label in zip(trace["placements"], labels):
        cid, *coords = label.split()
        assert names[int(cid)] == p["name"]
        box = np.array(coords, float).reshape(4, 2)
        assert np.isfinite(box).all() and box.min() >= 0 and box.max() <= 1
        assert cv2.contourArea(box.astype(np.float32)) > 0
        np.testing.assert_allclose(box * 1280, p["box"], atol=1e-5)
        mask = cv2.fillConvexPoly(np.zeros_like(image), np.int32(box * 1280), 1)
        assert image[mask > 0].min() < 180
        assert p["residual_px"] < .25
        op = ops[p["op"]]
        if op.action == "bridge":
            path = trace["paths"][op.id]
            assert len(path) == 1 + op.count
            assert p["name"] == "ch"
            np.testing.assert_allclose([p["base"], *p["ports"]], path[p["index"]:p["index"]+2])
        elif op.inputs:
            np.testing.assert_allclose(p["base"], anchors[op.inputs[0]])
            assert len(p["ports"]) == op.count
            assert (op.count > 1) == (p["name"] == "increase")
            for target, port in zip(op.outputs, p["ports"]):
                np.testing.assert_allclose(anchors[target], port)
    for stage, following in zip(stages, stages[1:]):
        frontier = tuple(t for op in stage.operations for t in op.outputs if
                         not (stage.definition and stage.definition.links) or t.kind == "space")
        assert tuple(t for inst in following.instances for t in inst.bindings) == frontier
        if stage.instances:
            assert len(stage.instances) == program.sectors
            assert len({len(i.exports) for i in stage.instances}) == 1
            points = np.array([anchors[i.exports[0]] for i in stage.instances])
            np.testing.assert_allclose(np.linalg.norm(points - 640, axis=1).std(), 0, atol=1e-8)
    if name in ("P2", "P3"):
        arch = next(s for s in stages if s.definition and s.definition.links)
        assert arch.skipped and len(trace["paths"]) == program.sectors
        for block in arch.instances:
            assert block.exports[0].kind == "space"
            children = [op for op in ops.values() if op.inputs == block.exports]
            assert len(children) == 1 and children[0].count == (3 if name == "P3" else 1)


def test_invalid():
    program = reference("P3")
    stages = list(construct(program))
    stage = stages[2]
    op = stage.operations[0]
    for change in [dict(inputs=(Target("missing", 0, "top"),)),
                   dict(inputs=stage.operations[1].inputs), dict(inputs=op.outputs[:1]),
                   dict(inputs=(replace(op.inputs[0], kind="space"),)), dict(count=3),
                   dict(outputs=op.outputs[::-1]), dict(stitch="sc")]:
        stages[2] = replace(stage, operations=(replace(op, **change), *stage.operations[1:]))
        with pytest.raises(ValueError):
            validate(program, stages)
    stages[2] = replace(stage, instances=stage.instances[::-1])
    with pytest.raises(ValueError):
        validate(program, stages)
    stages[2] = replace(stage, closure=("ring", "ring"))
    with pytest.raises(ValueError):
        validate(program, stages)
    with pytest.raises(ValueError):
        construct(replace(program, rounds=program.rounds[:4]))
    with pytest.raises(ValueError):
        construct(replace(program, rounds=program.rounds[:4] + (program.rounds[1],)))
    with pytest.raises(ValueError):
        Options(groups=(6,))
    with pytest.raises(Rejected, match="bounds"):
        render(program, 0, 0, fill=2)
    stages = construct(program)
    poses, anchors, paths = layout(stages, plan(stages, 0), 0)
    next(iter(paths.values()))[-1] += .1j
    with pytest.raises(Rejected, match="anchor"):
        audit(stages, poses, anchors, paths, 100)


def test_scopes():
    for family in FAMILIES:
        programs = [sample(i, Options(families=(family,)))[1] for i in range(8)]
        results = [render(p, 0, 0) for p in programs]
        assert len({r.trace["signature"] for r in results}) > 1
    p = reference("P1")
    a, b, c = (render(p, s, 0) for s in (0, 1, 0))
    assert a.png == c.png != b.png and a.labels == c.labels
    assert a.trace["signature"] == b.trace["signature"]
    assert a.trace["prototypes"] != b.trace["prototypes"]


@pytest.mark.parametrize("mode", ["scene", "group"])
def test_export(tmp_path, mode):
    root = tmp_path / "corpus"
    options = Options(families=("fan",), stitches=("dc",), groups=(3,), extra=(0,))
    summary = corpus.export(root, 18, options=options, mode=mode, val=.5)
    assert summary["complete"] and summary["stats"]["distinct"] < 18
    assert not summary["duplicate_rate"]
    assert not (root / "INCOMPLETE").exists()
    rows = [json.loads(line) for line in (root / "manifest.jsonl").read_text().splitlines()]
    accepted = [r for r in rows if not r["failure"]]
    for key in ["scene", "image", "seed"] + (["signature"] if mode == "group" else []):
        train, val = ({r[key] for r in accepted if r["split"] == s} for s in ("train", "val"))
        assert train and val and not train & val
    for r in reversed(accepted):
        name = r["scene"]
        image = (root / "images" / r["split"] / (name + ".png")).read_bytes()
        labels = (root / "labels" / r["split"] / (name + ".txt")).read_bytes()
        assert corpus.digest(image) == r["image"] and corpus.digest(labels) == r["annotation"]
        assert len(labels.splitlines()) == sum(r["classes"].values())
        if r["ordinal"] in (0, 17):
            _, replay = list(corpus.attempts(r["seed"], options))[-1]
            assert replay.png == image and replay.labels.encode() == labels
    with pytest.raises(FileExistsError):
        corpus.export(root, 2)


def test_infeasible_and_interrupted(tmp_path, monkeypatch):
    root = tmp_path / "failed"
    def fail(*args, **kwargs):
        raise Rejected("fixture")
    monkeypatch.setattr(corpus, "render", fail)
    summary = corpus.export(root, 2, budget=3)
    assert not summary["complete"] and summary["shortfall"] == 2
    assert sum(summary["failures"].values()) == summary["stats"]["attempts"] == 6
    assert (root / "INCOMPLETE").exists()
    monkeypatch.undo()
    fixed = render(reference("P0"), 0, 0)
    monkeypatch.setattr(corpus, "render", lambda *args, **kwargs: fixed)
    summary = corpus.export(tmp_path / "duplicate", 2)
    assert summary["shortfall"] == 1 and summary["duplicate_rate"] == .5
    assert not summary["complete"]
    def interrupt(*args, **kwargs):
        raise KeyboardInterrupt()
    monkeypatch.setattr(corpus, "render", interrupt)
    with pytest.raises(KeyboardInterrupt):
        corpus.export(tmp_path / "interrupted", 2)
    with pytest.raises(FileExistsError):
        corpus.export(tmp_path / "interrupted", 2)
