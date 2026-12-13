# Continuous target budget and the two-row test

[Review manuscript, Section 8.8 and Appendices Q and R](../manuscripts/paper-1-review/article.md) · [TeX](../manuscripts/paper-1-review/article.tex) · [Arithmetic checks](../verification/analytical_validation/reciprocal_score.py)

## Which conclusion applies?

| Setting | What can be used at a fixed target |
|---|---|
| Installation allowed only on the extreme pair | The inverse-cube coefficient uses the pair budget throughout the strict attainable range by [U2](ALL_TARGET_DISCRETENESS.md). |
| Arbitrary placement with a certified extreme-pair optimum | The same formula uses the full optimum. A positive gap on the rows is unnecessary for this implication of U2. |
| Arbitrary placement without a support certificate | Use (Q3) to (Q5) under [A1](ALL_LOAD_PLACEMENT.md). Use the actual transverse support for the count law. |
| Target approaching the ceiling | [FZ2](FIXED_CLEARANCE_CEILING.md) gives asymptotic equality of the budgets. This limit cannot be used as a finite-stress equality test. |

The [edge-clearance example](EDGE_CLEARANCE_TRANSITION.md) rules out extrapolating the onset hypotheses to every clearance and every attainable stress. It does not prove a change of exponent or a transition in either benchmark.

## Benchmark coverage

The [placement bounds F36](FINITE_LOAD_PLACEMENT.md) and [C26](AREA_CERTIFICATES.md) give the following sufficient ranges. The last column is an upper bound on the ceiling increment, not an attainable endpoint. All stress increments are in MPa.

| Overlap and clearance, mm | Pair certified through | Ceiling increment below |
|---|---:|---:|
| 20 and 5 | 0.020055 | 0.021014 |
| 40 and 10 | 0.014470 | 0.015981 |

No continuation of the exact sign across the entire remaining intervals is asserted.

## Evaluating a target without a pressure ansatz

1. Check the strict target interval, the stable spectral gap and the all-design odd-sector inequality (A1). The [screen ledger](ALL_LOAD_PLACEMENT.md#7-directed-checks-and-the-scope-of-the-conclusion) covers both references.
2. Use the two-sheet kernels in (Q2) with the full negative pole retained. In the zero block the force is balanced in both resultant and first moment. The physical energy is not divided by the period.
3. For a finite lower score, any candidate satisfying (Q1), symmetry and mass balance suffices. For a guaranteed two-sided approximation, use the full finite list in Appendix Q with its error (Q4). If $s_n>0$ and $E_n\le \tau s_n$, (Q5) has relative width at most $\tau$. Near the ceiling a small absolute error on the reciprocal can correspond to a large budget uncertainty.
4. Compare the two lists by (R1). For strict equality certificates use the derivative test (R2) with a feasible carrier-normalized trial. Contact reactions need not be located. A zero exposure margin may prevent finite sign certification.

The finite list is a theoretical construction with rapidly growing size. Its rate is in polynomial degree, not in operation count. The example checks do not enumerate that list or certify any new terminal load interval. The exact reciprocal is the limit of the finite scores. The open-arc argument in Q proves why simply truncating the pressure harmonics cannot be exact near onset.
