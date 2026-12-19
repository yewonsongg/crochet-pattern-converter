# RAD-03 construction authority and operator guide

Use the repository Python environment from the root. Every output directory must be new. The existing commands without a policy select RAD-01. Use `--policy '{}'` for RAD-02 or `--morph '{}'` for RAD-03. Only the earlier versions use the P0–P3 references.

```bash
source .venv/bin/activate
export PYTHONPATH=01_scripts OPENBLAS_NUM_THREADS=1
python -m radial single tmp/inspect03 --seed 123 --morph '{}' --budget 24
python -m radial batch tmp/lace03 --seed 991 --count 20 --mode group --budget 24 \
  --options '{"families":["composed"],"groups":[2,3],"sectors":[6]}' \
  --morph '{"width":[2],"foundations":["magic"],"cycles":[2],"contract":[true],"retain":[true],"edges":["first"],"scope":"round"}'
```

For fixed designs open `02_notebooks/scene/radial-03.ipynb`. Run all cells, edit Settings and rerun from there. Choose manual, sample or a listed M fixture. The manual program combines a magic foundation, convergence, distributed infill, alternating heights and picots. Choose M1 for repeated openwork. Compare the same program in two scopes. Set batch to a root-relative run directory and ordinal to an accepted record number for digest-checked replay. The display folder is temporary. Use the CLI for persistent diagnostics. A fixed program may reject in either style. Look at the failure before changing parameters.

## Reading or writing a program

`01_scripts/radial/morph.py` defines Chart(sectors, width, foundation, rounds) and Step(kind, stitch="dc", count=1, mode="", index=0). Index is zero-based within every sector. For this longer notebook example use seed 15 with the default heights and gap settings. It rendered in both scopes. Seed 0 rejected on picot clearance.

```python
manual = Chart(6, 2, 'magic', (
    Step('work'), Step('expand','dc',2), Step('join','dc',2), Step('work'),
    Step('bridge','dc',7,'mixed'), Step('infill','dc',3,'distributed'), Step('work'),
    Step('bridge','dc',7,'spaces'), Step('infill','dc',2,'crown'), Step('work'),
    Step('picot',mode='first')))
```

Use 5–8 sectors, width 1 or 2 and 1–16 steps. The limited width keeps early sites separated on the ring. Larger expansions remain possible downstream. The first step is work. Subsequent top consumers operate on the previous ordered exports only. Every incoming target retires, including explicit skips. Unexported intermediate ports also retire. The ordered ledger records target producer, port index and kind. Canonical expansion and causal order checks precede geometry. The counts below are per sector. A bar stitch is hdc/dc/tr/dtr, an ordinary stitch also permits sc.

| Stage | Eligible inputs and selection | Exports and detection |
|---|---|---|
| foundation | No predecessor. Chain has one ellipse per sector with width sites on its outer arc. Magic uses successive half-step samples in cubic parameter on the upstream spiral's last turn. | width sites per sector, one ring 13 per scene in either variant |
| work | Each site or top | One top per ordinary primitive, sc 2, hdc 3, dc 4, tr 5, dtr 6 |
| alternate | At least two tops, begin sc or dtr and alternate within sector | One ordinary top each, requires a successor |
| expand | One indexed top takes 2–4 bar stitches from a common base, others continue singly | Width increases by count minus one. One chain-free increase 8 plus ordinary neighbors |
| join | Immediately after matching expand at same index, 2 or 3 distinct consecutive sibling tops. Other tops continue with stage bar stitch | One together 7 per group with one shared output. Width falls by count minus one. Requires successor |
| bridge | One indexed top continues as a bar stitch. Skip all others. Use its bar and next sector's bar to span 5, 7 or 9 oval links | One primitive ch 0 per link plus support. Export one space alone (spaces) or current support top then space (mixed). Only infill may follow |
| infill | Continue retained top once. Space receives crown at middle link or distributed bindings on ordered links at rounded 10–90% of link index span | Crown gives one ordinary or one increase of 2–4 bar children. Distributed gives 2–4 ordinary objects. Export corresponding individual tops and any continued support. Requires successor |
| picot | Last only after work or expand. First selects index 0, alternate selects even indices. Skip all others | One ch3picot 12 each, no exports. Three chains and closure stay internal |

Omit picot for plain termination. Terminal exports from a plain last stage need no further construction. Stage operations, sector instances and frontiers are in trace.json. The distinction between top retention and sharing the two support bars as arch endpoints matters when reading the ledger.

## Sampling controls

Arrays are uniform draws over entries. Repeat entries for relative weight, use singletons to force eligible choices. Eligibility gates apply before an option can affect a scene. Accepted frequencies also reflect rejection. Use separate batches for quotas.

* `--options` accepts families solid/fan/open/composed, sectors 5–8, stitches hdc/dc/tr for sampled bar roles, groups 2–4, links 5/7/9, bridge_sites 0/1 modulo width and extra 0–2. The inherited expansions and Morph growth fields are inactive here. Fixed bar roles additionally permit dtr.
* `--morph` accepts width, foundations chain/magic, vocabulary for work (all five), contract, cycles 1/2, retain, bindings crown/distributed, mixed and edges plain/first/alternate. Boolean arrays use true/false. All alternatives are enabled by default. Every family starts with work. All except open expand at a random index and may contract immediately for count 2/3 then work. Solid adds a two-way expansion. Open and composed draw cycles of bridge/infill, resampling retention and binding per band, with work between cycles or after retention. Crown also allows count one. Mixed enables an alternating height word when width permits. Finish with 1 + extra work stages then edge. A forced contract needs eligible groups. A sampled alternating stage has its own sc/dtr choice.
* Scope scene, round (default), definition, instance or glyph shares prototypes within the selected scope by action, stitch and count. Glyph includes link index. Structural program, style and pose use separate seed keys. Batch attempts resample style and pose each retry and redraw structure after every four failures. Budget 1–100, CLI default 12, study 24. Fixed comparisons bypass redraws.
* Heights in sc through dtr order default to [.53,.84,1,1.14,1.32], strictly increasing within [.4,1.6]. Stage length draws .92–1.08 times length (.85–1.15), with individual .97–1.03 jitter outside exact mode. Picot size .61 supports .45–.8. Global fitting changes pixel heights. Inspect nominal, fit and unit_px together. Nominal order does not imply pixel order across scenes.
* Gap fractions foundation .18, top .17, space .16, endpoint .21, link 0 and picot .23 accept zero or .07–.24. Scene variation .08 (0–.2) and local .03 (0–.1) multiply gaps. Fractions apply to realized stems or link spans, shared across internal link ends. Zero disables positive clearance for that relation. Enabled pairs require threshold-mask Chebyshev distance at least two pixels. Picots need extra room above bars. Inspect bindings for logical site, visible base, expected offset, residual and distance. Occupancy is the fraction of 720 angular bins covered by glyph ink extents. Pitch is the change in mean band radius divided by mean non-chain stem length.
* Pose follows the existing keyed layout and canvas fit. Seed changes in a fixed notebook program give pose/style variants. Heading adjustment is capped at .46 radians. Foundation radius has a floor of .56 × width × sectors / 6 to maintain pitch. A join uses an orientation-preserving similarity matching the outer base chord. Require outward cosine ≥.85 and fitted stem/nominal in [.50,1.85]. Lift the group along its axis to clear the most constrained base, allowing the outer bases of a triple additional clearance. Reject lift above .62 stem. Reproject each port separately. No independent child deformation. Interleaving, incorrect offsets, clipping, weak visibility and excess contact reject the attempt.

## Upstream authority and perturbations

Set symbols to a repository-relative or absolute copy of 06_configs/symbol_sampling.yaml. The loader keys on file contents and ontology. Leave stroke null to inherit sampled widths or set 1.4–2.2 for a common override. The registry still resolves parameters and compound components. Trace prototypes contain samples and conditions. Only construction fixes variant, chain ring count, oval bridge shape, group count and stitch, and absence of chains in increases. Magic does not use chain count. Together uses upstream shared-top child placements. Picot keeps the closure placement and uses the lower centerline midpoint as its base. Sc uses the vertical axis of its centered cross. No slip mark or child box is emitted separately.

Local 256-square prototypes use targets 106 for sc, 128 for other ordinary stitches, 73 for ch, 165 for compounds and 190 for ring. This preserves stroke visibility under smaller final scales. Similarity fitting normalizes absolute size and link length. Shape, relative bars, child arrangement and stroke can remain visible. Only active conditional branches matter.

Paired seed-zero copies and outputs are in probes. Asymmetric sc cross ratio .55/.92, dtr bar angle −34/+34 degrees, together dc child bar ratio .145/.215, picot junction gap .08/.145 and magic stroke means 1.46/2.15 each changed the PNG. Sc, picot and magic also changed annotation bytes. Interior bar changes left box bytes stable for dtr and together. Reversing default together count weights changed neither output because the program forces two. See propagation in radial-03-results.json for effective values, hashes and placements. Edit the source copy and rerun, leaving global distributions intact.
