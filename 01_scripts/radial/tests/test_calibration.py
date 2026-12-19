from dataclasses import replace
from pathlib import Path
import json
import sys

import numpy as np
import pytest
import yaml

sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
from radial import bindings
from radial.calibration import Calibrated, Policy, SiteStitch, prototypes, solid
from radial.export import CONFIG, attempts, config_id, digest, export
from radial.program import construct, reference, validate, Options
from radial.render import Rejected, render


def test_clearance():
    p = reference("P3")
    contact = Policy(top=0,foundation=0,space=0,endpoint=0)
    a,b = [render(p,0,0,policy=q,exact=True).trace for q in (contact,Policy(link=.18))]
    assert a["stages"]==b["stages"]
    assert {x["relation"] for x in b["bindings"]}=={"foundation","top","link","endpoint","space"}
    assert all(x["distance"]>=2 and abs(x["offset_px"]-x["expected_px"])<.25 for x in b["bindings"])
    assert any(x["distance"]==0 for x in a["bindings"] if x["relation"]=="link")
    with pytest.raises(ValueError):
        Policy(top=-1)


def test_population():
    low,high = [solid(6,w,2,["dc"]*5) for w in (1,3)]
    a,b = [render(p,0,0,policy=Policy(),exact=True).trace for p in (low,high)]
    assert low.signature!=high.signature
    assert len(b["stages"][0].operations[0].outputs)==18
    assert b["bands"][-1]["occupancy"]>a["bands"][-1]["occupancy"]+.1
    assert b["bands"][-1]["objects"]==b["bands"][-2]["outputs"]


def test_sites():
    p = Calibrated(6,reference("P3").rounds,1,True)
    for n in (5,7,9):
        for k in (2,3,4):
            rounds = list(p.rounds)
            rounds[3] = replace(rounds[3],links=n)
            rounds[4] = replace(rounds[4],word=(k,))
            rounds[5] = replace(rounds[5],word=(1,)*k)
            q = replace(p,rounds=tuple(rounds))
            stages = list(construct(q))
            ops = stages[5].operations[:k]
            indices = [bindings.site_index(op,n) for op in ops]
            assert indices==sorted(set(indices)) and len({op.inputs for op in ops})==1
            assert [op.outputs[0] for op in ops]==[op.inputs[0] for op in stages[6].operations[:k]]
    for bad in (replace(ops[0],site=1),replace(ops[0],inputs=stages[5].operations[k].inputs),
                replace(ops[0],inputs=stages[1].operations[0].inputs)):
        altered = stages.copy()
        altered[5] = replace(stages[5], operations=(bad,*stages[5].operations[1:]))
        with pytest.raises(ValueError):
            validate(q,altered)
    policy = Policy()
    poses,anchors,paths = bindings.layout(q,stages,prototypes(stages,0,policy),0,policy,True)
    next(pose for pose in poses if pose.op==ops[0].id).origin += .1j
    with pytest.raises(Rejected):
        bindings.audit(q,stages,poses,anchors,paths,100,policy,0)


def test_authority(tmp_path):
    file = tmp_path/"symbols.yaml"
    cfg = yaml.safe_load((CONFIG/"symbol_sampling.yaml").read_text())
    policy = Policy(symbols=str(file))
    results = []
    for y in (.43,.59):
        cfg["classes"]["primitive"]["dc"]["parameters"]["cross_bar_y"]["distribution"]=dict(type="fixed",value=y)
        file.write_text(yaml.safe_dump(cfg,sort_keys=False))
        r = render(reference("P1"),0,0,policy=policy)
        m = list(r.trace["prototypes"].values())
        assert m[1]["cross_bar_y_positions"]==[y]
        assert m[2]["component_prototypes"]["stitch"]["sampled_parameters"]["cross_bar_y"]==y
        assert len(m[2]["placements"])==3
        results.append((config_id(Options(),policy),r.png))
    assert all(x!=y for x,y in zip(*results))


def test_scopes():
    p = reference("P3")
    counts = {}
    for scope in ("scene","round","definition","instance","glyph"):
        r = render(p,0,0,policy=Policy(scope=scope),exact=True)
        assert r.trace["signature"]==p.signature and len(r.labels.splitlines())==97
        counts[scope]=len({m["aspect_ratio"] for m in r.trace["prototypes"].values() if m["class_id"]==0})
    assert counts==dict(scene=1,round=1,definition=1,instance=6,glyph=42)


@pytest.mark.parametrize("mode",["scene","group"])
def test_replay(mode,tmp_path):
    root = tmp_path/"out"
    policy = Policy()
    report = export(root,12,302,policy=policy,mode=mode,val=.5)
    assert report["complete"] and report["intersections"]["image"]==0
    row = next(r for r in map(json.loads,(root/"manifest.jsonl").read_text().splitlines()) if r["split"])
    _,res = list(attempts(row["seed"],policy=Policy(**row["policy"])))[-1]
    assert digest(res.png)==row["image"] and digest(res.labels.encode())==row["annotation"]
