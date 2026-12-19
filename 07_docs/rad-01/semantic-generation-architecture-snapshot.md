# Semantic generation architecture snapshot

## 1. Executive summary

**Investigation date:** 2026-11-24 (America/New_York). **Repository:** `yewonsongg/crochet-pattern-converter`. **Revision:** `8253a4c056171d637df56623a470f40855967a33` (`feature/scene_orchestration`, commit subject “WIP: scene orchestration updates”). The tracked working tree was clean at the start. The sole intended persistent repository change from this investigation is this document; no production code, assets, configuration, class mappings, or notebook outputs were edited. No commit or push was performed.

This document is intended to be usable without repository access. File paths and symbol names identify implementation evidence; explanations and schemas below supply the essential behavior independently of those files.

Evidence labels used throughout:

- **Confirmed:** established from inspected implementation or a runtime check in this investigation.
- **Inferred:** an interpretation supported by implementation behavior, rather than a proven crochet or corpus-level fact.
- **Proposed:** a possible development direction; no implementation or finalized grammar is implied.
- **Unknown:** not established by the inspected repository or checks.

**Confirmed:** the current scene generator is predominantly geometric-slot-first. It samples a grid or concentric-ring template, constructs positional slots and geometric neighbor edges, independently assigns eligible detection classes to slots, samples and renders each glyph, places the glyphs, and emits a raster plus one oriented box per slot. It has role-level restrictions and glyph-internal construction topology, but no scene-level representation of construction operations, consumable attachment opportunities, motif instances, or round-to-round semantic inheritance.

There is an important feedback loop: radial center-clearance placement may expand the radius and increase outer-ring population, rebuilding the slot graph, assignment, and glyph realization up to twelve times. Thus topology is not fixed once for an entire generation call. This loop preserves approximate spatial density; it does not preserve a semantic round program because none exists.

**Inferred:** this architecture explains the observed weak repetition, broad local vocabulary, uniform rings, and disconnected appearance. A rendered `radial_default` inspection showed heterogeneous glyphs separated by whitespace, despite explicit graph edges. Edges are diagnostic structure and are not drawn in the final scene. This supports the hypothesis for this example; it does not establish frequencies or failure rates across a corpus. The `realism` profile currently has the same class and pattern weights as `exposure`, and explicitly describes its weights as provisional placeholders.

**Confirmed:** substantial infrastructure can be reused. Sixteen detection classes have procedural vector generators, glyph sampling has provenance and conditional distributions, primitives expose anchor-based geometry, compounds expose internal shared-anchor geometry, and rendering/OBB labeling are largely independent of scene edge meaning. The main missing layer is semantic construction and its mapping to glyph instances and anchors, rather than basic SVG generation.

**Proposed recommendation:** develop a separate, deterministic semantic radial path, compiling its realized glyph instances into the existing rendering/annotation boundary (strategy B with a narrow C-style adapter). Preserve the existing generator as a detector-exposure baseline. Do not route semantic round counts through the current radius/population stabilization loop. Start with a foundation, a small coherent stitch round containing explicit, regularly spaced shared-base expansion, and a second round that references its outputs; retain the existing detection vocabulary. Extend to motif repetition and chain-space reuse only after the attachment and annotation contracts are inspectable.

## 2. Current architecture and data flow

### 2.1 Entry points and actual stage boundaries

The public scene API is `scene.generate_scene_trace`, implemented in `01_scripts/scene/pipeline.py`. `scene/__init__.py` exports it with `load_scene_configuration` and `load_audit_cases`. The principal interactive client is `02_notebooks/scene/inspect_scene_pipeline.ipynb`, whose selected case is currently `radial_253_symbols`. A standalone end-to-end test is `01_scripts/scene/test_scripts/test_pipeline.py:main`.

The notebook locates the project by walking parent directories for `06_configs/ontology.yaml`, adds `01_scripts` to `sys.path`, loads symbol sampling and scene configuration, resolves an audit case, and calls the scene API. This is an in-memory research pipeline, not an installed command-line package or a dataset job service. The FastAPI application is a separate mock PDF conversion service; it does not call this generator or run YOLO.

```mermaid
flowchart TD
    O[Ontology + symbol sampling YAML] --> SC[SamplingConfig]
    P[Scene patterns + profile + metrics + rasterization YAML] --> CFG[SceneConfiguration]
    CASE[Seed + audit case / caller overrides] --> PS[PatternSample]
    CFG --> PS
    PS --> SG[SlotGraph: grid or concentric rings]
    SG --> AG[AssignedGraph: eligible class choice and seeds]
    CFG --> AG
    AG --> RG[RealizedGraph: sampled glyph SVG / preview / local box]
    SC --> RG
    CFG --> RG
    RG --> PG[PlacedGraph: centers / rotations / transformed boxes]
    PG --> CHECK{Radial radius needs more nodes?}
    CHECK -->|yes: rebuild, at most 12 passes| SG
    CHECK -->|no, or grid| R[Compose vector SVG; rasterize; format scene labels]
    R --> OUT[RenderedScene + SceneTrace]
    SG -.-> AUDIT[Checkpoint images and tables]
    AG -.-> AUDIT
    RG -.-> AUDIT
    PG -.-> AUDIT
    OUT -.-> AUDIT
```

The feedback arrow carries an increased effective outer count, while `PatternSample` retains the original sampled parameters. Only the last pass is retained in `SceneTrace`; previous passes are not recorded as a history.

### 2.2 Stage contracts, stochastic decisions, and failures

| Stage and responsible symbols | Inputs → outputs | Decisions, dependencies, invariants, failure/fallback behavior |
|---|---|---|
| Configuration: `generation.core.sampling.loader.load_sampling_config`; `scene.config.load_scene_configuration` | YAML documents → validated `SamplingConfig`, cached class specifications; `SceneConfiguration` | Scene schema v1 requires exactly grid/radial patterns and 1280×1280 canvas; pools must contain known classes; every profile pool must exactly cover its eligibility list with nonnegative finite weights and positive total. Metrics must cover the ontology exactly with positive sizes. Raster factors must be integers 1–4. Invalid data raises; no silent configuration repair. Validation does not execute all descriptive layout/count/edge declarations. |
| Pattern sampling: `_sample_pattern`, `_sample_value`, `_weighted_choice` | Config, seed, optional pattern/parameter/chart-scale overrides → `PatternSample` | Separate keyed RNG for pattern, each named parameter, and chart scale. Scene distributions: uniform, inclusive integer uniform, truncated normal. Truncated normal tries 10,000 draws then clips the mean to bounds. Unknown pattern/override raises; scale must be finite and positive. Parameter overrides generally bypass distribution bounds and allow audit stress cases. This is not complete type/range validation for all overridden geometry. |
| Slot construction: `_construct_slot_graph`, `_grid_slots`, `_radial_slots` | Sample, optional effective radial population → `SlotGraph` | Grid/ring construction is hardcoded in Python. Randomly select distinct edges to subdivide for instruction slots, using a separate keyed RNG. Requested instruction count is capped at eligible-edge count. Negative counts or degenerate overrides are not comprehensively guarded; downstream NumPy/geometry errors are possible. |
| Assignment: `_assign_classes` | SlotGraph, role definitions, profile weights, optional forced role sequences → `AssignedGraph` | One categorical class choice per slot, conditional on role pool. Forced classes cycle in role traversal order and must belong to the pool; they can override a zero class weight. Unknown forced-role names are not explicitly rejected and have no effect if never visited. Records eligible classes/weights and three seeds per slot. |
| Glyph realization: `_realize_nodes` | AssignedGraph, SamplingConfig, metrics, alpha threshold → `RealizedGraph` | Sample glyph parameters using symbol seed; realize child prototypes for composite generators; apply class size ratio; generate SVG through registry; rasterize upright alpha and measure local OBB. Missing registry entry/spec, invalid primitive parameters or topology, unsupported nested prototypes, invisible alpha, invalid threshold, or rasterizer errors propagate. No node is dropped or replaced on failure. |
| Placement: `_rotation_deg`, `_effective_radial_radius`, `_place_graph` | RealizedGraph and role orientations → `PlacedGraph` | One rigid rotation/translation per node. Grid uses fixed pitches; radial uses structural unit positions times an effective radius. Jitter is independently keyed per node. Center clearance expands radial spacing. Canvas clipping produces warnings rather than retries/rejection. Edge interactions are measurements, not collision corrections. |
| Radial stabilization: `generate_scene_trace` | Authored count/radius plus measured effective radius → another full pass, or completion | Count update described in section 4. At most 12 passes; otherwise `RuntimeError`. Grid runs once. No generic packing solver or automatic scene resizing. |
| Rendering/labeling: `_render_scene`, `compose_scene_svg`, `rasterize_svg_supersampled`, `format_yolo_obb_label` | PlacedGraph → SVG, PNG, one label and ID per placement | White background, vector glyph composition, fixed supersampling/downsampling. Uses transformed full local boxes; does not clip or refit labels against the final composite. Bad SVG/raster errors propagate. No scene artifact export is performed automatically. |

**Confirmed:** declarative `roles.*.count`, `roles.*.layout`, `patterns.*.edges`, and orientation annotations such as `zero_direction` are useful documentation, but the current constructors do not interpret them as a general layout/graph language. Role pool names and orientation kind/angle/jitter are read by executable stages. Adding a new layout kind to YAML does not add a new generator.

### 2.3 Configuration defaults

Shared scene canvas is 1280×1280; glyph local canvases are 150×150. Visible target reference is 80 px, multiplied by one chart scale and the class relative-size ratio. Chart scale is truncated normal mean 1.0, standard deviation 0.05, bounds 0.9–1.1; explicit audit overrides range below this. `GenerationConfig` used directly outside scenes instead defaults to 25×25, target 15, normalized stroke width 4.

Grid samples rows/columns independently from 6–10 inclusive, x/y pitches uniformly from 110–135 px, and 1–4 inserted instruction slots. Radial samples 2–4 rings, outer population 8–16, outer radius 270–430 px, a global phase 0–360°, and 1–4 instruction slots. Center clearance is configured as uniform 8–8 px, effectively fixed. Ring and grid pose jitter is uniform −4° to +4°; center rotation is fixed.

## 3. Existing intermediate representations

**Confirmed:** scene records in `01_scripts/scene/models.py` are frozen dataclasses; nested `Mapping`, metadata dictionaries, and `GeneratedObject` are not deeply immutable. Frozen stage wrappers should not be interpreted as a guaranteed immutable scene database.

Representative schemas, with `Point = (x, y)` and `ClassKey = (family, name)`:

```text
SceneConfigIdentity:
  patterns/profile/metrics/rasterization paths and content digests
PatternSample:
  scene_id, scene_seed, profile_name, pattern_type,
  parameters: Mapping[str, Any], chart_scale, canvas_size_px, config_identity
SlotNode:
  slot_id: str, role: str, ordinal: int,
  structural_position: Point, context: Mapping[str, Any]
GraphEdge:
  edge_id: str, source_id: str, target_id: str, relationship: str
SlotGraph:
  pattern: PatternSample, nodes: tuple[SlotNode], edges: tuple[GraphEdge]
AssignedNode:
  slot, class_key, eligible_classes, eligible_weights,
  class_seed, symbol_seed, pose_seed
AssignedGraph:
  slot_graph, nodes: tuple[AssignedNode]
RealizedNode:
  assignment, generated: GeneratedObject, png_bytes,
  generation_config, local_obb: four Points
RealizedGraph:
  assigned_graph, nodes: tuple[RealizedNode]
NodePlacement:
  node, center_px, rotation_deg, transform: 3×3 matrix,
  scene_obb: four Points, visibility_fraction
EdgeInteraction:
  edge, center_distance_px, signed_gap_px, overlap_area_px2, intersects
PlacedGraph:
  realized_graph, nodes, interactions, warnings,
  effective_radius_px?, effective_outer_count?
RenderedScene:
  scene_svg, png_bytes, yolo_labels: tuple[str], labeled_node_ids: tuple[str]
SceneTrace:
  pattern_sample, slot_graph, assigned_graph, realized_graph,
  placed_graph, rendered_scene
```

The wrappers retain preceding records, allowing navigation back to configuration and slots. `SceneTrace.placement_by_id()` creates an ID→placement dictionary. Unique IDs and resolvable edge endpoints are relied upon rather than enforced by dataclass constructors. The current successful-generation invariant is one assigned, realized, placed, and annotated node for every final slot; semantic objects with no glyph do not have a representation in this chain.

Symbol-level records in `generation/core/models.py` are distinct:

- `ConfigIdentity`: ontology/sampling paths, digests, schema version.
- `SamplingProvenance`: class, seed, discrete decisions, direct/derived parameters, overrides, case ID, identity.
- `SampledParameters`: parameters, derived values, resolved topology/components, provenance. `as_dict()` combines direct and derived values.
- `ComponentPrototype`: role, child class, declaration, occurrence count, arrangement, inherited parameters, one child sample and sampling-policy provenance.
- `CompositeSample`: parent sample plus role→prototype mapping.
- `GeneratedObject`: class ID/name, optional `variant_id`, serialized SVG, open metadata dictionary, optional pixel/normalized OBB and YOLO label, sampled parameters/provenance, optional artifact paths and extras.

A component occurrence count describes reuse of one sampled prototype; it is not a list of child scene nodes. Symbol `TopologySpec` describes a glyph's internal construction conventions, not the scene graph. Neither topology nor component metadata supplies persistent cross-glyph attachment IDs.

## 4. Graph, assignment, and placement semantics

### 4.1 Graph construction and meaning

**Confirmed — grid:** one slot per row/column, with zero-centered lattice coordinates. Perimeter cells have role `outer_cells`, the rest `inner_cells`. Edges are directed rightward `horizontal_neighbor` and downward `vertical_neighbor` links. An inserted instruction node splits a chosen edge at its geometric midpoint into two `interstitial_neighbor` edges. Its context records both endpoints, replaced edge ID/type, and an edge angle (0° or 90°).

**Confirmed — radial:** one `center_00` slot at the origin followed by ring slots, ordered inner-to-outer and increasing angular index within each ring. For ring count K and effective outer count N:

```text
ring j = 1..K
radius_fraction(j) = j / K
population(j) = max(1, floor(N * j / K + 0.5))
angle(j, i) = phase + 360 * i / population(j)
structural_position = (sin(angle) * j/K, -cos(angle) * j/K)
role(j) = ring_a for odd j, ring_b for even j
```

Angles are degrees from the top, increasing clockwise in image coordinates. Context stores angle, local index/count, ring index/count and radius fraction. `ordinal` is a global traversal counter, not a construction operation index. Ring membership lives in context, not a separate round entity. All rings share one phase and are uniformly spaced both radially and angularly before inserted nodes.

Every ordinary ring node gets a `cycle_next` edge to the next node, wrapping within the ring. A population-one ring consequently has a self-cycle; population two has reciprocal cycle links. First-ring nodes get a `center_to_ring` incoming link. Later nodes get one `adjacent_ring` incoming edge from:

```text
parent_index = floor(i * inner_population / outer_population + 0.5)
parent = inner_ring[parent_index modulo inner_population]
```

This is a proportional angular-index mapping, independent of class, glyph anchors, capacity, or construction history. It can give one parent several children. It does not prove shared-base stitch attachment. All ordinary outer nodes receive exactly one such adjacent-parent edge; no multi-parent operation is constructed.

Radial instruction insertion randomly subdivides cycle edges. The inserted slot lies at the **arc** midpoint angle, not the straight chord midpoint, and retains ring index/radius fraction. Its orientation uses the replaced chord direction via `atan2(dy, dx)`. It receives two neighbor links but no new adjacent-ring link. Cycle traversal therefore includes the instruction node, while the radial attachment-like mapping still refers only to original ring nodes. Inserted nodes are appended after normal rings; tuple order no longer equals a clean round traversal. No attachment meaning should be inferred from instructive class names such as `loop` or `jb` alone.

**Interpretation:** neighbor/cycle edges encode geometric adjacency and a spatial traversal order. Adjacent-ring edges suggest construction-like structure but currently act only as diagnostics; neither assignment nor rendering uses them to enforce attachment. The final renderer draws glyphs, not these links. A foundation ring is a rendered center glyph chosen from `instructive.ring`, not a registered set of foundation attachment opportunities.

### 4.2 Topology feedback

For authored outer radius R and outer population N₀, placement computes an effective radius R′ sufficient for center/first-ring box clearance. The orchestrator requests:

```text
N_next = max(N₀, floor(N₀ * R′ / R + 0.5))
```

If that exceeds current effective N, the graph is rebuilt and all glyphs are realized again. Ring populations, phase-relative positions, adjacent-ring parent links, and selected interstitial edges can change. Seeds of surviving slot IDs remain stable, but their roles' sequence position, ring counts, or pose context may change; forced-role sequence assignments can shift in later rings as preceding populations change. The loop never lowers N and has a twelve-pass cap. `PatternSample` remains authored; `PlacedGraph` records effective radius/count. This is a material incompatibility with fixed semantic operation counts.

### 4.3 Expressiveness of the existing graph

“Representable” below means the generic data structure can carry links or context, **not** that consumers understand or enforce crochet meaning.

| Capability | Implemented behavior | Representable but unused / required change |
|---|---|---|
| One-to-one stitch attachment | One incoming adjacent-ring link per ordinary node | Endpoint link is representable; explicit input/output anchor identity, capacity and validity are missing. |
| One-to-many shared base | Parent-to-many links occur from population mapping; `increase` has internal joined bases | Shared anchor semantics across scene glyphs are unused. A typed attachment entity or explicit contract is needed. |
| Many-to-one shared output | `together` has internal joined-top geometry | Multiple edges to a target are structurally possible but constructors do not produce semantic convergence. No output-anchor consumption model. |
| Sequential chains | Cycle links establish angular order, not chain operations | `ch` glyphs plus edges can be stored; a sequence with endpoints and causal attachment is absent. |
| Skipped attachment opportunities | No tracked inventory to skip | Absence of an edge can be stored but loses intent; explicit opportunity identity and skipped/reference semantics are needed. |
| Chain-space targets | None | Requires a nonglyph structure and addressable attachment meaning. Open `context` could hold a prototype record, but current realization requires a glyph for every slot. |
| Repeated motifs | Forced role class tuples cycle through traversal order | No motif membership, ports, instance identity or transform group. Context could carry labels; execution semantics require a new layer. |
| Multi-round relations | Only immediately adjacent rings are connected by constructors | Arbitrary binary edges can span rounds; construction dependency validation and semantic relations are absent. |

No generic graph-library degree restriction prevents these link shapes, but `GraphEdge` only has a string relationship and two slot endpoints. Hyperedges, endpoint ports, attachment identity, role-specific capacity and glyph-free entities are not typed. A semantic sidecar graph could supply these without changing detection classes; forcing them into the present one-slot/one-glyph chain would require changed consumer contracts.

### 4.4 Class assignment and stochastic hierarchy

The following eligibility is enforced; all listed weights are currently 1.0 in **both** profiles:

| Pool / role | Eligible classes (uniform probabilities after normalization) |
|---|---|
| `grid_outer` / `outer_cells` | ch, slst, sc, loop (1/4 each) |
| `grid_inner` / `inner_cells` | hdc, dc, tr, dtr, together, increase, post, crossed, rounded (1/9 each) |
| `radial_center` / `center` | ring (1) |
| `radial_stitch_a` / odd rings | sc, hdc, dc, tr, dtr, together, increase, post, crossed, rounded (1/10 each) |
| `radial_stitch_b` / even rings | ch, slst, ch3picot, loop (1/4 each) |
| `instruction_stitches` / interstitial | loop, jb (1/2 each) |

Both profiles choose grid/radial with probability 0.5. These are detector-exposure defaults, not measured chart frequencies. Overall class counts are not uniform across classes because role populations and pattern selection differ. There is no deficit tracker, quota, batch scheduler or balancing loss.

**Confirmed:** default slot class draws are independent conditional on role and profile; neighboring classes, previous rounds, motif instances and class counts do not influence them. There is partial hierarchy through pattern→role→eligible pool, chart-wide scale, and glyph-internal conditional distributions. The assignment layer is not fully independent of all scene structure, but it has no semantic sequence model.

`forced_role_classes` cycles a supplied tuple across all nodes of that role. It can make all odd rings use one class or repeat a list, but the role counter continues across rings and does not reset per round or symmetry sector. Each glyph still receives its own symbol sample and pose jitter. This is a diagnostic forcing mechanism rather than a round/motif abstraction.

| Requested control | Present support / limitation |
|---|---|
| Scene vocabulary | Global profile weights can zero classes per pool; caller can force role tuples. No sampled scene-specific vocabulary field. |
| Homogeneous/specialized rounds | Odd/even role specialization exists; singleton forcing homogenizes a role across rings. No independent per-ring program. |
| Ordered and rotational repetition | Forced tuples give traversal repetition; no symmetry order, ring reset, motif identity or repeated glyph prototype across slots. |
| Dependence on preceding rounds | Absent from scene class assignment. Glyph-internal conditionals are not round dependencies. |
| Terminal/border operations | Grid perimeter has its own pool. Last radial ring has no separate border purpose; parity alone controls it. |
| Corpus balance without local heterogeneity | Separate vocabulary/phenotype selection and corpus scheduling would be needed. Weight editing alone can reduce heterogeneity but supplies no balance guarantee. |

### 4.5 Seed handling and reproducibility

`scene/seeds.py:derive_seed` hashes the scene seed plus stringified keys, separated by `\x1f`, using an eight-byte BLAKE2b digest. Keys distinguish pattern, parameter name, chart scale, insertion selection, and slot ID with class/symbol/pose purpose. This avoids one mutable scene RNG stream whose order changes every downstream decision. NumPy `default_rng` drives draws. Class-component child seeds are drawn from the glyph's RNG; one child prototype per active role is reused within that glyph.

Symbol sampling supports fixed, categorical, truncated-normal, conditional, mixture, and arithmetic-derived distributions. The resolver orders dependent parameters and records decisions; unsupported overrides, unavailable dependency cases and unresolved dependencies raise. Its truncated-normal clipped-mean fallback is recorded in symbol provenance. No stochastic semantic decision spans rounds because there is no semantic layer yet.

Config identities hash parsed YAML content and store absolute source paths; scene identity covers patterns/profile/metrics/rasterization, and symbol provenance separately covers ontology/sampling. Reproduction needs both identities, revision, seed, overrides, environment/library versions, and the forcing arguments. Forcing arguments and intermediate stabilization passes are not all serialized into a standalone scene manifest. Same-environment PNG and label equality was verified for a repeated default radial case. Cross-version/platform byte identity is **Unknown**; no corpus-wide reproducibility guarantee was tested.

### 4.6 Spatial realization and geometry

Image coordinates use x rightward and y downward. Glyph generation uses normalized SVG viewBoxes, often 0–100 in both axes, with helper conversion to rendered pixel anchors. `rendered_px_to_viewbox` supports centered SVG `meet` scaling, including rectangular canvases. Scene placements operate in logical output pixels. `placement_matrix` is a homogeneous 3×3 rigid transform rotating about local canvas center and translating that center to the scene center. Positive rotation is clockwise on the image.

Glyph visible size is `80 × chart_scale × class_relative_size` for scenes. Width/aspect, stems, crossbars, fan envelopes and internal connectors are determined during glyph realization. Scene placement does not independently scale, shear, bend or regenerate glyphs to meet attachment constraints. All `sc` through `dtr` standalone stitches have a default upward base-to-top axis. Round role rotation turns this axis radially outward. For chains, rotation applies to the glyph's generated ellipse axes; class-specific tangent conventions are not encoded as a shared anchor interface.

Radial clearance examines the rotated local rectangles of the center and every first-ring node, including instruction slots with ring index 1. Along each slot's radial unit axis it finds the center's maximum projection minus the glyph's minimum projection plus clearance. Multiplying the largest requirement by K produces a sufficient effective outer radius, bounded below by authored radius. This keeps first-ring boxes separated from the foundation box; it does not attach glyph bases to the foundation outline. It scales every ring radius equally and triggers the population feedback above.

Grid positions are canvas center plus lattice coordinate times pitch. Radial positions are canvas center plus structural position times effective radius. Local and scene OBBs use the same rigid transform as the intended drawing pose. Geometry diagnostics calculate clipped polygon area/canvas visibility, convex box intersection area and a center-axis projected signed gap. Signed gap is not a general minimum shape distance, and box overlap is not ink overlap.

**Confirmed:** interaction checks consider only graph edges, not all glyph pairs. They do not resolve collisions. Clipping emits a warning for visibility below 0.999999; it does not reject the scene, move a glyph or clamp labels. There is no general placement retry, local relaxation, scene expansion, final global scale-to-fit, or collision handling pass. The radial center/count loop is the only implemented placement feedback. Initial glyph targets and parameters stay fixed within a placement pass; global radial distance and regenerated topology can change between passes.

| Attachment-driven requirement | Existing reuse and conflict |
|---|---|
| Shared base, shared top, divergent fan | `StitchPlacement`, appenders and `symmetric_fan_layout(joined_at='base'/'top')` already implement local anchor geometry. Scene placement only aligns canvas centers and ignores these anchors. |
| Tangential chain sequences | `ChainPlacement(center_px, visible_span_px, rotation_deg)` is reusable. Sequence paths, shared endpoints and tangent sampling are absent at scene level. |
| Curved chain arches | Existing appenders place individual ellipses; ring/picot code illustrates multiple chain placements. No arbitrary arch semantic operation/path realization exists. A chain arch is not the instructive `loop` glyph. |
| Variable round spacing/nonuniform density | Arbitrary placements are possible at render boundary; current radial constructor and placer impose j/K and equally spaced angles. |
| Intended contact/allowed intersections | Renderer accepts overlapping glyphs; diagnostics do not block them. There is no classification of permitted contact versus errors or constraints to preserve contact. |
| Scalloped boundary | Internal fans and curved compounds exist; current ring centers remain circular. A semantic realization can supply a noncircular boundary without changing box serialization. |
| Group constraints/transforms | Glyph-internal components are grouped. Scene motifs have no group transform, shared anchor constraints or group bounding region. |

An anchor-driven successor must avoid conflating OBB clearance with attachment plausibility. Intentional shared-base contact commonly needs boxes to intersect. Expanding the scene until such contact disappears would undermine the target phenotype.

## 5. Stitch ontology and asset infrastructure

### 5.1 Complete active detection inventory

**Confirmed:** `06_configs/ontology.yaml` is the canonical index mapping; `06_configs/data.yaml` repeats the same sixteen names/order with `task: obb` and `nc: 16`. `generation/registry.py:GENERATOR_REGISTRY` has one generator per ontology entry. The explanatory names below are conventional descriptions supported by code/comments, not additional accepted identifiers. No alias-resolution table was found. Internal lookup uses the exact `(family, name)` key; the YAML scene reference is `family.name`. `ClassSpec.class_code` formats the numeric ID as two digits for display/filenames.

| ID | Family.name | Description / available phenotype metadata | Relative visible size |
|---:|---|---|---:|
| 0 | `primitive.ch` | Chain ellipse; shape oval 0.75/circle 0.25, aspect ratio, stroke | 0.50 |
| 1 | `primitive.slst` | Slip stitch; oval 0.15/circle 0.85, aspect ratio, filled glyph | 0.40 |
| 2 | `primitive.sc` | Single crochet; symmetric 0.75/asymmetric 0.25 cross, asymmetry/crossbar ratio | 0.85 |
| 3 | `primitive.hdc` | Half double crochet; stem/bar dimensions and bar-to-stem ratio | 1.00 |
| 4 | `primitive.dc` | Double crochet; stem/bar and crossbar ratios, positions and angle | 1.00 |
| 5 | `primitive.tr` | Treble crochet; multi-crossbar measurements | 1.00 |
| 6 | `primitive.dtr` | Double treble crochet; multi-crossbar measurements | 1.00 |
| 7 | `compound.together` | Multiple primitive stitches joined at top; stitch/count/spread/connector/prototype metadata | 1.00 |
| 8 | `compound.increase` | Multiple primitive stitches sharing base, optional chains; counts, spread, placements/prototypes | 1.00 |
| 9 | `compound.post` | Front/back 0.5/0.5; hook/j_shape 0.5/0.5, selected stitch, hook path/attachment geometry | 1.00 |
| 10 | `compound.crossed` | Pair of crossing stitches, optional chains (presence probability 0.25), crossing and placement geometry | 1.00 |
| 11 | `compound.rounded` | Cluster 0.9/popcorn 0.1, count/stitch/connector/bundle geometry; topology describes joined base/top | 1.00 |
| 12 | `compound.ch3picot` | Three chains plus slip-stitch closure; chain placements, closure offset/gaps/prototypes | 0.80 |
| 13 | `instructive.ring` | Magic 0.55/chain 0.45; canonical spiral geometry or repeated chain prototype around ring | 1.50 |
| 14 | `instructive.loop` | Upright curved instruction mark; aspect ratio, curvature, endpoints/apex/control points | 0.50 |
| 15 | `instructive.jb` | Joining bar; canonical tapered filled shape, width/taper, tips and path segments | 0.80 |

Further glyph parameters and conditional distributions are in `06_configs/symbol_sampling.yaml`. Examples: together selects sc/hdc/dc/tr/dtr with probabilities 0.05/0.15/0.50/0.25/0.05; together and increase counts 2–6 have probabilities 0.30/0.40/0.20/0.07/0.03; increase chain presence probability is 0.30. Parameter conditionals tie geometry to count, stitch or variant. These are within-glyph dependencies, not scene-level motif rules.

**Vocabulary caveats:** `decrease` is commented out in `data.yaml` and has no active ontology/registry entry; it must not be treated as an extra detection class. `together` supplies joined-top geometry, but equating every use to a particular crochet decrease operation requires human semantic interpretation. `CLASS_GROUPS` lists `instructive.arrow`, but no active arrow ontology entry/generator exists. The registry and ontology, rather than that convenience grouping, establish supported generation. Chain arch and shell are not separate active classes; `increase` supplies some fan-like drawing geometry, not an agreed semantic equivalence between all fans/shells and that label.

### 5.2 Asset storage, generation, variants and composition

There is no pre-rendered glyph atlas or external SVG library in the active pathway. Assets are procedural Python generators under `generation/primitive`, `generation/compound`, `generation/instructive` and reusable SVG appenders under `generation/core/svg`. A class sample selects geometry parameters; the result is an in-memory SVG string in `GeneratedObject`. Local preview PNG and local alpha box are downstream artifacts.

Seven registry entries consume `CompositeSample`: all six compound classes and `instructive.ring` (the magic variant can have no active child prototype). Others consume `SampledParameters`. Components can dynamically choose a primitive class from parent parameters, inherit stroke width, and replace selected child sampling distributions. The component system rejects nested component-bearing children; it is not a recursive scene grammar. One prototype is sampled per active role and reused for its declared occurrences. This creates local visual coherence inside a compound, whereas separate scene slots are sampled independently.

Together/increase use `compound/fan.py` and anchor-based primitive appenders. Together joins tops and may draw a shared bar; increase joins bases and can insert chain ellipses between strokes. Crossed and rounded have their own structured local layouts, paths and connectors. Picot and chain ring reuse chain primitives; magic ring is generated from canonical spiral Bézier geometry. Post variants combine a primitive and a hook path. Each complete generated object receives one detection ID even when it contains many SVG elements or underlying operations.

Variation is not uniformly recorded in `variant_id`: ring, post and rounded use it; primitive shape and other discrete choices are often only in `sampled_parameters`/metadata. Variant-specific parameter bundles and categorical `variant` parameters both exist. Consumers must not infer the absence of variation from `variant_id is None`.

### 5.3 Anchors and generative versus detection ontology

**Confirmed reusable geometry:**

- `core/svg/stitch.py:StitchPlacement(base_px, top_px)` and `StitchGeometry` carry centerline endpoints. `append_stitch_geometry` supports sc/hdc/dc/tr/dtr at arbitrary anchors; centered standalone builders return geometry but primitive `GeneratedObject.metadata` does not consistently retain base/top points.
- `compound/fan.py:symmetric_fan_layout` generates equal-length base/top placements with a shared join at base or top; `fit_unit_bounds` scales and translates local unit construction into the glyph canvas.
- Together/increase/crossed metadata includes per-stitch `placements` with base/top coordinates and angles. Rounded stores stitch/connector geometry, with variant-specific curved endpoints; post stores `attachment_px`, a stitch placement, and path endpoints.
- `core/svg/chain.py:ChainPlacement` and `ChainGeometry` carry ellipse center/span/rotation/bounds, not an explicit pair of construction ports. Chain endpoint choices and chain-space boundaries require interpretation.
- Loop endpoints/apex and jb top/bottom tips are geometric metadata, not declared stitch attachment semantics. Ring metadata differs by variant; the chain ring records count/pitch/diameter/prototype but does not expose a standard scene attachment interface.

**Inference:** these are strong starting points for anchor realization, but not a consistent, typed port API covering all classes. An adapter must state which metadata is usable, derive missing primitive anchors from the known builders where appropriate, transform local anchors into scene coordinates, and keep a semantic identity distinct from those numerical coordinates. Matching arbitrary visible endpoints is not sufficient to declare a valid crochet relationship.

The detection ontology answers “which box/class should the detector learn?” A generative ontology must additionally answer “which operations and attachment relationships produced it?” Today those identities collapse into one scene slot/class. The symbol sampling topology knows internal joined/separate conventions, but the scene does not expose their individual attachment opportunities to later rounds.

| Semantic operation → visual result | Current support |
|---|---|
| One operation → one annotated primitive glyph | Current node→GeneratedObject→label path supports the visual result; semantic operation identity is absent. |
| One operation → one annotated compound | Already supported visually through composite generators, including many internal primitive placements. |
| One operation → several individually annotated glyphs | Renderer can render several placements/labels, but no operation-to-many-glyph mapping exists. Must be supplied by a new upstream layer. |
| Operation → attachment opportunity without ink | Not supported as a scene slot: all slots are assigned/realized/labeled. Keep such opportunities in a semantic representation and lower only actual glyphs. |
| Individual boxes for children of a compound | Not emitted today. Splitting compound children into primitive labels changes annotation policy even if class IDs stay unchanged. |

**Compatibility requirement:** retain IDs 0–15 and the current name order for existing-format exports. Changing names/IDs or adding classes entails updating ontology agreement validation, registry, sampling, metrics, scene pools/profiles, `data.yaml`, tests/notebooks, and any trained models/external datasets using the mapping. Changing whether an increase is one compound label or several primitive labels also changes the learned detection task. This snapshot recommends no class vocabulary changes; the future mapping of a semantic fan to glyph instances remains a deliberate annotation-policy decision.

## 6. Rendering, annotations, and dataset contracts

### 6.1 Composition and rasterization

`scene/composition.py:compose_scene_svg(placements, width_px, height_px)` accepts a tuple of `NodePlacement`. It creates an SVG with a white canvas rectangle, then appends one `<g id=slot_id>` per placement. Each group rotates around scene center and contains a nested SVG positioned by local canvas half-width/half-height; child elements are deep-copied from the generated SVG. The source viewBox is retained; overflow is visible inside the nested SVG. Composition order is placement order and therefore controls overlap layering.

The composer reconstructs rotation/translation from `center_px`, `rotation_deg` and local canvas dimensions. It does **not** apply `NodePlacement.transform` as an arbitrary affine matrix. An adapter that changes scale/shear in that matrix alone would misalign labels and pixels. Likewise source root styling or transforms should not be assumed to transfer automatically: the composer copies children and viewBox, not every root attribute. Existing generators conform to its drawing conventions.

`rasterization/svg.py` uses CairoSVG; the final scene is rasterized at 2× logical size (2560×2560), then downsampled once using Pillow Lanczos to 1280×1280. Independent upright glyph alpha is measured at 4× local resolution (600×600), then converted to logical coordinates; the preview is downsampled. These factors are configurable 1–4 via the validated YAML. The final renderer uses vector SVGs, not a pasted atlas of the local preview PNGs. Graph edges, anchor markers and checkpoint labels never enter the training image through this renderer.

### 6.2 OBB and label contract

`labeling/obb.py:upright_obb_from_alpha` finds all alpha pixels above a threshold (default 0), using outer pixel edges. It returns a **local axis-aligned rectangle**, top-left, top-right, bottom-right, bottom-left; it is not a minimum-area rotated box fitted to arbitrary ink. `label_upright_alpha` divides measured pixel positions by raster scale, mutates the `GeneratedObject` box/label fields and validates canvas dimensions. Empty/invisible alpha and invalid shapes/thresholds raise.

The local rectangle is rigidly transformed with the placed glyph. Scene labels use:

```text
class_id x1/W y1/H x2/W y2/H x3/W y3/H x4/W y4/H
```

There are nine whitespace-separated fields, an integer class and eight coordinates formatted to eight decimal places. `_render_scene` regenerates scene labels from `NodePlacement.scene_obb`, not the isolated glyph's normalized label. Labels and `labeled_node_ids` follow placement order.

**Confirmed edge cases:** normalization checks positive image dimensions and `(4, 2)` shape, but does not clamp to [0,1], validate semantic class membership, check finite coordinates, or remove occluded/off-canvas objects. Rendering can clip ink at the final canvas while labels remain full transformed rectangles outside bounds. Overlaps do not reduce a box to its visible portion. `visibility_fraction` measures box/canvas area, not ink visibility or occlusion by other glyphs. These are current contracts, not recommendations for every future dataset consumer.

A successful trace presently annotates every placed object exactly once. There is no explicit maximum node count, uniqueness requirement for glyph appearance, topology requirement in composition itself, or intersection prohibition. The scene loader fixes dimensions to 1280×1280; the lower-level composer and box formatter accept dimensions as arguments. Local canvas size is read from `GeneratedObject.metadata['canvas']`. The existing tests depend on complete placement and equal node/label counts, even though the compositor alone can draw a selected tuple.

### 6.3 Minimum compatible upstream output

**Proposed compatibility boundary:** a new generator can reuse glyph generation and labeling, then emit one compatible placed record for each annotated glyph, or use a small adapter around the current nested records. It must supply:

1. Stable unique glyph instance ID and canonical detection class ID/name.
2. Valid SVG, logical local canvas dimensions, and consistent draw/style conventions.
3. A measured local box and a rigid center/rotation placement (or an explicitly coordinated extension to both rendering and label transforms).
4. Four scene box corners transformed consistently with the SVG, plus canvas dimensions.
5. Deterministic draw order and label-to-glyph ID mapping.
6. For existing audit/trace consumers, the realized/assigned/slot ancestry, a PatternSample, and edge endpoints resolving to placements; these are wrapper dependencies, not semantic requirements of rasterization or YOLO text.

Neither the compositor nor the label formatter needs the number of rounds, ring phase, edge relationships, or a motif grammar to draw valid inputs. `_render_scene` and audit helpers access the nested graph for canvas/metadata, so “reuse unchanged” is easiest through compatible wrappers. Building wrappers alone is not a reason to keep the existing slot constructor or radial placement algorithm.

### 6.4 Export and batch limits

**Confirmed:** `generate_scene_trace` returns all scene artifacts in memory. No active scene dataset exporter, train/validation split builder, corpus scheduler, dataset manifest writer or training runner was found in `01_scripts`. `generation/core/artifacts.py:write_generated_artifacts` can persist a **single glyph's** SVG, PNG, metadata and existing label; `generate_rendering_case(..., output_dir=...)` invokes it optionally. This helper is not a scene writer and should not be presented as one. `data.yaml` has class metadata but no active dataset split paths. Six stage generate/train notebooks are empty placeholders.

A caller can generate a deterministic batch by iterating explicit seeds/case IDs, but retry policy, skipped-scene accounting, exact class balance, cross-machine manifests and resumability are not implemented at the scene layer. Export compatibility can be preserved at image size, class index and nine-field label format, while a semantic manifest remains a separate future artifact. Compatibility with a particular external trainer's clipping/overlap policy is **Unknown** because no such consumer was exercised.

## 7. Infrastructure reuse assessment

| Infrastructure | Reuse assessment | Boundary/caution |
|---|---|---|
| Canonical detection ontology, registry and class agreement checks | High, preserve unchanged | Generative entities must not require new detection classes by default. |
| Glyph parameter samplers and provenance | High | Parent-driven scene semantics must select/override glyph parameters deliberately; out-of-range override validation remains active. |
| Primitive stitch/chain appenders | High for anchor realization | Anchor/axis conventions vary; appenders alone do not provide semantic validity or scene annotations. |
| Compound generators and fan layouts | High for compound visual assets; partial for multi-glyph motifs | Compound output is a single label, nested component realization is restricted, and local fit/scale is independent of neighboring glyphs. |
| Scene trace/checkpoint pattern | High conceptually; partial schema reuse | Trace currently assumes one glyph per slot and retains only final radial pass. New semantic checkpoints need their own representations. |
| Stable seed derivation | High | Add explicit phenotype/round/motif/operation key scope; define stability under edits before stochastic rollout. |
| SlotGraph/AssignedGraph | Partial as lowering/debug records | Keep semantic nonglyph opportunities and causal construction separately; role ordinal is not a semantic operation ID. |
| Current radial placement/stabilization | Low for attachment-driven realization | Uniform rings, center clearance and population rebuilding conflict with fixed semantic connectivity. Retain for legacy generator. |
| Polygon math and rigid transforms | High as utilities | Edge-only diagnostics are not global collision/contact validation; compositor ignores arbitrary affine matrices. |
| SVG composition, supersampling, OBB formatter | High with coherent glyph-instance inputs | Preserve draw/label transforms and agree on clipping/annotation granularity. |
| Audit case loading and deterministic symbol coverage tools | Partial/high | Current validator knows only grid/radial patterns and role pools; avoid pretending new semantics are expressible only by editing YAML. |
| Scene dataset export | Missing | No existing full exporter to reuse; lower-level artifact writers offer patterns only. |

## 8. Candidate semantic abstraction compatibility

All future abstractions in this section are **Proposed**, not finalized fields or class hierarchies. “Scope” describes the likely responsibility, not an implementation estimate.

| Candidate | Existing equivalent/partial equivalent | Reusable foundations | Incompatibilities / likely scope | Questions left open |
|---|---|---|---|---|
| Scene phenotype | PatternSample records template, scale, seed and scalar parameters | Config identity, seed keys, profiles/cases | New scene-level intent and correlated decisions; current profile is mostly class weights, not family/openwork/boundary intent | Which structural families and measurements define acceptance? Is symmetry exact or approximate? |
| Round program | Ring context and alternating roles | Stable IDs, ring indexing and audit tables | New ordered construction purpose, input/output opportunities and operations; parity is not a program | Does “round” include foundation, transitions and decorative marks? How are closures/joins represented? |
| Motif | Role-forcing sequence; local reusable component prototypes | Ordered prototypes, fan geometry, deterministic sampling | New input/output contracts, repeated instance identity and group realization; current prototypes are one glyph's internals | Which patterns qualify as a motif, and what shares parameters versus sampled appearance? |
| Stitch operation | ClassSpec and glyph-internal topology | Parameterized generators, internal component metadata | New construction identity separate from detection glyph identity and annotation multiplicity | When is a fan a single compound versus several stitches? How do joins and skipped sites count? |
| Attachment opportunity | Primitive base/top geometry and geometric graph endpoints | Local anchors, compound placements, transformed points | New addressable nonglyph targets/capacities/provenance and reference validation; no inventory exists now | Are stitch tops single-use, reusable, or context-dependent? How are chain spaces bounded/addressed? |
| Semantic graph | Generic SlotGraph binary edges | IDs, relationship labels, immutable-stage idiom | New typed construction relations, round/motif membership and ports; avoid rendering all semantic entities | Which relations are causal edges versus membership? Is operation order acyclic apart from declared round closure? |
| Spatial realization | RealizedGraph plus NodePlacement, local appenders | SVGs, anchors, fan placements, transforms, box diagnostics | Replace template positioning with semantic constraint realization; expose anchor errors and permitted contacts | Which distortions are allowed? Is geometric contact literal ink contact, centerline contact or a defined gap? |

A parallel semantic representation can hold foundation rings, chain spaces and unused opportunities without manufacturing annotated glyphs for them. A later lowering step can map its operations to glyph instances, while a provenance mapping retains operation↔glyph and opportunity↔anchor relationships. This is an architectural direction, not an endorsement of a particular graph library, grammar notation, or port schema.

## 9. Architectural alternatives and tradeoffs

| Criterion | A. Incremental enrichment of slot-first generation | B. Parallel semantic-first radial generator | C. Semantic-first, compiled into adapted legacy records |
|---|---|---|---|
| Compatibility | Highest with existing constructors/tests | High downstream; new upstream path | High if lowering targets glyph placements; lower if it insists on ring templates |
| Complexity | Initially low–medium: scene vocabulary, round sequences, symmetry | Medium–high: semantic decisions, attachments and realization | Medium–high: semantics plus adapter; adaptation cost depends on boundary |
| Reuse | Nearly all existing stages | Assets, sampling, geometry utilities, rendering/annotation, diagnostics patterns | Same reuse plus trace wrappers or SlotGraph |
| Regression risk | Direct changes affect functioning grid/radial generation | Lower legacy risk if opt-in and isolated | Moderate; adapter tests needed to prevent semantic information loss |
| Expected limitation | Can improve repetition/vocabulary without genuine attachment; count feedback can disrupt motifs | New realization and validation are required; parallel concepts may duplicate code | Compiling too early to spatial slots can erase ports, groups and nonglyph targets |
| Extensibility | Diminishes as attachment concepts accumulate as slot context | Strongest for diverse construction families | Strong if semantic source remains authoritative; weak if slot graph becomes source of truth |
| Debugging needs | Per-ring sequence, assignment seeds, topology feedback diagnostics | Semantic references, opportunity accounting, glyph mapping, anchor residuals | All B checkpoints plus semantic-to-render lowering equivalence |
| Incremental suitability | Good for quick constrained visual experiments | Good through a deterministic vertical slice | Good as a narrow compatibility adapter; risky as a large universal compiler upfront |

**Proposed recommendation:** B, with C limited initially to lowering semantic realization into compatible glyph records and the current renderer/labels. Do not replace the legacy generator or implement a universal grammar/solver first. Keep the semantic structure authoritative; make adaptation explicit. A remains useful for controlled studies of whether coherent vocabularies and repeated sequences alone improve appearance, but those studies cannot validate attachment semantics.

The recommendation would change toward A if the accepted goal were only detector exposure with modest visual coherence and no attachment requirements. It would change toward a broader C if external consumers require existing SceneTrace/audit schemas unchanged and an adapter demonstrably preserves semantic provenance. A renderer/annotation change would become warranted if agreed semantic phenotypes require deformable or curved **single annotated glyphs** whose labels cannot be represented by the current rigid local-box convention; this is not established as necessary yet.

No alternative removes the need for a human-approved semantic-to-detection policy. Algorithmic convenience is insufficient justification for labeling a shell as an increase or treating a diagrammatic graph as physically crochetable.

## 10. Bounded proof-of-concept feasibility

These are deterministic reference targets for diagrammatic and structural plausibility, **not** physical crochetability guarantees. Counts and motif vocabulary below are examples, subject to semantic review.

### P0 — Solid radial disc

- **Semantic needs:** explicit foundation, ordered rounds, a restricted vocabulary, every ordinary operation referencing an earlier attachment target, and regularly distributed expansion groups producing identifiable output opportunities. Track operation count separately from glyph count.
- **Geometry needs:** foundation attachment sites; inward base/outward top conventions; shared bases where expansion occurs; sufficient fan/top spacing; per-round realization that preserves operation counts. Uniform circular guide curves can be acceptable for this first scene, but glyph centers alone are insufficient.
- **Reuse:** ring asset, primitive stitch appenders, increase/fan geometry where the approved annotation mapping permits, local box measurement, SVG composition, YOLO serialization and deterministic seed utilities.
- **Missing:** attachment inventory and references, output opportunity creation, operation→glyph mapping, round execution, semantic anchor registration and placement validation.
- **Risks:** a compound expansion may expose several logical tops while remaining one detector label; fitting all glyphs to the same visible target distorts stem relationships; current center clearance enforces separation from the foundation; population feedback silently changes construction counts.
- **Checkpoints:** foundation sites; each round's incoming→used/skipped→outgoing targets; expansion distribution; glyph mapping; anchor overlay before any spacing adjustment; final image/label parity. Verify each reference resolves and no adjustment adds operations.

### P1 — Repeated fan or shell pattern

- **Semantic needs:** a motif with defined attachment input and generated output structure, explicit cyclic order and a fixed number of rotational instances. Define whether the fan is a single compound object or several individually annotated primitive stitches.
- **Geometry needs:** shared-base divergent strokes, group-level spacing/orientation, anchor-coherent repeated transforms; intentional contact within groups and adequate separation between groups. Subsequent placement must consume intended outputs rather than simply follow nearest angular indices.
- **Reuse:** `symmetric_fan_layout`, `StitchPlacement`, increase/together assets according to approved semantics, component prototype reuse, and all downstream vector/label tools.
- **Missing:** scene motif identity and ports, group transforms/constraints, repeat-instance parameter sharing and annotation policy. Internal compound repetition alone does not give scene-level motif relationships.
- **Risks:** a visually recognizable shell may not match the current increase label policy; independent glyph jitter destroys exact repetition; “no OBB intersections” is the wrong acceptance rule for shared anchors.
- **Checkpoints:** canonical motif input/output diagram, instance membership, symmetry transform correspondence, shared-anchor residuals and per-glyph labels after group placement.

### P2 — Openwork radial pattern

- **Semantic needs:** ordered chain operations, explicit chain-space identities, skipped/bridged opportunities, and a later round targeting those spaces. Negative space should follow construction decisions rather than random missing glyphs.
- **Geometry needs:** a curve/path for chain placement, tangent-oriented ellipses, spacing between links, endpoints matched to attachments, and later groups attached to the correct arch/space. Per-round radius and local density may vary.
- **Reuse:** chain appenders/ellipse sampling, ring/picot internal repeated-chain examples, arbitrary rigid per-glyph placements, shared-base fan components, rendering/labels and geometric utilities.
- **Missing:** chain sequence semantics, arch realization and site generation, nonglyph space representation, cross-round space consumption, permitted-contact validation and open-region diagnostics.
- **Risks:** instructive `loop` is not a substitute for an openwork arch; a chain ring's one-box detection contract cannot automatically be reused for individually annotated arch links; sparse boxes can pass diagnostics while yielding a disconnected pattern.
- **Checkpoints:** chain sequence and endpoints, closed/defined spaces, entering/leaving opportunity inventory, later-round references, chain tangent/endpoint overlay, final negative-space and annotation review.

### Smallest vertical slice

**Proposed:** a fixed foundation glyph plus two short coherent rounds, restricted to one primitive stitch type and a small number of regularly distributed expansion groups. Use explicit reference construction choices, fixed glyph parameters, no pose jitter, and stable operation/attachment/glyph IDs. Place the expansion groups in the first stitch round, so the second round can consume both ordinary tops and outputs created by those groups; otherwise the slice does not test their semantic inheritance.

This slice needs no sampled phenotype distribution, general motif grammar, chain-space implementation, general collision solver, or new detection class. It must nevertheless retain the semantic graph, realize anchors, map operations to approved existing detection objects, and run through real SVG→PNG→OBB output. A foundation plus one repeated ring of glyphs would be smaller visually, but would not test round-to-round inheritance or the principal architectural hypothesis. The first deliverable should be a reference scene with accompanying stage tables and overlays, not a new stochastic corpus.

## 11. Testing and observability assessment

### 11.1 Existing checkpoint surfaces

**Confirmed:** `scene/audit.py` supplies five Pillow image helpers and two diagnostic table helpers, used by the scene notebook:

| Notebook checkpoint | Representation depicted | Interpretive limit |
|---|---|---|
| Pattern sample (`pprint`) | Seed, sampled/overridden geometry, chart scale, canvas and scene config digests | Not a phenotype/round program; lacks semantic intent and previous stabilization passes. |
| `draw_slot_graph` | Structural-position points, role colors, slot IDs, graph links | Automatically fits positions to preview bounds, so not a final pixel scale or attachment diagram. |
| `draw_assigned_graph` | Same structural graph with class colors/names | Shows class choices, not shared symbol prototypes or motif repetition contracts. |
| `draw_realized_contact_sheet` | Upright glyph previews and measured local rectangles | Displays one glyph per node; compound children are not separate detections. |
| `draw_placed_graph` | Final scene centers/OBBs, edge interactions, clipped boxes and effective radial radius/count | Uses only edge-pair interactions; does not show all collisions or anchor contact. |
| `node_rows`, `interaction_rows` | IDs/roles/classes/seeds, centers/rotation/visibility; per-edge distance, projected gap and box overlap | Rounded display values are diagnostics rather than construction constraints. |
| `draw_final_overlay` | Raster scene with transformed boxes and class labels | Overlay is for inspection and is not the exported training image. |

The notebook's six numbered stages are pattern, slots, assigned, realized, placed and final; the underlying `SceneTrace` retains all six boundaries. Notebook prose stating that the final scene is “rasterized once” should be read as composition from vector assets with one final rasterization pathway, not as absence of local rasterization or supersampling. Existing notebook placement prose also does not fully describe the radial rebuild loop; executable code is the authority for this snapshot.

Other inspection surfaces include `inspect_svg_generators.ipynb` and `inspect_svg_coverage.ipynb` for vector generator/branch coverage, `inspect_label.ipynb` and `inspect_labeling_coverage.ipynb` for local box inspection, and the generation smoke notebook for raster/OBB overlays. These are useful manual review tools, not automated semantic acceptance tests. Stored notebook outputs were not treated as fresh execution evidence and were not rewritten.

### 11.2 Existing tests and coverage

- `scene/test_scripts/test_pipeline.py:main` checks complete stage/label cardinality, parseable SVG, raster dimensions, local boxes, seed reproducibility, relative rasterization behavior, role pools, grid/radial insertion, center clearance, radial density adjustment, overlap stress, large count cases and profile loading. It contains no pytest `test_*` function: pytest collection alone does not execute this end-to-end `main`.
- `generation/core/sampling/test_scripts`: configuration/sampling overrides, component prototypes and nested-component rejection, single-symbol and all-sixteen-class sweep pipelines, distribution sanity checks (1,000 samples per class).
- `generation/core/svg/test_scripts`: reusable stitch/chain/slip-stitch geometry, arbitrary/rectangular anchor placement, rasterization and sampling-to-SVG pipeline.
- Compound and instructive test scripts: internal geometry, invalid inputs, sampling expectations, variants, prototype reuse and rasterization. Some have callable pytest tests and a script-level `main`; these are separate execution surfaces.
- `06_configs/rendering_cases.yaml` and `generation/core/cases.py` support deterministic glyph cases with parameter/generation overrides and optional artifact persistence.

**Coverage gaps:** no scene-level semantic references/capacities, motifs, opportunity accounting, operation-to-glyph multiplicity, anchor coincidence across scene glyphs, curved chain-space inheritance, annotation-policy validation, full-pair contact classification, off-canvas export rejection, dataset splitting, or stochastic corpus distribution evaluation. The generic geometry utilities have useful indirect coverage, but no comprehensive dedicated scene-geometry adversarial suite was found. There is no automated crochetability evaluator or measured real-chart phenotype baseline.

### 11.3 Runtime evidence from this investigation

Commands used the permanent root `.venv` with Python 3.12.3 on Ubuntu. Diagnostic logs and generated previews were written under a temporary `/tmp/semantic-architecture.*` directory, not added to the repository. No dependency versions were changed for these checks. Results below are embedded so the external reader does not need those ephemeral files.

| Check | Result |
|---|---|
| `.venv/bin/python -m pytest --collect-only -q -p no:cacheprovider 01_scripts` | **Collection failure:** 50 tests discovered; the two `test_pipeline.py` modules collide under default import mode. |
| `.venv/bin/python -m pytest --import-mode=importlib -q -p no:cacheprovider --tb=short 01_scripts` | **37 passed, 13 failed**, about 5 seconds. Import mode avoids the filename collision but does not call script-only main functions. |
| All 18 existing `test_*.py` scripts exercised through their existing entry functions | **12 passed, 6 failed**. For the stats script only, the harness redirected its `REPORT_PATH` global to `/tmp` before calling `main`, preserving the tracked report. This is an investigation harness adjustment, not production behavior or a fix. Other main entry points were called without behavior edits; the script without `main` was run as `__main__`. |
| Distribution sanity and all-class sampling sweep | Pass: 1,000 samples for each of 16 configured classes; sweep covers all sixteen classes. |
| Registry smoke inventory | All sixteen registry entries generated SVG from sampled parameters; composite inputs were realized where required. |
| Targeted real scene traces and existing common-contract assertions | Pass for radial default, radial dense, grid 252 and the nominal radial 253 case. Passing the general contract does not imply passing the separate exact-count assertion. |
| Repeated radial default with same seed/config | PNG SHA-256 equality and exact YOLO label tuple equality both pass in this environment. |
| Checkpoint rendering | Slot, assigned, placed and final overlay helpers executed on radial default; final overlay was visually inspected. No new visual assets were persisted in the repository. |

The 13 pytest failures group into four affected areas:

| Area | Count | Evidence of mismatch |
|---|---:|---|
| `compound/test_ch3picot.py` | 3 | Tests expect junction-gap distribution mean 0.10/bounds 0.07–0.13 and override 0.07; current config is mean 0.12/bounds 0.075–0.15. |
| `compound/test_crossed.py` | 1 | Expected chain-gap distribution differs from current configured conditional branch. |
| `compound/test_increase.py` | 5 | Fixtures use `spread_angle_deg=26.0` where the selected count branch requires 45–90°, and distribution assertions reflect other values. |
| `instructive/test_jb.py` | 4 | Fixtures use width ratios 0.16/0.18/0.22 while the current bounds are 0.075–0.15. |

The six failing standalone scripts are ch3picot, crossed, increase, jb, together and scene pipeline. The first four fail in the areas above. Together's script `main` calls the nonexistent `test_rotation_rasterization_and_registry`; the present function is named `test_upright_rasterization_and_registry`, and its pytest test passes. The scene script fails at line 267 on a fixed-count assertion for the nominal radial 253 case. These failures are directly reproducible with unchanged source/config at the recorded revision; several match failures seen before this investigation. They are baseline source/test inconsistencies, not changes introduced by semantic generation work. Whether a given expected value or current configuration is the intended design remains a maintainer decision.

Targeted scene measurements:

| Audit case | Total glyphs / edges | Effective outer radius | Ordinary outer population | Canvas warnings | Intersecting edge-box pairs | Labels outside [0,1] |
|---|---:|---:|---:|---:|---:|---:|
| `radial_default` (seed 1201) | 41 / 78 | 515.973 px | 15 | 0 | 0 | 0 |
| `radial_dense` (seed 1202) | 86 / 168 | 563.016 px | 33 | 0 | 2 | 0 |
| `grid_252_symbols` (seed 1401) | 252 / 461 | n/a | n/a | 0 | 6 | 0 |
| `radial_253_symbols` (seed 1402) | **329 / 652** | **579.820 px** | **72** | 0 | 0 | 0 |

For `radial_253_symbols`, authored radius/count are 440 px / 55. The final ordinary ring populations are 9, 18, 27, 36, 45, 54, 63, 72, totaling 324; one center and four inserted instruction glyphs produce 329. The data illustrates that unchanged operation counts cannot be assumed under geometric population stabilization. The absence of warnings or measured edge overlaps does not certify a recognizable crochet structure, nor rule out nonedge intersections.

**Investigation limits:** these are source/runtime checks on one revision and environment, not an evaluation of all random seeds or a real-chart comparison. Four targeted scene traces were measured explicitly; the standalone scene test exercises additional cases but aborts at its failing fixed-count assertion, so its later checks are not evidence of execution. The raster and labels were inspected without retraining a detector or validating a particular external dataset consumer. No future semantic generator was implemented or tested.

### 11.4 Feasibility of additional semantic checkpoints

**Proposed:** retain the current stage-observation pattern and add semantic stage records before glyph lowering. The feasible checkpoints are:

| Checkpoint | Information required | Reuse / missing behavior |
|---|---|---|
| Sampled phenotype | Structural family, chosen vocabulary, symmetry/openwork decisions and seed scope | Pattern/config provenance pattern is reusable; semantic fields/metrics require agreement. |
| Round programs | Ordered round purpose/operations and inputs/outputs | Existing ring indices help display grouping; program representation is missing. |
| Motif definitions and instances | Canonical operation order, ports, instance transforms and membership | Component prototypes demonstrate reuse; scene motif identity is missing. |
| Entering/leaving opportunities | Created, referenced, consumed, skipped and remaining sites, with explicit semantics | No existing inventory; new validation must distinguish reuse from accidental double use. |
| Semantic graph connectivity | Resolved references, construction order, declared closures and cross-round provenance | Existing graph drawings can inspire visualization; edge meaning must be explicit. |
| Shared attachment anchors | Semantic ID→all realized port positions and residual distances | Transform utilities and existing internal anchor metadata are reusable. |
| Realization before adjustments | Proposed glyph poses, groups, intended contacts and negative-space regions | New stage snapshot; current code has no generic collision handling stage to instrument. |
| Final placement | Glyph ID/class/pose/boxes, constraint residuals, allowed and unexpected contacts | Existing placement/audit helpers reusable through an adapter. |
| Image and annotations | Pixel output, boxes, ID mapping, completeness and bounds checks | Current SVG/raster/OBB tools reusable. |

Begin with deterministic authored references and independent structural assertions (resolvable references, explicit attachment availability, symmetry/membership consistency, declared operation-to-glyph cardinality and counts preserved by realization). Add geometric assertions for anchor coincidence within declared tolerances and annotation agreement. Use visual review for diagrammatic plausibility. Only after those contracts hold should stochastic selection vary structural programs; retain fixed references to distinguish semantic regressions from changed random choices. Physical crochetability remains outside the initial acceptance claim.

## 12. Recommended development sequence

The following is **Proposed future work**, not actions performed by this investigation.

1. **Agree on semantics and annotation policy.** Resolve the human questions below for the limited P0 vocabulary. Define the foundation, ordinary top/base, expansion outputs and when a compound receives one label. Separate detector identity from construction identity explicitly.
2. **Establish a readable baseline.** Record current failures as known issues with approved expected values; keep legacy scene output and renderer contract references. Do not silently change glyph distributions to make stale tests pass. Make test discovery and standalone entry coverage explicit in the later implementation plan.
3. **Author one deterministic semantic reference.** Foundation plus two rounds, one stitch vocabulary and regularly distributed expansion. Require inspectable round inputs/outputs and semantic connectivity before rendering.
4. **Realize and lower to glyph placements.** Reuse primitive/compound geometry and canonical class IDs. Preserve semantic counts; expose shared anchors and group membership. Use compatible wrappers for rendering where useful. Keep the existing radial template and feedback loop available only for its existing generation path.
5. **Validate the complete vertical slice.** Inspect semantic/anchor/placement overlays and final image with labels. Check complete glyph mapping, coordinates and permissible contacts. Avoid promoting image appearance alone to evidence of correct attachment.
6. **Add deterministic P1 motifs.** Introduce ordered motif identity and rotational instances. Set explicit parameter-sharing and annotation granularity before adding visual variation.
7. **Add deterministic P2 chain spaces.** Define nonglyph opportunities, chain sequences/arches and later-round targeting. Validate intentional negative space and causal space references.
8. **Introduce controlled stochastic hierarchy.** Sample phenotype/vocabulary first, then coherent round/motif decisions, then glyph parameters. Define seed scopes and reproducibility manifests. Keep corpus class balancing outside the requirement that each scene contain many different classes.
9. **Specify export and evaluation.** Add scene manifests/splits/retries only when needed; preserve agreed detection format. Compare structure and appearance to human-selected references and later validate detector training compatibility. Maintain separate semantic plausibility and physical crochetability claims.

## 13. Unresolved questions requiring human input

1. **Construction interpretation:** what constitutes an ordinary operation, shared base, joined output, foundation attachment and valid expansion for the first restricted vocabulary? Can a target be reused, and how is that decision recorded? The code alone does not answer these crochet semantics.
2. **Semantic-to-detection mapping:** should a fan/shell render as `compound.increase`, several primitives, another existing compound, or an unsupported target awaiting explicit policy? Should visible chains inside a compound remain part of its single label? No vocabulary change is assumed.
3. **Round definition and order:** does foundation count as a round? How are closures, transitions, joins and instructions ordered relative to stitches? Which cycles are valid construction sequence versus membership notation?
4. **Opportunity identity:** are chain-space targets whole regions, arch segments, discrete sites, or multiple selectable positions? What do skip, reference and consume mean for each target type? Are post attachments in scope?
5. **Geometry tolerance:** what represents attachment visually—coincident centerlines, a stroke gap, top-bar contact or an invisible target offset? Which contacts/intersections are required, acceptable or disallowed? Are local scale changes permitted to preserve anchors?
6. **Repetition:** should rotational symmetry preserve exact glyph parameters/shape or only operation sequence? How much pose or stroke variation is permissible within a motif and across instances?
7. **Phenotype acceptance:** which chart references define solid, shell, openwork and boundary plausibility? What quantitative measures matter alongside external visual review? Are irregular/scalloped boundaries in the initial or later scope?
8. **Scope of correctness:** what additional invariants would be needed before moving from diagrammatic plausibility to physically crochetable instructions? No guarantee should be inferred from a connected graph alone.
9. **Annotation compatibility:** must boxes remain amodal full-object boxes under overlaps/clipping, or must exports reject/truncate such scenes? Which trainer and existing datasets define the required policy? Does annotation granularity need to match already trained models?
10. **Legacy behavior:** which current radial fixed-count tests/config values are intended? Should the nominal 253-symbol case preserve exact population or the present center-clearance/density behavior? This conflict precedes semantic work.
11. **Corpus design:** how should structural families and scene vocabularies be scheduled to meet exposure goals without local heterogeneity? Are rare instruction classes best covered by dedicated scene types or separate datasets?
12. **Integration contract:** which external consumers truly require current SceneTrace wrappers, and which need only rendered glyphs/labels and an inspectable semantic manifest? This determines how narrow the adapter can remain.

## 14. Relevant source-file and symbol references

Paths below are relative to the repository root. The referenced revision is fixed at the start of this document; line numbers are secondary to symbol names. No external sources were needed for the implementation findings.

| Source | Principal evidence / symbols |
|---|---|
| [01_scripts/scene/pipeline.py](01_scripts/scene/pipeline.py) | `generate_scene_trace` (line 44), `_sample_pattern` (91), `_sample_value` (135), `_construct_slot_graph` (159), `_grid_slots` (171), `_radial_slots` (236), `_assign_classes` (345), `_realize_nodes` (384), `_rotation_deg` (421), `_effective_radial_radius` (448), `_place_graph` (478), `_render_scene` (552). |
| [01_scripts/scene/models.py](01_scripts/scene/models.py) | All scene-stage dataclasses and `SceneTrace.placement_by_id`. |
| [01_scripts/scene/config.py](01_scripts/scene/config.py) | `SceneConfiguration`, `AuditCase`, `parse_class_key`, scene/profile/raster validation and case loading. |
| [01_scripts/scene/seeds.py](01_scripts/scene/seeds.py) | `derive_seed`, purpose/key-addressed BLAKE2b seed derivation. |
| [01_scripts/scene/geometry.py](01_scripts/scene/geometry.py) | `placement_matrix`, `transform_points`, canvas clipping/visibility, projected gap and convex intersection. |
| [01_scripts/scene/composition.py](01_scripts/scene/composition.py) | `compose_scene_svg`, actual vector draw/transform contract. |
| [01_scripts/scene/audit.py](01_scripts/scene/audit.py) | All five checkpoint drawings, `node_rows`, `interaction_rows`. |
| [01_scripts/scene/test_scripts/test_pipeline.py](01_scripts/scene/test_scripts/test_pipeline.py) | `main`, `_assert_common_contract`, deterministic/stress checks and fixed-count assertion at line 267. |
| [02_notebooks/scene/inspect_scene_pipeline.ipynb](02_notebooks/scene/inspect_scene_pipeline.ipynb) | Active notebook client, selected `radial_253_symbols` case, stage checkpoint presentation. |
| [06_configs/scene_sampling/scene_patterns.yaml](06_configs/scene_sampling/scene_patterns.yaml) | Defaults, role pools, descriptive layout/edge declarations and orientations. |
| [06_configs/scene_sampling/exposure.yaml](06_configs/scene_sampling/exposure.yaml), [realism.yaml](06_configs/scene_sampling/realism.yaml), [audit_cases.yaml](06_configs/scene_sampling/audit_cases.yaml) | Identical current weights; reproducible scene cases/overrides. |
| [06_configs/ontology.yaml](06_configs/ontology.yaml), [data.yaml](06_configs/data.yaml) | Canonical sixteen class IDs and downstream OBB task/name order. |
| [06_configs/symbol_sampling.yaml](06_configs/symbol_sampling.yaml), [symbol_metrics.yaml](06_configs/symbol_metrics.yaml), [rasterization.yaml](06_configs/rasterization.yaml) | Glyph variation/internal topology, visible-size ratios, raster factors. |
| [01_scripts/generation/registry.py](01_scripts/generation/registry.py) | `GENERATOR_REGISTRY`, `COMPOSITE_GENERATORS`, inactive arrow entry in convenience `CLASS_GROUPS`. |
| [01_scripts/generation/core/models.py](01_scripts/generation/core/models.py) | `GeneratedObject`, `GenerationConfig`, sampling identity/provenance and component records. |
| [01_scripts/generation/core/sampling/config.py](01_scripts/generation/core/sampling/config.py), [schema.py](01_scripts/generation/core/sampling/schema.py), [loader.py](01_scripts/generation/core/sampling/loader.py) | Cached class specs/samplers and validated symbol configuration entry points. |
| [01_scripts/generation/core/sampling/resolver.py](01_scripts/generation/core/sampling/resolver.py), [distributions.py](01_scripts/generation/core/sampling/distributions.py), [validator.py](01_scripts/generation/core/sampling/validator.py) | Conditional/dependency evaluation, overrides, formula/distribution support and ontology agreement validation. |
| [01_scripts/generation/core/sampling/components.py](01_scripts/generation/core/sampling/components.py) | `realize_component_prototypes`, parameter inheritance/replacement, occurrence reuse, nested-component restriction. |
| [01_scripts/generation/core/svg/stitch.py](01_scripts/generation/core/svg/stitch.py) | `StitchPlacement`, `StitchGeometry`, `append_stitch_geometry`, `build_centered_stitch_svg`, viewport conversion. |
| [01_scripts/generation/core/svg/chain.py](01_scripts/generation/core/svg/chain.py), [slip_stitch.py](01_scripts/generation/core/svg/slip_stitch.py) | Chain and slip-stitch appenders, placement/measurement primitives. |
| [01_scripts/generation/compound/fan.py](01_scripts/generation/compound/fan.py) | `symmetric_fan_layout`, `SymmetricFanLayout`, `fit_unit_bounds` and shared-base/shared-top construction. |
| [01_scripts/generation/compound/together.py](01_scripts/generation/compound/together.py), [increase.py](01_scripts/generation/compound/increase.py), [crossed.py](01_scripts/generation/compound/crossed.py) | Internal primitive placements, shared geometry, optional chains and compound single-object output. |
| [01_scripts/generation/compound/rounded.py](01_scripts/generation/compound/rounded.py), [post.py](01_scripts/generation/compound/post.py), [ch3picot.py](01_scripts/generation/compound/ch3picot.py) | Variant-specific curved geometry, connectors, attachment/path metadata, picot chains/closure. |
| [01_scripts/generation/instructive/ring.py](01_scripts/generation/instructive/ring.py), [loop.py](01_scripts/generation/instructive/loop.py), [jb.py](01_scripts/generation/instructive/jb.py) | Foundation glyph variants, instruction geometry and metadata. |
| [01_scripts/labeling/obb.py](01_scripts/labeling/obb.py), [pipeline.py](01_scripts/labeling/pipeline.py) | Upright-alpha rectangle measurement, logical coordinate conversion, normalization and YOLO OBB serialization. |
| [01_scripts/rasterization/svg.py](01_scripts/rasterization/svg.py) | CairoSVG rasterization and fixed Lanczos supersampling/downsampling pipeline. |
| [01_scripts/generation/core/metrics.py](01_scripts/generation/core/metrics.py), [cases.py](01_scripts/generation/core/cases.py), [artifacts.py](01_scripts/generation/core/artifacts.py) | Exact metric coverage, deterministic symbol cases and single-object persistence. |
| [01_scripts/generation/core/sampling/test_scripts](01_scripts/generation/core/sampling/test_scripts), [core/svg/test_scripts](01_scripts/generation/core/svg/test_scripts), [compound/test_scripts](01_scripts/generation/compound/test_scripts), [instructive/test_scripts](01_scripts/generation/instructive/test_scripts) | Existing unit/script coverage and the baseline failure groups detailed above. |

**Document location:** the root README is empty, existing READMEs are subsystem-local, and `.gitignore` ignores `docs/`. No established architecture document directory was found. A root-level Markdown snapshot therefore follows the available repository layout without changing ignore rules or adding an unrelated documentation structure.
