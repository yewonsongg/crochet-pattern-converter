# RAD-02 — Reference analysis and evaluation guide

**Date:** 2026-12-17 | **Status:** Qualitative supporting evidence; not a normative specification or a statistically calibrated distribution.

## 1. Evidence and limits

The Owner supplied ten representative natural-chart images, selected informally; the radial/nonradial split was arbitrary and is not a sampling quota. Original files are included unmodified under `evidence/natural-charts/` from `drive-download-20261217T163338Z-1-001.zip`. RAD-01's gallery and closure/operator guide are under `evidence/rad-01/`. The gallery is a composite, not native-resolution individual chart output; regenerate the P0–P3 references and comparable seeded examples using the closure guide if full-resolution overlays are needed. The full RAD-01 review bundle and manually labeled real-chart overlays were not supplied.

The charts support a qualitative evaluation of symbolic presentation. Eight images visibly carry Punto Art branding; the remaining two are not attributed here. This corrects the earlier conversational estimate of nine and reinforces the same limitation: the sample is clustered by graphical style. No independent-author count, class-annotation policy, actual ink-distance histogram, or proof of physical crochetability has been established. Watermarks, background grids, logos, color, scan/compression and resolution may confound naive pixel analysis. No source is to be copied as a generated training image, motif trace, asset or validation ground truth. Use reference files locally for comparison only; preserve source credits. Keep them outside synthetic exports and do not publish/commit them without authorization.

## 2. Reference inventory and observations

Observations below refer to visible notation; attachment intent is inferred where no instructions or manual labels accompany the chart.

| File | Native size | Observations and usefulness |
|---|---:|---|
| `real_0001.png` | 800×800 | Separate bands of ring chains, cross-like stitches and connected V-shaped forms; clear visual distinction of independent symbols. Useful for relative separation and foundation presentation. |
| `real_0002.png` | 800×800 | Central ring, sparse radial symbols, V-shaped groups, localized origin marks. Positive gaps between many distinct symbols. Useful to distinguish deliberate sparse construction from unwanted connected stems. |
| `real_0003.jpg` | 736×736 | Relatively dense circular stitch bands, ordinary and V-shaped forms, localized seam/origin; strong circumferential occupancy. Primary solid-round reference. Color contributes to round differentiation; compare shape as well as color. |
| `real_0004.png` | 924×924 | Complex colored concentric construction with varied grouped forms, chains and decorative boundary. Some conspicuous touching ink; not all contact is undesirable. Higher-complexity reference, not a target for full reproduction in RAD-02. |
| `real_0005.jpg` | 736×727 | Fine monochrome lace with repeated arch systems, densely populated bands and scalloped edge. Useful for distinguishing open spaces, dense infill, and intentional band spacing without reliance on color. |
| `real_0006.png` | 800×800 | Elongated chain-defined petals and central structure; chain links frequently touch or nearly touch. Extreme noncircular growth remains deferred. |
| `real_0007.jpg` | 736×736 | Repeated broad fan-like bands of individually distinguishable stems near chain spaces, with more elongated outer chain decorations. Primary distributed-attachment and independent-versus-compound morphology reference; exact construction and labeling are not verified. |
| `real_0009.jpg` | 736×736 | Floral sectors with chain loops, shared-base-looking groups and localized protrusions. Useful for understanding persistent sectors and diverse space filling. |
| `real_0015.png` | 800×800 | Center-out square, dense regular rows/bands, directional corner changes and localized notation. Supports the transferability of inter-glyph separation and occupancy concepts, not a RAD-02 square-generation requirement. |
| `real_0019.png` | 800×800 | Irregular row-based diagram with varied boundaries and local direction markers. Independent symbols are typically visibly differentiated; supports generality of graphical separation outside radial layouts. |

## 3. Comparative diagnosis

| Dimension | RAD-01 evidence | Reference tendency and refinement |
|---|---|---|
| Inter-glyph contact | Closure explicitly intends zero centerline gap; gallery shows long connected stems and branching forms | Many independent symbols in natural references have positive visible clearance despite clear alignment. Support calibrated gaps; retain contact variants and chain-specific conventions. |
| Intra-compound contact | Shared-base compounds connect, with one detection per compound | Connected compound forms remain legitimate; do not split or duplicate labels. |
| Circumferential occupancy | Solid #10 and fan #25 visibly sparse; solid #1 and #71 denser yet branching | `real_0003` has pronounced continuous bands. Vary initial population independently of sector count; address spacing and expansion as well as clearance. Do not eliminate natural sparse/open phenotypes. |
| Round differentiation | Continuous radial stems obscure boundaries in some examples | Visible gaps, locally appropriate symbol dimensions and occupied bands make successive rounds legible. Color is a potential later aid, not a dependency of this commission. |
| Chain-space bindings | RAD-01 crown attachment uses outer lip of middle link | `real_0007` suggests broad distributed placements along a shared structure, and `real_0005` demonstrates diverse infill. Test a distributed mode alongside the existing crown mode. |
| Graphical correlation | Scene stroke and stage prototypes shared by RAD-01 | Common style within reference charts supports naturalistic mode; Owner also explicitly wants independent symbol phenotypes for domain randomization. No optimal correlation level inferred. |
| Local asymmetry | RAD-01 regular cyclic structural recurrence, no rendered joining/turning marks | Natural charts often include origin/transition marks; later semantic/instructional generation, not random interstitial insertions now. |

RAD-01 closure reports 800 accepted stochastic images, 497 distinct structural signatures in the 500-scene mixed evaluation, 493/500 first-attempt successes, and 22.32 accepted scenes/s on the reported VM. These are historical operational measurements, not reference-chart measurements or required RAD-02 performance thresholds. See closure §§Construction and operating envelope, Spatial and export checks, Evaluation and scale. Its six exercised classes are ch, hdc, dc, tr, increase and ring. The earlier slot-first exposure generator remains valuable for other classes.

## 4. Evaluation procedure for the commission

For matched comparisons, preserve source program, relevant prototypes/seed scopes, global rotation, canvas and render scale where practicable; identify every deliberately changed variable and any necessary fitting change. Where the mechanism necessarily changes construction (density or distributed versus compound mappings), keep comparable shared conditions and explicitly identify changed program, population and label counts. Do not present these as appearance-only pairs.

| Pair | Comparison | Primary reference and review question |
|---|---|---|
| A | Same program, connected vs separated independent glyphs | 0001/0002/0003: can a reader distinguish neighboring symbols without losing intended attachments? |
| B | Sparse vs higher occupancy solid programs, clearance held at a common policy | 0003/0005: do rounds read as bands rather than branching trees; are intentional voids preserved? |
| C | Crown vs distributed space binding; same arch where feasible | 0005/0007: do bases follow the selected target locus and remain legible? |
| D | Shared-base compound vs independently annotated fan-like group | 0002/0007: does the mapping respect actual visual object boundaries? Show separate labels and counts. |
| E | Same construction, shared vs independent glyph phenotypes | Natural examples establish coherent baseline; randomized variant is deliberately non-naturalistic. Are all class identities and target relations preserved? |
| F | RAD-01 vs integrated RAD-02 across representative seeds/families | All radial references: does the combined result improve diagrammatic plausibility without flattening structural diversity? |

Use raw chart and OBB overlays side by side (and binding/clearance overlays on selected pairs). Show comparable image scales, sample IDs, configuration and captions. Include examples at low and high density, chain contact variants, compound cases, and poor/rejected outcomes. Review natural references separately rather than intermixing them with synthetic data exports. Annotated real-chart examples were not supplied; preserve established synthetic annotation conventions rather than infer new ones from appearances.

Quantitative diagnostics on synthetic outputs should supplement visual inspection: signed/unsigned ink gap or touch metrics on expected object pairs (state threshold and anti-aliasing convention), unexpected inter-object contact, occupancy by stage with a defined angular measure, radial spacing/round separation, bindings per target, prototype scope/variation, and label visibility/integrity. Any optional measurements on natural charts must document selected clean regions, resolution, thresholding, uncertain boundaries and sample size. Do not infer population statistics or train on the ten supplied examples. A numerical surrogate is not an automatic realism score.

## 5. Deferred findings

Color can encode rounds; local join/start/instruction notation can break otherwise meaningful construction symmetry; longer chains and multi-round inheritance can create noncircular boundaries. These are retained research directions. RAD-02 should not implement them merely because they appear in this collection. The existing generator need not support every chart shown to pass the present functional requirements.
