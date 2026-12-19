"""Generate the paired evidence and evaluate independent export runs."""
from collections import Counter
from dataclasses import replace
import json
from pathlib import Path
import sys

import cv2
import numpy as np
from PIL import Image, ImageDraw
import yaml

from .calibration import Calibrated, Policy, solid, draw
from .core import require
from .evaluate import analyze
from .export import attempts, digest, encode, export, save, CONFIG, revision
from .program import Options, FAMILIES, reference
from .render import render, Rejected


def save_case(path, p, style, pose, policy, exact=True):
    path.mkdir(parents=True)
    info = dict(program=p,style=style,pose=pose,policy=policy,signature=p.signature,
                revision=revision(),exact=exact)
    if policy:
        info["symbols_sha256"] = digest(policy.path.read_bytes())
    try:
        result = render(p,style,pose,policy=policy,exact=exact)
    except Rejected as e:
        info["failure"] = str(e)
    else:
        save(path,result)
        t = result.trace
        info.update(objects=len(t["placements"]),image=digest(result.png),
                    annotation=digest(result.labels.encode()),unit_px=t["unit_px"],
                    bands=t.get("bands"),prototypes=len(t["prototypes"]),
                    distances={rel:dict(Counter(str(b["distance"]) for b in t.get("bindings",[])
                               if b["relation"]==rel)) for rel in
                               ("top","foundation","link","endpoint","space","picot")})
    (path/"case.json").write_text(encode(info))
    return info


def sheet(root, cases, cols, filename, overlays=False):
    w = 370
    h = w+46
    canvas = Image.new("RGB",(cols*w,h*((len(cases)+cols-1)//cols)),"white")
    draw_text = ImageDraw.Draw(canvas)
    for i,(path,title) in enumerate(cases):
        x,y = i%cols*w,i//cols*h
        source = path/("obb.png" if overlays else "chart.png")
        if source.exists():
            with Image.open(source) as im:
                canvas.paste(im.resize((w,w),Image.Resampling.LANCZOS),(x,y))
        else:
            draw_text.text((x+10,y+150),"Rejected — see case.json",fill="red",font_size=16)
        draw_text.text((x+7,y+w),title,fill="black",font_size=14)
    canvas.save(root/filename)


def comparisons(root):
    root.mkdir(parents=True)
    normal = Policy()
    contact = replace(normal,foundation=0,top=0,space=0,endpoint=0)
    separate = replace(normal,link=.18)
    independent = replace(normal,scope="glyph")
    cases, table = [], {}
    def pair(key,left,right,desc,seed=0):
        for side,(p,policy),title in zip("LR",(left,right),desc):
            path = root/(key+side)
            info = save_case(path,p,seed,seed,policy)
            table[path.name] = info
            cases.append((path,f"{path.name}  {title}\n{info.get('objects','rejected')} labels | seed {seed}"))
    for i in range(2):
        p = reference(("P0","P3")[i])
        pair(f"A{i}",(p,contact),(p,separate),("contact","separated incl. links"))
        n = 6+i
        low,high = [solid(n,w,2,["dc"]*5) for w in (1,3)]
        pair(f"B{i}",(low,normal),(high,normal),(f"{n} sectors, width 1",f"{n} sectors, width 3"))
        p = reference("P3")
        rounds = list(p.rounds)
        rounds[3] = replace(rounds[3],links=7+2*i)
        rounds[4] = replace(rounds[4],word=(3+i,))
        rounds[5] = replace(rounds[5],word=(1,)*(3+i))
        group = Calibrated(n,tuple(rounds))
        distributed = replace(group,distributed=True)
        rounds[4] = replace(rounds[4],word=(1,))
        rounds[5] = replace(rounds[5],word=(1,))
        pair(f"C{i}",(Calibrated(n,tuple(rounds)),normal),(distributed,normal),
             ("one crown stitch","distributed primitives"))
        pair(f"D{i}",(group,normal),(distributed,normal),("one compound per space","individual labels"))
        p = (reference("P1"),distributed)[i]
        pair(f"E{i}",(p,normal),(p,independent),("round prototypes","per glyph"))
    for i in range(4):
        p = reference(f"P{i}")
        pair(f"F{i}",(p,None),(p,normal),(f"RAD-01 P{i}",f"RAD-02 P{i}"))
    for i,f in enumerate(("solid","composed")):
        from .program import sample
        opts = Options(families=(f,))
        p = sample(20+i,opts)[1]
        q = draw(20+i,opts,normal)[1]
        pair(f"F{i+4}",(p,None),(q,normal),(f"old sampled {f}",f"new sampled {f}"),20+i)
    sheet(root,cases,4,"pairs.png")
    sheet(root,cases,4,"boxes.png",True)
    (root/"pairs.json").write_text(encode(table))
    print("rejected",[(k,v["failure"]) for k,v in table.items() if "failure" in v])


def probes(root):
    root.mkdir(parents=True)
    table = {}
    for scope in ("round","glyph"):
        for name in ("dc","child","chain","spread","defaults","stroke","fixed","size"):
            values = []
            for side in range(2):
                config = yaml.safe_load((CONFIG/"symbol_sampling.yaml").read_text())
                c = config["classes"]
                dc = c["primitive"]["dc"]["parameters"]
                inc = c["compound"]["increase"]
                child = inc["components"]["stitch"]["sampling"]["by_class"]["dc"]
                if name=="dc":
                    dc["cross_bar_angle_deg"]["distribution"] = dict(type="fixed",value=(-36.,36.)[side])
                    dc["cross_bar_y"]["distribution"] = dict(type="fixed",value=(.43,.60)[side])
                if name=="child":
                    child["bar_stem_ratio"]["distribution"] = dict(type="fixed",value=(.19,.29)[side])
                if name=="chain":
                    c["primitive"]["ch"]["parameters"]["aspect_ratio"]["distribution"]["cases"]["oval"] = dict(type="fixed",value=(1.31,1.83)[side])
                if name=="spread":
                    inc["parameters"]["spread_angle_deg"]["distribution"]["cases"][3] = dict(type="fixed",value=(48.,71.)[side])
                if name=="defaults":
                    for key in ("count","stitch"):
                        d = inc["parameters"][key]["distribution"]["probabilities"]
                        if side:
                            d.update(zip(d,list(d.values())[::-1]))
                if name in ("stroke","fixed"):
                    dc["stroke_width"]["distribution"].update(mean=(1.47,2.14)[side],std=.02)
                path = root/f"{scope}-{name}-{side}"
                path.mkdir()
                cfg = path/"symbols.yaml"
                cfg.write_text(yaml.safe_dump(config,sort_keys=False))
                policy = Policy(scope=scope,symbols=str(cfg.resolve()),stroke=1.8 if name=="fixed" else None,
                                length=(.9,1.1)[side] if name=="size" else 1)
                p = reference("P2" if name=="chain" else "P1")
                result = render(p,0,0,policy=policy,exact=True)
                save(path,result)
                t = result.trace
                target = "increase" if name in ("child","spread","defaults") else "ch" if name=="chain" else "dc"
                obj = next(o for o in t["placements"] if o["name"]==target)
                m = t["prototypes"][str(obj["prototype_seed"])]
                scale = float(np.linalg.norm(obj["factor"]))
                values.append(dict(config=digest(cfg.read_bytes()),image=digest(result.png),
                              labels=len(t["placements"]),sample=m["sample"],ports=obj["ports"],
                              stroke_px=scale*2.56*m["stroke_width"],
                              stem_px=scale*m.get("stem_length_px",0),bar_px=scale*m.get("bar_length_px",0),
                              link_height_px=scale*80/m["aspect_ratio"] if target=="ch" else None,
                              child=m.get("component_prototypes",{}).get("stitch",{}).get("sampled_parameters")))
            table[scope+"-"+name] = values
            require((values[0]["image"]==values[1]["image"]) == (name in ("defaults","fixed")),name)
    (root/"probes.json").write_text(encode(table))


def study(root):
    root.mkdir(parents=True)
    # Separate fixed namespaces. No dependence on comparative fixture selection.
    for i,f in enumerate(("mixed",*FAMILIES)):
        options = Options(families=(f,)) if i else Options()
        policy = Policy(scope="glyph" if f in ("fan","open") else "round")
        summary = export(root/f,75 if i else 500,302+i,options,
                         mode="scene" if i else "group",policy=policy)
        print(f,summary,flush=True)


def report(root):
    results, gallery = {}, []
    for f in ("mixed",*FAMILIES):
        path = root/f
        rows = analyze(path)
        stats = {k:json.loads((path/(k+".json")).read_text()) for k in ("summary","evaluation","run")}
        stats["memory"] = list(map(json.loads,(path/"resources.jsonl").read_text().splitlines()))
        stats["binding_mode"] = Counter("distributed" if r["program"]["distributed"] else "crown"
                                        for r in rows if r["family"] in ("open","composed"))
        stats["unexpected_pairs"] = sum(r["unexpected"] for r in rows)
        stats["width"] = Counter(r["program"]["width"] for r in rows)
        stats["prototypes"] = Counter(r["prototypes"] for r in rows)
        stats["distances"] = {rel:sum((Counter(r["distances"][rel]) for r in rows),Counter())
                              for rel in rows[0]["distances"]}
        stats["bands"] = {}
        for w in sorted(stats["width"]):
            bands = [b for r in rows if r["program"]["width"]==w for b in r["bands"]]
            stats["bands"][w] = {k:list(np.percentile([b[k] for b in bands],[0,25,50,75,100]))
                                 for k in bands[0]}
        results[f] = stats
        ordered = sorted(rows[4:],key=lambda r:sum(r["classes"].values()))
        for r in rows[:4]+[ordered[0],ordered[-1]]:
            loc = root/"selection"/f"{f}-{r['ordinal']}"
            opts = Options(**stats["run"]["options"])
            history = list(attempts(r["seed"],opts,policy=Policy(**r["policy"])))
            _,res = history[-1]
            require(digest(res.png)==r["image"] and digest(res.labels.encode())==r["annotation"],"replay")
            loc.mkdir(parents=True)
            save(loc,res)
            (loc/"case.json").write_text(encode(r))
            gallery.append((loc,f"{loc.name} | {r['policy']['scope']} | {len(res.trace['placements'])} labels\nseed {r['seed']}"))
    sheet(root,gallery,6,"selection.png")
    (root/"results.json").write_text(encode(results))


if __name__=="__main__":
    {"study":study,"report":report,"comparisons":comparisons,"probes":probes}[sys.argv[1]](Path(sys.argv[2]))
