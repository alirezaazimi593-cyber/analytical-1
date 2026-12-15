# General spectral control: recovered continuation G55–G178

Research continuation of [G1–G54](GENERAL_SPECTRAL_CONTROL.md), in the project conversation “تکمیل نظریه عمومی”. This is a thematic reconstruction from the retained conversation record, not a verbatim transcript. G-labels are conversation identifiers, not renumbered journal theorems. Detailed later messages are archived in [the second continuation](GENERAL_SPECTRAL_CONTROL_CONTINUATION.md). No missing theorem is invented. In particular the exact text of G179–G224 (stages 292–370) was not recovered; see the provenance and audit entries. Results below are analytical working results, with stated conditions; independent proof review and specimen verification remain outstanding.

## 1. Common model and onset (G55–G76)

Use the full product energy space V, modulo common gauges only, B nonnegative and coercive off its finite kernel, G compact nonnegative, prescribed prestress, closed convex homogeneous contact cone H, compact allowed port set P. The bounded norm-continuous observation is
$$
C_pu=(g_p(u),\sqrt{r_x(p)}s_{xp}(u),\sqrt{r_y(p)}s_{yp}(u)),\quad T_p=C_p^*C_p.
$$
For two plates keep both longitudinal edges free, connector points strictly interior, and the fixed rectangular shear footprint (point H1 values or point H2 slopes are not bounded). Shear is linear, including the eccentric slope term. No half factor. For probability measure mu write T_mu=integral T_p dmu, sigma(K,mu)=inf on H,G[u]=1 of B[u]+K T_mu[u]. X=intersection ker C_p; the invisible ceiling is inf on H intersect X,G[u]=1 of B[u]. G1 gives strict reachability below it; the endpoint is not automatic.

At the free level sigma0 put A=B-sigma0 G, assume a finite isolated critical/neutral block Z=E+R, with R the genuine neutral motions and W a G-orthogonal coercive complement. In the bilateral case minimize over R first: for connector form S=T_mu replace blocks by
$$
\widehat S_{ij}=S_{ij}-S_{iR}S_{RR}^{\dagger}S_{Rj}.
$$
The pseudoinverse is legitimate by positivity of S; no relative motion is simply discarded. Normalize G on E to identity. With d=sigma-sigma0 the exact reduced matrix is
$$
F(K,d)=K\widehat S_{EE}-dI-
K^2\widehat S_{EW}(A_W-dG_W+K\widehat S_{WW})^{-1}\widehat S_{WE}.
$$
This applies while the complementary block is positive. Write J=lambda_min(M), M=hat S_EE, D=hat S_EW A_W^{-1} hat S_WE, E1=ker(M-JI). Then beta=lambda_max(D restricted to E1), and
$$
\sigma=\sigma_0+KJ-K^2\beta+O(K^3),\qquad
K(d)=d/J+\beta d^2/J^3+O(d^3)\quad(J>0).
$$
The first coefficient follows by the min-max principle; the second by reduction to the lowest eigenspace of M, whose complement has a fixed gap after division by K. This is fixed-layout; optimizing over moving layouts requires uniform remainders and treatment of ties. The four/six onset result in G54 and journal Theorem 13 is not a finite-load optimal-coordinate theorem. In the two-row reference the equal row weights and zero first Fourier moments give the four-site cancellation when the mixed coefficient c_ab=fS+r_y YV-r_x XU vanishes (or the aligned energy cancellation holds), otherwise six via two regular triples. The prior manuscript is authoritative for its notation and hypotheses.

Example of a strict second-order count gap: V=R+ell2(R2), B=sigma0 x²+sum |w_n|², G=x², C_theta=x+sum 2^{-n} w_n·(cos n theta,sin n theta). J=1 for every probability; beta=sum 4^{-n}|mu_hat(n)|². Uniform measure gives zero, every finite atomic rule positive by Fourier uniqueness. This is an abstract example, not a plate realization.

For unilateral contact at target Q=B-sG, decompose into finite nonpositive coordinates z and stable w, A=Q_W coercive. The exact slice infimum is
$$
Q[z]+\sup_{f,\lambda\ge0}\{2\langle f,C_Zz\rangle-2\langle\lambda,\Gamma_Zz\rangle-\|f\|^2/K-
\|C_W^*f-\Gamma_W^*\lambda\|_{A^{-1}}^2\}.
$$
Here f is unrestricted; only lambda is positive in the dual of the constraint range. The formula uses quadratic conjugacy and penalty/separation (or a closed convex slice); no multiplier attainment is asserted without a qualification. It is an extended-value formula for infeasible slices.

Under a neutral opening lift r0 with Gamma r0>=1, define h(t) as inf of connection norm over normalized free e, neutral r, admissible e+r+w, ||w||_A<=t. If h(0)=sqrt(J) and the lifting estimate gives h(t)>=(sqrt(J)-ct)_+, minimizing t²+Kh(t)² gives
$$
KJ/(1+Kc^2)\le F(K)\le KJ.
$$
If gamma=sup G[w]/A[w], the corresponding target cost satisfies d/J <= K(d) <= d(1-gamma d)/(J(1-gamma d)-c²d) for positive denominator. Compact observation tails epsilon_j permit finite-dimensional repair estimates O(epsilon_j K²); finite-dimensional definability gives a second-order coefficient in the repaired class. Matching critical and stable cross moments needs at most m(m+1)/2+mj+1 atoms, with beta_N-beta_inf <=4c J_max epsilon_j in the stated uniform repair regime. Without a lift fractional corrections can occur (the conversation records a second-order-cone example with K^(4/3)); even with lift subsequent powers need not be integer. Exact examples not fully recoverable here. Do not infer a convergent integer-power expansion from G54.

For a positive complementary inverse approximated by block Krylov/Neumann polynomials, if normalized perturbation has norm rho<1 the energy error is bounded above by K² rho^(2q)/(1-rho) times the Gram of the initial residual (Galerkin variational inverse); a stable complement or certified tail is needed.

## 2. Reachability, count and operator widths (G77–G87)

For bilateral Q with m negative directions, each port rank <=r, strict target reach requires at least ceil(m/r) ports: otherwise a negative vector is invisible. For a cone only its lineality gives this linear dimension argument. At nonsingular Q and fixed layout C with positive weights W, signed compliance T=W^(1/2) C Q^{-1} C* W^(1/2) gives the inertia test: ordering negative eigenvalues from most negative upward, stability iff at least m eigenvalues are <=-1/K. Thus K*=-1/theta_m if theta_m<0, otherwise infinity. This uses congruence of the block Schur form; at singular targets use the exact nullspace treatment or left limit with attainment verified. Rigid coordinates are eliminated by orthogonal projection off W^(1/2) C R.

For compact observation operators T_p in Hilbert–Schmidt norm, choose a j-dimensional affine approximation with error delta_j. Match the j coordinates by positive Caratheodory rules, then average ell such rules to control the residual with expected squared error <=delta_j²/ell (adjust constants to the definition of the residual diameter). Count <=ell(j+1). With a strict feasible reference cost K0, coercive margin a, n0 ports, approximate the optimum with error e and mix reference fraction e/(a+e). Resulting excess <=(K0-K*)e/(a+e); this produces constructive count estimates. For e=K*delta_j/sqrt(ell) and desired relative error epsilon, sufficient e<=a epsilon K*/(K0-(1+epsilon)K*) when denominator positive. Widths alone do not determine exact count.

Example: V=R+R^(M-1), B=s0 x²+||w||², G=x², C_i=(x+v_i·w,sqrt(zeta)x), v_i vertices of a centered regular simplex radius rho. Best squared convex combination on N vertices is a_N=rho²(M-N)/(N(M-1)). Eliminating w gives sigma_N-s0=zeta K+K/(1+a_N K). Adding central port v=0 changes exact count to one without increasing the linear span. This is abstract.

Strict target dual attainment on weak unit ball H: positive measure nu on test fields maximizes -integral Q[u] dnu subject to Phi(p)=integral |C_pu|²dnu<=1. Strict reference with margin a bounds mass by (K0-dual value)/a. Weak compactness, weak lsc of Q and continuity of finite-rank observations prove attainment. Complementarity: primal support in Phi=1 and dual support in zero purchased energy. In the bilateral nonsingular case an optimal covariance can be chosen on the purchased nullspace of dimension <=negative index (nonpositive dimension at singular Q). For one negative coordinate and a convex cone, two fields suffice by grouping signs and averaging after normalization, not generally one. Example Q=-x²+a w², H={w>=|x|}, C1=(x+w,sqrt(zeta)x), C2=(w-x,sqrt(zeta)x), 0<=a<1,zeta>0: optimal two-port price (1-a)/(2+zeta), one-port price (1-a)/zeta; best one-field dual (1-a)/(4+zeta). This distinguishes field count from site count.

For a bilateral one-negative problem with strict complement and critical u*, equality of finite and continuous prices requires reproducing -Qu*/K* in convex hull of <=N vectors T_pu*, on the exposed support; sufficiency requires that the residual purchased form is stable (automatic for invertible one-negative Q when u* has nonzero negative projection, by inertia). For multiple negative directions residual stability must be tested unless the critical fields span all negative projections.

Exact excess decomposition for feasible K mu and optimal dual nu:
$$
K-K_* = K\int(1-\Phi)d\mu+\int (Q+KT_\mu)[u]d\nu .
$$
For positive form on H and M0>=||Q+KT_mu||, projected gradient residual R=u-Pi_H(u-(Q+KT_mu)u/M0) obeys energy >=M0||R||²: take a projected descent step and use nonnegative energy there. It supplies a quantitative cost lower bound by minimizing the exposed-support deficit plus squared residual over N atoms at K*. If this minimum is E_N and the residual Lipschitz estimate gives sqrt(E_N)<=sqrt(Delta K)+Lambda Delta K, then
$$
\Delta K\ge [2\sqrt{E_N}/(1+\sqrt{1+4\Lambda\sqrt{E_N}})]^2.
$$
The constants require an a priori bounded cost and a finite dual second moment. In the bilateral case the critical residual is linear in (T_mu-T_mu*)u.

## 3. Force dual, directional sampling and counterexample (G88–G93)

This expands existing G52. Split Q[u]=-||Zu||²+A[w] into normalized negative m-space, neutral block and stable block. For layout strengths k_i, let D u=(A^(1/2)w,(sqrt(k_i) C_i u)_i). Stability on H is equivalent to every unit a admitting y,||y||<=1, with D*y-Z*a in H*. Separation from the open norm cone proves this even if the image of H is not closed. With weights omega_i, F=sum C_i* f_i, reaction n in H*, enforce (F-n)|negative+neutral=Z*a and put d=||(n-F)|W||_{A^{-1}}². Then exact price
$$
K^*=\sup_{|a|=1}\inf_{f,n;\ d\le1}
\frac{\sum_i\|f_i\|^2/\omega_i}{1-d}.
$$
Empty/infeasible is infinity, 0/0=0, positive/0=infinity. Reactions depend on a, layout does not. Fixed-site force constraints are convex perspectives d+sum ||f_ij||²/k_i<=1. A spherical theta-net with directional dual scores <=cos² theta certifies all directions; score <=1 yields residual lower bound -sin² theta ||Zu||². Net size O(delta^{-(m-1)/2}) for energy tolerance delta; strict reference mixing repairs the residual. Similarly group dual fields in angular caps and average with negative-coordinate magnitudes to bound loss by sin² theta times negative work (convex cone required).

No general exact count bound depending only on m for unilateral contact: in an abstract finite space let x_j be M equally spaced unit vectors in R², u_j=(x_j,sqrt(c),sqrt((1-c)/2)e_j,sqrt((1-c)/2)e_j), H=cone(u_j), Q=-||x||²+alpha(r²+||w||²+||v||²), C_j=(w_j,sqrt(zeta)v_j). If alpha<1 and alpha c>cos(2pi/M), cross Q(u_i,u_j)>0, each generator needs its own port, price M(1-alpha)/eta with eta=(1+zeta)(1-c)/2. Exact dual needs all M rays by strict cross energy. Not an ordinary plate construction.

## 4. Full strip Green functions and vector asymptotics (G94–G107)

The reference uses periodic x length L, plate intervals [o-b,o] and [0,b], overlap [0,o], allowed y in [epsilon,o-epsilon], free longitudinal edges. Bending D=Et³/(12(1-nu²)), G=t integral w_x², plane-stress membrane mu=Et/(2(1+nu)), lambda=Et nu/(1-nu²). Use s=v1-v2-e grad(w1+w2), averaged in rectangle (halfwidth h,c fixed, c<epsilon). The following transfer matrices also work for heterogeneous parallel components with their own coefficients. For k=2pi m/L the bending equation is D(partial_y²-k²)²W-sigma t k²W=F. Free conditions M=D(W''-nu k²W)=0, V=D(W'''-(2-nu)k²W')=0. For state (W,W',M,V),
$$
H_b=\begin{pmatrix}
0&1&0&0\\ \nu k²&0&1/D&0\\
0&2D(1-\nu)k²&0&1\\
(\nu²-1)Dk^4+\sigma tk²&0&\nu k²&0
\end{pmatrix}.
$$
With E(y)=exp(y H_b), J=[I2;0], P=[0 I2], source jump b_b=(0,0,0,1)^T, Green kernel on [a,b] is
$$
e_1^T[1_{y\ge z}E(y-z)-E(y-a)J(PE(b-a)J)^{-1}PE(b-z)]b_b .
$$
At poles isolate singular modes, do not invert a singular boundary block. For membrane state (U,V,Nxy,Nyy), a_m=lambda+2mu,
$$
H_m=\begin{pmatrix}
0&-ik&1/\mu&0\\
-ik\lambda/a_m&0&0&1/a_m\\
4\mu(\lambda+\mu)k²/a_m&0&0&-ik\lambda/a_m\\
0&0&-ik&0
\end{pmatrix},
$$
source jump [0;-I] for equilibrium with positive body force; same boundary inverse, selecting first two output coordinates. Include rigid zero modes separately.

Port Green matrix is sum over components O_{r,alpha}(k) G_alpha(k) O_{s,alpha}(k)*; physical inverse Fourier uses 1/L. O includes normal incidence, averaged membrane and eccentric slopes with sinc(kh) and normalized transverse indicator. Fixed interior normal levels have principal bending kernel (1+|k||y-z|) exp(-|k||y-z|)/(4D|k|³); diagonal next coefficient 5 sigma t/(8D k²). Let A incidence with distinct plate/level rows, D diagonal rigidities, H=A^T D^{-1}A. NN=H/(4|k|³)+O(|k|^-5), off-level exponential at fixed separation. Fixed-footprint NT and TT O(|k|^-4) (actual sharper rates depend on term). Leading TT=sinc(kh_r)sinc(kh_s)k^-2(M_rs+o(1)), where M_rs is the sum of transverse footprint overlaps times membrane longitudinal/transverse compliances 1/(lambda+2mu),1/mu and eccentric contribution e_r e_s/D in the x component, with incidence signs and channel square roots.

For n equally spaced sites per row, phase phi_r, force density F_r(x) (regular enough for aliases), pure normal high-frequency coefficient is
$$
\frac{L²}{16\pi³ n³}\sum_{rs}H_{rs}\langle F_r F_s\rangle
\operatorname{Re}Li_3(e^{i(\phi_r-\phi_s)}).
$$
Angle convention: phi is the phase of the first surviving harmonic. If F is force per physical length use the corresponding total-force normalization (one row L^4 times density squared divided by N³); brackets here refer to Fourier amplitudes in total-force units. Kappa(0)=zeta(3), kappa(pi)=-3 zeta(3)/4. Normal aliases from periodic sampling are sum over l!=0 of F_hat(m-ln) exp(-il phi). Separate row allocation for coefficients A_r/n_r³ gives n_r/N proportional to A_r^(1/4) and cost (sum A_r^(1/4))^4/N³; it is a force-error model, not automatically the optimized buckling cost.

No nonzero compatible normal self-stress: f=K A^T w, Af=0 and K>0 imply f^T K^{-1} f=0. Quantitative positive spectral bound with lambda_min^+(K^(1/2) H K^(1/2)). For equal counts and phases, coefficient is sum over l>=1 l^-3 of mean ||D^-1/2 A diag(exp(-il phi_r)) F||². Vandermonde in the distinct phase groups shows zero iff every group's force is equilibrated; compatible nonzero forces exclude this. Relative phases cannot remove the leading normal work in that class.

For one common halfwidth h and force density vector F in total-force Fourier normalization, define U=mean F^T M F, V_h=mean F(x)^T M F(x+2h), tau_n={2nh/L}. With the smoothness/alias estimates of the conversation the shear coefficient is
$$
E_{t,n}=L³/(1440h² n^4)(U-V_h)
 +L³/(48h² n^4)V_h\tau_n²(1-\tau_n)²+o(n^{-4}).
$$
Constant force gives only the second term; U>V_h yields order n^-4, U=V_h means shift invariance on the observed components. For actual uniform-row slip, sinc kills nonzero shift-invariant modes, and a free relative translation enforces zero mean on a single row. Constant-force rational width has exact zero along denominator multiples; irrational widths admit Dirichlet subsequences O(n^-6), more refined exponents depend on irrationality measure. The n^-3 normal and n^-4 shear cross energy is bounded by O(n^-7/2). None of these force-only statements controls every nonlinear contact correction.

## 5. Exact contact slices and passage to price (G108–G122)

At target Q=-||Zu||²+Q_W, W=ker Z includes neutral directions. For continuous stable L*=Q+K*T_mu*, assume H*=L*|W coercive after gauges. For each feasible unit direction a, let u_a minimize L* on H intersect {Zu=a}, m(a)=L*[u_a]>=0. Set D_a={v in W:u_a+v in H}. Then L*(u_a,v)>=0. For perturbation E, exact slice deficit is
$$
m_E(a)=m(a)+E[u_a]-\mathscr R_a(E),\quad
\mathscr R_a(E)=\sup_{v\in D_a}[-2L_*(u_a,v)-2E(u_a,v)-(L_*+E)[v]].
$$
If eta=||E_WW|| relative to H* <1, 0<=R<=||Eu_a|W||_{H*^{-1}}²/(1-eta). Local symmetric feasible variations yield matching lower tests when available. No active-set smoothness is needed. Let E_N=K*(T_muN-T_mu*), J(a)=T_mu*[u_a]>=j0 near m<=m0, e_N=sup|E_N[u_a]|, b_N=sup||E_Nu_a|W||, r_N=e_N+b_N². Under uniform boundedness and coercivity of slices and norm-small E_N,
$$
\Delta K_N=\sup_{m(a)\le m_0}
[\mathscr R_a(E_N)-m(a)-E_N[u_a]]_+/J(a)+o(r_N).
$$
Proof compares correction optimizers, whose size is O(b_N+delta); change in R by budget delta is O(delta(b_N+delta)), and far slices stay stable. Under uniform expansions on near-critical directions at scale rho_N, compactness and continuity give limit Delta K_N/rho_N=max_{m=0}(R-P)_+/J. This is fixed-layout, not a global layout lower bound.

For two plates with s=v1-v2-e1 grad w1-e2 grad w2, choose local delta w1=qg/2, delta w2=-qg/2, delta v1=e1 grad delta w1+e2 grad delta w2, delta v2=0. Then delta g=qg, delta s=0, contact stays feasible both signs for small amplitude. If q vanishes at all purchased sites, optimal-dual test on disjoint empty bumps gives excess >=sum normal work_j²/energy_j. Nondegenerate d-dimensional density/coverage and H^r energy on n-dimensional domain imply lower exponent 1+(2r-n)/d. Requires uniform local product estimates on the critical fields, interior supports and admissible shear cancellation. General compact observation moment approximation: local masses/first moments plus finite critical bilinear moments can be matched positively, with count <=3J_h+m(m+1)/2+1 in the two-dimensional partition convention. Under quadratic growth away from a finite critical space, direct moment zero and ||E||<=epsilon yield a deficit <=epsilon²/(c-epsilon); strict reference repair gives matching order. For infinite cone families, compact widths alone need not give this sharp rate.

## 6. Density, graph cycles and exact one-dimensional constant (G123–G140)

For local costs A_u(x) rho^-p with integral rho=1 and compact field/certificate set, minimax (positive approximation when necessary) and Holder give
$$
\inf_\rho\sup_u\int A_u/\rho^p
=\max_\pi[\int(\int A_u d\pi)^{1/(p+1)}]^{p+1}.
$$
Density is proportional to the inner averaged A to power 1/(p+1). In matrix form pi is replaced by PSD trace-one Y. With different powers p_r, minimizing sum A_r n_r^-p_r with sum n_r=N gives n_r=(p_r A_r/lambda)^{1/(p_r+1)}. Mixed area p=2 and line p=3 has n_line~(3A_line/(2A_area))^(1/4) N^(3/4) and cost A_area/N²+4 A_line^(1/4)(2A_area/3)^(3/4)N^-9/4+o(N^-9/4), as obtained by substituting n_line. This is only the local additive allocation model.

Network shear s=A^T v-E^T grad w. Cycle projection P_cyc=I-A^T(AA^T)^dagger A. Shear-free correction exists iff P_cyc E^T grad delta w=0, automatically for a forest with free independent membrane fields (appropriate boundary regularity still required). Otherwise retain the residual and its signed dual work.

For N-point probability on circle, m_l=Fourier moments, Hardy-model-space projection gives sum_{l>=1} r^l |m_l|²>=r^N/(1-r^N), 0<r<1. Indeed the rational generating function belongs to model space for finite Blaschke product with zeros at sqrt(r) times the conjugate sites, evaluation at zero gives reciprocal projection norm. Integrating with Mellin weight yields
$$
\sum_{l\ge1}|m_l|²/l^p\ge\zeta(p)/N^p.
$$
Equal weights, regular N-gon attain it; equality in all r forces the first N-1 moments zero and hence the regular polygon by orthogonality. For positive q_l~c l^-p the corresponding limiting constant is c zeta(p) (finite modes must be controlled, e.g. heat-tail comparison). Constant shear zero iff convolved distribution is uniform, equivalently invariant under shift 2h/L; rational denominator supplies exact count, several common shifts use lcm. Planar constant and external source are already treated in [P1–P12](PLANAR_CUBATURE_CONSTANT.md); no independent proof of the external Gaussian minorant is claimed.

In the bilateral purchased nullspace E, normalize J=T_mu*|E>0 and W J-orthogonal. Exact critical moment match gives leading fixed-layout price K*² lambda_max(J^-1/2 R_N* H*^-1 R_N J^-1/2), with relative o(1) under norm-small errors and uniform complement.

## 7. Sharp row laws, contact regularity and localization (G141–G168)

For a positive scalar density f on a smooth periodic curve and coercive positive elliptic inverse energy of order -p, principal symbol a(x)|k|^-p, the candidate sharp constant proved by quantile transformation, compact remainder and one-dimensional Fourier bound is
$$
\frac{2\zeta(p)}{(2\pi)^p}[\int(af²)^{1/(p+1)}]^{p+1}.
$$
The proof requires control of weak macroscopic bias and low-frequency tails (see later G282–G286 and existing clamped-cell construction). Extend to disjoint rows and mixtures with one coercive certificate. In the bilateral normalized E, M(x)=T_x|E and D_N=T_muN|E-I, R_N=T_(muN-mu*)|WE. Schur form delta I+(K*+delta)D_N-(K*+delta)²R_N* H_N^-1 R_N. Smooth signed density correction of order N^-p adjusts direct work in span{M-I}. Balanced Y PSD trace one with tr(YM)=1 on allowed rows then yields candidate sharp row coefficient
$$
\frac{\zeta(3)}{16\pi³}\max_Y[\int(k_*²\,g^TYg/D_{rel})^{1/4}]^4.
$$
Requires fixed paths, smooth positive densities, coercive observation certificate, recovery and lower bound; general free placement needs global certificates (later G225–G234).

Contact release deficit from unconstrained minimizer v_free is inf over feasible v of ||v-v_free||_H²+2L*(u,v); thus R_contact=||b||_{H^-1}²-deficit+o(||b||²) when complement perturbation is negligible. For a single gap and normal work supported where gap positive, cut off high-frequency correction there and repair finite projection; commutator compactness gives free leading release under uniform estimates. Dual pi with positive normal coverage and shear-free bumps controls ||xi_N-xi*||_H^-1.5² by cost excess. KKT with neutral constant opening gives reaction mass bound; on interior line high-k Green implies g_hat=O(k^-3), averaged slip O(k^-4), uniformly in bounded near-critical slices. Complementarity g lambda=0 cancels the leading convolution in squared trace, giving k³ (g²)_hat=o(1) uniformly if stated source bounds hold. This makes direct quadrature o(N^-3), including smooth phase change after proof of transformed estimates. The sharp two-plate row law G167 thus remains conditional on strict target, coercive complement, fixed smooth positive paths and uniform normal coverage/recovery. Existing [contact trace note](CONTACT_TRACE_REGULARITY.md) and journal proof are primary for actual reference hypotheses.

In multiple components contact at one gap can affect the trace of a different gap: H_bc=A_b^T D^-1 A_c. A sufficient cancellation is g_{b,r} H_bc,rj d lambda_j=0 at coincident levels. Three-plate chain screw 12/contact 23 has H_bc=-1/D and g12 may be positive even when gap23=0. Therefore single-gap cancellation is not a network theorem.

## 8. Normal conic cell and scalar contact problem (G169–G178)

Finite-dimensional normal force release on cone K_c={z:A_c^T z>=0}, H_ij=A_i^T D^-1 A_j:
$$
\mathscr R_c(f)=f^TH_{bb}f-\operatorname{dist}_D²(-D^{-1}A_b f,K_c)
=\min_{\ell\ge0}(f^TH_{bb}f-2f^TH_{bc}\ell+\ell^TH_{cc}\ell).
$$
Projection/KKT; active-set expression H_bb-H_bc,I H_cc,II^dagger H_cb,I only with sign, feasibility and range checks. For enforced equality clusters membership P, H_eq=A_b^T P(P^T D P)^-1 P^T A_b=H_bb-H_bc H_cc^dagger H_cb. This describes normal principal compliance, not the full composite cross section.

Trace-only unit circle cell: z=b+v, v mean zero H^1.5, free b; energy Q[v]=4 sum_{m!=0}|2pi m|³ v_m*D v_m. For mean-zero r and initial constant reaction lambda>=0,
$$
R=\sup_{A_c^T(b+v)\ge0}[-2\langle r,v\rangle-Q[v]-2\lambda^TA_c^Tb].
$$
Dual: minimize over positive vector measures mu with A_c mu(T)=A_c lambda,
$$
\sum_{m\ne0}
(\hat r_m-A_c\hat\mu_m)^*D^{-1}(\hat r_m-A_c\hat\mu_m)/(4|2\pi m|³).
$$
Eliminate b by linear constraints, then use positive-measure duality with strict opening after contracting directed cycles into equality clusters. Feasible mean and extension from a trace cell into full area contact must be checked in the actual structure.

Kernel K3(t)=Re Li3(exp(2pi it))/(16pi³), c3=zeta(3)/(16pi³), K3(1/2)=-3c3/4. R_eq<=R(lambda)<=R_free; monotone decreasing and convex in lambda. Equality with R_eq iff A_c dmu=A_c lambda dt+P_c dr for some positive mu, P_c the D^-1-orthogonal projection onto ran A_c. For one contact c, h=c^T D^-1 c, r=F(delta0-dt), alpha=c^T D^-1 F/h:
$$
R= c_3(F^TD^{-1}F-h\alpha²)+h\,\mathcal D(\alpha,\lambda),\quad
\mathcal D=\inf_{\mu\ge0,\mu(T)=\lambda}
\|\alpha(\delta_0-dt)-(\mu-\lambda dt)\|_{K_3}² .
$$
For alpha>=0 exact D=c3(alpha-lambda)_+² (positive atom up to alpha, excess uniform); evaluation at the atom or kernel maximum gives the lower bound. For alpha=-a<0, a>0, D strictly positive at finite lambda because the target has negative atom. With t=min(lambda,3a/4),
$$
c_3\max(0,a²-1.5a\lambda)\le D\le c_3(a²-1.5at+t²).
$$
Upper trial is t delta_(1/2)+(lambda-t)dt, not claimed optimal. Small lambda derivative follows by matching first-order bounds. Large lambda D=Theta(a^4/(lambda+a)²): use uniform density lambda+a with a removed from interval length a/(lambda+a) for upper bound (Fourier residual a(1-sinc(pi m ell))), and localized nonnegative test at zero with H^1.5 seminorm² O(ell^-2) for lower bound. Exact measure and constant not part of the recovered G178. For chain b=(1,-1,0), c=(0,1,-1), equal D, alpha=-F/2, R_eq/R_free=3/4, strictly positive extra loss. Physical line-density factor is L times pitch³. Fixed footprint shear remains lower-order in this free principal row regime; it changes base fields and contact forces.

## 9. Missing sequence

G179–G224 / stages 292–370: exact statements, numbering and proofs were not available in the current retained history or the retrieved prior records. The later G225 response refers to G187, G204, G207, G219–G224; these are not reconstructed as numbered theorems. The exact slice and conic models above provide independently stated antecedents, while later claims depending on unavailable mechanical lemmas remain conditional. No full transcript coverage is asserted.
