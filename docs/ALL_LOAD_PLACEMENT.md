# All-load inverse design, invisible ceiling and a constructive transition test

The [target budget guide](TARGET_BUDGET.md) connects this minimax result to the force-space formula in Appendix Q of the review article. The all-clearance question is answered negatively by the later counterexample below. The original terminal ranges remain open.

Continuation of [FINITE_LOAD_PLACEMENT](FINITE_LOAD_PLACEMENT.md), source eacbdc1686e10ce533829acb7416c78818e25374. Same scalar, initially touching, periodic Kirchhoff–Love lap, full nonpenetration cone, fixed uniform prestress, free longitudinal edges and fixed positive connector clearance. No finite modal ansatz, pressure shape, or placement pattern is imposed. The purpose is to remove the design variables analytically, prove what happens at the invisible ceiling, and give a constructive exact closed-limit representation of the first placement transition. **The sign of the actual interior exposure excess along the whole branch has not been resolved; the numerical transition and the universal assertion of two-row optimality are not claimed.**

## 1. A uniform all-design symmetry screen

Use the notation of the preceding supplement: beta=mathfrak b, d=sigma-sigma0, q=2pi/L, Gamma=min(s1,s2)-sigma0>0. Let sigma_U be any rigorous upper bound for the common invisible ceiling below min(s1,s2), for example (F11), and d_U=sigma_U-sigma0. Define P=[epsilon,o-epsilon]. By averaging design measures over x translations and sheet-interchange/transverse reflection, at least one global optimum is of the form
$$
 d\mu=2L\Lambda\,(dx/L)\,d\pi(y),
$$
where pi is a symmetric probability measure on P. This averaging is not a restriction on the competitors in the original lower bound; their feasible set is convex and invariant under the symmetries. Define
$$
 S_{\min}=2\phi((b-o)/2),\qquad
 A_1^2(\sigma)=\frac{b}{(1-\sigma/s_1)D_s\,2(1-\nu)q^2}.
$$
Assume the following checkable uniform screen, stronger than the local onset hypotheses:
$$
 \boxed{ S_{\min}^2>\beta+4d_U A_1^2(\sigma_U). }\tag{A1}
$$
This is not assumed automatically for arbitrary aspect ratios.

The normalized even free trial u0 has G[u0]=L and gap g0=Delta0+F(y)cos(qx). Its maximum phase-square exposure on P is beta/2. Hence every feasible design, symmetric or not (average the trial over x), needs Lambda>=d/beta. In the odd interchange/half-period sector the free carrier, normalized by G=L, has gap Sigma(y)cos(qx), where Sigma(y)=phi(y+b/2-o)+phi(b/2-y)>=S_min by convexity. For any pi, its fundamental row-work norm in the metric 2 int mean_x g^2 d pi is at least S_min. The complementary fundamental work norm is at most 2 A_1 X. Indeed each complex sheet coefficient satisfies the weighted-mean trace bound in (F5), X^2 includes both signs and both sheets, and the triangle and Cauchy–Schwarz inequalities give the factor two in the real row-work norm. Discarding all other nonnegative spring work and minimizing in X gives the odd lower bound
$$
 -d+\frac{\Lambda S_{\min}^2}{1+4\Lambda A_1^2(\sigma)}.
$$
It is positive for Lambda>=d/beta by (A1), for every 0<d<=d_U. The odd zero-carrier complement has strictly positive Q on non-affine fields. Its relative affine tilt may have zero spring work for a design supported only at the midpoint; such a zero-energy tilt has G=0. In that degenerate case it can survive in the original field. The even projection is feasible, and the odd component of any critical field with nonzero G cannot carry any non-affine energy under the strict odd screen. The fixed two distinct extreme rows control the tilt strictly. For the inverse problem below, testing the even sector suffices for full-cone stability even if a pure odd affine tilt is invisible for a midpoint-only design.

In the even sector normalize the nonzero free carrier to u0 by phase and scale. Write
$$
 u=u_0+f+a r,\qquad g=g_0+Cf+a,\qquad
 X_d(f)^2=(B-\sigma G)[f]/L ,
$$
where f is the even stable, affine-free complement and r is unit relative opening. The free negative energy divided by L is exactly -d. The normalized feasible set (f,a):g>=0 on the full overlap is convex. X_d is a Hilbert norm by the free gap; the only even relative affine mode is the constant a. For any positive design mass, its work controls that constant once f is bounded. Minimization at fixed carrier is strictly convex, so the even critical field is unique up to translation and positive normalization. For the two-row design the full critical field has this property by strict odd positivity including the tilt. Thus for every attainable target under (A1), an independent odd critical carrier cannot be the mechanism of two-row placement loss. The exact exposure criterion (F3) applies throughout, not just near onset.

## 2. Elimination of all design variables by convex minimax

Write
$$
 \psi_{f,a}(y)=L^{-1}\int_0^L g(x,y)^2dx,\qquad
 M_R(f,a)=\psi_{f,a}(\epsilon),\quad
 M_P(f,a)=\max_{y\in P}\psi_{f,a}(y).
$$
The even symmetry gives equal extreme row exposure. At fixed carrier and Lambda>0 put
$$
 E_Y(d,\Lambda)=\min_{g\ge0}\{X_d(f)^2+2\Lambda M_Y(f,a)\}-d,
 \quad Y=R,P.
$$
Here M_R is a single row exposure and M_P the supremum over the whole permitted strip. Both objectives are convex; attainment follows by boundedness of f and control of a, uniform trace compactness and weak lower semicontinuity. For the two rows E_R is exactly the normalized even stability test. For arbitrary positive symmetric measures,
$$
 \max_{\pi}\min_{g\ge0}
 [X_d(f)^2+2\Lambda\int\psi_{f,a}\,d\pi]
 =\min_{g\ge0}[X_d(f)^2+2\Lambda M_P(f,a)] . \tag{A2}
$$
The probability space is compact convex in the weak measure topology, the payoff is continuous affine in pi, convex continuous in the field, and the field domain is convex. Sion's minimax theorem applies with the compact probability space. The maximum of the upper-semicontinuous inner minimum is attained. The phase-averaged exposure is symmetric, so restricting pi to symmetric probabilities does not change its pointwise maximum. For Lambda>=d/beta, (A1) guarantees stability of the odd sector for every maximizing pi; for Lambda<d/beta the base trial precludes feasibility. It follows that the exact minimum budgets are
$$
 \boxed{ K_R=2L\Lambda_R,\quad K_\infty^*=2L\Lambda_P,\qquad
 \Lambda_Y(d)=\frac12\sup_{g\ge0,\ M_Y>0}
 \frac{(d-X_d(f)^2)_+}{M_Y(f,a)}. }\tag{A3}
$$
Invisible fields (M_Y=0) must be checked separately; below the common ceiling they have positive target energy. This is an exact elimination of the design variable, not an assumed row ansatz. The denominator for the global problem is the maximum exposure on the entire strip, not the exposure of the rows. The minimum constant opening can be used throughout: for fixed f, a=-min(g0+Cf) on the closed overlap makes g>=0, and any larger a increases both M_Y. No prior contact set is required.

At the global optimum, a saddle pair (f_P,a_P;pi_P) exists at the zero of E_P. Its optimal pi_P is supported on argmax_y psi_{f_P,a_P}(y), because its work must attain the maximum in (A2). Conversely the maximizing design and its minimizing field provide the usual dual witness. A strict budget advantage over R implies that an optimal symmetric design cannot be supported only at the original extreme pair. It does NOT imply a priori that at least three distinct rows are necessary: a different pair, a midpoint design or a more distributed design is possible.

## 3. An exact one-variable budget formula and a Green-matrix closed-limit construction

This section makes (A3) constructive without evaluating a free-boundary contact pressure. Let Y_R={epsilon,o-epsilon}, Y_P=P, and let r0>=0 denote a bound on the normalized longitudinal L2 norm of the gap (not the rigid-opening field r). Define
$$
 V_Y(d,r_0)=\min\{X_d(f)^2:g\ge0,\ 
     \|g(\cdot,y)\|_{L^2(dx/L)}\le r_0\quad(y\in Y)\}.
$$
For a fixed carrier, the gap and the constraints are affine/convex in (f,a). The value is nonnegative, nonincreasing and convex as a function of r0, finite even at zero when an even invisible field with this carrier exists (Section 4). Attainment is by the same coercivity and trace argument. Substitution in (A3), in both directions, gives the exact scalar formula
$$
 \boxed{\Lambda_Y(d)=\frac12\sup_{r_0>0}
         \frac{(d-V_Y(d,r_0))_+}{r_0^2}.}\tag{A4}
$$
For one direction insert the norm of any feasible field; for the other use a minimizer in V_Y, whose actual norm is at most r0. The formula remains valid when the optimum occurs at a different exposure level than a chosen r0.

There is an explicit finite-matrix representation converging monotonically to V_Y. Choose nested dense sets of contact points on the closed overlap, and of y in Y. Use real trigonometric polynomials h with rational coefficients, normalized or restricted to norm <=1 in L2(dx/L), dense in the unit ball. Include h=1 and -1 at at least one row from the first stage. The exact L2 bound is equivalent to all linear inequalities int h g dx/L<=r0. The contact constraints are -g(X)<=0. Enumerate these tests so each is eventually included, with symmetry of the field already enforced. At finite stage n write the tests
$$
 \ell_j(Cf)+c_j a\le b_j(r_0),\quad
 c_j=\ell_j(1),\quad
 b_j(r_0)=b_j^{\rm rhs}(r_0)-\ell_j(g_0).
$$
Here b_j^rhs=0 for contact and r0 for norm tests. If k_j is the Riesz representative of f -> ell_j(Cf) in X_d, the Gram matrix is
$$
 {\sf G}_{ij}(d)=(k_i,k_j)_{X_d}.
$$
It is obtained from the projected strip Green kernel of Appendix C, restricted to the even stable space, with affine-free zero harmonic, both sheets and both signs. In this norm (Q/L) the inverse is L times the inverse of the unnormalized target form. One may equivalently first project the loads onto the stable-even complement, then use the inverse in that space. Point-point entries are convergent Fourier series with an explicit O(M^-2) tail by the uniform scaled trace bound; row polynomial tests have finite longitudinal support. Transverse Green entries follow from the four-by-four transfer exponential, with the free pole removed, and the zero mode from piecewise cubic integration. These are analytical coefficients, not empirical stiffness matrices.

Orthogonal projection onto span{k_j} preserves all finite constraints and reduces the norm. Finite quadratic-program duality (a feasible finite-dimensional convex quadratic on a polyhedron, including possible redundant constraints) thus gives
$$
 \boxed{
 V_{Y,n}(d,r_0)=
 \max_{\lambda\ge0,\ c^T\lambda=0}
 [-2\lambda^T b(r_0)-\lambda^T{\sf G}(d)\lambda].
 }\tag{A5}
$$
The balance c^T lambda=0 is essential: the relative constant is free. The signs follow directly from minimizing ||f||^2+2 lambda^T(ell(Cf)+ca-b). The finite problems are feasible because the invisible field is feasible; their optimal values are attained. For example, an active subset I with positive multipliers obeys
$$
 {\sf G}_{II}\lambda_I+c_I a'=-b_I(r_0),\qquad c_I^T\lambda_I=0,
$$
where a'=-a at the primal-dual solution. Check nonnegative multipliers and the inactive inequalities; use rank-revealing linear elimination and the remaining linear feasibility conditions if a block is singular, rather than assuming every Gram matrix is invertible. The value is piecewise quadratic in r0 over the finitely many active-set regions. Thus at finite n the supremum in (A4) with V replaced by V_n reduces to endpoints and stationary points of ratios of quadratics to r0^2, including the zero and infinite endpoint limits. This is a closed finite-matrix operation; its coefficient series are independently enclosable. It is not a single elementary formula for the infinite contact problem.

**Convergence.** V_{Y,n} increases to V_Y at every r0>=0. For a sequence of nested minimizers, X_d is bounded by a feasible full-space trial; the included constant norm tests bound a. Take a weakly convergent subsequence and use compactness of traces, the dense tests and lower semicontinuity. Its limit is fully feasible, so no energy is lost in the limit. For each d strictly below the ceiling, V_Y(d,0)>d. Eventually V_{Y,n0}(d,0)>d. Weak compactness of the finite-stage problem at r0 down to zero yields right continuity there; hence a fixed neighborhood of zero contributes nothing to the positive-part quotient at all n>=n0. At large r0 the quotient is at most d/r0^2. On the remaining compact interval, monotone convergence to the continuous convex value function V_Y(d,r0) for r0>0 is uniform (Dini), or follows directly by compactness. Consequently
$$
 \Lambda_{Y,n}^{\rm up}(d)=\tfrac12\sup_{r_0>0}
      \frac{(d-V_{Y,n}(d,r_0))_+}{r_0^2}
 \ \downarrow\ \Lambda_Y(d).
 \tag{A6}
$$
Early upper endpoints may be infinite; finite ones are eventually guaranteed. No explicit finite-stage convergence rate is asserted.

For a lower sequence, enumerate even trigonometric/transverse polynomial trials, project their stable part and normalize their carrier to u0, and repair by the constant -min(g0+Cf). These trials are dense in the fixed-carrier feasible space by H2 approximation, finite-dimensional projection, and uniform trace convergence. Evaluating the quotient in (A3) gives increasing lower bounds converging to Lambda_Y. Extremizing the exact analytic finite-trial traces on a compact set can be done to arbitrary certified tolerance (the analytic free mode is included); alternatively use the rational polynomial LP of Section 6 for lower bounds without a free-mode normalization. Thus (A5)–(A6) provide a two-sided convergent closed-limit representation. No active-set solution at a particular load is assumed. These constructions have been derived here; the full growing Gram-matrix sequences have not been executed.

## 4. Exact common ceiling equation and infinite-budget theorem

Retain the clamped-strip hypothesis of (F10), and (A1). Let d_inv be the common invisible ceiling increment. The ceiling minimizer exists, is even for the two-row problem (the distinct rows eliminate the relative affine tilt, the odd carrier has positive target form by (A1), and the even projection preserves feasibility), and has a nonzero free carrier by the gap Gamma. Normalize it to u0, writing u_I=u0+f_I+a_I r, g_I=0 on P. The same construction applies to the fully strip-invisible ceiling by (F10). With V_Y at zero gap norm, the ceiling is characterized by the scalar root
$$
 \boxed{V_R(d_{\rm inv},0)=V_P(d_{\rm inv},0)=d_{\rm inv}.}\tag{A7}
$$
For d<d_inv, V_Y(d,0)>d; above it V_Y(d,0)<d as long as the stable gap persists. In fact V_Y(d,0) is nonincreasing in d (Q_d=Q_0-dG); the difference V_Y(d,0)-d is strictly decreasing. Continuity on the open stable interval follows from its being the finite concave infimum of affine functions in d. At d=0 the invisible energy is strictly positive since the carrier alone cannot have zero row gap, by compactness. At the explicit upper trial increment d_U it is <=d_U. Thus the unique root and the two-sided matrix construction determine the ceiling without using finite stiffness extrapolation. The exact root has not been numerically enclosed to arbitrary precision in this continuation.

There is a new all-design obstruction at the ceiling itself. For sigma=sigma_inv-delta, d=d_inv-delta, and every s>=0 the field u_I+s u0 is feasible by cone addition. Since g_I vanishes on the entire permitted strip, it contributes no connector work or connector cross work for any measure. Orthogonality of the free carrier to its stable complement gives
$$
 Q_\sigma[u_I]=\delta G[u_I],\qquad Q_\sigma(u_I,u_0)=-dL,\qquad
 Q_\sigma[u_0]=-dL .
$$
Test this field at every translated phase and average over phase; the spring work of u0 is at most K beta/2. Feasibility at budget K implies
$$
 \delta G[u_I]-2sdL+s^2(K\beta/2-dL)\ge0
 \quad\forall s\ge0.
$$
At delta=0 the negative linear term makes every finite budget impossible. At delta>0 and d>0 the quadratic minimum gives
$$
 \boxed{K_\infty^*(d)\ \ge\ \frac{2L}{\beta}
       \left(d+\frac{d^2L}{(d_{\rm inv}-d)G[u_I]}\right).}\tag{A8}
$$
This is a lower bound for *every* placement, not just uniform rows. Since H0[f_I]=d_inv(L+G[f_I])>=Gamma G[f_I],
$$
 G[u_I]/L\le(1-d_{\rm inv}/\Gamma)^{-1},\qquad
 K_\infty^*(d)\ge\frac{2L}{\beta}
 \left[d+\frac{d^2(1-d_{\rm inv}/\Gamma)}{d_{\rm inv}-d}\right].
 \tag{A9}
$$
In particular the two-row and global budgets diverge at least inversely with distance from the ceiling. The result does not give a matching upper divergence order or the ratio K_R/K_P. A derivative of the limiting eigenvalue is not used. The ceiling is a supremum of attainable stresses, never attained by a finite stiffness under these hypotheses.

A useful new lower bound on the ceiling follows without computing V: a zero-row feasible field must obey X_d>=beta/sqrt(Jbar_d) by the cross-work inequality in (F4). At the ceiling X_d^2=d_inv. Rearranging yields
$$
 \boxed{d_{\rm inv}\ge
  d_{\rm lo}:=\frac{\beta^2}{J_{\rm up}+\beta^2/\Gamma}.}\tag{A10}
$$
This and the trial upper bound are distinct from d_end, the first loss of two-row optimality.

## 5. The first transition as an exact closed-limit root test

For every attainable d define the nonnegative budget advantage
$$
 {\cal A}(d)=K_R(d)-K_\infty^*(d)=2L(\Lambda_R(d)-\Lambda_P(d)).
$$
Both budgets are convex in d: the constraint B-(sigma0+d)G+S_mu>=0 for every feasible field is jointly affine in d and the stiffness measure; the epigraph of the minimum budget is convex. Both values are finite for 0<d<d_inv and hence continuous there. A positive advantage is therefore an open event. Under (A1), by (F3) it is also exactly the event that the unique two-row critical exposure exceeds its row value at some interior y. The first endpoint is
$$
 d_{\rm end}=\inf(\{d\in(0,d_{\rm inv}):{\cal A}(d)>0\}\cup\{d_{\rm inv}\}).
$$
Using (A5)–(A6) and the lower trials gives a constructive strict sign test:
$$
 \Lambda_{R,n}^{\rm lo}(d)>\Lambda_{P,n}^{\rm up}(d)
 \quad\Longrightarrow\quad {\cal A}(d)>0.
 \tag{A11}
$$
Conversely every strictly positive advantage is eventually detected at a finite stage by convergence. Attainability itself is detected for any d<d_inv by V_{R,n}(d,0)>d; the strict screen and root characterize that event. Therefore the exact general closed-limit representation on the screened class is
$$
 \boxed{
 d_{\rm end}=\inf\left(
 \left\{r\in\mathbb Q_{>0}:\ \exists n,\
 V_{R,n}(r,0)>r,\ 
 \Lambda_{R,n}^{\rm lo}(r)>\Lambda_{P,n}^{\rm up}(r)\right\}
 \cup\{d_{\rm inv}\}\right),}
 \tag{A12}
$$
where restrict r<=d_U and the positive stable-gap interval. Rational r means rational in a fixed stress unit. Independent indices for the two sequences can be replaced by their maximum. Openness proves no true first loss is missed by rational loads; if the set is empty there is no loss before the ceiling. This is an exact characterization by explicit convergent finite-matrix problems, not an evaluated value or a finite certificate that the set is empty. In particular a finite run with no detected positive advantage cannot prove all-load optimality.

## 6. General closed-limit representation without the odd screen

The all-design screen is sufficient, not part of the original mechanical assumptions. For geometries where it fails, an exact representation using only finite polynomial optimization remains available and handles all critical modes. Enumerate pairs of rational trigonometric polynomials with rational polynomial transverse coefficients on dimensionless plate coordinates, dense in periodic H2. Repair each pair by constant relative opening to enforce nonpenetration on the whole overlap. As in manuscript (16), the repair is a real polynomial minimization on the unit circle times the closed transverse interval; the energy integrals use polynomial antiderivatives and Fourier orthogonality. All constants can be treated in their ordered input coefficient field (or enclosures). Let u_j be those trials, b_j(d)=(sigma0+d)G[u_j]-B[u_j], and
$$
 \psi_j(y)=\frac1{2L}\int_0^L[g_j(x,y)^2+g_j(x,o-y)^2]dx .
$$
Here psi_j is a nonnegative polynomial in y, using fixed units. With arbitrary continuous symmetric designs, the finite-trial relaxation has the exact positive-measure LP dual
$$
 \boxed{K_{P,n}^{\rm lo}(d)=
  \max_{\lambda_j\ge0}\left\{
       \sum_{j=1}^n\lambda_j b_j(d):
       \sum_{j=1}^n\lambda_j\psi_j(y)\le1\ \forall y\in P
  \right\}.}\tag{A13}
$$
For the two rows replace the polynomial inequality on P by its value at epsilon; equivalently take the maximum of positive b_j/psi_j(epsilon). Below the common ceiling the finite primal is feasible. Discard nonpositive b_j since their constraints are redundant; every remaining row exposure is strictly positive by row feasibility, and scaling a row design gives strict feasibility of these finite constraints. The cone of attainable finite moments plus mass is closed (compact base at unit mass), so ordinary finite-dimensional convex separation gives equality of primal and dual. The polynomial nonnegativity constraint can be eliminated by real quantifier elimination, or checked by its extrema including endpoints. A finite primal has an attaining measure with at most n+1 sites before transverse symmetrization by Caratheodory applied to the vector of n moments and unit mass.

Both increasing lower sequences converge to their true budgets: they are bounded by a feasible budget, the finite optimal measures have uniformly bounded mass on the compact strip, and a weak limit of a subsequence satisfies every enumerated constraint. Density in the original energy space, including the affine repair, extends all inequalities to the full cone. The limit must therefore be an original optimum. Thus, without (A1),
$$
 {\cal A}(d)=\lim_{n\to\infty}
    (K_{R,n}^{\rm lo}(d)-K_{P,n}^{\rm lo}(d)),\qquad
 d_{\rm end}=\inf(\{r\in\mathbb Q\cap(0,d_{\rm inv}):
       {\cal A}(r)>0\}\cup\{d_{\rm inv}\}). \tag{A14}
$$
The difference of two lower endpoints is NOT itself a lower or upper bound on the budget advantage. The representation is an exact closed limit, not the two-sided finite-stage test of (A11); the latter requires the all-design screen or a separate full-carrier certificate. For multiple independent critical carriers the exact mixture criterion (F1) still governs actual placement loss.

## 7. Directed checks and the scope of the conclusion

[all_range_screen.py](../verification/analytical_validation/all_range_screen.py) uses the previously executed interval free-mode and compatible Rayleigh functions in finite_load_bounds.py at 65 digits and the previous upward-rounded J values. Run from verification/analytical_validation with assertions on:
~~~sh
python -B all_range_screen.py
~~~
[Raw results](../verification/analytical_validation/all_range_screen_results.txt):
| (o,epsilon) mm | lower all-design odd margin (A1) | lower ceiling increment (A10), MPa | upper ceiling increment (F11), MPa |
|---|---:|---:|---:|
|20,5|454.6595815420937677|0.0006771550846428|0.0356491789100708|
|40,10|447.2130834950608408|0.0018822801897909|0.0443275868914473|

The exact inequalities (A9)–(A10) also imply liminf_{d up to d_inv} (d_inv-d) K_infty^*(d) >= 0.0188853341625046 and 0.0518862126370533 MPa N/mm, respectively, using the lower and upper ceiling bounds conservatively. These numbers are not the exact divergence coefficient. The executed checks establish absence of a competing odd non-affine critical carrier on the full attainable interval for the two-row design and sufficiency of even testing for every symmetric feasible-budget design in both reference geometries. No J recalculation, full branch continuation, FE or experiment was performed.

The local plate equation alone does not establish the required exposure maximum principle. For example on the central strip a positive zero-harmonic parabola g=a+c(y-epsilon)(o-epsilon-y), a,c>0, solves g''''=0 with no contact pressure there and has greater exposure in the interior than at either row. It is a local solution for prescribed value and slope traces, NOT a counterexample satisfying the coupled full-plate equilibrium. It demonstrates why the unknown transmitted slopes and outer/contact coupling cannot simply be discarded to prove all-load optimality. Nor does the common ceiling imply equal budgets below it.

The new results separate the exact full-interval symmetry, design-variable elimination, ceiling divergence, and a constructive general closed-limit transition criterion. They do **not** decide whether the reference design has an interior transition or remains optimal all the way to its ceiling, and do not prove a universal yes/no answer across all geometries. A resolved sign theorem or an executed strictly positive witness (A11), or an all-load exposure certificate, is still required. The only executed new numerical work is the directed screen and scalar bounds above. No old regression suite or previous contact certificates were rerun.

## Subsequent resolution of the universal question

[EDGE_CLEARANCE_TRANSITION.md](EDGE_CLEARANCE_TRANSITION.md) supplies a full coupled-plate counterexample to universal all-load extreme-pair optimality. The nonzero compatible moment, nonnegative global trial, and explicit strictly feasible trimmed area competitor prove actual strict loss for sufficiently small positive clearance. This is not the preceding local parabola. A general long-wave class satisfies the hypotheses; the explicit certificate in the original dimensional sheets concerns an exceedingly small positive clearance, not the 5/10 mm cases. No exact d_end at a prescribed clearance or minimum support cardinality is established.

## Fixed-clearance continuation

[Fixed-clearance ceiling](FIXED_CLEARANCE_CEILING.md) strengthens the earlier inverse lower bound to an equivalent for both continuous designs, without the odd screen. It gives an independent proof of strict separation of the rigid and compatible ceilings and explains the role of the one-sided shape derivative. [Discrete ceiling limit](FIXED_CLEARANCE_COUNT.md) treats point counts approaching this ceiling.

## Subsequent support theorem

[Fixed-target count law](ALL_TARGET_DISCRETENESS.md) proves uniqueness of the full continuous measure and gives U12–U14 without the odd screen. [Contact trace and support](CONTACT_TRACE_REGULARITY.md) excludes singular continuous stiffness and bounds the sum of square roots of atomic masses. The earlier scalar minimax reduction remains useful under A1. The newer proof does not evaluate the first transition for the original two finite clearances.

## 8. Strict curvature of the exact price and a single-field inverse parameter

Here $\sigma$ denotes total stress, $d_c=I(e)$ the common ceiling, $G[u]=1$ unless a carrier normalization is specified, and $K(\sigma)$ the optimum for either $Y=P$ or $Y=R$. Write $M$ for the maximum of a supporting mixture on $Y$. The following strengthened supporting inequality does **not** need A1. On the entire strict interval there is $c>0$, depending on the fixed geometry, such that at any two targets
$$
 \boxed{ M(K(\sigma')-K(\sigma))
 \ge \sigma'-\sigma+c(\sigma'-\sigma)^2 . }\tag{A28}
$$

**Proof.** Let $V_C$ consist of all variations continuous across the full overlap in the sense $Cv=0$ there, with common gauges removed. It is a linear space of two-sided variations at every admissible field. On this space $B$ is coercive by the affine kernel test. For a critical field $u$ at the old design,
$(B-\sigma G)(u,v)=0$ on $V_C$ by both signs of stationarity. Test the new feasible design at $u+t v$. The cross term is $-2t(\sigma'-\sigma)G(u,v)$ and the quadratic coefficient is at most $B[v]$. Optimizing the scalar gives a lower bound $(\sigma'-\sigma)^2\|G(u,\cdot)\|_{(V_C,B)^*}^2$ for the new form on $u$.

This dual norm is bounded away from zero for **all** fields with $G=1$ and $B\le I(e)$. Otherwise remove sheetwise affine parts for this compactness argument only, retaining $G,B$ and the functional unchanged. The weak limit has $G=1$, $B\le I(e)$ and annihilates $V_C$. Separate tests on the two nonoverlap wings imply $u_{i,x}=0$ there, by periodicity. Common tests in the overlap give $u_{1,x}+u_{2,x}=0$ there. For each nonzero longitudinal Fourier coefficient the two transverse functions therefore have opposite values on the overlap, and both vanish with their first derivatives at its endpoints by continuation from the respective wings. Integration of the determinant on this clamped strip gives $B\ge D_s q^2 G/t>I(e)G$ by FZ §2, a contradiction. This argument uses both nonempty wings. Averaging the optimized bound over the supporting mixture and using its inequality at the new sites proves A28. No common eigenvector of two different systems was assumed.

In particular $K$ is strictly increasing and locally strongly convex, even if the active support changes. Indeed $M$ is uniformly bounded above on compact strict intervals by cone coercivity and positive mass. Adding A28 in both directions proves strict decrease of every supporting $M$ as stress increases. A28 also gives a quadratic error certificate for inversion by a supporting tangent. It applies to the original two benchmarks.

### 8.1. Smooth price through arbitrary support changes under A1

Under the strict screen A1, both $K_P$ and $K_R$ are locally $C^{1,1}$ jointly in clearance and stress at strict targets. In particular the stress derivative is $1/M$ and $M$ is unique. The argument below does not require differentiating a contact boundary. For a varying clearance use a neighborhood in which the strict A1 screen holds, as is possible at strict certified margins by continuity of its trial bounds.

By §1 every critical field is the unique even field up to translation and normalization, plus possibly an odd zero-work tilt invisible at the midpoint. In a supporting mixture the tilt can be removed: average over the interchange with half-period shift and translations, so its squared contribution is a nonnegative multiple of $(y-o/2)^2$ and the cross term cancels. If present it is invisible on the entire support and changes neither $G$ nor installed work. Thus the even field alone has the supporting property with the same $M$ after $G=1$ normalization. This proves uniqueness of $M$, including for a midpoint-only optimizer. Both A1 benchmarks therefore have a single normalized even exposure for this purpose.

For details of regularity choose a base clearance and use a smooth increasing transverse diffeomorphism mapping its permitted interval to the nearby one, equal to identity near the physical edges and off the overlap. It can be identity plus the clearance change times a fixed smooth function odd about the midpoint and taking values $+1,-1$ at the old cuts. Transport both sheets by the same map. This preserves the contact cone, even symmetry and the common phase. Use fixed gauge representatives in the base space (physical common affine gauges may change under pullback). In detail one may first keep the unreduced fields, then select a fixed closed complementary subspace to the base common affines. The pulled-back common gauges remain transverse to that subspace for small changes by invertibility of the two-dimensional projection. Choose the complement invariant under translations and signed reflection. Common affine subtraction changes neither gap nor forms.

Fix the even fundamental carrier pair at the base geometry by two real linear constraints prescribing its cosine and sine coefficients as in §1. These functionals annihilate longitudinal means. A nearby critical field can be normalized on this same affine slice by translation and positive scaling: the fundamental projection is nonzero at the base and stays bounded away from zero by the compactness in U14 and the free gap. In the fixed slice put
$$
 T(u)=\max_{y\in Y_{\rm base}}\langle (Cu)^2\rangle_x,\qquad
 F_\theta(u)=Q_\theta[u]/K_\theta+T(u),
 \qquad\theta=(e,\sigma).
$$
Here $Q_\theta$ is the pulled-back full form. The allowed slice and $T$ are fixed. $Q_\theta$ is locally smooth in operator norm by the chain rule and change of variables using up to second derivatives of the map. $K_\theta$ is locally Lipschitz by U14 and the uniform bounds there, or by testing transported fields in both directions as in U14 (also for two fixed cut labels). Each $F_\theta$ has minimum zero by feasibility and the even supporting field just identified.

There is uniform strong convexity on this slice. In a difference of two fields the base carrier is absent. The base free form controls the squared norm off relative affines by the stable gap. In the even space the remaining relative affine direction is constant opening. For every fixed allowed level, adding its mean squared gap to $Q_\theta/K_\theta$ controls this constant uniformly by the trace bound on the remaining field. The bound persists by operator continuity and compactness of the levels. The maximum of quadratics with a common positive convexity modulus has that same modulus. Thus for minimizers $u_1,u_2$ the two strong growth bounds, added with the fixed $T$ canceled, give
$$
 c_0\|u_1-u_2\|_{H^2}^2
 \le (Q_1/K_1-Q_2/K_2)[u_2]-(Q_1/K_1-Q_2/K_2)[u_1]
 \le C|\theta_1-\theta_2|\|u_1-u_2\|_{H^2}.
$$
This proves local Lipschitz dependence in the transported coordinates. The same holds after normalization by the transported $G$. The minimum-zero identities, tested at each other's minimizers, squeeze the differential to
$$
 \boxed{ K'_\theta[\dot\theta]=-\dot Q_\theta[u_\theta]/T(u_\theta),
 \qquad K_\sigma=1/M \quad(G_\theta[u_\theta]=1). }\tag{A29}
$$
Here $\dot Q$ differentiates the transported quadratic form at a fixed test. The envelope follows directly by subtracting $Q_\theta+K_\theta T$ at the two minimizers, using local Lipschitz continuity and $T>0$. The right side is locally Lipschitz. This gives the claimed regularity including at support changes. It does not imply a continuous second derivative.

### 8.2. Exact one-field representation and endpoint exponent

Use [G30–G31](GENERAL_SPECTRAL_CONTROL.md) for the same dictionary. For $0<r<M_{\rm free}:=\lim_{\sigma\downarrow\sigma_0}M(\sigma)$ under A1 there is a unique $\sigma$ with $M(\sigma)=r$. Indeed A28–A29 give strict decrease and continuity, and divergence of the price at the finite ceiling forces $M\to0$. At this value
$$
 \boxed{D_Y(r)=d_c-\sigma+K_Y(\sigma)r
 =d_c-\min_{\substack{u\in H,\ G[u]=1\\
 \max_{y\in Y}\langle g_u^2\rangle_x\le r}} B[u].}\tag{A30}
$$
Any single field in this minimum tests the longitudinally uniform optimal design, giving $B\ge\sigma-Kr$. The normalized even critical field gives equality. For G30 with pointwise observations its translated orbit can be replaced by finite uniform phase averages converging uniformly by continuity. A tiny excess over $r$ can be removed by mixing with a rigid test of zero exposure. Thus finite lists give the same supremal value. Conversely every list obeys the same bound by testing the design. The scalar inverse parameter is strictly ordered even when the maximizing **locations** are not. For $r$ strictly inside this interval $D_Y'(r)=K_Y(\sigma(r))$ by the unique supporting price, or by squeezing with the two nearby supporting lines. This derivative also follows without assuming differentiability of the inverse map.

In particular for both geometries and both allowed sets, FZ2 and G31 give
$$
 \boxed{ D_Y(r)\sim\frac43
 \left(\frac{9LD_r S(e)^3}{2}\right)^{1/4} r^{1/4}. }\tag{A31}
$$
This is an equivalent small-observation law for **stress loss** at prescribed squared gap, in the normalization $G=1$. The list version follows without A1. It fixes the leading coefficient but cannot distinguish the two support classes at the next order. In particular it cannot by itself decide the all-load transition or C17.

## Effective finite-stage continuation

[F19–F21](FINITE_LOAD_PLACEMENT.md) directly average the stable slope inverse and combine the two independent opening bounds, enlarging the certified reference strict row intervals to d<=0.019720 and 0.014020 MPa. For a fixed strict target on the symmetric screened row branch F20–F21 give an explicit continuum error of finite contact-point Green relaxations and their budget root, including a full-gap constant repair. The growing branch computation has not been executed. A strict excess or strict dominance with inward cut slopes can be decided by refinement; an exact tie need not terminate. The actual first transition is still unresolved.


F22 in [FINITE_LOAD_PLACEMENT](FINITE_LOAD_PLACEMENT.md) improves the above strict reference intervals to 0.019770 and 0.014090 MPa by the nonnegative-gap amplitude bound, restricted exact joint maximization and directed interval certificate. The actual first transition and C17 above these intervals still remain open.
