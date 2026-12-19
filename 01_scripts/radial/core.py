"""Construction records. Tuple order is production order, independent of drawing."""
from dataclasses import dataclass


@dataclass(frozen=True)
class Target:
    origin: str
    port: int
    kind: str


@dataclass(frozen=True)
class Operation:
    id: str
    action: str
    inputs: tuple[Target, ...]
    outputs: tuple[Target, ...]
    stitch: str
    count: int


@dataclass(frozen=True)
class Motif:
    """Consume an ordered block. Zero skips, positive entries share one input.

    links > 0 joins the produced post to the next instance's post and
    exports one space in place of the post.
    """
    accepts: str
    stitch: str
    word: tuple[int, ...]
    links: int = 0


@dataclass(frozen=True)
class Instance:
    id: str
    bindings: tuple[Target, ...]
    members: tuple[str, ...]
    exports: tuple[Target, ...]


@dataclass(frozen=True)
class Stage:
    definition: Motif | None
    operations: tuple[Operation, ...]
    instances: tuple[Instance, ...]
    skipped: tuple[Target, ...]
    closure: tuple[str, str]


def require(condition, message):
    if not condition:
        raise ValueError(message)


def validate_order(stages):
    available = set()
    ids = set()
    for stage in stages:
        ops = stage.operations
        require(ops and stage.closure == (ops[-1].id, ops[0].id), "closure")
        for op in ops:
            require(op.id not in ids, "duplicate operation")
            ids.add(op.id)
            require(all(t in available for t in op.inputs), "unavailable input")
            for index, target in enumerate(op.outputs):
                require(target == Target(op.id, index, target.kind), "output lineage")
                available.add(target)
