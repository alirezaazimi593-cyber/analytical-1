# Paper 1 | Count thresholds and identical springs

[Article, Section 8.6 and Appendices H to K](../manuscripts/paper-1-review/article.md) · [TeX](../manuscripts/paper-1-review/article.tex) · [Rational checks](../verification/analytical_validation/count_thresholds.py) · [Previous placement proofs](FINITE_LOAD_PLACEMENT.md)

For the positive-load optima at three, four, six, eight and ten sites and the exclusion of two levels at five identical sites, see the [offset and persistence guide](SIX_OFFSET.md).

## What is fixed?

The plates are identical and periodic with full frictionless unilateral contact. They carry a specified common prestress. All placement statements below are at onset unless a positive stress interval is given. A phase is $2\pi x/L$. The two levels are $\epsilon$ and $o-\epsilon$, strictly inside the physical overlap.

| Question | Result | Source |
|---|---|---|
| When does one transverse line stop being optimal? | At four sites throughout the sufficient range (H1). | Theorem 4 |
| When is the continuous slope first attained? | At six under (5). Equal row work requires equal total strengths and two vanishing longitudinal moments per row. | Appendix H and (F29) |
| Does the exact cost still differ for fixed $N\ge6$ with selectable strengths? | Yes. The coefficient of $d^2$ is strictly positive and given by (I3). | Theorem 5 |
| Can the stress increment depend on count? | The leading excess divided by $d^2/N^3$ has the same limit along every joint path with $d\downarrow0$ and $N\to\infty$. | Theorem 6 |
| What if exactly $N$ strengths must be equal? | Even counts have the same joint equivalent. Odd counts have a larger leading term proportional to $d/N^2$. | Theorem 7 |
| What if one identical spring can be omitted? | Choosing the preceding even count recovers the inverse cube at leading order. | End of Appendix K |

## Geometry

Use $b$ for plate width, $L$ for period and $o$ for overlap. The following simultaneous bounds are sufficient. They are not claimed to be the largest possible region.

$$
 .25\le\nu<.5,\quad b/L\le .16,\quad o/b\le .30,\quad
 o/L\le .042,\quad .10\le\epsilon/o\le .48 .
$$

All dimensions are positive. The proofs in H compare every triple with a centered triple and give a four-site construction strictly beating every single level. They do not identify all maximizing four-site coordinates throughout the region. Use Appendix F for the stronger four- and five-site results in the two reference geometries. Equation (K3) is a separate sufficient test for the odd equal-strength formula, including some geometries outside (H1).

## Seven springs or six?

For both examples choose arbitrary longitudinal origins $x_1,x_2$ modulo $L$. The following are leading-order designs. Total stiffness is $K$.

| Design | First row | Second row | Stiffness per site in rows 1 and 2 |
|---|---|---|---|
| Six identical | $x_1+jL/3$ | $x_2+jL/3$ | $K/6,\ K/6$ |
| Seven identical | $x_1+jL/3$ | $x_2+jL/4$ | $K/7,\ K/7$ |
| Seven adjustable | $x_1+jL/3$ | $x_2+jL/4$ | $K/6,\ K/8$ |

Use $0\le j<3$ or $0\le j<4$ according to the denominator. Row interchange is allowed. The additional site with equal stiffness forces a 3:4 allocation. Reweighting restores 1:1. The saving relative to the best seven identical springs tends to between 1.35% and 1.37% of the total stiffness. The two designs with equal row totals both beat seven identical springs throughout the explicit intervals in Appendix K. The equal-slope designs need not have the same cost at second order.

## Evaluating the odd-count formula

In the notation of Appendix K define $X=2C_0^2/[N^2(E_0+\sqrt{E_0^2+4\chi C_0^2/N^2})]$. Then $R=A-X$ solves (K2). The slope is $L/(\Delta_0^2 R)$. This evaluation avoids cancellation in the smaller quadratic root. Use it for all odd counts from seven in the two reference geometries and from eleven in (H1). No phase optimization remains for that slope.

| Exactly $N$ identical sites | $R$, 20 mm overlap | $R$, 40 mm overlap |
|---:|---:|---:|
| 7 | (1.10948795, 1.10948796) | (1.10887605, 1.10887606) |
| 9 | (1.11553358, 1.11553359) | (1.11491736, 1.11491737) |
| 11 | (1.11859387, 1.11859388) | (1.11797547, 1.11797548) |
| 13 | (1.12035399, 1.12035400) | (1.11973434, 1.11973435) |
| 21 | (1.12309063, 1.12309064) | (1.12246903, 1.12246904) |
| 101 | (1.12471746, 1.12471747) | (1.12409470, 1.12409471) |

## Scope and unresolved questions

- In the two references five identical springs remain the exceptional unsolved onset layout. Appendix N also rules out every layout on at most two levels. The variable-strength result cannot be applied to identical strengths.
- Equation (I3) is a variational coefficient with explicit spectral terms and a truncation bound. Appendix L solves (I5) by alignment in both references. The count law has a uniform error order, without a calibrated count cutoff.
- Appendices G, M, O and P prove persistence in the specified classes without numerical endpoints. Positive-load comparisons in H, K and N prove a strict ranking over small intervals. They do not establish persistence of the optimal coordinates at every load.
- This model prices incremental normal stiffness. The small stress intervals are mathematical guarantees for the model and are not fastening rules for fabricated members.
