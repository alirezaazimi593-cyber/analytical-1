# The stiffness cost of replacing continuous connections by point springs in plate buckling with unilateral contact

## Minimum count for the initial slope

[Section 8.17](article.md#817-how-many-bolts-recover-the-continuous-slope) and [Z.20–Z.22](supplement.md#z20-necessary-moments-for-recovery-of-the-onset-slope) cover directional shear, mixed waves and the strict finite-count penalty. [count_transition.py](../../verification/analytical_validation/count_transition.py) checks the two reference classifications and the angular identities. This count differs from the number required to gain any stress by shear alone.

## Locating finite layouts

[Section 8.16](article.md#816-locating-a-finite-number-of-bolts) and [Z.15–Z.19](supplement.md#z15-a-location-criterion-with-the-weights-eliminated) give the site test, two uniform enclosures and a reflected two-bolt exclusion. Run [layout_certificate.py](../../verification/analytical_validation/layout_certificate.py) with Python 3. The location series is a nested analytical limit with no guaranteed finite tie decision.

## Combined restraint at arbitrary stress

[Section 8.15](article.md#815-a-spectral-price-for-opening-and-shear-together) and [Z.10–Z.14](supplement.md#z10-duality-at-fixed-negative-coordinates) include the pressure and neutral-mode balance, two approximation bounds and the fixed-site stiffness fractions. Run [combined_cone_price.py](../../verification/analytical_validation/combined_cone_price.py) with Python 3. The reduced examples check algebra and signs.

## Normal and tangential budgets

[Theorem 10](article.md#814-how-much-normal-stiffness-can-shear-replace) treats the ratio limit at fixed stress. [Z.7–Z.9](supplement.md#z7-exchange-of-the-two-stiffness-budgets) derive the finite-field price series, the site count and the exact shear-only spectral test. Run [shear_exchange.py](../../verification/analytical_validation/shear_exchange.py) using Python 3. The three-site result concerns shear alone near onset.

## Slip cancellation and the intermediate regime

[Section 8.13](article.md#813-a-bound-at-arbitrary-stress-and-the-mixed-wave-at-onset) and [Z.5](supplement.md#z5-cancelling-shear-and-testing-a-layout-at-finite-load) compare shear and scalar costs under the same design restrictions. [Z.6](supplement.md#z6-a-certified-series-for-the-mixed-free-wave) checks the full contact constraint in the mixed regime. Run [the comparison checks](../../verification/analytical_validation/shear_comparison.py) with Python 3. The finite-load example uses [E7 and E8](../../docs/EDGE_CLEARANCE_TRANSITION.md).

## Placement and wave selection

[Section 8.12](article.md#812-row-placement-through-a-change-of-critical-mode) and [Z.4](supplement.md#z4-placement-without-a-mode-selection-inequality) remove the mode-selection inequalities for near-onset placement. [Interval checks](../../verification/analytical_validation/onset_modes.py) use the same archived free root as Section 8.10. Theorem 3 retains its stronger single-orbit hypotheses.

## Redistributing stiffness under fixed shear ratios

[Theorem 7](article.md#811-how-much-stiffness-must-leave-the-proposed-rows) gives the minimum fraction required outside a proposed closed set. [Appendix Z](supplement.md#appendix-z-testing-prescribed-rows-by-redistribution) derives the pair test and the decomposition by mass. Run [the rational checks](../../verification/analytical_validation/redistribution.py) with Python 3 for the exact finite examples.

[Read the article](article.md) · [Supplementary proofs](supplement.md) · [Article LaTeX](article.tex) · [Supplement LaTeX](supplement.tex)

This directory is a separate journal manuscript based on [the full review edition](https://github.com/alirezaazimi593-cyber/analytical-1/tree/eb06b5a28a0ec275002ca3521f74648c124fabc1/manuscripts/paper-1-review). The verification files cited here are those of revision `eb06b5a28a0ec275002ca3521f74648c124fabc1`. Both LaTeX documents are independent compilation units. The main text contains the fixed-target proof, two figures and Tables 1 to 4. The Supplement carries the detailed limits, Table 5, the finite-count results and the interval argument. Its Appendix F also contains an unnumbered coefficient table.

## Shear transfer in the paper

[Section 2.3](article.md#23-when-shear-transfer-enters-the-stability-problem) derives the exact reduction at zero offset and gives the condensed energy at positive offset. [Theorem 3](article.md#87-how-shear-transfer-changes-the-stiffness-penalty) and [Appendix V](supplement.md#appendix-v-proof-of-the-shear-transfer-result) give the fixed-target coefficient for two positive directional stiffness ratios, point opening and fixed-area slip. The resulting criterion concerns relative error in the leading excess coefficient. It does not bound column strength or the excess at a specified finite pitch.

From the root run `python3 verification/analytical_validation/shear_penalty_certificate.py`. It checks the two ratios and the limiting 5% thresholds and verifies the directional inequality on the square of ratios from 0 to 2. It uses the current [slip module](../../verification/analytical_validation/slip_count_certificate.py) and the archived [free-mode brackets](../../verification/analytical_validation/paper1_checks/intervals.txt). The earlier revision cited above supplies the scalar baseline. These checks require Python 3.10+ with assertions enabled.

### Fixed targets and multiple critical fields

[Theorem 4 and the two-row corollary](article.md#88-a-fixed-target-with-several-critical-fields) use the same energy (2a) with fixed point opening and averaged slip. [Appendix W](supplement.md#appendix-w-a-fixed-target-law-for-finitely-many-occupied-rows) proves the result including contact at the rows, competition between modes and corrections on unused levels. Strict feasibility means that a higher stress is attainable within the same class. A finite list of allowable rows guarantees finite support. In the unrestricted strip the support of the continuous optimum must first be determined.

Run `python3 verification/analytical_validation/critical_rows_certificate.py` for the exact finite work examples in Appendix W.8. These are checks of the formulas, not realizations of plate modes. The maximum in (15f) is over supporting measures of the continuous problem. It reduces to a direct expression for a single critical orbit.

### Area contribution under the same shear law

[Theorem 5](article.md#89-a-strip-with-distributed-stiffness) and [Appendix X](supplement.md#appendix-x-the-area-law-with-linear-shear-transfer) give the limit on the inverse-square scale for arbitrary transverse stiffness measures. Equation (X.15) compares the allocation formulas in the two established support cases. The only planar input is the periodic and clamped equivalence P1–P2 in the [quadrature note](../../docs/PLANAR_CUBATURE_CONSTANT.md). P3 and P7 there give bounds and a convergent series independently of the later lattice evaluation.

Run `python3 verification/analytical_validation/area_shear_certificate.py` for the common-mixture examples, the unequal-area allocation, polynomial moments and second differences of box averages. The checks cover algebra only. They do not validate the regularity or sharp recovery proof. The new result uses independent stiffnesses and a prescribed prestate. It does not decide the next rate for general singular support or vanishing normal share.

### Support identification with the same linear shear law

[Theorem 6](article.md#810-identifying-the-occupied-levels-from-work) and [Appendix Y](supplement.md#appendix-y-recovering-the-transverse-stiffness-from-admissible-fields) give transverse marginal uniqueness, a bound for ruling out a prescribed number of levels, and a decreasing area test. The single inequality (15l) is a sufficient near-onset screen. The arbitrary-stress result uses the field optimization (Y.1). Unknown plate parameters cannot be replaced by the two benchmark values.

Run `python3 verification/analytical_validation/support_moments.py` from the repository root for rational threshold bounds, polynomial inversion, Gram determinants and Bernstein identities. The free spectral input is the same archived bracket as in the earlier shear check.

## Separate mechanics notes

The [small-count analysis](../../docs/SLIP_AND_COUNT.md), [bolt cell](../../docs/BOLT_CELL.md) and [elastic contact calculation](../../docs/ELASTIC_CONTACT.md) explore other questions. Their verification scripts are listed there. They are not prerequisites for the manuscript. In particular the 5% four-site tolerance in the small-count note has a different denominator and a different design objective from (V.7).

## Reading and checking the results

| Question | Main article | Proof or computational input | Scope |
|---|---|---|---|
| Can the occupied levels be identified without a proposed layout? | Section 8.10, (15k) to (15o) | Appendix Y | Strict target, full strip, fixed rectangular average |
| How is stiffness spread over an area sampled? | Section 8.9, (15h) to (15j) | Appendix X | Strict target, fixed footprint, independent weights |
| Which critical fields determine the count at a fixed load? | Section 8.8, (15e) to (15g) | Appendix W | Strict target, finite occupied levels, independent weights |
| When can shear be eliminated? | Section 2.3 | Proposition 1 and (2b) | Prescribed prestate and homogeneous increments |
| How sensitive is the coefficient to eccentric shear transfer? | Theorem 3, (15b) to (15d) | Appendix V and the [interval check](../../verification/analytical_validation/shear_penalty_certificate.py) | Fixed small positive stress increment, large count first |
| Which continuous layout is optimal? | Sections 3 and 5 | Appendix A and the two strict inequalities (5) | Small positive increments, fixed positive clearance |
| Can irregular sites beat uniform grids at leading order? | Theorem 1, Sections 6 and 7 | Appendix B, complex moment estimate (11) and compliance (9) | At most N independently weighted sites |
| How many sites give a small prescribed relative excess? | Equation (7b) | Monotone inversion of (7) | Fixed positive target, vanishing tolerance |
| Is the limit uniform at onset? | Equation (7a) and Section 8.2 | Appendix J, Theorem S6 | Joint limit with geometry fixed |
| What changes under identical stiffnesses? | Section 8.3 | Appendix K, Theorem S7 | Odd penalty requires an exact count |
| Is the asymptote accurate at finite pitch? | Section 8.4 and Table 1 | [Directed intervals](../../verification/analytical_validation/paper1_checks/intervals.txt) and (B1) | Aligned grids at one specified increment |
| How is the continuous baseline evaluated? | Equation (15), Tables 2 and 4 | Note 1 and Appendices C, D, Q and T | Contact remains part of the evaluation |
| How far is the continuous pair certified? | Theorem 2 and Table 3 | [F36](../../docs/FINITE_LOAD_PLACEMENT.md), [odd-sector test](../../docs/ALL_LOAD_PLACEMENT.md), Appendix U and [cell log](../../verification/analytical_validation/pair_certificate_results.txt) | The two reference geometries only |
| Why does the count coefficient extend there? | Section 8.6 | Appendix S and [U1–U3](../../docs/ALL_TARGET_DISCRETENESS.md) | Fixed target, separate from the sign test |
| What was measured numerically? | End of Section 8.6 | Note 3, Table 5 and [verification report](../../verification/analytical_validation/paper1_checks/README.md) | Diagnostics with shared trial inputs |

Theorem 2 of this article corresponds to Theorem 17 in the review edition. The supplementary theorem identifiers S2 to S16 correspond to the earlier numbers 2 to 16. Appendix letters and numbered equations (1) to (19) are preserved. Equations (7a) and (7b) isolate uniformity and the inverse count estimate. Formula (7) uses the continuous stiffness directly. Figure 2B uses the first geometry.

## Source checks

From the repository root run the following command with Python 3.10 or newer and assertions enabled.

```sh
python3 manuscripts/paper-1-journal/check_edition.py
```

The script compares displayed equations, inline formulas in the shear additions, citation keys, DOIs and table entries between Markdown and LaTeX. It checks the logged grid ratios, rounding of the eight-site relative costs, elementary load bounds, continuity and signs of the logged cells, coverage fractions and strip estimates. It does not solve the contact problem, verify the analytical arguments or regenerate the directed bounds. The six Table 4 intervals require the endpoint verifier for independent recomputation.

## Reproducing the mechanics

Use the same repository checkout and the commands below. The historical script `paper1_checks/check.py` reads the **review** manuscript and recomputes the six endpoint enclosures. After running it, run the edition check above to compare the new sources. The input data and code remain in the original verification directory.

Run the commands below from the repository root with Python 3 and mpmath 1.3.0 and SymPy 1.14. The Appendix U verifier and the table checks also require python-flint 0.9.0. Keep assertions enabled. The stress increments are in MPa. Stiffness is summed over one period in N/mm.

```sh
cd verification/analytical_validation
python3 certified_contact.py --M 2000 --counts 8 16 32 64 128 256 512 1024
python3 certified_contact.py --M 2000 --overlap 40 --clearance 10 --counts 8 16 32 64 128 256 512 1024
python3 rigid_square_certificate.py
python3 article_bounds.py
python3 sparse_onset_certificate.py
python3 whole_overlap.py
python3 balanced_rows_certificate.py
python3 free_sites_certificate.py
python3 projected_chord_certificate.py
python3 five_global.py
python3 count_thresholds.py
python3 five_equal.py
python3 six_offset.py
python3 reciprocal_score.py
python3 all_range_screen.py
python3 pair_certificate.py 320
python3 pair_certificate.py 448
python3 direct_identities.py
python3 paper1_checks/check.py
```

- Table 1 uses both directed runs. Figure 2B uses the first run at a stress increment of 0.000001 MPa. Each plotted point is the midpoint of a grid enclosure. The second run changes the overlap and clearance while preserving the period and sheet properties.
- Table 2 uses the rigid trial quotients from the third run. The fourth run evaluates (D1) and (D2). Round the lower endpoint down and the upper endpoint up to two decimals. The width measures the separation of two analytical bounds.
- The fourth and fifth runs check the shape inequalities and trace estimate for the [two-site comparison](../../docs/FINITE_LOAD_PLACEMENT.md#173-strict-comparison-at-positive-loads-in-the-original-geometries). The endpoint defect is evaluated one millimetre inside the overlap. The free gap must remain nonnegative over the entire overlap.
- The sixth run encloses the root, tilt and coefficient in Appendix E and reads the integer witnesses from the same directory. The remaining runs check the balanced and unrestricted tests and the projected slope estimate of the [supplement](../../docs/FINITE_LOAD_PLACEMENT.md). The five_global.py command requires [five_witnesses.json](../../verification/analytical_validation/five_witnesses.json) next to the verifier. It checks the remaining 56 leaves of the five-site upper bound. The balanced-row calculation checks the strict branch gaps and the two quadratic identities in Appendix G. No optimization software is required to replay the certificates.
- The count_thresholds.py command checks scalar inequalities and interval endpoints in H, K and P with the Python standard library. Its inputs include the free-level bracket and the earlier five-site upper bounds. It does not verify the full variational proofs.
- The five_equal.py and six_offset.py checks cover (N2) and (N3), and the spectral conditions in (L3), (O1) and (O2). Keep count_thresholds.py in the same directory. The [offset guide](../../docs/SIX_OFFSET.md) explains units, counts and assumptions.
- The reciprocal_score.py script checks the smoothing factors, sampling inequalities, allocation identities and rounding of the reported percentages using rational arithmetic. It does not solve the contact or conic optimization problems.
- The [finite-strip comparison](../../verification/analytical_validation/) is a separate discretization check. Its estimates do not enter the interval bounds.

### Tables 3 to 5 and Appendix U

Run the screen, F36 and the rigid-square calculation before interpreting the 56-cell ledger. Both precision settings should agree with [the printed bounds](../../verification/analytical_validation/pair_certificate_results.txt). The historical script compares the two review sources with the recorded results and recomputes six endpoint enclosures. The [verification report](../../verification/analytical_validation/paper1_checks/README.md) gives the additional Python dependencies and commands for regenerating the Ritz and force trials. The table checks use the archived 160 solves. Floating-point results may vary by solver version.

## Typesetting

In this directory, use a LaTeX distribution with amsmath, amssymb, geometry, booktabs, graphicx, TikZ and hyperref. Figures are drawn directly by TikZ. The SVG files serve the Markdown version.

```sh
pdflatex -no-shell-escape -halt-on-error article.tex
pdflatex -no-shell-escape -halt-on-error article.tex
pdflatex -no-shell-escape -halt-on-error supplement.tex
pdflatex -no-shell-escape -halt-on-error supplement.tex
```

The manuscripts omit author metadata. Before submission, the authors should supply affiliations, declarations and the journal's required metadata. The two terminal load windows, finite-grid optimality at arbitrary counts and an elementary evaluation of the contact baseline at arbitrary load remain outside the claims.
