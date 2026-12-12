# Logarithmic minimum connector count and two-sided critical-regime bounds

Continuation of [JOINT_COUNT_CLEARANCE](JOINT_COUNT_CLEARANCE.md) at 8ceaeea. Motivated by the proposed arbitrary-layout multiscale cutoff and series-compliance hypothesis supplied by the researcher. Same full unilateral cone, periodic identical Kirchhoff–Love plates, fixed uniform compression, strictly positive permitted clearance, original B,G convention, and retained relative affine modes. Assume the hypotheses of SINGULAR_CLEARANCE_LAW, including the clamped-gap screen, and fix a target sigma_E<sigma<sigma_C. No single critical orbit, contact pressure shape, or finite modal field is assumed.

**Results:** (i) a layout-uniform supercritical obstruction; (ii) the sharp order of minimum feasible count, Theta(log(L/epsilon)); (iii) explicit two-sided effective-stiffness bounds in the critical logarithmic regime for equal grids. The critical-regime constants do not match. Neither an exact unilateral effective coefficient nor the sharp arbitrary-layout count prefactor is claimed.

**Continuation.** [Sharp critical capacity](SHARP_CRITICAL_CAPACITY.md) resolves the critical coefficient and the matching count prefactor. C5–C12 below retain their role as preliminary comparisons. [Rotational ceiling](ROTATIONAL_CEILING.md) treats the subsequent high-target limit.

## 1. Uniform multiscale modification for arbitrary layouts

Let n=floor(N/2), h=L/n for N>=2, and let P be any at most N sites on the two extreme rows. Project the left-row sites to the physical edge y=0, obtaining a finite set E of points on the periodic line, and treat the other edge by reflection. Use a fixed smooth edge-zero feasible trial u with G[u]=1, B[u]<=sigma_E+eta. Such trials are dense by the Fejer/polynomial repair argument of JOINT_COUNT_CLEARANCE §2. On a neighborhood of the edge, its gap satisfies |g|<=C_u y and |Dg|+|D²g|<=C_u.

Choose R=h/16 (or the smaller fixed geometric radius needed to keep the two edge neighborhoods disjoint). Put r_j=4^j 2epsilon for j=0,...,m-1, where m is the largest integer for which 2r_(m-1)<=R. In the supercritical regime m is positive and m~log(h/epsilon)/log 4. Define psi_j on the full cylinder by convolving the indicator of dist(z,E)<3r_j/2 with a nonnegative smooth unit-mass mollifier supported in a disk of radius r_j/4. Thus 0<=psi_j<=1, psi_j=1 if dist<=r_j, psi_j=0 if dist>=2r_j, and |D^l psi_j|<=C_l r_j^-l for l=1,2 by the L¹ norms of the differentiated mollifier. The convolution is of the union, not a sum of individual bump functions; the derivative constants are independent of clustering or multiplicity. The derivative supports are contained in r_j<=dist(z,E)<=2r_j and are disjoint for distinct j. The area of each support is at most C N r_j² (union bound). The empty edge needs no correction.

Set chi=m^-1 sum psi_j. At every connector of the corresponding row chi=1. On the overlap change only the sheet with its physical free edge there, by adding or subtracting chi*g, so the new gap is (1-chi)g. All corrections vanish outside the edge neighborhood, are H² on the whole respective sheet and preserve nonpenetration. On a derivative support, y<=2r_j. The product rule therefore gives
$$
 \|D²(\chi g)\|_2²
 \le C_u\left(NR²+m^{-2}\sum_{j=0}^{m-1}N\right)
 =C_u(NR²+N/m).
 \tag{C1}
$$
Indeed the term chi D²g costs O(NR²); each of Dchi Dg and g D²chi costs O(N/m²) at each scale, since its magnitude is O(1/(mr_j)). Disjoint derivative supports permit summing squares; the three product-rule terms are combined by the squared triangle inequality. Lower derivatives satisfy the same estimate for fixed bounded geometry (or by direct support integration). Both edges obey (C1) with the total count N, not a count per cluster. Hence uniformly over all layouts,
$$
 \|\widetilde u-u\|_{H²}²\le C_u\left(\frac1n+
 \frac{n}{\log(h/\epsilon)}\right)
 \tag{C2}
$$
when h/epsilon tends to infinity, n tends to infinity and m is sufficiently large. The constants depend on the fixed trial, material/geometry units, and mollifier, not the positions. The corrected fields exactly meet every rigid point constraint; G tends to one and normalization preserves the cone.

Define Sigma_N(epsilon) as the supremum over layouts of their rigid-point first stress, as in the supplied proposal. If n->infinity and log(h/epsilon)/n->infinity, (C2), followed by eta->0, gives limsup Sigma_N<=sigma_E. For the opposite bound choose equal grids, normalize rigid-grid minimizers (or approximate minimizers), use B<=sigma_C, uniform affine control from the zero row samples, weak H² and strong H¹ compactness, and uniform trace convergence. Dense grids force the limiting edge values to vanish; therefore liminf of their rigid stress is at least sigma_E. Consequently
$$
 \boxed{\Sigma_N(\epsilon)\longrightarrow\sigma_E
 \quad\text{if}\quad \log(h/\epsilon)/n\longrightarrow\infty.}
 \tag{C3}
$$
This upgrades the grid-only explicit supercritical statement of J4 to arbitrary layouts. A fixed target above sigma_E is then unattainable even with infinite point stiffness, eventually along every such path.

## 2. The logarithmic count theorem

Let N_min(epsilon,sigma) be the least count with finite feasible budget on the two extreme rows. It is finite for sufficiently small epsilon: choose a fixed kappa>kappa_star with F_s(kappa)>sigma and a sufficiently fine equal grid in J1. The following conclusions concern the asymptotic least count, not the count needed to attain a specified error tolerance in a finite grid.

If there were a sequence epsilon->0 with N_min/log(L/epsilon)->0, either a bounded-count subsequence would contradict J4 or a subsequence N_min->infinity would obey log(h/epsilon)/n->infinity (log n is negligible compared with log(L/epsilon)) and contradict (C3). Thus the liminf of the count ratio is positive. If the count ratio were unbounded above on a sequence, choose n of order sqrt(N_min log(L/epsilon)), rounded down, so 2n<N_min eventually and n/log(L/epsilon)->infinity. This satisfies J1 and recovers a feasible grid, a contradiction. Thus the limsup is finite. We have proved
$$
 \boxed{N_{\min}(\epsilon,\sigma)=\Theta(\log(L/\epsilon)).}
 \tag{C4}
$$
This proof does not presume monotonicity of the first stress in clearance. The implicit constants are geometry/target dependent. The unrestricted-strip count needed for a strict target can remain bounded as epsilon tends to zero by the final paragraph of JOINT_COUNT_CLEARANCE.

## 3. Exact local compliance of an unconstrained slope observation

For the critical regime take equal grids, n per row (phases arbitrary), h=L/n, with rho=lim log(h/epsilon)/n in (0,infinity). Put
$$
 A_f=\frac14+\frac{2}{(1-\nu)(3+\nu)},\quad
 r_f=\frac{L\rho}{\pi D_s} A_f,\qquad
 r_c=\frac{3L\rho}{4\pi D_s}.
 \tag{C5}
$$
Both r_f,r_c have units 1/N. They are different: A_f>3/4 for 0<nu<1/2. The subscript f denotes unconstrained free-edge/interior compliance; c denotes the explicit cutoff comparison, not the unknown sharp critical constant.

We first derive the spectral coefficient for the lower energy bound. Use the elastic B, not the indefinite target form. At longitudinal frequency k>0, rescale the transverse variable by k. The dimensionless half-line bending form for one sheet is
$$
 b[W]=\int_0^\infty (|W''|²+|W|²-2\nu\Re(W''\bar W)
                  +2(1-\nu)|W'|²)\,dz.
$$
At prescribed boundary value A and slope S the decaying minimizer is W=(A+(S+A)z)e^{-z}, and direct integration gives
$$
 b[W]=2|A|²+2(1+\nu)\Re(A\bar S)+2|S|² .
$$
The slope compliance is the (2,2) entry of the inverse of [[2,1+nu],[1+nu,2]], namely 2/[(1-nu)(3+nu)]. On the whole line the two decaying half-line solutions with matching physical value and opposite inward slopes give b=4|A|²+4|S|²; the slope compliance is 1/4. Multiplication by 1/(D_s k) restores the physical units for a derivative observation. At each physical overlap edge the gap slope is the difference of an interior and free-edge sheet slope. The two compliances add, giving A_f/(D_s k). The sign of the other inward slope is immaterial for the diagonal entry. This calculation drops nonpenetration locally, so it is only a compliance upper comparison for the actual unilateral microscopic problem.

For clarity, the high-frequency reduction used below can be proved without assuming exponential transfer error: the normalized elastic form on each rescaled interval controls the H² norm by 1-nu. For k->infinity, the free-edge observation has a half-line neighborhood of diverging width and the interior observation a whole-line neighborhood of diverging width. For a fixed finite vector of boundary/interior slope loads, bounded-energy maximizing sequences for the dual work 2ell(W)-b[W] have subsequences weakly convergent in H² on each fixed neighborhood. Separate the two edge neighborhoods on each sheet before passing to the limit; the nonnegative energy density and weak lower semicontinuity give the sum of local energies as a lower bound. Conversely compactly supported approximations of the local Riesz fields (cut off far from the observations) give independent matching lower dual values. This proves convergence of the finite-dimensional compliance matrix, including vanishing off-diagonal between separated observations, by polarization. For a divided difference over a rescaled step z0=k epsilon, its difference from the derivative functional has dual norm O(sqrt(z0)), from the integral Taylor remainder and the same coercivity. Consequently the two-inward-difference compliance matrix R_m, defined relative to the *transverse* B form (the common longitudinal factor L is not included), satisfies
$$
 D_s k R_m=A_f I+o(1)\quad(k\to\infty,\ k\epsilon\to0),\qquad
 \|R_m\|\le\frac{C}{D_s k}\min(1,(k\epsilon)^{-2}).
 \tag{C6}
$$
The second bound follows from the scaled H² value/derivative trace inequalities uniformly for intervals of width at least one. Matrix convergence in the first assertion is joint: for any tolerance choose large k and small k epsilon, using the local limit and the Taylor estimate. No point slope of an arbitrary two-dimensional H² field is sampled.

For fixed Fourier residue j, summing (C6) over m=j+ell n, ell nonzero, yields
$$
 \sum_{\ell\ne0} R_{j+\ell n}\ \longrightarrow\ r_f I .
 \tag{C7}
$$
Indeed the inverse-frequency sum up to |m| epsilon/L<=a (fixed small a) is L/(pi n) log(h/epsilon)+O_a(1/n); both signs are included. The remaining tail is bounded by O((1+|log a|)/n) using (C6). Let a decrease after the count limit. Arbitrary phases on the two rows multiply the off-diagonal terms by unit complex factors, and do not alter the diagonal limit or vanishing off-diagonal. The normalized Fourier coefficient convention is L^-1 int exp(-ik_m x) W dx; B=L sum of transverse elastic forms.

## 4. Lower stress comparison in the critical regime

For grid density Lambda with epsilon² Lambda->kappa>0 define F_{epsilon,n} as the grid first stress. Rigid grids correspond to exact zero gap at all samples. Normalized minimizing sequences have bounded B<=sigma_C+o(1), with bounded scaled sample square norm when kappa>0, and zero sample gap in the rigid case. The compactness argument of J1 gives a limit u in K_E, G=1, with inward slopes p=(p_L,p_R)>=0 a.e. The sampled scaled openings have subsequential weak measure limits a in L² on the two lines, a>=0, with squared norm bounded by the liminf of their sampled squares, by Cauchy–Schwarz against continuous tests and grid Riemann convergence.

Here the sampled inward differences need not converge to p. Let d denote their weak pairing limit, initially only for trigonometric tests. For a fixed real vector trigonometric test v of degree M, subtract the continuum pairing from the sampled difference pairing. The alias residual involves only frequencies m=j+ell n with |j|<=M and ell nonzero; different residues are disjoint for n>2M. By the dual Cauchy–Schwarz inequality and (C7), for each such v,
$$
 |\text{alias pairing}|²
 \le B_{\rm high}[u_n]\,(r_f+o(1))\|v\|_{L²}² .
$$
The longitudinal factor L is present on both sides of the dual calculation: B_high=L sum transverse energies and the dual factor L sum_j v_j^* (sum R) v_j. Subsequence limits for countably many test coefficients exist by boundedness, and the inequality extends to the dense trigonometric span. The continuum difference tends strongly to p in L² by the Taylor remainder and fixed-edge derivative compactness. Thus d is in L², and on a subsequence realizing the lower energy limit the alias defect e=d-p satisfies
$$
 \liminf B[u_n]\ge B[u]+\|e\|_2²/r_f .
$$
To see the additive B[u], first keep any fixed set of low modes, disjoint from the aliases for large n, apply weak lower semicontinuity to these and the high-frequency inequality to the aliases, and then increase the low-mode cutoff; finally take the supremum of |<e,v>|²/||v||² over finite-degree v. For a combined spring-plus-elastic liminf, extract a subsequence on which both nonnegative terms converge before this argument.

Nonpenetration implies at every sample scaled opening >= inward divided difference. Testing against nonnegative trigonometric polynomials, and using nonnegative Fejer approximation of continuous tests, gives d<=a a.e. Hence the limiting energy is bounded below by
$$
 B[u]+\frac{\|d-p\|²}{r_f}+\kappa\|a\|²,\quad a\ge0,\ d\le a .
$$
The pointwise minimum of the last two terms for p>=0 is kappa p²/(1+kappa r_f): for fixed a take d=min(p,a), then minimize on a>=0. Therefore
$$
 \boxed{\liminf F_{\epsilon,n}(\Lambda)
 \ge F_s\!\left(\frac{\kappa}{1+\kappa r_f}\right).}
 \tag{C8}
$$
For rigid grids a=0 and the same proof gives liminf rigid stress >=F_s(1/r_f). This bound does not establish that the unconstrained slope Riesz fields can attain equality while keeping the full gap nonnegative. In particular their boundary displacement response has not been shown admissible.

## 5. Upper stress comparison by an admissible two-sheet local modification

The upper bound has an explicit independent capacity constant, from a cone-preserving trial. Start with a fixed smooth edge-zero u in K_E (use the dense repaired Fourier-polynomial fields of §1). At each projected grid point use concentric disks with outer radius R=h/8 and inner radius r=2epsilon; the supports are disjoint on each edge, and the two edge neighborhoods are disjoint eventually. Let H=log(R/r). Choose a smooth radial chi equal to one in the core and zero outside R, linear in log radius with slope -1/(H+O(1)) except in two fixed-length log-coordinate transition intervals, where the first two log derivatives are O(1/H) and the profile is flat at its endpoints. For example integrate a smooth nonnegative density equal to one on [1,H-1] and zero outside (0,H), then normalize by its integral and subtract its cumulative fraction from one.

Modify the gap by -lambda chi*g, 0<=lambda<=1, with one third of the gap reduction assigned to the sheet crossing the edge (full disk) and two thirds to the sheet ending at the edge (half disk). On the part of the full disk outside the overlap use the smooth extension of g from the Fourier-polynomial trial; no nonpenetration constraint exists there. At either edge the signed displacement changes give exactly g_new=(1-lambda chi)g within the overlap. The corrected fields are full H² fields; sign and all connector conditions are respected. For a smooth edge-zero trial, locally g=p_i y_in+O(r_local²), with uniformly bounded Taylor remainders and derivatives.

The leading elastic energy of a radial logarithmic slope cutoff is obtained directly from f=r_local sin(theta) log r_local. Its polar orthonormal Hessian has diagonal entries sin(theta)/r_local and off-diagonal cos(theta)/r_local. Hence the bending density divided by D_s is
$$
 [(1-\nu)|D²f|²+\nu(\Delta f)²]
 =\frac{2(1-\nu)+4\nu\sin²\theta}{r_{\rm local}²}.
$$
Angular integrals are 4pi on the full disk and 2pi on the half disk. The energy of the cutoff times a linear y_in is thus D_s p_i² (4pi or 2pi)/H + O(p_i²/H²); the term linear in y_in times the constant part of the cutoff has zero Hessian, and the end transition annuli contribute O(1/H²). The higher Taylor remainder costs O(R²) per site: its value is O(r_local²), derivative O(r_local), and second derivative bounded; the cutoff product-rule estimates and support area give this bound. Cross terms with the leading correction vanish in the count limit by Cauchy–Schwarz since nR²->0 and the leading total energy is bounded. Cross terms with the fixed smooth base field likewise vanish as its local support energy tends to zero. The H¹ and L² norms of the corrections vanish by the support and gradient estimates, so G is preserved in the limit.

The coefficient for distributing one unit of slope reduction between sheets minimizes 4pi a²+2pi(1-a)² at a=1/3, giving 4pi/3. Sum over the samples; h sum p_i² converges to ||p||², hH->Lrho. The energy increment therefore tends to
$$
 \frac{4\pi D_s}{3 L\rho}\lambda²\|p\|²
 =\lambda²\|p\|²/r_c.
$$
At the connector chi=1, so scaled gap work tends to (1-lambda)²||p||² by smooth Taylor and Riemann convergence. For finite kappa minimize lambda²/r_c+kappa(1-lambda)² over [0,1]; its value is kappa/(1+kappa r_c). Normalize G, then approximate a minimizer of F_s at this coefficient by the dense smooth trials (slope traces converge in L²). For rigid arrays choose lambda=1, which imposes exact zero at every sample. This proves
$$
 \boxed{\limsup F_{\epsilon,n}(\Lambda)\le
 F_s\!\left(\frac{\kappa}{1+\kappa r_c}\right)}
 \tag{C9}
$$
and limsup rigid stress <=F_s(1/r_c). No actual discrete connector is moved to the physical boundary, and no pointwise derivative evaluation of a general H² field is used in the recovery; all pointwise Taylor estimates concern fixed smooth approximating trials.

## 6. Consequences and unresolved sharp coefficient

Combine (C8)-(C9):
$$
 \boxed{F_s((\kappa^{-1}+r_f)^{-1})\le
 \liminf F_{\epsilon,n}\le\limsup F_{\epsilon,n}
 \le F_s((\kappa^{-1}+r_c)^{-1}).}\tag{C10}
$$
Both constants are explicit and the bounds have the proposed series-compliance structure. For the rigid grid replace kappa^-1 by zero. They coincide in the limit rho->0, and both tend to sigma_E as rho->infinity, consistently with J1 and C3. But for fixed rho>0, r_f>r_c, so this is not an exact critical-regime law. The lower stress bound discarded microscopic nonpenetration in the compliance estimate; the upper stress bound used a particular admissible radial recovery, not an optimal obstacle cell.

At target sigma in (sigma_E,sigma_C), F_s has the unique positive root kappa_star. For equal grids define
$$
 \rho_{\rm suff}=\frac{\pi D_s}{L A_f\kappa_\star},\qquad
 \rho_{\rm fail}=\frac{4\pi D_s}{3L\kappa_\star}.
 \tag{C11}
$$
If rho<rho_suff, every fixed scaled stiffness kappa>kappa_star/(1-r_f kappa_star) is feasible eventually by strict lower stress margin. If rho>rho_fail, even rigid equal grids fail eventually, by strict upper stress margin. If rho<rho_fail, any finite limiting scaled budget attaining sigma needs kappa>=kappa_star/(1-r_c kappa_star). In the interval rho_suff<=rho<=rho_fail the bounds do not decide attainability at arbitrary stiffness; equality endpoints are not resolved. The same necessary inequality excludes bounded scaled budget subsequences with kappa tending to zero (compare monotonically with fixed small positive kappa). These are grid results, not a proof that equal grids optimize the critical regime among arbitrary point locations and weights.

For the unrestricted best count on the *two rows*, the sufficient grid result strengthens (C4) to the explicit one-sided prefactor estimate
$$
 \limsup_{\epsilon\downarrow0}
 \frac{N_{\min}(\epsilon,\sigma)}{\log(L/\epsilon)}
 \le\frac{2L A_f\kappa_\star}{\pi D_s}.
 \tag{C12}
$$
Take n=ceil(log(L/epsilon)/rho) with fixed rho<rho_suff and then rho->rho_suff. The matching arbitrary-layout lower prefactor remains unknown. The two comparison thresholds in (C11) differ by the factor 4 A_f/3, approximately 1.48773 at nu=0.3. In the notation of the supplied proposed law using D_r=D_s/2, the two comparison values for C_cap are 3/(8pi) and A_f/(2pi); they are not a computed value of the exact unilateral constant. Lambert W inversion of an assumed sharp threshold is algebraically valid, but an asymptotic leading count alone would not certify the subleading log-log term or a sharp finite integer count.

## 7. Verification and scope

The half-line energy, inverse entry, full/half angular integrals, and optimal split were independently checked with SymPy in this continuation:
~~~python
import sympy as s
x,nu,A,S=s.symbols('x nu A S', real=True)
w=(A+(S+A)*x)*s.exp(-x)
expr=s.diff(w,x,2)**2+w**2-2*nu*w*s.diff(w,x,2)+2*(1-nu)*s.diff(w,x)**2
assert s.simplify(s.integrate(s.expand(expr),(x,0,s.oo))-(2*A*A+2*(1+nu)*A*S+2*S*S))==0
M=s.Matrix([[2,1+nu],[1+nu,2]])
assert s.simplify(M.inv()[1,1]-2/((1-nu)*(3+nu)))==0
theta=s.symbols('theta',real=True)
z=2*(1-nu)+4*nu*s.sin(theta)**2
assert s.integrate(z,(theta,0,s.pi))==2*s.pi
assert s.integrate(z,(theta,0,2*s.pi))==4*s.pi
a=s.symbols('a',real=True)
z=4*s.pi*a*a+2*s.pi*(1-a)**2
assert s.solve(s.diff(z,a),a)==[s.Rational(1,3)]
assert s.simplify(z.subs(a,s.Rational(1,3)))==4*s.pi/3
~~~
The equivalent symbolic expressions were printed and verified in the executed check; this assertion-form snippet is provided for reproduction. No new numerical stress, contact solver, FE model, physical experiment or repository regression run. The new claims are analytical bounds, not a literature priority claim. The exact critical unilateral cell energy, matching optimal-layout prefactor, finite-count error control, first transition at practical clearances, and proposed cubic near-ceiling divergence are not established here.
