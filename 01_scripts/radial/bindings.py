"""RAD-02 locus selection, planned offsets and independent port audit."""
from cmath import exp, phase
from math import pi, tau, sin, cos
from random import Random

from scene.seeds import derive_seed
from .calibration import SiteStitch
from .geometry import Pose, Rejected, arch, unit
from .glyphs import CENTER


def foundation(g, width):
    m = g.metadata
    if m.get("variant")=="magic":
        from .ports import magic_sites
        yield from magic_sites(m,len(g.ports))
        return
    rx = m["chain_prototype"]["width_px"]/2
    ry = m["chain_prototype"]["height_px"]/2
    for i in range(m["count"]):
        for j in range(width):
            angle = 2.05*((j+.5)/width-.5)
            yield CENTER + exp(1j*tau*i/m["count"])*(
                rx*sin(angle) - 1j*(m["centerline_radius_px"]+ry*cos(angle)))


def site_index(op, count):
    if isinstance(op, SiteStitch):
        return round((.10 + .80*op.site/(op.total-1))*(count-1))
    return count//2


def lip(p):
    m = p.glyph.metadata
    return p.point(CENTER - .5j*m["target_visible_px"]/m["aspect_ratio"])


def trim(policy, seed, op, i, span):
    # Each link contributes half its own length-based interior clearance.
    start = policy.gap("link" if i else "endpoint",seed,(op.id,i))
    end = policy.gap("link" if i+1<op.count else "endpoint",seed,(op.id,i+1))
    return span*start/(2 if i else 1), span*end/(2 if i+1<op.count else 1)


def layout(program, stages, glyphs, seed, policy, exact):
    rng = Random(derive_seed(seed,"pose"))
    angle = 0 if exact else rng.uniform(-pi,pi)
    anchors, paths, bars, links, poses = {}, {}, {}, {}, []
    width = getattr(program,"width",1)
    for r, stage in enumerate(stages):
        length = rng.uniform(.92,1.08)*policy.length
        rise = rng.uniform(.32,.60)
        aims = {}
        for block in stage.instances:
            axis = unit(sum(unit(anchors[t]) for t in block.bindings))
            if hasattr(stage.definition,"kind"):
                step = stage.definition
                width_in = len(block.bindings)
                extra = step.count-1 if step.kind=="expand" else 0
                for j,t in enumerate(block.bindings):
                    shift = extra if j>step.index else extra/2 if j==step.index else 0
                    share = (j+.5+shift)/(width_in+extra)-.5
                    guide = axis*exp(1j*share*tau/program.sectors)
                    aims[t] = guide if step.kind in ("work","expand","alternate") else unit(anchors[t])
                continue
            word = stage.definition.word
            for j,t in enumerate(block.bindings):
                frac = (sum(word[:j])+word[j]/2)/sum(word)-.5
                aims[t] = axis*exp(1j*frac*tau/program.sectors)
        for op in stage.operations:
            g = glyphs[op.id,0]
            if not r:
                radius = rng.uniform(.49,.66)+.25*(width-1)
                if hasattr(policy,"height"):
                    radius = max(radius,.56*width*program.sectors/6)
                factor = exp(1j*angle)*radius/abs(g.ports[0]-CENTER)
                p = Pose(op.id,0,g,factor,0j,0j)
                poses.append(p)
                anchors.update(zip(op.outputs,map(p.point,foundation(g,width)),strict=True))
                continue
            t = op.inputs[0]
            if op.action == "bridge":
                path = arch(bars[t][1],bars[op.inputs[1]][0],op.count,rise)
                paths[op.id] = path
                for i,(a,b) in enumerate(zip(path,path[1:])):
                    g = glyphs[op.id,i]
                    left,right = trim(policy,seed,op,i,b-a)
                    factor = (b-a-left-right)/(g.ports[0]-g.base)
                    p = Pose(op.id,i,g,factor,a+left,a,b)
                    poses.append(p)
                    links[op.id,i] = p
                anchors[op.outputs[0]] = lip(links[op.id,op.count//2])
                continue
            if op.action=="join":
                from .ports import join_pose
                p = join_pose(op,g,anchors,length*policy.height(op),policy,seed)
                p.stage_length = length
                poses.append(p)
                anchors[op.outputs[0]] = p.point(g.ports[0])
                continue
            site = anchors[t]
            aim = aims[t]
            if t.kind == "space":
                site = lip(links[t.origin,site_index(op,len(paths[t.origin])-1)])
                aim = unit(site)
            if stage.definition.links:
                aim = unit(site)
            turn = phase((aim*(abs(site)+length)-site)/site)
            heading = unit(site)*exp(1j*max(-.46,min(.46,turn)))
            jitter = 1 if exact else Random(derive_seed(seed,op.id)).uniform(.97,1.03)
            stem = length*jitter
            if hasattr(policy,"height"):
                stem *= policy.height(op)
            relation = "foundation" if t.kind=="site" else t.kind
            gap = policy.gap("picot" if op.action=="picot" else relation,seed,op.id)
            base = site + unit(site)*gap*stem
            factor = 1j*heading*stem/g.metadata["stem_length_px"]
            p = Pose(op.id,0,g,factor,base,site)
            p.stage_length = length
            poses.append(p)
            for target,port in zip(op.outputs,g.ports,strict=True):
                anchors[target] = p.point(port)
                if op.action=="stitch":
                    half = factor*g.metadata["bar_length_px"]/2
                    bars[target] = anchors[target]-half,anchors[target]+half
        points = [anchors[t] for block in stage.instances for t in block.exports]
        if points:
            turns = [phase(b/a) for a,b in zip(points,points[1:]+points[:1])]
            if min(turns)<=0 or abs(sum(turns)-tau)>1e-7:
                raise Rejected("angular order")
    return poses,anchors,paths


def audit(program, stages, poses, anchors, paths, scale, policy, seed):
    by_key = {(p.op,p.index):j for j,p in enumerate(poses)}
    errors, pairs = {}, []
    def check(j, delta):
        p = poses[j]
        error = float(abs(delta)*scale)
        if error > .25:
            raise Rejected("misaligned binding")
        errors[p.op,p.index] = max(error,errors.get((p.op,p.index),0))

    for stage in stages:
        for op in stage.operations:
            j = by_key[op.id,0]
            p = poses[j]
            if op.action=="bridge":
                path = paths[op.id]
                for side,sign in [(0,1),(-1,-1)]:
                    t = op.inputs[side]
                    k = by_key[t.origin,0]
                    post = poses[k]
                    tip = anchors[t]+sign*post.factor*post.glyph.metadata["bar_length_px"]/2
                    idx = j if side==0 else j+op.count-1
                    check(idx,path[side]-tip)
                    pairs.append((k,idx,"endpoint",tip,side,t))
                for i in range(op.count):
                    link = poses[j+i]
                    a,b = path[i:i+2]
                    left,right = trim(policy,seed,op,i,b-a)
                    check(j+i,link.point(link.glyph.base)-a-left)
                    check(j+i,link.point(link.glyph.ports[0])-b+right)
                    if i:
                        pairs.append((j+i-1,j+i,"link",a,0,None))
                check(j,anchors[op.outputs[0]]-lip(poses[j+op.count//2]))
                continue
            ports = p.glyph.ports
            if not op.inputs:
                ports = foundation(p.glyph,getattr(program,"width",1))
            for t,z in zip(op.outputs,ports,strict=True):
                check(j,anchors[t]-p.point(z))
            if op.action=="join":
                bases = p.glyph.metadata["bases"]
                normal = -1j*unit(p.factor)
                offsets = []
                for index,t in enumerate(op.inputs):
                    site = anchors[t]
                    delta = (p.point(complex(*bases[index]))-site)/normal
                    offsets.append(delta.real)
                    check(j,delta.imag)
                    pairs.append((by_key[t.origin,0],j,"top",site,index,t))
                stem = abs(p.factor)*p.glyph.metadata["stem_length_px"]
                check(j,min(offsets)-policy.gap("top",seed,op.id)*stem)
                if max(offsets)>.62*stem:
                    raise Rejected("join offset")
                continue
            if op.inputs:
                t = op.inputs[0]
                relation = "foundation" if t.kind=="site" else t.kind
                if op.action=="picot":
                    relation = "picot"
                k = by_key[t.origin,0]
                site = anchors[t]
                if relation=="space":
                    k += site_index(op,len(paths[t.origin])-1)
                    site = lip(poses[k])
                offset = policy.gap(relation,seed,op.id)*abs(p.factor)*p.glyph.metadata["stem_length_px"]
                check(j,p.start-site)
                check(j,p.point(p.glyph.base)-site-unit(site)*offset)
                pairs.append((k,j,relation,site,0,t))
    return errors,pairs
