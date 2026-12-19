"""RAD-03 construction recipes and their ordered sector expansion."""
from dataclasses import asdict, dataclass
from hashlib import sha256
from random import Random
import json

from scene.seeds import derive_seed
from .calibration import Policy, SiteStitch
from .core import Operation, Target, Instance, Stage, require, validate_order

CLASSES = ("sc","hdc","dc","tr","dtr")


@dataclass(frozen=True)
class Morph(Policy):
    width: tuple = (1,2)
    top: float = .17
    endpoint: float = .21
    foundation: float = .18
    space: float = .16
    foundations: tuple = ("chain","magic")
    cycles: tuple = (1,2)
    retain: tuple = (False,True)
    contract: tuple = (False,True)
    mixed: tuple = (False,True)
    edges: tuple = ("plain","first","alternate")
    vocabulary: tuple = CLASSES
    heights: tuple = (.53,.84,1.,1.14,1.32)
    picot_size: float = .61
    picot: float = .23

    def __post_init__(self):
        # Validate RAD-02 controls against their own supports.
        from dataclasses import fields
        Policy(**{f.name:getattr(self,f.name) for f in fields(Policy)})
        for key in ("width","foundations","cycles","retain","contract","mixed","edges","vocabulary"):
            values = getattr(self,key)
            allowed = getattr(Morph,key)
            require(values and all(type(v)==type(allowed[0]) and v in allowed for v in values),key)
        require(len(self.heights)==5 and .4<=self.heights[0] and self.heights[-1]<=1.6
                and all(a<b for a,b in zip(self.heights,self.heights[1:])), "height order")
        require(self.picot==0 or .07<=self.picot<=.24,"picot gap")
        require(.45<=self.picot_size<=.8,"picot size")

    def height(self,op):
        return self.picot_size if op.action=="picot" else self.heights[CLASSES.index(op.stitch)]


@dataclass(frozen=True)
class Step:
    kind: str
    stitch: str = "dc"
    count: int = 1
    mode: str = ""
    index: int = 0

    @property
    def links(self):
        return self.count if self.kind=="bridge" else 0


@dataclass(frozen=True)
class Chart:
    sectors: int
    width: int
    foundation: str
    rounds: tuple[Step,...]

    @property
    def signature(self):
        data = asdict(self)
        if self.rounds[-1].kind=="picot":
            # Both patterns select just the first site at widths one and two.
            block = compile_chart(self)[-1].instances[0]
            if len(block.bindings)<=2:
                data["rounds"][-1]["mode"]="first"
        return "r3-"+sha256(json.dumps(data,sort_keys=True).encode()).hexdigest()


def draw(seed,options,policy):
    pick = Random(derive_seed(seed,"morphology")).choice
    family = pick(options.families)
    n,w = pick(options.sectors),pick(policy.width)
    variant = pick(policy.foundations)
    stitch = lambda: pick(policy.vocabulary)
    tall = lambda: pick(options.stitches)
    rounds = [Step("work",stitch())]
    size = w
    if family!="open":
        k = pick(options.groups)
        rounds.append(Step("expand",tall(),k,index=pick(range(size))))
        size += k-1
        if k<=3 and pick(policy.contract):
            rounds.append(Step("join",tall(),k,index=rounds[-1].index))
            size -= k-1
            rounds.append(Step("work",stitch()))
    if family=="solid":
        rounds.append(Step("expand",tall(),2,index=pick(range(size))))
        size += 1
    if family in ("open","composed"):
        cycles = pick(policy.cycles)
        for cycle in range(cycles):
            retain = pick(policy.retain)
            rounds.append(Step("bridge",tall(),pick(options.links),
                               "mixed" if retain else "spaces",pick(options.bridge_sites)%size))
            mode = pick(policy.bindings)
            k = pick(options.groups) if mode=="distributed" else pick((1,*options.groups))
            rounds.append(Step("infill",tall(),k,mode))
            size = k+int(retain)
            if cycle+1 < cycles or retain:
                rounds.append(Step("work",stitch()))
    if size>=2 and pick(policy.mixed):
        rounds.append(Step("alternate",pick(("sc","dtr"))))
    for _ in range(1+pick(options.extra)):
        rounds.append(Step("work",stitch()))
    edge = pick(policy.edges)
    if edge!="plain":
        rounds.append(Step("picot",mode=edge))
    return family,Chart(n,w,variant,tuple(rounds))


def operation(key,action,inputs,stitch,count=1,ports=1,kind="top"):
    return Operation(key,action,inputs,tuple(Target(key,i,kind) for i in range(ports)),stitch,count)


def compile_chart(chart):
    """Expand a typed instruction once per sector. Only exports survive a stage."""
    n = chart.sectors
    require(n in range(5,9) and chart.width in (1,2) and chart.foundation in ("chain","magic"),"foundation")
    require(1<=len(chart.rounds)<=16,"depth")
    ring = operation("ring","foundation",(),chart.foundation,n,n*chart.width,"site")
    stages = [Stage(None,(ring,),(),(),("ring","ring"))]
    frontier = [ring.outputs[i*chart.width:(i+1)*chart.width] for i in range(n)]
    for r,s in enumerate(chart.rounds,1):
        kind = s.kind
        require(kind in ("work","alternate","expand","bridge","infill","join","picot"),"stage")
        require(kind in ("expand","bridge","join") or s.index==0,"unused index")
        require(kind in ("infill","bridge","picot") or not s.mode,"unused mode")
        require(kind in ("expand","bridge","join","infill") or s.count==1,"unused count")
        require(kind!="picot" or s.stitch=="dc","unused stitch")
        require(kind!="infill" or s.mode!="crown" or s.count==1 or s.stitch!="sc","unsupported child")
        require(s.stitch in CLASSES and (r>1 or kind=="work"),"stitch")
        require((kind=="infill")==any(t.kind=="space" for t in frontier[0]),"frontier type")
        require(kind not in ("bridge","join","expand") or s.stitch in CLASSES[1:],"bar stitch")
        require(kind!="picot" or (r==len(chart.rounds) and s.mode in ("first","alternate")),"terminal")
        require(kind not in ("join","infill","alternate") or r<len(chart.rounds),"missing successor")
        require(0<=s.index<len(frontier[0]),"selection")
        if kind=="picot":
            require(r>1 and stages[-1].definition.kind not in ("bridge","infill","join","alternate"),"terminal frontier")
        if kind=="join":
            prior = stages[-1].definition
            require(prior.kind=="expand" and s.index==prior.index and s.count==prior.count
                    and s.count in (2,3),"incompatible join")
        if kind=="bridge":
            require(s.mode in ("mixed","spaces") and s.count in (5,7,9),"bridge")
        if kind=="infill":
            require(s.mode in ("crown","distributed") and s.count in range(1+(s.mode=="distributed"),5),"infill")
        if kind=="expand":
            require(s.count in (2,3,4),"expansion")
        if kind=="alternate":
            require(len(frontier[0])>=2 and s.stitch in ("sc","dtr"),"height word")
        blocks,ops,skipped = [],[],[]
        for i,inputs in enumerate(frontier):
            members = []
            for j,t in enumerate(inputs):
                key = f"{r}.{i}.{j}"
                if kind=="bridge" and j!=s.index or kind=="picot" and j and (s.mode=="first" or j%2):
                    skipped.append(t)
                    continue
                if kind=="join" and s.index<=j<s.index+s.count:
                    if j==s.index:
                        members.append(operation(key,"join",inputs[j:j+s.count],s.stitch,s.count))
                    continue
                if kind=="picot":
                    members.append(operation(key,"picot",(t,),"ch3picot",3,0))
                    continue
                if t.kind=="space" and s.mode=="distributed":
                    for b in range(s.count):
                        oid = key+f".{b}"
                        members.append(SiteStitch(oid,"stitch",(t,),(Target(oid,0,"top"),),s.stitch,1,b,s.count))
                    continue
                k = s.count if (kind=="expand" and j==s.index or t.kind=="space") else 1
                name = s.stitch
                if kind=="alternate" and j%2:
                    name = "sc" if name=="dtr" else "dtr"
                members.append(operation(key,"group" if k>1 else "stitch",(t,),name,k,k))
            blocks.append(members)
            ops.extend(members)
        instances = []
        for i,members in enumerate(blocks):
            outputs = tuple(t for op in members for t in op.outputs)
            if kind=="bridge":
                ends = (outputs[0],blocks[(i+1)%n][0].outputs[0])
                arch = operation(f"{r}.{i}.arch","bridge",ends,"ch",s.count,1,"space")
                members.append(arch)
                ops.append(arch)
                outputs = (outputs if s.mode=="mixed" else ()) + arch.outputs
            instances.append(Instance(f"{r}.{i}",frontier[i],tuple(o.id for o in members),outputs))
        frontier = [b.exports for b in instances]
        stages.append(Stage(s,tuple(ops),tuple(instances),tuple(skipped),(ops[-1].id,ops[0].id)))
    require(chart.rounds[-1].kind!="bridge","unconsumed arch")
    validate_order(stages)
    return tuple(stages)


def validate(chart,stages):
    validate_order(stages)
    require(tuple(stages)==compile_chart(chart),"operation or frontier mismatch")


def ledger(stages):
    rows = []
    for stage in stages[1:]:
        produced = [t for op in stage.operations for t in op.outputs]
        outputs = [t for b in stage.instances for t in b.exports]
        incoming = [t for b in stage.instances for t in b.bindings]
        rows.append(dict(kind=stage.definition.kind,inputs=incoming,skipped=stage.skipped,
                         retired=incoming+[t for t in produced if t not in outputs],
                         retained=[t for t in outputs if t.kind=="top" and stage.definition.links],
                         exports=outputs))
    return rows
