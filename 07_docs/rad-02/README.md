# RAD-02 commission package

Extract into an appropriate repository-local documentation/evidence location, preserving the relative paths in this package. The four top-level governing/supporting documents are:

- `generative-schema-amendment-01.md` — normative amendment to the RAD-01 schema.
- `radial-02-reference-analysis.md` — qualitative evidence and paired-review guide.
- `radial-02-spec.md` — functional specification Q01–Q08.
- `radial-02-commission.md` — autonomous execution mandate G0–G7.

`evidence/rad-01/` contains unmodified copies of the prior three governing documents, closure/operator guide and supplied gallery. `evidence/natural-charts/` contains the ten supplied images, unmodified from their archive. Keep the reference images local and out of generated datasets and publication. The full prior review bundle, original architecture snapshot and results JSON are not bundled; Codex should use available repository copies or regenerate relevant evidence rather than invent missing evidence. No repository code is included or changed here.

Suggested commissioning prompt:

> Execute RAD-02 as defined in `radial-02-commission.md`, `radial-02-spec.md`, and `generative-schema-amendment-01.md`, read together with the original governing schema in `evidence/rad-01/`. Use `radial-02-reference-analysis.md` and the supplied evidence as local comparative references. Verify current repository state and preserve baseline reproducibility. Proceed autonomously through all internal gates; exercise delegated technical discretion, preserve established detection and upstream sampling contracts, and escalate only under the stated conditions. Deliver working capabilities, Owner-facing parameter controls and the required review/closure evidence. Do not train or generate a production corpus.
