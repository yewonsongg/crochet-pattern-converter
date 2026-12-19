# Generative schema — Amendment 01: diagrammatic realization and sampling authority

**Commission:** RAD-02 | **Date:** 2026-12-17 | **Status:** Governing amendment proposed for adoption through Owner commissioning of RAD-02.

**Base:** `evidence/rad-01/generative-schema.md` (2026-12-16). Read the base and this amendment together. This document supplements and, only where explicitly stated, refines the base's spatial realization and stochasticity provisions (§§4–7). It is scene-family agnostic; RAD-02 implements the specified subset in radial scenes only. The functional specification defines that subset. It does not mandate Python types, a general grammar engine, or a replacement renderer.

## A01 — Construction, graphical notation and detection are distinct

Construction plausibility remains mandatory. Physical crochetability is not asserted. The authoritative construction record specifies operations, targets, ordered outputs, motif membership and dependencies. The graphical realization expresses those facts through visible symbols. The detection record partitions those symbols according to the established sixteen-class ontology.

A visually grouped motif is not necessarily a compound detection object. A logical target is not necessarily a glyph, nor a single geometrical point. A semantically connected construction is not necessarily connected ink. Conversely, disconnected ink does not imply disconnected construction.

Preserve class IDs 0–15 and existing annotation granularity. A supported shared-base compound retains one detection, with explicit constituent multiplicity and distinct semantic outputs. Independently drawn primitive stitches in a motif remain independent detections; do not add a motif-level box or duplicate labels inside compounds. Do not classify a visually fan-like group as `increase` solely because of its group membership or common semantic target. Unsupported mappings remain explicit and are not solved by silently changing class definitions.

## A02 — Logical target, binding location, and visible termination

Distinguish these meanings, even if implemented in a compact record:

| Concept | Meaning |
|---|---|
| Logical target | Stable, typed construction identity and provenance; can exist without coordinates or ink |
| Binding location | A declared realized site or locus on the target used by a particular operation or group |
| Glyph port | A geometric feature of a rendered object associated with a binding or semantic output |
| Graphical clearance | The intentional visible separation or contact convention between independent glyphs, relative to a binding |

For a point attachment, producer and consumer still refer to the same logical target and intended binding. A consumer's visible base may be intentionally offset from that binding along the appropriate direction, or a permitted local realization may separate visible terminations. Validate the intended offset/alignment and measured residual separately; do not report the designed clearance as an attachment error, or make arbitrary displacement valid merely by declaring a new target coordinate. Producer/consumer provenance and the intended location must be inspectable.

For a structure such as a foundation ring or chain space, several operations may bind at distinct ordered locations on the same logical target. This is not equivalent to a shared-base compound. The binding location must be consistent with the target geometry and operation policy; it is not a free nearest-neighbor choice. Outputs remain individually addressable. Target reuse, retirement and ordered bindings are validated according to the supported construction program.

Graphical contact policies are relationship-dependent. Independent stitch-to-stitch and stitch-to-foundation connections normally admit positive visible clearance. Chain links may be touching, near-touching or separated according to a chart convention. Bridge endpoints and stitch-to-space placements have distinct alignment/clearance requirements. Internal compound geometry remains governed by upstream glyph generation and semantic conditioning. Do not apply generic inter-object separation inside a compound. Overlapping OBBs alone are neither proof of contact nor a reason for rejection. Evaluate visible ink and symbol distinguishability in addition to intended anchors.

Clearance is scale-aware (e.g., defined relative to local stroke thickness or glyph dimensions, with raster-resolution considerations); it is not an unqualified global pixel constant. Its realized value may vary by relation and chart style. Numerical tolerances and permissible adjustment ranges are implementation choices that must be recorded and exercised. Bounded geometry adjustment cannot change construction or the agreed glyph mapping. If a realization cannot satisfy the declared constraints, reject explicitly or initiate a recorded bounded retry. No silent deletion, class change, topology repair or excessive shrinkage to make a check pass.

## A03 — Symmetry and occupancy

Rotational recurrence governs repeated construction, not absolute stitch population. A sector may contain multiple ordered sites or stitches, and its width may evolve through stages. Distinguish symmetry order, population per sector, number of construction outputs, number of annotated objects, and circumferential/radial occupancy.

A solid phenotype should exhibit reasonably continuous occupied bands where the construction intends solid fabric, while preserving distinguishable successive rounds. Intentional gaps in fan/openwork phenotypes are not defects to be filled indiscriminately. Density arises jointly from construction population, expansion schedules, dimensions, spacing and realization. Geometry must not change semantic populations to meet a density target. Scene scale alone does not establish density or naturality.

No universal numerical occupancy threshold or physical gauge rule is established by the supplied charts. Metrics and guide curves can be radial-specific, with provisional ranges calibrated by visual evidence.

## A04 — Parameter authority and upstream fidelity

The existing procedural symbol ontology, sampling configuration, component definitions and registry remain authoritative for intrinsic glyph appearance except where an explicit higher-order condition or selected graphical policy requires a controlled override. Higher layers constrain lower layers; they must not silently replace them with unrelated samplers, hard-coded graphical defaults, or stale duplicated distributions.

| Authority | Examples |
|---|---|
| Construction program | Stitch type, multiplicity, ordered dependencies, bridge link count |
| Graphical sampling policy | Parameter sharing scope, intentional style correlation, selected scene convention |
| Upstream glyph/component sampler | Intrinsic shapes, conditional distributions, component geometry and supported variants |
| Spatial realization | Position, orientation, supported fitting, declared clearance and port mapping |

A change to an upstream distribution must affect eligible downstream samples where that parameter is inherited, subject to conditional applicability, sample scope, fitting and rejection. Where it is overridden or normalized, state why and make the effective behavior visible. Not every parameter must propagate unchanged: e.g., an increase's count may be fixed by construction; geometry may normalize absolute stem length while retaining relevant shape ratios. A child component can have its own upstream declaration or conditional override; do not promise that a primitive's distribution necessarily controls all compound children.

Provide inspectable provenance for requested, inherited, conditioned, overridden, sampled and realized values as applicable. Document parameters with no effect on a given path. Preserve the Owner's ability to change the supported upstream distributions and observe consequences without rewriting placement code. Upstream global configuration changes are not a permissible shortcut for calibrating one scene family.

## A05 — Construction recurrence and graphical correlation are orthogonal

**Refinement of base §6:** graphical homogeneity is not a semantic invariant. High construction coherence can coexist with intentionally heterogeneous per-symbol appearance for detector training. Naturality establishes meaningful construction relationships, not a mandatory upper bound on class-preserving visual variation.

Expose graphical sampling scope separately from structural sampling: scene, stage/round, motif definition, motif instance, glyph instance; component sampling respects the established upstream component policy. Shared prototypes and exact recurrence remain useful for naturalistic and deterministic modes. Independent glyph sampling is also an explicit capability, not merely incidental pose jitter. Component-level independence may be supported where the existing upstream schema permits it; no blanket requirement to change all compound internals is imposed.

Allow at least naturalistic/coherently correlated and per-glyph-randomized policies, with documented intermediate scopes. Structural recurrence requires equivalent ordered operations and binding topology, not identical graphical parameters under every policy. Exact appearance symmetry is an optional controlled mode. Intentional style variation must retain class identity, valid attachment and labels; do not introduce ambiguity by randomizing class-defining traits outside supported distributions.

Maintain independent keyed random domains for construction, style, prototype scope, geometry and retries. A controlled appearance-only experiment must hold the semantic program fixed, even if a particular realization is rejected. A normal bounded generation retry may redraw a program only with explicit attempt provenance. Scene IDs, construction signatures and image digests remain distinct; graphical-only changes must not enter the construction signature. Signature changes for newly supported structural mechanisms must be documented/versioned as needed, including compatibility and split implications.

The relative utility of graphical correlation and randomization is an empirical detector-training question. No final corpus mixture is adopted here.

## A06 — Validation and scope boundaries

Validate semantic references/order, glyph mapping, intended binding and offset residuals, ink clearance/contact, OBB agreement, reproducibility and corpus integrity independently. Geometric plausibility is not detector efficacy. Use controlled paired renderings to isolate parameter propagation, clearance, density, distributed attachment and appearance scope. Do not treat qualitative reference images as exact measurement targets or render them as synthetic training assets.

The following are recognized future semantics, not implementation requirements of RAD-02: construction transitions and joins, starting chains, instructional marks and localized asymmetry; color conventions that communicate construction stages; richer noncircular/petal growth; rectangular, irregular and other scene families. Primary construction symmetry does not require instructional notation symmetry. Future extensions should preserve the distinctions in this amendment.

## Decision basis

Owner accepted construction plausibility, independent construction/detection ontologies, preservation of the legacy exposure generator, shared core with specialized radial realization, autonomous engineering discretion and internal validation gates. Post-RAD-01 visual review identified excessive pixel connectivity; reference analysis identified occupancy and distributed attachment as further priorities. Owner explicitly favored the availability of per-symbol heterogeneity as a potential robustness mechanism and deferred color conventions. The exact graphical parameter ranges and implementation choices remain delegated and provisional. No empirical detector-performance or population-level chart-frequency claim is made.
