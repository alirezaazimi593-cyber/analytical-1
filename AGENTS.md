# Research instructions for Codex

## Scope
Develop a rigorous, general and analytical/closed-form spectral controllability theory for multi-component thin-walled structures with discrete connectors. Analyze the full domains, not only edge opening, not merely boundary-condition changes or parameter sweeps. Closed form may mean explicit matrix exponentials, Green functions, convergent series and transcendental characteristic equations; distinguish these from elementary closed form and unresolved variational optimization.

## Non-negotiable modeling conventions
- Reference benchmark: two identical overlapping Kirchhoff–Love plates; both longitudinal edges free; actual connectors strictly inside both plates. A boundary connector is a mathematical limiting design, not a permitted installation. Distinguish fixed positive clearance from clearance tending to zero.
- Separate fixed pre-buckling stress (G independent of K) from a design-dependent pre-buckling state. Retain mechanically admissible relative affine modes; remove only common gauge modes.
- Treat contact as frictionless, initially touching without prestress only when stated. Positive preload, initial clearance, eccentricity, shear/slip, friction and finite footprints require separate formulations.
- Do not use point evaluation of an H1 membrane field or point slopes of an H2 plate without a justified regularization.
- Preserve the distinction between the two-plate reference and four-component folded-section models.

## Workflow
1. Read docs/AUDIT.md and docs/PROVENANCE.md first. For the modal-pair theorem consult docs/TWO_MECHANISMS.md. Use docs/STAGES_24_28.md for the periodic four-angle model and docs/GREEN_FUNCTION.md for edge-load conventions.
2. State hypotheses, exact normalization, units, functional spaces, spectral gaps, admissible set and order of limits. Derive, challenge and prove claims; do not silently upgrade conditional or conjectural results to theorems.
3. Verify signs, factor-of-two conventions, Fourier normalizations, dimensional consistency, reciprocity, reflection and one-sided boundary limits. Never mask a Green-function error by symmetrization.
4. Use symbolic/analytical developments as the research priority. Numerical evaluations of closed forms and small regression checks support verification, not replacement of the derivation. Defer full FE, experimental validation, large numerical studies and calibration until the researcher approves.
5. Modify actual existing source files directly when requested; do not produce unnecessary backup/parallel versions. The verification implementation here is a new independent reference, not a replacement for the missing original benchmark.py.
6. Do not invent unavailable transcripts, prior files, results, novelty or Q1 acceptance. Clearly label proof gaps, failed tests and partial work.
7. Update the relevant docs and benchmark provenance after every substantive result. Keep research records reproducible.
