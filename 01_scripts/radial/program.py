"""Radial grammar in a canonical sector frame."""
from dataclasses import asdict, dataclass
import hashlib
import json
from random import Random

from scene.seeds import derive_seed
from .core import Instance, Motif, Operation, Stage, Target, require, validate_order

FAMILIES = ("solid", "fan", "open", "composed")
STITCHES = ("hdc", "dc", "tr")


@dataclass(frozen=True)
class Options:
    families: tuple = FAMILIES
    sectors: tuple = (5, 6, 7, 8)
    stitches: tuple = STITCHES
    groups: tuple = (2, 3, 4)
    links: tuple = (5, 7, 9)
    extra: tuple = (0, 1, 2)
    expansions: tuple = ("all", "left", "right")
    bridge_sites: tuple = (0, 1)

    def __post_init__(self):
        for name, values in vars(self).items():
            allowed = getattr(type(self), name)
            require(values and all(v in allowed and type(v) is type(allowed[0])
                                   for v in values), f"unsupported {name}")


@dataclass(frozen=True)
class Program:
    sectors: int
    rounds: tuple[Motif, ...]

    @property
    def signature(self):
        # Every sector is identical. Its first foundation link fixes the
        # internal ordering of descendants. No azimuth or start index.
        return hashlib.sha256(json.dumps(asdict(self), sort_keys=True).encode()).hexdigest()


def sample(seed, options=Options()):
    rng = Random(derive_seed(seed, "construction"))
    pick = rng.choice
    family = pick(options.families)
    sectors = pick(options.sectors)
    rounds = []
    width = 1

    def add(word, links=0):
        nonlocal width
        kind = "site" if not rounds else "space" if rounds[-1].links else "top"
        rounds.append(Motif(kind, pick(options.stitches), tuple(word), links))
        width = 1 if links else sum(word)

    add([1])
    if family in ("solid", "composed"):
        add([2])
        if family == "solid" or rng.getrandbits(1):
            add({"left": (2, 1), "right": (1, 2), "all": (2, 2)}[pick(options.expansions)])
    if family == "fan":
        add([pick(options.groups)])
    if family in ("open", "composed"):
        if family == "open" and rng.getrandbits(1):
            add([2])
        site = pick(options.bridge_sites) % width
        add([int(i == site) for i in range(width)], pick(options.links))
        add([pick(options.groups)] if family == "composed" or rng.getrandbits(1) else [1])
    for _ in range(pick(options.extra) + int(family in ("fan", "composed"))):
        add([1] * width)
    return family, Program(sectors, tuple(rounds))


def reference(name):
    paths = {
        "P0": [(1,), (2,), (2, 2), (1, 1, 1, 1)],
        "P1": [(1,), (3,), (1, 1, 1)],
        "P2": [(1,), (2,), (1, 0), (1,)],
        "P3": [(1,), (2,), (1, 2), (0, 1, 0), (3,), (1, 1, 1)],
    }
    rounds = []
    for word in paths[name]:
        kind = "site" if not rounds else "space" if rounds[-1].links else "top"
        rounds.append(Motif(kind, "dc", word, 7 if 0 in word else 0))
    return Program(8 if name == "P0" else 6, tuple(rounds))


def construct(program):
    def operation(key, action, inputs, stitch, count, kind):
        ports = 1 if action == "bridge" else count
        return Operation(key, action, inputs, tuple(Target(key, j, kind)
                         for j in range(ports)), stitch, count)

    n = program.sectors
    ring = operation("ring", "foundation", (), "ch", n, "site")
    width = getattr(program,"width",1)
    if width > 1:
        ring = Operation("ring","foundation",(),tuple(Target("ring",i,"site")
                         for i in range(n*width)),"ch",n)
    stages = [Stage(None, (ring,), (), (), ("ring", "ring"))]
    frontier = ring.outputs
    for r, motif in enumerate(program.rounds, 1):
        size = len(motif.word)
        require(size and len(frontier) == n * size, "incompatible width")
        ops, skipped, blocks = [], [], []
        for i in range(n):
            key = f"{r}.{i}"
            inputs = frontier[i * size:(i + 1) * size]
            members = []
            for j, (target, count) in enumerate(zip(inputs, motif.word, strict=True)):
                if count == 0:
                    skipped.append(target)
                    continue
                if target.kind == "space" and getattr(program,"distributed",False):
                    from .calibration import SiteStitch
                    for site in range(count):
                        oid = f"{key}.{j}.{site}"
                        op = SiteStitch(oid,"stitch",(target,),(Target(oid,0,"top"),),
                                        motif.stitch,1,site,count)
                        ops.append(op)
                        members.append(op)
                    continue
                action = "group" if count > 1 else "stitch"
                op = operation(f"{key}.{j}", action, (target,), motif.stitch, count, "top")
                ops.append(op)
                members.append(op)
            require(members, "empty motif")
            blocks.append((key, inputs, members))
        instances = []
        # Two passes keep the closing bridge causal, including its far endpoint.
        for i, (key, inputs, members) in enumerate(blocks):
            exports = tuple(t for op in members for t in op.outputs)
            if motif.links:
                other = blocks[(i + 1) % n][2][0].outputs[0]
                bridge = operation(key + ".arch", "bridge", (exports[0], other),
                                   "ch", motif.links, "space")
                ops.append(bridge)
                members.append(bridge)
                exports = bridge.outputs
            instances.append(Instance(key, inputs, tuple(m.id for m in members), exports))
        stages.append(Stage(motif, tuple(ops), tuple(instances), tuple(skipped),
                            (ops[-1].id, ops[0].id)))
        frontier = tuple(t for block in instances for t in block.exports)
    validate(program, stages)
    return tuple(stages)


def validate(program, stages):
    validate_order(stages)
    n = program.sectors
    require(n in Options.sectors and len(stages) == len(program.rounds) + 1 > 1, "program")
    ring, = stages[0].operations
    frontier = ring.outputs
    width = getattr(program,"width",1)
    require(width in (1,2,3), "foundation width")
    distributed = getattr(program,"distributed",False)
    if distributed:
        require(any(m.accepts=="space" for m in program.rounds[:-1]),"distributed continuation")
    require(ring == Operation("ring", "foundation", (), tuple(Target("ring", i, "site")
            for i in range(n*width)), "ch", n) and stages[0].definition is None
            and not stages[0].instances and not stages[0].skipped, "foundation")
    seen = set()
    for m, stage in zip(program.rounds, stages[1:], strict=True):
        require(stage.definition == m and m.stitch in STITCHES and
                len(stage.instances) == n and len(frontier) == n * len(m.word)
                and all(t.kind == m.accepts for t in frontier), "transition")
        if m.links:
            require(m.accepts == "top" and m.links in Options.links and
                    sum(m.word) == 1 and min(m.word) >= 0, "bridge pattern")
        else:
            require(all(k in (1, 2, 3, 4) for k in m.word), "unsupported multiplicity")
        posts, arches, skips, outputs = [], [], [], []
        by_id = {op.id: op for op in stage.operations}
        for i, inst in enumerate(stage.instances):
            require(inst.id not in seen, "duplicate instance")
            seen.add(inst.id)
            start = i * len(m.word)
            require(inst.bindings == frontier[start:start + len(m.word)], "binding")
            keys = iter(inst.members)
            tops = []
            for target, k in zip(inst.bindings, m.word, strict=True):
                if not k:
                    skips.append(target)
                    continue
                if distributed and target.kind == "space":
                    from .calibration import SiteStitch
                    require(k in (2,3,4), "distributed size")
                    for index in range(k):
                        op = by_id.get(next(keys,None))
                        require(isinstance(op,SiteStitch) and op.site == index and op.total == k
                                and op.inputs == (target,) and op.action == "stitch"
                                and op.count == 1 and op.stitch == m.stitch and
                                op.outputs == (Target(op.id,0,"top"),), "distributed binding")
                        posts.append(op)
                        tops.extend(op.outputs)
                    continue
                op = by_id.get(next(keys, None))
                require(op and op.inputs == (target,) and op.stitch == m.stitch
                        and op.action == ("stitch" if k == 1 else "group")
                        and len(op.outputs) == op.count == k
                        and all(t.kind == "top" for t in op.outputs), "stitch contract")
                posts.append(op)
                tops.extend(op.outputs)
            if m.links:
                arch = by_id.get(next(keys, None))
                require(arch and arch.action == "bridge" and arch.stitch == "ch"
                        and arch.count == m.links and len(arch.outputs) == 1
                        and arch.outputs[0].kind == "space", "bridge contract")
                arches.append(arch)
                tops = arch.outputs
            require(not list(keys) and tuple(tops) == inst.exports, "motif exports")
            outputs.extend(tops)
        for i, op in enumerate(arches):
            require(op.inputs == posts[i].outputs + posts[(i + 1) % n].outputs, "endpoints")
        require(tuple(posts + arches) == stage.operations and tuple(skips) == stage.skipped,
                "traversal")
        frontier = tuple(outputs)
    require(frontier[0].kind == "top", "missing infill")
