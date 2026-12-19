"""The only construction-to-ontology boundary."""
from dataclasses import dataclass
from functools import lru_cache
from pathlib import Path

import cv2
import numpy as np

from generation.core.models import GenerationConfig
from generation.core.sampling import load_sampling_config
from generation.registry import COMPOSITE_GENERATORS, GENERATOR_REGISTRY
from labeling.obb import upright_obb_from_alpha
from rasterization.svg import rasterize_svg
from scene.seeds import derive_seed
from .core import require

CONFIG = Path(__file__).resolve().parents[2] / "06_configs"
IDS = {"sc":2,"dtr":6,"together":7,"ch3picot":12,"ch": 0, "hdc": 3, "dc": 4, "tr": 5, "increase": 8, "ring": 13}
CENTER = 128 + 128j


@lru_cache(maxsize=1)
def sampling():
    return load_sampling_config(ontology_path=CONFIG / "ontology.yaml",
                                sampling_path=CONFIG / "symbol_sampling.yaml")


@dataclass
class Glyph:
    seed: int
    name: str
    metadata: dict
    alpha: np.ndarray
    box: np.ndarray
    base: complex
    ports: tuple[complex, ...]


def mapping(op):
    if op.action=="join":
        return ("compound","together"), dict(count=op.count,stitch=op.stitch)
    if op.action=="picot":
        return ("compound","ch3picot"), {}
    if op.action=="foundation" and op.stitch=="magic":
        return ("instructive","ring"), dict(variant="magic")
    if op.action == "foundation":
        return ("instructive", "ring"), dict(variant="chain", count=op.count)
    if op.action == "group":
        return ("compound", "increase"), dict(chain_presence=False, count=op.count,
                                              stitch=op.stitch)
    if op.action == "bridge":
        return ("primitive", "ch"), dict(shape="oval")
    require(op.action == "stitch" and op.stitch in ("dc", "hdc", "tr","sc","dtr"), "mapping")
    return ("primitive", op.stitch), {}


def prototype(op, seed, stroke, cfg=None, compact=False):
    key, overrides = mapping(op)
    cfg = cfg or sampling()
    rng = np.random.default_rng(seed)
    params = cfg.sample(*key, rng, seed=seed, overrides=overrides if stroke is None else dict(overrides, stroke_width=stroke))
    values = (cfg.realize_components(*key, params, rng)
              if key in COMPOSITE_GENERATORS else params)
    size = {"ch": 80, "ring": 190, "sc": 106}.get(key[1], 165)
    if compact and key[1] in ("hdc","dc","tr","dtr","ch"):
        size = 73 if key[1]=="ch" else 128
    obj = GENERATOR_REGISTRY[key](cfg.resolve(*key), values, GenerationConfig(256, 256, size))
    m = obj.metadata
    m["sample"] = params.as_dict()
    m["conditions"] = params.provenance.overrides
    require(obj.class_id == IDS[key[1]] and obj.class_name == key[1], "class mismatch")
    alpha = cv2.imdecode(np.frombuffer(rasterize_svg(obj.svg), np.uint8), -1)[:, :, 3].copy()
    box = upright_obb_from_alpha(alpha)
    require(box.min() > 0 and box.max() < 256, "local clipping")
    if key[1]=="sc":
        m.update(stem_length_px=size,bar_length_px=0)
    if op.action=="join":
        pl = m["placements"]
        m["bases"] = [v["base_px"] for v in pl]
        require(len(pl)==m["count"]==op.count and m["stitch"]==op.stitch
                and len({tuple(v["top_px"]) for v in pl})==1 and
                all(a[0]<b[0] for a,b in zip(m["bases"],m["bases"][1:])), "joined ports")
        base,ports = complex(*m["bases"][0]),(complex(*pl[0]["top_px"]),)
    elif op.action=="picot":
        closure = m["closure_placement"]
        require(len(m["chain_placements"])==3,"picot")
        base = complex(CENTER.real,m["centerline_bounds_px"][3])
        ports = ()
        m["stem_length_px"] = base.imag-box[0,1]
    elif op.action=="foundation" and op.stitch=="magic":
        from .ports import magic_sites
        base,ports = CENTER,tuple(magic_sites(m,len(op.outputs)))
    elif op.action == "group":
        placements = m["placements"]
        base = complex(*placements[0]["base_px"])
        ports = tuple(complex(*p["top_px"]) for p in placements)
        require(m["stitch"] == op.stitch and m["count"] == len(ports) == op.count
                and not m["chain_presence"] and all(complex(*p["base_px"]) == base
                for p in placements) and all(a.real < b.real for a, b in zip(ports, ports[1:])),
                "compound mismatch")
    elif op.action == "foundation":
        require(m["count"] == op.count, "ring mismatch")
        radius = m["centerline_radius_px"] + m["chain_prototype"]["height_px"] / 2
        base = CENTER
        ports = tuple(CENTER - 1j * radius * np.exp(2j * np.pi * i / op.count)
                      for i in range(op.count))
    elif op.action == "bridge":
        base, ports = CENTER - size / 2, (CENTER + size / 2,)
    else:
        half = 0.5j * m["stem_length_px"]
        base, ports = CENTER + half, (CENTER - half,)
    return Glyph(seed, key[1], m, alpha, box, base, ports)


def plan(stages, style_seed):
    stroke = np.random.default_rng(derive_seed(style_seed, "stroke")).uniform(1.45, 2.15)
    result = {}
    for r, stage in enumerate(stages):
        shared = {}
        for op in stage.operations:
            k = op.action, op.stitch, op.count
            if k not in shared:
                shared[k] = prototype(op, derive_seed(style_seed, "glyph", r, *k), stroke)
            result[op.id] = shared[k]
    return result
