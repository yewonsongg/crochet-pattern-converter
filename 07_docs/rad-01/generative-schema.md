# Generative schema — construction-first crochet scenes

**Status:** Proposed governing specification for Owner acceptance through the radial generation commission.  
**Date:** 2026-12-16  
**Companions:** `radial-generation-spec.md`, `radial-generation-commission.md`.

## 1. Purpose and authority

Generate synthetic crochet charts with recognizable construction structure, substantial stochastic diversity, and labels compatible with the established detection task. Construction plausibility is required; physical crochetability, gauge correctness, and executable written instructions are not claimed.

This document defines semantic responsibilities and invariants, not Python types, database schemas, or a universal grammar engine. The core concepts are scene-family agnostic. The commissioned implementation is radial only. Implementation names and representations may differ if their meanings and verifiable guarantees are preserved.

The existing detection ontology is authoritative for class identity and annotation granularity. The construction ontology is independent and may be richer. The existing slot-first generator remains an exposure baseline. The semantic generator is an additional realism-oriented pathway, not its replacement.

## 2. Representational layers

| Layer | Responsibility | Authority |
|---|---|---|
| Phenotype intent and construction program | Select coherent structural mechanisms and compatible parameters | Governs semantic construction |
| Semantic scene | Concrete operations, their ordering, targets, outputs and group relationships | Authoritative construction record |
| Glyph realization plan | Map semantic operations or groups to supported visual objects and named ports | Explicit mapping; cannot redefine construction or detection classes |
| Spatial realization | Positions, orientations, dimensions, attachment locations, group geometry and contact relationships | May adjust geometry, not construction or glyph membership |
| Rendered scene and annotation | Image and exactly the agreed detection objects with consistent transformed boxes | Existing detection ontology and export conventions |

These layers need not be separate heavyweight object systems. Their distinctions must remain inspectable even if implemented compactly. In particular, neither slot topology nor detection count determines construction topology.

## 3. Semantic entities

| Entity | Required meaning |
|---|---|
| Scene | Stable identity, construction intent, ordered construction organization, realized semantic content, configuration and seed provenance |
| Construction stage | An ordered unit of construction; in radial charts typically a round. Foundation and closure may have distinct roles. The shared core does not require every stage to be a round. |
| Operation | Identifiable construction action or explicitly grouped action, with type, construction order, input target references and output opportunities where applicable |
| Attachment opportunity | Addressable target of construction, with a type, origin, applicability and reuse policy; can exist without ink or numerical coordinates |
| Motif definition | Reusable, parameterized ordered program, with input requirements and output structure; not merely a sequence of class names |
| Motif instance | Concrete occurrence of a motif, with identity, membership and binding to actual targets and outputs |
| Glyph instance | A concrete visual object with a stable identity, established detection class when annotated, realization parameters and semantic provenance |
| Geometric anchor | Realized point, curve, span or region representing a construction target or glyph port; identity is separate from coordinates |

The initial implementation needs only the subset exercised by the commissioned mechanisms. A separate generic DSL, graph framework, inheritance hierarchy or plugin system is not required.

### 3.1 Operations and attachments

A simple stitch references an eligible attachment target and produces a stitch-top opportunity. A shared-base group references one target and produces multiple distinguishable tops. Where a supported compound glyph represents such a group, it remains one detection object. Construction must nevertheless expose its constituent actions or equivalent explicit multiplicity and the corresponding outputs.

A chain sequence is an ordered construction of links with endpoints and a path; when used as a bridge, it creates an addressable chain-space target. A subsequent group can work into that space. The space itself is not an annotated glyph. The chain space and the tops of individual chain links must not be conflated.

A foundation ring is a shared structure, with appropriately ordered attachment locations derived from the construction. A ring glyph need not have one logical target per detection object. Foundation site allocation must follow the selected foundation program, not arbitrary nearest-neighbor placement.

Attachment targets are not universally single-use resources. An ordinary continuation may use one target once; a shared-base group may refer to the same target several times; an infill group may use one chain-space target. Reuse must be explicit and valid under the supported operation/program. Skipping, bridging, reuse and leaving a target unused are distinct decisions where relevant. No universal crochet capacity law is asserted.

### 3.2 Relationships and ordering

Construction order, target attachment, target production, motif membership, stage membership, explicit closure and geometric adjacency have different meanings. They may be stored in a graph or in references; they must not be interchangeable.

Ordinary causal dependencies must reference already available targets. Declared joins or cyclic round closure are represented explicitly rather than mistaken for arbitrary cycles in causal dependency. The initial radial implementation must preserve cyclic angular order of relevant targets, account for traversed or skipped targets and record round closure/transition semantics. It need not model every turning-chain or joining convention, but it must state which convention it supports and avoid implying unsupported executable instructions.

### 3.3 Motif composition

A motif declares what target types and ordered target arrangements it accepts and what it produces. Program compatibility is established by these contracts, not by class name similarity or spatial proximity. A round may instantiate motifs repeatedly, and the next stage may use their outputs. The actual scene records concrete instances and bindings, not just a template identifier.

Motif structure and repeated semantic parameters are shared where recurrence is intended. Appearance variation may be introduced at permitted scopes without breaking that recurrence. Compatible mechanisms can be composed across rounds; phenotype labels are descriptions of construction, not mutually exclusive hard-coded templates.

## 4. Construction–glyph–detection mapping

The mapping is explicit, auditable and not necessarily one-to-one. Example cases:

| Construction | Visual/detection mapping | Semantic outputs |
|---|---|---|
| Ordinary dc | One existing `primitive.dc` | One top |
| Supported three-dc shared-base group | One existing `compound.increase`, when consistent with its established glyph and annotation contract | Three distinct tops |
| Independent chain links forming a bridge | One `primitive.ch` per individually represented link | Sequence, endpoints and a chain-space target |
| Chain-space region | No additional glyph or detection | Addressable target for later infill |
| Motif comprising multiple objects | Its constituent approved glyph objects only | Defined motif outputs |

These examples do not authorize class reinterpretation. Preserve canonical IDs 0–15, family/name mapping and existing compound annotation granularity. Do not annotate children of an annotated compound independently. An existing increase glyph can represent a shared-base fan when its actual supported morphology and established annotation interpretation warrant it; not every shell or fan is automatically an increase. Unsupported or ambiguous mappings must be reported and omitted/rejected rather than silently approximated with the wrong label. No new classes or ontology changes are authorized.

Construction parameters that govern topology (e.g., constituent count or stitch type) must agree with sampled glyph parameters. Existing stochastic glyph generation should be retained, with semantic conditioning of its supported distributions. Independent visual sampling must not contradict the semantic program. Record mappings from operations/groups to glyphs and from semantic opportunities to realized ports. A compound's internal top/base metadata can supply several ports even though it has one box.

## 5. Spatial realization contract

Construction and intended glyph membership are fixed for a realization attempt. A realization may use guide circles, local frames, fan geometry, paths, and bounded adjustments in pitch, rotation, spacing or supported scale. It must not silently add, remove, reclassify or reattach operations, change motif membership or resample a topological parameter to fit geometry.

Semantic attachments determine geometry. For initially supported point targets, use centerline anchors with an explicit contact/gap convention and a documented tolerance. Foundation and chain-space targets may offer multiple ordered locations along a structure or span. Distinguish intended shared anchors from nearby unrelated glyphs. Position and rotate glyphs consistently with their ports; chain links follow their sequence/path tangents. The supported family must preserve ordered structure, recognizable groups and deliberate negative spaces.

Intended contact and permitted overlap are not errors merely because OBBs intersect. Distinguish these from unexpected ink/box conflicts and obscured symbols. Use suitable geometric diagnostics, with ink-aware checks where box-only measures are insufficient. Geometry may reject an unrealizable construction; a bounded retry can explicitly start a new attempt with recorded provenance. No silent topology repair is permitted.

Rendering and label coordinates must use consistent transforms. A new affine or scale capability cannot be implemented solely in box metadata while the renderer applies only rotation/translation. The normal accepted export must contain in-bounds, finite, nondegenerate OBBs and visible annotated glyphs; reject rather than silently clip or alter annotation granularity.

## 6. Hierarchical stochasticity

Sample coherent construction first and visual variation conditionally. Parameter scopes may include scene, stage, motif definition, motif instance, operation/glyph and pose. Scene-wide style and motif-level shared parameters promote coherence; per-instance variation should preserve recurrence and constraints. Supported configuration must be capable of changing structural choices, not only continuous appearance.

Keyed deterministic seeds must distinguish scene identities, construction decisions, glyph parameters, poses and retry attempts. Preserve reproducibility for the same effective configuration, seed, revision and relevant environment. Batch traversal order must not change individual scene content. Do not claim cross-version/platform byte identity unless measured.

Separate structural variation from visual variation. Expose a canonical construction signature that excludes glyph styling, random IDs, global rotation and other irrelevant geometry. Normalize cyclic starting offset where semantically equivalent, and document any other equivalences or limitations. Maintain a scene identity and an image/content fingerprint separately. A signature is an operational grouping/diagnostic tool, not proof that two scenes are visually identical or that all possible leakage has been excluded.

## 7. Semantic validation invariants

A supported scene is accepted only when:

1. IDs and all semantic/glyph/anchor references resolve; operation order and target eligibility/reuse obey the declared program.
2. Each required output, including each constituent top in a compound, exists with correct provenance and is available according to the program.
3. Motif instances preserve declared structure, and adjacent stages meet input/output contracts. Cyclic ordering, skipping and closure are accounted for.
4. Mapping to glyphs preserves construction-relevant parameters and established annotation policy, with no spurious detections for nonglyph entities.
5. Spatial realization preserves the semantic structure and satisfies documented anchor/contact/visibility conditions.
6. Images, OBBs and instance mappings agree; accepted export is reproducible and traceable.

Validate these layers independently. Structural validity is not physical crochetability; geometric success is not naturality; correct labels are not evidence of detector performance. Natural phenotype quality remains subject to visual and empirical review.

## 8. Deferred semantics

The schema allows future convergence, post attachments, crossed operations, richer foundation and closure conventions, nonradial construction, and more complex multi-round motifs. Their full realization is not mandated by the radial commission. Do not invent unsupported detection mappings or claim broad crochet validity. Extend only where demonstrated by commissioned mechanisms.

## 9. Basis and limits

Architecture evidence: `semantic-generation-architecture-snapshot.md`, investigation dated 2026-11-24, revision `8253a4c056171d637df56623a470f40855967a33`, particularly §§3–6, 7–10 and 13. The snapshot established reusable procedural glyphs, compound internal anchors, stable seeds and rendering contracts, but not a semantic scene representation or corpus exporter. The schema is a normative design developed from that evidence and Owner deliberation, not a description of implemented behavior. Natural-chart statistics and production-scale performance remain unmeasured.
