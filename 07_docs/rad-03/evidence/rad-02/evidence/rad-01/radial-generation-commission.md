# Autonomous Codex commission — semantic radial generation

**Commission:** RAD-01  
**Date:** 2026-12-16  
**Mandate:** Implement and validate the corpus-capable semantic radial scene generator defined by the companion documents.  
**Governing documents:** `generative-schema.md`, `radial-generation-spec.md`.  
**Historical evidence:** `semantic-generation-architecture-snapshot.md` (2026-11-24, revision `8253a4c056171d637df56623a470f40855967a33`).

## 1. Instructions to executor

Execute this as one bounded autonomous commission. Inspect existing code, configurations, tests and relevant repository instructions before implementation. The historical snapshot is an evidence-backed starting point, not a guarantee of current repository state. Verify the material integration facts against the actual checkout; report discrepancies and reuse opportunities. Do not repeat the entire architectural investigation when targeted verification suffices.

Deliver the operational generator, not merely a design, a demonstration chart or a set of fixed randomized templates. Proceed through internal gates without requesting routine Owner approvals. Iterate within scope to resolve defects and collect evidence. Preserve functioning legacy generation, existing sixteen-class detection semantics and annotation granularity. Construction plausibility is authoritative; physical crochetability is outside scope. Large-corpus stochastic generation and minimal operational export are requirements, not optional stretch goals.

The companion schema governs semantics; the functional specification governs behavior and acceptance. This document governs execution. If they conflict, preserve explicit Owner intent and escalate material ambiguity rather than silently choosing a weaker interpretation. Implementation suggestions and illustrative counts are provisional unless explicitly required.

## 2. Authority and implementation discretion

You own technical design: Python representations, module boundaries, graph containers, serialization, algorithms, tests, compatibility adapters, caching, batching and optimization. Prefer reuse and minimal extension backed by inspection. You may depart from suggested implementation mechanisms without approval when the required meanings, outputs and guarantees are preserved. Avoid speculative generalization; shared semantic concepts may be lightweight while radial realization is specialized.

You may resolve ordinary fixture choices, numerical tolerances, bounded parameter supports, prototype-sharing policies, retry budgets and local performance decisions. Document their rationale and the actual operating envelope. Do not assume that illustrative reference programs are physically validated crochet instructions. Use established glyph morphology/metadata and unambiguous existing annotation conventions; unsupported mappings must be explicit.

You are not authorized to redefine or extend detection classes, add nested child labels to compounds, weaken construction validity, silently alter counts/attachments during geometry, remove required capabilities, break legacy compatibility, or undertake unrelated repository reorganization. Do not change global symbol sampling distributions merely to satisfy stale tests. Preserve user changes and follow repository instructions. Do not push, publish or initiate large production runs without authorization; report any local changes/commits made in accordance with repository conventions. If no convention authorizes commits, leave changes in the working tree.

## 3. Internal development gates

Gates are executor validation milestones, not Owner approval stops. You may adapt implementation ordering if it preserves their evidentiary purpose. Keep a concise gate ledger with status, evidence, defects and resolution. Never report a gate passed on planned or unexecuted checks.

| Gate | Undertaking | Evidence required before declaring pass |
|---|---|---|
| G0 — Baseline | Verify checkout, current relevant contracts, ontology, glyph ports, compositor/labeler, existing tests and repo conventions. | Recorded revision/working state, targeted source references, actual relevant baseline test results, known failures and integration strategy. |
| G1 — Semantic core | Establish lightweight authoritative semantic entities, typed references, construction order and mapping contracts. | Deterministic graph/records, independent validity tests including rejection of invalid references, reuse and multiplicity cases. |
| G2 — Solid radial vertical slice | Implement P0 through actual procedural glyphs, anchor realization, raster and OBB output. | Target lineage, compound output use, invariant counts, anchor diagnostics, final image/overlay, relevant tests. |
| G3 — Motif mechanisms | Implement P1 and reusable repeated shared-base construction programs. | Concrete motif instances and compatible bindings, visual recurrence, correct mapping and reuse of outputs. |
| G4 — Openwork and composition | Implement P2 and P3, chain sequence geometry, nonglyph spaces, subsequent infill and compatible stage transitions. | Target/endpoint lineage, open space geometry, combined construction reference and annotation checks. |
| G5 — Stochastic and corpus operation | Implement supported structural choices, conditional glyph sampling, deterministic seed scopes, rejection policy and batch export/splits. | Structural and visual variation tests, reproducibility, actual dataset export, manifest and split diagnostics. |
| G6 — Evaluation and integration | Execute functional-spec acceptance checks, batch diversity/failure characterization, sustained throughput and resource benchmark, relevant regression checks. | Raw summaries, representative artifacts, tested command lines, results and limitations. |
| G7 — Closure | Deliver implementation, usage documentation and concise evidence-backed closure. | Gate ledger, requirements traceability, changed paths, runnable examples, artifact locations, residual risks and explicit disposition. |

A failure at one gate does not authorize abandoning later requirements or masking the defect. Investigate, attempt bounded remediation, and continue independent work if possible. If a blocking decision or technical limitation remains, preserve the functioning partial implementation and report exact unmet requirements. Do not fabricate a successful closure.

## 4. Escalation and stop conditions

Routine technical choices do not require Owner involvement. Escalate only when a consequential issue cannot be resolved within the specification, such as:

- The current repository or real-chart annotation policy contradicts the established class mapping or compound granularity and no unambiguous supported alternative exists.
- A required mechanism cannot be delivered without materially weakening a semantic invariant, changing the detection task, breaking legacy behavior or expanding scope.
- A repository/environment constraint blocks meaningful verification and cannot be addressed safely in scope.
- Measured generation failure, collapse of structural variability or throughput makes the intended corpus use materially doubtful after reasonable targeted remediation.

When escalating, provide concrete evidence, attempted alternatives, recommended disposition, consequences and the minimum Owner decision needed. Do not halt independent work unnecessarily. Report provisional choices rather than claiming Owner acceptance. If the necessary Owner input is unavailable during execution, document the blocker and deliver the best verified partial result.

Bound the undertaking by the required mechanisms and acceptance evidence, not an open-ended pursuit of naturality. Do not undertake a physical-crochet solver, universal grammar, unrelated cleanup, distributed data platform, massive production batch or detector training. Avoid excessive speculative abstraction or exhaustive repo audits. Close when mandatory deliverables and evidence are supplied or a clearly described blocker prevents further in-scope progress.

## 5. Baseline issues and regression policy

The November snapshot reported 37 passing and 13 failing pytest tests under importlib mode, collection collisions in default mode, and 12 passing/6 failing standalone scripts. These are historical observations, not current expected counts. It also reported inconsistent glyph parameter fixtures and the nominal radial-253 scene expanding to 329 symbols. Recheck relevant areas and record actual current baseline. Do not fix unrelated failures or alter established sampling distributions simply to make tests green. Commission-specific fixes are permitted where justified; identify any changes in behavior and distinguish existing defects from newly introduced regressions. Preserve deterministic legacy behavior where the checkout already guarantees it.

## 6. Required deliverables

1. Working code for semantic radial generation, independently selectable from the exposure baseline, with scoped configuration and tests.
2. Usage documentation containing exact commands or callable examples for reference generation, independent seeded scenes, stochastic batch export, split policy and diagnostic replay.
3. Deterministic reference artifacts P0–P3 and representative stochastic contact sheet/gallery with semantic, anchor and OBB evidence. Store bulky generated artifacts in an appropriate ignored/output location; report paths and reproduction commands.
4. Evaluation and benchmark summaries, including actual tested sizes, diversity/signature statistics, failures, retries, split checks, throughput, memory and scale extrapolation. Retain manifest/example outputs or reproducible paths, not enormous generated corpora in version control.
5. A self-contained `radial-generation-closure.md` (or repository-conventional equivalent) for the Owner and external deliberative collaborator. Include repository revision and working state, implementation overview, actual supported construction mechanisms and parameter/transition support, mapping conventions, gate ledger, requirements-to-evidence matrix, tests/commands/results, visual artifacts, known limitations, baseline/regression distinction, deviations and remaining obligations.

Closure disposition must be explicit:

- **Complete, subject to Owner visual acceptance:** all mandatory capabilities and mechanical/evaluation evidence delivered; empirical detector performance is not claimed.
- **Partial:** verified useful delivery with any mandatory capability or substantial acceptance evidence missing, or unresolved practical corpus-readiness concerns. State what remains and why.
- **Blocked:** no meaningful functioning vertical slice or a fundamental unresolved constraint prevents progress. Preserve findings and identify required decision or dependency.

No self-certification of natural-chart fidelity or no-leakage guarantees. Report observed evidence; distinguish verified results, inferences, and limitations. Owner retains final acceptance.

## 7. Decision provenance and provisional details

Established through Owner deliberation: construction plausibility; corpus-capable stochastic generation; independent construction and detection ontologies with existing detection conventions preserved; scene-family-agnostic core and radial specialization; legacy exposure baseline; hierarchical variability; natural within-scene composition; architectural invariants D11–D26; technical delegation; autonomous internal gate sequence.

D07–D10 are carried forward as the previously proposed default directions: coherent closure/transition representation without executable instructions, multi-seed visual evaluation, commission-relevant debt only, and corpus deliverables. D10 is superseded where necessary by the later corpus-capable scope: minimal operational exporter, split controls and scale evidence are mandatory, not deferred production infrastructure.

Numerical evaluation batch sizes, example counts, default split modes and benchmark reporting protocol in the functional spec are delegated design defaults, not Owner-specified research thresholds. No calibrated chart corpus, explicit throughput target, or agreed perceptual similarity metric was supplied. Do not treat those missing empirical data as grounds to omit mandatory capability work, nor claim that the defaults establish statistical adequacy. Report any material changes to the defaults and their implications.
