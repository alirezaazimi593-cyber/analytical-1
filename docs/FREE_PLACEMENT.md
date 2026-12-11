# Sharp cost for screws free to move across the overlap

## Statement

Use the periodic, bilateral two-plate model and the notation of [the matrix row theorem](MULTIROW.md). Permit each scalar opening spring to be placed **anywhere** in $\mathbb T_L\times[\epsilon,o-\epsilon]$, with $0<\epsilon<o/2$ fixed. There is no minimum spacing or lower bound on individual positive spring stiffnesses. Take $0<\nu<1/2$ on the simple first even transverse branch of each sheet, with its sine/cosine and two-plate multiplicities, isolated from the other free levels as in the [spectral screens](SPECTRAL_CERTIFICATES.md). Use fixed prestress and a fixed target $\sigma_0+d$. For all sufficiently small positive $d$, the minimum continuous budget is $K_*=2b_*$ with $b_*=L\Lambda$ as given by the two-row matrix formula. The infimum $K_N^{\rm free}$ over all placements of at most $N$ springs satisfies
$$
 \boxed{\lim_{N\to\infty} N^3(K_N^{\rm free}-K_*)
 =16L^4\Lambda^2 H_I/D_r .}
$$
Any design sequence attaining this coefficient assigns asymptotically half the screws to each side when sites are classified by the nearer extreme permitted row. These are internal screw rows at positive clearance from the actual free plate edges. The result is sequential in the sense that $d$ and the clearance are fixed while $N$ grows. No geometry-independent value of the onset interval is asserted.

The proof also provides a transfer criterion for other sections: an exact exposed continuous carrier with unit-modulus row traces, a linear loss away from those rows, bounded Hölder-continuous point observations on the positive complement with transverse exponent above $1/2$, and the full-rank moment and separated-row symbol conditions below suffice. This version uses a single complex carrier as the optimality witness, with the conjugate carrier included in stability.

## 1. An exact critical witness

Write the target form as $-a^*Da+\|f\|_F^2$ plus its affine kernel, where $a$ contains all negative carrier amplitudes. For the optimal two uniform symmetric rows the smaller eigenvalue of $A_1=T_1D_1^{-1}T_1^*-R_1$ is simple for small $d$. Indeed $D_1=d I$ with the energy normalization of the row theorem. The two eigenvalues of $T_1T_1^*$ are proportional to $(\phi_h-\phi_l)^2$ and $(\phi_h+\phi_l)^2$, with strictly distinct positive traces. The former row direction has opposite row amplitudes. Reflection leaves the two parity directions invariant under $R_1$, which stays bounded at onset after removal of negative carriers. Hence the smaller eigenvalue still has that same direction. The exact critical field for this uniform design at the target has complex phase $e^{i\theta}$ and real gap amplitude $g(y)$ with endpoint values $-1,1$, after phase and scale choice. For a real system the complex test packages two real phase tests; positivity for real fields is equivalent to positivity of the complexified Hermitian form.

Here $b_*=1/\lambda_{\min}(A_1)=O(d)$. For more detail about regularity, the carrier row force has components $b_*(-1,1)$. Its negative amplitudes are $D_1^{-1}T_1^*b_*(-1,1)^T$, along the equal-amplitude plate mode. Its positive complementary field is the bounded complementary inverse applied to the negative of the row force, of norm $O(d)$ in the one-harmonic $H^2_y$ space. The embedding into $C^1_y$ and endpoint normalization thus give $g=F/|F(\epsilon)|+O(d)$ in $C^1$ with the sign convention of [the base gap](CONTACT_PATCH.md). Here $F(\epsilon)<0$, $F(o-\epsilon)>0$ and $\min F'>0$. In particular $g'$ stays positive, the midpoint has zero trace by symmetry and
$$
 |g(y)|\le1,\qquad 1-|g(y)|^2\ \ge c\,\ell(y),\qquad
 \ell(y)=\min(y-\epsilon,o-\epsilon-y)
$$
for a constant $c>0$. This follows by integrating the lower derivative bound toward the nearest endpoint and using $1-g^2\ge1-|g|$. The proof only needs this slack inequality and the endpoint normalization. At larger target loads they would need to be checked again.

## 2. Budget excess controls transverse displacement of the reactions

Let $\mu_* = \sum_r b_*\,d\theta/(2\pi)\,\delta_{y_r}$ and $p_*=g(y)e^{i\theta}\mu_*$. Write $C_E,C_F$ for evaluations of the negative and complementary fields, including evaluations throughout the allowed region. Let $\|p\|_R=\|C_F^*p\|_{F'}$ in the positive target energy metric. The equilibrium equations of the witness are
$$
 C_E^*p_*=Da_*,\qquad
 g(y)e^{i\theta}= C_E a_* - C_F H_F^{-1}C_F^*p_* ,
$$
where $H_F$ is the positive form on $F$. The affine balance holds by the nonzero phase. Testing equilibrium also gives $a_*^*Da_*=K_*+\|p_*\|_R^2$ since $|g|=1$ on both rows.

For any feasible finite design $\{(k_i,\theta_i,y_i)\}$, apply (1) of the [row proof](MULTIROW.md) with demand $Da_*$, now using the actual site evaluations. The same Legendre proof applies off the rows. There exist forces $p_i$ with $C_E^*p=Da_*$, $Z^*p=0$ and $\sum|p_i|^2/k_i+\|p\|_R^2\le a_*^*Da_*$. Completing squares about $k_i g_i$ and $p_*$, with $g_i=g(y_i)e^{i\theta_i}$, gives the exact inequality
$$
 \Delta:=\sum k_i-K_*\ \ge
 \sum k_i(1-|g_i|^2)
 +\sum |p_i-k_i g_i|^2/k_i+\|p-p_*\|_R^2 . \tag{1}
$$
The cross terms cancel by $C_E^*p=Da_*$ and the witness gap equation. The witness also proves the continuous global lower bound simply by testing any feasible stiffness measure on its critical field; the two uniform rows attain it.

By the constructive grid upper bound we need only consider sequences with $\Delta=O(N^{-3})$. Then $\sum k_i\ell_i=O(\Delta)$. Move each **force**, with its phase and weight unchanged, to its nearer extreme permitted row, writing $\widetilde p$ for the resulting measure. This operation serves only in the proof; feasibility of a projected spring layout is unnecessary. For any fixed $1/2<\alpha<1$, Hölder's inequality, bounded total stiffness and (1) give
$$
 \sum |p_i|\ell_i^\alpha
 \le \sum k_i\ell_i^\alpha+
 \left(\sum |p_i-k_i g_i|^2/k_i\right)^{1/2}
 \left(\sum k_i\ell_i^{2\alpha}\right)^{1/2}
 =O(\Delta^\alpha+\Delta).
$$
The fixed complementary target norm controls the plate $H^2$ norm, which controls $C^{0,\alpha}$ on each bounded strip. Therefore $\|\widetilde p-p\|_R=O(\Delta^\alpha)=o(N^{-3/2})$. The same bound holds on each smooth negative carrier observation and each affine observation. From (1),
$$
 \|\widetilde p-p_*\|_R^2\le \Delta+o(N^{-3}). \tag{2}
$$
This is where stiffness concentration by itself would have been insufficient. Control of the *reaction* discrepancy is needed at half the energy exponent.

## 3. The sharp lower bound after moving the forces

Let $N_r$ count sites assigned to row $r$ and use the rowwise Fourier moment $\widehat{\widetilde p}_r(m)$. The negative moment constraints at $m=1,-1$ and the invertibility of $T_{\pm1}$ give
$$
 \widehat{\widetilde p}(1)=b_*(-1,1)^T+O(\Delta^\alpha),
 \qquad \widehat{\widetilde p}(-1)=O(\Delta^\alpha).
$$
Affine balance and invertibility of the two-row affine value matrix likewise give $\widehat{\widetilde p}(0)=O(\Delta^\alpha)$. The difference $\widetilde p-p_*$ is supported on the two fixed rows and $p_*$ has only harmonic 1. Drop its nonnegative energy at frequency 1. For all other frequencies use the truncated matrix minorant from the [row proof](MULTIROW.md). A missing minorant at $m=0,-1$ now costs only $O(\Delta^{2\alpha})=o(N^{-3})$ since their moments are small. The Hardy bound can consequently be used with the **entire** demodulated sequence, even for clustered sites with complex forces. For any fixed $\eta>0$ sufficiently small this gives from (2)
$$
 \Delta+o(N^{-3})\ \ge\ \sum_{r=1}^2
 |\widehat{\widetilde p}_r(1)|^2
 {2(1-\eta)\gamma_r\over\Gamma(3)}
 \int_0^T {u^2\over e^{N_ru}-1}\,du .
$$
Both carrier moments tend in magnitude to $b_*>0$. Bounded counts are impossible and the inequality then forces each $N_r$ to be at least a positive fraction of $N$. On a subsequence with count fractions $\alpha_r$, multiply by $N^3$ and send $\eta$ to zero. The lower coefficient is at least $\sum_r 2\zeta(3)\gamma_r b_*^2/\alpha_r^3$. Equal interior symbols give its unique minimum at $\alpha_1=\alpha_2=1/2$. The two-row grids attain that coefficient in the unrestricted class, proving the theorem. The count conclusion follows from strict convexity in the two fractions. Uniqueness of the positions at a finite count is a different question.

If $|g|$ has a plateau or a vanishing endpoint derivative, (1) gives a weaker concentration scale. If tangential point observations are used on $H^1$, the continuity needed in (2) can fail. For active contact the dual identity acquires a cone constraint and pressure multipliers. The present unrestricted result has none of those three cases as a corollary.

## 4. A quantitative sufficient bilateral onset radius

The following is a conservative explicit certificate, not the largest possible onset interval. Use transverse energy B_q and G_q=t q^2 int |W|^2 without the common length factor. Let lambda2 be any lower bound for all positive free levels other than the first pair (both phases); choose dbar>0 with sigma0+dbar<lambda2 and alpha=1-(sigma0+dbar)/lambda2. On the stable transverse complement Q_d>=alpha B_q for d<=dbar. Write Delta=phi_h-phi_l>0, Sigma=phi_h+phi_l, gamma0=min F'>0. Define
$$
 U_0=[D_s(1-\nu^2)]^{-1/2}q^{-2},\quad
 U_1=[2D_s(1-\nu)]^{-1/2}q^{-1},\quad
 U_2=D_s^{-1/2}+|\nu|q^2 U_0,
$$
$$
 U=U_0/\sqrt b+\sqrt b\,U_1,\qquad
 V=U_1/\sqrt b+\sqrt b\,U_2.
$$
The completed bending square bounds the L2 norms of W,W',W'' by U0,U1,U2 times sqrt(B_q). The elementary one-dimensional estimate sup|f|<=||f||/sqrt(b)+sqrt(b)||f'|| then bounds single-sheet value and slope by U,V. For two sheets the relative observation C_y has norm <=sqrt(2) U, its derivative <=sqrt(2)V, and the stacked two-row C has norm <=2U in the B_q metric. The stable inverse row matrix in line normalization therefore has norm <=4U²/alpha, and |partial_y C_y Q_F^-1 C^* z|<=4UV/alpha for z=(-1,1).

At the fundamental the two eigenvalues of the negative contribution to the target design matrix are Delta²/d and Sigma²/d. The positive-complement compliance is PSD and has norm <=4U²/alpha; reflection diagonalizes it in the same two parity directions. Thus the matrix is positive and its smaller eigenvalue is in the difference-row direction whenever d<alpha Delta²/(4U²) and d<alpha(Sigma²-Delta²)/(4U²). The unnormalized exact critical relative trace has the form
$$
 \frac{\Delta F(y)}{d}-C_y Q_F^{-1} C^*z .
$$
Its derivative stays strictly positive if d<alpha Delta gamma0/(4UV), and its row values are opposite by symmetry. Normalizing its positive right row value gives the exposed witness of section 1. Hence the proof of the free-location theorem holds throughout
$$
 0<d<d_{\rm cert}:=
 \min\{\bar d,\alpha\Delta^2/(4U^2),
 \alpha(\Sigma^2-\Delta^2)/(4U^2),
 \alpha\Delta\gamma_0/(4UV)\}.
$$
This is an explicit analytic sufficient radius using only the elementary transverse shape and the spectral screens. It covers all competing positions and weights, not just the grids. For less conservative evaluation one may use the exact parity eigenvalues and derivative of the full transfer kernel instead of the norm estimates.

For b=150, o=20, epsilon=5, L=1000, E=200000, t=1.5, nu=.3 in the benchmark units, take lambda2=Et²(2q)²/12=5.92176264 MPa (the second transverse lower bound is larger) and dbar=lambda2/2-sigma0, alpha=1/2. Substitution using the reported first free root and normalized analytic shape gives Delta=.07310400127, Sigma=21.48207702, gamma0=.01461672176, U=15.34648772, V=.1089274664. The four entries of the minimum are approximately 1.4670483, 2.83644468e-6, .2449286, 7.99014651e-5 MPa. These evaluations used high-precision arithmetic, not directed rounding.

One can avoid the historical root entirely for a coarser exact certificate. Set chi_min=sqrt(1-nu²), C0=cosh(sqrt(2)qb/2), A0=(chi_min-1+nu)/[(2-nu)C0], n0=2C0 sqrt(tq²b). In the even positive cosh representation with the slow coefficient set to one, the fast coefficient is between A0 and one by the moment condition; its normalization divisor is at most n0. The cosh power series gives
$$
 \Delta\ge (A_0/n_0) q^2[(b/2-\epsilon)^2-(b/2-o+\epsilon)^2]/2,\quad
 \gamma_0\ge (A_0/n_0)q^2(b-o),\quad
 \Sigma^2-\Delta^2\ge 4/n_0^2 .
$$
Here the benchmark's two evaluation coordinates are nonnegative; the squared coordinate difference is positive for any 0<epsilon<o/2 and o<b by reflection. Use dbar=lambda2/2-D_s q²/t (positive for this example), alpha=1/2, and substitute these three explicit lower bounds for Delta,gamma0,Sigma²-Delta² in the minimum. This exact root-free expression is approximately 9.57638e-8 MPa, hence d<9e-8 MPa is a deliberately rounded-down sufficient interval for this reference example (the expression itself is the certificate). The estimate is not evidence that the theorem fails at larger d. In particular a target of 1.51 MPa needs a sharper parity/derivative verification; no largest d_max is claimed.
