# Paper 1 verification at 849b10108d8723cc40805180c2699352aeff16d9

[Manuscript](../../../manuscripts/paper-1-review/article.md) · [interval runs](intervals.txt) · [Ritz solves](ritz.txt) · [work comparisons](scores.txt) · [identity checks](identities.txt) · [regressions](regressions.txt) · [refinements](refinement.txt)

The tests address the periodic coincident-surface model, two identical free-edge sheets, full frictionless contact, fixed prestress, positive installation clearance and independently purchasable scalar stiffness. They give no evidence for a particular commercial fastener. Units are mm, N and MPa. The two geometries use overlap and clearance (20,5) and (40,10). The target increment is measured from free buckling.

The floating-point results below refer to the initial investigation. [The subsequent interval proof](../../../docs/PAIR_RECHECK.md) resolves both terminal probes using lifted fields and fresh bounds. Paper 1 includes the proof in Appendix U and the results in Sections 8.8 and 8.9. The current table checker also requires python-flint 0.9.0.

## What is enclosed

At increment 0.000001, both directed Fourier calculations check the positive row gap, exposure and admissible repair. They enclose the continuous cost and the aligned grid cost independently, using the assumptions and tail proof in [CERTIFIED](../CERTIFIED.md). Table 1 now includes both sets of eight printed intervals. The free stress bracket is [1.493833022071262207528240241235, 1.493833022071262207528240241236]. For the ratio of grid excess to the leading term the results include

| Total N | (20,5) | (40,10) |
|---:|---:|---:|
| 64 | 3.018066514–3.018066539 | 1.576234635–1.576234700 |
| 128 | 1.577178758–1.577179006 | 1.092038396–1.092038912 |
| 256 | 1.091954058–1.091955177 | 1.002715319–1.002719436 |
| 512 | 1.002664330–1.002673270 | 1.000008407–1.000041332 |
| 1024 | 0.999758017–1.000035627 | 0.999852607–1.000116000 |

The last two enclosures at 1024 include unity. At 64 the leading term alone substantially understates the grid excess. The grid is a feasible family. A global minimum at each finite count cannot be inferred. At both floating-point resolutions all 32 budget brackets contained the respective directed intervals. This checks consistency of implementations sharing the same reduction. The fixed-target comparison differs from the separate small-increment-first test in grid_onset.

The projected chord run reproduced 9,675 and 8,911 accepted boxes through increments 0.020055 and 0.014470. The rigid square calculation returned conservative coverage floors of 95.43% and 90.54% of the attainable increment. The positive-clearance counterexample also reproduced a strict separation. It concerns a different clearance.

## Sections 6 and 7

[Direct matching](../direct_identities.py) imposes the two natural end conditions in the initial data, propagates a four-component state from each end, and imposes a right-minus-left third derivative jump of 1/D. An end source is the interior limit. Ten four-by-four response matrices were compared before any symmetrization, at modes 1, 2, 5, 12, 24. The comparisons use shared material constants and free mode, with different solution methods. Close agreement to many digits measures arithmetic agreement at common inputs. The stable inverse adds the carrier outer product divided by the stress increment to the signed inverse. The diagonal limit was tested with increments 1e-5, 1e-8 and 1e-11.

In (10) the bare-band energy and the nonnegative weighted change of spring force are both required. For (11) the numerical check uses the geometric sum for each ordered pair, both signs and complex weights, including equality on regular polygons. A total of 480 cases passed. In (12) the two signs contribute a factor two. The two count fractions give 16 at equality. Substituting half the total stiffness per row and the independently integrated whole-line symbol yields the coefficient in (7). For (13) distinct low residues on each row are needed before sending the Fourier cutoff to infinity. For (14) changing the inverse by order N^(-3/2) at residual norm N^(-3/2) costs order N^(-9/2), below the N^(-4) margin. These checks do not replace a proof of uniformity, coercivity or the limiting lower bound. S6, S8 and S9 were checked at the algebraic steps only. No transition satisfying their hypotheses was observed. The T3 tests check positivity, contraction and the double convolution for 49 orders.

## Independent displacement and force comparisons

[Ritz solver](../ritz_check.py) assembles the Kirchhoff form using integrated Chebyshev polynomials with exact polynomial quadrature in exact arithmetic. It uses the two symmetries in Q, cosine functions orthonormal in angular probability and single-sheet amplitudes divided by sqrt(2L). The zero harmonic retains a constant relative opening. The linear null direction with zero gap is removed. The free pole is computed by a Rayleigh quotient and inverse iteration. Stable blocks are whitened, dropping sampled singular values below 1e-12 times the largest in each stable block. This projection and every solver result here use floating point.

For carrier amplitude a and stable coordinates z, minimize the largest row norm under a >= norm((1,z)) and nonnegative sampled opening. Homogeneity normalizes negative work to one. The inverse square of the objective estimates the budget. The cone multipliers on row norms give normalized stiffness shares at stationarity. The comparison uses a pair at the cuts, a pair one grid step inward, the cuts with a midpoint, the cuts with an interior reflected pair, and the entire permitted grid. The three- and four-row families allow zero shares. The inward shift varies with resolution. The last family allows 81 transverse levels at the finest resolution.

The four (angular order, degree, transverse design stride) triples are (6,12,8), (12,20,4), (18,28,2), (24,32,1). Contact covers 161 transverse points by reflection with 32M+1 angles on a half period. Additional scans use four times the angular resolution. The raw Ritz values are diagnostics. In 160 solves 81 returned Solved and 79 AlmostSolved. Largest reported primal and dual residuals were 1.02e-6 and 1.01e-7 rounded up. The minimum scaled off-grid gap was about -1.44e-5. Early runs encountered a contact iteration limit and numerical failures. The recorded runs use adaptive cuts, stable compression, and retries with positive objective scalings. No failed iterate is counted as a solution.

Ritz columns give overlap, increment, angular order, degree, free stress, family, cost, sampled minimum gap divided by peak carrier amplitude, relative excess of maximum squared exposure over cut exposure, first reflected group share, left maximizing level, iterations, status, finer minimum scaled gap, normalized pressure sum, largest scaled complementarity product, primal and dual residuals.

[Cross-check](../cross_score.py) uses the pair field, reconstructs the transverse polynomials and raises the constant opening by the sampled shortfall plus an interpolation allowance. The allowance uses the sum of the two second derivative bounds times their respective squared mesh widths divided by eight. The Chebyshev coefficient sums bound derivatives, and convexity of the norm controls linear interpolation of the exposure vector. A displacement tests all purchases after translation averaging. For the reverse comparison a unit design density on the pair and the sampled pressure are balanced, reflected and smoothed twice. Their work uses the full free Green inverse in Q3 with both sheets and both Fourier signs. The force trial reuses the pressure multipliers, so these estimates are correlated. The results use floating-point polynomial reconstruction, quadrature and linear algebra without outward rounding.

| Geometry | Increment | Finest strip estimate | Displacement estimate below | Best force estimate above |
|---|---:|---:|---:|---:|
| (20,5) | 0.000001 | 0.0415814164 | 0.04158141 | 0.04158211 |
| (20,5) | 0.010000 | 1421.27 | 1421.26 | 1427.06 |
| (20,5) | 0.020055 | 39805.90 | 39805.74 | 40142.53 |
| (20,5) | 0.020800 | 825436 | 825416 | 845230 |
| (40,10) | 0.000001 | 0.0148007356 | 0.01480073 | 0.01480097 |
| (40,10) | 0.010000 | 719.05 | 719.04 | 721.47 |
| (40,10) | 0.014470 | 4910.02 | 4910.00 | 4937.71 |
| (40,10) | 0.015650 | 135072 | 135034 | 136774 |

Scores list filter orders 10, 14, 18, 22, 26, 30, 34, 40, 160, 640 in that order. An infinite entry means nonpositive trial score and no upper cost estimate. This evaluates feasible force trials under Q3, without optimizing T3. Finer smoothing of a fixed atomic pressure can worsen the score. At the two terminal probes the relative spreads are 2.40% and 1.29% approximately. The much smaller observed pair versus strip differences are unresolved. No extension of the proven intervals is justified.

The eight translation LPs each use 50 phases and 4050 independent nonnegative purchases on a 50 by 81 grid. Their only displacement constraints come from translates of the repaired trial. Averaging is exact on this grid for the squared polynomial of degree 48, so the normalized minimum is one. The maximum observed discrepancy was 2.45e-15 rounded up. This checks normalization and translation invariance. It cannot certify stability for all fields, optimize a prescribed sparse count or determine contact pressure uniquely.

## Reproduction

Python 3.12, NumPy 2.3.5, SciPy 1.17.0, mpmath 1.3.0, SymPy 1.14.0 and Clarabel 0.11.1. Run with assertions enabled. From the repository root run

```bash
export OPENBLAS_NUM_THREADS=1
PYTHONPATH="$PWD:$PWD/verification" python -m pytest -q verification
cd verification/analytical_validation
python direct_identities.py
for o in 20 40
do
  python certified_contact.py --overlap "$o" --clearance "$((o/4))" --counts 8 16 32 64 128 256 512 1024
  python ritz_check.py "$o"
  python cross_score.py "$o"
done
python paper1_checks/check.py
```

The final command compares all five tables with both manuscript sources and recomputes the six endpoint brackets in Table 4. The regression log names the scripts run with default arguments, except cert20 and cert40 as above. The pytest warning concerned an external plugin deprecation. For the two floating-point runs use refined_contact.py with (M,P)=(2000,8192) and (3000,16384), setting M in its main block and P in Grid and Refined where present. Set (o,eps) in validate.py to the applicable pair in an isolated working directory. Solver details can vary by platform. None of the reported tests is an independent human referee report.
