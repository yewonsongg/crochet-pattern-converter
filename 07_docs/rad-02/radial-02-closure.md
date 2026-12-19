# RAD-02 closure · 17 December 2026

**Complete, subject to Owner visual acceptance.** The opt-in path passed the mechanical gates and delivered 800 accepted stochastic scenes plus paired fixtures. Its default export ran at 16.67 scenes/s here. The independent openwork stress run averaged 3.83/s. Owner judgment on visual quality is pending. Detector efficacy and production suitability remain untested.

Open [the A–F sheet](../../tmp/r2/review/pairs/pairs.png), [matching OBBs](../../tmp/r2/review/pairs/boxes.png), [30 stochastic examples](../../tmp/r2/study/selection.png), [the operator guide](radial-02-parameter-authority.md), [results](radial-02-results.json) or [the transferable ZIP](../../tmp/r2/RAD-02-review.zip). Within the ZIP start with START.md. It contains synthetic evidence only.

## Baseline and implementation

HEAD 8253a4c056171d637df56623a470f40855967a33. At intake 01_scripts/radial and 07_docs were untracked, including the previous delivery and supplied charts. The source digest matched RAD-01 c433c8e1051a0269cbcb345b5c23fa0d1b9c9fed7047bfe22b3dab110349e138. The evaluated generator digest is d4d45ba1a5c654c68a5e73bd9a95bc1b1452666d3419380d9085f494dbe8bcfb. Default RAD-02 config f6a755bb618908005e7f0cef46474c814006a2890e32d95d22b1b61b0b1eecfd. Run records include source and effective settings, with separate sampling file SHA-256 on new attempt rows. No commits, publication, upstream/config changes or edits to the provided commission files.

In 01_scripts/radial, calibration.py adds population, binding and appearance controls. program.py extends production and validation. glyphs.py passes conditions to the existing sampler and records overrides. bindings.py plans and audits ports. metrics.py measures thresholded masks. render.py retains the same alpha and OBB transform. export.py and __main__.py retain streaming and add policy selection. review.py supplies fixtures, probes and corpus checks. Added tests/test_calibration.py and [the notebook](../../02_notebooks/scene/radial-02.ipynb). The RAD-01 branch remains the default when no policy is supplied. Legacy scene.generate_scene_trace remains independently selectable. Canonical 16 classes, six exercised detection types and one box per approved glyph remain intact.

## Gate ledger

| Gate | Status and evidence |
|---|---|
| G0 · Q01/Q07 | Passed. Intake collection, importlib suite, 18 standalone scripts and same-host 500-scene baseline. Regenerated all four old references. PNG and label bytes match the preserved pre-edit fixtures. Executed 16 propagation pairs on isolated YAML files, including same-path cache invalidation in tests. The guide identifies active overrides and branch-specific distributions |
| G1 · Q02 | Passed. A0/A1 show positive separation versus connected controls. Verified residuals separately from threshold gaps, rejected displaced sites and reproduced real collision failures under a one-attempt budget |
| G2 · Q03 | Passed. B0/B1 compare widths 1 and 3 at the same symmetry. Quota solids exercised widths 1/2/3 and variable growth. Expansion outputs feed later operations |
| G3 · Q04 | Passed. C/D pairs and site tests cover primitive versus compound mapping, continued tops, wrong types, foreign inputs, repeated and displaced sites. Initial evenly spaced rounding duplicated a site for four stitches on five links. Widening the sampled interval resolved it. All nine supported size/length combinations now have strictly ordered distinct indices |
| G4 · Q05 | Passed. E pairs hold programs fixed, exercise real parameter variation, and preserve signatures. On P3 the five scopes yielded 1/1/1/6/42 distinct chain aspect ratios in scene/round/definition/instance/glyph order |
| G5 · Q06 | Passed mechanically. 16 pairs, 32 renders, no rejected pair or redraw. Thirty separately selected examples, full raw images, labels, overlays and trace files. Reviewed natural sources separately |
| G6 · Q07 | Passed. Full export readback, 30 digest replays, retry examples, both partition modes, unchanged legacy failure identities and measured performance below |
| G7 · Q08 | Delivered. Notebook cells executed with the repository interpreter, including manifest replay. CLI references matched F0–F3 right columns. Config guide, results, source and bundle supplied |

## Geometry and evidence interpretation

One ring glyph contains one chain ellipse per sector. Each supplies width ordered sites at ellipse parameters 2.05 × ((j + 0.5)/width − 0.5) radians about the outer normal. Ring component centers and logical attachment sites have separate counts. Each first-round input is used once. Later expansion words prescribe the number of distinct tops per binding. Geometry preserves that sequence and rejects cyclic inversions. The arch follows the inherited polar guide through the two post bar tips. Trimmed chords determine link axes. A space is one logical target. Its representative point remains the middle lip. Distributed members select nearest integer link indices at equal fractions from .10 through .90 of the index range, then bind to the selected ellipse's outward lip. One ordered site per member, no repeats. A later round consumes those separate tops. A crown increase still has one joined base and one detection.

The trace's bindings give source and consumer indices, logical target or interior junction, site, actual termination, expected and measured centerline displacement, maximum audited residual per consumer and mask distance. Interior link records measure the incoming half-trim and give the preceding visible port separately. The auditor reconstructs endpoints, locus and offsets with 0.25 px tolerance. Guide circles in anchors.png show mean radii. Orange marks offsets, purple outlines sites, red marks bases. The original contacts list records overlapping pixel counts and permitted counts.

Distances are minimum Chebyshev pixel-center distances between independent final-resolution alpha masks at ≥80/255. Zero means overlap, one means adjacent pixels. Positive policies require at least two. The measure is quantized and orientation dependent. Each adjacent link contributes half its configured trim. The legacy unrelated overlap heuristic rejects excess beyond max(2 pixels, 1.5% of smaller area), after local intended contact allowance. Require 70% visible ink, at least 20 threshold pixels and bounded boxes of area ≥9 px². No post-render erosion. Multiway overlap attribution still uses a last-owner mask. Of 1,299 mixed pairs with any pixels outside the allowance, replay attributed 1,284 to adjacent chain links and 15 to unrelated objects. The quotas added 846 adjacent and three unrelated. All were below rejection thresholds. The manifest field unexpected counts both kinds. No claim of zero unrelated contact.

Occupancy unions each glyph's angular span between extreme threshold pixels around its own mean direction, wrapping over 720 half-degree bins. Wide compounds include internal voids. Spans can cover different radii, so this is angular coverage, not fabric area. Maximum uncovered arc, mean radius and pitch relative to mean non-chain stem length accompany each band. First pitch uses the center as origin. The openwork band includes posts and links. Width counts inherited inputs per sector, objects counts detections, outputs counts exported opportunities. Global fitting uses 89% of available radius. Mixed scale ranged 54.49–150.37 px per nominal unit, median 90.43. Each failure starts a logged attempt, with no hidden fitting changes. The default budget permits four style/pose attempts on one program before redraw, up to twelve total. No redraw was needed in these evaluations.

## Visual comparisons

* A0 kept 65 labels. All 56 top attachments overlapped in contact mode. Separated top distances were 8–12 px. A1 retained 97 labels. All 36 consecutive link pairs went from overlap to 5–7 px distance. This makes round boundaries clearer as in 0001/0002. The uniform interruptions can look conspicuous. Connected links remain useful as in 0006.
* B0 changed 85 to 163 objects at six sectors. Five occupancy values increased from .26/.35/.42/.65/.55 to .58/.72/.65/.88/.80. B1 at seven sectors changed 99 to 190 objects and final occupancy .67 to .93. The denser bands approach the continuous look of 0003, though the central chain ring looks heavy and expansion still produces uneven radii. Among solid quota bands the median rose from .40 through .51 to .66 by initial width.
* C0/C1 compare one crown stitch with three/four distributed primitives. D0/D1 hold top multiplicity fixed and replace the joined group with separate labels, 97→109 and 134→155 total. These comparisons change construction. The broader band resembles the spacing in 0007, with much simpler edges than 0005. The arch program and link samples are held fixed within each pair. Global fit can change.
* E0/E1 increased prototype counts 4→31 and 9→155 at fixed label counts. Independent crossbars and link proportions vary visibly. The latter makes some repeated groups less uniform. F0–F3 compare old and new reference realizations. F4/F5 also change sampled programs at seeds 20/21. These integrated comparisons combine changes. All matched fixtures use the same seed within a pair. Poses use exact phase and no stem jitter, with configured clearance variation.
* The selection sheet includes the first four accepted scenes and smallest and largest remaining by label count per run. Mixed #26 has pronounced open wedges and mixed #431 has 267 labels with very fine stems. Both deserve close review. The regularity and simple circular structure remain unlike complex examples 0004/0009. Nonradial 0015/0019 informed separation only. No imagery was extracted for training.

## Corpus and regression evidence

| Run | Attempts / accepted | Train / val | Signatures / highest frequency | Seconds | Scenes/s |
|---|---|---|---|---|---|
| RAD-01 same namespace | 509 / 500 | 416 / 84 | 493 / 3 | 20.54 | 24.34 |
| RAD-02 default | 511 / 500 | 409 / 91 | 495 / 3 | 29.99 | 16.67 |
| Solid round | 75 / 75 | 58 / 17 | 75 / 1 | 5.47 | 13.70 |
| Fan glyph | 75 / 75 | 61 / 14 | 74 / 2 | 12.38 | 6.06 |
| Open glyph | 75 / 75 | 57 / 18 | 75 / 1 | 19.56 | 3.83 |
| Composed round | 77 / 75 | 62 / 13 | 75 / 1 | 4.96 | 15.14 |

The default draw accepted 131 solid, 138 fan, 125 open and 106 composed. Of the 231 arch programs, 112 used crown and 119 distributed. The quotas included 29 distributed open and 39 distributed composed. Solid width counts were 28/21/26. The results JSON's inherited shared_infill feature groups all multiple-output space infills, including distributed. Use binding_mode to distinguish them. The mixed detection counts were 10,369 ch, 10,247 hdc, 10,047 dc, 10,054 tr, 6,282 increase and 500 ring.

Mixed accepted 494 immediately, three on retry one, one on retry two and two on retry three. Eleven rejections were ink conflicts, eight solid, two fan and one composed. Two composed quota scenes each needed one retry. No shortfalls. Minimum visibility across new runs exceeded .807 and maximum binding error was below 1e−12 px. Every accepted pair passed digest, dimensions, label count, bounds and area checks. All 800 new PNG hashes were distinct. Within each run the measured cross-split scene, image and signature intersections were zero. Exact duplicates and incomplete restart handling retain the RAD-01 tests. Both modes also passed new replay tests.

Group mode hashes the program signature, scene mode the stable namespace-derived identity. RAD-02 sampled signatures use r2- plus SHA-256 of the ordered sector program including initial width and distributed flag. Sector rotations normalize through repeated identical sectors. Policies and poses are excluded. Explicit RAD-01 Program fixtures retain their original signature even when rendered with new clearances. Do not combine old and new datasets by concatenating partitions. Their signature formats differ, the two benchmarks share seeds and variants of the same identity must be grouped together. No perceptual leakage guarantee follows from exact hashes.

Intake default collection discovered 59 tests with the existing duplicate test_pipeline filename error. Importlib pytest before and after gave 46/13 and 53/13 pass/fail with identical failing IDs (ch3picot, crossed, increase, jb). All 16 isolated radial tests passed. Running 18 standalone scripts before and after gave 12 passes each, with those four plus together's stale function name and the scene 253 assertion. The script harness redirected only the stats report. Logs under tmp/r2 include base, post, collect, scripts, after-scripts, check and notebook.log.

## Scale and reproducibility

Same Linux host, Python 3.12.3, Ryzen 9 9950X VM, NumPy 2.5.2, OpenCV 5.0.0.93, CairoSVG 2.9.0, local disk and one streaming exporter. Some tests overlapped the study. Timings include startup in the exporter, pairs, metadata and SQLite, excluding later readback. First scene took .396/.430 s old/new. Last 400 averaged 24.96/16.71 scenes/s. Sampled RSS at 100 and 500 was 105.1/105.2 MB old and 106.0/107.2 MB new. The quota process reached 117.1 MB sampled. The exporter keeps scene-local masks and disk indices, with a 2 MiB SQLite cache. The analysis reader retains commission samples separately. Logical bytes per scene were 104,930 old and 110,218 new.

At these averages 100k/1M default scenes extrapolate to 1.67/16.66 hours and 11.0/110.2 GB, versus 1.14/11.41 hours and 10.5/104.9 GB old. The independent fan and open runs extrapolate to 4.59/45.86 and 7.24/72.43 hours, with 10.2/101.6 and 9.8/97.7 GB respectively. These are short-sample projections. Disk overhead, retries, index growth and contention may change them. Additional per-mask angle and distance work costs throughput. Independent mode also regenerates and rasterizes every eligible glyph. Shared modes reuse compatible prototypes and distance transforms use local rectangles. The measured rates support bounded experimentation. Profile SVG rasterization before planning large independent runs.

Run from the root with new output paths. Original commands follow. The report reader expects a completed study and a fresh selection directory. The ZIP contains the supplemental contact replay and aggregation scripts under tmp/r2, to run after regenerating these paths. Use the operator guide for single runs, inspection and YAML controls.

```bash
source .venv/bin/activate
export PYTHONPATH=01_scripts OPENBLAS_NUM_THREADS=1
python -m pytest --import-mode=importlib -q 01_scripts/radial
python -m pytest --import-mode=importlib -q --tb=short 01_scripts
python -m radial batch tmp/r2/baseline --count 500 --seed 302
python -m radial.review comparisons tmp/r2/review/pairs
python -m radial.review probes tmp/r2/review/probes
python -m radial.review study tmp/r2/study
python -m radial.review report tmp/r2/study
python -c 'from radial.review import analyze, Path; analyze(Path("tmp/r2/baseline"))'
```

Namespace 302 uses group splitting for both benchmarks. Namespaces 303–306 use scene splitting in family order. The gallery is separate from the independent evaluation protocol. Full manifests, measured histograms, prototype counts, scale, contact, retry and signature evidence remain local. The ZIP omits bulk corpus images, the supplied natural charts and SQLite indices. The results and visual evidence establish the tested envelope only. Owner acceptance, empirical realism, detector impact and any choice of corpus mixture remain open.
