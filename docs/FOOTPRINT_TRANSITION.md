# Joint footprint radius and count: explicit periodic alias transition

## 1. Exact full-plane cell and its scalings

The footprint is a uniform circular average of radius a, and its adjoint is the same uniform traction; this is not a hole or a bearing-contact model. Use the homogeneous isotropic independent parallel facets and work-conjugate common port frame of STAGES_45_46 and RECTANGULAR_MIXED §2. First use the unloaded full-plane partial Fourier symbol, periodic longitudinal synthesis with factor 1/L. Fixed axial prestress is a lower-order perturbation at high longitudinal q, and interior finite-strip corrections are treated below. Set F(x)=2J_1(x)/x with F(0)=1. Put A0=sum 1/mu_i, B0=sum[1/(lambda_i+2mu_i)-1/mu_i+e_i²/D_i], Bn=sum 1/D_i and Be=sum e_i/D_i. For xi>=0 define
$$
 M_t(\xi)=\frac1{2\pi}\int_{\mathbb R} F(\xi\sqrt{1+v^2})^2
 \left[\frac{A_0}{1+v^2}I+
 \frac{B_0}{(1+v^2)^2}\operatorname{diag}(1,v^2)\right]dv,
$$
$$
 M_n(\xi)=\frac{B_n}{2\pi}\int_{\mathbb R}
 \frac{F(\xi\sqrt{1+v^2})^2}{(1+v^2)^2}\,dv,\qquad
 M_e(\xi)=\frac{B_e}{2\pi}\int_{\mathbb R}
 \frac{F(\xi\sqrt{1+v^2})^2}{(1+v^2)^2}\,dv .
$$
These functions are finite for all xi including zero. The matrix M_t is positive definite and M_n>0, because the full-plane elastic symbol is positive and the Bessel multiplier is not zero almost everywhere. Odd transverse terms integrate to zero. The full row compliance for Q=|q|>0 is exactly
$$
 R(q,a)=\frac1L
 \begin{pmatrix}
 Q^{-1}M_t(aQ)&-i\operatorname{sgn}(q)Q^{-2}M_e(aQ)e_x\\
 i\operatorname{sgn}(q)Q^{-2}M_e(aQ)e_x^T&Q^{-3}M_n(aQ)
 \end{pmatrix}
$$
with e_x the first coordinate vector in the tangent plane. The matrix is PSD by its work integral; this includes eccentric coupling and distinct facet material properties. Derivation: integrate the two-dimensional inverse membrane and bending symbols over eta=Qv, multiply by the squared disk multiplier, use the eccentric slope factors i q,i eta, and divide by L. No approximation of the footprint is made.

For N equal longitudinal stations, h=L/N, put \(\eta=2\pi a/h=2\pi aN/L\). Delete the zero harmonic of the pitch cell (equivalently use the aliases m=ell N, ell!=0 in the period L). The two signs cancel the odd mixed block exactly and the alias matrix equals
$$
 \mathcal A_{0,N}(a)=
 \operatorname{diag}\left(N^{-1}\mathscr T(\eta),N^{-3}\mathscr N(\eta)\right),
$$
$$
 \boxed{\mathscr T(\eta)=\frac1\pi\sum_{\ell\ge1}\frac{M_t(\ell\eta)}{\ell},
 \qquad
 \mathscr N(\eta)=\frac{L^2}{4\pi^3}\sum_{\ell\ge1}\frac{M_n(\ell\eta)}{\ell^3}.} \tag{1}
$$
These are explicit convergent Bessel-integral series for any eta>0. They are an exact cell **grid** transition, not a global arbitrary-layout minimization. For eta=0 the normal series still converges but the tangent series diverges: point tangential observations are not bounded in the original energy space. At fixed eta>0 and N->infty, for any fixed nonzero carrier j the congruence scaling by diag(N^(1/2)I_t,N^(3/2)) on both sides of its alias sum \(\sum_{\ell\ne0} R(q_{j+\ell N},a)\) converges to diag(T(eta),N(eta)). More generally this holds uniformly for eta in any compact subinterval of (0,infty). To see this use Q_{j+ell N}/(2pi N/L)->|ell| and dominated convergence in the integrals and sum: |F(x)|²<=C min(1,x^-3), so the scaled entries are bounded by C |ell|^-4, C |ell|^-5, C |ell|^-6 respectively for eta bounded below. The shifted mixed terms cancel in the limit, not exactly at finite j. This establishes a joint count-radius alias transition that is not obtained by substituting a_N into a fixed-radius asymptotic with an uncontrolled remainder.

For fixed prescribed target, uniform grids with a given footprint and fixed screw shape still admit the exact inverse-compliance correction \(B^{-1}I\preceq S_j(a)-H^{1/2}\mathcal A_{j,N}(a)H^{1/2}\) in the square one-row model. Here S_j(a) is computed with the same footprint at low modes, not with a point observation. In the rectangular/multirow case the sufficient grid dual majorant of RECTANGULAR_MIXED applies when row cross tails are controlled. Equation (1) describes the alias correction, not the variation of the continuous optimum itself as a changes.

## 2. Closed endpoint asymptotics

At zero the explicit integrals give
$$
 M_t(0)=\frac{2A_0+B_0}{4}I,\qquad M_n(0)=\frac{B_n}{4}.
$$
Consequently
$$
 \boxed{\mathscr N(\eta)\to \frac{L^2B_n\zeta(3)}{16\pi^3}
 \quad(\eta\downarrow0),}
$$
which equals the familiar point-normal interior alias constant (sum single-facet compliances in this normalization). For tangent channels
$$
 \boxed{\mathscr T(\eta)=\frac{2A_0+B_0}{4\pi}
 \log(1/\eta)I+O(1)\quad(\eta\downarrow0).}
$$
Proof: the Taylor bound |F(x)^2-1|<=C min(x²,1) and the integrable tangent rational weights give M_t(xi)-M_t(0)=O(xi) for 0<xi<=1, by splitting at |v|=1/xi. Sum the errors for ell<=1/eta, which are O(1), and use M_t(xi)=O(xi^-3) beyond that cutoff. The harmonic sum gives the logarithm. For normal use dominated convergence and the absolutely summable ell^-3 weights. The small-eta tangent coefficient is the same logarithmic capacity coefficient that appears in STAGES_45_46. This limit is not a license to use a point membrane spring.

At the opposite limit define
$$
 J_t=\operatorname{diag}(4A_0/3+16B_0/15,\ 4A_0/3+4B_0/15),\qquad
 J_n=16B_n/15 .
$$
The Bessel asymptotic and the oscillatory transverse integral (Riemann–Lebesgue after change of variable sqrt(1+v²)) give
$$
 \xi^3 M_t(\xi)\to 2J_t/\pi^2,\qquad
 \xi^3 M_n(\xi)\to 2J_n/\pi^2 .
$$
The uniform bound xi³||M(xi)||<=C for xi>=1 allows dominated convergence over ell, hence
$$
 \boxed{\mathscr T(\eta)\sim\frac{2\zeta(4)}{\pi^3\eta^3}J_t,\qquad
 \mathscr N(\eta)\sim\frac{L^2\zeta(6)}{2\pi^5\eta^3}J_n.}
$$
The matrix asymptotic is in norm after scaling by eta³. Substituting eta=2pi aN/L yields exactly the N^-4 and N^-6 fixed-radius constants of RECTANGULAR_MIXED §9 for the pitch-center alias, verifying both length and zeta factors. The two endpoint limits here follow after forming the explicit transition. They do not by themselves prove uniform optimization over arbitrary moving layouts or all simultaneous parameter sequences.

## 3. Finite interior strips and folded assemblies

For a fixed eta in a compact positive interval, a=eta L/(2pi N)->0, with row centers a fixed positive distance from free/clamped transverse boundaries. The high-frequency boundary correction of RECTANGULAR_MIXED §6 is exponentially small uniformly for the shrinking footprints, since their distance to boundaries stays positive and their normalized traction has total mass one. Fixed axial prestress contributes a relative O(Q^-2) in the bending inverse for large q. To justify this estimate in the integral, compare the denominator D(q²+eta_y²)² with its geometric term of order q² (or a uniformly lower-order symbol); their ratio is O(Q^-2) uniformly in the transverse wave number eta_y. The same termwise bound and Bessel majorants prove the transition for an interior straight finite strip at fixed eta. For distinct row centers a fixed distance apart, the shrinking footprint supports eventually have positive separation, so the off-row boundary and direct interior Green responses have exponential high-q decay. The separated-row grid majorant therefore persists. Coupling through actual corners needs the separate hypotheses in §4 below.

A physical constraint that footprints of distinct screws may not overlap forces a<=h/2 for a single row, i.e. eta<=pi. Thus the mathematical eta->infty/fixed-a N->infty regime with overlapping distributed observations is not physically admissible under that constraint. A minimum spacing independent of N would instead cap the count at fixed length. Neither restriction is incorporated into the arbitrary-node theorems.

## 4. Interior principal symbol in nonparallel folded sections: a conditional local transfer

Consider a finite number of straight homogeneous plate facets, each with its local longitudinal Fourier membrane and bending state. Let corner/interface conditions be linear, work-conjugate, and self-adjoint, imposed at the transverse endpoints, with fixed prestress and no higher-order destabilizing terms. Assume the assembled high-q problem is coercive and its inverse, with endpoint work data in derivative-scaled norms, grows at most polynomially in Q. These are actual spectral conditions on the corner states, not automatic from a drawing. Assume each entire footprint has a fixed positive distance from all corner lines, and use constant real transport maps J_{r,i} from local membrane/slope/normal observations to the common purchased port. Use a block decomposition by physical derivative orders for which these maps respect the scaled symbol, or explicitly recompute the mixed-order principal matrix after the transport.

Then a high-frequency source on an interior facet has its local full-plane particular solution and a homogeneous correction on every facet. Its residual endpoint data are polynomial times exp(-cQ delta). By the assumed polynomial bound, the correction coefficients have that same exponential smallness up to polynomial factors; propagation into an interior observation preserves it. Equivalently, one may use the decaying solutions from both endpoints on each facet, whose local derivative-scaled boundary matrices remain uniformly invertible for large Q by positive half-line work. The full endpoint solve accounts for the actual corner rotations and force maps. Hence the leading self symbol at row r is the sum of the local full-plane symbols congruenced by J_{r,i}; cross-row scaled limits vanish for distinct physical interior centers on the same facet as in RECTANGULAR_MIXED §6, and for centers on different facets by the exponential correction. A coincident port on a shared facet must be grouped as a single coupled row rather than treated as separated. This proves the interior transfer under the stated polynomial resolvent hypothesis, for fixed disk radius and also for the compact-eta shrinking grid regime of §3. It is not a proof of that hypothesis for all folded sections, and does not apply to footprints touching folds, where corner-dependent symbols can enter at leading order.

## 5. What remains open about the shrinking-footprint optimization

Equations (1) and the endpoint limits solve the periodic grid alias transition in closed integral-series form. The global lower bound for arbitrary layouts at eta fixed is not established: the high-frequency force-defect proof for a fixed summable power tail cannot simply be made uniform in a->0. For example the total tangential symbol norm grows logarithmically as a->0 and its low-mode restricted coercivity and observation norms require uniform control. A Bessel-weighted scalar moment minorant with a sharp finite-eta coefficient has not been proved. Nor is the sharp optimum with non-overlap or independent orientations established. Keep these questions distinct from the exact grid correction and the separate near-ceiling N,K cell limit in STAGES_29_44.


## 6. Nonparallel local patches can eliminate the fast normal force space

For independent planar interior patches with common three-component translational observation, map each local tangent and normal basis by its orthogonal physical frame. At a fixed positive disk radius, the leading Q^-4 contribution from patch i is a positive definite two-dimensional tangent matrix transported onto the physical plane \(n_i^\perp\), with zero on n_i. If its tangent eigenvalues lie between positive c_i and C_i, its contribution lies between \(c_i(I-n_in_i^T)\) and \(C_i(I-n_in_i^T)\). The Q^-5 mixed and Q^-6 normal terms are lower order in the ordinary three-component coordinates. For two nonparallel normals the sum of the tangent matrices is positive definite: its kernel is the intersection of the two normal lines, which is zero. Thus the full common translational port has all three principal powers equal to 4, and the fixed-footprint coupled theorem gives a quartic law for every visible active polarization under its carrier hypotheses. There is no direction that is normal to both nonparallel facets.

For equal lower tangent coefficient c and angle theta between the normals, the smallest eigenvalue of the tangent lower comparison is \(c(1-|\cos\theta|)\), and similarly an equal upper coefficient C gives an upper comparison \(C(1-|\cos\theta|)\). The third eigenvalue of the projector sum is 2. Thus the weakest slow coefficient is of order theta² as theta->0, for uniformly bounded positive local tangent coefficients. The same reasoning applies to the logarithmic capacity matrix of STAGES_45_46 in the point limit. These results use independent local patches and real physical port transport, not a claim that a given folded bolt can impose all translations without eccentric lever arms. In a joint angle/count limit the mixed and normal terms and changes in carrier maps must still be retained; the fixed-angle quartic theorem is not uniform as theta->0. The local folded transfer of §4 states the additional global resolvent hypothesis needed before using these matrices in a folded assembly.

## Scope of the unloaded transition constants

The displayed moving-radius series and closed unloaded constants use the unloaded membrane symbol. If the translational initial-stress work acts on membrane fields, use the prestressed Fourier inverse of PRESTRESSED_DISK_SYMBOL in the integrands; bounded fixed membrane stress is not a lower-order term in that operator. The proof of the finite-strip interior transfer needs the prestressed half-line coercivity test. No prestressed moving-radius global optimum or new unloaded-series coefficient is asserted here.
