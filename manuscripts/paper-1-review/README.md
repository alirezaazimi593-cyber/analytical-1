# The stiffness cost of discrete connections in overlapping plates under unilateral contact

## Changes of support at fixed stress

Section 8.8 separates the share of the attainable increment from the gain over the free stress. Appendix S gives the count laws for selectable strengths and local estimates for the saving that results from allowing interior placement. Appendix T gives two finite conic problems with a one-sided error. These are analytical results. Neither terminal stress interval has been classified by these estimates.

[Article](article.md) · [LaTeX](article.tex) · [Geometry and opening](figures/geometry.svg) · [Stiffness penalties](figures/cost.svg)

## Scope

Theorem 1 concerns a fixed target close to free buckling and a positive edge clearance. The number of sites counts both rows together. The continuous optimum, an attaining sequence of discrete grids and the optimum at a prescribed small count are three different design problems. Theorem 2 in Appendix E determines the unique limiting two-site optimum in both reference geometries. Appendix E also gives the exact one-site coefficient. Appendix F classifies the leading cost at every fixed count for independently selectable stiffnesses in the two examples. Theorem 3 establishes exact persistence of the one-site and two-site designs for sufficiently small positive increments, without a numerical threshold. [Appendices H to K and the design guide](../../docs/COUNT_TRANSITIONS.md) give a geometric range for the four- and six-site thresholds, the second-order variational coefficient, a uniform joint limit and the odd-count allocation law. The [proof audit](../../docs/AUDIT.md) records their assumptions.

[Appendices L to P and the offset guide](../../docs/SIX_OFFSET.md) resolve the phase extremum at six, eight and ten sites in the stated classes. They give positive-load persistence results and exclude every arrangement on one or two levels at five identical sites.

[The prescribed-target results](../../docs/TARGET_BUDGET.md) connect Appendices Q and R to the sharp row and area count laws, distinguish coverage from stress gain and give a one-sided refinement of the reciprocal error. The construction index in this estimate is independent of the spring count.

## Reproducing the calculations

Run the commands below from the repository root with Python 3 and mpmath 1.3.0 and SymPy 1.14. Keep assertions enabled. The stress increments are in MPa. Stiffness is summed over one period in N/mm.

```sh
cd verification/analytical_validation
python3 certified_contact.py --M 2000 --counts 8 16 32 64 128 256 512 1024
python3 certified_contact.py --M 1200 --overlap 40 --clearance 10 --counts 64 256 512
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
```

- Table 1 and Figure 2B use the first run at a stress increment of 0.000001 MPa. Each plotted point is the midpoint of a grid enclosure. The second run changes the overlap and clearance while preserving the period and sheet properties.
- Table 2 uses the rigid trial quotients from the third run. The fourth run evaluates (D1) and (D2). Round the lower endpoint down and the upper endpoint up to two decimals. The width measures the separation of two analytical bounds.
- The fourth and fifth runs check the shape inequalities and trace estimate for the [two-site comparison](../../docs/FINITE_LOAD_PLACEMENT.md#173-strict-comparison-at-positive-loads-in-the-original-geometries). The endpoint defect is evaluated one millimetre inside the overlap. The free gap must remain nonnegative over the entire overlap.
- The sixth run encloses the root, tilt and coefficient in Appendix E and reads the integer witnesses from the same directory. The remaining runs check the balanced and unrestricted tests and the projected slope estimate of the [supplement](../../docs/FINITE_LOAD_PLACEMENT.md). The five_global.py command requires [five_witnesses.json](../../verification/analytical_validation/five_witnesses.json) next to the verifier. It checks the remaining 56 leaves of the five-site upper bound. The balanced-row calculation checks the strict branch gaps and the two quadratic identities in Appendix G. No optimization software is required to replay the certificates.
- The count_thresholds.py command checks scalar inequalities and interval endpoints in H, K and P with the Python standard library. Its inputs include the free-level bracket and the earlier five-site upper bounds. It does not verify the full variational proofs.
- The five_equal.py and six_offset.py checks cover (N2) and (N3), and the spectral conditions in (L3), (O1) and (O2). Keep count_thresholds.py in the same directory. The [offset guide](../../docs/SIX_OFFSET.md) explains units, counts and assumptions.
- The final script checks the smoothing factors, sampling inequalities, allocation identities and rounding of the reported percentages using rational arithmetic. It does not solve the contact or conic optimization problems.
- The [finite-strip comparison](../../verification/analytical_validation/) is a separate discretization check. Its estimates do not enter the interval bounds.

## Typesetting

Run the following commands in the directory containing `article.tex` with a LaTeX distribution that includes TikZ, amsmath, amssymb, geometry, booktabs, graphicx and hyperref. The source draws both figures directly. The SVG files accompany the Markdown text.

```sh
pdflatex -no-shell-escape -halt-on-error article.tex
pdflatex -no-shell-escape -halt-on-error article.tex
```
