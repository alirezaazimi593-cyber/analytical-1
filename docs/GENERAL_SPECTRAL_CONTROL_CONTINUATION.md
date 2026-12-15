# General spectral control: multiscale design, conic cells and sharp localization (G225–G292)

This is the analytical research continuation from conversation stages 371–483, with equations and proof arguments consolidated rather than copied verbatim. See [G55–G178](GENERAL_SPECTRAL_CONTROL_EARLY_CONTINUATION.md) for the recovered earlier developments and [G293–G304](GENERAL_NORMAL_SHEAR_SATURATION.md) for the full-field shear condensation. The missing sequence G179–G224 is not supplied. The labels G225–G292 are conversation labels; they do not replace the journal's theorem numbering. Claims dependent on unavailable earlier lemmas are conditional. Throughout, independent review remains necessary.

## 1. Basic model and exact second-order repair (G225–G234; stages 371–391)

Use V,B,G,H,P,C of [G1](GENERAL_SPECTRAL_CONTROL.md). Full-field, prescribed-stress model, homogeneous contact independent of design, positive measures xi of freely divisible stiffness, at most N sites. Let Q=B-sigma_* G, C_p=(g,sqrt(r_x)s_x,sqrt(r_y)s_y), S_xi=integral C_p*C_p dxi. Normal point openings on H² plates and fixed averaged H¹ membrane slips and slopes; eccentricity included. No factor 1/2. Both longitudinal edges of the reference plates are free, sites strictly interior. Neither variable prestress nor a mandatory minimum spring stiffness is included. Define K_N as inf of xi(P) subject to Q+S_xi>=0 on H. K*=K_inf, xi*=K*mu*, mu* probability, K*>0. Assume strict attainable target and a continuous optimum, with a compact family of normalized critical fields
$$
\mathcal U_*=\{u\in H:(Q+S_{\xi_*})[u]=0,\quad S_{\mu_*}[u]=1\}.
$$
F_u(p)=|C_pu|², integral F_u dmu*=1. A balanced global certificate is a probability pi on U* with Phi_pi(p)=integral F_u(p)dpi<=1 for every p in P. Denote this set P_P; P_S tests only the given support paths S and is potentially larger. Use joint continuity and existence of a global certificate.

Suppose a recovery rule xi_N^0=K*mu_N approaches xi*, E_N=S_(xi_N^0-xi*)=O(t_N) in operator norm, t_N->0, with uniformly controlled stable slices and near-critical direct work. Its deficit at scale t_N² is bounded by R(u), continuous on U*. Deficit means release minus direct work, not just complementary energy. For a finite positive atomic correction zeta, set
$$
\xi_N^{new}=[K_*+t_N^2(d-\zeta(P))]\mu_N+t_N^2\zeta,\qquad
D_\zeta(u)=\int_P(F_u(p)-1)d\zeta(p).
$$
Total mass K*+t_N² d, weights nonnegative eventually for fixed correction. The new operator perturbation is O(t_N²). Stable optimizers have norm O(t_N); evaluating objectives at both optimizers changes release by O(t_N³) even if the contact set changes. Direct work changes by t_N²[d+D_zeta(u)]+o(t_N²). Therefore d+D_zeta(u)>R(u) uniformly on the critical family suffices under the near-critical hypotheses (not from critical tests alone).

**G225–G227.** Sion minimax on compact probabilities and the positive cone of measures gives
$$
\mathfrak C_P(R)=\inf_{\zeta\ge0,\ finite\ atomic}\sup_{u\in\mathcal U_*}(R(u)-D_\zeta(u))
=\max_{\pi\in\mathscr P_P}\int R\,d\pi.
$$
For fixed pi, any Phi_pi(p)>1 permits c delta_p, c->infinity and inf=-infinity. Otherwise inf occurs at zero. Finite atomic measures suffice by uniform approximation on compact jointly continuous observation family (or apply minimax to the convex set of finite atomic measures directly). If zeta(P)<=M,
$$
\mathfrak C_{P,M}(R)=\max_{\pi}\{\int R\,d\pi-M(\max_P\Phi_\pi-1)_+\}.
$$
Compactness gives limit as M->infinity equal to C_P. No bounded optimal correction is implied in the unbounded problem.

**G228–G230.** Reserve q sites for a fixed epsilon-optimal correction and build the recovery on N-q sites. If t_(N-q)/t_N->1, count and leading cost both preserved. First take N->infinity for fixed epsilon then epsilon->0. Hence limsup (K_N^free-K*)/t_N²<=C_P(R). In bilateral critical space dimension m normalize S_mu*|E=I; M(p)=g g^T+r_x s_x s_x^T+r_y s_y s_y^T. D_zeta=integral(M-I)d zeta lies in its finite conic hull. Conic dependence elimination reproduces it with q<=dim span{M-I}<=m(m+1)/2. For release matrix B_rho the exact reduced correction value is
$$
\inf\{d:dI+D_\zeta-B_\rho\succeq0,\ \zeta\ge0\}
=\max_{Y\succeq0,\ tr Y=1,\ tr(YM(p))\le1\ \forall p}tr(YB_\rho).
$$
Here equality of infima need not be attainment. This is an asymptotic construction, not a requirement on every optimal design. In abstract two-mode example B=diag(9,1), M=I on the rows, one off-row M=diag(2,1/2): minimize max(9-c,1+c/2), c=16/3 and coefficient 11/3 rather than 9. Main stiffness per site O(1/N), correction O(N^-3) in row regime.

**G231–G234.** For row recovery R_rho(u)=c3 integral k_*² g_u²/(D_rel rho³), c3=zeta(3)/(16pi³), integral rho=1. Minimizing max_pi over density by convexity and Holder yields
$$
\mathfrak C_P^*=c_3\max_{\pi\in\mathscr P_P}
[\int_S (k_*²\int g_u²d\pi/D_{rel})^{1/4}]^4,\qquad
\rho^*\propto(k_*²\int g_u²d\pi^*/D_{rel})^{1/4}.
$$
If row recovery and the unrestricted-location lower bound previously called G219–G220 hold, K_N^free=K*+C_P*/N³+o(N^-3). C_S* uses P_S. Thus K_N^row-K_N^free=(C_S*-C_P*)/N³+o(N^-3); equality of coefficients iff a maximizing row certificate is global (compactness and attained maxima). The repair eliminates the earlier common-maximizer hypothesis, not the mechanical lower/recovery assumptions. G219–G224 exact texts were unavailable; no unconditional free-placement theorem is inferred here. For arbitrary power tau_N=t_N² with tau_(N-q)/tau_N->1 same repair applies. Reference identical D_rel=Et³/[24(1-nu²)] gives prefactor 3 zeta(3)(1-nu²)/(2pi³Et³) when D_rel constant and integrated over the two paths. Four/six at onset is distinct from finite-load optimum and large-N law.

## 2. Dimension and order, cubature and count (G235–G246; stages 392–407)

For principal isotropic elastic operator D|kappa|^(2r) in mechanical dimension n, trace on d-dimensional smooth interior support, codimension c=n-d, direct integration in the normal frequencies gives
$$
(2\pi)^{-c}D^{-1}\int_{\mathbb R^c}(|k|²+|\eta|²)^{-r}d\eta
=\frac{\Gamma(r-c/2)}{(4\pi)^{c/2}\Gamma(r)D}|k|^{-p},\quad
p=2r-n+d.
$$
Require r>c/2 for integration, p>d (2r>n) for point observations of finite energy. For general uniformly elliptic homogeneous principal symbol the exponent remains, coefficient directional. Kirchhoff n=2,r=2: line p=3 and coefficient 1/(4D); area p=4 and coefficient 1/D.

**G236–G237.** On compact smooth support with bounded positive target density f, bounded below on an open patch, let e_N=inf positive N-atomic approximations in squared H^-s norm, s=p/2>d/2. Then e_N=Theta(N^-p/d). Lower: pack 2N disjoint balls radius h~N^-1/d inside positive patch, sum N nonnegative empty-ball tests, integral bounded below, H^s norm²<=C N h^(d-2s). Fractional s follows from difference seminorm and disjoint supports with bounded overlap estimates. Upper: partition into O(h^-d) regular charts/cells, match local polynomial moments to degree ceil(s)-1 by positive Caratheodory cubature (constant count per cell), local scaled Sobolev approximation ||v-Pv||_inf<=C h^(s-d/2)|v|_Hs, cell mass O(h^d), sum by Cauchy–Schwarz. Thus norm O(h^s). Holds for general locations and positive weights, not fixed prescribed sites. In mechanics requires norm-equivalent effective kernel and nondegenerate force: exponent 1+(2r-n)/d.

**G238–G241.** Homogeneous torus cell energy E=sum_{k!=0}|mu_hat(k)|²/|2pi k|^p. Replicate n-point probability on m^d cells with weights divided by m^d. Fourier support m Z^d, energy exactly m^-p E. Monotonicity and m=floor((N/n)^(1/d)) imply
$$
\mathfrak Q_{d,p}=\lim N^{p/d}e_N=\inf_n n^{p/d}e_n\in(0,\infty).
$$
Same for homogeneous elliptic anisotropic symbol. Heat sum F(t)=sum exp(-4pi²t|k|²)|mu_hat|² >=1/[N(4pi t)^(d/2)] by nonnegative periodized heat kernel and sum weights²>=1/N. Integrate (F-1)t^(p/2-1)/Gamma(p/2) up to t0=N^-2/d/(4pi):
$$
\mathfrak Q_{d,p}\ge \frac{2d}{p(p-d)(4\pi)^{p/2}\Gamma(p/2)}.
$$
Circle exact via Hardy-Blaschke bound in early continuation: Q_1,p=2 zeta(p)/(2pi)^p. Square area p=4: Q_square=beta(2)/(24pi²). Triangular unit-area lattice sum gives Q_triangle=3 L(2,chi_-3)/(64pi²). Original bracket 1/(32pi²)<=Q_2,4<=Q_triangle; stronger unconditional bracket and conditional equality already in [P3, P7–P10](PLANAR_CUBATURE_CONSTANT.md). Do not cite a lattice-only optimality result for arbitrary weighted configurations.

**G242.** Rectangular fixed halfwidths h_x,h_y, chi(k)=sinc(h_x k_x)sinc(h_y k_y). Membrane/eccentric shear compliance <=C |chi|²/|k|², order -6 off axes but order -4 on axes. For homogeneous constant force and n-by-n grid N=n² on unit torus, with tau_j={2n h_j}, exact leading axis sum (for membrane compliance M_j)
$$
E_t=\sum_{j=x,y}\frac{F_t^T M_j F_t}{48h_j²N²}\tau_j²(1-\tau_j)²+O(N^{-3}).
$$
Uses sum sin²(pi m tau)/m^4=pi^4 tau²(1-tau)²/6; non-axis remainder O(n^-6). Include eccentric terms separately. This is a grid counterexample to automatic lower-order shear, not a general optimum.

**G243–G246.** Given a local additive model integral A rho^-beta, beta=p/d, density normalized, Holder yields rho* proportional to A^(1/(1+beta)) and value (integral A^(1/(1+beta)))^(1+beta). For two-plate cone a nondegenerate global normal certificate on an interior d-patch and shear-free feasible bumps delta w1=qg/2, delta w2=-qg/2, delta v1=e1 grad delta w1+e2 grad delta w2 show excess >=c N^-(1+2/d): q vanishes at sites, work on continuous rule bounded below, H² norm²<=C N h^-2, optimize amplitude. Requires product estimates and local feasibility, not just a positive symbolic coefficient. Bilateral complementary coercivity and finite critical space E: match local polynomial and all critical pair observation moments with positive weights (constant extra count per cell), then E_N|EE=0 and ||E_N||=O(N^-p/(2d)) assuming C maps into H^(p/2) algebra. Schur correction O(||E_N||²) repaired by budget of same order if S_mu*|E>0. For cone slices require uniform one-sided direct-work error O(N^-p/d) on near-critical fields in addition to operator bound. Thus price Theta under respective lower and upper assumptions, not universal over all contacts. Rectangular footprints need trace estimates rather than unjustified smooth H² mapping.

## 3. Homogeneous normal–shear cells and directional removal (G247–G255; stages 408–425)

Full homogeneous unit surface torus, real constant per-component normal force F_alpha, membrane force T_alpha and eccentric vector E_alpha, common probability mu. Fourier forcing at k!=0:
$$
q_{w,\alpha}=\hat\mu(k)[F_\alpha+i\chi(k)k^TE_\alpha],\quad
q_{v,\alpha}=\hat\mu(k)\chi(k)T_\alpha,\quad
L_\alpha(k)=\mu_\alpha|k|²I+(\lambda_\alpha+\mu_\alpha)kk^T .
$$
Here mu_alpha is Lamé modulus, not the probability. Symmetric real footprint gives exact free energy separation E_nt=E_n+E_t with
$$
E_n=A_n\sum|\hat\mu(k)|²/|k|^4,\quad A_n=\sum F_\alpha²/D_\alpha,\quad
E_t=\sum|\hat\mu|²|\chi|²\sum_\alpha[(k^TE_\alpha)²/(D_\alpha |k|^4)+T_\alpha^TL_\alpha^{-1}T_\alpha].
$$
No cross term because real and imaginary coefficients share the same Fourier amplitude; not for arbitrary independent force densities. Frequency k=2pi integer.

For integer nonsingular matrix A, pull back an arbitrary n-site rule under A^T on torus, distribute each weight over J=|det A| preimages. Exact Fourier support A Z^d, coefficient mu_hat(l) at A l, number<=nJ. Choose d=2, A_j=[[j,-b_j],[b_j,j]], b_j=floor(j theta), theta irrational, s_j=sqrt(j²+b_j²). A_j=s_j R_j, R_j tends to an irrational-slope rotation. Normal energy scales exactly s_j^-4. For each fixed nonzero l both coordinates of R_limit l are nonzero, s_j^4 b_t(2pi A_j l)->0. Uniform majorant C|l|^-4 follows from at least one large frequency coordinate and sinc estimate. Dominated convergence proves E_t=o((nJ)^-2). Since N_j+1/N_j->1 (successive counts), near optimal finite seed rules and monotonicity yield
$$
\lim N²\inf E_{nt}=A_n\mathfrak Q_{2,4}.
$$
This is optimized free cell; shear remains in the actual mode and reactions. For continuous homogeneous anisotropic a(k), choose rotations arbitrarily close to identity, round jR to integer matrices, use continuity and dominated convergence. General G252: if a degree -p elliptic homogeneous and nonnegative b<=C|k|^-p with t^p b(t omega)->0 locally uniformly outside closed spherical null set Sigma, almost every nearby rotation avoids Sigma on every fixed integer ray; same proof gives unchanged limiting constant. No conclusion for signed cross coupling in contact.

Exact pure-shear recovery when some T_alpha!=0: E_t=0 iff chi(k)mu_hat(k)=0 all k!=0, equivalently footprint convolution beta*mu=1. If alpha_x=2h_x or alpha_y=2h_y irrational, respective marginal must be Haar, impossible finite atoms. If alpha_j=p_j/q_j reduced rational, product grid q_x by q_y works. Necessity N>=q_xq_y via orthonormal characters e^(2pi i(rx+sy)), 0<=r<q_x,0<=s<q_y in L²(mu); differences have nonzero chi. Thus exact minimum product. Constant forces and fixed symmetric rectangle only; this is not finite-count exact buckling. Uniformly bounded family of real force triples and shared footprint: same rotated sequence kills E_t uniformly; minimax optimized leading free energy equals Q_2,4 sup_u A_n(u), or sup over balanced mixtures of the averaged A_n.

## 4. Conic normal cells with arbitrary contact graph (G256–G266; stages 426–443)

On unit torus d, energy B[z]=sum_{k!=0} z_hat*L(k)z_hat, homogeneous elliptic L of degree p>d. Free mean, constant pointwise cone C*={z:A_c^T z>=0}; C=cone columns A_c, F=A_b f, b=A_c lambda in C, lambda>=0. This is a local frozen-force/reaction model, not a global contact law. Define
$$
R_n(\mu;F,b)=\sup_{z\in C^*}[-2\langle F(\mu-dx),z\rangle-2b^T\bar z-B[z]].
$$
**G256.** R_n=0 for a finite positive atomic probability iff F in C and b-F in C. Sufficiency split source F mu+(b-F)dx, nonnegative work. Necessity separate either vector by ell in C*, negative pairing. In first case concentrate nonnegative test at positive atom, in second use empty open ball, then optimize small amplitude. Both conditions necessary.

**G257.** Outside this compatibility regime, e_N^c=Theta(N^-p/d). If F not in C choose a=-ell^TF>0, b_l=ell^Tb>=0, q_h=H_(h²)*mu. I_h=integral q_h dmu>=1/[N(4pi)^(d/2)h^d]. Set h^d=a/[2(a+b_l)(4pi)^(d/2)N], linear favorable work a I_h-(a+b_l)>=a I_h/2. B[ell q_h]<=C|ell|²(p/(2e))^(p/2)h^-p I_h, optimize amplitude. If b-F not in C choose delta=-ell^T(b-F)>0, use N empty bumps q>=0 with mean bounded below, q(site)=0 and B<=C h^-p. Optimize gives lower cN^-p/d. Upper by dropping contact and nonnegative mean work and using free cell. Compatible normal case zero for all N.

**G258.** Periodic replication n->nm^d gives R_n exactly m^-p times seed value: average over translations j/m (cone convex, energy decreases), then z(x)=m^-p y(mx). Thus Q_c(F,b)=lim N^(p/d)e_N^c=inf_n n^(p/d)e_n^c, zero iff compatibility, otherwise positive finite. Quadratic simultaneous scaling (F,b)->t(F,b), monotone decreasing in b along C, bounded above by free Q_d,p F^T D^-1 F for isotropic L=D|k|^p. No assumption on active-set stability.

**G259–G262.** Add r_e (eccentric derivative of common footprint convolution) to bending source, r_v to membrane source. Contact only restricts normal fields; eliminate v exactly, R_nt=R(F(mu-dx)+r_e)+E_v where E_v=||r_v||_Bm^-1². For mean-zero perturbation r and same cone/mean reaction,
$$
|\sqrt{R(f+r)}-\sqrt{R(f)}|\le||r||_{B^{-1}}.
$$
Proof optimize amplitude on cone rays; for B[z]>0 ratio positive part of negative linear work / sqrt(B[z]); constant directions have nonpositive work. Difference bounded by dual Cauchy–Schwarz. Rotated replication preserves isotropic conic normal release by symmetry and scaling (for A_j conformal) and gives r_e, r_v energies o(N^-2). Thus limsup N² e_nt,c<=Q_c in isotropic surface case. If sum |T_alpha|²/c_alpha>0, c_alpha=max(mu_alpha,lambda_alpha+2mu_alpha), define Lambda_e²=(sum |E_alpha|²/D_alpha)/(sum |T_alpha|²/c_alpha). Then E_e<=Lambda_e² E_v and R_nt>=R_n/(1+Lambda_e²), so Q_c/(1+Lambda_e²)<=liminf N² e_nt,c<=limsup<=Q_c. Eccentric coupling can be signed after contact optimization; no matching coefficient proven for general Lambda_e>0. If effective E_alpha=0, equality follows.

**G263.** When F not in C, heat-test ell (H*mu) gives exactly zero eccentric work: Fourier integrand i chi(k) e^-h²|k|² |mu_hat|² sum ell_alpha k^TE_alpha is odd. Set membrane correction zero, retain lower bound even when all T_alpha vanish.

**G264–G266.** For nonzero membrane force, R_nt=0 iff F,b-F in C and chi(k)mu_hat(k)=0 all nonzero k; product denominator count if both widths rational, else infinity. More generally normal release zero iff total force measure F mu+(b-F)dx+r_e is C-valued (test nonnegative cone directions). For rectangular footprint r_e is supported on finitely many edges, mutually singular with atomic and area parts. Since its mass zero, it must take values in lineality L_c=C intersect (-C). This gives conditions F,b-F in C and P_(L_c^perp)r_e=0. Use finite positive atomic mu and fixed footprint. No claim of exact global buckling recovery.

## 5. Planar exact constant, metric anisotropy and exact shear counts (G267–G274; stages 444–453)

**External input:** [PLANAR_CUBATURE_CONSTANT.md §§7–11](PLANAR_CUBATURE_CONSTANT.md) already matches the requisite sharp Gaussian minorant to the pinned OpenAI Math source. Treat it as external, not independently reverified here. P8–P10 give the stronger finite weight-penalty and exact p=4 constant. In the conversation G267 proof: in periodic cell of area N, weights a_i>=0 sum N, Gaussian G_t>=h_t and nonnegative Fourier h_t give per-area energy >=h_hat(0)+(G_t(0)-h_t(0)) sum a_i²/N >=h_hat(0)+G_t(0)-h_t(0)=sum triangular Gaussian. Last equality by Poisson and contact away from zero; requires adequate decay and the cited theorem. Rescale heat times, subtract zero mode, integrate t^(p/2-1)/Gamma(p/2). For p>2,
$$
N^{p/2}e_N\ge(2\pi)^{-p}\sum_{\lambda\in\Lambda_\triangle^*,\lambda\ne0}|\lambda|^{-p}.
$$
Round integer reciprocal bases to scaled triangular basis to recover upper, ratios successive counts tend to 1. Consequently G268–G269 Q_2,p equals that sum conditionally on external input. At p=4 Q_2,4=3L(2,chi_-3)/(64pi²)=0.0037107414964353..., by Eisenstein norm series 6 zeta(2)L(2,chi_-3). This is limit value, not finite square-period uniqueness; P9 explains the strict finite square-cell gap.

**G270.** By G250 free optimized homogeneous E_nt~Q_2,4 A_n/N² when A_n>0. For two equal plates F²/D_rel, D_rel=Et³/[24(1-nu²)], coefficient 9 L(2,chi_-3)(1-nu²)/(8pi²Et³) F². Cell area normalized to one; scale physical area and force normalization explicitly.

**G271.** For a_M(k)=(k^T M k)^(-p/2), M>0 in dimension two, determinant-one transformation T_M=(det M)^(1/4) M^-1/2 sends reciprocal lattice to metric-adapted shape and Q_M,p=(det M)^(-p/4) Q_2,p. Real-space lattice dual is T_M^-T times triangular, equal to T_M^-1 since symmetric. General quartic anisotropy not a squared quadratic form need not satisfy this formula.

**G272–G273.** If all membrane T_alpha=0, put Ebar_j=P_(L_c^perp)E_j, U=beta*mu. Then projected eccentric source Ebar_x partial_x U+Ebar_y partial_y U must vanish. For finite rectangle translates partial_x U and partial_y U are mutually singular (vertical vs horizontal edges, intersections zero length), so each derivative with Ebar_j!=0 must vanish separately, even if coefficient vectors dependent. Define J={x,y} if any T nonzero, otherwise directions with Ebar_j!=0. Exact zero full cell possible iff F,b-F in C and all effective widths alpha_j rational. Minimum count prod_{j in J}q_j (empty product 1). Necessity by marginal Fourier and orthogonal character block as before; sufficiency product grid in active directions, fixed coordinate in others. No requirement on inactive widths.

**G274.** For F in C but b-F not in C and pure eccentric forcing, if all directions with ell^T E_j!=0 have rational widths p_j/q_j, use empty-bump tests periodic with period 1/q_j to kill corresponding averaged derivative exactly, giving Theta(N^-2). The next section removes the rationality restriction.

## 6. Removal of arithmetic restriction (G280–G281; stages 465–466)

Let ell in C* with delta=-ell^T(b-F)>0, c_j=ell^T E_j. Fix M and construct 0<=q<=1 vanishing on every site translated by i alpha_x e_x+j alpha_y e_y, 0<=i,j<M. There are at most M²N points. Empty bumps give mean>=c0 independent of M,N and H² norm²<=C_M N². Average q over the same translations to qbar. It vanishes at sites and preserves mean and norm bound; telescoping gives ||qbar(.+alpha_j e_j)-qbar||_inf<=1/M. Rectangular average derivative therefore bounded by 1/(M alpha_j), so |<ell^T r_e,qbar>|<=sum |c_j|/(M alpha_j). Choose fixed M>=2 sum |c_j|/(delta c0 alpha_j), interpreted as the sum of ratios, at least one. Test z=t ell qbar, v=0, optimize amplitude in t delta c0-C_M t²N² to get R_nt>=delta² c0²/(4C_M N²). This removes all arithmetic hypotheses on widths. Combined with G263 and rotated upper:
$$
e_N^{nt,c}=
\begin{cases}o(N^{-2})&F,b-F\in C,\\
\Theta(N^{-2})&\text{otherwise}.
\end{cases}
$$
Isotropic homogeneous surface model, fixed symmetric rectangle, free mean and constant frozen forces/reactions. The sharp coupled coefficient remains open; this proves the exponent.

## 7. Smooth coordinate transfer and sharp scalar localization (G275–G286; stages 454–457 and 467–473)

For smooth positive scalar elliptic pseudodifferential operator A of order -p on torus with homogeneous principal a(x,k), target f dx, smooth diffeomorphism x=X(t), J=|det DX|, w=f(X)J, take xi_N=X_#(w mu_N). Conjugated principal symbol w²/J a(X,DX^-T k). For integer reciprocal bases A_j/j->T, |det T|=1 and N_j=|det A_j|, periodic lattice has Fourier support A_j Z^d; smooth symbol matrix bounds |A_kl|<=C_m(1+|l|)^-p(1+|k-l|)^-m make off-diagonals negligible. Thus G275
$$
\lim N_j^{p/d}E=\int \frac{f(x)^2}{\rho(x)^{p/d}}\sum_{\ell\ne0}a(x,2\pi L_x\ell)\,dx,\quad
\rho(X)=1/J,\ L_x=\rho^{-1/d}DX^{-T}T.
$$
Mass correction superalgebraic for smooth weights. det L_x absolute one. A global X imposes compatibility; arbitrary prescribed local shapes not all realizable by one X.

G282–G286 give a separate local construction for a(x,k)=a(x)|k|^-p, smooth strictly positive a,f, d=1,2 and p>d, coercive positive energy equivalent to H^-p/2 on mass-zero distributions. Put beta=p/d. Claim with sharp heat-cubature input:
$$
\lim N^\beta\inf_{\xi_N\ge0,\ \xi_N(S)=\int f} \langle \xi_N-fdx,A(\xi_N-fdx)\rangle
=Q_{d,p}[\int(af²)^{1/(1+\beta)}]^{1+\beta}.
$$
Detailed argument and qualifications:
1. Partition into fixed small cubes Q_j volume V_j, interior smooth cutoffs chi_j, disjoint supports, counts n_j/N->r_j. Near-optimal error eta_N=O(N^-beta/2) in H^-p/2 implies weak convergence of measures. Extract weak macroscopic bias eta_N/t_N -> eta0 in H^-p/2 with t_N=N^-beta/2. Set eta_N^h=eta_N-t_N eta0. Hilbert splitting leaves nonnegative bias energy. Compact lower-order operator and cutoff commutators vanish on eta_N^h/t_N weakly zero. Principal A=Lambda^-p/2 a Lambda^-p/2 modulo lower order. Comparison with periodic local norms after cutoff (zero mode a compact term) gives liminf scaled energy >=sum min_Q a times scaled local dot H^-p/2². This requires smooth support interior and coercivity on mass-zero errors; boundary contact is not covered by this argument.
2. Local positive measure nu=chi_j xi_N, target f_j=chi_j f, mass m_j=integral f_j. For nonzero r_j, heat theta lower in normalized Fourier convention (unnormalized measure coefficients on cell volume V): at heat time u N^-2/d,
$$
\liminf\sum_{k\ne0} e^{-uN^{-2/d}|k|²}|(\nu-f_jdx)^\wedge(k)|²
\ge[m_j²\Theta_d(u(r_j/V_j)^{2/d})-V_j\int f_j²]_+ .
$$
Cross term tends to V_j integral f_j² by smooth approximate identity and weak convergence. Subtracted bias t_N eta0 has heat L² norm ->0 at this time by dominated convergence in H^-p/2 Fourier norm (first localize). If r_j=0 and m_j>0 lower diverges. Plancherel on Q_j has factor 1/V_j. Integrate by Fatou against u^(p/2-1)/Gamma(p/2), define J(b)=integral [Theta_d(u)-b]_+ with same weight, b=V_j integral f_j²/m_j²>=1. Lower >=m_j²/V_j (V_j/r_j)^beta J(b). J(b)->Q_d,p as b down to 1. Let cutoff tend to full cube, refine cubes, f,a continuous, optimize shares sum A_j V_j^(1+beta) r_j^-beta. This yields lower claimed.
3. Upper: expand fixed cubes by narrow overlaps, choose smooth nonnegative partition psi_j. Assign n_j~Nr_j to each enlarged periodic cube, use local equal-weight lattices approaching the optimal reciprocal shape (circle or triangular). Sum xi_N=sum (psi_j f) nu_j,N, nu_j,N mass |Q_j^+|. Number<=N, mass correction superalgebraic at fixed partition. G275 local Fourier formula yields scaled diagonal energy Q_d,p (|Q_j^+|/r_j)^beta integral a(psi_j f)². Split each into interior and thin overlap; separated interior cross terms vanish by smooth off-diagonal kernel and weak-zero scaled local errors; Cauchy–Schwarz bounds total overlap energy by constant times strip measure for fixed partition. Limits N->infinity first, overlap width->0 second, partition size->0 third. Optimize r_j. Positive smooth density approximation handles candidate rho with zeros where independently justified.
For d=2 the sharp Gaussian input in P8 gives step 2. **Scope correction for d=1:** the Hardy estimate in G240 gives the sharp integrated homogeneous energy, not by itself the heat pointwise inequality in step 2. For Gaussian on the line the analogous sharp heat minorant/inequality must be supplied, or use a separate one-dimensional screening/quantile proof (see earlier reconstruction); do not call the above heat proof complete in d=1 solely from G240. The existing clamped planar proof P2 is a complementary route with free local masses.

For two plates smooth D_rel^-1=D1^-1+D2^-1, frozen normal F, apply with a f²=F²/D_rel (nondegenerate). G276 surface coefficient Q_2,4 [integral (F²/D_rel)^(1/3)]³, rho proportional |F|^(2/3) D_rel^-1/3. Equal material plates rho proportional |F|^(2/3)(1-nu²)^(1/3)/(E^(1/3)t), holding field fixed. No result for arbitrary zero densities or moving support from this alone.

## 8. Exact projection criterion and finite mode enclosure (G277–G279; stages 458–463)

For fixed layout A=B+S_xi coercive after gauges, G>=0 compact, Kcone=A^(1/2)H closed convex cone, T=A^-1/2 G A^-1/2. Rayleigh quotient and dual norm, using support of unit cone ball = norm of orthogonal projection, yield
$$
\sigma_{cr}^{-1}=\sup_{\|y\|\le1}\|\Pi_{\mathcal K}(T^{1/2}y)\|².
$$
For decreasing eigenvalues lambda_j of T, gamma_m is same supremum with input sum_{j<=m}sqrt(lambda_j)a_j e_j, sum a_j²<=1. Equivalently sup_{z in cone,||z||<=1} sum_{j<=m}lambda_j |<z,e_j>|², so gamma_m<=sigma_cr^-1<=gamma_m+lambda_(m+1). Reciprocals give certified enclosure (zero upper denominator -> infinity). Bilateral gamma_1=lambda_1. For signed G=G_+-G_- use A_s=B+S_xi+sG_- and T_s=A_s^-1/2 G_+ A_s^-1/2: stability iff s sup projection norm²<=1. If A_s nonnegative but not coercive, add epsilon I, test all epsilon>0 then let decrease. Exact operator criterion, not elementary evaluation of cone projection.

## 9. Surface price with competing modes (G287–G290; stages 474–479)

Bilateral L*=Q+S_xi*>=0, critical E finite dimension m, normalize S_mu*|E=I, choose complementary W S_mu*-orthogonal and H=L*|W coercive. Define R_eta e=S_eta(e,.)|W, B_eta=R_eta* H^-1 R_eta and E_Y=tr(Y B_eta). Smooth fixed shear footprint and isotropic principal bending (two sheets), whole allowed surface S with smooth strictly positive k_*: scalar principal symbol for E_Y is (g^TYg)/(D_rel |k|^4), g vector of gap traces on E; smoothing makes shear residual lower order. For sharp rectangular footprint this symbol reduction is not automatic on axes, especially with variable data. Require bounded observation into H² for error estimates. Y in global balanced set tr(YM(p))<=1. Assume one coercive certificate Y0 controls mass-zero H^-2 error by E_Y0. For any feasible xi_N with excess delta=O(N^-2), positive block matrix and global certificate imply E_Y0(eta_N)<=C delta (test Cauchy–Schwarz, W block bounded since mass bounded). Subtract delta mu* from eta_N, leaves R_eta unchanged. Hence norm-small S_eta=O(N^-1), complement remains positive. Schur necessity
$$
S_{\eta_N}|EE\succeq R_{\eta_N}^*(H+S_{\eta_N,WW})^{-1}R_{\eta_N}.
$$
Trace with Y gives delta>=E_Y+o(N^-2) since integrated tr(YM)<=1 and equality on xi*. Apply scalar localization when a_Y is elliptic. If a_Y vanishes, use positive mixture Y_epsilon=(1-epsilon)Y+epsilon Y0 under a uniformly positive principal symbol for Y0, or prove a degenerate local bound; no silently assumed ellipticity of every Y. Maximizing yields lower G288.

Upper: smooth partition/lattice recovery at rho>0 matches direct critical work to o(N^-2) for smooth critical observations. By polarization scaled release matrix B_rho=Q_2,4 integral k_*² gg^T/(D_rel rho²). Apply G225–G230 small correction (reserve finite sites); then density minimax yields conditional sharp law
$$
K_N^*=K_*+N^{-2}\mathfrak C_2^*+o(N^{-2}),\qquad
\mathfrak C_2^*=Q_{2,4}\max_{Y\in\mathscr Y_P}
[\int_S(k_*² g^TYg/D_{rel})^{1/3}]^3.
$$
rho proportional to (k_*² g^TY*g/D_rel)^(1/3); all normal and shear channels enter the global Y constraint and base fields. Smooth positive rho approximation, coercivity, fixed geometry, strict target and stated scalar localization input required. For line vs surface in applicable classes exponent 1+2/d, density exponent d/(2d+2), constants c3 and Q_2,4 respectively. General cone with multiple competing fields and variable active contact requires its own localized constrained release, and cannot average individually minimized cell constants without minimax justification. No proof here for general free boundary/rectangular shear surface contact.

## 10. Exact finite-count reciprocal price (G291–G292; stages 480–483)

For arbitrary fixed sites p_i, U_-={u in H:Q[u]<0}, x_i(u)=|C_{p_i}u|²/(-Q[u]), X_p=closed convex hull of x(u). For weights omega in simplex,
$$
K(p,\omega)=[\inf_{u\in U_-}\omega^T x(u)]^{-1}.
$$
Optimize weights by minimax (compact simplex, convex X_p; no compactness of X_p necessary):
$$
K(p)=[\inf_{x\in X_p}\|x\|_\infty]^{-1},\qquad
K_N^*=[\sup_{p\in P^N}\inf_{x\in X_p}\|x\|_\infty]^{-1}.
$$
Zero reciprocal score means infinity; no unstable fields means zero price. Exact for any fixed homogeneous cone and observations; no modal or spatial approximations. Caratheodory gives at most N+1 fields approximating inf to arbitrary tolerance, not necessarily attaining closure. In fact existing [G53](GENERAL_SPECTRAL_CONTROL.md#21-exact-location-sets-at-fixed-count) gives N-field strict infeasibility certificates by pushing to a proper face. For four/six sites, 5/7 is a valid conservative mixture bound, not a number of structural modes. It does not determine optimal coordinates at finite stress.

## 11. Audit boundaries

The scalar Gaussian input is already pinned in P11 source audit (see §11 of that document); no new external proof build was run. G225–G234 depend on mechanical recovery and lower bounds whose precise prior G179–G224 messages are missing. G286 needs the heat lower input, localization estimates and coercivity stated above. G290 is a conditional bilateral smooth-footprint surface theorem. G281 resolves the exponent of homogeneous conic normal–shear cells including irrational widths, not their sharp coupled coefficient. Open: variable contact/free edges, sign-coupled nonconstant shear, exact reference finite-load four/six coordinates, and simultaneous stiffness/count limit. No FE, experiments, fitted quantities, or independent review were performed.
