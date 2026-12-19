# Semantic radial scene generation — functional specification

**Date:** 2026-12-16  
**Status:** Commission specification; implementation not yet verified.  
**Governing schema:** `generative-schema.md`.

## 1. Objective and scope

Deliver an operational, reproducible, corpus-capable semantic radial generator for synthetic crochet chart detection training. Preserve construction plausibility, the existing procedural symbol variability and the established detection ontology. Generate considerable structural and visual variation by composing compatible construction mechanisms, not by selecting a handful of fixed charts and perturbing them.

The semantic path must be independently selectable alongside the legacy grid/radial exposure generator. Reuse existing procedural assets, sampling, geometry and rendering/OBB utilities where their contracts fit. Implement a narrow compatibility boundary downstream of semantic construction and spatial realization. Do not route semantic counts through the legacy radius/population stabilization loop.

### Required capabilities

| ID | Requirement |
|---|---|
| R01 | Typed construction representation, ordered stages, target creation/referencing/reuse, motif membership and explicit mapping to glyphs |
| R02 | Deterministic solid radial construction with foundation, ordinary continuation, expansion and subsequent use of expansion outputs |
| R03 | Parameterized repeated shared-base fans/shell-like motifs, with group geometry and multiple usable tops; only existing approved glyph mappings |
| R04 | Ordered chain bridges/arches, deliberate negative space, explicit chain-space targets and later infill |
| R05 | Compatible cross-round composition including solid-to-openwork and openwork-to-infill transitions |
| R06 | Hierarchical structural, geometric and stylistic stochasticity with conditional use of existing symbol samplers |
| R07 | Count-preserving anchor-based realization, bounded adjustment, explicit failure and correct labels |
| R08 | Inspectable semantic, glyph, placement and rendering checkpoints with provenance |
| R09 | Minimal operational batch exporter, deterministic scene identities and split/duplicate diagnostics |
| R10 | Automated tests, reproducibility evidence, visual evaluation batch, measured generation robustness, diversity and resource characteristics |

No universal grammar, physical crochet simulation, exhaustive existing-class coverage within semantic scenes, nonradial successor, detector retraining or distributed dataset platform is required. Rare or unsupported classes remain available through the unchanged legacy exposure path. Do not force uniform class diversity within individual natural scenes.

## 2. Construction mechanisms and reference gates

Reference programs must be deterministic and independently testable. They are not the corpus templates or a ceiling on structural variety. Exact illustrative counts may be adapted to achieve convincing geometry, provided the tests exercise the specified relationships.

### P0 — Solid radial expansion (R02)

Foundation plus at least two stitch rounds. Use a restricted vocabulary (e.g., dc), coherent repeated expansion rules, and meaningful attachments between successive rounds. Include expansion into previously produced stitch tops and a subsequent round referencing the individual tops produced by those expansions. A convenient reference is 12 ordinary stitches, then 6 ordinary + 6 two-stitch increases (18 tops), then 12 ordinary + 6 two-stitch increases (24 tops), with a ring glyph. This is 43 annotated objects if each increase is one compound and no additional transition marks are drawn. Treat these counts as an illustrative reference, not a gauge prescription. Account separately for any supported closure/transition glyphs.

Pass evidence: target lineage, correct output multiplicity and order, no count changes during placement, recognizable attached expanding rounds, image and annotation overlay.

### P1 — Repeated fan/shell construction (R03)

Generate repeated groups of shared-base stitches, recognizable divergent fan geometry, and structured spaces or separation between groups. Instantiate a parameterized motif at multiple cyclic locations using the same structural definition. Expose its individual tops and demonstrate later operations reference intended outputs. Use `compound.increase` only where the existing glyph/annotation contract supports that morphology, otherwise an established unambiguous composition or a reported unsupported case. Do not add a shell class.

Pass evidence: motif bindings and symmetry/order, shared base and distinct output anchors, visual recurrence, mapping cardinality and final overlay.

### P2 — Openwork and infill (R04)

Create ordered chain links bridging selected sites, intentional empty spans, explicit chain-space opportunities and a succeeding stage that works into those spaces. A chain arch is not the `instructive.loop` class. Represent independent chain links through existing chain glyphs and expose the space without an extra label. Demonstrate meaningful geometric paths, tangent orientation, endpoint alignment and later infill tied to the intended space rather than nearest glyphs.

Pass evidence: chain order, bridge endpoints, space identity and target lineage, geometric alignment, recognizable openwork and final overlay.

### P3 — Composed program (R05)

Demonstrate at least one program combining a solid foundation/continuation, an openwork transition and shared-base infill, followed by another coherent stage where feasible. This may reuse P2, provided it exercises the composition of reusable mechanisms rather than a separate hard-coded chart. Validate the compatibility of each transition. In stochastic mode vary supported mechanisms and parameters independently where compatible, including variation within composed programs.

## 3. Stochastic generation requirements

The generator must expose configurable structural choices with nontrivial support: foundation/sector or symmetry choices, round count, stitch vocabulary, expansion schedule, motif count and supported group size, chain length/spacing or bridge program, and compatible round transitions as applicable. Not every combination is valid; use conditional eligibility and explicit bounds. Provide a documented supported parameter/transition matrix and avoid unsupported combinations. Do not advertise combinations that cannot be generated.

Use existing procedural glyph samplers, conditional distributions and prototypes rather than replacing them with a finite atlas or fixed shapes. Where a construction chooses topology, condition the glyph sampler on that choice. Preserve stochastic style and geometry at coherent scopes; retain exact motif replication as a useful deterministic mode and controlled variation as a stochastic mode. Randomness must not break target identity, group cardinality, recurrence or label meaning.

Support independent reproducible generation by seed and effective configuration. Include distinct structural and appearance parameters and record them. Document rejection/retry policy, bounds and any consequent sampling bias. Do not silently fall back to a fixed reference or legacy scene on failure. Expose family/mechanism sampling controls to permit later corpus mixture calibration.

## 4. Geometry and annotation

Use explicit target-to-port correspondence with the geometry conventions from the governing schema. Do not treat circular ring spacing or OBB clearance as the primary construction rule. The accepted reference scenes must visibly communicate attachments, coherent repetition and appropriate density/negative space. Bounded adjustment may change visual spacing, scales or guide curves, but not semantic structure.

Define and report tolerances for anchor residual, closure or bridge endpoint alignment, motif equivalence, visibility, and unacceptable contact. Choose tolerances based on glyph scale and the selected chart convention; include their numerical values and rationale in implementation evidence. Allow necessary shared-base contact and overlapping boxes. Reject obvious unintended symbol occlusion or off-canvas placement; distinguish ink collisions from box intersections. Where a geometric quality check is only heuristic, document that limitation.

Preserve 1280×1280 default scene output, canonical existing IDs and YOLO OBB format (`class_id` plus eight normalized corner coordinates), one label per approved detection glyph, and existing compound granularity. Keep deterministic draw/label order and stable instance mapping. Do not emit labels for abstract targets, motif containers or children inside a compound. Any changes to lower-level renderer behavior must preserve legacy outputs/contracts or be isolated to the new path. Validate dimensions, bounds, finite values, nondegenerate boxes, known classes, glyph/label cardinality and drawing/box transform agreement.

## 5. Observability and public usage

Provide a documented Python entry point and convenient reproducible invocation for single scenes, deterministic reference cases and batch export; choose idiomatic repository integration. Keep intermediate records accessible without requiring source inspection. At minimum produce or expose:

- Sampled program/configuration and stage summaries.
- Semantic graph or equivalent annotated construction diagram/table: target creation, references, order, membership, output multiplicity, closure/skip accounting.
- Glyph mapping including class, semantic provenance and relevant compound ports.
- Spatial anchor and intended-contact overlay, with residuals and rejected-attempt diagnostics.
- Final rendered chart and OBB overlay, plus raw image/labels.
- Seed, scene identity, structural signature and sampling/realization provenance.

Existing notebook/checkpoint conventions are useful, but no mandatory notebook redesign. A batch should not retain all intermediate scene images in memory or write large diagnostics for every scene by default. Debug traces must be reproducible for selected scene identities.

## 6. Corpus export and leakage controls

Provide a bounded-memory batch workflow that accepts count, seed namespace or explicit seed set, effective configuration, output location and documented split policy. Export paired PNG/YOLO label files in a usable train/validation structure (and optional test), with compatible class/data metadata and a manifest. Keep repository datasets and existing configs unchanged unless an isolated new config is needed. Fail safely on incompatible existing outputs; make interrupted runs auditable and resumable or explicitly restartable without silent duplication. Use deterministic artifact names and avoid filename/seed collisions.

Manifest records must identify attempted/accepted scene, seed and retry, configuration identity, generator revision, construction signature, split, image fingerprint, annotation identity or digest, and failure category for rejected attempts. Record aggregate counts and timing. Keep per-attempt failure accounting distinct from accepted scene counts; a requested accepted count must either be delivered or report the shortfall and reason. Enforce a finite retry/attempt budget.

Support at least two documented evaluation partition modes:

- **Independent-scene split:** disjoint scene/seed identities; no exact image duplicates across partitions.
- **Construction-group split:** structurally equivalent instances (according to a documented canonical signature) kept in one partition, to evaluate generalization beyond superficial variants. Require nonempty requested partitions and report infeasibility or imbalance rather than splitting a group silently.

Compute and report exact image duplicate rates, structural-signature counts/frequencies and cross-split intersection checks; describe signature equivalence and remaining near-duplicate risks. Equivalent crops, variants or augmentations of a single scene must not cross partitions if introduced. Do not claim these measures eliminate all leakage. Canonical construction signatures are not a substitute for perceptual evaluation. Preserve controls for later balancing across families and legacy/semantic sources; full corpus mixture optimization is deferred.

## 7. Acceptance evidence

### A. Mechanical acceptance (mandatory)

- All reference gates P0–P3 pass their semantic, geometric and annotation assertions. Fixed seeds reproduce scene structure and labels; verify image byte equality in the same environment for representative cases.
- Structural counts, target identities and operation/glyph mapping are unchanged across realization. Tests exercise invalid references, wrong target types, inconsistent compound counts, invalid transitions and rejection of infeasible geometry.
- Valid stochastic scenes satisfy the same invariants. Include tests showing structural diversity when appearance parameters are held fixed, and visual diversity within a fixed construction.
- Batch exports validate pair completeness, identifiers, split disjointness and duplicate diagnostics; test repeat invocation/interruption policy and bounded failure handling. No silent invalid artifacts or unauthorized ontology changes.
- Legacy generation remains selectable and existing relevant tests/contract checks show no newly introduced regression, distinguished from recorded baseline issues.

### B. Commission evaluation batch (mandatory evidence, provisional numerical thresholds)

Use an automated, declared evaluation protocol, separate from cherry-picked references. As a pragmatic commission default, request at least **300 accepted stochastic scenes**, with at least 50 in each of the solid, fan-containing, openwork-containing and composed/transition capability strata. Strata may overlap semantically; assign evaluation quotas explicitly and report overlap. In addition, run an uncurated draw from the default mixture and report outcomes without hiding rejected attempts. If resources prohibit the proposed sample count, record actual count, why, and any reduced confidence. Do not claim full completion of unexercised requirements.

Report attempted/accepted/retried/rejected counts, failure reasons by program, distinct structural signatures and frequency concentration, structural parameter distributions, class histograms, round/motif/target counts, and visual variation summaries. As a smoke check, each capability stratum must demonstrate more than one structural signature and variation across its intended tunable structural dimensions. If most draws collapse onto a few constructions, investigate and revise before declaring readiness. No empirically calibrated entropy, uniqueness ratio or chart-frequency threshold is asserted in advance. Report actual data so Owner can assess effective diversity.

Provide a reproducible contact sheet or gallery containing all deterministic references plus a fixed-seed selection of at least 24 stochastic scenes spanning capability strata and density/complexity ranges, including unusual or poor outcomes if observed. Include representative semantic/anchor/annotation checkpoints and rejection examples. These are visual review evidence, not a numerical substitute for realism.

### C. Scale readiness (mandatory evidence)

Benchmark a sustained batch with actual PNG/label/manifest writing, reporting hardware/environment, wall time, accepted scenes per unit time, retry burden, output bytes per scene and observed peak memory. Use sufficient scenes or repeated batches to distinguish startup from steady-state cost; report sample size. Estimate time and storage for 100,000 and 1,000,000 accepted scenes from the measured rate, clearly marking extrapolation and assumptions. Show that memory retention is not proportional to total requested count (through design and a meaningful bounded-memory check). Identify practical bottlenecks and any feasible targeted improvements.

There is no Owner-specified throughput, hardware budget or statistically validated minimum corpus size. Do not invent a guaranteed performance SLA, prove unlimited diversity by counting combinations, or equate duplicate-free exports with detector generalization. If observed performance, failure rate or structural collapse makes large-scale use doubtful, state that prominently and classify delivery accordingly. Actual detector training and calibrated realism evaluation are subsequent undertakings.

## 8. Non-goals and open empirical questions

Do not attempt exhaustive crochet operations, physical fabric validation, a universal grammar interpreter, semantic rectangular generation, new detection classes, detector retraining, distributed orchestration or unrelated cleanup. Structural and appearance distributions are engineering priors until real-chart comparison. No representative annotated real-chart corpus was supplied in this deliberation; ambiguous construction-to-detection mappings must not be resolved by broadening the ontology. Owner visual acceptance and downstream training efficacy remain open even after mechanical completion.
