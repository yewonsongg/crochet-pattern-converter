"""Per-glyph threshold masks, independent of drawing order."""
from collections import defaultdict
import cv2
import numpy as np

from .geometry import Rejected


def distance(first, second):
    x,y,a = first
    u,v,b = second
    left,top = min(x,u),min(y,v)
    blank = np.ones((max(y+a.shape[0],v+b.shape[0])-top,
                     max(x+a.shape[1],u+b.shape[1])-left),np.uint8)
    blank[y-top:y-top+a.shape[0],x-left:x-left+a.shape[1]][a] = 0
    d = cv2.distanceTransform(blank,cv2.DIST_C,3)
    return int(d[v-top:v-top+b.shape[0],u-left:u-left+b.shape[1]][b].min())


def measure(trace, poses, pairs, masks, pixel, policy):
    records = trace["placements"]
    checks = []
    for k,j,relation,site,side,target in pairs:
        d = distance(masks[k],masks[j])
        if getattr(policy,relation) and d < 2:
            raise Rejected("unresolved "+relation)
        producer = records[k]["ports"][-1] if relation=="link" else pixel(site)
        visible = records[j]["base"] if not side else records[j]["ports"][0]
        if poses[j].glyph.name=="together":
            visible = pixel(poses[j].point(complex(*poses[j].glyph.metadata["bases"][side])))
        offset = float(np.linalg.norm(np.subtract(visible,pixel(site))))
        if relation in ("link","endpoint"):
            path = trace["paths"][poses[j].op]
            i = poses[j].index
            span = np.linalg.norm(np.subtract(path[i+1],path[i]))
            expected = span*policy.gap(relation,trace["pose_seed"],(poses[j].op,i+int(bool(side))))
            if relation=="link":
                expected /= 2
        else:
            stem = abs(poses[j].factor)*poses[j].glyph.metadata["stem_length_px"]*trace["unit_px"]
            expected = stem*policy.gap(relation,trace["pose_seed"],poses[j].op)
        if poses[j].glyph.name=="together":
            axis = -1j*poses[j].factor/abs(poses[j].factor)
            raw = [complex(*b) for b in poses[j].glyph.metadata["bases"]]
            sites = [s for _,jj,_,s,_,_ in pairs if jj==j]
            lift = [((s-poses[j].factor*z)/axis).real for s,z in zip(sites,raw,strict=True)]
            expected += (max(lift)-lift[side])*trace["unit_px"]
        checks.append(dict(source=k,consumer=j,target=target,relation=relation,site=pixel(site),
                           producer=producer,visible=visible,offset_px=offset,expected_px=float(expected),
                           residual_px=records[j]["residual_px"],distance=d))
    trace["bindings"] = checks
    trace["policy"] = policy
    bands = defaultdict(list)
    for j,p in enumerate(poses):
        if j:
            bands[int(p.op.split(".")[0])].append(j)
    stats = []
    previous = 0
    for r,ids in bands.items():
        bins = np.zeros(720,bool)
        radii, lengths = [], []
        for j in ids:
            x,y,mask = masks[j]
            yy,xx = np.nonzero(mask)
            z = xx+x+.5-640 + 1j*(yy+y+.5-640)
            axis = np.angle(z.mean())
            delta = np.angle(z*np.exp(-1j*axis))
            lo,hi = np.array([delta.min(),delta.max()])+axis
            bins[np.arange(int(np.floor(lo*360/np.pi)),int(np.ceil(hi*360/np.pi)))%720] = True
            radii.append(float(np.mean(abs(z))))
            if poses[j].glyph.name!="ch":
                lengths.append(abs(poses[j].factor)*poses[j].glyph.metadata["stem_length_px"]*trace["unit_px"])
        stage = trace["stages"][r]
        radius = float(np.mean(radii))
        gaps = np.diff(np.flatnonzero(np.tile(bins,2)))-1
        stats.append(dict(round=r,width=len(stage.instances[0].bindings),objects=len(ids),
                          outputs=sum(len(b.exports) for b in stage.instances),
                          occupancy=float(bins.mean()),max_gap_deg=float(gaps.max()/2),
                          radius=radius,pitch_stems=float((radius-previous)/np.mean(lengths))))
        previous = radius
    trace["bands"] = stats
