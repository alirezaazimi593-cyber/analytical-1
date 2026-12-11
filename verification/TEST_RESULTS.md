# Verification record

The current reference passed **six tests** with Python 3.14, NumPy and pytest on 2026-12-11. Run from the repository root:

    python -B -m pytest -q -p no:cacheprovider verification

| Test | What it checks |
|---|---|
| Reflection, reciprocity and boundary force | Raw strip matrix, independent loaded-boundary solve and positivity in the tested stable regime |
| Historical edge defect | Opt-in reproduction of the left-edge error and invariance of the interior block |
| Continuity | Interior source approaching either edge |
| High wave number | Free-edge and interior principal symbols |
| Repeated root | Exact unloaded infinite-line expression, unit third-derivative jump, agreement of edge solves, continuity down to tiny positive compression |
| Input domains | Identical geometric, material, stress and station restrictions in both public entry points |

The previous revision recorded four tests for the separated-root formula. These are evaluator regressions. The historical four-angle eigenvalue enclosures and two-plate buckling tables were not recomputed, and no FE simulation or calibration was performed.

## Targeted analytical continuation

Executed the new test_periodic_design.py alone in a local temporary directory using NumPy 2.3.5 and pytest: **3 passed in 0.08 s**. It covers 100 geometric-kernel configurations, four finite Fourier alias cases, and three maximal-multiplicity cases. The existing six Green evaluator tests were not rerun in this continuation; no full FE or structural calculation was performed. The finite Fourier truncation test verifies its finite-model identity, not the infinite-series asymptotic constant by numerical fitting.
