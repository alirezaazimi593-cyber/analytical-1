# The stiffness cost of replacing continuous connections by point springs in plate buckling with unilateral contact

[Read the article](article.md) · [Supplementary proofs](supplement.md) · [Article LaTeX](article.tex) · [Supplement LaTeX](supplement.tex)

This directory is a separate journal manuscript based on [the full review edition](https://github.com/alirezaazimi593-cyber/analytical-1/tree/eb06b5a28a0ec275002ca3521f74648c124fabc1/manuscripts/paper-1-review). The verification files cited here are those of revision `eb06b5a28a0ec275002ca3521f74648c124fabc1`. Both LaTeX documents are independent compilation units. The main text contains the fixed-target proof, two figures and Tables 1 to 4. The Supplement carries the detailed limits, Table 5, the finite-count results and the interval argument. Its Appendix F also contains an unnumbered coefficient table.

## Elastic contact extension

[Section 8.9](article.md#89-what-the-support-of-a-hole-changes) and [E1–E20](../../docs/ELASTIC_CONTACT.md) replace an effective radial length by a specified elastic boundary. The support threshold and the elastic pin counterexample concern the normalized onset test. The preloaded seat and shank calculations are separate.

Run `python3 verification/analytical_validation/elastic_contact_certificate.py` from the repository root with assertions enabled. This uses the archived free-mode interval and standard-library rational arithmetic.

## Bolt stiffness and the initial slope

[Section 8.8](article.md#88-from-bolt-dimensions-to-an-onset-test) uses the [component derivation B1–B17](../../docs/BOLT_CELL.md) to connect slip and relative rotation to diameter, seat properties and hole engagement. The examples compare scaled elastic work near onset. They do not size a fastener for a prescribed member load.

From the repository root run `python3 verification/analytical_validation/bolt_cell_certificate.py` with assertions enabled. This invokes the slip checks below and uses the same archived eigenvalue interval. The new calculations require only the Python standard library.

## Elastic slip extension

[Section 8.7](article.md#87-how-transfer-through-the-faces-changes-the-count) and the [derivation of V1–V12](../../docs/SLIP_AND_COUNT.md) treat eccentric face slip, a fixed averaging window, four-site cancellation, off-tuning sensitivity and the distinction between point and averaged opening. For the new results use the current checkout. The historical revision above supplies the scalar inputs only. The referenced free eigenvalue brackets are in [intervals.txt](../../verification/analytical_validation/paper1_checks/intervals.txt).

From the repository root run `python3 verification/analytical_validation/slip_count_certificate.py`. The calculation checks both reference geometries, the sufficient inequalities on the whole ratio interval [0,2], and the two 5% tolerance intervals. The count threshold refers to the initial slope. The fixed-target asymptotics permit overlapping observations. The scalar load certificates and parity claims are unchanged.

## Reading and checking the results

| Question | Main article | Proof or computational input | Scope |
|---|---|---|---|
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

The script compares displayed equations, citation keys, DOIs and table entries between Markdown and LaTeX. It checks the logged grid ratios, rounding of the eight-site relative costs, elementary load bounds, continuity and signs of the logged cells, coverage fractions and strip estimates. It does not solve the contact problem, verify the analytical arguments or regenerate the directed bounds. The six Table 4 intervals require the endpoint verifier for independent recomputation.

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
