from dataclasses import replace
from pathlib import Path
import sys
import json

import pytest

sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
from radial.morph import Chart, Morph, Step, compile_chart, validate
from radial.export import attempts, digest, export
from radial.render import render, Rejected
from radial import bindings, calibration

w = Step("work")
e = Step("expand","dc",3)
j = Step("join","dc",3)
b = Step("bridge","dc",7,"mixed")
d = Step("infill","dc",3,"distributed")
p = Step("picot",mode="first")
chart = Chart(6,2,"magic",(w,e,j,w,b,d,w,p))


def test_lineage():
    stages = compile_chart(chart)
    assert len(stages[2].instances[0].exports)==4
    assert len(stages[3].instances[0].exports)==2
    assert stages[4].operations[0].inputs==stages[3].operations[0].outputs
    top,space = stages[5].instances[0].exports
    assert (top.kind,space.kind)==("top","space")
    assert [op.inputs[0] for op in stages[6].operations[:4]]==[top,space,space,space]
    assert not stages[-1].instances[0].exports
    for i,inputs in [(3,stages[3].operations[0].inputs[::-1]),
                     (3,stages[3].operations[0].inputs[:1]*3),
                     (6,(stages[1].operations[0].outputs[0],)),(6,(space,)),
                     (8,(space,)),(8,stages[-1].operations[-1].inputs)]:
        stage=stages[i]
        changed=replace(stage,operations=(replace(stage.operations[0],inputs=inputs),*stage.operations[1:]))
        with pytest.raises(ValueError):
            validate(chart,(*stages[:i],changed,*stages[i+1:]))
    for rounds in ((w,e,replace(j,count=2),w),(w,b,w),(w,p,w),(w,d,w),(w,b,d)):
        with pytest.raises(ValueError):
            compile_chart(replace(chart,rounds=rounds))


def test_join_fit():
    stages=compile_chart(chart)
    policy=Morph()
    glyphs=calibration.prototypes(stages,0,policy)
    poses,anchors,paths=bindings.layout(chart,stages,glyphs,0,policy,True)
    pose=next(x for x in poses if x.glyph.name=="together")
    pose.origin+=.12j
    with pytest.raises(Rejected):
        bindings.audit(chart,stages,poses,anchors,paths,100,policy,0)
    with pytest.raises(Rejected):
        from radial.ports import join_pose
        join_pose(stages[3].operations[0],pose.glyph,anchors,100,policy,0)


def test_repeat():
    q=replace(chart,rounds=(w,b,d,w,replace(b,mode="spaces"),replace(d,mode="crown",count=2),w))
    r=render(q,0,0,policy=Morph(),exact=True)
    assert len(r.trace["paths"])==12
    assert all(x["distance"]>=2 for x in r.trace["bindings"] if x["relation"]!="link")
    assert {t["target"].origin.split(".")[0] for t in r.trace["bindings"]
            if t["relation"]=="space"}=={"2","5"}


def test_heights():
    q=replace(chart,rounds=(w,Step("alternate","sc"),w,p))
    a,both=[render(q,0,0,policy=Morph(scope=scope),exact=True) for scope in ("round","glyph")]
    assert a.png!=both.png and a.trace["signature"]==both.trace["signature"]
    for r in (a,both):
        tall,short=[[v["height_px"] for v in r.trace["placements"] if v["name"]==k] for k in ("dtr","sc")]
        assert min(tall)>2*max(short)
        assert sum(line.startswith("12 ") for line in r.labels.splitlines())==6
        assert r.trace["prototypes"][str(r.trace["placements"][0]["prototype_seed"])]["variant"]=="magic"


@pytest.mark.parametrize("mode",["scene","group"])
def test_corpus(tmp_path,mode):
    root=tmp_path/"r3"
    report=export(root,10,903,policy=Morph(),mode=mode,val=.5,budget=24)
    assert report["complete"] and not any(report["intersections"].values())
    row=next(r for r in map(json.loads,(root/"manifest.jsonl").read_text().splitlines()) if r["split"])
    _,result=list(attempts(row["seed"],policy=Morph(**row["policy"]),budget=24))[-1]
    assert digest(result.png)==row["image"] and digest(result.labels.encode())==row["annotation"]
    with pytest.raises(FileExistsError):
        export(root,10,policy=Morph())


def test_terminal_equivalence():
    plain=replace(chart,rounds=(w,p))
    alternate=replace(plain,rounds=(w,replace(p,mode="alternate")))
    assert plain.signature==alternate.signature
    assert replace(plain,rounds=(w,e,p)).signature!=replace(alternate,rounds=(w,e,alternate.rounds[-1])).signature
