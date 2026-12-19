# RAD-03 — Baseline evidence and morphological rationale

**Date:** 2026-12-17 | **Status:** Supporting deliberative rationale, not an independent requirement document.

## 1. Baseline disposition and evidence

Owner accepted RAD-02 following inspection of the paired charts/OBBs, 30-scene stochastic selection, operator guide and results. Its mechanical delivery is retained; no new independent code audit or rerun was performed during this deliberation. Treat the [closure](evidence/rad-02-delivery/radial-02-closure.md) and [machine-readable results](evidence/rad-02-delivery/radial-02-results.json) as reported execution evidence. Revalidate relevant facts at G0.

The supplied [parameter-authority guide](evidence/rad-02-delivery/radial-02-parameter-authority.md) establishes the intended upstream contract. The [selection sheet](evidence/rad-02-delivery/selection.png) shows the first four accepted examples and label-count extremes per run, not a representative random sample by itself. The natural charts remain the same ten informally selected local references bundled under `evidence/rad-02/evidence/natural-charts/`; the radial/nonradial split was arbitrary and authorship/style is clustered. The existing [reference analysis](evidence/rad-02/radial-02-reference-analysis.md) remains useful. No annotated real-chart benchmark or statistically calibrated distribution was supplied.

| RAD-02 reported result | Relevance to RAD-03 |
|---|---|
| 800 accepted new stochastic scenes; 800 distinct PNG hashes | Strong operational evidence, not proof of morphological diversity |
| Mixed run 495 signatures / 500 accepted; 511 attempts | Reproducibility and broad signature variation within current grammar |
| 494/500 first attempts in mixed run | Useful robustness context, not a hard SLA |
| 16 isolated radial tests passed; full suite 53 pass / 13 fail, same historical IDs | Recheck both relevant current baseline and changes |
| 16 paired propagation probes across round and glyph policies | Preserve parameter ownership and conditional sampling |
| Default 16.67 scenes/s; 3.83/s in independent openwork stress; ~107 MB sampled RSS at 500 default scenes | Measured operating envelope; stress runs differ in construction as well as appearance scope |
| 6 of 16 classes exercised: ch, hdc, dc, tr, increase, ring | Scope is limited, but classes alone do not determine expressive capacity |

Accepted visual improvements include inter-object individuation, dense solid rounds (B1 final angular occupancy .67 to .93), and broad independently annotated distributed groups. Some separation is conspicuous or exaggerated; naturality remains configurable, not a new calibration target for this commission.

## 2. What the selection and controls reveal

### Initial width is a family-limited mechanism

From the results JSON mixed.width:

| Initial sites per sector | Accepted scenes / 500 | Share |
|---|---:|---:|
| 1 | 411 | 82.2% |
| 2 | 43 | 8.6% |
| 3 | 46 | 9.2% |

The operator guide explicitly identifies width/growth as solid-only. Mixed accepted family counts were solid 131, fan 138, open 125, composed 106. The separate fan/open/composed quota runs each used width 1 for every scene; only the solid quota exercised 1/2/3. This is an architectural/sampling restriction rather than evidence that natural fan or lace charts generally start sparse.

The stochastic selection's dense solid charts (solid-2, solid-44, mixed-0, mixed-431) demonstrate the value of the mechanism. Many other scenes retain sparse branching interiors. The remedy is to make population and ordered stage development general to compatible programs. Leave intentionally sparse options available.

### Single-event openwork and one-kind frontier

The current guide and closure describe chain arches, a logical space, crown/distributed modes and subsequent continuation. The visual selection of open/composed examples predominantly shows a single large arch band and narrow branches inside/outside it. Mixed output has 231 arch programs, 112 crown and 119 distributed. The reported model exports spaces and supports subsequent infill; RAD-01's architecture retired post tops for that stage. The RAD-02 guide describes a program-level distributed selection. Verify actual current contracts rather than infer exact limitations merely from the report.

A richer natural lace phenotype can combine multiple openwork/infill transitions, use both top and space opportunities where appropriate, and choose localized/different modes in different stages. Repetition of a mechanism should be demonstrated within one program, not merely across images. No need to build a general crochet interpreter.

### Heights, narrowing and terminal patterns

Upstream procedural standalone symbols already expose intrinsic morphology. The RAD-02 guide reports a normalized 165 local-pixel stitch stem, then normalization to stage length. That does not establish whether all class-conditioned height relationships are erased in the final chart; it is a concrete reason to test and expose relative height authority rather than assume it.

Expansion and distributed infill already exist; joined-top convergence and terminal picot operations are natural further ways to diversify shape and boundaries. Convergence reduces frontier outputs, not necessarily radial distance. Do not assert physical crochetability. The older architectural snapshot confirms existing procedural together and picot generators, but their ability to support the necessary scene-level geometry has not been verified. Existing standalone test inconsistencies warrant targeted baseline/contract checks, not arbitrary sampling changes.

### Instructional marks

Owner's original interstitial mechanism was an attempt to simulate the localized asymmetry of chart notation. Origins, joins and instructions are meaningful, yet should be separated from core construction. Basic eligible slip-stitch transition notation is a useful secondary extension; broader loop/joining-bar interpretation remains deferred rather than guessed.

## 3. Existing class inventory and selected scope

Source: historical [architecture snapshot §5](evidence/semantic-generation-architecture-snapshot.md); verify against current canonical ontology.

| IDs / class names | Disposition for RAD-03 |
|---|---|
| 0 ch; 3 hdc; 4 dc; 5 tr; 8 increase; 13 ring | Retained; extend composition, and use both compatible chain and magic variants of ring |
| 2 sc; 6 dtr | Mandatory contextual short/tall integration and class-height diagnostics |
| 7 together | Mandatory ordered multi-input to single-output convergence; one compound box |
| 12 ch3picot | Mandatory terminal-decoration mechanism; one compound box |
| 1 slst | Secondary bounded basic transition, conditional on established interpretation and completion of core mechanisms |
| 9 post; 10 crossed; 11 rounded | Secondary only if directly useful, unambiguous and bounded after core mechanisms; not a completion quota |
| 14 loop; 15 jb | Deferred. Do not infer instructional semantics from shape alone |

Thus the required target structurally exercises ten existing detection classes (six retained plus four), not all sixteen. Magic ring is a variant of ID 13, not an eleventh class. A label count is evidence of execution only; meaningful context, output lineage and visual distinction must also be demonstrated. The exposure baseline remains the broad-coverage pathway. Existing upstream conventions, compound child sampling and IDs remain authoritative.

## 4. Qualitative reference anchors

Use the charts as broad morphology guides, never exact templates or synthetic assets.

- `real_0003` — continuous solid bands and distributed increases; dense composition with distinguishable rounds.
- `real_0004` — complex multi-band radial organization and varied decorative/notation boundaries; not a demand to replicate its structure or colors.
- `real_0005` — recurring open space and infill in lace; useful reference for repeated transitions rather than a single arch band.
- `real_0007` — broad groups within a structured openwork context, visually distinguishable independent stitches.
- `real_0009` — localized sector development, decorative edges and varied grouped forms; supports exploring meaningful terminal geometry and convergent structures.
- `real_0006`, `real_0015`, `real_0019` — richer noncircular/row examples retained as future considerations. No square, irregular or elongated-petal generator is commissioned here.

Exact author-intended stitch operations and box annotations are not established from these images. Use existing generator semantics and explicit mapping rules, not image-to-grammar reverse engineering of individual natural charts.

## 5. Comparative evaluation intent

RAD-01 established semantic construction; RAD-02 established diagrammatic controls. RAD-03 tests structural composition. The most informative new comparisons therefore isolate mechanism changes while accounting for genuine program/label differences:

| Comparison | What it establishes |
|---|---|
| Same symmetry, different population within fan/open/composed | Density no longer restricted to solid family |
| Single arch band vs repeated space/infill stages | Reusability and meaningful structural depth |
| Single-kind vs mixed frontier, followed by valid use | Different opportunity types can coexist and be consumed |
| Same supported program with coherent short/tall options and matched appearance | Relative-height policy survives fitting and preserves glyph identity |
| Ordinary/expansive continuation vs convergence then subsequent work | Many-to-one semantics, changed output count and actual joined-top morphology |
| Chain vs magic foundation; undecorated vs explicit picot boundary | Meaningful foundation/terminal variation with correct mapping |
| RAD-02 vs integrated RAD-03 | Morphological contribution and retained graphical controls |

Do not claim the structural comparisons preserve an identical program or labels where they do not. Report program edits, counts and realized global scale. A fixed-seed appearance-only paired diagnostic should still preserve structure/signature; do not silently redraw another construction to achieve success.

## 6. What is not yet established

Unique signatures cannot establish that a million scenes possess useful morphological diversity. Exact pixel hashes and split isolation do not prove generalization to real charts. Neither the desired mixture of naturalistic vs independently randomized appearances nor the primary classes' relative frequency targets have been empirically determined. The detector has not been tested against a held-out real-chart benchmark after these commissions.

After RAD-03, the deliberative recommendation is to prioritize a bounded detector experiment (legacy exposure, semantic scenes, mixture; control shared class support and document full-ontology evaluation separately) before another major generator expansion. This is a future decision, not authorization for training or a new production corpus within this commission.
