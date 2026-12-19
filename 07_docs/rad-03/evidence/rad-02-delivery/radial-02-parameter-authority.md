# RAD-02 operator guide and parameter authority

Use [the inspector](../../02_notebooks/scene/radial-02.ipynb) with the repository Python kernel in VS Code or Jupyter. From a fresh checkout use Python 3.12 and the pinned root requirements, including CairoSVG and its system Cairo library. The tested checkout has a root .venv. Open the notebook from this repository, select that interpreter and run all cells. It finds the root, writes an isolated YAML copy and displays the chart, numbered OBBs, bindings, occupancy and native glyph crop. Change settings in the second code cell and rerun from there. Temporary files last for the kernel session.

* For a single change, set `after = before` and leave `edit_symbols = True`. In P1, change dc_position (try .43 and .60) for crossbar position and child_bar_ratio (.19 and .29) for the top bars inside increases. To isolate one parameter, comment out the other distribution assignment. To compare only scope or gaps, set edit_symbols False, then change after using replace. The default example combines edits and independent sampling.
* Use case solid with width 1 versus 3 and six sectors to see population effects. Use P3 and toggle distributed to change group mapping. Use sample to draw from the configured policy. Both columns use the same chosen program. An unsuccessful fixture reports the rejection without changing its program.
* Set batch to a RAD-02 output directory such as `tmp/r2/study/mixed` and ordinal to the desired accepted row number (zero based). The last cell uses the recorded seed, options and policy, shows retry reasons and checks both digests. Preserve any custom YAML at the recorded path or substitute its new location with identical bytes.

## Batch and single use

Run from the repository root. Use new output directories. Omitting --policy retains RAD-01. An empty JSON object selects RAD-02 defaults. --options controls the existing structural sampler.

```bash
source .venv/bin/activate
export PYTHONPATH=01_scripts OPENBLAS_NUM_THREADS=1
python -m radial refs tmp/example-r2-refs --policy '{}'
python -m radial single tmp/example-r2-one --seed 2686033211899372645 --policy '{}'
python -m radial batch tmp/example-r2-solid --count 50 --mode group --seed 81 --options '{"families":["solid"],"sectors":[6]}' --policy '{"width":[3],"growth":[2]}'
python -m radial batch tmp/example-r2-lace --count 50 --mode scene --seed 82 --options '{"families":["composed"],"groups":[3]}' --policy '{"scope":"glyph","bindings":["distributed"],"link":0.18}'
```

For a copied sampling file pass `--policy '{"symbols":"tmp/my-symbols.yaml"}'`. Relative paths resolve against the repo root. Use the full sampling document. The loader keys its bounded cache by file path and content digests including ontology. Keep files unchanged during an export. A policy substitution that violates a modified upstream support can raise a sampling validation error. Restore compatible supports or remove the substitution.

## Choose what varies

| Setting | Default and support | Effect |
|---|---|---|
| options | families solid, fan, open, composed. sectors 5–8, stitches hdc/dc/tr, groups 2–4, links 5/7/9, extra 0–2, expansions all/left/right, bridge_sites 0/1 | Supply nonempty arrays. Repeated entries weight selection. Expansions controls the optional second composed expansion. Solid uses growth below. Bridge sites select one post per sector |
| width, growth | [1,2,3], [1,2] | Solid only. Initial sites per component and up to this many evenly indexed doubles per sector per growth round. Rotate the start with stage index. First and final rounds are ordinary. Solid has 4–6 stitch rounds including the added continuation |
| bindings | ["crown","distributed"] | Open and composed. Crown preserves the original single stitch or joined increase. Distributed forces a group when necessary and ensures a subsequent continuation. P0–P3 reference structures stay fixed. Use the notebook or Calibrated for a structural reference change |
| scope | round | scene shares by compatible action, stitch and count. round adds stage index. definition uses the motif value across identical rounds. instance uses stage and sector. glyph uses operation and link index. Round is the coherent preset. Glyph independently resamples parent and eligible component prototypes for each detection. No universal independence inside one compound |
| stroke | null, or 1.4–2.2 | Null inherits each upstream draw. A number forces a common normalized SVG width, subject to current upstream bounds. Exported pixel widths still depend on similarity scale |
| foundation, top, space | .11, .12, .12 | Fraction of realized consumer stem. Move visible base outward along the radius through the designated site. Zero preserves centerline contact |
| endpoint, link | .18, 0 | Fraction of each untrimmed chord. Trim a whole endpoint allowance at a post and half the link allowance at each interior end. Link .18 is the separated example |
| variation, local | .08 and .03 | Independent uniform multiplicative deviations up to ±20% per scene and ±10% locally. Use zero for fixed values. A shared junction uses one local draw |
| length | 1, range .85–1.15 | Multiplier on all stem lengths relative to foundation and arch rise. Global canvas fitting absorbs much of an absolute change |

Each gap is either 0 or .07–.24 before variation. These engineering ranges span visible gaps of several strokes without allowing unlimited shrinkage. Some combinations fail at final resolution. Pose draws retain the RAD-01 stage length .92–1.08, arch rise .32–.60, ±3% instance stem jitter and heading cap .46 radians. Foundation radius .49–.66 gains .25 per additional site per sector. Exact mode fixes phase and stem jitter. Set local to zero for identical offsets too. Upstream distributions remain unchanged. Geometry choices and contact tolerances are documented implementation constants in bindings.py, geometry.py and render.py.

## Find the setting that controls a mark

All paths below start at `06_configs/symbol_sampling.yaml → classes`. Parameters refers to the named class's parameters map. Ontology and data.yaml still fix class identity and order. The active sampler evaluates conditional branches after overrides. The trace's prototype_seed indexes prototypes, including sample, conditions, geometry metadata and component provenance. One shared seed means one generated prototype. Each placement records factor as the real and imaginary parts of the scaled rotation. Its magnitude multiplies local lengths. Stroke in final pixels equals 2.56 × sampled stroke_width × that magnitude.

| Class and keys | Authority and realized effect |
|---|---|
| primitive.hdc (3), dc (4), tr (5) | bar_stem_ratio mixture controls top bar / stem. stroke_width is inherited unless forced. Centered local stem 165 px is normalized to stage length. hdc has no crossbars |
| primitive.dc, tr | cross_bar_ratio controls bar length relative to stem, cross_bar_y its position from base, cross_bar_angle_deg its signed slant. tr draws two marks spaced .08 stem around that position. Counts are class geometry |
| primitive.ch (0) | Arch links condition shape to oval. aspect_ratio uses cases.oval, with width fixed to 80 local pixels and height 80/ratio. Fitting to trimmed chord preserves that ratio. Circle branch and default shape frequencies do not select arch links. stroke_width follows the selected scope |
| instructive.ring (13) | variant forced chain. variants.chain.parameters.count equals sectors, not total logical sites. chain_pitch determines derived diameter count × pitch / π and local dimensions. Radius fitting normalizes uniform pitch changes, including their effect on centerline size, while relative stroke can change. Magic branch inactive |
| ring chain component | Inherits ch shape and shape-conditioned aspect, with parent stroke, one repeated child per component. Parent target size 190 scales pitch. Component ellipses define the ordered outer sites. No child detections |
| compound.increase (8) | stitch and count from construction. chain_presence false, chain_count derived count−1, inactive chain_gap_ratio zero and no inserted chains. Default probabilities and enabled-chain settings do not choose this topology. spread_angle_deg uses cases[count] and controls divergence. Parent stroke is inherited by children. Fit to 165 local pixels then normalize stem length, preserving relative geometry |
| increase.components.stitch.sampling.by_class | hdc replaces bar_stem_ratio. dc and tr replace bar_stem_ratio, cross_bar_ratio and cross_bar_angle_deg. Their cross_bar_y still comes from the primitive. Child sample repeats within a single compound. The dtr and chains component branches are unused. Changing a replaced primitive distribution has no authority over that child field |

RAD-01 alone uses a separate uniform scene stroke 1.45–2.15 and per-round prototypes. Its retained behavior explains the earlier loss of upstream stroke variation. The new policy uses upstream widths by default. Shape and topology conditions remain explicit. The loader's copied YAML experiment uses fixed legal values to isolate effects. Replacing a distribution can change random-number consumption, so incidental downstream values may also change.

## Executed propagation checks

Both round and glyph modes ran the eight controlled comparisons in `radial.review.probes`. The following examples are the first eligible detection in round mode. Full values, conditions, child parameters, transformed ports, raw charts and overlays are in review/probes. The accompanying results file includes the sampled and realized comparison table.

| Change | Observation |
|---|---|
| dc angle −36° to +36° and position .43 to .60 | Crossbar changed direction and position with the same 142.15 px stem |
| dc child top ratio .19 to .29 | Increase child changed at 148.72 px stem length, with spread held at 66.80° |
| oval aspect 1.31 to 1.83 | First link height fell from 37.27 to 26.99 px |
| count-three spread 48° to 71° | Output ports diverged, three tops and one box retained |
| Reverse default increase count and type weights | YAML hashes differed. Forced three-dc compound, image and label count stayed fixed |
| dc stroke means 1.47 and 2.14, std .02 | First stem width 3.13 and 4.60 px. With stroke forced to 1.8 both gave 3.97 px and identical images |
| length .9 to 1.1 | First stem 139.92 to 144.02 px after global fitting. Relative scene geometry changed |

Use a new folder with `python -m radial.review probes tmp/my-probes` to repeat. The default and fixed-width non-effects and the other image changes are asserted. The automated authority test also rewrites one temporary path twice and checks both dc geometry and inherited child position.
