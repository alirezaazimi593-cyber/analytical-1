# Paper 1 | Selecting the row offset at small positive load

[Manuscript, Section 8.7 and Appendices L to P](../manuscripts/paper-1-review/article.md) · [TeX](../manuscripts/paper-1-review/article.tex) · [Earlier count laws](COUNT_TRANSITIONS.md)

The two references use $b=150$ mm, $L=1000$ mm, thickness $1.5$ mm, $E=200000$ MPa and $\nu=0.3$. The overlap and clearance are $(20,5)$ or $(40,10)$ mm. Here $d$ is the target stress increment above free buckling. Results below require the full frictionless overlap constraint and the relative affine degrees of freedom.

## Designs with a proof of persistence

These are exact layouts on some positive interval $0<d<d_c$ in each reference. The endpoint can depend on the count, design class and geometry. Heights are measured from the near edge of the overlap. The longitudinal coordinate is periodic. A common origin may be added to all positions. For a row with $l$ sites and origin $x_0$, use $x_j=x_0+jL/l$ with $0\le j<l$.

| Total sites | Allowed strengths | Transverse levels | Sites per row | Relative shift | Proof |
|---:|---|---|---|---|---|
| 1 | free | middle | 1 | — | G |
| 2 | free | middle | 2 | — | G |
| 3 | identical | middle | 3 | — | P |
| 4 | free | extreme permitted | 2 + 2 | $L/4$ | P |
| 6 | free | extreme permitted | 3 + 3 | zero | L, M |
| 8 | identical | extreme permitted | 4 + 4 | $L/8$ | O |
| 10 | identical | extreme permitted | 5 + 5 | zero | O |

The middle is $o/2$. The extreme permitted levels are $\epsilon,o-\epsilon$. In every listed case the optimum uses equal strengths, including those in which the strength distribution was left free. In the identical class the stated count is mandatory. With free strengths the count is an upper bound.

## What the second coefficient measures

For each listed two-row polygon with $N=6,8,10$, the excess over the continuous optimum is $B_N d^2+o(d^2)$ in the indicated class. Each table entry encloses $B_N$ in N/(mm MPa²). The near-onset stress expansion for the total stiffness additionally contains the continuous terms in (17).

| Count | 20 mm overlap | 40 mm overlap |
|---:|---:|---:|
| 6 | (14885877.152, 14885877.387) | (1526732.252, 1526732.282) |
| 8 | (2089554.093, 2089554.269) | (208311.732, 208311.755) |
| 10 | (2574281.571, 2574281.712) | (237678.064, 237678.083) |

The limiting reduction in **excess** for eight compared with ten identical springs is approximately 18.83% and 12.36%, respectively. The ratio of total stiffness budgets tends to one. No percentage change in ultimate load follows from these ratios. The comparison is possible because the exactly-eight and exactly-ten equal-strength classes are not nested.

At first order each row separately integrates the first two harmonics of the squared free gap. Rotating a polygon therefore leaves that work unchanged. At second order the point forces also deform both sheets. The interaction between rows and the moving contact reactions selects the relative angle. In (L1) the diagonal term is independent of angle. The row interaction enters through $V_n$ and the contact interaction through $D_n$. Their signs matter, including the phase reversal at the far endpoint.

## The exceptional case of five identical sites

The three-level witness of (F43) has normalized free work above 1.022. Appendix N gives an upper bound of 1.02185 on **all** five-identical designs on at most two levels, without a row-balance assumption. At least two sites are strictly on each side of the middle in any optimizer at onset. The separation argument also forces a nonzero spread of the majority heights. These statements do not determine the maximizing phases, the precise heights or whether exactly three levels suffice.

The witness costs strictly less than any design on two levels throughout $0<d\le2\,10^{-9}$ MPa at 20 mm and $0<d\le5.9\,10^{-9}$ MPa at 40 mm. Those tiny sufficient comparisons are unrelated to numerical endpoints for the persistence results above.

## Reproducing the arithmetic

From the repository root, run with Python 3 and assertions enabled.

```sh
cd verification/analytical_validation
python3 count_thresholds.py
python3 five_equal.py
python3 six_offset.py
```

- [count_thresholds.py](../verification/analytical_validation/count_thresholds.py) checks scalar inequalities in H, K and P using the original free-stress enclosure.
- [five_equal.py](../verification/analytical_validation/five_equal.py) verifies the one-against-four test by quadratic extrema and both two-against-three bounds over 5000 closed height intervals. The lower witness is in [Section 24](FINITE_LOAD_PLACEMENT.md#24-five-identical-screws-must-break-row-balance) and is checked separately by [free_sites_certificate.py](../verification/analytical_validation/free_sites_certificate.py).
- [six_offset.py](../verification/analytical_validation/six_offset.py) includes squares and pentagons. It checks signed margins for the full phase intervals. The finite groups are 500, 375 and 300 for the three counts. It bounds the whole remaining series, with a separate direct-diagonal integral estimate. It also checks interval intersection with (C3) at spatial frequency two in each geometry. No optimization package or sampling assumption is used.

The scripts share the free-level bracket. They do not establish the spectral isolation argument or the variational and transport proofs by themselves. Independent review should check the absolute convergence of the differentiated angle terms, the distinction between moment and density units and the use of transported fields near moving point loads.
