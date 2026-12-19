"""Opt-in RAD-02 controls, population schedules and prototype scopes."""
from dataclasses import dataclass, replace
from functools import lru_cache
from random import Random
from hashlib import sha256
from pathlib import Path

from scene.seeds import derive_seed
from .core import Motif, Operation, require
from .glyphs import CONFIG, prototype, load_sampling_config
from .program import Options, Program, sample


@dataclass(frozen=True)
class Policy:
    scope: str = "round"
    stroke: float | None = None
    foundation: float = .11
    top: float = .12
    space: float = .12
    endpoint: float = .18
    link: float = 0
    variation: float = .08
    local: float = .03
    length: float = 1
    width: tuple = (1, 2, 3)
    growth: tuple = (1, 2)
    bindings: tuple = ("crown", "distributed")
    symbols: str = "06_configs/symbol_sampling.yaml"

    def __post_init__(self):
        require(self.scope in ("scene","round","definition","instance","glyph"), "scope")
        require(self.stroke is None or 1.4 <= self.stroke <= 2.2, "stroke")
        for field in ("foundation","top","space","endpoint","link"):
            x = getattr(self, field)
            require(x == 0 or .07 <= x <= .24, field)
        require(0 <= self.variation <= .2 and 0 <= self.local <= .1
                and .85 <= self.length <= 1.15, "variation or length")
        for name in ("width","growth","bindings"):
            values = getattr(self, name)
            require(values and all(v in getattr(Policy,name) for v in values), name)

    @property
    def path(self):
        return CONFIG.parent / self.symbols

    def gap(self, relation, seed, key):
        def multiplier(amount, *parts):
            return 1 + Random(derive_seed(seed, "gap", *parts)).uniform(-amount, amount)
        return getattr(self, relation) * multiplier(self.variation) * multiplier(self.local, key)


@dataclass(frozen=True)
class Calibrated(Program):
    width: int = 1
    distributed: bool = False

    @property
    def signature(self):
        return "r2-" + super().signature


@dataclass(frozen=True)
class SiteStitch(Operation):
    site: int
    total: int


def solid(n, width, growth, stitches):
    rounds = []
    for j, stitch in enumerate(stitches):
        word = [1] * width
        if j and j < len(stitches)-1:
            for k in range(min(width, growth)):
                word[(j + k * width // growth) % width] = 2
        rounds.append(Motif("top" if j else "site", stitch, tuple(word)))
        width = sum(word)
    return Calibrated(n, tuple(rounds), len(rounds[0].word))


def draw(seed, options, policy):
    family, p = sample(seed, options)
    rng = Random(derive_seed(seed, "population"))
    if family == "solid":
        return family, solid(p.sectors, rng.choice(policy.width), rng.choice(policy.growth),
                             [m.stitch for m in p.rounds] + [rng.choice(options.stitches)])
    rounds = list(p.rounds)
    distributed = False
    if family in ("open","composed") and rng.choice(policy.bindings) == "distributed":
        i = next(i for i,m in enumerate(rounds) if m.accepts == "space")
        k = rounds[i].word[0]
        if k == 1:
            k = rng.choice(options.groups)
            rounds[i] = replace(rounds[i], word=(k,))
            for j in range(i+1,len(rounds)):
                rounds[j] = replace(rounds[j], word=(1,)*k)
        if i == len(rounds)-1:
            rounds.append(Motif("top",rng.choice(options.stitches),(1,)*k))
        distributed = True
    return family, Calibrated(p.sectors,tuple(rounds),1,distributed)


@lru_cache(maxsize=4)
def load(path, symbol_hash, ontology_hash):
    return load_sampling_config(ontology_path=CONFIG/"ontology.yaml", sampling_path=path)


def sampler(policy):
    return load(policy.path, sha256(policy.path.read_bytes()).digest(),
                sha256((CONFIG/"ontology.yaml").read_bytes()).digest())


def prototypes(stages, seed, policy):
    cfg = sampler(policy)
    cache, result = {}, {}
    for r, stage in enumerate(stages):
        for op in stage.operations:
            for i in range(op.count if op.action == "bridge" else 1):
                scope = {"scene": "all", "round": r, "definition": stage.definition,
                         "instance": ".".join(op.id.split(".")[:2]),
                         "glyph": (op.id, i)}[policy.scope]
                key = derive_seed(seed,"glyph",scope,op.action,op.stitch,op.count)
                if key not in cache:
                    cache[key] = prototype(op,key,policy.stroke,cfg,hasattr(policy,"height"))
                result[op.id,i] = cache[key]
    return result
