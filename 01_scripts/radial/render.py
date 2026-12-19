"""Render local alpha and OBB with the same affine map and audit contacts."""
from dataclasses import dataclass
import cv2
import numpy as np

from labeling.obb import format_yolo_obb_label
from .geometry import Rejected, audit, layout
from .glyphs import IDS, plan
from .program import construct

SIZE = 1280
MID = complex(SIZE / 2, SIZE / 2)


def xy(z):
    return [float(z.real), float(z.imag)]


@dataclass
class Result:
    png: bytes
    labels: str
    trace: dict


def render(program, style_seed, pose_seed, *, exact=False, fill=.89, policy=None):
    from .morph import Chart, Morph, compile_chart, ledger
    if isinstance(program,Chart):
        if not isinstance(policy,Morph):
            raise ValueError("Chart requires Morph")
        stages = compile_chart(program)
    else:
        stages = construct(program)
    if policy:
        from . import calibration, bindings, metrics
        glyphs = calibration.prototypes(stages, style_seed, policy)
        poses, anchors, paths = bindings.layout(program, stages, glyphs, pose_seed, policy, exact)
    else:
        glyphs = plan(stages, style_seed)
        poses, anchors, paths = layout(stages, glyphs, pose_seed, exact)
    boxes = [[pose.point(complex(x, y)) for x, y in pose.glyph.box] for pose in poses]
    radius = max(abs(z) for box in boxes for z in box)
    scale = fill * SIZE / (2 * radius)
    if not np.isfinite(scale) or scale <= 0:
        raise Rejected("invalid scale")

    def pixel(z):
        return xy(MID + scale * z)

    masks, intended = [], {}
    if policy:
        errors,pairs = bindings.audit(program,stages,poses,anchors,paths,scale,policy,pose_seed)
        for k,j,relation,site,side,target in pairs:
            intended.setdefault(j,{})[k] = site
    else:
        errors = audit(stages, poses, anchors, paths, scale)
    ink = np.zeros((SIZE, SIZE), np.uint8)
    owner = np.full_like(ink, -1, dtype=np.int32)
    labels, records, contacts = [], [], []
    ops = {op.id: op for s in stages for op in s.operations}
    sources = {}
    areas, hidden = [], []
    for j, (p, corners) in enumerate(zip(poses, boxes, strict=True)):
        g = p.glyph
        op = ops[p.op]
        box = np.array([pixel(z) for z in corners])
        if not np.isfinite(box).all() or box.min() < 0 or box.max() > SIZE:
            raise Rejected("bounds")
        if cv2.contourArea(box.astype(np.float32)) < 9:
            raise Rejected("tiny box")
        x, y = np.maximum(0, np.floor(box.min(0)).astype(int) - 2)
        u, v = np.minimum(SIZE, np.ceil(box.max(0)).astype(int) + 2)
        # OpenCV samples at integer pixel centers, OBBs use pixel edges.
        a = p.factor * scale
        b = MID + scale * p.point(.5 + .5j) - complex(x + .5, y + .5)
        matrix = np.array([[a.real, -a.imag, b.real], [a.imag, a.real, b.imag]])
        alpha = cv2.warpAffine(g.alpha, matrix, (int(u-x), int(v-y)), flags=cv2.INTER_LINEAR)
        mask = alpha >= 80
        area = int(mask.sum())
        if area < 20:
            raise Rejected("visibility")
        yy, xx = np.nonzero(mask)
        local = (xx + 1j * yy - b) / a + .5 + .5j
        low, high = g.box[0], g.box[2]
        if (local.real.min() < low[0] - 1 or local.real.max() > high[0] + 1
                or local.imag.min() < low[1] - 1 or local.imag.max() > high[1] + 1):
            raise Rejected("ink outside OBB")
        expected = {}
        if op.action == "bridge":
            if p.index:
                expected[j-1] = p.start
            else:
                expected[sources[op.inputs[0]]] = p.start
            if p.index == op.count - 1:
                expected[sources[op.inputs[1]]] = p.end
        elif op.inputs:
            expected[sources[op.inputs[0]]] = anchors[op.inputs[0]]
        if policy:
            masks.append((int(x),int(y),mask))
            expected = intended.get(j,{})
        region = owner[y:v, x:u]
        hits = region[mask]
        hidden.append(int((hits >= 0).sum()))
        areas.append(area)
        for k in np.unique(hits[hits >= 0]).tolist():
            both = hits == k
            count = int(both.sum())
            hidden[k] += count
            permitted = 0
            if k in expected:
                cx, cy = pixel(expected[k])
                distances = np.hypot(xx[both] + x + .5 - cx, yy[both] + y + .5 - cy)
                radius_px = max(3, scale * .09)
                if p.index and k == j - 1:
                    radius_px = max(radius_px, .13 * abs(a) * g.metadata["target_visible_px"])
                permitted = int((distances <= radius_px).sum())
            contacts.append((k, j, count, permitted))
            if count - permitted > max(2, .015 * min(area, areas[k])):
                raise Rejected(f"ink {records[k]['name']}+{g.name} round {op.id.split('.')[0]}")
        region[mask] = j
        tile = ink[y:v, x:u]
        np.maximum(tile, alpha, out=tile)
        if op.action != "bridge" or p.index == op.count // 2:
            for t in op.outputs:
                sources[t] = j
        labels.append(format_yolo_obb_label(IDS[g.name], box, SIZE, SIZE))
        records.append(dict(op=p.op, index=p.index, name=g.name, class_id=IDS[g.name],
                            prototype_seed=g.seed, box=box.tolist(), factor=xy(a),
                            base=pixel(p.origin), ports=[pixel(p.point(z)) for z in g.ports],
                            intended=list(expected), residual_px=errors[p.op, p.index]))
    visibility = min(1 - h / s for h, s in zip(hidden, areas))
    if visibility < .70:
        raise Rejected("occlusion")
    if len(labels) != sum(op.count if op.action == "bridge" else 1 for op in ops.values()):
        raise ValueError("glyph cardinality")
    trace = dict(program=program, stages=stages, style_seed=style_seed, pose_seed=pose_seed,
                 exact=exact, fill=fill, signature=program.signature, placements=records,
                 anchors=[dict(target=t, point=pixel(z), source=sources[t]) for t, z in anchors.items()],
                 paths={k: list(map(pixel, path)) for k, path in paths.items()},
                 prototypes={str(g.seed): g.metadata for g in glyphs.values()},
                 contacts=contacts, min_visibility=visibility, unit_px=scale)
    if policy:
        metrics.measure(trace,poses,pairs,masks,pixel,policy)
    if isinstance(program,Chart):
        trace["frontiers"] = ledger(stages)
        for p,rec in zip(poses,records):
            op = ops[p.op]
            if hasattr(p,"stage_length"):
                stem = p.glyph.metadata["stem_length_px"]
                nominal = policy.height(op)
                rec.update(nominal=nominal,stage=p.stage_length,intrinsic=stem,
                           fit=float(abs(p.factor)*stem/(nominal*p.stage_length)),
                           height_px=float(abs(p.factor)*stem*scale))
    ok, png = cv2.imencode(".png", 255 - ink, [cv2.IMWRITE_PNG_COMPRESSION, 2])
    if not ok:
        raise RuntimeError("PNG encoding")
    return Result(png.tobytes(), "\n".join(labels) + "\n", trace)
