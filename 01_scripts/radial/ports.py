"""Additional RAD-03 local ports and shape-preserving convergence fit."""
from math import floor
from .geometry import unit, Rejected, Pose
from .glyphs import CENTER
from generation.instructive.ring import _canonical_magic_geometry, _MAGIC_TURNS


def magic_sites(m, count):
    """Sample the actual cubic centerline on its final revolution."""
    start, curves, (x0,x1,y0,y1), _ = _canonical_magic_geometry()
    center = complex((x0+x1)/2,(y0+y1)/2)
    for i in range(count):
        u = len(curves)*(1-(1-(i+.5)/count)/_MAGIC_TURNS)
        j = floor(u)
        t = u-j
        a = complex(*(curves[j-1][-1] if j else start))
        b,c,d = map(lambda z:complex(*z),curves[j])
        point = (1-t)**3*a+3*t*(1-t)**2*b+3*t*t*(1-t)*c+t**3*d
        yield CENTER+(point-center)*m["centerline_width_px"]/(x1-x0)


def join_pose(op,g,anchors,length,policy,seed):
    sites = [anchors[t] for t in op.inputs]
    bases = [complex(*b) for b in g.metadata["bases"]]
    factor = (sites[-1]-sites[0])/(bases[-1]-bases[0])
    stem = abs(factor)*g.metadata["stem_length_px"]
    if not .50 <= stem/length <= 1.85:
        raise Rejected("join fit")
    normal = -1j*unit(factor)
    if (normal/unit(sum(sites))).real < .85:
        raise Rejected("join direction")
    # Translate the entire fan outward. Middle base of a triple dips
    # inward, so the outside two receive additional axial clearance.
    heights = [((site-sites[0]-factor*(b-bases[0]))/normal).real
               for site,b in zip(sites,bases,strict=True)]
    lift = max(heights)+policy.gap("top",seed,op.id)*stem
    if lift > .62*stem:
        raise Rejected("join lift")
    return Pose(op.id,0,g,factor,sites[0]+normal*lift,sites[0])
