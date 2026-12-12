# Sharp singular-clearance law: emergent rotational control and the complete crossover

Continuation of [EDGE_CLEARANCE_TRANSITION](EDGE_CLEARANCE_TRANSITION.md) at 997a2a9. This proves the exact inverse-square stiffness law, not merely the trial lower bound (E7), for every fixed target between the two distinct ceilings. The exponent and coefficient arise from the full unilateral cone and H² trace geometry. The physical model is unchanged: scalar opening-only connectors at strictly positive clearance, identical periodic Kirchhoff–Love plates, prescribed uniform compression, free longitudinal edges. Rotational line work occurs only as an analytical singular limit, not as an additional physical connector assumption.

## 1. Notation and hypotheses

Use the original energies B,G with their common factor 1/2 omitted, period L, q=2pi/L, width b, overlap o and rigidity D_s. Write g=w_1-w_2. Let K denote the full nonpenetration cone on the closed overlap in periodic H². Common affine motions are quotiented out; relative affine motions are retained. Define the two extreme row work and its first stress by
$$
 T_\epsilon[u]=\int_0^L(g(x,\epsilon)^2+g(x,o-\epsilon)^2)dx,\qquad
 F_\epsilon(\Lambda)=\inf_{u\in K,G[u]=1}(B[u]+\Lambda T_\epsilon[u]).
$$
Here epsilon=0 denotes auxiliary mathematical observations on the physical boundaries, not a permitted installation. For epsilon>0 the optimal budget restricted to those two rows is 2L times the minimum Lambda giving F_epsilon>=sigma. Translation/reflection averaging establishes this equivalence even against unequal or nonuniform positive measures on the two rows.

Put
$$
 K_E=\{u\in K:g(x,0)=g(x,o)=0\},\quad
 \sigma_E=\inf_{K_E,G=1} B,\quad
 \sigma_C=\inf_{K,G=1,\ g=0\text{ throughout overlap}}B.
$$
Assume the strict clamped-gap screen
$$
 (1-\nu^2)q^2+2(1-\nu)(\pi/o)^2>q^2,\qquad 0<\nu<1/2. \tag{S1}
$$
It follows from the manuscript's sufficient width-b isolation screen, but needs no odd-mode selection. The same screen with any smaller width holds. The common compatible constant transverse cosine gives sigma_C<=D_s q²/t, and all higher longitudinal harmonics have positive target form at sigma<=sigma_C by the completed square. Assume sigma_0<sigma_E<sigma_C for the nontrivial intermediate regime; the strict inequality sigma_E<sigma_C was proved in EDGE_CLEARANCE_TRANSITION for the nonzero compatible moment class, including all fixed overlap ratios at sufficiently small q. The new limit theorem does not require that moment condition or the all-design odd screen; it holds for any geometry satisfying (S1), and the intermediate law is nonvacuous whenever the ceilings differ.

The boundary-equality cone controls both relative affine coordinates through the distinct endpoint values. More generally, for 0<=epsilon<=o/4, B+T_epsilon uniformly controls the H² norm on the quotient: remove each sheet's affine part, use second-order Poincare for the remainder, then bound the two relative affine coefficients by their values at the two separated rows and the remainder traces. Thus normalized bounded-energy sequences with bounded T_epsilon are weakly compact in H², strongly compact in H¹ and uniformly in displacement. Derivative traces on each fixed overlap edge converge strongly in L² after a subsequence, by the H¹ derivative trace into H^{1/2} and compact embedding on the circle. These facts supply all compactness arguments below.

## 2. Exact slope functional and its ceiling

For u in K_E define the inward relative slopes, as line traces (not point slopes),
$$
 p_L=\partial_y g(\cdot,0),\qquad p_R=-\partial_y g(\cdot,o),\qquad
 T_s[u]=\int_0^L(p_L^2+p_R^2)dx.
$$
Both slopes are nonnegative almost everywhere: use H² slices in y, their C¹ representatives and the one-sided minimum of a nonnegative gap at its zero endpoint. The functional is well-defined and continuous on H². Define
$$
 \boxed{F_s(\kappa)=\min_{u\in K_E,G[u]=1}\{B[u]+\kappa T_s[u]\},\qquad \kappa\ge0.} \tag{S2}
$$
Units: Lambda N/mm²; kappa=epsilon² Lambda in N; inward slope dimensionless; T_s in mm; 2L kappa in N mm. Attainment follows by the endpoint affine control and compactness. F_s(0)=sigma_E.

If both endpoint values and slopes vanish, the overlap gap belongs to the clamped transverse space. In the overlap split displacement into common mean and relative gap. Their energies separate, the gap has elastic factor D_s/2 and geometric factor t/2. By (S1), longitudinal Fourier decomposition and transverse Poincare on the clamped gap yield strictly positive target gap form at sigma_C for every nonzero gap (zero harmonic has only positive bending). Replacing the gap by zero in the overlap and leaving both outer wings unchanged preserves H² and the cone because value and normal derivative match; the common part is compatible. Thus Q_C>=0 on this clamped-gap space, even without nonpenetration, and the infimum of B/G there equals sigma_C. The same projection argument applies to any two interior rows of positive clearance with zero gap in the cone: then the inward derivative traces vanish at both rows and the smaller clamped strip satisfies (S1). This recovers the common positive-clearance ceiling of (F10).

F_s is nondecreasing and concave as an infimum of affine functions in kappa, continuous for positive kappa, and right continuous at zero by testing a minimizing field for sigma_E. It tends to sigma_C as kappa tends to infinity: normalize minimizers, bound B by the compatible trial, use T_s->0 and trace compactness, and apply the zero-slope result. If F_s(kappa_2)<sigma_C and kappa_2>kappa_1, its minimizer u_2 has T_s[u_2]>0 and
$$
 F_s(\kappa_2)-F_s(\kappa_1)\ge(\kappa_2-\kappa_1)T_s[u_2]>0 .
$$
Hence each target strictly between the ceilings has a unique positive finite root kappa_star of F_s(kappa)=sigma. When the compatible moment M_C is nonzero, the admissible edge trial v of (E5) gives Q_C(u_C,v)<0 and T_s[u_C+alpha v]=alpha² T_s[v]. Therefore F_s(kappa)<sigma_C for every finite kappa in that class. This last strict statement is not needed for the intermediate-target inverse theorem.

## 3. The singular limit theorem

For every fixed kappa>0,
$$
 \boxed{\lim_{\epsilon\downarrow0}F_\epsilon(\kappa/\epsilon^2)=F_s(\kappa).} \tag{S3}
$$
This is a full-domain energy limit, not an assumption of smooth limiting modes or prescribed pressure. It is a Gamma-convergence argument on the normalization G=1.

**Upper bound (recovery).** For any fixed u in K_E, its gap has zero boundary trace. The H² Taylor identity in L² of x gives
$$
 \left\|\frac{g(\epsilon)-g(0)}{\epsilon}-p_L\right\|_2
 \le\sqrt{\epsilon/3}\,\|\partial_{yy}g\|_{L²((0,L)\times(0,\epsilon))}, \tag{S4}
$$
and likewise at the right with p_R. This follows by integrating g_yy twice, with remainder kernel (epsilon-y)/epsilon. Thus T_epsilon[u]/epsilon² tends to T_s[u]. Test a minimizer of (S2) at the finite rows.

**Lower bound.** Take normalized minimizers u_epsilon, or a minimizing sequence with error tending to zero. A compatible trial gives B[u_epsilon]<=sigma_C+o(1), T_epsilon=O(epsilon²). Uniform affine control gives weak H² compactness and strong H¹, uniform trace and fixed-edge derivative L² convergence. The limit u belongs to K_E and G[u]=1, since g_epsilon at the approaching rows tends to zero. For the left edge, the Taylor identity now reads
$$
 g_\epsilon(\cdot,\epsilon)/\epsilon
 =g_\epsilon(\cdot,0)/\epsilon+p_{L,\epsilon}+r_\epsilon,\qquad
 \|r_\epsilon\|_2=O(\sqrt{\epsilon}).
$$
Nonpenetration gives both g_epsilon(0)>=0 and g_epsilon(epsilon)>=0. Consequently
$$
 \|g_\epsilon(\epsilon)/\epsilon\|_2^2
 \ge\|(p_{L,\epsilon}+r_\epsilon)_+\|_2^2\longrightarrow\|p_L\|_2^2.
$$
The right edge is identical. Since the limiting slopes are nonnegative, liminf T_epsilon/epsilon²>=T_s[u]. Weak lower semicontinuity of B proves the lower bound. In a bilateral model the offset g_epsilon(0)/epsilon could have the opposite sign and cancel the inward slope; the argument is specifically unilateral. Relative affine motion is controlled, not suppressed. No pointwise derivative continuity of two-dimensional H² is assumed.

The proof also works if epsilon² Lambda(epsilon)->kappa>0 by using the varying positive multiplier in the same upper/lower estimates. Equivalently the monotone functions in (S3) converge uniformly on compact positive kappa intervals by continuity of F_s.

## 4. The complete stiffness/clearance crossover and sharp inverse law

The fixed finite Lambda convergence to the boundary row problem follows by uniform form convergence of the row traces and the preceding compactness (Lambda=0 follows by a free trial). For Lambda->infinity with epsilon² Lambda->0, the upper bound tests a fixed edge-invisible field and uses (S4). For the lower bound, compare with each fixed finite Lambda and then send it to infinity, using the ordinary boundary penalty-to-invisible limit. This gives sigma_E. If epsilon² Lambda->infinity, comparison with every fixed positive kappa in (S3) gives sigma_C, with the compatible trial as upper bound. In total,
$$
 \boxed{
 \lim_{\epsilon\downarrow0}F_\epsilon(\Lambda(\epsilon))=
 \begin{cases}
 F_0(\Lambda_0), &\Lambda\to\Lambda_0<\infty,\\
 \sigma_E, &\Lambda\to\infty,\ \epsilon²\Lambda\to0,\\
 F_s(\kappa), &\epsilon²\Lambda\to\kappa\in(0,\infty),\\
 \sigma_C, &\epsilon²\Lambda\to\infty .
 \end{cases}}\tag{S5}
$$
For fixed sigma_E<sigma<sigma_C define
$$
 \boxed{\kappa_\star(\sigma)=
 \sup_{u\in K_E,T_s[u]>0}\frac{(\sigma G[u]-B[u])_+}{T_s[u]}.}\tag{S6}
$$
Zero-slope fields are already stable at this target. The root properties of F_s show 0<kappa_star<infinity. For any fixed 0<kappa_-<kappa_star<kappa_+ sufficiently close, F_s(kappa_-)<sigma<F_s(kappa_+). By (S3), for all sufficiently small positive clearance the corresponding finite row penalties bracket the target. This also proves finite row attainability for such clearance. Letting kappa_- and kappa_+ approach the root gives
$$
 \boxed{\lim_{\epsilon\downarrow0}\epsilon² K_R^\star(\sigma,\epsilon)
 =2L\kappa_\star(\sigma)>0.}\tag{S7}
$$
Equivalently K_R=2L kappa_star/epsilon²+o(epsilon^-2), at fixed stress. This is the sharp general exponent and coefficient, not only the earlier one-sided smooth-trial estimate. No uniform joint limit with sigma approaching either ceiling is asserted. For sigma_0<sigma<sigma_E the same inverse squeeze with fixed Lambda gives the finite limit K_R(sigma,0).

At sigma=sigma_E>sigma_0, suppose the next distinct positive free level is above sigma_E, as it is under the manuscript isolation screen and compatible constant trial. An edge-invisible minimizer u_E then has nonzero G-projection onto the free critical space. Take that projection and add a constant relative opening to obtain an admissible free critical field v. Since its geometric pairing with u_E is strictly positive, Q_E(u_E,v)=(sigma_0-sigma_E)G(u_E,v)<0. The boundary work of u_E is zero, so testing u_E+alpha v shows that no finite boundary stiffness attains sigma_E. Fixed-Lambda convergence implies K_R(sigma_E,epsilon)->infinity; (S3) and strict increase of F_s above sigma_E for any kappa>0 give epsilon² K_R(sigma_E,epsilon)->0. No exact intermediate divergence power at this single stress is claimed.

## 5. Global budget and sharp loss of efficiency

Define K_P(sigma,epsilon) over all positive stiffness measures on the permitted strip, and the auxiliary K_P(sigma,0) over the entire closed overlap. For fixed sigma_0<sigma<sigma_C,
$$
 \lim_{\epsilon\downarrow0}K_P(\sigma,\epsilon)=K_P(\sigma,0)\in(0,\infty).\tag{S8}
$$
Finiteness follows from the full-area bilateral penalty argument in (E8), and positivity from a phase-averaged free critical trial. The lower bound is immediate by inclusion of permitted sets. For the upper bound choose any sigma<sigma'<sigma_C and a near-optimal full-overlap measure at sigma'. Add arbitrary small positive stiffness on two distinct fixed interior uniform rows. The form B+S of this design is coercive on the quotient, and because B+S>=sigma' G, its target form at sigma controls (1-sigma/sigma')(B+S). Push the measure into the permitted strip by the clipping map y->max(epsilon,min(y,o-epsilon)). Its work converges in form norm on H² by uniform displacement trace continuity; the total stiffness is unchanged. Thus the clipped design is feasible for sufficiently small clearance. Let the added budget and near-optimality error vanish and then sigma' decrease to sigma; convexity and finiteness of the budget in target stress imply continuity. This proves (S8).

Combining (S7)–(S8), for every fixed sigma strictly between the ceilings,
$$
 \boxed{\frac{K_R^\star(\sigma,\epsilon)}{K_P(\sigma,\epsilon)}
 \sim\frac{2L\kappa_\star(\sigma)}{K_P(\sigma,0)\epsilon²}.}\tag{S9}
$$
The budget advantage diverges with the same leading coefficient as K_R. Thus there is strict loss for all sufficiently small positive clearance, for every target in the interval, not merely the special E7 trial targets. The previous first-transition limsup bound (E12) follows. Neither (S9) nor (E12) proves that the first loss approaches sigma_E from below or above, that K_R remains optimal below sigma_E, or that more than two inward rows are necessary. A finite-count design with bounded budget can also be obtained for small clearance by fixing a strict-feasible interior continuous design at a higher target, adding two interior row components for coercivity, and approximating its measure by sufficiently many positive point masses in a fixed interior strip. Uniform trace continuity ensures form convergence and preserves the strict margin. This is an existence statement for some count independent of smaller clearance, not a discrete slope-limit theorem.

## 6. Closed finite-matrix upper coefficient and exact convergent evaluation

The slope functional (S6) is exact but still variational; it is not an elementary scalar formula. There is a closed finite transfer upper bound obtained by dropping nonpenetration only in K_E. The m=0 block is nonnegative, and all |m|>=2 blocks have positive target form at sigma<sigma_C. Thus the bilateral bound needs only the fundamental. Suppress the common longitudinal factor L/2 and prescribe the physical transverse inward slopes s=(W_1'(0)-W_2'(0), W_2'(o)-W_1'(o)). Impose endpoint gap zero. On the homogeneous zero-slope subspace, split into the compatible mean and the clamped gap; the target form is coercive by sigma<sigma_C and (S1). Minimization at fixed s therefore has a unique solution.

Let the state be (W,W',W'',W''') and use the generator in (E2). There are four initial states, each with four components: left wing of sheet 1, each of the two overlap sheets, right wing of sheet 2. Propagate over b-o or o using the exact transfer exponential. The sixteen linear equations are:
- free moment and shear at each outer wing end (4);
- continuity of the through-sheet value and slope at each interface (4);
- zero gap and prescribed relative slope at each interface (4);
- equality of the wing moment/shear to the sum of the two overlap moments/shears at that interface (4).

The last equations follow by variation of the common value and common slope with the relative traces fixed. With M_i=D_s(W_i''-nu q²W_i), V_i=D_s(W_i'''-(2-nu)q² W_i'), integration by parts in the four segments gives the minimized transverse target work as
$$
 s_L M_2(0)-s_R M_1(o)=s^T{\sf D}(\sigma)s.
$$
All common displacement and slope work cancels; the signs refer to the two inward slopes. The two columns of the symmetric 2x2 Schur matrix D are obtained by the solutions for s=(1,0) and (0,1). Reciprocity follows from symmetry of the bilinear energy, and the code checks overlapping off-diagonal interval enclosures without symmetrizing the computed entries. Therefore
$$
 \boxed{0<\kappa_\star(\sigma)\le
 \kappa_{\rm bil}(\sigma)=\max(0,-\lambda_{\min}({\sf D}(\sigma))).}\tag{S10}
$$
This is an exact bilateral sufficient coefficient, with no additional factor of two because both Q and the slope work have the same longitudinal factor. It need not be the unilateral coefficient; pure oscillating slopes cannot in general satisfy the inward nonnegativity restriction. The one-harmonic boundary matrix is an upper comparison, not a truncation of the true unilateral problem.

For an exact lower-limit representation of (S6), use Fejer convolution in x (preserves the cone and zero endpoint traces) followed by polynomial H² approximation in y for each retained coefficient. Adjust the relative affine part to enforce both endpoint equalities exactly; this adjustment tends to zero. For a fixed finite Fourier approximation, the error in the gap and its transverse derivative tends uniformly to zero. Since both endpoint values are zero, an added constant multiple of y(o-y) on the overlap (extended polynomially to one whole sheet) restores nonpenetration with coefficient tending to zero. For polynomial/trigonometric trials, the quotient g/[y(o-y)] has polynomial transverse coefficients and trigonometric dependence, with removable endpoint values. The least nonnegative correction is obtained by minimizing that quotient on the circle times the closed transverse interval, a real polynomial optimization in cosine/sine coordinates. Enumerating rational polynomial coefficients in fixed dimensionless coordinates and performing these exact repairs yields a dense feasible set in K_E. The energies, including slope work, integrate exactly by polynomial antiderivatives and Fourier orthogonality. The increasing maxima of their quotients in (S6) converge to kappa_star. All constants are treated in their ordered input coefficient field, or strict tests may use directed enclosures.

A decreasing upper-limit construction is also available. Retain both exact boundary equalities, relax full contact to nested finite dense point tests in the closed overlap, and define kappa_n as the required slope coefficient on the resulting cone. The bilateral bound makes every kappa_n finite. The kappa_n decrease to kappa_star: for any kappa>kappa_star, F_s(kappa)>sigma (below the compatible ceiling), while a hypothetical negative-energy sequence on arbitrarily many tests at that kappa has bounded B at G=1. Boundary equality controls relative affine motions. A compactness subsequence gives a fully feasible field of energy <=sigma, a contradiction. This is a two-sided exact closed-limit result, not a claimed evaluated contact branch.

Each finite-relaxation stability test itself admits a finite Gram-matrix representation. On the linear space with exact boundary equalities, B is coercive modulo the common gauge and G is compact. Decompose B-sigma G into a finite nonpositive spectral carrier and a strictly positive stable complement. Include any zero eigenvectors in the carrier. For fixed carrier vector a, minimize the target form including kappa T_s over the stable complement, where it remains coercive. Complete the square using its inverse, then impose the finitely many affine contact inequalities on the translated complement. Projection onto the span of their Riesz representers leaves every inequality unchanged and reduces the norm. This gives a finite convex quadratic program with Gram matrix entries of the projected Fourier Green function for B-sigma G+kappa T_s; the inverse uses the same transfer matching with line slope work, projected away from the finite carrier (equivalently an augmented system enforcing the carrier orthogonality). High Fourier modes are coercive; point-point Green tails converge by the scaled trace estimate O(m^-3), and the slope penalty only improves coercivity. Finite active-set linear elimination and feasibility checks give a piecewise quadratic function of the carrier. Homogeneity reduces the test to its unit sphere; finite polynomial inequalities decide the resulting nonnegativity condition. If a contact inequality set at fixed carrier is infeasible, it imposes no stability test. This describes an exact analytic matrix/closed-limit construction, not an executed growing Gram sequence or a single elementary formula.

## 7. Executed directed checks

The new [slope_limit.py](../verification/analytical_validation/slope_limit.py) uses 65-digit outward intervals, the independent compatible root and transfer from edge_clearance_transition.py, and a 16-by-16 interval Gaussian elimination for each of the two unit slope vectors. Transfer exponentials use the existing 96-term Taylor remainder in infinity norm. Reciprocity is checked by interval overlap; the rounded-up bilateral stiffness is independently checked by the positive 2x2 principal minor and determinant. The lower coefficient uses the admissible E5 polynomial moment-release trial with h=o/2, alpha=10^-6 and exact integrated polynomial work. Its slope work is 3 L alpha²/2, since only the left slope alpha(1+cos qx) is nonzero. Negative target work is certified by the upper bound on G from the prior absolute Taylor-coefficient sum, not a computed contact solution.

| o (mm) | target (MPa) | rigorous lower kappa_star (N) | rigorous upper kappa_star (N) |
|---|---:|---:|---:|
|20|1.514995|38437.75361444|476146.97891630|
|40|1.510060|39657.40494251|361937.05733770|

The lower trial simultaneously certifies sigma_E<target, and the compatible root certifies target<sigma_C. The new checks show that the limit of epsilon² K_R is in [76875507.22888863,952293957.83258060] N mm for the first case, and [79314809.88502729,723874114.67539242] N mm for the second. These are enclosures of the sharp asymptotic coefficient (conservative lower/upper endpoints), not finite-clearance stiffness predictions or the exact value of kappa_star. The second geometry target is a new choice made below its independently enclosed compatible root and above the moment-release trial. The earlier edge-clearance script was rerun and its raw output was byte-identical. Run from verification/analytical_validation:
~~~sh
python -B slope_limit.py
~~~
Use assertions (not -O). [Raw results](../verification/analytical_validation/slope_limit_results.txt).

## 8. Scope

The general result resolves the inverse-square exponent, the exact limit functional, the entire stiffness-clearance crossover, and the sharp divergence of the relative cost of the extreme pair for all fixed intermediate targets. It strengthens the singular-clearance counterexample, without assuming a selected mode, contact patch, or finite-dimensional shape. The unilateral coefficient has a closed convergent representation and two-sided numerical bounds, not an evaluated exact elementary expression. The first transition stress at the original 5 or 10 mm clearance remains unresolved; even in the singular family no matching limit for the first transition location is asserted. No finite-clearance error rate, joint load-clearance asymptotic near the two ceilings, optimal support cardinality, old full test suite, full FE or experiment is claimed.

## Subsequent first-transition and joint-limit results

[First loss below the edge ceiling](FIRST_LOSS_BEFORE_EDGE_CEILING.md) proves a strictly positive separation in (E12) for every strict two-ceiling geometry, using an admissible release of the mean gap. [Joint count and clearance](JOINT_COUNT_CLEARANCE.md) proves (S7) for sufficiently dense discrete rows along (J1) and gives joint paths of rigid-row infeasibility.

## Subsequent sharp count and compatible-ceiling results

[Sharp critical capacity](SHARP_CRITICAL_CAPACITY.md) evaluates the logarithmic transition on the extreme rows. [Rotational ceiling](ROTATIONAL_CEILING.md) gives the inverse-stiffness expansion of S2 and the singular part of the inverse root S6 for nonzero compatible moment. The latter is a subsequent high-target limit.
