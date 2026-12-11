# Inner detuning boundary and oscillatory disk aliases

## 1. Inner scale of the pure-power effective problem

Use FRACTIONAL_DETUNING notation (budget-unit coordinates a_d,b_d,c_d), with the fixed hybrid continuum and its independent fast/slow blocks. Let alpha* be the unique minimizer of D(alpha), F*=F(alpha*) and suppose
$$
 \delta_N=-D_0 N^{-4}+h N^{-9/2}+o(N^{-9/2}).
$$
Here h is fixed in budget units, not a geometric imperfection. In the pure-power finite effective problem V_N, with exact added diagonal compliances V_s n_i^-4 and V_f n_i^-6, the sharp law is
$$
 \boxed{N^6(\mathcal V_N(\delta_N)-3b_0)\to F_*+J(h_+)^{4/3}.}       \tag{1}
$$
This holds for integer or relaxed counts. In this region the continuous optimum is exactly 3b0. The formula is NOT automatically a result for arbitrary physical station layouts: the count-dilation theorem has only fixed-relative accuracy.

Proof: choose counts n_i=N alpha_i*+O(1) (round down if needed), so D(alpha_N)-D0=O(N^-1) or better. On this sequence the slow alias work is D0 N^-4+o(N^-9/2) and the first normalized fast charged alias loss is F*/(3N^6)+o(N^-6). Set B=(h_++epsilon)/kappa, C=(B²/(2k))^(1/3)>0 and choose
$$
 b_d=B N^{-9/2},\quad c_d=C N^{-3},\quad
 a_d=[F_*/3+k C²+B²/C+\epsilon]N^{-6}.
$$
The normalized slow constraint is strictly positive of order N^-9/2 by (1) of FRACTIONAL_DETUNING and the exact PSD alias loss; its Taylor error is O(N^-6) and the change of force in its alias is O(N^-7). The fast effective Schur first diagonal is a_d-k c_d²-F*/(3N^6)+o(N^-6); its off-diagonal is b_d+o(N^-9/2), second diagonal c_d+o(N^-3). The strict Schur margin proves feasibility. Send epsilon to zero.

Conversely a near-optimal solution has a_d=O(N^-6), and continuous fast concavity and the positive curvature argument in FRACTIONAL_DETUNING give c_d=O(N^-3), b_d=O(N^-9/2). Budgets approach b0 by compactness and uniqueness. The slow constraint first forces all counts comparable to N by its positive row force losses, then D(alpha_N)<=D0+O(N^-1/2), hence alpha_N->alpha*. More precisely
$$
 \kappa b_d N^{9/2}\ge h+\sqrt N[D(\alpha_N)-D_0]+o(1)\ge h+o(1).
$$
This uses the relative force formula with the sharper Taylor error once counts are comparable. The fast scalar alias absorption lower bound yields N^6 excess >=F*+o(1) in all cases. If h>0, b_d is bounded below by a positive multiple of N^-9/2; fast positivity forces c_d>=c N^-3. Expand the effective fast Schur with the established scales to get
$$
 a_d\ge F_*/(3N^6)+k c_d²+b_d²/c_d+o(N^-6).
$$
Minimize as in the previous theorem. This gives (1). In particular the 9/2 scale is required because (9/2)*(4/3)=6. If only delta_N N^4->-D0 is specified, no sextic equivalence follows.

## 2. Second principal term for the actual fixed disk

For the hybrid slow axial face port on one strip, use the true prestressed plane symbol of PRESTRESSED_DISK_SYMBOL. Let q=2pi m/L, Q=|q|, eta=Qv, S=sigma_s t and define
$$
 f(v)=(1+v²)^{-3/2}\left[
 \frac{v²}{(1+v²)[\mu(1+v²)-S]}
 +\frac{1}{(1+v²)[C(1+v²)-S]}
 +\frac{e²}{D(1+v²)^2}\right].
$$
Thus int f=J_x and f(0)=1/(C-S)+e²/D>0. The membrane part is exact in the full-plane inverse; replacing the bending inverse by its leading part incurs relative O(Q^-2) uniformly in v, since the bounded stress term has order Q² and bending order Q⁴. A bounded normal foundation similarly changes it at relative O(Q^-4). The squared circular multiplier is
$$
 [2J_1(x)/x]^2=\frac4{\pi x^3}
 [1+\cos(2x-3\pi/2)]+O(x^{-4}).
$$
The remainder estimate is uniform for x>=aQ sufficiently large. With the Fourier normalization 1/(2pi L), substitute x=aQ sqrt(1+v²). The nonoscillatory term is 2 Q^-4 J_x/(pi² a³ L). The oscillatory integral has its unique stationary point v=0; the second derivative of sqrt(1+v²) there is 1. Therefore
$$
 \int_{\mathbb R} f(v)\cos(2aQ\sqrt{1+v²}-3\pi/2)\,dv
 = f(0)\sqrt{\pi/(aQ)}\cos(2aQ-5\pi/4)+O(Q^{-1}).
$$
For completeness split with a smooth compact cutoff around zero. On its support use the local stationary-phase change of variable sqrt(1+v²)=1+t²/2 with t having the sign of v; the Gaussian oscillatory integral yields phase +pi/4 and the leading amplitude at zero. Outside, derivative of the phase is bounded away from zero and the amplitude and its differentiated quotient by phase derivative are integrable, so integration by parts gives O(Q^-1). The usual local quadratic-phase remainder is O(Q^-1) or smaller; all amplitude derivative bounds are uniform for stress in the small closed detuning interval. No asymptotic expansion of a nonintegrable tail is used.

Let theta=4pi a/L, and set
$$
 c_s=\frac{2}{\pi²a³L}(L/(2\pi))^4 J_x,\quad
 d_s=\frac{2}{\pi²a³L}(L/(2\pi))^4 f(0)\sqrt{L/(2a)}.
$$
Then the scalar compliance of each unrestrained or restrained slow strip is
$$
 \boxed{R_{s,m}=c_s |m|^{-4}
 +d_s |m|^{-9/2}\cos(\theta |m|-5\pi/4)+O(|m|^{-5}).}       \tag{2}
$$
Here V_s=2 zeta(4)c_s. These constants are evaluated at the tuned stress when using the inner detuning path: its change O(N^-4) is negligible in the scaled alias. The finite-strip endpoint correction is exponentially small by the verified low-stress half-line coercivity and interior-disk transfer proof in PRESTRESSED_DISK_SYMBOL. For the two scalar restrained/unrestrained sectors the difference caused by the normal bed is O(|m|^-8) in the slow port and O(|m|^-10) in the fast port: in the plane use the resolvent denominator difference of the bending parts, bounded by O(Q^-4) times their original integral; on the strip the two boundary corrections are exponentially small. Component orthogonal diagonalization gives the full row compliance as a common scalar times I plus these norm-bounded off-row corrections. The fast normal scalar has principal c_f |m|^-6 with error O(|m|^-13/2) by the same stationary-phase argument. These quantitative conclusions are specific to the independent strip-copy hybrid, not a general symbol theorem for intersecting ports, coalescing rows or folded corners.

## 3. Refined equal-grid upper and lower tests

At the fixed carrier j=1 or -1, an equal grid of n stations on one row has demodulated force aliases at m=j+kn. Sum (2) over k≠0. Absolute summability of the error, and the paired expansions of |kn±j|^-p, give
$$
 W_s^{grid}(n)= V_s n^{-4}+2 d_s\cos(\theta j)n^{-9/2}P(n\theta)+O(n^{-5}),
 \quad
 P(x)=\sum_{k\ge1}\frac{\cos(kx-5\pi/4)}{k^{9/2}} .             \tag{3}
$$
The shift in the phase is retained, not replaced by its zero-carrier value. In the leading nonoscillatory term the paired linear shift cancels; in the second term the two cosine phases sum to 2cos(theta j)cos(k n theta-5pi/4). The fast alias is V_f n^-6+O(n^-13/2). These expansions are independent of the grid origin.

For clarity, the refined comparison is valid for whole-field stability and not only an assumed carrier trial. At high m the full row compliance is bounded above and below in Loewner order by the common scalar row value plus/minus C|m|^-8 (slow) or C|m|^-10 (fast) times I. Choose the constants uniformly on the detuning interval. For the upper test restrict the dual force family to demodulated constant forces per carrier on equal-weight grids, as in HIGHER_ORDER_DESIGN §2.2. Different carriers do not collide within a row when n>2. Cross-row coincidences are controlled by the diagonal majorant. The resulting effective sufficient inequalities use (3) with a signed positive O(n^-5) error, and V_f n^-6 with positive O(n^-13/2) error. For necessity among equal-grid locations (even if their purchased weights are unequal), take a single complex carrier demand and arbitrary optimizing forces. Their Fourier moments at j+kn on that row have the same modulus as the moment at j, solely by the locations. Cauchy–Schwarz bounds the spring work below by |z_j|²/b_i. Retain exact work at j and the diagonal minorant for all high aliases on each row; at remaining harmonics discard nonnegative work. The same effective necessary inequalities hold with negative remainder of the displayed orders. At low modes affine balance is retained or relaxed only in the necessary direction; no unobserved negative harmonics exist. Thus equal-grid cost can be squeezed to this finer accuracy without a rate for arbitrary-layout sampling. The necessary grid argument does not apply to nonequispaced locations.

## 4. Exact inner law for the grid class, and a resolved region for ALL layouts

In the specified model theta=2pi/250. Put
$$
 H_* = b_0²\min_{0\le r<250}\{2d_s\cos\theta\,P(2\pi r/250)\}
       \sum_i\omega_i(\alpha_i^*)^{-9/2}.                     \tag{4}
$$
The finite minimum of a convergent series (equivalently a real part of a polylogarithm) is an exact constant. No optimization over continuum station locations is hidden here. In particular H*<0, since the r=0 term is -zeta(9/2)/sqrt2 and cos(theta)>0.

Let K_N^grid be the infimum over at most N stations on independent equal grids on the three prescribed rows, allowing arbitrary positive weights. For the inner detuning of §1,
$$
 \boxed{N^6(K_N^{grid}-3b_0)\to F_*+J[(h+H_*)_+]^{4/3}.}       \tag{5}
$$
Proof: choose each count at or below N alpha_i* with the residue minimizing (4); this changes counts by a bounded number (<=250 per row), so D(alpha_N)-D0=O(N^-1)=o(N^-1/2). The expansion of the normalized slow alias work becomes D0 N^-4+H* N^-9/2+o(N^-9/2). Use the recovery of §1 with h replaced by h+H*, and the refined upper test; the slow O(n^-5) error is smaller than the strict N^-9/2 margin and the fast O(n^-13/2) error is smaller than the strict N^-6 margin. For the lower, first use the fixed-tolerance general necessary test of HIGHER_ORDER_DESIGN on any near-optimal design with cost O(N^-6). The continuous fast curvature gives b_d=O(N^-9/2), c_d=O(N^-3); the slow test with padded counts implies (1-eps)D(alpha)<=D0 for any limiting fractions, with comparability forced even if some counts were small. Send eps->0, giving alpha=alpha*. Now for the grid class the finer necessary test implies
$$
 \kappa b_d N^{9/2}\ge h+\sqrt N[D(\alpha_N)-D_0]+H_*+o(1).
$$
The count sum may be less than N but D(alpha_N)>=D0 still holds (scaling all fractions to sum 1 decreases D). Each residue contribution is bounded below by its minimum, with limiting fractions alpha*. Apply the Schur lower proof of §1, or fast absorption when h+H*<=0. This proves (5); no assumption of convergence of residue phases on all optimizing sequences is needed.

**All arbitrary longitudinal layouts.** The initial fixed-tolerance argument in the last proof applies unchanged to arbitrary layouts. The grid recovery guarantees the O(N^-6) upper bound. Thus all near-optimal sequences at this scale have alpha->alpha*. The fixed-tolerance fast absorption lower test, sending eps->0, then gives
$$
 F_*\le\liminf N^6(K_N-3b_0)\le\limsup N^6(K_N-3b_0)
 \le F_*+J[(h+H_*)_+]^{4/3}.                                  \tag{6}
$$
In particular the bounds MATCH whenever h<=-H*:
$$
 \boxed{K_N- K_*(\delta_N)\sim F_* N^{-6}
 \qquad(h\le-H_*).}                                            \tag{7}
$$
This includes the exact previously unresolved path delta_N=-D0 N^-4+o(N^-9/2), since H*<0. This is an actual arbitrary-location sharp law for that path, not merely the pure-power effective result. At h>-H* only (6) and the exact grid law are proved. A sharp oscillatory sampling lower bound for nonequispaced layouts at order N^-9/2 is still needed there. One must not assert equality with (5) in this open regime. The cutoff-tolerance proof for the first leading power cannot simply be invoked at this finer scale.

## 5. Numerical constants and limitations

For b0=1 N/mm, the fixed strip data and the slow stress defined by its exact inverse root, evaluations give approximately
$$
 d_s=3.1179680532733\ {\rm mm/N},\qquad
 F_*=37651695.6950271\ {\rm N/mm}.
$$
A finite sum over the 250 residues (2000 harmonics per residue) gives minimum at r=28, P approximately -1.03248882479009, and H* approximately -836.475589812045 N/mm. The tail bound for P truncated at M is M^-7/2/(7/2); the residue minimum is defined exactly by (4), not by the floating-point ranking. The r=0 choice alone proves H*<0 without any numerical ranking. These decimal estimates are not interval certificates. The inner h scale is a further idealized detuning scale; none of these asymptotics overrides the physical count cap of the hybrid model. Fixed-radius nonoverlapping devices remain incompatible with N->infinity. No FE or physical observation is claimed.
