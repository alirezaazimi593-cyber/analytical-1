# Finite-load continuation and exact loss-of-optimality criterion for two-row placement

## Small positive loads and the exceptional five-identical problem

See [Appendices L to P and the reproduction guide](SIX_OFFSET.md) for the new persistence results. Appendix N strengthens Section 24 by excluding every one- and two-level layout at five identical strengths. It uses the same three-level witness without assuming its global optimality. F46 for selectable strengths is a different optimization problem.

## Extension of the fixed-count theory

The [count transition guide](COUNT_TRANSITIONS.md) links to Theorems 4 to 7 in the review manuscript. They extend F29 and F37 to a sufficient region for the two thresholds, resolve the order and variational coefficient of the excess at fixed counts from six, and classify odd equal-strength slopes from seven in both references. Five identical springs in Section 24 remain separate. The two-parameter proof uses full unilateral contact throughout.

**Correction to the fixed-count analysis.** Sections 17.1–17.3 below supersede the former endpoint-only F25 and the equalities formerly labelled F27, including summaries in earlier manuscripts. F28 has a replacement full-contact proof. Section 17.5 settles the limiting locations for one and two sites. Section 19.1 verifies the admissibility of the specific tests used in §§19–22. Section 25 gives finite-target enclosures. The main large-count theorem in the [journal article](../manuscripts/paper-1-review/article.md) uses the full cone independently.

Source model: [scalar overlapping-plate manuscript at 95613f0](https://github.com/alirezaazimi593-cyber/analytical-1/blob/95613f0c97a99028d6182d2e20e58ed825c7685e/manuscripts/optimal-connector-placement.md). Retain its full unilateral cone, identical periodic Kirchhoff–Love plates, positive fixed clearance, fixed uniform prestress and scalar point-opening springs. No new kinematic or contact constraint is imposed. This continuation answers three different questions: when are the two extreme continuous rows globally optimal, when is their contact-free neighborhood guaranteed for the sharp discrete law, and when is any design incapable of attaining the target? The three thresholds need not coincide.

## 1. Finite-load exact optimality: a dual exposure criterion

Write Q=B-sigma G, sigma=sigma0+d, P=[epsilon,o-epsilon], and let K_R(d)=2L Lambda_R(d) be the minimum budget of the two uniform extreme rows at the target. Below their invisible ceiling (Section 6), the minimum is finite, positive, and attained, and the critical stress equals the target. With the common affine gauge removed, B+Lambda T is coercive because the two distinct row traces control the relative affine coordinates. At G=1 the set U of critical fields of this design is nonempty and compact in the energy norm: a minimizing sequence has bounded B+Lambda T, weakly convergent subsequences, strongly convergent G and row traces, and convergence of B then implies strong convergence modulo the gauges. The cone is closed.

Averaging a feasible stiffness measure over translations and transverse reflection/sheet exchange cannot spoil stability, because every transformed design obeys all the same linear inequalities. Thus for continuous optimality one may restrict to uniform longitudinal density described by a symmetric transverse probability measure pi on P times its total budget K. For each u in U define its reflected, phase-averaged exposure
$$
 \psi_u(y)=\frac{1}{2L}\int_0^L[g_u(x,y)^2+g_u(x,o-y)^2]dx,\qquad
 f_u(y)=\psi_u(y)-\psi_u(\epsilon).
$$
Every f_u vanishes at both extreme rows. Define the exact nonnegative obstruction
$$
 {\cal D}(d)=\max_{\pi\in{\cal P}(P)}\min_{u\in U}\int_P f_u\,d\pi
 =\min_{\lambda\in{\cal P}(U)}\max_{y\in P}\int_U f_u(y)\,d\lambda(u).
 \tag{F1}
$$
The probability measures here need not have densities; symmetrization of pi does not change its integral. Equality follows from compact convex minimax applied to pi and the probability mixtures of critical fields; the payoff is continuous and affine in both. All extrema are attained. This is an exact characterization, not a finite-dimensional closed-form evaluation of the critical fields.

**Theorem.** For targets strictly below the invisible ceiling, K_R(d)=K_infty^*(d) if and only if D(d)=0.

Proof of sufficiency: if D=0, there is a probability mixture of critical exposures with averaged psi no greater anywhere than its common row value psi_*. Every critical field has positive row work below the invisible ceiling, hence psi_*>0. Test all phase-translated and reflected critical fields against any feasible measure, then average with this mixture. Their continuous row work is K_R psi_*. Thus K psi_* >= K_R psi_*, proving K>=K_R. This lower bound is for arbitrary positive measures, not merely two or three rows.

Proof of necessity: for a fixed-mass alternative design, form the convex combination mu_s=(1-s)mu_R+s mu_pi. The first buckling stress F(mu)=inf_{G=1,u in cone}(B+S_mu) is concave. Its right derivative at s=0 is
$$
 F'(0+)=K_R\min_{u\in U}\int f_u\,d\pi .
 \tag{F2}
$$
The upper derivative follows by critical trials at s=0. For the lower derivative use minimizers at s>0; for s<=1/2 the retained row budget provides uniform coercivity. Compactness and continuity of the traces imply that their limits are critical at s=0, proving the lower derivative. If D>0, a maximizing pi gives strict improvement at the same total budget. A sufficiently small common scaling down then preserves the target by continuity of F at a positive row component. Thus a strictly cheaper feasible design exists. This does not assume differentiability with respect to a moving active contact set.

For the even, single-carrier regime of Section 2, the critical field is unique up to translations and positive normalization. Fix its carrier phase and G[u0]=L as below. For fixed carrier the full quadratic is strictly convex on the stable plus relative-affine complement, so the constrained minimizer is unique; reflection in x implies that its Fourier coefficients are real. All even critical fields normalize to this orbit, as the carrier has only cosine and sine amplitudes. The single psi=mean_x g^2 is symmetric in y and the criterion simplifies to
$$
 {\cal D}(d)=0\ \Longleftrightarrow\ \psi(y)\le\psi(\epsilon)\quad\forall y\in P.
 \tag{F3}
$$
In (F1) the scaling is G=1; replacing it by the common carrier normalization in (F3) does not change the sign or zero test. If an interior y has greater exposure, moving a small fraction of the row budget to a uniform row at y and its reflected partner strictly increases the first stress and allows a smaller budget. This is the actual placement-loss mechanism. No conclusion of failure follows merely from the vanishing of a sufficient odd-sector or row-gap estimate.

## 2. A closed finite-load budget bound and improved complementary energy estimate

Let s_1 be a lower bound on the second transverse level at m=1, and s_2 a lower bound on all |m|>=2 levels:
$$
 s_1=\frac{D_s}{t}[(1-\nu^2)q^2+2(1-\nu)(\pi/b)^2],\qquad
 s_2=\frac{D_s}{t}(1-\nu^2)(2q)^2,\quad
 \Gamma=\min(s_1,s_2)-\sigma_0>0.
$$
Require d<Gamma and the original isolation and onset inequalities (5). Use the original G[u0]=L and even gap g0=Delta0+F(y)cos(qx), F(y)=phi(y+b/2-o)-phi(b/2-y). Let H_d=H_0-dG on the stable even complement, and z(f)=T(u0,f-r Cf(P_-)) exactly as in manuscript §8.2. Then
$$
 H_d\succeq(1-d/\Gamma)H_0,\quad
 J_d=z(H_d^{-1}z)/L\le \overline J_d:=J_{\rm up}/(1-d/\Gamma)
$$
for any certified upper bound J_up>=J. Here r is the unit relative opening and P_-=(0,0). This is a finite-load operator inequality, not use of a truncated onset expansion.

In the even sector with nonzero carrier, normalize and translate the carrier to that of u0; every feasible field is u=u0+f+a r with f stable and a the change in relative affine constant. Contact at P_- gives a>=-Cf(P_-). Since T(u0,r)=2L Delta0>0,
$$
 T(u0,u-u0)/L\ge z(f)/L\ge-\sqrt{\overline J_d}\,X,\qquad
 X^2=H_d[f]/L.
$$
With beta=mathfrak b=T[u0]/L, row Cauchy–Schwarz now gives
$$
 T[u]/L\ge(\beta-\sqrt{\overline J_d}X)_+^2/\beta .
$$
Minimizing the one-variable lower energy bound over X>=0 gives
$$
 (Q[u]+\Lambda T[u])/L\ge-d+
 \frac{\Lambda\beta}{1+\Lambda\overline J_d/\beta}.
 \tag{F4}
$$
The zero-carrier case is nonnegative directly by complementary coercivity. The free feasible u0 gives the opposite budget bound Lambda_R>=d/beta.

For the odd sector no contact restriction is needed. Put alpha=1-sigma/s_1>0, c_1=2(1-nu) and A_1^2=b/[alpha D_s c_1 q^2]. On the fundamental stable complement each sheet coefficient W is orthogonal to the positive phi in G, hence has zero phi-weighted mean. Integrating W(y)-W(s) against that positive normalized weight yields |W(y)|<=sqrt(b)||W'||_2, so |W(y)|<=A_1 sqrt(Q_1[W]); Q_1>=alpha B_1 on this complement. For a normalized odd carrier the two rows have fundamental squared work Sigma_epsilon^2. The complementary fundamental row norm in the T/L metric is at most 2 A_1 X, where X^2 is the full complementary energy divided by L (two sheets, two frequency signs). Dropping other nonnegative spring work gives the odd-sector lower bound -d+Lambda Sigma_epsilon^2/(1+4Lambda A_1^2). The relative affine tilt contributes only to the zero harmonic and is controlled by the distinct rows; zero-carrier fields have positive energy unless they are removed gauges. The lower bound is increasing in Lambda. Thus the odd sector is strictly positive at every Lambda>=d/beta if
$$
 \Sigma_\epsilon^2>\beta+4d A_1^2.
 \tag{F5}
$$
The involution splits both quadratic forms orthogonally and preserves the cone; the even projection of a feasible full field is feasible. Combining (F4)–(F5) proves finite feasibility and the closed bounds
$$
 \boxed{\ \frac{d}{\beta}\le \Lambda_R(d)\le
 \overline\Lambda(d):=\frac{d\beta}{\beta^2-d\overline J_d}\ },
 \tag{F6}
$$
whenever the denominator is positive and (F5) holds. A full critical field at Lambda_R must have zero odd part. It cannot have zero even carrier by complement coercivity. This proves the assumptions used in the single-exposure version (F3).

There is a stronger estimate than the naive comparison of energies with u0. At the even normalized minimizer, the segment toward u0 is feasible (cone convexity) and preserves the carrier. Its variational inequality yields
$$
 H_d[f]+\Lambda_R\{T(u0,u-u0)+T[u-u0]\}\le0.
$$
Using the contact bound on the cross work and dropping the nonnegative last term proves
$$
 \boxed{\ X\le\Lambda_R\sqrt{\overline J_d}
       \le \overline X(d):=\overline\Lambda(d)\sqrt{\overline J_d}\ }.
 \tag{F7}
$$
The factor is one, not two. No assumed shape of the true pressure patch, point-contact approximation, or numerical critical field enters this estimate.

## 3. Uniform exposure bound on the full permitted strip

For simplicity use 2qb>=1, as in the two executed geometries, and require c_0(2)>0 below. Let w=o-2epsilon. For a single sheet coefficient W at m>=2 and k=mq, the quadratic form obeys
$$
 Q_m[W]\ge D_s\int [(1-\nu)|W''|^2+c_1 k^2|W'|^2+c_0(m) k^4|W|^2]dy,
 \quad c_0(m)=1-\nu-\sigma t/(D_s k^2).
$$
For a point in an interval of length ell, the elementary mean-plus-derivative identity bounds its evaluation by the weighted Cauchy–Schwarz constant 1/ell for the value term and ell/3 for the squared derivative kernel; explicitly the kernel norm squared is ((y-a)^3+(a+ell-y)^3)/(3ell^2)<=ell/3. Use ell=1/k for m>=2 and the entire interval b for the fundamental stable derivative. Define
$$
 A_m^2=\frac{1/c_0(m)+1/(3c_1)}{D_s k^3},\quad
 B_m^2=\frac{1/c_1+1/[3(1-\nu)]}{D_s k}\quad(m\ge2),\qquad
 B_1^2=\frac{1}{b\alpha D_s c_1 q^2}+\frac{b}{3\alpha D_s(1-\nu)}.
$$
Then |W|<=A_m sqrt(Q_m), |W'|<=B_m sqrt(Q_m); the latter also holds at m=1 on the complement. A_m and B_m are nonincreasing for m>=2. The m=1 derivative uses Q_1>=alpha B_1[W] where B_1[W] denotes the elastic form, distinguished from the trace constant B_1 above.

Write the even stable correction using first-sheet centered Fourier coefficients W_m and the reflected other sheet. Its gap coefficients are W_m(y+b/2-o)+(-1)^m W_m(b/2-y). The exact energy factors are
$$
 X^2=X_0^2+X_1^2+X_h^2,\quad
 X_0^2=2Q_0[W_0],\quad X_1^2=4Q_1[W_1],\quad X_h^2=4\sum_{m\ge2}Q_m[W_m].
$$
All per-harmonic forms integrate transversely; X^2 is the full work divided by L. The relative affine constant belongs to neither X nor the derivatives. At m=0 the derivative of the gap is a difference of slopes, so
$$
 |\bar g'|\le C_0 X_0,\qquad C_0=\sqrt{o/(2D_s)}.
$$
At m=1 the correction v_1 is a difference of the two reflected values; on P the separation is at most w. Hence |v_1|<=w B_1 X_1/2 and |v_1'|<=B_1 X_1. At higher m the coefficient v_m and its derivative are bounded by 2A_m sqrt(Q_m), 2B_m sqrt(Q_m), respectively. These are full-width energy bounds, not edge-only kinematics. The mean row openings are equal by symmetry; Lambda_R T/L<=d at criticality, so on P
$$
 0\le \bar g(y)\le \sqrt{\beta/2}+o C_0 X_0.
$$
The free F is odd about the overlap center, with F' positive, even about that center, and increasing with distance from it by the cosh formula. Thus F_min=2phi'((b-o)/2) and F_max=phi'(b/2-epsilon)+phi'(b/2-o+epsilon) bound F' on P.

Parseval gives psi'=2 bar g bar g'+4 sum_{m>=1} Re(conj(g_m)g_m'). The base psi0=Delta0^2+F^2/2. All terms converge uniformly in y by the trace estimates and energy summation; the derivative follows by uniform convergence or the H^1_y(L^2_x) trace. For the error, separating zero, fundamental and high modes gives
$$
 |\psi'-\psi_0'|\le
 2\sqrt{\beta/2}C_0 X_0+ (2\Delta_\epsilon+w F_{\max})B_1 X_1
 +2o C_0^2 X_0^2+2w B_1^2 X_1^2+4A_2 B_2 X_h^2.
$$
Define
$$
 C_\ell=\sqrt{2\beta C_0^2+(2\Delta_\epsilon+w F_{\max})^2 B_1^2},\qquad
 C_q=\max\{2o C_0^2,2w B_1^2,4A_2 B_2\}.
$$
Cauchy–Schwarz between the disjoint harmonic energies gives the explicit finite-load exposure margin
$$
 \boxed{\ c_{\rm exp}(d)=\frac{\Delta_\epsilon F_{\min}}2-
 C_\ell\overline X(d)-C_q\overline X(d)^2\ }.
 \tag{F8}
$$
Indeed the free deficit from the nearer row is (Delta_epsilon^2-F(y)^2)/2 >= (Delta_epsilon F_min/2) dist(y,{epsilon,o-epsilon}). Integrate the error derivative bound from that row. If c_exp>0 then psi_* - psi(y)>=c_exp dist(y,rows), proving global continuous optimality, and confining the support of every continuous optimum to the extreme rows. This is a sufficient closed-form test. It does not require the row gap to be positive everywhere and does not prove uniqueness of the stiffness measure on the rows.

## 4. Separate uniform contact-free row certificate and discrete law

Phase-fix the carrier as above. By strict convexity and x-reflection the correction coefficients v_m are real. Nonpenetration at the adverse edge gives g(0,0)>=0. On row y=epsilon the coefficient of cos(qx) is -Delta_epsilon+2 v_1(epsilon); this is strictly negative if
$$
 c_{\rm phase}:=\Delta_\epsilon-w B_1\overline X>0.
$$
The fundamental term is therefore smallest at phase zero. Compare the gap at any row phase with the edge at phase zero. The zero-mode change costs at most epsilon C_0 X_0 and the fundamental change at most 2epsilon B_1 X_1. For m>=2 use
$$
 G_m=\begin{cases}\min(2A_m,wB_m)&m\text{ odd}\\2A_m&m\text{ even}\end{cases},\qquad
 E_m=\begin{cases}\min(2A_m,oB_m)&m\text{ odd}\\2A_m&m\text{ even}.\end{cases}
$$
The high-mode gap difference is bounded by 2 sum (G_m+E_m)sqrt(Q_m)<=sqrt(sum(G_m+E_m)^2)X_h. With any cutoff M>=2 a certified upper sum is
$$
 H_M=\sum_{m=2}^M(G_m+E_m)^2+
 \frac{16[1/c_0(2)+1/(3c_1)]}{2D_s q^3 M^2}.
$$
The tail uses (G_m+E_m)^2<=16 A_m^2 and sum_{m>M}m^-3<=1/(2M^2). Cauchy–Schwarz over X_0,X_1,X_h gives
$$
 \boxed{\ g_{\rm row,min}\ge c_{\rm gap}(d):=\Delta_0-\Delta_\epsilon-
 \sqrt{(\epsilon C_0)^2+(2\epsilon B_1)^2+H_M}\,\overline X(d)\ } .
 \tag{F9}
$$
The other row follows by symmetry. If (F8), c_phase and (F9) are positive, all critical fields have strictly positive gap on both rows; continuity and compactness give contact-free neighborhoods. The positivity of H_d, row coercivity and the strict exposure now supply the hypotheses actually used by the manuscript §§5–7: local admissible balls, interior compliance, compact stable complementary minimizers and separated-source row tails. Its sharp N^-3 result therefore applies at each fixed target in this certified interval, at fixed positive clearance. No uniform joint N,d limit or finite-N remainder is asserted.

Every denominator in (F5)–(F9) is bounded away from zero in the reported ranges. The adverse terms are nondecreasing functions of d: Jbar_d, Lambdabar, Xbar, A_1,B_1,A_m,B_m increase with d (or are constant), as do the maxima, minima of pairs of increasing trace bounds, and the positive tail bound. The base geometry constants are fixed. Testing a positive margin at d_max thus proves the assertions for every 0<d<=d_max, not just a sequence of sample loads. No actual loss follows from a negative *lower bound* in (F9) or (F8).

## 5. Executed directed verification

The new [finite_load_bounds.py](../verification/analytical_validation/finite_load_bounds.py) evaluates (F5)–(F9) with mpmath.iv at 65 digits, exact rational material and geometric parameters, a rational bisection of the free-mode shear root, analytic cosh normalization, and an explicit inverse-cube tail with M=64. It takes the previously independently certified J upper endpoints as inputs, rounded upwards to 3.426 and 9.707 for (o,epsilon)=(20,5) and (40,10) mm respectively (source manuscript §§8.4–8.5 and its certification supplements). It does not redo that Green series, solve for the actual contact pressure or fit any load threshold. All other quantities are recomputed. Run from verification/analytical_validation:
~~~sh
python -B finite_load_bounds.py
~~~
Do not run with -O. [Raw completed output](../verification/analytical_validation/finite_load_bounds_results.txt). Exact reference inputs E=200000 MPa, nu=0.3, t=1.5 mm, b=150 mm, L=1000 mm. sigma0 bracket agrees with §8.4.

| (o,epsilon) mm | Certified uniform d_max (MPa) | Exposure lower margin | Row-gap lower margin | Conclusion |
|---|---:|---:|---:|---|
|20,5|0.00027|0.0000321984373703|not positive|global continuous placement|
|20,5|0.000085|0.0004603023121294|0.0024465802454480|placement and contact-free rows|
|40,10|0.00054|0.0000202333703836|not positive|global continuous placement|
|40,10|0.00024|0.0005306640986393|0.0013695587386095|placement and contact-free rows|

All four cases pass denominator positivity, the odd-sector test and strict exposure; the two designated row-gap cases also pass c_phase and c_gap. Negative lower bounds for the two larger targets are retained in the raw log; they are inconclusive about actual contact. The new guaranteed placement intervals extend the previous 10^-6 MPa certificate by factors 270 and 540; the guaranteed intervals for the sharp cubic law extend it by factors 85 and 240. The reference placement increase is still only about 0.0181% of sigma0, so the certificate is not evidence of large practical load gains.

## 6. A common invisible ceiling and a closed upper bound

Let sigma_inv,R be the infimum of B/G over G>0, nonpenetrating fields with T=0; let sigma_inv,P be the corresponding infimum with g=0 everywhere in the permitted strip. The latter fields are invisible to *every* admissible connector measure, including arbitrary discrete designs. Clearly sigma_inv,R<=sigma_inv,P. In both cases minima exist by the affine control and weak compactness argument with the row constraint at G=1.

On a field with T=0, g=0 at the two rows and nonpenetration gives g_y=0 there: use one-dimensional H^2 slices in y and the interior minimum, hence the zero normal derivative in the trace sense. The tangential derivative of the zero trace is also zero. On the central strip replace the gap by identically zero, keeping the average (w1+w2)/2 unchanged; outside leave both fields unchanged. Matching value and normal derivative preserves H^2 and the whole unilateral cone. In this strip the energy separates exactly into the common part and a gap part with rigidity D_s/2 and geometric coefficient t/2. The latter has clamped transverse cuts. At stress at most D_s q^2/t it is strictly positive on nonzero gap fields if
$$
 (1-\nu^2)q^2+2(1-\nu)(\pi/w)^2>q^2.
$$
This follows by Fourier decomposition and transverse Poincare on the nonzero longitudinal modes; at m=0 it follows from clamped bending. The condition holds under the manuscript's sufficient isolation screen with b replaced by the smaller w. Replacing the gap by zero therefore cannot increase target energy. A common transverse-constant longitudinal cosine gives an invisible trial of stress D_s q^2/t. If sigma_inv,R<sigma_inv,P, take a strictly intermediate stress below this upper bound and a row-invisible negative-energy trial. Its projected field is fully strip-invisible with strictly negative energy and necessarily G>0, a contradiction. Therefore
$$
 \boxed{\ \sigma_{\rm inv,R}=\sigma_{\rm inv,P}=:\sigma_{\rm inv}\ } .
 \tag{F10}
$$
For every sigma<sigma_inv, sufficiently large equal two-row stiffness is feasible: otherwise normalized low-energy fields at Lambda->infinity have bounded B and T->0; B+T coercivity and compactness yield an invisible field with B<=sigma, contradicting the ceiling. For every sigma>sigma_inv no layout can be feasible, by the strip-invisible trial. Whether finite stiffness attains equality at the ceiling is not claimed. Thus loss of row *attainability* cannot precede loss of attainability for every layout. This is a separate mechanism from loss of optimal stiffness expenditure.

A closed explicit upper bound on the common ceiling can be obtained without solving any obstacle problem. In each sheet take the identical transverse constant p in the entire overlap, and on its nonoverlapping wing of length ell=b-o set W=p+a(s/ell)^2, s measured outward from the overlap. Use the same longitudinal cos(qx) in both sheets, with no relative opening at all on the overlap. The fields are H^2, free-edge admissible trials; no natural boundary equation is imposed on a Rayleigh trial. For the two-dimensional coefficient vector (p,a), mass and elastic matrices after division by the common sheet/phase factor are
$$
 M=\begin{pmatrix}b&\ell/3\\\ell/3&\ell/5\end{pmatrix},\qquad
 B=D_s(q^4 M+P),\qquad G=tq^2 M,
$$
$$
 P_{00}=0,\quad P_{01}=-2\nu q^2/\ell,\quad
 P_{11}=4/\ell^3+[8(1-\nu)-4\nu]q^2/(3\ell).
$$
With S=b P_11-2 M_01 P_01, the lower generalized eigenvalue of P v=lambda M v is
$$
 \lambda_-=-\frac{2P_{01}^2}{S+\sqrt{S^2+4\det(M)P_{01}^2}},
 \qquad
 \sigma_{\rm inv}\le \sigma_{\rm trial}:=\frac{D_s}{tq^2}(q^4+\lambda_-).
 \tag{F11}
$$
The optimized Rayleigh value is an upper bound, not the full invisible spectral/contact solution. The executed script gives:
| (o,epsilon) mm | Upper-bound trial stress (MPa) | Upper-bound increment over sigma0 (MPa) |
|---|---:|---:|
|20,5|[1.5294822009813329,1.5294822009813330]|[0.0356491789100707,0.0356491789100708]|
|40,10|[1.5381606089627094,1.5381606089627095]|[0.0443275868914472,0.0443275868914473]|

Thus no layout can guarantee an increment above 0.0356491789100708 MPa for the reference ideal model, even with unlimited purchased stiffness. This is about 2.39% of the free stress. This ceiling trial is independent of the clearance as it has zero opening over the *entire* overlap. It is not the first exposure transition.

## 7. What exactly ends the two-row optimal interval?

The bounds here come from F1–F12. Section 9 strengthens both lower endpoints using an independent estimate.

Let d_inv=sigma_inv-sigma0 and define the first end of the finite globally optimal two-row regime as
$$
 d_{\rm end}=\inf\big(\{0<d<d_{\rm inv}:{\cal D}(d)>0\}\cup\{d_{\rm inv}\}\big).
 \tag{F12}
$$
This definition includes the possibility that placement remains optimal throughout the open attainable range. It does not assume that optimality cannot re-enter at a later target. For the two geometries, the preceding new rigorous bounds imply
$$
 0.00027\le d_{\rm end}\le0.0356491789100708\quad(o,\epsilon)=(20,5),
$$
$$
 0.00054\le d_{\rm end}\le0.0443275868914473\quad(o,\epsilon)=(40,10)
$$
in MPa. The right sides are ceiling upper bounds, *not* observed loss of optimality inside the attainable range. A first interior transition has not been located.

In a single critical orbit, the exact loss test is psi(y)>psi_* at some interior point. The strict exposure margin inf_{interior}(psi_*-psi(y))/dist(y,rows) is a useful diagnostic. Under continuous single-orbit continuation, a first loss of strict exposure can occur by the inward row derivative going to zero, or by an interior equal-height exposure maximum developing. Neither equality alone proves strict improvement; (F3) tests it. If new independent critical modes appear, the correct test is the mixture (F1); a single field that favors an interior row is insufficient. Contact reaching a connector row can invalidate the separated-source proof of the sharp law, even while (F1) still certifies placement. The invisible ceiling is a fourth, distinct obstruction. Failure of any conservative inequality (F5), (F8) or (F9) is not proof of any of these actual events.

For locating a true transition with certified approximate critical fields, the following a posteriori reduction avoids presupposing an active set. Fix d,Lambda and the even carrier; write e(u)=(Q[u]+Lambda T[u])/L and let u_* be the constrained minimizer. If a feasible computed trial v has e(v)<=U and a dual/relaxation lower bound is ell<=e(u_*), strong convexity and the variational inequality give
$$
 [H_d[f_v-f_*]+\Lambda T[v-u_*]]/L\le E_{\rm err}:=U-\ell .
 \tag{F13}
$$
Here the affine opening of v-u_* is included in T, and its carrier vanishes. Let ||.||_x denote normalized phase L^2. From the same disjoint-harmonic bounds in §§3–4 one obtains on P
$$
 \|g_v-g_*\|_x\le V\sqrt{E_{\rm err}},\quad
 \|\partial_y(g_v-g_*)\|_x\le W\sqrt{E_{\rm err}},
$$
$$
 V^2=(1/\sqrt{2\Lambda}+o C_0)^2+\max\{w^2 B_1^2/2,2A_2^2\},\quad
 W=\max\{C_0,\sqrt2 B_1,\sqrt2 B_2\}.
$$
The mean error on each row is bounded by sqrt(E_err/(2 Lambda)) and its derivative by C_0 sqrt(E_err); the other terms use Parseval. Thus
$$
 |\psi_v-\psi_*^{\rm field}|\le 2\|g_v\|_x V\sqrt{E_{\rm err}}+V^2 E_{\rm err},
$$
$$
 |(\psi_v-\psi_*^{\rm field})'|\le
 2(\|g_v'\|_x V+\|g_v\|_x W)\sqrt{E_{\rm err}}+2VW E_{\rm err}.
 \tag{F14}
$$
The notation psi_*^{field} means the critical/minimizing field's exposure function, not its row value. A strictly positive interior exposure excess beyond the two pointwise error radii proves (F3) fails. A uniform derivative error smaller than the trial's strict exposure margin proves placement. At an exact critical Lambda the minimum e(u_*)=0, so a feasible trial energy upper bound suffices; interval endpoints for Lambda can be used conservatively (evaluate the trial at the upper endpoint, and use the lower endpoint in V). This provides explicit error requirements for a future full-branch computation. It is not a numerical transition search performed in this continuation, and outside the single-orbit regime the mixture must be handled instead.

## 8. Scope and verification record

New results: exact global exposure-mixture criterion, single-orbit loss test, closed finite-load budget and complementary energy bounds, uniform all-load sufficient placement and row-gap estimates, identical invisible ceilings, optimized analytic ceiling upper bound, and a posteriori exposure-error criterion. Only the four directed sufficient-bound cases and two explicit Rayleigh upper values were evaluated. Exploratory endpoint choices were replaced by the four recorded positive certificates; negative row-gap lower estimates are retained. The previous J enclosures are inputs, not independently recalculated here. The existing FE/continuum jobs and full repository test suite were not rerun. No exact pressure distribution, first interior transition, sharp numerical d_end, finite-count optimum, physical screw model or experiment is claimed. The theorem is for the scalar periodic reference model and the original fixed-positive-clearance count limit.

## Subsequent all-load continuation

[ALL_LOAD_PLACEMENT.md](ALL_LOAD_PLACEMENT.md) extends the odd screen to every symmetric measure at a sufficient budget and throughout the attainable range for the two reference geometries. It removes the design variable by minimax under the screen, constructs two-sided convergent budget bounds, and proves the common ceiling cannot be attained with finite stiffness. The first placement-loss value is given an exact closed-limit characterization, not an evaluated sign theorem. The new lower ceiling bounds do not extend the previously certified global placement endpoints in Section 5.

## Subsequent ceiling asymptotics

[Fixed-clearance ceiling](FIXED_CLEARANCE_CEILING.md) proves the common-ceiling statement without a width screen by integrating the clamped gap determinant. It also gives the positive fixed-clearance shape factor and sharp continuous budgets. [Discrete ceiling limit](FIXED_CLEARANCE_COUNT.md) supplies the discrete recovery criterion. These results do not locate the first finite-load placement transition.

## Fixed-target count law beyond the band certificate

[Fixed-target count law](ALL_TARGET_DISCRETENESS.md) and [Contact trace and support](CONTACT_TRACE_REGULARITY.md) replace the need for a contact-free row neighborhood and a strict transverse exposure slope in the discrete asymptotics at fixed target. The original explicit sufficient ranges above remain valid. On the free strip a continuous optimum consisting of exactly two reflected rows has the same coefficient even if contact reaches them. Under restriction to the two extreme rows the conclusion holds with the restricted budget throughout the attainable open interval.

## 9. A chord certificate over a substantially larger interval

Use the A1 screen, the complete free complement of §§2–3 and the common rigid ceiling of [FZ §2](FIXED_CLEARANCE_CEILING.md). Assume $d_U\ge d_{\rm inv}$, $d_U<\Gamma$, $0<d<d_U$, and retain the fixed positive clearance. The new test does not require the small-load denominator of F6 or a contact-free band. Define
$$
 \begin{aligned}
 w&=o-2\epsilon,\quad y_c=b-o/2,\quad
 b_f=w\phi'((b-o)/2),\quad
 \alpha=1-(\sigma_0+d)/s_1,\quad c_1=2(1-\nu),\\
 a&=1-\nu^2,\qquad k=q\sqrt{c_1/a},\\
 G_1(x,y)&=\frac{\cosh(k\min(x,y))\cosh(k(b-\max(x,y)))}
 {\alpha D_s a k\sinh(kb)},\\
 B_*^2&=\max_{t=0,w/2}
 \frac{G_1(y_c-t,y_c-t)+2G_1(y_c-t,y_c+t)+G_1(y_c+t,y_c+t)}4,\\
 a_f^2&=w^2B_*^2,\qquad
 a_h=1-\frac{\nu^2}{1-(\sigma_0+d)t_{\rm sheet}/(4D_s q^2)},\\
 C_f&=\sqrt{\frac{\beta w^3}{3D_s a_h}},\qquad
 \eta=(1-d_U/\Gamma)/d_U,\qquad d_p=\min\{d,1/(2\eta)\}.
 \end{aligned}
$$
Here $t_{\rm sheet}$ is the thickness and $a_h$ and its defining denominator must be positive. The two-point maximum in $B_*$ means evaluation at **two endpoints only**. A sufficient condition valid for every $0<d'\le d$ is
$$
 \boxed{\mathcal M(d):=b_f^2-a_f^2 d-
 \tfrac12 C_f\sqrt{d_p(1-\eta d_p)}>0.}\tag{F13}
$$
It implies $d<d_{\rm inv}$, unique unrestricted optimum on the two extreme rows and zero diffuse coefficient throughout that interval.

### 9.1. Fundamental derivative and energy splitting

Use the even carrier normalization of §2. The critical field is even by A1, unique at fixed phase, and symmetric in the axial coordinate about that phase by uniqueness, so the fundamental gap amplitude $f_1=2g_1$ is real and odd in $y-o/2$. Write $X_1$ for the stable fundamental energy norm of §3 and $Y^2=X_0^2+X_h^2$. In the fundamental bending density complete the square in $q^2W$, retaining $a|W''|^2+c_1 q^2|W'|^2$. For $p=W'$ the inverse of the resulting derivative metric multiplied by $\alpha D_s$ has Neumann kernel $G_1$ on sheet coordinates $[0,b]$. Indeed its derivative has jump $-1/(\alpha D_s a)$ and vanishes at the two exterior ends. It is an evaluation bound on all $H^1$ slopes, so no extra condition on the projected slope is needed.

For the stable gap coefficient the derivative adds the two reflected slopes at $y_c\pm t$. The norm of their average is bounded by $B_*$ because the squared norm in the formula is convex for $0\le t\le w/2$. Use the product formula for cosh. The two diagonal terms sum to a constant plus a positive multiple of $\cosh(2kt)$ and the mixed one is proportional, up to a constant, to $\cosh(k(b-2t))$. Since $X_1=2\sqrt{Q_1[W_1]}$, the fundamental amplitude satisfies
$$
 f_1'(y)\ge \frac2w(b_f-a_f X_1).
$$
The free derivative lower bound uses the positive cosh coefficients of $\phi$. At the rigid minimum, if $d_{\rm inv}\le d$, the same decomposition gives $X_1^2\le d_{\rm inv}$, since $G[u_0]=L$ and the gap and spring work vanish on $P$. The derivative would be strictly positive by F13, impossible for a gap identically zero on $P$. Here the rigid field has a nonzero even carrier by A1 and the free complementary gap, as in [A7](ALL_LOAD_PLACEMENT.md). This proves strict attainability independently of F6. In particular $b_f^2>a_f^2 d$ alone suffices for that assertion.

### 9.2. Vector chord in all other harmonics

At an actual increment $d'\le d$ take the critical field of the extreme pair with transverse row density $\Lambda_R$. Write $r^2=\psi(\epsilon)$ with longitudinal averaging. Then
$$
 X_1^2+Y^2+2\Lambda_R r^2=d',\qquad
 \frac1{\Lambda_R}\le\frac{\beta}{d'}(1-\eta d').
$$
The second inequality follows from [A9](ALL_LOAD_PLACEMENT.md) by replacing $d_{\rm inv}$ by $d_U$ and using $(1-s)/(1-\lambda s)\le1-(1-\lambda)s$ for $s=d'/d_U$ and $\lambda=d_U/\Gamma$. This uses a lower bound on required purchase, with the correct direction for an upper bound on opening.

Set $v=g-f_1\cos(qx)$ in the translated phase. Use the Hilbert norm of $L^2(dx/L)$ in $x$. Completing the square in the longitudinal amplitude of each higher frequency retains at least $D_s a_h |W''|^2$ per sheet. The mean satisfies the same estimate. Thus
$$
 \|v''\|_{L^2(P;L^2_x)}\le\sqrt{2/(D_s a_h)}\,Y .
$$
For $u=y-\epsilon$ use the Dirichlet chord remainder on $[0,w]$, whose kernel has $L^2$ norm $u(w-u)/\sqrt{3w}$. The two endpoint norms are equal by symmetry. Consequently
$$
 \|v(y)\|-\|v(\epsilon)\|
 \le u(w-u)\sqrt{2/(3wD_s a_h)}\,Y .
$$
On the other hand the derivative bound and midpoint oddness give
$$
 \tfrac12(f_1(\epsilon)^2-f_1(y)^2)
 \ge 2(b_f-a_f X_1)^2 u(w-u)/w^2.
$$
Indeed multiply the lower bounds on the difference and sum of the absolute amplitudes on the nearer half. If $\psi(y)\ge r^2$ at an interior point, $\|v(y)\|$ must reach at least $\sqrt{r^2-f_1(y)^2/2}$. Subtract $\|v(\epsilon)\|$ by rationalizing the two square roots with denominator at most $2r$. The last two inequalities would imply
$$
 (b_f-a_fX_1)^2
 \le C_f\,Y\sqrt{1-(X_1^2+Y^2)/d'}\sqrt{1-\eta d'}
 \le \frac{C_f}2\sqrt{d'(1-\eta d')}(1-X_1^2/d').
$$
Use $2uv\le u^2+v^2$ in the last step. But
$$
 (b_f-a_fX_1)^2-(b_f^2-a_f^2d')(1-X_1^2/d')
 =(b_fX_1/\sqrt{d'}-a_f\sqrt{d'})^2.
$$
F13 contradicts the necessary inequality, including $X_1^2=d'$ by strict positivity of $b_f-a_fX_1$. Thus the row exposure strictly dominates everywhere inside. F3 and U1 prove uniqueness, and U2 gives the sharp row coefficient without a pointwise spring gap hypothesis.

### 9.3. Two certified reference ranges

For the original material, period and width in §5 the following bounds use the free-root bracket of §5, the A1 margins, and F11 rounded **up**. The [rational verification](../verification/analytical_validation/chord_certificate.py) bounds all other constants directly by the Machin identity, positive Taylor series with tails and integer square roots. No contact solution, quadrature of pressure or fit enters this certificate.

| $(o,\epsilon)$ mm | $d_U$ MPa | $d$ MPa | lower bound on $\mathcal M(d)$ in the fixed normalization |
|---|---:|---:|---:|
| $(20,5)$ | 0.03565 | 0.01635 | $0.000014607$ |
| $(40,10)$ | 0.04433 | 0.01065 | $0.000067791$ |

In particular $d_{\rm end}\ge0.01635$ and $0.01065$ MPa respectively, improving §7. For both examples
$$
 K_N^\star-K\sim\frac{4H_I L^2 K^2}{D_r N^3}
$$
at each fixed positive increment through its stated endpoint. These bounds supersede the shorter exposure-only intervals in the earlier records. They do not extend a contact-free-row assertion. No positive-area solution can occur before or at either endpoint. This leaves only $d<d_{\rm inv}$ **above** the corresponding endpoint to test in C17. Failure of F13 is not a witness of area support.

## 10. Two-sided load localization by the exact stable inverse

Keep the even normalization and A1 hypotheses of §9. Let $d_I=I(e)-\sigma_0$ denote the rigid increment, $q=2\pi/L$, $t$ the thickness, $w=o-2e$, $h=w/2$, $c=b-o/2$ and $H=h/b$. The following enclosures use the physical free edges of each sheet. All increments in the table are in MPa.

| $(o,e)$ mm | Extreme pair uniquely optimal for $0<d\le d_*$ | Strict lower bound for $d_I$ | Strict upper bound $d_U$ for $d_I$ | Upper bound on $d_I-d_*$ |
|---|---:|---:|---:|---:|
| $(20,5)$ | 0.019639 | 0.020833 | 0.021055 | 0.001416 |
| $(40,10)$ | 0.013909 | 0.015688 | 0.016048 | 0.002139 |

Thus the **entire possible load range** for a positive area band is now confined to $(d_*,d_I)$ in either example. The ceiling itself is unattainable at finite cost. The strict lower bound on $d_I$ does not certify the support type up to that lower bound.

### 10.1. Use the critical field to bound its own row opening

At any strict target take the critical field $u$ of the extreme pair, the free feasible trial $u_0$ of §2, $X=X_1$, $Y$ and $r$ as in §9. Neither the relative constant of $u$ nor the contact reaction is prescribed. The full installed form $Q_R$ is nonnegative on the cone. Apply this to $u+s u_0$ for $s>0$ using $Q_R[u]=0$. The free part of $Q_R(u,u_0)/L$ is $-d$ by carrier orthogonality. Hence
$$
 d\le \Lambda_R T(u,u_0)/L\le\Lambda_R\sqrt{2\beta}\,r,
 \qquad 2\Lambda_R r^2=d-X^2-Y^2 .
$$
In particular
$$
 \boxed{0<r\le\sqrt{\beta/2}\left(1-\frac{X^2+Y^2}{d}\right).}\tag{F14}
$$
The **linear** dependence on the unused fraction of energy matters as the fundamental correction grows. This estimate and A9 can be used simultaneously.

Write $f$ for the real fundamental gap amplitude, an odd function about $o/2$. Suppose the average of $f'/2$ on **every** nondegenerate segment of $P$ issuing from either cut is at least $(B-A X)/w$, where $B>A\sqrt d$, $A>0$. This is weaker than the pointwise lower bound used in F13. Indeed for $y=e+u'$ integrate from each end and multiply. The fundamental contribution to $\psi(e)-\psi(y)$ is at least $2(B-A X)^2u'(w-u')/w^2$. The chord estimate on the remaining harmonics in §9.2 then implies that any interior tie or excess requires
$$
 (B-A X)^2\le \sqrt{2w^3/(3D_s a_h)}\,rY
 \le C_f Y(1-X^2/d-Y^2/d)
 \le\frac{2 C_f\sqrt d}{3\sqrt3}(1-X^2/d)^{3/2},
$$
where $a_h,C_f$ may be bounded at $d_U$. The last maximum occurs at $Y^2=(d-X^2)/3$. For fixed bounds $A,B,C_f$ the test becomes harder as $d$ increases, by writing $X=\sqrt d\,z$. For $k=A\sqrt{d_*}/B<1$ put
$$
 z_*=\frac{4k}{3+\sqrt{9-8k^2}} .
$$
Then a sufficient test on the **entire interval** $0<d\le d_*<d_I$ is
$$
 \boxed{27(B-A\sqrt{d_*}\,z_*)^4>
 4 C_f^2 d_*(1-z_*^2)^3 .}\tag{F15}
$$
Indeed the logarithmic derivative of $(1-kz)^2/(1-z^2)^{3/2}$ has the sign of $3z-2k-kz^2$ on $0\le z<1$. The indicated root is the unique minimum. Strict dominance of the endpoint exposures proves the result by F3 and U1. The actual contact set can include interior points and even touch a row.

### 10.2. Stable slope compliance in closed form

On a single free sheet use the transverse coordinate $s\in[0,b]$. Normalize the free shape $\phi$ in centered coordinates by $t q^2\int\phi^2=1$. Let $P(v)$ be the squared dual norm at $\sigma_U=\sigma_0+d_U$ of
$$
 W\longmapsto \tfrac12\{W'(c-bv)+W'(c+bv)\},\qquad 0\le v\le H,
$$
on the stable first-harmonic complement, with the single-sheet form
$$
 D_s\int_0^b\{(W'')^2-2\nu q^2 W W''+2(1-\nu)q^2(W')^2+q^4 W^2\}\,ds
 -\sigma_U t q^2\int_0^b W^2\,ds.
$$
In the reflected pair, the real stable cosine on one sheet is $2\operatorname{Re}W_1$ and its norm is at most $X$. The two axial cosine factors of $1/2$ in the energy add to one. These one-dimensional slope functionals are bounded on $H^2(0,b)$ after Fourier projection. They introduce no point slope on the two-dimensional plate.

For the dimensionless coordinate $s/b$, set $\xi=q^2b^2$, $T(a)=\exp(aJ)$ and $C(v)=(T(v)+T(-v))/2$. Define
$$
 J=\begin{pmatrix}0&1&0&0\\0&0&1&0\\0&0&0&1\\
 \sigma_U t \xi b^2/D_s-\xi^2&0&2\xi&0\end{pmatrix},\quad
 U=\begin{pmatrix}1&0\\0&1\\\nu\xi&0\\0&(2-\nu)\xi\end{pmatrix},
 \quad B_0=\begin{pmatrix}-\nu\xi&0&1&0\\0&-(2-\nu)\xi&0&1\end{pmatrix}.
$$
Let $e_j$ denote the unit vector of state derivative order $j$, numbering from zero. With $Z=U(B_0 T(1)U)^{-1} B_0$, $\tau=c/b$ and
$m(v)=(\phi'(c-b/2-bv)+\phi'(c-b/2+bv))/2$, the exact stable inverse gives
$$
 \boxed{P(v)=\frac b{D_s}
 \left(e_1^T T(\tau) C(v)Z C(v)T(1-\tau)e_2
 -\tfrac14 e_1^T T(2v)e_2\right)+\frac{m(v)^2}{d_U}.}\tag{F16}
$$

To verify the sign, the Green response to dimensionless derivative evaluation at $z$ has jump $-e_2$ in the state $(W,W',W'',W''')$. Indeed integration by parts at the source gives minus the jumping moment multiplying the test slope, and continuous generalized shear. The left initial state lies in the columns of $U$. Satisfying $B_0$ at the right gives response state $T(x) Z T(1-z)e_2-1_{x>z}T(x-z)e_2$. The inverse exists because $\sigma_0<\sigma_U<s_1$. Average the slope over the two observations and two sources. Only one causal term survives, with zero value at coincidence. Converting the derivative and work units gives $b/D_s$. The full inverse includes the **negative** free contribution $-m(v)^2/d_U$. Removing it gives the plus sign in F16.

The stable squared norm at any lower increment is at most $P(v)$ by form ordering. Both examples satisfy $P''\ge0$ on the positive half with $P(H)<P(0)$, as verified below. Convexity is needed only on $[0,H]$, with right derivatives at zero. Also $m(v)\ge m(0)+m''(0)v^2/2$ by the positive hyperbolic series. For a segment issuing from a cut let $s'$ range uniformly from $-1$ to any $z\le1$, $z>-1$, reflecting when necessary. Then
$$
 \mathbb E |s'|\ge\sqrt2-1,\qquad
 \mathbb E(s')^2=(z^2-z+1)/3\ge1/4 .
$$
For $z\ge0$ minimize $(1+z^2)/(2+2z)$, while for $z<0$ the first average is at least $1/2$. Apply the secant bound on $P(H|s'|)$ and Jensen to the norm of the averaged functional. Valid constants in F15 are therefore
$$
 A^2=w^2\{(2-\sqrt2)P(0)+(\sqrt2-1)P(H)\},
 \qquad B=w\{m(0)+m''(0)H^2/8\}.
$$
Alternatively use any certified upper majorant of the stable norm on the relevant segments. No convexity hypothesis on another geometry is inferred from the two examples.

At the rigid minimizer take the even projection and scale the free carrier as in A7. It has nonzero carrier by A1 and complementary isolation. Its stable energy obeys $X^2\le d_I$. The fundamental gap and its derivative vanish on the rigid strip, including the cuts. The endpoint observation alone thus yields
$$
 \boxed{\frac{(m(0)+m''(0)H^2/2)^2}{P(H)}
 \le d_I\le \sigma_{\rm trial,new}-\sigma_0 < d_U.}\tag{F17}
$$
The upper trial is independent of both the slope argument and the soft-row optimum. The lower inequality uses only $P(H)$ and does not require the convexity check.

### 10.3. A unilateral trial with a compatible central interval

A sharper upper enclosure is possible by allowing nonzero opening on the two exterior pieces of the overlap. Write $s_0=o/2$ and $v=s-c$ in that overlap. For constants $A_2,A_4,C_2\ge0$ in the examples put $R(v)=1+A_2 v^2+A_4 v^4$ and use
$$
 W(s)=R(v)+C_2\operatorname{sign}(v)(|v|-h)_+^2,\qquad
 V(s)=C_2(|v|-h)_+^2 .
$$
On the wing use $z=b-o-s\ge0$ and continue by
$$
 W=R(s_0+z)-C_2(e^2+2ez)+\sum_{i=2}^6 E_i z^i,\qquad
 V=C_2(e^2+2ez).
$$
Use $V+W\cos(qx)$ on the first sheet and $-V+W\cos(qx)$ at the reflected coordinate on the second. Both displacement and first derivative match at the wing join and the cuts. The gap on the overlap is exactly $2C_2(|v|-h)_+^2(1+\operatorname{sign}(v)\cos(qx))$, so this pair is admissible in the rigid cone. The mean opening is retained, including the necessary affine continuation. The resulting quotient is
$$
 \sigma_{\rm trial,new}=
 \frac{D_s}{t q^2\int W^2}
 \left(\int\{(W'')^2+2(1-\nu)q^2(W')^2-2\nu q^2 WW''+q^4W^2\}
 +16 C_2^2 e\right).
$$
All integrals here are over one sheet. The last term is $2\int(V'')^2$, since the mean has twice the longitudinal weight of the cosine. No natural edge condition is imposed on these admissible trials.

The [standalone certificate](../verification/analytical_validation/stable_slope_certificate.py) supplies both eight-integer vectors in the order $(A_2,A_4,C_2,E_2,\ldots,E_6)$ divided by $10^{22}$ in mm coordinates. They are fixed witnesses. They can be selected by stationary quadratic minimization of the trial form at a provisional stress and rounding, but the certificate uses only exact polynomial integration at the printed coefficients. No optimality of that polynomial subspace is required.

### 10.4. Reproducible enclosures and interpretation

The script reuses the free-root bracket of §5 and the already certified A1 screen. For $T$ and $C$ it encloses through degree 38 and adds the entrywise bound $2\cdot3^{39}/39!$ from $\|J\|_\infty\le3$ and $|v|\le1$. All interval operations use outward rounding. For the convexity test differentiate the two $C$ factors using $C'=J(T-C)$ and $C''=J^2 C$. The second derivative of the causal term inside the parentheses is $-e_1^T J^2 T(2v)e_2$. Bound $(m^2)''$ below by $2m(0)m''(0)$. Four **closed intervals** cover the entire half strip for this enclosure. Checking values at four points would not suffice. The script encloses the stationary root of F15 and verifies the squared inequality with the adverse endpoint in each factor.

The F15 certificates give the exact fixed-target law $K_N^\star-K\sim4H_I L^2 K^2/(D_r N^3)$ through the stated $d_*$. The row-only intervals cover more than 93% and 86% respectively of the entire attainable positive increments. A strict comparison outside them still needs additional information about the critical field. In particular, the trial above bounds the stress ceiling only. It does not predict the topology of soft contact.

## 11. Segment variance improvement (F18)

[FINITE_COUNT_CLOSURE.md §1](FINITE_COUNT_CLOSURE.md) uses the exact Hilbert-space variance identity and a stable ramp trial to sharpen F15 without changing the cone or the ceiling enclosures. New directed endpoints are 0.019662 and 0.013938 MPa for the two reference geometries. Both are strict row-only intervals. The sign outside them remains unresolved. The script segment_variance_certificate.py reuses the certified F16 convexity and F17 bounds and evaluates the new expression with outward intervals.


## 12. Direct segment-average inverse and joint opening bound (F19)

Keep A1, F14–F18, fixed positive clearance and the two extreme rows. Use J,T,C,Z,tau,m(v) of F16 and H=w/(2b). Let t,s be independent uniform variables on [-1,z], -1<z<=1, with point-mass limit at z=-1. The averaged stable slope functional is L_z=E ell_(Ht), with ell_v(W)=[W'(c-bv)+W'(c+bv)]/2. Put Cbar_z=E C(Ht), mbar_z=E m(Ht). Polarization of the F16 covariance, averaging the four observation/source pairs, gives exactly
$$
 \|L_z\|_*^2=\frac b{D_s}\left[
 e_1^TT(\tau)\bar C_z Z\bar C_zT(1-\tau)e_2
 -\frac14\mathbb E\,e_1^T(T(H|t-s|)+T(H|t+s|))e_2
 \right]+\bar m_z^2/d_U .
$$
Both absolute distances occur once in the causal sum, with zero contribution at coincidence. The sign of the removed negative pole is positive. No convexity or variance comparison is required here. At the reference upper stress the two characteristic squared roots of J are positive since sigma_U<D_s q²/t_sheet. The causal entry is the divided difference of r sinh(rv) with respect to r² at those roots, starting with v and having nonnegative higher coefficients. Hence e_1^T T(v)e_2>=v for v>=0, also in the coincident-root limit. Direct integration gives E|t-s|=(1+z)/3 and E|t+s|=1-z+8(z_+)³/[3(1+z)²], with the endpoint limit. Define
$$
 c_z=\tfrac13-\tfrac z6+
 \begin{cases}0&z\le0,\\2z^3/[3(1+z)^2]&z>0.\end{cases}
$$
Thus a stable compliance majorant is
$$
 P_z^+=\frac b{D_s}[e_1^TT(\tau)\bar C_z Z\bar C_zT(1-\tau)e_2-Hc_z]+\bar m_z^2/d_U .
$$
The closed series
$$
 \bar C_z=\sum_{j\ge0}\frac{H^{2j}J^{2j}}{(2j)!}\mu_{2j}(z),
 \qquad\mu_{2j}(z)=\frac{1-z+z^2-\cdots+z^{2j}}{2j+1}
$$
also applies to the even hyperbolic expansion of mbar. In particular mu_2j(-1)=1. Put B_z=w mbar_z, A_z=w sqrt(P_z^+), or use independent lower and upper enclosures respectively. The two segment means of half the fundamental derivative have lower bounds (B_z-A_z X)/w and (B_-z-A_-z X)/w. Both must be positive. Multiplying their corresponding bounds on difference and sum, for u=y-e=w(1+z)/2,
$$
 \tfrac12(f(e)^2-f(y)^2)\ge
 2u(w-u)(B_z-A_z X)(B_{-z}-A_{-z}X)/w^2 .
$$
Use the actual critical field and let h_0=1-(X²+Y²)/d. In addition to F14, the full A9 denominator implies
$$
 \Lambda_R\ge(d/\beta)(1-d/\Gamma)/(1-d/d_U),\qquad
 r\le\sqrt{\beta/2}\min\{h_0,\sqrt{j(d)h_0}\},\quad
 j(d)=\frac{1-d/d_U}{1-d/\Gamma}.
$$
Indeed 2 Lambda_R r²=d h_0; replacing the true d_I by its upper bound d_U weakens the inverse budget bound in the correct direction. The F15 chord argument now makes any interior tie/excess require the segment product to be at most C_f Y min(h_0,sqrt(j(d) h_0)). At fixed v=X/sqrt(d) maximize separately over a=Y²/d in [0,1-v²]: the maxima of sqrt(a)(1-v²-a) and sqrt(a(1-v²-a)) are 2(1-v²)^(3/2)/(3sqrt(3)) and (1-v²)/2. Since j decreases in d, a sufficient test on the full strict interval [d_l,d_h] is positivity of both factors and
$$
 \boxed{\begin{split}
 &(B_z-A_z\sqrt{d_h}v)(B_{-z}-A_{-z}\sqrt{d_h}v)\\
 &> C_f\sqrt{d_h}\min\left\{\frac{2(1-v^2)^{3/2}}{3\sqrt3},
 \frac{\sqrt{j(d_l)}(1-v^2)}2\right\}
 \end{split}}\tag{F19}
$$
for 0<=z,v<=1. Reflection covers negative z. Strict F19, like strict F15/F18, also gives strict negative inward exposure slopes: the other-harmonic squared-norm increase is at most 2r t_y+t_y² with t_y=u(w-u)sqrt(2/(3w D_s a_h))Y. Divide by inward distance at the cut and pass to the endpoint. The quadratic term tends to zero, and the strict product bound makes the linear fundamental deficit exceed the remaining term.

The directed [script](../verification/analytical_validation/segment_joint_certificate.py) uses A1, the inherited free-root and F17 ceiling brackets, degree 38 transfer with entrywise remainder 2*3^39/39!, and j=0,...,8 for averaged even factors. With norm J<=3 and |mu|<=1 the averaged transfer remainder is at most r_*=2(3H)^18/18!, and the free-mode mean remainder at most m(0)r_* by positivity and the two hyperbolic arguments <=3H. Product error is bounded by
$$
 2 e^{3H} r_*\{(b/D_s)\|e_1^TT(\tau)\|_1\|Z\|_\infty
 \|T(1-\tau)e_2\|_\infty+m(0)^2/d_U\}.
$$
It is below 10^-12 in slope compliance units. The polynomial stable smooth product cancels the pole coefficientwise, and the positive free-mode tail is dropped only for a lower bound. Exact rational closed rectangles in z,v are split and accepted only with a strict directed interval margin at 65 digits, using d_l in j and d_h elsewhere. [Output](../verification/analytical_validation/segment_joint_certificate_results.txt):

| (o,e) mm | new strict row endpoint MPa | inherited d_I bounds MPa | accepted boxes | margin floor times 10^14 |
|---|---:|---:|---:|---:|
|20,5|0.019720|0.020833 / 0.021055|2016|6315|
|40,10|0.014020|0.015688 / 0.016048|1407|1174|

The two F18 endpoints serve as left endpoints of the new tests; the lower ceiling bounds ensure strict attainability. Hence F3/U1 prove unique extreme-pair optimum, zero area and the sharp U2 fixed-target coefficient through the new endpoints. Failure of the sufficient test above them is not a counterexample. The remaining C17 signs and exact first transition are not determined.


## 13. Effective contact-grid Green certificate (F20–F21)

This gives a finite-stage error for A5–A6 and the a posteriori exposure bounds of §7 on the screened symmetric two-row branch. Fix 0<d<d_I and finite Lambda_max. Use the fixed even carrier u_0 with G[u_0]=L, the stable affine-free f, and the relative constant opening. Let E(Lambda) be the exact fixed-carrier minimum of
$$
 e_\Lambda(u)=-d+X_d(f)^2+2\Lambda\langle g(e)^2\rangle_x .
$$
Let E_h(Lambda) be its relaxed minimum when contact is checked only at a finite set of covering radius h in both longitudinal periodic and transverse coordinates over the whole closed overlap. Keep the continuous uniform row work exactly. Use the same even projection and symmetrize the checking set if desired. For 0<Lambda<=Lambda_max the complementary installed norm controls both f and the relative constant. Both minimizers exist and are unique. Shift by the unconstrained complementary minimizer so that the objective is a constant plus a squared Hilbert norm. Orthogonal projection onto the Riesz span of the finite contact gap evaluations preserves all constraints and reduces the norm. Thus E_h is exactly a finite convex Green-matrix active-set problem as in A5, but without a free-affine balance since row work is in the norm. The Fourier inverse with row observations is obtained by finite-rank inversion in each frequency and by the affine mean block. No discretization of the plate energy is needed.

The free feasible trial gives X_d=0 and 2<g_0(e)^2>=beta, so at a checked minimizer
$$
 X_d^2+2\Lambda\langle g(e)^2\rangle_x\le\Lambda\beta,\quad
 B[u]/L\le B_*=\sigma_0+\Lambda_{\max}\beta(\Gamma+\sigma_0)/(\Gamma-d).
$$
The bending bound follows from free carrier orthogonality in B,G and Q_0[f]>=Gamma G[f]. The two sheets have B>=D_r(1-nu) int_overlap |D²g|². In signed longitudinal Fourier indices j!=0 put k=|j|q, l=min(o,1/k),
$$
 a_j=l^{-1/2}/k^2+\sqrt l/(\sqrt2 k),\qquad
 b_j=l^{-1/2}/(\sqrt2 k)+\sqrt l .
$$
By average plus integrated derivative over any interval of length l containing the observation, |g_j|<=a_j sqrt(E_j), |g_j'|<=b_j sqrt(E_j), where E_j=int_0^o (|g_j''|²+2k²|g_j'|²+k⁴|g_j|²). Reflection makes the mean coefficient's derivative zero at the midpoint, so its variation over distance h is at most h sqrt(o E_0), E_0=int |g_mean''|². The unknown relative constant cancels. Parseval and Cauchy–Schwarz give the common gap modulus
$$
 \omega(h)=\sqrt{\frac{B_*}{D_r(1-\nu)}}
 \left[oh^2+\sum_{j\ne0}
 \min\{2a_j,(ka_j+b_j)h\}^2\right]^{1/2}.
$$
For ko>=1 the a_j and b_j equal (1+1/sqrt(2)) times k^-3/2 and k^-1/2 respectively. Integral tails give explicit bounds; splitting at k~1/h proves omega=O(h sqrt(1+|log h|)) in fixed units. No two-dimensional point slope is evaluated.

At a checked minimizer the gap is >=-omega throughout the overlap. Lift by this constant relative opening, preserving the fixed carrier and incurring no free work. Its pre-lift row rms was at most sqrt(beta/2), so the energy of the repaired, fully feasible trial is at most E_h+Eerr, with
$$
 \boxed{0\le E(\Lambda)-E_h(\Lambda)\le
 {\cal E}_h=4\Lambda_{\max}\sqrt{\beta/2}\,\omega(h)
 +2\Lambda_{\max}\omega(h)^2.}\tag{F20}
$$
This is a continuum relaxation error; the numerical evaluation of the Green matrix itself requires its own series-tail and arithmetic bounds.

For the budget root choose Lambda_max>Lambda_R(d). By A5–A7 there exists a finite stage n_0 with V_R,n_0(d,0)>d, and by right continuity positive r_0,eta with V_R,n_0(d,r_0)>d+eta. Include those finite contact tests in every covering. Every field passing these checks whose row rms is <=r_0 satisfies the finite norm constraints at that stage, and therefore has target energy >eta. In particular any minimizing field with energy <=eta has rms >r_0. The exact E is strictly negative below the critical root and strictly positive above: a zero above would require a minimizing field with zero row work by testing at the critical root, contradicting A7. F20 ensures E_h has a zero Lambda_h for sufficiently fine covering; continuity and monotonicity plus the positive row rms make the zero unique. Since E_h<=E we have Lambda_h>=Lambda_R. If Eerr<eta, the exact minimizing field at Lambda_h has rms >r_0. Testing it at Lambda_R and using 0<=E(Lambda_h)<=Eerr yields
$$
 \boxed{0\le\Lambda_h-\Lambda_R\le {\cal E}_h/(2r_0^2).}\tag{F21}
$$
The budget error is 2L times this. The repaired checked field has energy <=Eerr at the true critical Lambda_R (its row work is nonnegative). The a posteriori F13–F14 bounds of §7 now apply with Eerr and the positive lower bound for Lambda_R from F21. A strict positive interior exposure excess, or strict row dominance with strict negative inward slopes, is consequently certified after finite refinement: use the derivative bound in fixed cut collars and the exposure bound on the compact remainder. The rate is valid at fixed strict target and on compact ranges with common bounds and positive r_0, not uniformly through the ceiling. Exact exposure ties need not be detected in finite time. This is not the sharp finite-spring-count remainder. No growing Green program or actual remaining reference sign has been evaluated here.


## 14. Exact joint opening and nonnegative-gap screen (F22)

Use the hypotheses and constants of F19. For a translated real fundamental amplitude f_1(y), nonnegativity gives
$$
 |f_1(y)|=2|\langle g\cos(qx)\rangle|\le
 2\|g\|_x\|(\cos(qx))_+\|_x=\|g\|_x
$$
(the negative part of cosine has the same norm). F19's full-segment slope bound gives |f_1(e)|>=F, where F=(B_1-A_1 X)_+ with subscript 1 denoting the entire segment z=1. Indeed integration of f_1'/2 across P yields |f_1(e)| by midpoint oddness whenever the lower bound is positive; otherwise use zero. With r the row rms, R_b=sqrt(beta/2), v=X/sqrt(d), s=1-v² and h=1-(X²+Y²)/d, F14 and A9 imply
$$
 F\le r\le R_b\min(h,\sqrt{jh}),\quad
 h_{\min}=\max\{F/R_b,F^2/(R_b^2j)\}\le h\le s,\quad
 j=\frac{1-d/d_U}{1-d/\Gamma}.
$$
If h_min>s the energy coordinates are infeasible. Set r_max=R_b min(s,sqrt(js)). For feasible coordinates with positive r_max, put
$$
 \eta=\tfrac12(1+\sqrt{1-F^2/(2r_{\max}^2)}).
$$
If F=0 use eta=1, including the r_max=0 limit. The rationalization in §9.2 can be improved: the denominator is at most r+sqrt(r²-f_1(e)²/2)<=2r eta. This follows from |f_1(y)|²>=0 and the endpoint's exact remaining-harmonic squared norm. It does not discard the quadratic chord term: rationalize the two square roots at the required tie threshold before using the linear chord remainder.

The exact maximum of sqrt(s-h) min(h,sqrt(jh)) on [0,s] occurs at
$$
 h_*=\begin{cases}s/2&j\le s/2,\\
 j&s/2<j<2s/3,\\2s/3&j\ge2s/3.\end{cases}
$$
Indeed on h<=j the square is h²(s-h) and on h>=j it is j h(s-h). The function increases to the indicated point and then decreases. Thus the maximum on [h_min,s] is its value at h_c=max(h_min,h_*), and in the unrestricted interval its value is respectively s sqrt(j)/2, j sqrt(s-j), 2s^(3/2)/(3sqrt(3)). This includes the continuous endpoints s=0. A sufficient strict screen is positivity of the two F19 left factors and
$$
 \boxed{(B_z-A_z\sqrt d\,v)(B_{-z}-A_{-z}\sqrt d\,v)
 > C_f\sqrt d\,\eta\sqrt{s-h_c}\min(h_c,\sqrt{j h_c}).}\tag{F22}
$$
Check all feasible v,z in [0,1]. Reflection covers the other half. The cut slopes are strictly inward-negative by the same rationalized linear chord comparison in the limit to each cut. This is an improvement of a sufficient inequality only, not a necessity or a new assumption about the contact topology.

For a closed box of loads and energy coordinates use the upper load in the left and the prefactor, the lower load for the upper j, the lower v for the upper s and the upper v and load for the lower F. The maximum over h is nondecreasing in s,j and nonincreasing in h_min. The eta bound is nondecreasing in r_max and nonincreasing in F. Thus the conservative point bounds in the script cover the whole box, including the case in which actual coordinates are excluded. At an uncertain comparison of the three branches one may use F19's minimum of separate maxima instead.

The [65-digit script](../verification/analytical_validation/positivity_joint_certificate.py) reuses exactly F19's segment-polynomial and error construction, not a new free-root solve. Eight closed rational load subintervals from the F19 endpoints and closed dyadic z,v rectangles certify the following. [Executed output](../verification/analytical_validation/positivity_joint_certificate_results.txt):

| (o,e) mm | strict row endpoint MPa | accepted boxes | excluded infeasible boxes | positive margin floor times 10^14 | A9 budget floor N/mm |
|---|---:|---:|---:|---:|---:|
|20,5|0.019770|4104|0|9034|13389|
|40,10|0.014090|3282|0|113272|1702|

The inherited F17 lower ceiling bounds exceed both new endpoints. All boxes were accepted by strict margin, without needing an infeasible-box exclusion. The necessary budget floors are lower integer floors of the A9 expression, not rounded-to-nearest. Thus every positive fixed target through these endpoints has unique global extreme-pair placement, strict inward cut slopes and the U2 sharp inverse-cube coefficient. The remaining strips are still unresolved; failure of this sufficient screen above the endpoints gives no actual exposure sign.

## 15. Joint rationalization with the endpoint amplitude retained (F23)

Use §14 with $s=1-v^2$, $j=(1-d/d_U)/(1-d/\Gamma)$ and put $a=F^2/(2R_b^2)$. The comparison of the remaining harmonic norms at a putative interior tie uses the sum of the two square roots in §14. Keep the current $h$ in **both** roots. For $p=\min(h,\sqrt{jh})$ the normalized upper bound is
$$
 \frac{\sqrt{s-h}}2\left(p+\sqrt{p^2-a}\right).
$$
Indeed the actual endpoint rms is at most $R_b p$ and the nonfundamental endpoint norm is at most $\sqrt{R_b^2p^2-F^2/2}$. The first square root at the tie threshold is bounded by the endpoint rms. All arguments are nonnegative on the feasible range of F22.

There are two elementary upper bounds obtained by maximizing the two branches separately on their full real domains within $[0,s]$. Write
$$
 h_a=(4s-\sqrt{4s^2-3a})/3,\qquad h_b=s^2/(2s-a/j),
 \qquad T(h,p)=\tfrac12\sqrt{s-h}(p+\sqrt{p^2-a}).
$$
On the linear branch the sign of the logarithmic derivative is the sign of $2(s-h)-\sqrt{h^2-a}$. On the square-root branch it is the sign of $s-h-\sqrt{h(h-a/j)}$. Both are decreasing through zero, giving $h_a,h_b$. With $a=0$ the same formulas hold by continuity. If $s=0$ the maximum is zero. The previous feasibility test ensures $a\le\min(s^2,js)/2$. Thus in F22 it suffices to replace its entire factor following $C_f\sqrt d$ by
$$
 \boxed{\min\{\eta\sqrt{s-h_c}\min(h_c,\sqrt{jh_c}),
 T(h_a,h_a),T(h_b,\sqrt{jh_b})\}.}\tag{F23}
$$
Taking separate maxima can overestimate the required maximum, which is safe for strict exclusion. Each new maximum increases weakly with $s,j$ and decreases weakly with $a$ by comparison of the objective and inclusion of its real domain. For the closed boxes take the same adverse bounds as F22, with lower $a$ computed from the endpoint amplitude lower bound. The displayed stationary points are enclosed by interval operations, not rounded sample locations.

The [65-digit interval check](../verification/analytical_validation/positivity_joint_certificate.py) continues from F22 using eight closed load pieces in each geometry. Its additional run gives

| $(o,e)$ mm | New endpoint MPa | Terminal boxes | Infeasible | Floor of $10^{14}$ times margin | Necessary budget floor N/mm |
|---|---:|---:|---:|---:|---:|
| 20,5 | 0.019790 | 7611 | 0 | 98 | 13615 |
| 40,10 | 0.014120 | 8761 | 0 | 9792 | 1733 |

The [output](../verification/analytical_validation/positivity_joint_certificate_results.txt) records both continuations. F17 and F22 together with F23 prove strict extreme-pair placement, strict inward slopes and the sharp U2 two-row coefficient through these endpoints. Failure of a sufficient test above them cannot certify a transition.

## 16. Exact clipped maximization of the harmonic denominator

In F23 the two separate branch maxima need not occur on the branches that generated them. The loss can be removed in closed form. Retain the F22 feasibility test and all F23 definitions, including $a=F^2/(2R_b^2)$. For $s>0$ let
$$
 l=\min(j,h_a),\qquad b_c=\max(j,h_b),\qquad
 \mathcal T=\max\left\{T(l,l),\
 \begin{cases}T(b_c,\sqrt{j b_c})&j\le s,\\0&j>s.\end{cases}\right\}.
$$
Then the following is sufficient, together with strict positivity of both left factors on feasible coordinates:
$$
 \boxed{(B_z-A_z\sqrt d\,v)(B_{-z}-A_{-z}\sqrt d\,v)>
 C_f\sqrt d\,\mathcal T.}\tag{F24}
$$
Here $T(h,p)=\sqrt{s-h}(p+\sqrt{p^2-a})/2$. If a clipped argument has $p^2<a$, omit that branch. At $s=0$ the maximum is zero. F24 maximizes on the domain of real roots, which is allowed to extend below $h_{\min}$ of F22. It is exact for that relaxed scalar problem, not a necessary exposure criterion.

Indeed on $h\le j$ the first unconstrained peak $h_a$ moves only if it exceeds $j$. On $h\ge j$ the second peak $h_b$ moves only if it is below $j$. This is immediate from the derivative signs proved in F23. A nonexistent first branch can also be retained with the second radical replaced by zero. That choice merely increases the bound. At conservative box endpoints $a\le\min(s^2,js)/2$ by the feasibility test, up to interval rounding, and $j>0$. As a maximum over the real domain the value is nondecreasing in $s,j$ and nonincreasing in $a$: raising $p$ expands the domain and increases the objective. Thus monotonicity is used for the full maximum, without differentiating clipped stationary points. Intersect with the previous bounds by taking the minimum of their upper bounds.

The [interval script](../verification/analytical_validation/positivity_joint_certificate.py) first reproduces F22 and F23. It uses sixteen closed load subdivisions for each new extension, then closed boxes in $z,v$. The lower and upper ends of each stationary interval are clipped separately before evaluating the radicals. The [recorded output](../verification/analytical_validation/positivity_joint_certificate_results.txt) gives

| $(o,e)$ mm | Through $d$ MPa | Accepted | Excluded | Margin floor times $10^{14}$ | A9 floor N/mm |
|---|---:|---:|---:|---:|---:|
| 20,5 | 0.019810 | 26669 | 0 | 203 | 13847 |
| 40,10 | 0.014138 | 22619 | 0 | 3457 | 1751 |

Together with the earlier intervals this gives unique extreme-pair optimality, strict inward slopes and the two-row cubic coefficient from onset through the indicated targets. The physical contact constraints remain on the full overlap. This result does not imply an actual change of support immediately above either bound.

## 17. Fixed counts at onset and a counterexample for two screws

Keep the full cone, common gauges and normalization of manuscript §§2–3, including (5). Here $d=\sigma-\sigma_0\downarrow0$ at **fixed** count. Use total stiffness $K$ and a probability $\lambda$ on the permitted cylinder, so the purchased work is $K\int g^2\,d\lambda$. Assume the isolated fundamental and, for the explicit estimates, the positive trace margins below. All hold in both benchmarks. Put
$$
 v=2y/o-1,\quad P=F/\Delta_0,\quad S=\Sigma/\Sigma_0,\quad
 U_\pm=S\pm P,\qquad
 m^2=(\Delta_0^{-2}+\Sigma_0^{-2})^{-1}.
$$
Here $\Sigma$ is the sum of the same shapes whose difference is $F$. Write $S_c=S(o/2)$.

### 17.1 Exact reduction and a uniform finite-load remainder

For $G=L$ the free gaps are $h(v)+\Re[e^{iqx}(AF+B\Sigma)]$ with $|A|^2+|B|^2=1$ and real affine $h$. Set $z_\pm=B\Sigma_0\pm A\Delta_0$. The endpoint inequalities $h(\pm1)\ge|z_\pm|$ are necessary. They are insufficient. For example $h=1+v$ and amplitude $P+S$ satisfy both endpoint tests. At $y=1$ mm the amplitude exceeds $h$ by more than $0.000082$ and $0.000195$ respectively in the two references. This follows by the [directed calculation](../verification/analytical_validation/article_bounds.py). Convexity of $P$ on $[0,1]$ gives $|P|\le |v|$ by oddness, but on the negative half $P\ge v$, so one cannot infer $S+P\le1+v$.

For $|A|^2+|B|^2=1$, let $Z(v)=AF+B\Sigma$. Given the real tilt $c$, the smallest admissible constant opening is $H(c)=\max_{|v|\le1}(|Z(v)|-cv)$. The corrected minimum work is
$$
 J(\lambda)=\min_{A,B,c}\int
 [H(c)+cv+\Re(e^{iqx}Z(v))]^2\,d\lambda .\tag{F25}
$$
Indeed every gap inside the square is nonnegative, and increasing the constant raises the work. The minimum is compact after a uniform truncation. Write $M=\Delta_0+\Sigma_0$. The choice $c=0$ has work at most $4M^2$, whereas the gap on the permitted interval is at least $(1-\rho)|c|-M$. Thus $|c|\le3M/(1-\rho)$ suffices. This also proves weak continuity of $J$. For quadratic arguments that use only the endpoint constraints, the corresponding minimum is a lower bound on $J$.

Let $K_\lambda$ be the minimum for this fixed probability. For $0<d\le d_U<\Gamma$ and $J>4C^2d$,
$$
 \frac{Ld}{J}\le K_\lambda(d)\le\frac{Ld}{J-4C^2d}.
 \tag{F26}
$$
Use $d_U=0.022$ MPa in both examples. With the constants of §§2–3 evaluated at $\sigma_0+d_U$, take
$$
 C^2=2\left[\frac{b^3}{3D_s}+2A_1^2+
 \frac{1/c_0(2)+1/(3c_1)}{2D_s q^3}\right].
$$
Here $c_0(2)>0$, $2qb\ge1$. In fact on the two-sheet stable complement $f$ put $X^2=(B[f]-\sigma G[f])/L$. Remove the constant and linear Taylor terms at one transverse end of each zero harmonic into the retained affine field. Double integration gives squared trace constant $b^3/(3D_s)$ there. Sum the squared Fourier trace constants for both signs and both sheets by Cauchy–Schwarz, using $\sum_{n\ge2}n^{-3}\le1/4$ by the first term and integral tail. Thus $\|Cf\|_\infty\le C X$ where $Cf$ denotes the gap of $f$.

The lower bound follows by a free test. For sufficiency scale the carrier to $G_{\rm carrier}=L$ (zero carrier already has nonnegative target work). By orthogonality the elastic minus target work divided by $L$ is $X^2-d$. Removing $f$ and adding the constant $CX$ gives a feasible free field with gap differing by at most $2CX$. Thus the full work divided by $L$ is bounded below by
$$
 -d+X^2+(K/L)(\sqrt J-2CX)_+^2
 \ge -d+\frac{KJ}{L+4C^2K}.
$$
This proves (F26) uniformly, including coincident sites. A zero $J$ makes the target impossible. For at most $N$ sites maximize $J$ on the compact simplex of weights and positions, allowing collisions. The same bounds hold with that maximum. They also hold for prescribed equal weights with the corresponding maximum.

### 17.2 Strict lower estimates for the middle layouts

Denote by $\lambda_1$ the middle site and by $\lambda_2$ the equal antipodal pair on the middle line. In both references,
$$
 J(\lambda_1)>m^2(1-S_c)^2,\qquad J(\lambda_2)>m^2 .\tag{F27}
$$
In fact $h(0)\ge(|z_+|+|z_-|)/2\ge\max(\Delta_0|A|,\Sigma_0|B|)\ge m$. Equality throughout would require $\Delta_0|A|=\Sigma_0|B|=m$ and equality in both complex triangle inequalities for $z_++z_-$ and $z_+-z_-$. Thus one endpoint amplitude is zero and the other has modulus $2m$. The affine opening and the amplitude modulus would be $m(1+v)$ and $m|S+P|$, or their reflections. Both possibilities violate §17.1. Compactness and the middle gap bound $(1-S_c)h(0)$ give the first strict inequality. Opposite phases have mean square at least $h(0)^2$, giving the second. These estimates withdraw the earlier equalities. Section 17.5 separately classifies the global maximizers.

### 17.3 Strict comparison at positive loads in the original geometries

Let $K_{2,E}$ restrict at most two sites to the union of the extreme permitted rows and let $K_{2,c}$ use the equal antipodal middle pair. For either benchmark,
$$
 \boxed{\frac{K_{2,c}}{K_{2,E}}\le
 \frac{0.79^2}{1-4C^2d/m^2}<1
 \quad(0<d<(1-0.79^2)m^2/(4C^2)).}\tag{F28}
$$
The quotient is zero if the restricted target is impossible. Use the trial
$$
 g=\Delta_0[1+v/2+(P+S/2)\cos(qx-\theta)] .
$$
Here $G/L=1+(\Delta_0/\Sigma_0)^2/4$. The [shape bounds](../verification/analytical_validation/article_bounds.py) give $P'\ge0.995$ and $|S'|\le0.01$ on $[-1,1]$ by monotonicity of the hyperbolic sums on the positive half. Thus $P+S/2$ increases faster than $1/2$ and lies between $\pm(1+v/2)$ by comparison from the two endpoints. At $v=-1/2$ the amplitude in brackets has modulus below $0.01$. At $v=1/2$ it exceeds $0.98$. Choose cosine $-1$ at the positive site. If both sites occupy one edge, reflect to the negative edge. All sampled gaps are below $0.76\Delta_0<0.79m$. Dividing by the carrier normalization can only improve this bound. Apply the free lower test on the edges and (F26) at the center. These bounds are independent of the two edge weights and phases. In particular the limiting saving relative to the restricted minimum is at least $37.59\%$ in the sense of a lower limit.

The [directed check](../verification/analytical_validation/sparse_onset_certificate.py) gives the following conservative inclusive intervals. The ranges are sufficient and small.

| $(o,e)$ mm | $m^2$ approximately | Strict comparison through $d$ MPa |
|---|---:|---:|
| 20,5 | 0.02141159 | 0.0000053 |
| 40,10 | 0.06012549 | 0.0000149 |

### 17.4 Exactly when finite sites match the relaxed slope

Put $\beta=\mathfrak b$. For any probability on the cylinder,
$$
 J=\beta/2\quad\Longleftrightarrow\quad
 \lambda=\tfrac12\sum_{j=1}^2\lambda_j(dx)\delta_{y_j},
 \qquad \int e^{inqx}d\lambda_j=0\quad(n=1,2;\ j=1,2),
 \tag{F29}
$$
where each $\lambda_j$ is a probability. Always $J\le\beta/2$. Indeed phase averaging the feasible wave $\Delta_0+F\cos(qx-\theta)$ gives $\Delta_0^2+\int F^2d\lambda/2$. Equality requires support on the two extreme levels and constant work in phase, hence zero first moment of the row difference and zero second moment of the row sum.

For completeness apply the signed variation used in [the finite-pitch argument](FINITE_PITCH_CONTACT.md) directly to (F25). Add $s[v\Sigma_0+\Sigma\cos(qx-\theta)]$ to that wave for either sign of small $s$. The endpoint openings still equal the moduli. At zero perturbation the affine opening strictly exceeds the amplitude modulus in the interior and their difference has positive inward derivatives at both ends. The amplitudes stay nonzero near the ends, so continuity in $C^1$ there and uniform convergence on the remaining compact interval preserve feasibility. Geometric work is $L(1+s^2)$. The purchased cross term must vanish identically by stationarity of the quotient. Denote the unnormalized row measures by $\mu_1,\mu_2$ in increasing height. The constant, first and second cosine terms integrate respectively against their difference (far minus near), sum and difference with factors
$$
 \rho\Delta_0\Sigma_0+\Delta_\epsilon\Sigma_\epsilon/2,\quad
 \Delta_0\Sigma_\epsilon+\rho\Delta_\epsilon\Sigma_0,\quad
 \Delta_\epsilon\Sigma_\epsilon/2 .
$$
All are positive. This gives the remaining conditions. Conversely these moments integrate every free squared gap exactly as the equal continuous rows, so manuscript §3 gives equality under (5).

Each row needs at least three sites. The Gram matrix of $1,e^{iqx},e^{2iqx}$ is the identity. With just three sites the weighted evaluation matrix is unitary, forcing equal weights by the row norms and cube-root spacing by row orthogonality. Hence six sites suffice and are minimal, with independent origins. All $N\ge6$ with freely chosen strengths can use regular polygons of at least three sites per row and half the mass per row. With identical positive strengths exactly the even $N\ge6$ can attain this slope. Compactness gives a strict deficit at every excluded fixed count. Sections 21 and 26 determine the maximizing configurations for counts three through five. Matching a slope does not prove exact finite-load optimality.

### 17.5 Global one-site and two-site placement at onset

[Appendix E of the article](../manuscripts/paper-1-review/article.md) proves the exact two-site result in the notation $\chi=(\Delta_0/\Sigma_0)^2$:
$$
 \max_{\#\operatorname{supp}\lambda\le2}J(\lambda)=J(\lambda_2)
 =\frac{\Delta_0^2}{1+\chi\tau^2},\qquad
 \tau=\min_{0\le z\le1}\frac{1+P(z)}{S(z)+z}.
$$
Equation (E1) is a unique scalar root with a sign bracket, so the minimum needs no optimization search. The sole maximizing family has equal strengths on the middle line, a half period apart. This is strictly above the old $m^2$ because $\tau<1$. In this subsection $B(v)=P(v)+\tau S(v)$ and $n_i$ denotes the phase direction at site $i$.

**Localization at small positive increments.** Let $J_2=\Delta_0^2/(1+\chi\tau^2)$ and $\delta=1-J/J_2$. Near the maximizing family the two weights are at least $1/4$ by compactness. Put $X=\max |v_i|$. The one-half trial loses at least $\tau X$ in the farther gap. In the mixed trial the loss at $-x$ is at least
$$
 \tau[x-y+y(B(y)-B(-x))/B(y)]\ge .2x^2,
$$
since $B'>.98$, $B(y)\le1.5$ and either $y\ge x/2$ or $x-y>x/2$. Nonnegative gaps below one lose at least as much in their squares. Hence $X^2=O(\delta)$.

Average the trial with its transverse reflection for the same $e$. Each resulting square is $(1+\tau S(v)e\cdot n)^2+(\tau v+P(v)e\cdot n)^2$, within $O(X^2)$ of the center test. Taking $e$ opposite the direction sum gives $|n_1+n_2|=O(\delta)$, since both projections are $-|n_1+n_2|/2$. Replacing $n_2$ by $-n_1$ now costs $O(\delta)$. In the last quadratic of the proof take $s=1-2w$, available near equal weights. Thus $|2w-1|=O(\sqrt\delta)$. For an exact optimum at positive $d$, or any feasible purchase within $O(d^2)$ of (E2), the free test gives $\delta=O(d)$. Heights and weights therefore deviate by $O(\sqrt d)$ and the angular separation by $O(d)$ in fixed units.

**One site.** The middle line uniquely maximizes the one-site coefficient up to translation. Take a minimizing free field for a middle site in the notation of §19.1, rotating the phase to give $H-S(0)|b|$ there. Necessarily $b\ne0$ since $b=0$ gives a normalized square at least one while even the admissible trial $a=0$, $H=|b|=1$, $D=0$ gives $(1-S(0))^2/\gamma<1$ by the directed bounds. At any nonzero $v$ average the two gaps of this field and its transverse reflection, retaining the same phase. The average $H-S(v)|b|$ is strictly smaller, and both gaps are nonnegative. The smaller gap proves strict loss at that height. [Equation (E3)](../manuscripts/paper-1-review/article.md) gives the exact coefficient with the same scalar root as the two-site problem.

## 18. A stronger continuous-row test by projection on a rigid field

Return to uniform longitudinal stiffness and the hypotheses of F24. Let $u=u_0+f+a r_0$ be the critical extreme-pair field in the normalization of F14, with $r_0$ the constant relative opening. Choose a strip-invisible ceiling minimizer $u_I=u_0+f_I+a_Ir_0$ with the **same carrier phase and amplitude**, as in [A8–A9](ALL_LOAD_PLACEMENT.md). Write $(\cdot,\cdot)_d=(B-\sigma G)/L$ on the stable complement. In the notation of §14,
$$
 \|f\|_d^2=X^2+Y^2=d(1-h),\qquad
 \|f_I\|_d^2=d_I+(d_I-d)G[f_I]/L
 \le d_U\frac{\Gamma-d}{\Gamma-d_U}.
$$
The last step uses the spectral gap at the ceiling and $d<d_I\le d_U<\Gamma$. Test the installed quadratic form on $u+t u_I$ for $t\ge0$. Its constant term vanishes and its linear spring term vanishes as well. The right derivative gives $(f,f_I)_d\ge d$. With $j=(1-d/d_U)/(1-d/\Gamma)$ and $\alpha=(f,f_I)_d/\|f_I\|_d^2$, orthogonal projection therefore gives
$$
 \boxed{0\le\|f-\alpha f_I\|_d^2\le d(j-h),\qquad h\le j.}\tag{F30}
$$
No feasibility of the subtracted field is used. In particular $h\le j$ is a consequence of the cone **addition** test.

The essential gain concerns the chord of the nonfundamental gap $v_{\rm rem}$ in §9.2. On $P$ the nonfundamental part of the gap of $f_I$ is constant, because the total gap there is zero and $u_0$ contributes only a constant and the fundamental. Thus its transverse second derivative vanishes there. Apply §9.2 to the nonfundamental projection of $f-\alpha f_I$, whose squared stable norm is at most the right side of F30 by Fourier orthogonality. Also retain the original estimate using $Y^2$. With $v=X/\sqrt d$ and $s_*=\min(1-v^2,j)$,
$$
 \|\partial_{yy}v_{\rm rem}\|_{L^2(P;L_x^2)}^2
 \le\frac{2d}{D_s a_h}(s_*-h).
$$
The segment bounds for the fundamental still use the original $X$.

Let $p=F/R_b$ as in §14, $\ell=p^2/2$. Positivity and F14 require $p\le h\le s_*$. Discard the coordinate if $p>s_*$. The rationalized denominator is at most $R_b(h+\sqrt{h^2-\ell})$. Hence a sufficient test is positivity of both left factors for all feasible $v,z$ and
$$
 \boxed{
 (B_z-A_z\sqrt d\,v)(B_{-z}-A_{-z}\sqrt d\,v)>
 C_f\sqrt d\,\frac{\sqrt{s_*-H}}2(H+\sqrt{H^2-\ell}),\qquad
 H=\max\left(p,\frac{4s_*-\sqrt{4s_*^2-3\ell}}3\right).
 }\tag{F31}
$$
Indeed for $p<h<s_*$ the logarithmic derivative of the variable factor is $1/\sqrt{h^2-\ell}-1/[2(s_*-h)]$. Its zero gives the smaller quadratic root, with endpoint cases obtained by continuity. This proves the maximum formula, including collapsed intervals. The strict test also gives strict inward slopes by the chord limit. The projected bound discards the entire $h>j$ branch and charges only the remaining energy for bending the nonfundamental gap inside the permitted strip.

For interval verification take upper $s_*$ and lower $p$ before maximizing. This enlarges the admissible interval and increases the objective at each old point. The implementation retains the redundant lower bound $p^2/j$ from F22, which is at most $p$ whenever feasible. The left factors use upper $v,d$ and the right prefactor uses upper $d$. The [certificate](../verification/analytical_validation/projected_chord_certificate.py) uses the directed F19 transfer bounds and closed subdivisions starting at the F24 endpoints.

| $(o,e)$ mm | Through $d$ MPa | Terminal boxes including excluded | Excluded | Margin floor times $10^{14}$ | A9 floor N/mm |
|---|---:|---:|---:|---:|---:|
| 20,5 | 0.019945 | 3341 | 96 | 3151 | 15637 |
| 40,10 | 0.014330 | 3067 | 64 | 40904 | 1973 |

Each extension uses 32 closed load intervals. The last column is a lower bound at the right endpoint. The test gives the same strict continuous-row conclusions as F24 through these larger increments. It does not locate a transition.

## 19. Three to five sites at onset

Use §17 in either reference geometry with freely chosen positive strengths. Call a row balanced if its conditional first Fourier moment is zero. Here each distinct transverse coordinate defines a row. Denote the largest $J/\Delta_0^2$ with at most $n$ sites and every row balanced by $R_n$. **Balance is a restriction** for these counts. It follows from F29 at the relaxed slope, which is unattainable here. It cannot be inferred just from symmetry of the plates.

### 19.1 Tests and the middle row

Put $r=\rho=1/2$, $p=P(r)$, $s=S(r)$, $\gamma=(\Delta_0/\Sigma_0)^2$, using $v$ as argument. Represent a free gap divided by $\Delta_0$ by
$$
 H+vD+P(v)a\cdot n+S(v)b\cdot n,\qquad n=(\cos qx,\sin qx),
 \quad G/L=|a|^2+\gamma |b|^2 .
$$
The least endpoint openings give $H\pm D=|a\pm b|$, hence
$H^2+D^2=|a|^2+|b|^2$, $HD=a\cdot b$, $D^2\le |b|^2$.
For the endpoint calculation take a unit $a$ and $b=t a$, $|t|\le1$. Then $H=1,D=t$. An upper test on the physical cone also needs the interior check below. On a balanced row the squared work is
$$
 (1+vt)^2+(P(v)+S(v)t)^2\,a^T Q a,\qquad Q=\mathbb E(nn^T).
 \tag{F32}
$$
Divide by $1+\gamma t^2$ to form the quotient. For a fixed trial direction the same expression follows for arbitrary weights by averaging the two opposite carrier phases. In weighted upper tests below we combine the numerator **minus** the proposed value times its denominator.

**Full-overlap lemma for the upper tests.** Normalize $|a|=1$. If $|b|\le.6$, the endpoint interpolant is feasible on the whole physical interval. Indeed $1\le H\le1.6$, $|D|\le|b|$ and
$$
 (H+vD)^2-|va+b|^2=(1-v^2)(1-D^2).
$$
Thus $H+vD-|va+b|\ge .2(1-v^2)$ by division by the sum, at most $3.2$. The [whole-overlap check](../verification/analytical_validation/whole_overlap.py) gives $P''(1)<.04$ and $S''(1)<.01$. Positive hyperbolic coefficients and parity bound the absolute curvatures everywhere by these values. Linear interpolation with endpoints $\pm1$ gives
$$
 |P-v|+|b||S-1|\le(.04+.6\cdot.01)(1-v^2)/2 .
$$
This proves the claim including nonparallel vectors. For arbitrary $b$ the endpoint interpolant need not dominate the modulus. In lower bounds for balanced rows one may still decrease the affine opening to that interpolant. Use cancellation of the linear oscillatory term, so only the nonnegative affine square decreases. For unbalanced rows use the actual opening unless feasibility has been proved.

**Dependency check.** The following list covers the uses of the endpoint construction in §§19–22.

* F32 with $t=-v,-.15$ or small $t$, F33 with $x<.335$, F34 with $x,y<.35$, the identical test $-.4$ and F35 with $|t|\le\sqrt{.002}$ satisfy the lemma. The matching lower arguments in §§19.1–19.4 are balanced. The inequality for the mean square follows by substituting $H^2=|a|^2+|b|^2-D^2$ and $D^2\le|b|^2$.
* Section 19.6 uses the full maximum, including $|v|>.5$. F36 in §20 works with the physical stable and invisible fields and Hilbert projections. It never uses the endpoint trial.
* F37 in §21.1 uses $T\le.5/.997$ and $t=\sqrt E\le.5$ even in the nonparallel average. In §21.2 the 12 NEAR boxes use $25|b|^2\le4|a|^2$ before rounding. Rounding the two opening endpoints upwards preserves feasibility. All 10 FAR boxes of F38 and 36 FIVE boxes of F40 have $|t|\le.4$. The check reads the integer lists themselves. Scalar and angular boxes in these estimates bound the values of actual trials. The arbitrary coefficient combinations used for bounding need not themselves represent plate shapes.
* The F39 tests use $|t|\le x+d_t k$ with $d_t<.1$ and $x\le.4$ in all three branches. The perpendicular five-site trial uses $y<.35$. For F41, $|t|=u\le.5$ or at $a=r$ one uses $0<C\le.25$, $E\ge.6(.24)^2+.1+.3(.997)^2-.001(1.026)>.43$, hence $C/E<.6$. The same trial is retained when reducing $a$. The lower argument is balanced. The later F43 lower bound uses monotonicity of its quadratic correction in the actual endpoint openings, without replacing the gap at an unbalanced site.

These verifications discharge the interior-contact condition for these tests. They do not extend the endpoint rule to all carriers, including the inadmissible trial in §17.1.

A single level always gives at most one. Indeed reflect to $v\ge0$, use $t=-v$ and $|P-vS|\le v$. Strict inequality holds off center. Three balanced sites must occupy one level. A regular triangle at the center gives $H^2+S_c^2|b|^2/2\ge |a|^2+\gamma |b|^2$. Thus $R_3=1$. More generally at the center with zero first moment, equality of the minimum to one is equivalent to $S_c^2 Q\succeq\gamma I$. Necessity follows by taking a small $b$ parallel to $a$ along a least eigenvector.

Four or five balanced sites have at most two levels. If both are in one closed half, reflect to $v\ge0$ and average over all directions at $t=-0.15$. The numerator is bounded above by $(1-0.15v)^2+(v^2+0.15^2)/2<1.04$ by convexity and the endpoints. Otherwise label the levels by their signs. A balanced two-site row is necessarily an equally weighted antipodal pair. Its matrix $Q$ projects onto the pair axis.

### 19.2 Four sites

Take the smaller root $R=R_4$ and the positive $x=x_4$ given by
$$
 (1+p^2/2-R)(r^2+s^2/2-\gamma R)=p^2s^2/4,\qquad
 x=\frac{ps}{2(r^2+s^2/2-\gamma R)} .
 \tag{F33}
$$
Two antipodal pairs on the extreme levels with perpendicular axes and half the mass each attain this number. Indeed the mean part is $H^2+r^2D^2\ge |a|^2+r^2|b|^2$. The oscillating part in the two axes is $[(pa_1+sb_1)^2+(-pa_2+sb_2)^2]/2$. After subtracting $R(|a|^2+\gamma |b|^2)$ both two-by-two blocks are positive semidefinite with determinant zero. Equality occurs along axis one at $t=-x$.

For arbitrary pair axes, test perpendicular to the negative pair at $t=-x$ and perpendicular to the positive pair at $t=x$. If either $|v|\le0.17$, a single test perpendicular to the other pair at $t=0$ gives at most $1+0.17^2<R$. Otherwise averaging the two tests bounds each row contribution at $u=|v|$ by
$$
 1+u^2 x^2+(P(u)-S(u)x)^2/2 .
$$
It is convex, strictly below $R(1+\gamma x^2)$ at $0.17$ and equal therewith at $r$ by F33. This proves the upper bound with free levels and axes.

### 19.3 Five sites

Reflect so that the three-site row is positive and the pair negative. The four-site case is already covered. Use coordinates with axis two along the pair. The following equations determine a design attaining $R=R_5$. Set
$$
 A=r^2+s^2 c-\gamma R,\qquad E=r^2+s^2(1-c)-\gamma R.
$$
Choose the certified root of
$$
 \begin{aligned}
 Ax&=r(2w-1)+ps c,&
 Ey&=-r(2w-1)-ps(2w-1-c),\\
 \lambda r x&=(1-\lambda)(r+ps)y,&
 \lambda(p-sx)^2&=(1-\lambda)(p+sy)^2,\\
 R&=1+c p^2-Ax^2,&
 R&=1+(1-c)p^2-Ey^2 .
 \end{aligned}\tag{F34}
$$
Here $0<c<w<1$, $0<x,y,\lambda<1$, $A,E>0$. Put the levels at $\pm r$. Assign mass $1-w$ to the pair and $w$ to a balanced triangle with $Q=\operatorname{diag}(c/w,1-c/w)$. Explicitly, with $k=c/w$, take directions $(1,0),(-k,\pm\sqrt{1-k^2})$ with conditional masses $k/(1+k),1/[2(1+k)],1/[2(1+k)]$.

For this design the mean work is at least $|a|^2+r^2|b|^2+2r(2w-1)a\cdot b$ by §19.1. Adding the oscillatory terms and subtracting the proposed quotient times the normalization leaves a lower bound
$$
 A(b_1+x a_1)^2+E(b_2-y a_2)^2 .
$$
The two axial tests with $t=-x,y$ respectively are tight. This proves attainability against all complex phases and affine tilts.

For the reverse bound combine those axial tests with weights $\lambda,1-\lambda$. Write
$$
 M(v)=\lambda(1-vx)^2+(1-\lambda)(1+vy)^2,\quad
 T=R[1+\gamma(\lambda x^2+(1-\lambda)y^2)].
$$
For the pair the combined numerator is $M(v)+(1-\lambda)(P+Sy)^2$. For the triangle it is bounded by
$M(v)+\max\{\lambda(P-Sx)^2,(1-\lambda)(P+Sy)^2\}$ since the diagonal entries of $Q$ sum to one. At $v=r$ the two alternatives coincide by F34. At the prescribed extreme levels the combined work is independent of $c,w$ for fixed tests. Indeed the coefficients of $c,w$ vanish by the middle equations of F34. Its value is $T$ by tightness, hence each endpoint row separately gives $T$. At zero all three alternatives are strictly below $T$. Convexity on each half now proves the upper bound for arbitrary allowed heights. In particular this proof permits an arbitrary triangle covariance in the upper tests.

### 19.4 Certification of the algebraic branch

On $|v|\le r$, $P'\ge0.98$, $|S'|,|S''|\le0.01$ by the hyperbolic sums, with minima of $P'$ at zero and maxima of the absolute derivatives of $S$ at the ends. Also $|P''|\le (o r_+/2)^2 |P|\le0.02$ by the positive sinh expansion, with $r_+$ from manuscript (4). Thus each $(P+tS)^2$ used above is convex since $(P'+tS')^2\ge0.97^2$ while $|(P+tS)(P''+tS'')|\le1.5(0.03)$.

The [directed script](../verification/analytical_validation/balanced_rows_certificate.py) encloses the roots by a fixed point check. For system $F$, printed parameters as specified by the shape formulas, numerical center $z$, rounded preconditioner $B$ and box $X=z+[-10^{-18},10^{-18}]^n$, it checks in each coordinate
$$
 |(BF(z))_i|+10^{-18}\sum_j |(I-BF'(X))_{ij}|<10^{-18}.
$$
Thus $I-BF$ maps the box strictly inside itself and contracts. The derivative estimate also forces $B$ invertible. Global uniqueness of polynomial roots is unnecessary because the primal and upper tests agree.

| $(o,e)$ mm | $R_4$ | $R_5$ | $w$ | $c$ |
|---|---:|---:|---:|---:|
| 20,5 | 1.04161543 | 1.06727954 | 0.41922023 | 0.30778310 |
| 40,10 | 1.04146623 | 1.06699370 | 0.41944731 | 0.30794232 |

Values are rounded. By F26 the corresponding balanced minimum budgets are $Ld/(\Delta_0^2 R_n)+O(d^2)$ as $d\downarrow0$. These constructions also bound unrestricted costs from above.

**Identical screws give a different comparison.** For five identical screws split between two balanced extreme rows, the three equal vectors on one row summing to zero must form an equilateral triangle (the sum of each pair has length one). The other row is an antipodal pair. Reflect the triangle to the positive side and take $a$ perpendicular to the pair, $t=-0.4$. Regardless of the relative origin, F32 gives numerator
$$
 0.6(1-0.4r)^2+0.4(1+0.4r)^2+0.3(p-0.4s)^2
 =0.96+0.3(p-0.4s)^2<0.964.
$$
The denominator is at least one. A regular pentagon at the middle level gives exactly one by §19.1. Thus the pentagon strictly beats every such split for $0<d<0.036\Delta_0^2/(4C^2)$ by F26. With $C^2<378$ from the [sparse check](../verification/analytical_validation/sparse_onset_certificate.py), this includes $d\le5\cdot10^{-7}$ and $d\le1.4\cdot10^{-6}$ MPa respectively. The comparison neither assumes optimality of the pentagon nor covers arbitrary unbalanced splits.

### 19.5 An explicit deficit without balance

For any probability supported on at most five sites in either benchmark,
$$
 \boxed{\frac{J}{\Delta_0^2}<1+\frac{p^2}2-0.002.}\tag{F35}
$$
This bound is conservative. It implies a cost lower bound by F26 at every positive increment, even outside the asymptotic range of its upper estimate, since the free test always applies.

Write $D_0=1+p^2/2-J/\Delta_0^2$. Suppose $0<D_0\le0.002$ (zero is already excluded by F29). For a phase $\theta$ put $c_\theta=\cos(qx-\theta)$, $U=1+Pc_\theta$, $V=v+Sc_\theta$, and use $\mathbb E$ for the site average and brackets for the phase average. Then $q_0=\mathbb E U^2-J/\Delta_0^2\ge0$, with $[q_0]\le D_0$ and $\mathbb E(p^2-P^2)\le2D_0$. Testing both signs of $t=\sqrt{D_0}$ in F32 before averaging gives
$$
 [|\mathbb E UV|]\le\frac{D_0+t^2(r^2+1/2)}{2t}
 =0.875\sqrt{D_0}.
$$
This uses $r^2=1/4$ and drops the favorable denominator correction.

Assign each site to the nearest extreme level, with ties assigned individually to one side. Write $\eta=\pm1$ for the assigned sign. By convexity of $P$ on the positive half and the shape bounds above,
$$
 \mathbb E|P-\eta p|\le 2D_0/p,\qquad
 \mathbb E|v-\eta r|\le 2rD_0/p^2,\qquad
 \mathbb E|S-s|\le0.01\,\mathbb E|v-\eta r|.
$$
Since $|U|,|V|\le1.5$, the phase mean absolute cross term after moving the sites is bounded by $C=0.875\sqrt{D_0}+13D_0$. Let $M_n^\pm$ denote the unnormalized Fourier moments on the assigned levels. The constant coefficient of the moved cross term has multiplier $r+ps/2$ on the mass difference. Its first and second complex Fourier coefficients have multipliers $(s+rp)/2$ and $ps/4$ on the first sum and second difference, respectively. Thus both masses are at least $(1-2C)/2$, the first sum has modulus at most $2C/s$ and the second difference at most $4C/(ps)$.

The first and second Fourier coefficients of the original $q_0$ have moduli at most $D_0$. They are the moments of $P$ and $P^2/4$ up to conjugation. Moving to the extreme levels therefore bounds the first difference by $5.1D_0/p$ and the second sum by $6D_0/p^2$. Consequently on either row
$$
 |M_1^\pm|\le m_1=(2C/s+5.1D_0/p)/2,\qquad
 |M_2^\pm|\le m_2=(4C/(ps)+6D_0/p^2)/2 .
$$
At $D_0=0.002$, $p\ge0.49$, $s\ge0.99$, direct substitution gives $(1-2C)/2>\max(2m_1,m_1+m_2)$ and smaller deficits only improve the inequality. Each three-by-three Gram matrix in F29 is strictly diagonally dominant. Both have rank three, impossible with five sites. This proves F35. The same estimates imply $2C\ge1/N$ for odd equal counts in this small-deficit range by the integer imbalance alone.

### 19.6 Unrestricted coefficients by a convergent algebraic construction

Use the full contact interval for both the trial and the polynomial approximation.

Use (F25), rescaling the gap by $\Delta_0$. With $\gamma=(\Delta_0/\Sigma_0)^2$ and $M=1+1/\sqrt\gamma$, take unit carrier variables $a,b'$ and amplitude $P a+S b'/\sqrt\gamma$ as a real two-vector. Bound the scaled tilt by a fixed rational $T>3M/(1-\rho)$. Approximate the two scalar coefficients uniformly by rational polynomials so the vector error is at most $\eta\le1$. Keep the full maximum over $[-1,1]$ in $H(c)$, using the polynomial vector there too. The reverse triangle inequality bounds the opening correction error by $\eta$, hence the gap error by $2\eta$ and the squared gap error by $2\eta(4M+4T+2)$. Choose $\eta$ so this is below $2^{-j}$. The graph of the maximum is semialgebraic by universal domination and attainment, using a nonnegative square root. Use positive hyperbolic sums as in §19.4. For a term with coefficient $c$ and scaled rate $k=o r_\pm/2$ bound the degree $m$ truncation error by $|c|e^k k^{m+1}/(m+1)!$ on the full interval. Include $1/\sqrt\gamma$ in the second coefficient function before rounding. Refine the isolated eigenvalue bracket as needed. Compute the algebraic endpoint $v_j$ of the set of thresholds attained by **some** $N$ nonnegative weights summing to one, heights $|v_i|\le r$ and unit directions $n_i$, **for every** unit carrier $(a,b')$ and every $|c|\le T$, with the polynomial maximum imposed as above. The inequality is the approximating weighted squared gap at least the threshold. This is real polynomial quantifier elimination on compact sets, with no angular mesh. Then
$$
 |v_j-V_N|\le2^{-j},\qquad
 V_N=v_1+\sum_{j\ge1}(v_{j+1}-v_j).
$$
The series is absolutely convergent, and an attaining design of the $j$th problem has true normalized deficit from $V_N$ at most $2^{1-j}$. The set of exact optimizers is the set of subsequential limits of designs within $2^{1-j}$ of the approximate optimum, by compactness, continuity and the same uniform bound. This construction establishes convergence only. No large elimination was executed. Sections 21–22 give sharper results at counts three through five.

## 20. Coupling a segment slope to the invisible field

The same stable correction must produce both the adverse segment slope and the rigid cross work in F30. Normalize $u=f/\sqrt d$, $u_I'=f_I/\sqrt d$ in the stable norm of §18. Then
$$
 \|u\|^2=1-h,\quad (u,u_I')\ge1,\quad \|u_I'\|^2\le D_*=(1-j)^{-1}.
$$
For a given $z$ take the two segments of F19 and the full segment. Let $L_i$ be the signed fundamental correction to the scaled segment slope (the segment mean of half the derivative times $w$), oriented so the free slope $B_i$ is positive. Let $A_i$ be an upper bound for its stable dual norm. Full invisibility gives $L_i(f_I)=-B_i$. Choose a unit representer $e_i$ for $-L_i/A_i$, adding an orthogonal dummy component if necessary. Original fields have zero dummy components. Then
$$
 v=\max(0,\max_i (u,e_i))\le1,\qquad
 (u_I',e_i)=p_i=B_i/(A_i\sqrt d).
$$
The same lower bounds $B_i-A_i\sqrt d\,v$ hold as in F31, including the one used in $F$. Here $v$ is the maximum normalized adverse observation, replacing the previous fundamental norm ratio.

If $v>0$ choose an attaining index $i$. Remove $v e_i$ from $u$. The residual has inner product at least $1-vp_i$ with $u_I'-p_i e_i$, whose squared norm is at most $D_*-p_i^2$. Bessel's inequality therefore leaves at most
$$
 \boxed{s_i-h,\qquad s_i=1-v^2-\frac{(1-vp_i)_+^2}{D_*-p_i^2}}\tag{F36}
$$
after projecting out both directions. A zero denominator permits only a nonpositive residual requirement and then no second deduction is necessary. The nonfundamental gap curvature on the permitted interval is unchanged by both projections. Indeed $e_i$ is purely fundamental apart from the dummy component, and $u_I'$ contributes zero such curvature by §18. This proves F31 with $s_*=\min(j,\max_i s_i)$, or $s_*=j$ at $v=0$. A negative upper energy or $p>s_*$ in the notation of §18 excludes the coordinate.

In the [joint certificate](../verification/analytical_validation/projected_chord_certificate.py) each of ten closed load intervals uses 32 fixed $z$ intervals. The three $A_i$ are fixed over each such box before bisecting $v$, so the definition of $v$ is unchanged across its subdivisions. The exact $B_i$ are enclosed using the F19 polynomial and the positive tail bounded by $w\,10^{-12}$ (the script checks the first coefficient times the exponential remainder). Upper bounds on $D_*-p_i^2$ and lower bounds on $(1-vp_i)_+$ give upper bounds on $s_i$. If their denominator bound is nonpositive the code drops the deduction. Boxes touching zero retain the F30 bound. All remaining maximizations and strict slope tests follow §18.

| $(o,e)$ mm | Through $d$ MPa | Terminal boxes | Excluded | Margin floor times $10^{14}$ | A9 floor N/mm |
|---|---:|---:|---:|---:|---:|
| 20,5 | 0.020055 | 9675 | 1074 | 2251 | 17452 |
| 40,10 | 0.014470 | 8911 | 704 | 22802 | 2169 |

This extension starts at the two F31 endpoints and proves strict continuous extreme-pair optimality through the new thresholds. The sufficient test gives no converse above them.

## 21. Global three- and four-site optima without row balance

Use the two geometries, normalization, frictionless cone, affine freedoms and limits of §§17 and 19. All the statements here concern the coefficient at fixed count as $d\downarrow0$. Write $\mathcal V_N=\max J/\Delta_0^2$ over arbitrary probabilities on at most $N$ sites. Then
$$
 \boxed{\mathcal V_3=1,\qquad \mathcal V_4=R_4.}\tag{F37}
$$
Both values are attained with identical connectors. The respective layouts are a regular triangle in phase on the middle line and two extreme antipodal pairs in quadrature. Every maximizing triple is centered, and the regular triangle is unique for three identical connectors up to translation and permutation. The second is unique even allowing variable weights, up to the elementary symmetries.

Here and below $n$ denotes the unit longitudinal phase vector. Rotate or reflect all phases freely. Reflection of the transverse coordinate is also allowed (replace $a$ by $-a$ in §19.1). We use
$$
 .995|v|\le |P(v)|\le |v|,\qquad .997\le S(v)\le1 .
$$
Indeed $P$ is odd, convex on the positive half with $P(1)=1$, and $S$ is even increasing there with $S(1)=1$. The bounds at zero on $P',S$ are checked in the [rational certificate](../verification/analytical_validation/free_sites_certificate.py) using the positive series of §19.4. In particular $P/S$ is increasing. The weaker constants .98 and .99 often suffice.

### 21.1 Three sites

The lower bound is §19.1. We can assume positive weights by the two-site result. In one closed half order $0\le v_1\le v_2\le v_3$. Take $b=-Ta$, $T=P(v_2)/S(v_2)$, $|a|=1$, $a\perp n_1$ and $a\cdot n_3\le0$. All gaps are at most one. The denominator gives strict improvement over the trial value one if $T>0$. If $v_2=0<v_3$ simply take $b=0,a=-n_3$. At the center equality requires $\mathbb E n=0$ by differentiating the parallel trial at zero for each $a$. For equal weights this forces the regular triangle.

Otherwise order after reflection as $-x<0\le y\le z$, $z>0$. Suppose the quotient minimum is at least one. For any unit $a$, put $c_i=a\cdot n_i$ and $E=\mathbb E(Pc)^2$ (expectation of the square). Then
$$
 2|\mathbb E(Pc)|\le E,\qquad |\mathbb E(Sn)|\le(21/8)\sqrt E .
$$
The first test uses $\pm a,b=0$. For the second average the tests with opposite $a$ and the same $b$ opposing $\mathbb E(Sn)$, $|b|=t$. Here $H$ stays fixed and $D$ changes sign. The mean numerator is at most
$1+2t^2-2t|\mathbb E(Sn)|+(\sqrt E+t/2)^2$
by $H\ge1$, §19.1 and the triangle inequality. Use $t=\sqrt E$ or pass to zero. If $y=0$, taking $a\perp n_1$ with either sign in the first bound forces $a\cdot n_3=0$. Now $E=0$ and all directions must be collinear by the second bound.

For $y>0$ put $T=P(y)/S(y)$ and prescribe
$$
 a\cdot n_1=k=\frac{xT}{P(x)+S(x)T}\le T/.98<.53,\qquad
 a\cdot n_3=k\cos\alpha-\sqrt{1-k^2}|\sin\alpha|,
$$
where $\alpha$ separates $n_1,n_3$. With $b=-Ta$ the first gap is one, the second at most one. The last must exceed one because the denominator exceeds one. Thus $P(z)-S(z)T>0$ and $a\cdot n_3>zT/(P(z)-S(z)T)\ge T$. Comparison with $k$ yields
$$
 .02\ge P(z)/z-P(x)/x>T(S(x)/x+S(z)/z).
$$
Consequently $T<.021z<.011$, $\cos\alpha>.999$ and $|\sin\alpha|<.022T$ by the formula for the projection.

Now **reset** $a\perp n_1$. We have $\sqrt E<.012$, hence $|\mathbb E(Sn)|<.032$. Write $w_i$ for site weights. Projection on $n_1$ gives $.989(1-w_2)-w_2<.032$, and the reverse triangle inequality gives $.99w_2-(1-w_2)<.032$. Thus $.46<w_2<.53$ and $n_1\cdot n_2<-.75$. Testing separately with $a=n_1,b=0$ bounds the three gaps by $1,1-.75P(y),1+P(z)$ respectively. Squaring gives $w_2P(y)\le2w_3P(z)$.

If $E>0$, the two terms $w_i P(v_i)c_i$ for $i=2,3$ have opposite signs and absolute ratio in $[3/5,5/3]$ by $2|\mathbb E(Pc)|\le E\le\mathbb E|Pc|/2$. Therefore
$$
 \begin{aligned}
 E &\le w_2 c_2^2 P(y)[P(y)+(50/9)P(z)]<.031 w_2 c_2^2,\\
 |\mathbb E(Sn)|&\ge [.99-(5/3)P(y)/P(z)]w_2|c_2|>.95 w_2|c_2|.
 \end{aligned}
$$
These contradict the second moment test since $.95^2(.46)>(21/8)^2(.031)$. Hence $E=0$. In every remaining mixed case the perpendicular test gives exactly one and the three vectors are collinear with $\mathbb E(Sn)=0$. Write $n_i=\sigma_i n$ with $\sigma_i=\pm1$. Stationarity at the perpendicular test, varying the angle and then using $b=t a$ with perpendicular $a$, implies
$\mathbb E(\sigma P)=\mathbb E v=0$.
Since $\mathbb E(\sigma S)=0$, the singleton sign must have $P/S$ equal to the positive weighted average of the other two ratios. Strict monotonicity forces the singleton to be the middle index and excludes tied heights in this mixed case. Orient $n$ so that only $\sigma_2=-1$. Then $w_2>.49$ and
$$
 2 w_2P(y)=\mathbb E P\le .005\,\mathbb E|v|\le.0025 ,
$$
so $y<.0026$. For small $t>0$ take unit $a$ with $a\cdot n=-t$ and $b=ta$. The gaps are $1+t(v-\sigma P)-t^2\sigma S$ with mean one. Their mean square is
$1+t^2\mathbb E(v-\sigma P)^2+O(t^3)$.
But $|v-\sigma P|\le.0052$ on all three sites, and $.0052^2<.00004<\gamma$ in both examples. This contradicts the hypothesized minimum. Thus all optimizers lie on the middle line and are characterized exactly by $\mathbb E n=0$ and $S_c^2 Q\succeq\gamma I$ as in §19.1.

### 21.2 Four sites meeting the middle strip

The following upper tests average **fields**. A positive combination of gap squares less than a target times the corresponding combination of normalizations at every site implies that some tested field beats the target for any distribution of stiffness.

For a two-against-two split let $h=\min|v_i|$. If $h\le.15$, reflect to place a nearest site at $-h$, the other negative-side site at phase zero, and the phase of the nearest in $[0,\pi]$. The two remaining sites have $v\in[h,.5]$. Zeros may be assigned either way. For only one site on the negative side set $h=0$ and use just the phase-zero and positive-side tests below, allowing three positive-side sites. The same-half case follows directly by the direction average in §19.1.

Here is a finite rational proof of a strict bound $1.04145<R_4$. The list NEAR in the certificate gives one witness for each of three successive $h$ intervals with endpoints $0,.08,.13,.15$ and four successive phase sectors of width $\pi/4$. Each row is $(a_x,a_y,b_x,b_y,\text{weight})$ in units of $10^{-8}$. Divide the weighted sum of squares by the sum of weighted $|a|^2$, discarding the positive $\gamma$ term. Round both $|a\pm b|$ up as specified in the code. This increases nonnegative gaps. For a box $[l,u]$ of $h$, test

* $v\in[-.5,-l]$ at phase zero,
* $v\in[-u,-l]$ in the indicated sector,
* $v\in[l,.5]$ on the full circle.

Substitute $P=v\kappa$ with $\kappa\in[.995,1]$, $S\in[.997,1]$. Separate convexity of the sum of squares reduces all three scalar intervals to their endpoints. As a function of $n=(X,Y)$ the result is
$A+2BX+2CY+DX^2+2EXY+FY^2$.
The absolute second angular derivative is at most
$2|B|+2|C|+2|D-F|+4|E|$.
Within each octant use rays $(80,i)$ for $0\le i\le80$ with the indicated coordinate swaps and signs. Angular step is at most $1/80$ by the derivative of arctangent. Add the derivative bound divided by $8(80)^2$ by linear interpolation. The only square root in an endpoint evaluation multiplies a signed linear term and is rounded outwards. The largest certified bound is below $1.03991$. Thus this calculation covers entire arcs and boxes. Linear programming served only to find trial lists, and no optimizer output is assumed correct.

### 21.3 Separated pairs and cancellation of the row weights

Now both pairs have $|v|\in[.15,r]$. For either pair reflect to make it negative. Choose a unit bisector $e$ with $n_i\cdot e=k\in[0,1]$ at both sites (a normal for antipodes). Put $c=n\cdot e$. Let $g$ be affine with $g(.15)=.076,\ g(r)=.3195$. We construct a probability on parallel trials and a positive or zero multiplier $m$ such that the mean squared gap minus $R_4$ times the mean denominator is bounded by
$$
 \begin{cases}
 +m g(|v|)&\text{on the chosen pair},\\
 -m g(|v|)&\text{on the other pair}.
 \end{cases}\tag{F38}
$$
For $k\ge.065$ the inequalities are strict. Indeed FAR lists intervals in thousandths, $m$ in units of $10^{-8}$ and trials $(u,1000t,\text{mass})$ normalized by their total mass. Use $a=u e$ for $u=\pm1$, or equal opposite perpendicular directions for $u=0$, always $b=ta$. With $X=1+vt,Y=P+St$ the average for one row of the list is
$$
 X^2+2uXYc+Y^2[u^2c^2+(1-u^2)(1-c^2)] .
$$
Apply the same separate convexity bound including the affine correction, and maximize the quadratic exactly on the specified $k$ interval or on $[-1,1]$ for the other pair. Even dropping the $\gamma$ term the corrected maximum is below $1.04108$ across all ten boxes.

### 21.4 Closing the antipodal limit

For $0\le k\le.065$ put $x=x_4,\mu=.42$, and choose
$$
 d_t=\frac{\mu(1-rx)(p-sx)}{s(1-rx)+r(p-sx)},\qquad
 a=u e,\quad t=-x-u d_t k,\quad
 \Pr(u=\pm1)=(1\pm\mu k)/2 .
$$
To check the test put $A=1-vx,B=P-Sx$. The averaged square is exactly
$$
 \begin{aligned}
 Q(v,c)&=X^2+Y^2+2\mu kXY,\\
 X&=A-d_t kSc,\qquad Y=Bc-vd_t k .
 \end{aligned}\tag{F39}
$$
The mean denominator grows from $1+\gamma x^2$ by $\gamma k^2(d_t^2+2\mu x d_t)$. At $v=r$ the linear coefficient vanishes by construction. The difference from $A^2+B^2c^2$ divided by $k^2$ for $k>0$ is
$$
 d_t^2(r^2+s^2c^2)-2\mu d_t(rA+sBc^2)+2\mu r d_t^2 s k c .
$$
It is strictly negative by replacing the last $c$ by one and checking $c^2=0,1$. At $v=-r,c=k$ the difference from $A^2$ divided by $k^2$ is
$$
 B^2+2[\mu AB-d_t(sA-rB)]+d_t^2 r^2+2\mu d_t rA
 +k^2(d_t^2s^2-2\mu d_t sB-2\mu r d_t^2s).
$$
This too is strictly negative. The interval checks in function `tilted` use the root boxes verified separately by rational central differences (the equations are at most quadratic in each variable) and the contraction test of §19.4.

Take $m=((1+rx)^2-R_4(1+\gamma x^2))/.3195$. At $k=0$ the extreme-site bounds follow from F33, since the two limiting worst squares sum to $2R_4(1+\gamma x^2)$. At $|v|=.15$ F38 holds strictly by the same script. For positive $v$ check just $c=\pm1$ by convexity in $c$. For negative $v$ take $c=k$. Along each resulting segment the individual squares are strictly convex in $v$. Indeed the absolute first derivative of each gap is greater than $.25$ by $|t|\in(.325,.34)$ and §19.4, while the gap times the absolute second derivative is at most $2.1(.02+.34\cdot.01)<.25^2$. This proves F38 on the whole interval.

Now apply F38 in both orientations. If a multiplier is zero that test already gives a strict bound. Otherwise weight each test by the other multiplier. The two right sides cancel separately at **each** site, regardless of the purchased masses. Equality requires both $k=0$, all sites extreme and $|c|=1$ across pairs. Hence the axes are perpendicular. F38 in both orientations then forces equal row masses. Both signs of each trial have to be tight, so their difference forces equal masses within the opposite pair since $p-sx>0$. Attainment was proved in §19.2. By compactness in F25–F26, every sequence optimal to first order approaches this orbit.

## 22. What a fifth site can change

### 22.1 Variable weights and arbitrary phases

Order the sites by signed $v$ and reflect to put the median $v_{(3)}\ge0$. In the two-against-three case the negative pair defines $k$ as before. For both examples
$$
 \boxed{\begin{aligned}
 R_5\le\mathcal V_5&<1.07151,\\
 \max_{|v_{(3)}|\ge.045}J/\Delta_0^2&=R_5,\\
 J/\Delta_0^2>R_5\quad&\Longrightarrow\quad
 0\le v_{(3)}<.045,\qquad .395<k<.755 .
 \end{aligned}}\tag{F40}
$$
The last line uses the reflected ordering. A zero can be assigned to either closed half. In particular the optimum on the two extreme rows is now exact with unrestricted phases and masses. The small median condition means a site within $.0225o$ of the midline. A bound on the median does not fix the other four heights.

To prove this, use the one-half bound of §19.1, or the single minority site bound of §21.2 if applicable. For $k\ge.065$ use the list FIVE with the same trials as FAR, without multipliers. Negative sites range over $[-.5,0]$ at $c=k$. Positive sites range over $[l,.5]$ at arbitrary $c$, where $1000l$ is the first list entry. The same endpoint and quadratic calculation gives

| $l$ | Range of $k$ | Strict upper bound |
|---:|:---|---:|
| .045 | [.065,1] | 1.06513 |
| 0 | [.065,.395] | 1.06643 |
| 0 | [.755,1] | 1.06601 |
| 0 | [.395,.755] | 1.07151 |

For $k\le.065$ use F39 with $x=x_5,\mu=.30$ and weight $\lambda$ from F34. Use the remaining weight for opposite perpendicular trials at $t=y_5$. At $v=r$ the F39 contribution can only decrease from its $k=0$ value at the same $c$, and the perpendicular term is unchanged. At $v=-r,c=k$ the first contribution is at most its value at $k=c=0$ and the perpendicular oscillation is multiplied by $1-k^2$. These are exactly the two inequalities checked in §21.4 with the new parameters. Thus §19.3 gives the target at both extreme levels. At zero bound the combined square by
$$
 \lambda[(1+d_t k|c|)^2+x^2c^2+2\mu k(1+d_t k|c|)x|c|]
 +(1-\lambda)[1+y^2(1-c^2)] .
$$
The check at $|c|=0,1$ uses the upper bound obtained by replacing $|c|$ by one **in the terms containing $d_t k$ or $\mu k$**, leaving an affine function of $c^2$. Equivalently use $1+d_tk$ and $2\mu k(1+d_tk)x$ throughout those terms.

For convexity along $v$ the absolute product of each gap and its second derivative is at most $2.1(.02+.35\cdot.01)$. If $|c|\ge.5$, each axial derivative has modulus at least $.5(.98-.14\cdot.01)-.14$ and the axial weight is above $.83$. Otherwise the perpendicular pair contributes at least $.15(3/4)(.98-.35\cdot.01)^2$ to the mean square derivative. Both lower bounds suffice. This completes the interpolation. F34 supplies the matching lower design. Section 26 closes the residual interval of F40 using nonparallel tests on both pairs.

### 22.2 Five identical connectors

**Extreme levels without phase restrictions.** Reflect to put at most two sites on the negative extreme. For two sites use their bisector, for one use its own direction, and for none choose any axis. Use F39 with $x=.4,\mu=.5$ over the full $0\le k\le1$. The two polynomial signs of §21.4 still hold (branch 6 in the script). Thus a negative site costs at most $1.2^2$ and a positive site at most $.8^2+(p-.4s)^2$. The weighted trial yields
$$
 J/\Delta_0^2\le .96+.6(p-.4s)^2<.967.
$$
This covers every split and every longitudinal phase. The sharper .964 comparison in §19.4 remains valid in its balanced subclass.

**Exact optimum with row balance and free heights.** One level gives at most one. Otherwise the two equal screws are antipodal and the three form a regular phase triangle. Reflect to put the triangle at $u\ge0$. If the pair is also nonnegative, test perpendicular to it with $t=-u$. The pair costs at most one, and the triangle costs $(1-u^2)^2+(P(u)-uS(u))^2/2\le1$. Put the pair at $-a$ in the remaining case. Define
$$
 \begin{aligned}
 C&=.6u-.4a+.3P(u)S(u),\\
 E&=.6u^2+.4a^2+.3S(u)^2-\gamma R,\\
 F(u,R;a)&=(1+.3P(u)^2-R)E-C^2.
 \end{aligned}
$$
The exact answer is the unique root in the stated box
$$
 \boxed{ F(u,R;r)=F_u(u,R;r)=0,\quad .24<u<.29,
 \qquad 1.0174<R<1.026 . }\tag{F41}
$$
Use $a=r$. Relative phase between the two rows is arbitrary. These are transcendental equations in one height and the value.

Here are details justifying global selection of the root. For $u\le.24$ use the perpendicular trial at $t=0$. For larger $u$, $C>0$. At $a=r$, $0<C/E<1$ on the given $R$ interval. The perpendicular test $t=-C/E$ gives work minus target $F/E$. Keeping this same negative $t$ and decreasing $a$ only decreases the pair term $(1-at)^2$. Hence it suffices to bound the maximum of $F$ at $a=r$.

Write $D_0=1+.3P^2-R$. On $.24\le u\le.5$ one has $P'\le1.01$ by convexity, $P(.5)\le.5$ and $|P''|\le.02$ (bound the end slope by the mean plus $.01$). Use $0\le S'\le.01$. Then
$$
 F_{uu}=D_0''E+2D_0'E'+D_0E''-2(C')^2-2CC''<0
$$
by $D_0''\le.619$, $E\le.55$, $D_0'\le.303$, $E'\le.606$, $D_0\le.075$, $E''\le1.207$, $C'>.89$, $C''\ge0$. Direct substitution of the same bounds in $F_u=D_0'E+D_0E'-2CC'$ gives positive sign at $.24$ and negative at $.29$ throughout the box. The maximum is strictly decreasing in $R$ since $F_R=-E-\gamma D_0<0$. At $1.0174$ the value at $.26$ is positive using $P(.26)\ge.995(.26)$, $C\le.034$, $E>.438$. At $1.026$ the maximum is negative since its location is below $.29$. This proves existence and uniqueness.

For attainability, the mean gap square is bounded below as in §19.3 using $D^2\le |b|^2$ and $HD=a_{\rm field}\cdot b$ (here $a_{\rm field}$ is the vector of §19.1). After adding the triangle and pair oscillations, the perpendicular block has entries $D_0,C,E$ and is positive semidefinite by F41. The parallel block adds $.4(-p,s)^T(-p,s)$, also positive semidefinite. Thus the perpendicular upper trial is exact. In fact the fixed explicit choice $u=.26,a=r$ already beats $1.0174$ by the same block argument. This refutes absolute optimality of the middle line for five identical screws. For $o=20,40$ respectively it costs strictly less than every all-middle or all-extreme five-identical layout through $0<d\le 2\cdot10^{-7},6\cdot10^{-7}$ MPa by F26 and $1512d<.0174\Delta_0^2$. The proof does not classify arbitrary unbalanced interior layouts.

## 23. A squared opening at the rigid ceiling

Use the same $V,W$ and coordinates as in §10.3. Let $Z=V$ in the overlap, continued into the wing as
$C_2(e^2+2ez)+\sum_{j=2}^5 B_j z^j$.
Take $\alpha=3/4,\ \beta_2=1/4$ and use the sheet fields
$$
 \pm\alpha V+W\cos(qx)\pm\beta_2 Z\cos(2qx)
$$
in the same reflected convention. The gap is
$2V[\alpha+\operatorname{sign}(v)\cos(qx)+\beta_2\cos(2qx)]
=V(1+\operatorname{sign}(v)\cos(qx))^2$ wherever $V>0$ and zero elsewhere in the overlap. The sign-changing fundamental therefore respects unilateral contact for every phase. The whole permitted strip is invisible. Values and slopes match at joins, as required in $H^2$.

For $H_1=W,H_2=\beta_2 Z$, set
$$
 \mathcal B_n(H)=\int [(H'')^2+2(nq)^2((1-\nu)(H')^2-\nu HH'')+(nq)^4H^2].
$$
Fourier orthogonality on the full period gives
$$
 \boxed{d_I\le
 \frac{D_s[16 C_2^2 e\alpha^2+\mathcal B_1(H_1)+\mathcal B_2(H_2)]}
 {tq^2\int(H_1^2+4H_2^2)}-\sigma_0 .}\tag{F42}
$$
In particular the second harmonic contributes to both work and geometric normalization. The [two-harmonic certificate](../verification/analytical_validation/rigid_square_certificate.py) specifies the first eight coefficients in §10.3 order, then $B_2,\ldots,B_5$, all divided by $10^{25}$. The two trial vectors were selected by a quadratic form calculation. Direct rational integration and the existing free-load enclosure prove strict upper increments $.021014,.015981$ MPa in reference order. No stationarity or optimality of the trial shapes is needed. F36 remains valid with its original constants. Only the ceiling bound and the subsequent A9 inference change.

## 24. Five identical screws must break row balance

Use the fixed positive clearances, unit weights $1/5$, normalization and free space of §§17 and 19 in both reference geometries. There is a strict separation
$$
 \boxed{\max_{\rm balanced}J/\Delta_0^2<1.0185
 <1.022<J(\lambda_{\rm three})/\Delta_0^2.}\tag{F43}
$$
Here the first maximum is over five identical screws with zero first phase moment on each transverse level. In particular no global maximizer among five identical screws has row balance. This conclusion uses compactness in F25, with collisions permitted.

**Upper bound.** F41 places the maximizing triangle at $.24<u<.29$ opposite the extreme pair. Test perpendicular to the pair with $t=-.08$. Since $.08 S(u)<P(u)$, §21 gives the upper bound
$$
 .4(1.04)^2+.6(1-.08u)^2+.3(u-.07976)^2.
$$
It is convex and has endpoint values $1.01752424128$ and $1.01838320128$. The discarded denominator is greater than one.

**Construction.** With $n=(\cos qx,\sin qx)$ put $u=.326,\ v=.096,\ j=.331,\ r=.5$. The five sites of $\lambda_{\rm three}$ are

| Transverse coordinate $2y/o-1$ | Phase vectors |
|---|---|
| $-r$ | $(0,\pm1)$ |
| $v$ | $(0,-1)$ |
| $u$ | $(\pm\sqrt{1-j^2},j)$ |

The two signs in each two-site row denote separate screws. The design has no boundary screws. It breaks balance on two levels.

**Lower certificate for the entire free cone.** Write $P_z=P(z),S_z=S(z)$ and
$$
 W=\begin{pmatrix}
 1&u&jP_u&jS_u\\
 1&v&-P_v&-S_v\\
 1&-r&-p&s\\
 1&-r&p&-s
 \end{pmatrix},\quad
 A=\begin{pmatrix} h&m\\m&k\end{pmatrix},\qquad
 B=A-R\operatorname{diag}(1,\gamma).
$$
Use the exact decimals
$(h,k,m,R)=(.99234,.10964,-.05534,1.022)$.
Set
$$
 X=B+.4(1-j^2)(P_u,S_u)^T(P_u,S_u),\qquad
 Y=W^T\operatorname{diag}(.4,.2,.2,.2)W+\operatorname{diag}(-A,B),
$$
where the last diagonal is by blocks. With $z_1=(a_1,b_1)^T$, $z_2=(H,D,a_2,b_2)^T$, the normalized mean squared gap minus $R(|a|^2+\gamma|b|^2)$ is exactly
$$
 z_1^T Xz_1+z_2^T Yz_2+(h-k)(|b|^2-D^2).
$$
Indeed summing the reflected pair at height $u$ eliminates just its odd cross term. Here the displayed identity is for the endpoint interpolant only, using $HD=a\cdot b$ and $H^2+D^2=|a|^2+|b|^2$. For the actual affine opening replace the final correction by $(H,D)A(H,D)^T-h|a|^2-2m a\cdot b-k|b|^2$. Its derivatives in the two endpoint openings are $hH+mD\pm(mH+kD)\ge(h-2|m|-k)H\ge0$ since $|D|\le H$. Thus the interpolant gives a lower bound on the correction alone. It is nonnegative since $h>k$ and $D^2\le|b|^2$. The [directed check](../verification/analytical_validation/free_sites_certificate.py) recursively takes scalar Schur complements without pivoting. All six pivots exceed $.0013$ for each geometry. Thus both matrices are positive definite. This argument includes nonparallel modes, either vanishing amplitude, affine tilts and every phase. No squaring of a possibly negative interpolated gap is used in this comparison.

By F26 the constructed design costs strictly less than every balanced equal-strength layout for
$$
 0<d\le4\cdot10^{-8}\ {\rm MPa}\quad(20,5),\qquad
 0<d\le1.2\cdot10^{-7}\ {\rm MPa}\quad(40,10),
$$
since $1512d<.0035\Delta_0^2$. In the onset limit the relative saving over the best balanced equal-strength design exceeds $1-1.0185/1.022>.00342$. This is a lower bound on achievable saving. No claim of optimality of the three specified levels is needed.


## 25. Positive targets at any fixed count

This gives an alternative to guessing an active set at a positive increment. The output is a convergent construction of the global value and the entire optimizer set. No elementary placement formula at positive load is assumed. Use the periodic reference model, prescribed stress, fixed clearance and $N$ weighted sites (zero weights and collisions allowed). Take $G=1$ in this section. For a probability layout $\lambda$ and budget $K$ define
$$
 r(\lambda,K)=\min_{Cu\ge0,\ G=1}(B+K\int (Cu)^2d\lambda),\qquad
 R_N(K)=\max_\lambda r(\lambda,K).
$$
Here $R_N$ is a stress, unrelated to the balanced coefficients in §19. The common wave $w_1=w_2=\cos qx$ gives $r\le R=D_s q^2/t$. At $K>0$ a minimizing sequence with bounded energy is bounded modulo the common gauges. In fact bending controls the nonzero harmonics and the zero harmonic modulo its affine part. The remaining relative affine opening is bounded below at both ends by a uniform negative constant from contact. Its value is bounded above at some permitted site by the purchased mean square and the trace bound. The site stays a fixed distance from both ends, so both affine coefficients are bounded. Compact embedding into continuous functions and strong $H^1$ compactness give attainment, also for varying layouts with $K$ bounded away from zero. A fixed minimizing test gives upper semicontinuity. At zero use the free trial uniformly. Thus $r$ is jointly continuous, and the maximum is attained.

### 25.1 Uniform error for two nested approximations

Use longitudinal modes $|m|\le M$ and piecewise cubic, continuously differentiable transverse coefficients with mesh size at most $h$ on each sheet. Enforce the contact inequality everywhere, including between knots. Let $r_{M,h}$ be the restricted minimum. Set
$$
 H=\sqrt{R/[D_s(1-\nu)]},\quad k=Mq,\quad
 e=H\left(\sqrt{\frac{8}{Lq^3 M^2}}+
             \sqrt{\frac{2(2M+1)}{3L}}h^{3/2}\right).
$$
For $k b\ge1$ define
$$
 \begin{aligned}
 U&=\frac{tH^2}{[(M+1)q]^2}+2\sqrt t\, k h^2 H,\\
 W&=D_s H^2[2k^2h^2+k^4h^4+
       2(1-\nu)(2kh+k^2h^2)+4\nu k^2h^2],\\
 E(K)&=\frac{W+4e\sqrt{KR}+4Ke^2+RU}{1-U}.
 \end{aligned}
$$
Then for $U<1$,
$$
 0\le r_{M,h}-r\le E(K). \tag{F44}
$$
All bounds are uniform in the positions and weights.

**Proof.** The summed squared Hessian norm of a minimizer is at most $H^2$. Fourier truncation reduces $B$, loses at most the first term of $U$ in $G$, and changes the gap by at most the first term of $e$. Indeed for a discarded coefficient $f$ of frequency $l=|m|q$, averaging on an interval of length $1/l$ containing the evaluation point gives
$|f(y)|^2\le2l\|f\|^2+2l^{-1}\|f'\|^2$.
Apply Cauchy–Schwarz over both sheets and both signs with $\sum_{m>M}m^{-3}\le1/(2M^2)$ and Parseval with factor $L$.

Interpolate the retained transverse coefficients by cubic Hermite polynomials. Only one-dimensional $H^2$ coefficients are differentiated at knots. Write $w$ for the truncation, $p$ for its interpolant and $z=w-p$. Each $z_{yy}$ is orthogonal to every linear polynomial on its cell by the four endpoint conditions. Hence $\|p_{yy}\|^2+\|z_{yy}\|^2=\|w_{yy}\|^2$. Integrating from a knot gives $\|z_y\|\le hH$, $\|z\|\le h^2 H$ and point evaluation bounded per coefficient by $h^{3/2}\|z_{yy,m}\|/\sqrt3$. Summation gives the second term of $e$. Also $\|z_{xx}\|\le k^2h^2H$, $\|z_{xy}\|\le khH$ and $\|z_x\|\le kh^2H$, giving the remaining geometric loss. In the Poisson term write the change as $-\langle z_{xx},p_{yy}\rangle-\langle w_{xx},z_{yy}\rangle$. In the last pairing subtract the cellwise linear interpolant of $w_{xx}$, with error at most $h^2\|w_{xxyy}\|\le h^2 k^2H$ by two Poincaré inequalities. Expanding the other squares gives $B[p]\le B[w]+W$.

Add the constant opening $e$ to repair the entire gap. Its final error is at most $2e$. The spring increment is bounded by $4e\sqrt{KR}+4Ke^2$ by Cauchy–Schwarz. Division by the remaining geometric work, at least $1-U$, proves F44. For $M=2^j$ and $M^2$ equal cells per sheet this is $O(2^{-j})$ on every bounded budget interval.

### 25.2 Recovering the minimum budget and layouts

All finite problems use polynomial constraints. Represent each phase by a unit vector, higher harmonics by powers of its complex coordinate and each transverse piece by its polynomial. Split at both sets of knots. A universal quantifier over phase and transverse position enforces contact. Integrals are polynomial moments by orthogonality. For a trial stress the quantifiers are existence of a layout followed by the inequality for every feasible coefficient vector. Real quantifier elimination computes the finite values, including maxima on closed layout boxes. For the rational benchmark inputs coefficients are in the ordered field generated by $\pi$ (or its real algebraic closure), with polynomial signs decided by transcendence and interval refinement after symbolic zero testing. The error estimate does not depend on efficiency of this elimination.

Take $\sigma_0<\sigma_\star<\sigma_{\rm next}$, below the next distinct free level. Suppose the target is attainable at finite budget. Then $K_N^\star$ is the unique crossing $R_N(K)=\sigma_\star$. Indeed if a fixed layout has equal minima at two distinct budgets at this stress, a minimizer at the higher budget has zero spring work and minimizes at the lower one. It has nonzero projection on the free fundamental by the spectral gap. Add a small positive multiple of that projection with enough constant opening to make the addition admissible. Its cross work in $B-\sigma_\star G$ is strictly negative and the spring cross work vanishes, a contradiction. Using a maximizing layout at the first crossing excludes a plateau of the envelope.

Thus on each bounded budget interval, maximize F44 over layouts and bracket the crossing by strict tests at rational budgets using refined errors. Search pairs of rational budgets in parallel to avoid equality tests. Finite bracketing terminates under the stated attainability condition, which follows near onset for $N\ge2$ by F26 and Appendix E. If $l_j,u_j$ are nested brackets of width $2^{-j}$ or less, then
$$
 K_N^\star=l_1+\sum_{j\ge1}(l_{j+1}-l_j),\qquad
 0\le K_N^\star-l_j\le2^{-j}. \tag{F45}
$$
For the entire set of optimizers retain at stage $j$ the layouts satisfying $r_{M,h}(\lambda,u_j)\ge\sigma_\star$, with the dyadic refinement above and $U<1$. These compact semialgebraic sets are nested by inclusion of the trial spaces and decreasing budgets. Every optimizer belongs to each, and F44 and continuity put every point of the intersection in the optimizer set. Hence the sets converge in Hausdorff distance by compactness. No rate for this last distance is claimed. If finite feasibility is unknown, F45 gives no stopping rule for proving infeasibility. This result supplies an exact limiting construction, not a finite symbolic classification of the optimal coordinates.

## 26. Complete onset classification with variable strengths

Use the two reference geometries, full nonpenetration and positive clearance. The budget counts both rows. Define $V_N=\max J/\Delta_0^2$ with at most $N$ sites and arbitrary strengths. In the notation of §§17 and 19, with $\tau$ from [Appendix E](../manuscripts/paper-1-review/article.md),
$$
 \boxed{ V_N=
 \begin{cases}
 (1-S_c\tau)^2/(1+\gamma\tau^2)&N=1,\\
 1/(1+\gamma\tau^2)&N=2,\\
 1&N=3,\\
 R_4&N=4,\\
 R_5&N=5,\\
 1+p^2/2&N\ge6 .
 \end{cases} }\tag{F46}
$$
Consequently $K_N^\star=Ld/(\Delta_0^2 V_N)+O(d^2)$ for each fixed count. This expansion does not exchange the limits in Theorem 1. Equations (E2)–(E3) give the first two cases, §21 gives counts three and four, and F29 covers six and above. The missing upper bound for five is proved below. Here $R_5$ is the isolated branch certified in F34, with $R_5>1.06727$ and $R_5>1.06698$ respectively.

### 26.1 Reducing the five-site maximum

The primal design is the pair and triangle of §19.3. It remains to exclude all improvements and identify ties. F37 excludes fewer than five effective sites. Use the reflection and ordering of §22.1. The strict one-half and single-minority tests exclude those cases. The FIVE certificates exclude $k\ge.065$ except possibly $k\in[.395,.755]$ with median in $[0,.045]$. For $0<k\le.065$ the two extreme comparisons in F39 are strict by the negative quadratic bounds in §21.4 and §22.1. The zero-height bound is strict, and interpolation excludes all interior ties. For $k=0$ the same interpolation requires both negative sites at $-r$ and the remaining three at $r$. The negative phases are antipodal.

For the remaining box use coordinates with negative bisector along axis one. The negative directions are $(k,\pm\sqrt{1-k^2})$. Reflect the longitudinal phase if necessary to put the fourth direction in the upper semicircle. The fifth may be in either semicircle. The third has unrestricted phase. We allow arbitrary heights independently within each pair's half interval. Any such enlargement is in the adverse direction for an upper bound.

### 26.2 A finite certificate on the remaining box

The [integer witnesses](../verification/analytical_validation/five_witnesses.json) and [verifier](../verification/analytical_validation/five_global.py) specify a short finite inequality proof. The search used linear programming to suggest trial combinations. The proof requires only integer arithmetic once the directed shape bounds are supplied.

Each terminal list contains rows $(a_1,a_2,b_1,b_2,w)$, with integer vectors $a,b$ and positive weights $w$. Overall scaling is immaterial. For each row choose the affine opening with endpoints $A=\lfloor|a+b|\rfloor+1$ and $B=\lfloor|a-b|\rfloor+1$. Since $25|b|^2\le9|a|^2$, the full-overlap lemma of §19.1 applies after scaling. Rounding each endpoint upwards preserves feasibility. For the six-vector $X=(1,v,Pn_1,Pn_2,Sn_1,Sn_2)$ use the convex quadratic
$$
 Q(X)=\frac{\sum w[(A+B,A-B,2a_1,2a_2,2b_1,2b_2)\cdot X]^2}
 {4\sum w|a|^2}.
$$
For any stiffness distribution in the box, if $Q$ is strictly below $R_5$ at every site then the weighted sum of the trial works is strictly below $R_5$ times the sum of their normalizations. The omitted $\gamma|b|^2$ only helps. At least one feasible trial therefore gives a strict upper bound on $J/\Delta_0^2$, regardless of site masses.

**Phase hull.** Use $n=(2t,\pm(1-t^2))/(1+t^2)$ for $-1\le t\le1$. Parameters are stored in units $1/256$. The three intervals start at $[52,117],[-256,256],[-256,256]$, the first shared by both negative phases. Its first coordinate covers the required $k$ range. A node $[i,L,R]$ splits interval $i$ (zero based) at its integer midpoint and checks both closed children. At a leaf each arc is enclosed by its endpoints and the intersection of their tangents. For endpoints $t,u$ the intersection is $(t+u,\pm(1-tu))/(1+tu)$ by the two tangent equations. The denominator is positive on every leaf. The arc lies in this triangle by the two supporting lines and the chord. For the full circle take the convex hull of the consecutive tangent intersections at spacing $16/256$ on both semicircles. Every point of the circle is enclosed since its supporting polygon has these vertices.

**Height hull.** Use millionths for $P,S,v$. At $v=.5$, the two upper integer pairs for $(P,S)$ are $(499582,999572)$ and $(498334,998336)$ with the lower endpoints one unit smaller. Denote the appropriate upper pair by $(p_+,s_+)$. At zero use $P=0$ and $997000\le S\le1000000$. For the entire half interval take the convex hull of those two end boxes and a middle box at $v=.25$ with ranges
$$
 P\in p_+/2+[-2501,2501],\qquad
 S\in(s_++1000000)/2+[-2200,700].
$$
Indeed at $u=2v$ the linear interpolation error is at most $\|f''\|_\infty u(1-u)/8$. In the quadratic Bernstein weights $(1-u)^2,2u(1-u),u^2$ the middle control value thus differs from the average endpoints by at most $\|f''\|_\infty/16$. Section 19.1 gives 2500 and 625 millionths respectively. Reflect $v,P$ on the negative half. The upper and lower bounds for the median use $0\le v\le.045$, $.995v\le P\le v$, $.997\le S\le1$. This is the hull of the zero box and the box at $.045$.

**Verification.** The map to $X$ is separately affine in the height data and in the direction. Products of convex weights therefore suffice. The zero box, shared by all sites, uses the unrestricted circle hull. The two remaining median endpoint bounds also use that hull. For the other vertices use the indicated arc triangles. The verifier clears denominators and checks all vertices. No angular mesh or transverse collocation assumption enters the inequalities.

| Overlap (mm) | Fifth semicircle | Leaves | Strict upper bound |
|---:|---|---:|---:|
| 20 | lower | 22 | 1.06727 |
| 20 | upper | 6 | 1.06727 |
| 40 | lower | 22 | 1.06698 |
| 40 | upper | 6 | 1.06698 |

This excludes the remaining box. In particular the inequality in F40 is sharpened to equality with the lower design.

### 26.3 All equality cases for five sites

Use axis two along the negative antipodal pair. Let $m_\pm$ be the two unnormalized first phase moments (real two-vectors), $W$ the positive mass and $C$ the positive unnormalized second moment on axis one. In the limiting $k=0$ combination of §22.1 both signs of both axial tests have positive weights. Each must be tight. For the parallel trial $b=ta$, $|a|=1$, the odd part under $a\mapsto-a$ is proportional to
$$
 a\cdot[(1+rt)(p+st)m_+ +(1-rt)(-p+st)m_-].
$$
At each tight axis both this scalar and its angular derivative vanish, since each signed test is a minimum. Thus the vector in brackets vanishes at $t=-x,y$. The coefficient determinant has absolute value $2(s+rp)(x+y)(p+rsxy)>0$. Both rows must therefore balance.

The even angular derivative at axis one forces the off-diagonal positive moment to vanish because $(p-sx)^2>0$ and the negative pair contributes no cross term. At axis one the work minus $R_5$ times normalization is the polynomial
$$
 1+Cp^2-R_5+2[r(2W-1)+psC]t+(r^2+s^2C-\gamma R_5)t^2 .
$$
It has a double root at $-x$. Hence $C=[R_5-1+(r^2-\gamma R_5)x^2]/(p^2-s^2x^2)=c$ and $W=w$ by F34. Conversely the lower proof of §19.3 uses exactly these moments. Thus all maximizers consist, up to symmetries, of an equal antipodal pair of total mass $1-w$ and a balanced positive triple of total mass $w$ with conditional covariance $\operatorname{diag}(c/w,1-c/w)$. This characterization does not impose a unique phase triangle. In particular $w\ne3/5$ rules out five identical springs at the unrestricted optimum. Compactness gives a strict gap for that separate constrained problem.

### 26.4 A certified decision at positive load

The distinction between a limiting layout and an exact optimizer can also be quantified without solving the contact equations. Set $J_N=\Delta_0^2 V_N$ and use $C$ of F26. For $4C^2d<J_N$ the explicit first-order layout costs at most $Ld/(J_N-4C^2d)$ and every layout costs at least $Ld/J_N$. Thus the relative excess of using this layout at its own minimum budget is at most $4C^2d/(J_N-4C^2d)$. Any optimal layout must have $J\ge J_N-4C^2d$. In particular for $1\le n<6$,
$$
 0<d<\frac{J_{n+1}-J_n}{4C^2}\quad\Longrightarrow\quad
 K_{n+1}^\star<K_n^\star. \tag{F47}
$$
Stay within the load interval of F26. The first difference is positive by (E3), the second by $\gamma\tau^2>0$, and the remaining differences by the branch bounds. In the indicated interval an optimum at count $n+1$ must use every site with positive strength.

The same test with the excluded median-box bound $B_o$ in §26.2 and $J_5-\Delta_0^2 B_o$ in the numerator excludes that box at small **positive** load. Taking $C^2<378$ as in §17 excludes the residual box through $1.3\cdot10^{-10}$ and $5.4\cdot10^{-10}$ MPa respectively. These are deliberately conservative. For one and two sites [Appendix G](../manuscripts/paper-1-review/article.md) proves exact persistence of the optimal coordinates and fractions throughout some positive interval. That proof is qualitative and these five-site cutoffs do not apply to it.

## 27. Coordinate series and the feasibility threshold at positive load

Use the normalization and compact design space of §25. Restrict the statement to $\sigma_0<\sigma_\star<\sigma_{\rm next}$. Normalize each height and weight to $[0,1]$, and each phase vector component by $z=(1+n_i)/2$ to get a closed subset of a unit cube. Keep all labels. One can fix the first phase by translation. This choice also works for a zero weight. The following formulas give coordinates for a global solution even in the presence of ties. They are nested limits, not elementary coordinate formulas.

**Feasibility.** With $K_0>0$ fixed in stiffness units define $A_j=R_N(2^j K_0)$, using the envelope of §25. Its entries are determined by F44. Then
$$
 \sigma_{N,\mathrm{cap}}=A_0+\sum_{j\ge0}(A_{j+1}-A_j),\qquad
 K_N^\star<\infty\ \Longleftrightarrow\ \sigma_\star<\sigma_{N,\mathrm{cap}}. \tag{F48}
$$
The series converges absolutely by monotonicity and the common-wave bound. Strict feasibility below the supremum is immediate. Attainment at equality would force a plateau of the maximizing fixed layout, excluded by §25. Indeed in the benchmarks even the cap is below the next level by the common-wave test.

Equivalently this cap is the supremum over fixed layouts of the minimum of $B$ at $G=1$ with zero gap at each positive-weight site. The two suprema over layouts and budgets commute. For a fixed layout, take minimizers as the budget increases. Their purchased mean square is bounded by $R/K$, and the compactness argument in §25 applies uniformly for $K\ge K_0$. The limit is invisible and weak lower semicontinuity gives one inequality. Testing any invisible field gives the reverse. No interchange of a maximum and a minimum is required.

**Coordinates.** At finite feasibility let $D_j$ be the nested closed outer sets of §25.2, starting after $U<1$. For a closed dyadic cube $B$ in the design coordinates set
$$
 I_j(B)=\mathbf1_{\{D_j\cap B\ne\varnothing\}},\qquad
 I(B)=I_1(B)-\sum_{j\ge1}(I_j(B)-I_{j+1}(B)).
$$
The individual bits use only finite polynomial tests. At most one summand is nonzero, and by compactness $I(B)=1$ exactly for boxes containing an optimizer. Starting with the unit cube, order the closed dyadic children of the current box and take the first with $I=1$. If $e_m$ is its vector of lower/upper half bits at step $m$, an optimal normalized coordinate vector is
$$
 Z^\star=\sum_{m\ge1}2^{-m}e_m,\qquad
 \left\|Z^\star-\sum_{m=1}^q2^{-m}e_m\right\|_\infty\le2^{-q}. \tag{F49}
$$
Every selected box contains an optimizer. Closedness and vanishing diameter prove the formula. Allowing all successful child choices recovers all maximizers. Map the phase back by the polar angle modulo $2\pi$, then multiply by $L/(2\pi)$. Undo the affine height rescaling and multiply each weight by F45. Membership in a surviving box has no general finite stopping test here. The outer tail bound assumes exact inner bits.

For a finite alternative choose any algebraic point of $D_j$. Its actual stress at the upper bracket budget is at least $\sigma_\star-E(u_j)$ by F44. One can even generate **feasible** layouts converging in cost without deciding membership. Choose strict upper brackets with $R_N(u_j)>\sigma_\star$. Increase the resolution until $\max_\lambda r_{M,h}(\lambda,u_j)-E(u_j)>\sigma_\star$. This terminates by F44 and strictness. A maximizing layout of the restricted problem is feasible on the entire original cone at $u_j$, with budget error at most $2^{-j}$ in the units of F45. Each cluster point is an optimizer. For an isolated unique optimizer modulo symmetries one may instead cover $D_j$ by dyadic boxes and stop at the required diameter in the quotient. In the presence of multiple optima the feasible sequence need not select a unique limit. These constructions give no general finite test for a target exactly at the cap.
