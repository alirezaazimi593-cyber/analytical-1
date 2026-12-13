# Does the extreme pair remain optimal near the ceiling?

[Verifier](../verification/analytical_validation/pair_certificate.py) · [Closed interval ledger](../verification/analytical_validation/pair_certificate_results.txt) · [20 mm inputs](../verification/analytical_validation/pair_20.json) · [40 mm inputs](../verification/analytical_validation/pair_40.json)

## Result for the two continuous benchmarks

Use the full periodic two-sheet model of [paper 1](../manuscripts/paper-1-review/article.md), Sections 2–3 and Appendices Q–R. The sheets have free longitudinal edges, uniform prescribed prestress and initially touching frictionless contact across the full overlap. Only installation has a clearance. Units are mm, MPa and N/mm for length, stress and total stiffness. Set $d=\sigma-\sigma_0$. The following computer-assisted extension uses [F36](FINITE_LOAD_PLACEMENT.md) up to the old endpoints.

| Overlap and clearance | Installed levels in overlap coordinates | Previous endpoint | New endpoint | Upper bound on ceiling increment | Coverage floor |
|---|---|---:|---:|---:|---:|
| 20, 5 | 5, 15 | 0.020055 | 0.020858 | 0.021014 | 99.25% |
| 40, 10 | 10, 30 | 0.014470 | 0.015760 | 0.015981 | 98.61% |

For every positive increment through the new endpoint the equal, longitudinally uniform extreme pair is optimal among arbitrary nonnegative continuous-design measures. Every optimal measure is supported on the two levels by strict exposure loss away from them. The proof of optimality does not need uniqueness along each line. The previous two terminal probes 0.020800 and 0.015650 are included. A finite set of bolts has a separate optimization problem. Coverage divides the new endpoint by an upper bound on the attainable increment and rounds down. Above each new endpoint the sign up to the actual ceiling remains unresolved. An inconclusive estimate has no implication of strict loss.

The earlier sampled maximum included the installed row, so a zero excess could conceal a small violation between samples. The translation linear programs checked only one family of displacements. Here the sign is tested for the exact field through an energy error estimate. The following derivation explains all inequalities used by the verifier.

## 1. Why a displacement and a force trial suffice

Let $K_R(d)$ be the cost of the uniform equal pair and let $Q=B-\sigma G$ in full-period units. Write $g=Cu$ and use the angular probability norm throughout. In the symmetric sector the pair energy is $Q[u]+K\|g(\epsilon)\|^2$. The budget is convex in $d$ since it is a supremum of affine lower constraints on $K$ on the fixed cone. Zero row traces impose separate feasibility constraints. Feasibility of two endpoints implies feasibility along their chord by linearity of the full energy.

The [odd screen A1](ALL_LOAD_PLACEMENT.md) holds by [the interval screen](../verification/analytical_validation/all_range_screen.py). The free mode has a single negative direction after restricting to half-period interchange symmetry and even angular parity. Translation aligns the even-sector carrier, and angular reflection averaging leaves it unchanged and discards nonnegative complementary work. Half-period averaging preserves contact. The discarded interchange-odd work is nonnegative for $K\ge 2Ld/\beta$ by A1. This lower bound already follows by testing the symmetric free trial.

A positive signed score $S$ in Q3 supplies a feasible endpoint upper cost $1/S$ even before strict attainability has been established. Here is the argument. For balanced signed work $s=a-p$, the free inverse of its gap functional has energy $-S$ on the affine quotient. In coordinates with energy $-x_0^2+\|x'\|^2$, two negative-energy vectors have absolute polarized product at least the product of their negative-energy square roots by Cauchy–Schwarz. A half turn of the force changes the carrier sign and preserves its constraints. Choose the sign making the work positive on the test field. Thus for any symmetric admissible $u$ of negative free energy,
$$
 \sqrt{S(-Q[u])}\le \langle a-p,Cu\rangle\le \|g(\epsilon)\|.
$$
The last step uses nonnegative pressure, nonpenetration and Q1 on the pair. This proves the upper bound on the symmetric sector and hence on the full cone by the preceding screen. The finite score is strictly positive and continuous in stress locally, so each endpoint lies strictly below the ceiling. No assumed value of the ceiling enters the comparison.

For an admissible symmetric polynomial trial $u$ put $h=\|g(\epsilon)\|>0$ and $k(d)=-Q[u]/h^2$. Use one fixed trial throughout a closed cell $[a,b]$, chosen from either endpoint. Let $U_a,U_b$ be the two force upper costs. Set
$$
 k_0=\min(k(a),k(b)),\qquad E=\max(U_a-k(a),U_b-k(b)).
$$
Then $0<k_0\le K_R$ and $0\le K_R-k(d)\le E$ throughout the cell whenever the checked lower bound is positive. This follows by convexity, with no assumption on monotonicity of the placement sign.

## 2. Error estimate retaining both endpoint traces

Scale the exact symmetric critical pair field $u_R$ to the same free carrier as the trial. The trial has nonzero carrier since $k_0>0$. Let $J$ be the angular half turn, $W=o-2\epsilon$, $t=(y-\epsilon)/W$ and $S_t=(1-t)I+tJ$. Define $v(t)=g(y)/h$, $w=(u_R-u)/h$, $z=Cw(\epsilon)$ and $s^2=Q[w]$. Stationarity in the cone at the critical field gives
$$
 s^2+k_0\|z\|^2\le E.
$$
Indeed, expanding the trial pair energy about the exact zero gives a nonnegative cross term along the segment to the trial. The carrier of $w$ vanishes, hence $Q[w]\ge\xi B[w]$ with $\xi=0.72$ by the stable level bounds checked in the code. The affine component is retained.

The normalized exact trace is $v(t)+S_t z+r(t)$ with
$$
 \|r(t)\|\le c s t(1-t),\qquad
 c^2=\frac{2W^3}{3D_sL(1-\nu^2)\xi}.
$$
Indeed the zero-endpoint inverse of the second derivative on the unit interval has squared kernel norm $t^2(1-t)^2/3$. Scaling back supplies $W^3$. Completing the square in the plate form controls the sheet transverse curvatures by $B/[D_s(1-\nu^2)]$. The two-sheet difference costs a factor two and angular probability a factor $1/L$.

On $0<t\le1/2$ define
$$
 F=\frac{\|v(t)\|^2-1}{t},\qquad
 V=\|v(t)\|^2,\qquad
 A=\left\|\frac{S_t v(t)-v(0)}{t}\right\|^2 .
$$
These expressions extend polynomially to zero. The exact exposure difference from the left row, divided by $h^2t$, is at most
$$
 F+2\sqrt{E\left(A/k_0+c^2(1-t)^2V\right)}
   +E\left(c/\sqrt{k_0}+c^2 t(1-t)^2\right). \tag{P1}
$$
To see this, expand the squares. Self-adjointness of $S_t$ gives the $A$ term and contraction lets us discard $\|S_t z\|^2-\|z\|^2$. Combine the two linear errors by weighted Cauchy–Schwarz. For the mixed error use $2s\|z\|\le E/\sqrt{k_0}$, and for the last square use $s^2\le E$. This proves (P1). Strict negativity also controls the one-sided derivative. Reflection covers the other half. Translating the exact critical field and averaging its work against any competing purchase now proves the pair lower bound on its budget. Equality forces support on the maximizing levels.

## 3. Reproducible arithmetic

The JSON numbers encode trial functions, not measured parameters. Only the integer micro-MPa increment, geometry, coefficient strings, lift, pressure list and filter order are used. The strings represent exact decimals enclosed by Arb. The candidates were recovered from the order 24, degree 32 [Ritz calculation](../verification/analytical_validation/ritz_check.py) by retaining the map back through the stable singular vectors and triangular factors. Their provenance is irrelevant to validity once verified. Candidate choices and filter orders need not optimize either side.

* On sheet one each row of coefficients uses $1,x$ and the twice integrated Chebyshev polynomials $T_0,\ldots,T_{30}$ with both integration constants zero at $x=0$, where $x=2y_{\rm local}/150-1$. Use the orthonormal angular basis $1,\sqrt2\cos(m\theta)$. Sheet two follows by negative reflection and half turn. The constant lift adds half to each opening contribution. Energy uses exact polynomial integration with ball coefficients. The free stress input is the 30-decimal bracket in [the directed calculation](../verification/analytical_validation/paper1_checks/intervals.txt).
* The gap is polynomial in $y/o$ and $(1+\cos\theta)/2$. Tensor Bernstein coefficients, with recursive bisection by de Casteljau, must all be strictly positive on each accepted rectangle. The lift costs no free energy. No contact grid error or solver tolerance is used.
* The design force uses the normalized lifted row gap, with half mass weighting on each reflected level. Each pressure triple gives a transverse index in units $o/160$, phase in units $\pi/768$ and positive weight. Use equal reflected angular copies, rescale total mass to the design mean and average by half-period interchange. Apply the unit-mean squared Fejér kernel twice to both measures. This preserves positivity, balance and the Q1 bound. Its multiplier is the normalized autocorrelation of the triangular sequence. The score therefore uses its fourth power and vanishes beyond mode $2(n-1)$ for these trials. The zero-mode kernel includes both sheets. For positive modes reflection and the two signs give the factor $4/L$ multiplying a single free-sheet kernel. Endpoint sources use the interior limit.
* The verifier removes the zero constant of the numerator algebraically before division by $t$. It bounds $F,A,V$ separately by Bernstein coefficients on 16 closed subintervals. The logged upper value is for the chosen endpoint trial. Every cell must pass the strict comparison with $-0.005$ before rounding. The other endpoint need not pass.

Run from verification/analytical_validation with assertions enabled, Python 3.12, mpmath 1.3.0 and python-flint 0.9.0.

```bash
python all_range_screen.py
python projected_chord_certificate.py
python rigid_square_certificate.py
python pair_certificate.py 320
python pair_certificate.py 448
```

The two precisions produced identical printed ledgers. There are 26 and 30 closed stress cells, with 1772 and 1382 accepted contact rectangles across the endpoint trials, respectively. The interval proofs rely on the stated model, the free spectrum and the earlier A1 and F36 results. Independent mathematical review remains appropriate.
