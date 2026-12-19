# RAD-01 closure and operator guide

**Disposition — Complete, subject to Owner visual acceptance.** 17 December 2026. The separate semantic radial path produced all four references and 800 accepted stochastic exports across two evaluations. The 800 images had distinct PNG hashes. This is mechanical and operational evidence only. Chart fidelity, physical crochetability, downstream detector performance and the best mixture with legacy exposure data remain unverified.

Start with [the review sheet](../../tmp/rad/review/gallery.png), [P3 anchors](../../tmp/rad/review/P3/anchors.png), [P3 boxes](../../tmp/rad/review/P3/obb.png) and [measured distributions](radial-generation-results.json). The sheet and full traces are local ignored artifacts. The commands below regenerate them on a fresh checkout.

## Checkout and integration

HEAD was `8253a4c056171d637df56623a470f40855967a33`, exactly the snapshot revision. At intake only the supplied `07_docs/` was untracked. Added `01_scripts/radial/` including tests, this guide and `07_docs/rad-01/radial-generation-results.json`. The evidence runs record the base commit plus source digest `c433c8e1051a0269cbcb345b5c23fa0d1b9c9fed7047bfe22b3dab110349e138`. No prior sources, configs, datasets or governing documents edited. No commits, pushes, training or production runs.

Targeted checks confirmed the historical integration findings. In `01_scripts/scene/pipeline.py`, `generate_scene_trace` can reconstruct slots after changing effective outer population. `scene/composition.py` rotates and translates local SVGs. Its placement objects do not express this path's required port scaling. The new path bypasses both, reusing `scene/seeds.py`, `generation/core/sampling`, `generation/registry.py`, `rasterization/svg.py` and `labeling/obb.py`. Compound `placements` in `generation/compound/increase.py`, chain ring dimensions in `generation/instructive/ring.py`, centered stem anchors in `generation/core/svg/stitch.py` and ellipse dimensions in `generation/primitive/ch.py` are applicable. Checked the actual 16 entries in `06_configs/data.yaml` and sampling ontology. The registry's auxiliary name list also mentions arrow, which is outside this contract. No material change from the snapshot or conflicting annotation policy found.

## Running and replaying

From the repository root in Bash, use the existing environment. Each output directory must be new. The example commands use fresh names separate from measured artifacts.

```bash
source .venv/bin/activate
export PYTHONPATH=01_scripts
python -m radial refs tmp/example-refs
python -m radial single tmp/example-one --seed 7170187484237492436
python -m radial single tmp/example-retry --seed 14257229590771857658 --options '{"families":["open"]}'
python -m radial batch tmp/example-scenes --count 100 --seed 55 --mode scene
python -m radial batch tmp/example-groups --count 100 --seed 56 --mode group --val 0.2 --budget 12 --options '{"families":["fan","composed"],"groups":[3,4]}'
python -m pytest -q --import-mode=importlib 01_scripts/radial
```

As Python calls with that same import path, `radial.program.sample(seed, options)` returns family and Program. `construct(program)` returns immutable stages. `radial.render.render(program, style_seed, pose_seed, exact=True)` repeats poses without per-instance length jitter. A rejected realization raises `radial.geometry.Rejected`. For batch-equivalent sampling iterate `radial.export.attempts(seed, options, budget=12)` for (record, result or None). `diagnostic(path, seed, options)` writes a trace and overlays. `export(path, count, namespace, options, mode="group")` returns a completion summary. Use `Options` from `radial.program`. The original `scene.generate_scene_trace` remains independently callable for grid and radial exposure.

Batch seeds come from `derive_seed(namespace, "scene", zero_based_ordinal)`. For diagnostic replay pass the **manifest seed**, with the same run.json options and budget. The second single example reproduces an openwork collision followed by a successful retry. To replay the longest default retry sequence use seed `12425235137302551531` with defaults. Each identity is SHA-256 of the namespaced scene seed string, independent of traversal order. Config identity includes Options and the three ontology, sampling and class files. Revision includes local Python source hashes. For exact replay retain run.json, generator source and environment. No cross-platform byte guarantee.

Single outputs are chart.png, chart.txt, trace.json, attempts.json, anchors.png and obb.png. Trace stages contain ordered operations, inputs, outputs, closure, skips, motif definitions and instances. Each placement's zero-based index in the array is its label line and overlay number. Prototype seeds index sampled metadata. Port coordinates, transformed boxes, expected contacts, source indices, path vertices and residuals are in pixels. In anchors.png green marks ordinary opportunities, purple marks chain spaces, red marks incoming bases and blue traces bridges. Contacts store earlier index, later index, intersecting ink pixels and permitted pixels.

## Construction and operating envelope

The core uses typed targets (producer, port, kind), grouped actions with explicit multiplicity and ordered motif blocks. A clockwise stage consumes the previous exported frontier once, in contiguous blocks. A word gives the number of tops per binding. Zero records a skip, one a stitch and larger values a shared base. Members preserve binding order. A two-pass arch stage makes all posts available before referencing each consecutive pair, including last to first. It exports spaces and retires post tops. The stage's last-to-first closure pair records cyclic organization only. No extra joining or turning glyphs, executable directions or cross-stage back edges are implied.

All stochastic programs start with a chain ring of 5–8 sectors and one stitch per site. Each stage independently selects hdc, dc or tr. All options below take nonempty subsets of their listed defaults. Sampling is uniform over entries, so repeated entries allow weighting. Fixed options can make partitioning infeasible.

| Option or family | Support and transitions |
|---|---|
| families | solid, fan, open, composed. Equal prior weights by default |
| sectors, stitches | 5, 6, 7, 8 and hdc, dc, tr. One foundation chain per sector |
| solid | Double each top then apply expansions all (2,2), left (2,1) or right (1,2), followed by extra continuation rounds |
| fan | One group of 2, 3 or 4 per site on the first stitch round's tops, then 1 + extra continuations |
| open | Optionally double first, bridge, then ordinary or grouped infill with equal probability, then extra continuations |
| composed | Double, optionally apply expansions, bridge, grouped infill, then 1 + extra continuations |
| groups, extra | 2, 3, 4 for fans and grouped infill. 0, 1, 2 additional rounds each consuming all preceding tops |
| links, bridge_sites | 5, 7, 9 oval links per arch. Select index 0 or 1 in each sector modulo its width, skipping other inputs. One arch per sector. Odd lengths give an unambiguous crown |
| expansions | all, left, right as defined above. Optional structural steps use fair coins |

These choices compose operations using the current width and target kind. References are separate programs. A normal form begins at a foundation site. Every sector repeats the same word, so rotating the starting site leaves the serialized sector program unchanged. SHA-256 covers sector count and successive input types, stitch types, words and link counts. Family, IDs, phase, color, pose and glyph parameters are absent. Descendant ordering relative to the parent matters. Reflections and alternative constructions with similar appearance can remain distinct.

| Mapping | Detection convention |
|---|---|
| Chain foundation | One instructive.ring, ID 13, regardless of internal chain count |
| Single | One primitive.hdc 3, dc 4 or tr 5 |
| Joined-base group | One compound.increase 8, count and stitch forced, internal chains disabled, distinct ordered top ports |
| Bridge | One primitive.ch 0 per ordered link. No loop label, space label, post duplication or child labels |

The scoped sampler uses one scene stroke in [1.45, 2.15] normalized SVG units within common support, shared stage prototypes per action, stitch and multiplicity, and existing conditional child distributions. Each construction program gets up to four independent style and pose attempts before a new program draw under the same scene identity. The default budget is 12 total, configurable from 1 to 100. Failed attempts are logged. This biases acceptance toward easier geometry. No topology is repaired during fitting. Errors outside expected geometric rejection propagate.

## Spatial and export checks

The ring sites are outer radial centerline points of its chain ellipses. Foundation radius is 0.49–0.66 nominal stems. Stage lengths are 0.92–1.08 stems with up to 3% keyed local variation. An outward direction can turn up to 0.46 radians toward its angular share. Equal-angle polar arches rise 0.32–0.60 stems above interpolated endpoint radii. Their polygonal chords give individual link tangents. Post bar tips are endpoints. The outer lip of the middle link realizes the space attachment, separately identified from the link. The arch interior is left open. Cyclic increments must be positive and sum to one turn within 1e-7 radians. Recurrence requires exact structural equality and shared prototype parameters. Exact reference replication is checked to 1e-8 px radial dispersion.

Zero centerline gap is intended. The audit independently recalculates producer ports, consumer bases, link endpoints, post bar tips and space lips with a 0.25 px limit, below pixel sampling resolution. A single similarity maps the 256 px local alpha and upright alpha bounds to the 1280 px scene, including a half-pixel raster correction. Fit uses 89% of half-canvas for the farthest box corner. Reject clipped prototypes, nonfinite or out-of-bounds boxes, area under 9 px², fewer than 20 pixels of alpha ≥80 or transformed ink more than one local resampling pixel beyond its box.

Box overlap alone is allowed. Intended ink contact uses a radius of max(3 px, 9% of a stem), extended to at least 13% of link length at consecutive link junctions to accommodate curved ends. Beyond that allowance reject overlap exceeding max(2 pixels, 1.5% of the smaller ink area). Require at least 70% unshared thresholded ink per glyph. These conservative engineering heuristics tolerate endpoint antialiasing and guard against obscuration. The last-owner mask approximates multiway contact and does not assess readability inside an individual compound. Thin strokes and open gaps warrant human inspection.

Batch directories contain images/{train,val}, labels/{train,val}, data.yaml with the existing 16 classes and absolute root, run.json, manifest.jsonl, index.sqlite, signatures.tsv, resources.jsonl and summary.json. Relocate the YAML root if moving data. Scene mode hashes scene identity. Group mode hashes the construction signature. The fraction is a hash threshold, not an exact quota. SQLite enforces unique scenes and PNG digests within each export. A duplicate is reported as shortfall. Every manifest row records the attempt, seeds, program, signature, revision, config and failure or accepted digests. Requested partitions must both be populated. Check complete, shortfall and observed splits before use. The CLI exits nonzero on incomplete exports. A marker remains for interruption or infeasibility. Restart into a new directory and discard or quarantine the old directory. No append or automatic resume. Check separately before merging runs. Exact hashes do not capture perceptual duplicates, and split controls do not span unrelated corpora.

## Gate ledger and traceability

| Gate | Requirements | Executed evidence and resolution |
|---|---|---|
| G0 passed | R07, R10 | Source checks above, pre-change collection and baseline, unchanged grid 252 and radial 329 measurements |
| G1 passed | R01 | 1,000 seeded construction smoke checks, test_invalid rejects foreign, reused, future, mistyped and misordered targets, invalid counts, transitions and closure |
| G2 passed | R02, R07 | P0 has 8 sites, 8 ordinary tops, 16 then 32 expansion tops, then 32 ordinary stitches using those tops. 96 targets and 65 boxes. Increased illustrative density after initial visual review |
| G3 passed | R03 | P1 has six three-dc groups and 18 following stitches. 48 targets and 31 boxes. test_reference checks exact recurrence and output use |
| G4 passed | R04, R05 | P2 and P3 each have six seven-link arches. P2 has ordinary infill, 42 targets and 67 boxes. P3 uses solid expansion, skipped sites, grouped infill and continuation, 90 targets and 97 boxes. Perturbed bridge endpoint rejected |
| G5 passed | R06, R08, R09 | test_scopes, test_export and test_infeasible_and_interrupted cover fixed appearance and construction, both modes, reverse replay, duplicate rejection, bounded failure and restart. A separate five-scene one-signature run kept all five in train and refused completion |
| G6 passed | R07, R09, R10 | Quotas and default benchmark below, full pair readback, gallery and overlays, unchanged legacy failure list |
| G7 delivered | R01–R10 | Code, operator examples, results JSON, raw local evidence and this disposition. Owner visual decision outstanding |

From root, `python -m pytest --collect-only -q 01_scripts` initially found 50 tests with a duplicate test_pipeline.py import error. `python -m pytest -q --import-mode=importlib --tb=short 01_scripts` gave 37 passed / 13 failed before and 46 passed / 13 failed after. Identical failing node IDs in ch3picot (3), crossed (1), increase (5) and jb (4) reflect existing distribution or override fixtures. The isolated RAD-01 suite passed 9/9. Standalone post-check ran all 18 legacy scripts, redirecting only the stats report. 12 passed and six failed, matching the snapshot. Additional failures were together's missing test function and the nominal radial-253 count assertion at scene test line 267. The latter produced 329 both before and after. No sampling changes to accommodate these tests. Logs and harnesses under `tmp/rad/` include base, collect, regression, scripts.log, standalone.py, legacy.py, legacy-before, legacy-after and replay.log.

## Evaluation and scale

Executed from the same activated root environment with PYTHONPATH as above. These are the original destinations. Substitute fresh output paths for a rerun.

```bash
python -m radial.evaluate tmp/rad/review
/usr/bin/time -v python -m radial batch tmp/rad/mixed --count 500 --seed 205 --mode group
python -c 'from radial.evaluate import analyze, Path; analyze(Path("tmp/rad/mixed"))'
```

The quota protocol requests 75 per assigned family with namespaces 101–104 and scene splitting. The separate uncurated run uses default priors. Every accepted pair was read back for hashes, counts, dimensions and finite bounded nondegenerate boxes. All four references and five separately replayed mixed cases including retry 3 matched image and label bytes. The initial development probe accepted 164/200 first attempts. Aiming descendants toward sector shares and reducing arch rise improved this to 187/200. Examining adjoining ellipse contact and scaling its local allowance improved that probe to 197/200. The following independent evaluation includes every rejection.

| Assigned run | Attempts / accepted | Train / val | Signatures / max frequency | Rounds | Objects per scene | Motifs / targets total |
|---|---|---|---|---|---|---|
| solid | 75 / 75 | 63 / 12 | 75 / 1 | 3–5 | 21–97 | 1,911 / 5,092 |
| fan | 75 / 75 | 57 / 18 | 74 / 2 | 3–5 | 21–113 | 2,010 / 5,807 |
| open | 76 / 75 | 58 / 17 | 75 / 1 | 3–6 | 41–153 | 2,157 / 4,349 |
| composed | 78 / 75 | 59 / 16 | 75 / 1 | 5–8 | 66–201 | 3,041 / 7,725 |
| mixed | 510 / 500 | 396 / 104 | 497 / 2 | 3–8 | 21–201 | 15,913 / 39,720 |

Quota totals were 304 attempts, 300 accepted, 299 signatures, four single retries for unrelated ink (one open tr pair, two composed tr pairs and one composed hdc pair). Features overlap. Of 75 fan draws, 17 used two tops, 28 three and 30 four. Open included 34 shared infills and composed included 75. Every family exercised all four sector counts and three stitch types. Word schedules alone numbered 9, 9, 26 and 42 respectively. The most common occurred 12, 14, 9 and 6 times. Every partition comparison found zero common scene IDs, exact images or signatures. Exact duplicate rate was zero. Only group mode enforces the signature restriction.

The default draw accepted 116 solid, 126 fan, 124 open and 134 composed. Of 500, 493 succeeded immediately, five after one retry, one after two and one after three. Ten rejected attempts involved two open stitch collisions and eight composed collisions (one chain and seven stitch). No structural redraw or shortfall. 494 signatures occurred once and three twice. The most frequent of 99 word schedules accounted for 22/500. Sectors 5–8 occurred 113/127/126/134 times. Link counts 5/7/9 occurred 82/87/89 times. The 39,291 detections comprise 11,944 ch, 6,619 hdc, 7,671 dc, 6,706 tr, 5,851 increase and 500 ring. Rotation quadrants had 118/127/127/128 samples. Ink below gray 175 covered 1.3–6.5% of the canvas. Across both runs maximum audited error was below 1e-12 px and minimum estimated visibility was 71.9%. Full histograms, failures, configuration and timing are in [the results JSON](radial-generation-results.json).

Gallery rows show P0–P3, the first four draws per quota, then the smallest and largest remaining detection counts. Reviewed the sheet and P3 contact and box overlays. The regularity of sectors is pronounced. Sparse examples such as solid #10 and fan #25 leave wide wedges. Composed #64 is dense with fine strokes. The diagnostic directories `tmp/rad/review/retry-open` and `retry-composed` retain rejected parameters, failure reasons and successful retry traces. Each reference directory under review contains full single outputs. Four quota directories and `tmp/rad/mixed` contain raw manifests and frequencies. The evaluation reader retains bounded commission samples for analysis and gallery selection. The streaming exporter does not use that reader.

**Benchmark.** Linux x86-64 VM, Ryzen 9 9950X reported, 32 logical CPUs visible, Python 3.12.3, NumPy 2.5.2, OpenCV 5.0.0.93, CairoSVG 2.9.0, Pillow 12.3.0, psutil 7.2.2, PyYAML 6.0.3. Single exporter process with library threading and local disk. Regression work overlapped part of the run. For the 500-scene mixed export, monotonic elapsed time including setup, rendering, PNG, labels, manifest, index and split checks was 22.402 s, **22.32 accepted scenes/s**. First scene took 0.383 s including setup. Scenes 101–500 averaged 22.55/s. External time reported 19.71 s on this host, so projections use the longer in-process measurement. External maximum RSS was 102,436 KiB. Sampled RSS at 1/100/300/500 scenes was 90.2/106.5/106.5/106.7 decimal MB. See `tmp/rad/time.log` and `mixed/resources.jsonl`. Memory leveled off over this run. The exporter holds current-scene buffers, uses a 2 MiB SQLite page cache and disk-backed indices and streams signature frequencies. Disk use grows with count.

Pairs used 51,573,092 bytes. Including export metadata and index, logical output was 52,532,957 bytes, about 105,066 bytes per scene. At the same observed mixture and speed, **100,000** would take about **1.24 hours and 10.5 GB**, **1,000,000** about **12.45 hours and 105 GB**. Linear extrapolations exclude filesystem allocation overhead, backups and extra diagnostics. Directory size, disk latency, index growth, higher collision rates and contention can change these numbers. Likely costs include prototype rasterization, per-glyph mask checks and PNG encoding. Profile those and benchmark library thread limits or directory sharding before a large deployment. No sustained production guarantee. The results support further corpus trials within this envelope. Owner visual review and empirical calibration remain open.
