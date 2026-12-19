# Generative schema — Amendment 02: composable construction and morphology

**Commission:** RAD-03 | **Date:** 2026-12-17 | **Status:** Governing specification for the commissioned scope.

**Predecessors:** [original schema](evidence/rad-02/evidence/rad-01/generative-schema.md), [Amendment 01](evidence/rad-02/generative-schema-amendment-01.md). Read in that order, then this amendment. The prior semantic and detection contracts remain in force except for explicit refinements below. The functional specification defines implementation scope. The concepts are scene-family agnostic; the implementation commissioned here is radial. This is not an obligation to implement a general-purpose crochet language or textile simulator.

## A07 — Construction capability is the unit of generative expansion

A phenotype family is a description or sampling preference over constructions, not a substitute for the construction itself. A stage program comprises compatible operations with explicit input requirements and produced opportunities. The actual sequence of stage programs, their parameters and target lineage are authoritative. Do not substitute hard-coded render layouts selected by phenotype name.

A mechanism is reusable when it can operate on compatible incoming construction state independently of its absolute round number or one specific reference program. A bounded sampler may select stage types conditionally, use a finite transition matrix, use constrained templates or employ another simple implementation; the important requirement is demonstrated composition and reuse. Exhaustive grammar search is not required.

Symmetry order and initial sector population are distinct across all compatible radial programs, including fan and openwork. Define sector membership and order from construction, not from final glyph positions. Sector populations and span allocations may evolve with output multiplicity. Generalization of density must not erase intentionally sparse or open structures.

## A08 — Ordered construction frontiers and mixed target types

A construction frontier is the ordered set of addressable opportunities available to the succeeding stage under a declared program. It is not necessarily every point previously drawn, the outermost ink boundary or a uniform ring of interchangeable slots.

A stage must express what it uses, reuses, skips, retains/exports and retires. These distinctions apply where the program supports them; a skip is not necessarily permission for later reuse. Targets have identity, type, producer and ordering/path provenance independent of numerical coordinates. A reference may only resolve to an eligible, already available target, except explicitly ordered same-stage suboperations (for example support creation followed by a bridge) that have a well-defined causal order. Closure records do not create arbitrary causal cycles.

Refine the initial single-kind frontier convention: a stage may export both stitch-top and chain-space opportunities in an explicitly ordered frontier. The input contract of a succeeding stage selects eligible target types and ordered sites. A retained support top is not silently retired because a neighboring bridge creates a space; a skipped or retired site is not silently resurrected. It is permissible for a supported mechanism to export only one kind when appropriate.

A bridge is an ordered chain sequence supported by declared bindings to eligible structures; an addressable space can be produced by that bridge. Ordered distributed or crown bindings to that space remain distinct from bindings to individual chain-link tops. The chain space is not a detection object. Multiple bridge and infill stages may occur in one construction, and different compatible binding policies may be chosen at different stages. The previous crown/distributed mapping remains valid. Do not use a single global boolean as the sole semantic authority if it would prevent supported stage-local choices. Representation is delegated.

## A09 — Multiplicity, expansion, convergence and decoration

Input cardinality, underlying stitch-action count, output cardinality and annotation count need not agree.

| Mechanism | Semantic input and output | Approved glyph interpretation |
|---|---|---|
| Ordinary stitch | One eligible site; one distinct top | One matching primitive |
| Shared-base expansion | One eligible site; multiple distinguishable tops | One supported increase compound, or an independently specified primitive group where appropriate |
| Distributed infill | Shared structure; distinct ordered binding sites; multiple distinct tops | Multiple independent primitives when independently drawn |
| Convergence | Multiple distinct compatible ordered targets; one joined output opportunity | One supported together compound with explicit constituent base/sole output correspondence |
| Terminal decoration | Explicit eligible boundary target; defined decorative action and closure | One existing picot compound when supported; no separate labels for its children |
| Alternative foundation | One rendered foundation and an ordered inventory of logical attachment sites | Existing ring variant remains one detection, regardless of logical site count |

Convergence is not just selection of a together glyph or a parameter that reduces round population. The participating input references must be distinct, ordered and appropriately eligible; the output must be one meaningful new target available to later work. Use established together morphology, not an added decrease class. A shared-base/target cluster is not automatically a many-input convergence simply because its ink joins at the top. If the supported upstream together variant cannot represent the intended relationship, reject or restrict the supported mechanism; do not redefine the class.

A terminal decoration binds to a meaningful boundary location. Account for whether it terminates a branch, leaves an existing target retained or produces an eligible new target for future use. The limited terminal-decoration capability need not implement future work into that decoration. Do not fabricate stitch-top opportunities solely because a glyph has constituent marks. A picot's internal chains/closure are part of the compound annotation, not separately annotated chain/slip-stitch glyphs.

Magic-ring and chain-ring variants have different intrinsic geometry. A site-allocation policy must correspond to the selected foundation's actual structure, not assume chain ellipses exist in every variant. Ordered logical sites and the selected ring glyph remain separately represented; no physical capacity rule is asserted.

## A10 — Relative height, growth and stage morphology

Stitch class and supported glyph phenotype govern intrinsic symbol appearance; construction and realization determine intended relative height, stage progression, orientation and fit. Class-defining shape and counts remain governed by the existing detection and glyph ontology.

A class-conditioned height policy may alter the nominal geometric realization of short and tall stitch types, preserving class-defining geometry. Stage-level scale, motif policy, local fitting and global canvas scale may also affect realized height. Separate these quantities in provenance. A stage-normalization convention must not silently erase the intended relative short/tall effects, especially in mixed-height groups. Conversely, different stitch classes need not be physically represented with literal real-world gauge; use configurable diagrammatic proportions and document the support and limitations of normalization.

Meaningful narrowing, alternating heights, repeated space/infill transitions and terminal decoration can produce scallops, radial band variation and localized boundary variation. Let geometry reflect the construction rather than impose unrelated decorative deformation. Different output counts do not necessarily force a smaller outer radius: convergence is a reduction in frontier cardinality, not a promise of physical or graphical contraction in radial distance. Intentionally unequal local heights are permitted; preserve meaningful attachment and output order. A fully general irregular contour solver is not required.

## A11 — Construction transitions and instructional notation

Primary construction symmetry does not require notation symmetry. A construction origin or closure is a meaningful localized location, which can support an explicit transition or instructional mark. A join/transition must have an identified role, source/target and supported glyph interpretation; it must not be sampled into an arbitrary interstitial location.

Distinguish closure of traversal, a represented slip-stitch operation and a graphical instruction; they are not automatically equivalent. A localized visible mark must not inadvertently alter primary frontier multiplicity or be claimed as a physically executable joining convention. If a transition adds or changes construction opportunities, the declared supported program must account for them. Existing loop and joining-bar classes require established interpretation before contextual integration. No active arrow class is authorized. This amendment recognizes the semantics; basic slip-stitch transition integration is secondary in RAD-03, and broader instructional semantics are deferred.

## A12 — Stochastic construction and provenance

Sampling must vary meaningful composition choices (stage sequences, supported transitions, stage-local binding/multiplicity, frontier and height development) in addition to geometry and symbol appearance. Class exposure is not a substitute for structure. Support constraining individual mechanisms and controlling their relative occurrence at corpus level without requiring all classes within one scene. Configurable naturalistic and independently randomized appearance scopes remain independent of structural recurrence.

Maintain auditable requested and effective construction, actual graph/frontier sequence, operation/glyph mapping, sampled/realized parameters, binding and clearance policy, retry provenance, and signature/replay controls. Canonical construction signatures must include changes to actual construction (including variant where it determines foundation construction, local binding mode, produced/retired opportunities, and represented transition/decoration operations); exclude style-only changes, global transforms and random IDs. Class identity and chosen structural glyph mapping remain traceable even where signature equivalence deliberately ignores a notation variant. Document equivalence and how old/new schemas and appearance derivatives are grouped to avoid cross-split leakage. Do not claim perceptual independence from a digest.

As before, geometry is not authorized to repair semantic cardinality, replace invalid references, delete/reclassify glyphs or change a program merely to achieve placement. Bounded fitting/rejection and explicit retry remain authoritative. Validate input/output accounting separately from glyph mapping, anchor/offset realization, raster visibility and OBB integrity.

## Owner direction and scope

RAD-02 has been accepted by the Owner. The Owner expressly selected construction mechanisms with the greatest morphological contribution over a quota of contextual coverage of all sixteen detection classes. Complete contextual coverage remains a longer-term objective. RAD-03 does not reopen prior accepted semantics or authorize changes to detection-class identity, annotation granularity, or upstream graphical authority.

Mandatory mechanisms, secondary exploration and explicit deferrals are enumerated in the RAD-03 functional specification. No statistically calibrated natural-chart distributions, gauge laws or detector efficacy claims are established by these provisions.
