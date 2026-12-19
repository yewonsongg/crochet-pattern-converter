"""Similarity transforms in image coordinates. Positive angles run clockwise."""
from cmath import exp, phase
from dataclasses import dataclass
from math import pi, sin, tau
from random import Random

from scene.seeds import derive_seed
from .glyphs import CENTER, Glyph


class Rejected(Exception):
    """A bounded realization failure, never an invitation to change topology."""


@dataclass
class Pose:
    op: str
    index: int
    glyph: Glyph
    factor: complex
    origin: complex
    start: complex
    end: complex | None = None

    def point(self, z):
        return self.origin + self.factor * (z - self.glyph.base)


def unit(z):
    return z / abs(z)


def arch(a, b, count, rise):
    """A polar arch sampled at equal angle, with exact post bar endpoints."""
    angle = phase(b / a)
    if not 0 < angle < pi:
        raise Rejected("bridge order")
    path = [a]
    for i in range(1, count):
        t = i / count
        radius = (1 - t) * abs(a) + t * abs(b) + rise * sin(pi * t)
        path.append(unit(a) * exp(1j * t * angle) * radius)
    return path + [b]


def layout(stages, glyphs, pose_seed, exact=False):
    rng = Random(derive_seed(pose_seed, "pose"))
    angle = 0 if exact else rng.uniform(-pi, pi)
    anchors, bars, paths, poses = {}, {}, {}, []
    for r, stage in enumerate(stages):
        length = rng.uniform(.92, 1.08)
        rise = rng.uniform(.32, .60)
        directions = {}
        if r:
            # Aim each block at equal angular shares of its own sector.
            # Use its actual input bisector, including the phase inherited
            # from off-centre bridge selections.
            for block in stage.instances:
                axis = unit(sum(unit(anchors[t]) for t in block.bindings))
                m = stage.definition
                offset = 0
                for t, k in zip(block.bindings, m.word):
                    if k:
                        fraction = (offset + k / 2) / sum(m.word) - .5
                        directions[t] = axis * exp(1j * fraction * tau / len(stage.instances))
                        offset += k
        for op in stage.operations:
            g = glyphs[op.id]
            if op.action == "bridge":
                left, right = op.inputs
                path = arch(bars[left][1], bars[right][0], op.count, rise)
                paths[op.id] = path
                for i, (a, b) in enumerate(zip(path, path[1:])):
                    factor = (b - a) / (g.ports[0] - g.base)
                    poses.append(Pose(op.id, i, g, factor, a, a, b))
                    if i == op.count // 2:
                        # One addressable point on the outer lip of the span.
                        h = abs(b - a) / (2 * g.metadata["aspect_ratio"])
                        anchors[op.outputs[0]] = (a + b) / 2 - 1j * unit(b - a) * h
                continue
            if not r:
                base = 0j
                factor = exp(1j * angle) * rng.uniform(.49, .66) / abs(g.ports[0] - CENTER)
            else:
                base = anchors[op.inputs[0]]
                jitter = 1 if exact else Random(derive_seed(pose_seed, op.id)).uniform(.97, 1.03)
                aim = directions[op.inputs[0]]
                if stage.definition.links:
                    aim = unit(base)
                turn = phase((aim * (abs(base) + length) - base) / base)
                heading = unit(base) * exp(1j * max(-.46, min(.46, turn)))
                factor = 1j * heading * length * jitter / g.metadata["stem_length_px"]
            pose = Pose(op.id, 0, g, factor, base, base)
            poses.append(pose)
            for target, port in zip(op.outputs, g.ports, strict=True):
                anchors[target] = pose.point(port)
                if op.action == "stitch":
                    half = factor * g.metadata["bar_length_px"] / 2
                    bars[target] = anchors[target] - half, anchors[target] + half
        ordered = [anchors[t] for block in stage.instances for t in block.exports]
        if ordered:
            turns = [phase(b / a) for a, b in zip(ordered, ordered[1:] + ordered[:1])]
            if min(turns) <= 0 or abs(sum(turns) - tau) > 1e-7:
                raise Rejected(f"angular order round {r}")
    return poses, anchors, paths


def audit(stages, poses, anchors, paths, scale):
    """Reconstruct contact expectations from producers, independently of pose origins."""
    by_op = {}
    for pose in poses:
        by_op.setdefault(pose.op, []).append(pose)
    errors = {}
    for stage in stages:
        for op in stage.operations:
            group = by_op.pop(op.id)
            if op.action != "bridge":
                pose, = group
                base = anchors[op.inputs[0]] if op.inputs else 0j
                errors[op.id, 0] = max(
                    abs(base - pose.point(pose.glyph.base)),
                    *(abs(anchors[t] - pose.point(z)) for t, z in
                      zip(op.outputs, pose.glyph.ports, strict=True)))
                continue
            path = paths[op.id]
            if len(group) != op.count or len(path) != op.count + 1:
                raise ValueError("link count")
            for index, pose in enumerate(group):
                if pose.index != index:
                    raise ValueError("link order")
                errors[op.id, index] = max(abs(pose.point(pose.glyph.base) - path[index]),
                                           abs(pose.point(pose.glyph.ports[0]) - path[index+1]))
            for i, target, sign in [(0, op.inputs[0], 1), (-1, op.inputs[1], -1)]:
                post = next(p for p in poses if p.op == target.origin)
                tip = anchors[target] + sign * post.factor * post.glyph.metadata["bar_length_px"] / 2
                key = op.id, group[i].index
                errors[key] = max(errors[key], abs(path[i] - tip))
            mid = op.count // 2
            crown = group[mid]
            h = crown.glyph.metadata["target_visible_px"] / (2 * crown.glyph.metadata["aspect_ratio"])
            lip = crown.point(CENTER - 1j * h)
            key = op.id, mid
            errors[key] = max(errors[key], abs(lip - anchors[op.outputs[0]]))
    if by_op or max(errors.values()) * scale > .25:
        raise Rejected("anchor")
    return {k: float(v * scale) for k, v in errors.items()}
