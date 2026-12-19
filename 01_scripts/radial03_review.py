"""Reproduce the bounded RAD-03 study from the repository root."""
from collections import Counter,defaultdict
from dataclasses import replace
from pathlib import Path
import json
import sys

import numpy as np
import yaml
from PIL import Image
from radial.morph import Chart,Morph,Step,CLASSES
from radial.program import Options, FAMILIES
from radial.calibration import Policy,draw
from radial.export import export,attempts,digest,encode,save,CONFIG
from radial.review import sheet,save_case
from radial.evaluate import analyze
from radial.render import render,Rejected


def study(root):
    root.mkdir(parents=True)
    for i,name in enumerate(("mixed",*FAMILIES)):
        policy = [Morph(),Morph(contract=(True,),foundations=("magic",)),
                  Morph(scope="glyph",width=(2,),mixed=(True,)),
                  Morph(cycles=(2,),retain=(True,)),Morph(edges=("first","alternate"),width=(2,))][i]
        opts=Options(families=(name,)) if i else Options()
        report=export(root/name,75 if i else 500,903+i,opts,
                      "scene" if i else "group",budget=24,policy=policy)
        print(name,report,flush=True)


def fixtures():
    w=Step("work")
    e=Step("expand","dc",2)
    j=Step("join","dc",2)
    bridge=Step("bridge","dc",7,"mixed")
    spaces=replace(bridge,mode="spaces")
    spread=Step("infill","dc",3,"distributed")
    crown=Step("infill","dc",2,"crown")
    pic=Step("picot",mode="first")
    mix=Step("alternate","sc")
    def chart(*steps):
        return Chart(6,2,"magic",steps)
    dense=chart(w,e,w,w)
    lace=chart(w,bridge,spread,w)
    combined=chart(w,e,j,w,bridge,spread,w,mix,w,pic)
    for name,q in (("fan",dense),("open",lace),("composed",chart(w,e,spaces,crown,w))):
        yield "M0"+name,replace(q,width=1),q,"one site","two sites"
    yield "M1",lace,chart(w,bridge,spread,w,spaces,crown,w),"one arch band","two bands, two bindings"
    yield "M2",chart(w,spaces,spread,w),lace,"spaces only","retain post and space"
    yield "M3",chart(w,w,w,w),chart(Step("work","sc"),Step("work","dtr"),mix,w),"level dc stages","short, tall, alternating"
    for count in (2,3):
        group=replace(e,count=count)
        yield f"M4x{count}",chart(w,group,w,w),chart(w,group,replace(j,count=count),w),"continue all","join then continue"
    yield "M5ring",replace(dense,foundation="chain"),dense,"chain","magic"
    for name,q in (("fan",dense),("lace",lace)):
        yield "M5"+name,q,replace(q,rounds=q.rounds+(pic,)),"plain","terminal picot"
    yield "M6",combined,combined,"coherent","per glyph"
    for i,(family,q) in enumerate(zip(FAMILIES,(chart(w,e,j,w,w),dense,lace,combined))):
        old=draw(90+i,Options(families=(family,),sectors=(6,)),Policy())[1]
        yield "M7"+family,old,q,"RAD-02","RAD-03"


def comparisons(root):
    root.mkdir(parents=True)
    cases,stats=[],{}
    for key,a,b,left,right in fixtures():
        for side,q,title in (("L",a,left),("R",b,right)):
            policy=Morph(scope="glyph" if key=="M6" and side=="R" else "round") if isinstance(q,Chart) else Policy()
            path=root/(key+side)
            info=save_case(path,q,0,0,policy)
            stats[path.name]=info
            if "failure" not in info:
                with Image.open(path/"chart.png") as im:
                    im.crop((384,0,896,640)).save(path/"crop.png")
            cases.append((path,f"{path.name}    {title}\n{info.get('objects','rejected')} labels | seed 0"))
    sheet(root,cases,4,"pairs.png")
    sheet(root,cases,4,"boxes.png",True)
    (root/"pairs.json").write_text(encode(stats))
    print([(k,v["failure"]) for k,v in stats.items() if "failure" in v])


def probes(root):
    root.mkdir(parents=True)
    table={}
    for name in ("sc","dtr","together","count","picot","magic"):
        pair=[]
        for side in range(2):
            path=root/f"{name}-{side}"
            path.mkdir()
            cfg=yaml.safe_load((CONFIG/"symbol_sampling.yaml").read_text())
            classes=cfg["classes"]
            together=classes["compound"]["together"]
            w=Step("work")
            rounds=(w,Step("expand","dc",2),Step("join","dc",2),w,Step("picot",mode="first"))
            target={"magic":"ring","picot":"ch3picot","count":"together"}.get(name,name)
            if name in ("sc","dtr"):
                rounds=(Step("work",name),w)
                params=classes["primitive"][name]["parameters"]
                if name=="sc":
                    params["shape"]["distribution"]["probabilities"]={"symmetric":0.,"asymmetric":1.}
                    params["cross_bar_ratio"]["distribution"]["cases"]["asymmetric"]=dict(type="fixed",value=(.55,.92)[side])
                else:
                    params["cross_bar_angle_deg"]["distribution"]=dict(type="fixed",value=(-34.,34.)[side])
            elif name=="magic":
                classes["instructive"]["ring"]["parameters"]["stroke_width"]["distribution"].update(mean=(1.46,2.15)[side],std=.02)
            elif name=="picot":
                classes["compound"]["ch3picot"]["parameters"]["junction_gap_ratio"]["distribution"]=dict(type="fixed",value=(.08,.145)[side])
            elif name=="count":
                if side:
                    d=together["parameters"]["count"]["distribution"]["probabilities"]
                    d.update(zip(d,list(d.values())[::-1]))
            else:
                child=together["components"]["stitch"]["sampling"]["by_class"]["dc"]
                child["cross_bar_ratio"]["distribution"]=dict(type="fixed",value=(.145,.215)[side])
            file=path/"symbols.yaml"
            file.write_text(yaml.safe_dump(cfg,sort_keys=False))
            result=render(Chart(6,2,"magic",rounds),0,0,exact=True,policy=Morph(symbols=str(file.resolve())))
            save(path,result)
            obj=next(v for v in result.trace["placements"] if v["name"]==target)
            meta=result.trace["prototypes"][str(obj["prototype_seed"])]
            pair.append(dict(image=digest(result.png),labels=digest(result.labels.encode()),sample=meta["sample"],
                             config=digest(file.read_bytes()),glyph=obj,
                             child=meta.get("component_prototype",{}).get("sampled_parameters")))
        assert (pair[0]["image"]==pair[1]["image"])==(name=="count")
        table[name]=pair
    heights={}
    for stitch in CLASSES:
        result=render(Chart(6,1,"magic",(Step("work",stitch),Step("work"))),0,0,policy=Morph(),exact=True)
        obj=result.trace["placements"][1]
        heights[stitch]=dict(height_px=obj["height_px"],scale=result.trace["unit_px"],
                             units=obj["height_px"]/result.trace["unit_px"],nominal=obj["nominal"])
        (root/stitch).mkdir()
        save(root/stitch,result)
    table["heights"]=heights
    (root/"probes.json").write_text(encode(table))


def features(row):
    program=row["program"]
    steps=program["rounds"]
    schedule=[s["kind"] for s in steps]
    flags={"dense_non_solid":program["width"]>1 and row["family"]!="solid",
           "repeat":schedule.count("bridge")>1,
           "mixed_frontier":any(s["mode"]=="mixed" for s in steps),
           "mixed_height":"alternate" in schedule,"convergence":"join" in schedule,
           "magic":program["foundation"]=="magic","picot":"picot" in schedule}
    return [k for k,v in flags.items() if v]


def summarize(path,base=False):
    rows=analyze(path)
    data={k:json.loads((path/(k+".json")).read_text()) for k in ("run","summary","evaluation")}
    data["rss"]=[json.loads(line) for line in (path/"resources.jsonl").read_text().splitlines()]
    data["objects"]=sum(sum(r["classes"].values()) for r in rows)
    data["redraws"]=sum(r["retry"]//4 for r in rows)
    if base:
        return data,rows
    hist=defaultdict(Counter)
    signatures=defaultdict(set)
    metrics=defaultdict(list)
    for row in map(json.loads,(path/"manifest.jsonl").read_text().splitlines()):
        flags=features(row)
        hist["selected"].update(flags)
        if row["failure"]:
            hist["failed_features"].update(flags)
            continue
        hist["accepted"].update(flags)
        hist["cooccurrence"]["+".join(flags) or "none"]+=1
        for name in flags:
            signatures[name].add(row["signature"])
        p=row["program"]
        hist["initial_width"][f'{row["family"]}/{p["width"]}']+=1
        steps=p["rounds"]
        hist["cycles"][sum(s["kind"]=="bridge" for s in steps)]+=1
        hist["infill_modes"]["/".join(s["mode"] for s in steps if s["kind"]=="infill") or "none"]+=1
        hist["boundary"][steps[-1]["mode"] if steps[-1]["kind"]=="picot" else "plain"]+=1
        before="foundation"
        for step,band,context in zip(steps,row["bands"],row["contexts"],strict=True):
            kind=step["kind"]
            hist["transitions"][before+"/"+kind]+=1
            hist["counts"][f'{kind}/{step["count"]}']+=1
            hist["frontier"][f'{kind}/{band["width"]*p["sectors"]}->{band["outputs"]}']+=1
            if kind=="bridge":
                hist["arches"][step["mode"]]+=1
                hist["bridge_exports"]["space"]+=p["sectors"]
                if step["mode"]=="mixed":
                    hist["bridge_exports"]["top"]+=p["sectors"]
            for name,count in context.items():
                hist["context"][kind+"/"+name]+=count
            for key in ("occupancy","pitch_stems","max_gap_deg"):
                metrics[kind+"/"+key].append(band[key])
            before=kind
        for name,height,fit in row["heights"]:
            metrics[name+"/height_px"].append(height)
            metrics[name+"/fit"].append(fit)
        for rel,distances in row["distances"].items():
            hist["distance/"+rel].update(distances)
        metrics["scale"].append(row["unit_px"])
        metrics["prototype_count"].append(row["prototypes"])
    data.update(features=hist,feature_signatures={k:len(v) for k,v in signatures.items()},
                min_median_max={k:np.percentile(v,[0,50,100]).tolist() for k,v in metrics.items()})
    return data,rows


def report(root):
    results,items={},[]
    results["old"],_=summarize(root/"old",True)
    for name in ("mixed",*FAMILIES):
        path=root/"study"/name
        stats,rows=summarize(path)
        results[name]=stats
        opts=Options(**stats["run"]["options"])
        size=lambda row:sum(row["classes"].values())
        ordered=sorted(rows[4:],key=size)
        selected=rows[:4]+[ordered[0],ordered[-1],max(rows,key=lambda r:r["retry"]),
                             min(rows,key=lambda r:r["visibility"])]
        for i,r in enumerate(selected):
            loc=root/"selection"/f"{name}-{i}"
            history=list(attempts(r["seed"],opts,stats["run"]["budget"],policy=Morph(**r["policy"])))
            _,res=history[-1]
            assert digest(res.png)==r["image"] and digest(res.labels.encode())==r["annotation"]
            loc.mkdir(parents=True)
            save(loc,res)
            (loc/"history.json").write_text(encode([x for x,_ in history]))
            (loc/"case.json").write_text(encode(r))
            items.append((loc,f"{name} #{r['ordinal']} | {size(r)} labels | retry {r['retry']}\nseed {r['seed']}"))
    sheet(root,items,8,"selection.png")
    results["references"]=json.loads((root/"pairs/pairs.json").read_text())
    results["propagation"]=json.loads((root/"probes/probes.json").read_text())
    (root/"results.json").write_text(encode(results))


if __name__=="__main__":
    {"study":study,"report":report,"comparisons":comparisons,"probes":probes}[sys.argv[1]](Path(sys.argv[2]))
