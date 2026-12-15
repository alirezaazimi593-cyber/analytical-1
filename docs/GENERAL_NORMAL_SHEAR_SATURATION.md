# Full-field normal–shear controllability and saturation (G293–G304)

Consolidated proof record of stages 484–501 of the analytical research conversation. Companion to [G1–G54](GENERAL_SPECTRAL_CONTROL.md), [G55–G178](GENERAL_SPECTRAL_CONTROL_EARLY_CONTINUATION.md) and [G225–G292](GENERAL_SPECTRAL_CONTROL_CONTINUATION.md). The numbering is the proposed conversation numbering, not new journal theorem numbering. The exact general price criterion without the assumptions of membrane elimination remains G52/G53 and G291.

## 1. Complete mechanical model

At prescribed target sigma*, Q=B-sigma*G. Let u=(w,v), w all transverse/bending fields, v all in-plane membrane fields. Keep relative rigid modes, remove common gauges only. Each screw i has normal opening g_i(w) and two averaged slips
$$
s_i=\mathcal A_i[v_\alpha-v_\beta-e_\alpha\nabla w_\alpha-e_\beta\nabla w_\beta].
$$
Here A_i averages over a fixed finite footprint internal to each component; no point evaluation of H¹ membrane displacements or H² slopes. Normal/linear shear force law F_n=k_n g, F_tx=k_tx s_x, F_ty=k_ty s_y, all stiffnesses nonnegative. Energy has no 1/2. Reference sheets retain both free longitudinal edges and positive connector clearance. The reduced calculation below requires contact constraint H_b={w:Gamma w>=0} independent of v; friction, inclined contact involving v, design-dependent prestress, unstable membrane subspace, and nonlinear shear are not within this condensation proof. The more general Q+S_xi cone criterion remains applicable where its own assumptions hold.

Write full target form
$$
Q[w,v]=Q_b[w]+2\langle Dw,v\rangle+M[v].
$$
M>=0 coercive on R^perp, R=ker M finite dimensional, D maps into annihilator of R. Allow bending/membrane coupling D (including geometric work). Complete square on complement: v=v0+r, r in R, z=v0+M^-1 Dw, Q0[w]=Q_b[w]-<Dw,M^-1 Dw>. Then Q[w,v]=Q0[w]+M[z]. All inverses on complement of actual kernel. If M has negative direction, this particular proof does not apply; testing full form or another split is necessary.

## 2. Exact membrane condensation (G293)

For arbitrary N sites and base diagonal shear matrix K_t^0 with positive entries on retained channels, let s=B_s v-E_s w (B_s denotes observation, not elastic B). Write shear stiffness tau K_t^0, tau>=0. Remove zero channels. In Euclidean port space define
$$
U=(K_t^0)^{1/2}B_s R,\quad P_R=\Pi_{U^\perp},\quad
T=P_R(K_t^0)^{1/2}B_s|_{R^\perp},\quad
L=P_R(K_t^0)^{1/2}(E_s+B_sM^{-1}D).
$$
For fixed w, minimizing over all relative membrane rigid fields projects residual off U (weighted least squares), not a kinematic constraint. Remaining infimum is
$$
S_\tau[w]=\inf_z\{M[z]+\tau\|Tz-Lw\|²\}.
$$
Set J=TM^-1 T*, symmetric PSD matrix acting on U^perp, dimension <=2N. Stationarity with f=tau(Lw-Tz) gives z=M^-1 T*f, (I+tau J)f=tau Lw. Substitution:
$$
\boxed{S_\tau[w]=\langle Lw,\tau(I+\tau J)^{-1}Lw\rangle.}\tag{G293}
$$
For tau=0 the value is zero by z=0. The weighted force f is not a raw physical shear vector; recover the original observation and stiffness factors, with projected rigid equilibrium. The calculation is exact finite port reduction of the membrane inverse, not truncation of the bending fields. M inverse still requires the full mechanical Green function, e.g. strip transfer in the earlier continuation. This is the quadratic parallel-sum/shorting identity in mechanical notation.

## 3. Channel stiffness, compatibility and graph rank (G294–G297)

Spectral decomposition on U^perp: J=sum_{j=1}^m lambda_j P_j with distinct positive lambda_j, P0 projector on its kernel. Then
$$
S_\tau[w]=\tau\|P_0Lw\|²+\sum_j\frac{\tau}{1+\tau\lambda_j}\|P_jLw\|². \tag{G294}
$$
Each positive channel coefficient k_eff=tau/(1+tau lambda), reciprocal 1/tau+lambda, is increasing concave and bounded by 1/lambda. Small tau expansion tau-lambda tau²+O(tau³); large tau expansion lambda^-1-lambda^-2/tau+O(tau^-2). Fraction theta of saturation reached at tau=theta/[(1-theta)lambda], e.g. 90%,95%,99% at 9/lambda,19/lambda,99/lambda. Expansion uniform for fixed J, not automatically for varying N or sites.

ker J=ker T*, ran J=ran T. Thus P0Lw=0 iff Lw can be canceled by a membrane field modulo U. Compatible infinite shear value is <Lw,J^dagger Lw>; otherwise tau||P0Lw||²+<Lw,J^dagger Lw>+O(tau^-1||Lw||²). Lw=0 gives no shear work at any tau. This is G295. Infinite screw stiffness does not itself impose rigid composite behavior.

With A_b graph incidence of M_c components, N edges, c connected components, two independent *free* translations per component and both channels positive, rank of their weighted slip observation is 2 rank A_b=2(M_c-c). If these are exactly all effective rigid motions,
$$
\dim U^\perp=2(N-M_c+c).\tag{G296}
$$
Extra free rotations can reduce this dimension; constraints on relative translations can increase it relative to this formula. In the translation-only fully free case a forest gives zero effective shear; a two-component connected graph gives at most 2(N-1) channels (one, two, four, six sites give 0,2,6,10 respectively). These are possible port ranks, not mode counts or guaranteed gains.

For f in U^perp, f in ker J iff B_s^*(K_t^0)^(1/2)f=0 because f also annihilates rigid observations. On nonperiodic Euclidean sheets with interior translates of a fixed compactly supported nonzero footprint beta, independent membrane fields, and no constraints that hide the force distribution, each component force is sum_i (A_b)_alpha,i F_i beta(x-p_i), F=(K_t^0)^(1/2)f. Finite distinct translates independent: Fourier transform beta nonzero on an open set, exponential polynomial zero there implies identically zero, hence coefficients zero. With all distinct ports and nonzero incidence columns, J positive definite on U^perp. For coincident locations ker J on U^perp consists of local self-equilibrated forces with sum_{i:p_i=p}(A_b)_alpha,i F_i=0 on every component. Nonzero P0Lw additionally needed for a non-saturating bending contribution.

**G297 scope correction:** Euclidean translate independence does NOT prove independence on a periodic direction. A fixed rational-width rectangular footprint on the torus can have an exact partition-of-unity relation between equally spaced translates (G253–G254); Fourier transform sampled on a lattice may vanish there without vanishing on an open set. For the periodic reference one must test the actual averaged observation rank, including rigid projection; do not infer positive definiteness for all distinct periodic sites. This corrects the unqualified reference interpretation in the conversation. The exact G293–G295 remain valid even for singular J. Also if E_s uses exactly the same incidence/eccentric maps that force any self-stress to annihilate slopes, P0L may vanish even when J is singular; test it, do not infer linear growth from kernel alone.

## 4. Target stability and algebraic price (G298–G300)

For prescribed N sites, relative weights omega_i>0 sum 1 (zero weights delete channels), k_ni=K omega_i, k_txi=K tau omega_i r_xi, k_tyi=K tau omega_i r_yi, fixed tau>=0, base K_t^0=diag(omega_i r_xi,omega_i r_yi). Let A_n[w]=sum omega_i g_i². Apply G293 with multiplier K tau. Exact target criterion:
$$
Q_{K,\tau}^{red}[w]=Q_0[w]+KA_n[w]+K\tau\|P_0 Lw\|²+
\sum_j\frac{K\tau}{1+K\tau\lambda_j}\|P_jLw\|²\ge0\quad\forall w\in H_b.\tag{G298}
$$
No simplification of bending field, mode family or active normal contact. This is equivalent to full stability because every v was minimized and the minimizer is available (possibly nonunique in invisible rigid directions).

For U_-={w in H_b: Q0[w]<0}, define
$$
a=\frac{A_n[w]+\tau\|P_0Lw\|²}{-Q_0[w]},\quad
b_j=\frac{\|P_jLw\|²}{\lambda_j(-Q_0[w])},\quad c_j=\tau\lambda_j .
$$
Assume tau>0 for formulas involving c_j^-1. Stability of this field iff K a+sum_j K c_j b_j/(1+K c_j)>=1. Function continuous nondecreasing concave, strictly increasing when at least one nonzero channel; if a=0 it tends to sum b_j. Smallest positive crossing K_w (infinity if absent) is the positive root of
$$
(Ka-1)\prod_j(1+Kc_j)+\sum_jKc_jb_j\prod_{\ell\ne j}(1+Kc_\ell)=0.\tag{G299a}
$$
Degree <=m+1, not necessarily elementary radicals for arbitrary m. For no shear tau=0 set K_w=1/a (a=0 -> infinity). Fields Q0>=0 require no purchase. Exact price for this layout K*=sup_{w in U_-} K_w, with empty sup zero. Inf over sites and weights gives K_N*. This is a full-field variational supremum of algebraic roots, not a closed elementary global placement solution.

For one positive channel with c>0 and a>0 solve c a K²+[a+c(b-1)]K-1=0:
$$
\boxed{K_w=\frac{2}{a+c(b-1)+\sqrt{[a+c(b-1)]²+4ca}}.}\tag{G300}
$$
If a=0, K_w=1/[c(b-1)] for b>1 and infinity for b<=1. If c=0 return 1/a. b=1 is the boundary approachable only at infinite stiffness in the pure saturating channel. This is distinct from finite attainment.

## 5. Necessary and sufficient finite-price criterion and sharp elementary bounds (G301–G302)

For a fixed layout, tau>0 and at least one positive J eigenvalue, write b=sum b_j and
$$
\Gamma_0=\lim_{\epsilon\downarrow0}\inf_{\{w\in U_-:a(w)\le\epsilon\}}b(w),\qquad\inf\varnothing=+\infty.
$$
Then
$$
\boxed{K^*<\infty\ \Longleftrightarrow\ \Gamma_0>1.}\tag{G301}
$$
Necessity: if finite positive K stabilizes all fields, with c_max=max c_j, 1<=Ka+[Kc_max/(1+Kc_max)]b, hence Gamma0>=1+1/(Kc_max). If no unstable fields price zero, Gamma0=infinity. Sufficiency: choose epsilon0,delta>0 such that a<=epsilon0 implies b>=1+delta. On a>epsilon0 use K>=1/epsilon0; on a<=epsilon0 use c_min=min c_j and K>=1/(c_min delta). Both suffice, so K_suff=max of these two numbers. If no positive eigenvalue, only unbounded channels remain, finite iff inf_U_- a>0. Includes arbitrary cone and competition among modes, no limiting compactness of fields needed. Does not identify which positions realize Gamma0>1.

Define Kcal(a,b,c) by G300 including infinite boundary cases. Since K c_min/(1+Kc_min)b<=sum Kc_j b_j/(1+Kc_j)<=K c_max/(1+Kc_max)b,
$$
\sup_w \mathcal K(a,b,c_{\max})\le K^*\le\sup_w\mathcal K(a,b,c_{\min}).\tag{G302}
$$
If eigenvalues coincide these bounds match exactly. For distinct values they are guaranteed bounds, not approximations obtained by fitting. Same caveat about tau=0 or absent positive channels.

## 6. Actual buckling load and infinite shear limit (G303–G304)

Additional hypothesis for this part: geometric form acts only on w after reduction, so A0,L,J are independent of spectral parameter; fixed normal purchase. A0 is coercive on gauge-fixed space and G>=0 weakly continuous (compact); H_b closed convex cone. For G[w]=1,
$$
\sigma_{cr}(\tau)=\inf_{w\in H_b,G[w]=1}
\{A_0[w]+\tau\|P_0 Lw\|²+\sum_j\frac{\tau}{1+\tau\lambda_j}\|P_jLw\|²\}.
$$
Let A_inf=A0+L*J^dagger L, H_inf=H_b intersect ker(P0L). Then
$$
\lim_{\tau\to\infty}\sigma_{cr}(\tau)=\inf_{w\in H_\infty,G[w]=1}A_\infty[w].\tag{G303}
$$
Test any compatible field for upper. If limit bounded, coercivity bounds near minimizers w_tau, penalty forces P0Lw_tau->0, weak subsequence preserves cone and normalization by compact G, lower semicontinuity and finite-rank observation give lower. Empty normalized H_inf means infinite limit. No assumption that a single mode persists.

For compatible observation P0L=0 identically, fixed J, operator expansion A_tau=A_inf-tau^-1 L*(J^dagger)^2L+O(tau^-2). Let U_inf normalized minimizers of A_inf and assume finite attained limit. Compactness of minimizing sequences in weak energy topology with strong finite observations gives
$$
\mathcal B_\infty=\max_{w\in U_\infty}\|J^\dagger Lw\|²,\qquad
\sigma_{cr}(\tau)=\sigma_\infty-\mathcal B_\infty/\tau+o(\tau^{-1}).\tag{G304}
$$
Upper test with any limiting minimizer gives liminf of scaled deficit >=B_inf. Lower use minimizing w_tau, A_inf[w_tau]>=sigma_inf, and weak subsequence to U_inf with Lw_tau->Lw, gives limsup<=B_inf. Applies to multiple modes and varying active cone; coefficient maximizes over limit critical set. If B_inf=0, only o(1/tau) conclusion. The halving relation for doubling tau needs B_inf>0. If P0L!=0 the penalty produces additional relaxation and this formula is not justified without further analysis.

## 7. Simultaneous count and shear limit (open; stage 498/501)

Previously proven conditional row/area laws are fixed-ratio count asymptotics. G304 is fixed-layout shear asymptotics. The proposed joint expansion
$$
K_N^*(\tau)=K_\infty^*(\infty)+\mathfrak A/\tau+
\mathfrak C_d N^{-(1+2/d)}+o(\tau^{-1}+N^{-(1+2/d)})
$$
is a research target, NOT a theorem. J_N=T_N M^-1 T_N* changes with N and site/weight optimization. The small eigenvalues can tend to zero; actual saturation parameter for target-cost G298 is K tau lambda_j(J_N), not tau alone. Need uniform spectral distribution or force-weighted resolvent estimates, compatibility, and uniform contact/placement recovery before interchanging limits. Also distinguish increasing dimension of U^perp from positivity of J_N or coupling of L_N. The finite-load optimum of the four/six reference patterns remains open. No full model run, FE, experimental calibration, or verification of all continuum assumptions was performed for this archival addition.

## 8. Joint count/shear limit and its hard constraint (G305–G306; stages 502–504)

Return to the original full field, without requiring the membrane condensation of G293. Let V be the real Hilbert energy space modulo common gauges, B bounded nonnegative coercive off a finite kernel, G compact nonnegative, H a weakly closed homogeneous cone, P compact metric, and g_p and t_p bounded finite-dimensional observations continuous in operator norm. Here t_p includes square roots of the fixed directional shear ratios, so zero channels impose no hard constraint. For the plate reference use point normal opening and fixed finite footprint averaged slip, including eccentricity; both longitudinal edges free and sites strictly interior. Prescribed prestress, no design-dependent contact or friction. Put Q=B-sigma_*G. For positive stiffness measure xi, price xi(P), define
$$
L_{\xi,\tau}[u]=Q[u]+\int_P(|g_pu|^2+\tau\|t_pu\|^2)\,d\xi(p),\quad
K_N(\tau)=\inf\{\xi(P):\#\operatorname{supp}\xi\le N,\ L_{\xi,\tau}\ge0\text{ on }H\}.
$$
Tau is dimensionless; it scales shear relative to the normal cost, not the actual screw price. Assume a finite strict reference design at some finite positive tau (equivalently the strict target regime of G1 for combined observations, under its kernel hypothesis). Define
$$
X_t=\bigcap_{p\in P}\ker t_p,\qquad H_t=H\cap X_t,\qquad
K_h=\min_{\xi\ge0}\{\xi(P):Q[u]+\int |g_pu|^2\,d\xi(p)\ge0\ \forall u\in H_t\}.
$$
K_h is finite because the strict reference restricted to H_t has only its normal work left. The minimum exists by weak-star compactness of bounded positive measures and continuity of p->|g_pu|² for every u.

**G305 (joint optimal-value theorem).**
$$
\boxed{\lim_{N\to\infty,\ \tau\to\infty}K_N(\tau)=K_h.}
$$
The two iterated limits exist and equal K_h. This is independent of geometry, multiplicity, or a fixed active contact set, within the full-field hypotheses above. It is not a claim about convergence of optimizers or a two-term rate.

Proof: every soft feasible design is feasible on H_t, hence K_N>=K_h. Let xi_h minimize the hard price and xi_ref be the normal measure of a finite strict soft reference. Its hard form is coercive on H_t. Mix xi_h with an arbitrarily small positive fraction of xi_ref; the mixed hard form has a positive unit margin, and mass arbitrarily close to K_h. Approximate the mixed measure by a finite positive measure xi_0 in norm of the normal form, keeping the margin and mass. Fix an arbitrarily small epsilon>0 and a dense sequence p_i in P (repeat points if finite). Add epsilon/n sum_{i<=n} delta_{p_i} to xi_0, and choose tau_n=n²/epsilon (in fixed cost units; equivalently require tau_n epsilon/n=n times a fixed stiffness unit). If infinitely many of these forms are not strictly coercive, choose u_n in H of norm one with L[u_n]<=1/n in fixed energy units. B, normal work, shear work are nonnegative and G bounded, so each fixed t_{p_i}u_n->0. Extract weak u; finite-rank observations and norm continuity in p give u in H_t. Weak lower semicontinuity, compactness of G and nonnegative added terms give Q[u]+S_{n,xi_0}[u]<=0, hence u=0 by hard margin. Now G[u_n]->0, B[u_n]->0, contradict unit norm using the finite elastic kernel and its complementary gap. Thus some finite design is strictly stable at finite tau. Its mass can approach K_h arbitrarily closely. Monotonicity of K_N(tau) in each parameter proves the full joint limit and iterated limits. This construction spends a vanishing extra normal budget on hard-shear observations; the hard constraints are not confined to support(xi_h). At the non-strict ceiling a separate endpoint argument is required. If K_h=0 the conclusion is about the infimum of the normal cost, not zero physical screw stiffness at finite tau.

**G306 (hard dual and pure shear criterion).** Apply the finite-list separation proof of G2 to H_t with only g:
$$
K_h=\sup_{\substack{u_1,\ldots,u_m\in H_t\\ \max_{p\in P}\sum_j|g_pu_j|^2\le1}}
\sum_j(\sigma_*G[u_j]-B[u_j]).
$$
Include the zero list and extended-value convention. Consequently K_h=0 iff Q>=0 on H_t. If the free quotient on H_t is finite, write sigma_t=inf_{u in H_t,G[u]=1} B[u], with empty infimum infinity. Under G1, for sigma_*<sigma_t some finite layout with **pure shear** (no normal restraint) has strictly positive target form; for sigma_*>sigma_t pure shear cannot stabilize. At equality finite attainment need not hold. Proof: G1 with only t applies when H intersect X_t intersect ker B is trivial after gauges. If there is a common zero-energy invisible motion, remove it only when it is a legitimate gauge; otherwise the strict statement is conditional on that kernel assumption. Without this additional kernel condition the hard-price zero equivalence still holds. G305's soft strict reference can use normal restraint to control a relative rigid opening invisible to shear. This distinction is important for the actual two plates. No assertion that a fixed count N reaches K_h.

## 9. Uniform spectrum of membrane compliance (G307; stage 505)

Under the membrane assumptions of G293, set A_p=(weighted directional slip observation of membrane field at p) M^{-1/2} on the energy-normalized positive membrane complement. Its output dimension at most two per port (a finite maximum is enough). The field family A_p is norm-continuous on compact P, hence also continuous in Hilbert–Schmidt norm (bounded rank for differences). For arbitrary p_i, probability weights omega_i, stack T_N^0 z=(sqrt(omega_i) A_{p_i}z)_i. Project off the weighted rigid observation U_N as in G293. Then J_N=P_R T_N^0(T_N^0)^*P_R on U_N^perp. The projection and weights can depend arbitrarily on N. Let P_m be any increasing finite-rank orthogonal projections of rank m converging strongly to identity on the normalized membrane space. Set
$$
C=\sup_{p\in P}\|A_p\|_{HS}^2,\qquad
\epsilon_m^2=\sup_{p\in P}\|A_p(I-P_m)\|_{HS}^2.
$$
Compactness of the family in HS norm gives epsilon_m->0 (finite net, pointwise convergence). If lambda_{j,N} are decreasing positive eigenvalues padded with zeros,
$$
\boxed{\sum_j\lambda_{j,N}\le C,\quad
\sum_{j>m}\lambda_{j,N}\le\epsilon_m^2.}\tag{G307}
$$
Proof: write J_N=J_N^lo+J_N^hi using P_m and I-P_m; first summand PSD rank <=m, second PSD trace <=sum omega_i||A_{p_i}(I-P_m)||_HS². Project onto the orthogonal complement of the range of the first and use Ky Fan's variational trace principle (or best rank-m approximation for the stacked operator). Rigid projection is a contraction. Thus lambda_{j,N}<=C/j and, using m=floor(j/2), lambda_{j,N}<=epsilon_m²/(j-m)=o(1/j) uniformly over all layouts. In particular if positive rank r_N grows without bound, lambda_min^+<=epsilon_floor(r_N/2)²/(r_N-floor(r_N/2)). No universal positive lower bound or rank growth is inferred: coalescence, tiny weights, periodic footprint resonances and incidence dependencies can all cause small or zero eigenvalues. This is an upper spectral-tail law, not a sharp geometry-specific distribution.

## 10. Exact weighted saturation and uniform criteria (G308–G309; stages 506–508)

Use G293 notation J_N,L_N. For compatible w (P_{0,N}L_Nw=0), define the positive finite scalar measure
$$
\nu_{N,w}=\sum_{\lambda_{j,N}>0}
\frac{\|P_{j,N}L_Nw\|^2}{\lambda_{j,N}}\,\delta_{\lambda_{j,N}}.
$$
Here j indexes distinct eigenvalues with their full spectral projectors. The hard membrane energy is nu((0,infinity)). For any multiplier t>0 (t=tau at fixed shear purchase, t=K tau in G298),
$$
\boxed{D_{N,w}(t):=S_{\infty,N}[w]-S_{t,N}[w]
=\int_{(0,\infty)}\frac{d\nu_{N,w}(\lambda)}{1+t\lambda}.}\tag{G308}
$$
No approximation, lower eigenvalue bound or regular arrangement. For incompatible fields the same identity applies to the bounded part after subtracting t||P_0 Lw||²; the full hard limit is infinite. If a bounded membrane lift z_w solves Tz_w=Lw, the total nu mass is <=M[z_w], since S_inf is the minimum M norm² of compatible lifts. For two free parallel sheets with the usual common slip footprint a possible shear-cancelling lift uses v_1=e_1 grad w_1, v_2=-e_2 grad w_2; verify membrane end constraints and incorporate the D term when present. The spectral results themselves do not require this particular lift.

For any family of layouts and compatible fields (e.g. energy-bounded full-field test sets) assume uniformly bounded nu mass M_0. Then uniform convergence D(t)->0 holds iff
$$
\lim_{a\downarrow0}\sup_{N,w}\nu_{N,w}((0,a])=0.
$$
Proof: D<=nu((0,a])+M_0/(1+ta); conversely D(1/a)>=nu((0,a])/2. For any 0<alpha<=1 with uniformly bounded inverse moment M_alpha=sup integral lambda^-alpha dnu, obtain
$$
D(t)\le c_\alpha M_\alpha t^{-\alpha},\quad
c_\alpha=\alpha^\alpha(1-\alpha)^{1-\alpha}\ (\alpha<1),\quad c_1=1.
$$
Maximize x^alpha/(1+x). For alpha=1 this criterion is exact: sup tD(t)<infinity iff sup integral lambda^-1 dnu<infinity, by monotone convergence for each measure. Moreover exact uniform first-order expansion tD(t)=A_{N,w}+o(1), with A=integral lambda^-1 dnu=||J_N^dagger L_Nw||², holds (with uniformly bounded A) iff
$$
\boxed{\lim_{a\downarrow0}\sup_{N,w}\int_{(0,a]}\lambda^{-1}\,d\nu_{N,w}=0.}\tag{G309}
$$
Indeed A-tD(t)=integral [lambda(1+t lambda)]^-1 dnu; use the same split and converse. Stronger moments alpha=1+beta (0<beta<=1) give remainder <=c_beta t^(-1-beta) sup integral lambda^(-1-beta)dnu. Thus the small eigenvalues alone do not determine saturation of a load: their coupling to mechanically admissible fields is decisive. The scalar filter is the familiar Tikhonov residual; compare the general filter discussion in https://link.springer.com/article/10.1007/s10994-022-06284-8 . All identities here follow directly from G293, not a claimed new inverse-problem theorem. Transferring uniform expansions to critical buckling price still requires uniform stability and design recovery.

## 11. Exact non-additive joint law: abstract counterexample (G310–G311; stages 509–511)

The proposed general additive law in §7 is false under the abstract mechanical hypotheses alone. The following example satisfies G1 with bounded norm-continuous observations, fixed prescribed G and no contact; it is NOT a realization by Kirchhoff plates. Let V=R+ell², u=(x,y), B=s_0 x²+sum y_n² with s_0>0, G=x², H=V. P is the compact one-point compactification of the positive integers. Choose s>1/2 and observations
$$
g_n=g_\infty=x,\qquad t_n=n^{-s}(y_n-n^{-s}x),\qquad t_\infty=0.
$$
Only one nonzero shear channel, second zero. Norm-continuity at infinity follows immediately. Write d=sigma_*-s_0, B_s=sum n^(-2s)=zeta(2s), require d>B_s and K_h=d-B_s>0. A normal-only purchase d at infinity supplies a strictly stable design after a positive increase. Hard compatibility y_n=n^-s x gives K_h exactly. For mass K, atom weights k_n>=0, possible unused weight k_infty, independent minimization over all y_n gives exact normalized increase in critical stress
$$
K+\sum_{n\ge1} n^{-2s}\frac{\tau k_n}{n^{2s}+\tau k_n}.
$$
For finite N and positive tau,K, the optimal nonzero weights are assigned to an initial interval of integer sites, no need to use infinity. Exchange: replacing a selected higher n by a smaller unselected n at the same weight strictly increases the summand. Then maximize a sum of increasing concave functions with sum k_n=K. The derivative is tau/(n^(2s)+tau k_n)^2. Hence KKT yields the exact allocation
$$
k_n=(h-n^{2s})/\tau\ (1\le n\le m),\qquad
h=\frac{\tau K+\sum_{n=1}^{m}n^{2s}}{m}.
$$
All k_n outside the first m are zero, with m<=N and h>m^(2s); if m<N additionally h<=(m+1)^(2s). A zero weight at a threshold may be deleted. For unrestricted count the same formula gives finite active m since h finite; existence can also be seen by choosing h so sum (h-n^(2s))_+=tau K. The concavity tangent inequality certifies global optimality even among countably supported measures. Thus the **exact** minimal price K_N(tau) is the unique positive solution
$$
\boxed{K_N-K_h=\frac m h+\sum_{n>m}n^{-2s},\quad
h=\frac{\tau K_N+\sum_{n=1}^m n^{2s}}m.}\tag{G310}
$$
This is piecewise quadratic: with S_m=sum_{n<=m} n^(2s), T_m=sum_{n>m} n^(-2s), solve
(K_N-K_h-T_m)(tau K_N+S_m)=m²; take the positive branch with K_N>K_h+T_m and verify m conditions. Explicitly if A=K_h+T_m,
K_N=A+2m²/[tau A+S_m+sqrt((tau A+S_m)^2+4 tau m²)]. The scalar optimized gain is continuous strictly increasing in K due to the direct normal term, from zero to infinity, proving uniqueness. At fixed N, tau->infinity forces m=N and gives K_N(infinity)=K_h+T_N.

Put q=2s>1. T_m~m^(1-q)/(q-1), S_m~m^(q+1)/(q+1) (integral comparison). In the unrestricted count, active thresholds imply h/m^q->1 and tau K~q m^(q+1)/(q+1). From G305, K->K_h; m->infinity follows from threshold and tau K->infinity. Consequently
$$
K_N(\infty)-K_h\sim\frac{N^{1-q}}{q-1},\qquad
K_\infty(\tau)-K_h\sim
\frac q{q-1}\left(\frac q{(q+1)K_h}\right)^{(q-1)/(q+1)}\tau^{-(q-1)/(q+1)}.
$$
For a simultaneous limit tau/N^(q+1)->ell in (0,infinity), define a=ell K_h, a_c=q/(q+1). The threshold condition for the unrestricted solution and its monotone truncation yield m/N->min(1,(a/a_c)^(1/(q+1))). Substituting in the exact equation:
$$
\boxed{\lim N^{q-1}(K_N(\tau)-K_h)=
\begin{cases}
\frac q{q-1}\left(\frac{q}{(q+1)a}\right)^{(q-1)/(q+1)},&0<a\le a_c,\\
\frac1{q-1}+\frac1{a+1/(q+1)},&a\ge a_c.
\end{cases}}\tag{G311}
$$
The branches agree at a_c. In the second branch m/N->1 and h/N^q->a+1/(q+1); in the first h/m^q->1 (at the boundary either expression gives the same value). These limits follow from integral comparison and the exact scalar allocation, not numerical fitting. For q=4, count loss is N^-3/3 but soft continuum deficit is (4/3)(4/(5K_h))^(3/5) tau^-3/5, with crossover tau of order N^5. For q=3 count loss is N^-2/2 but soft deficit is order tau^-1/2, with crossover tau of order N^4. Thus even imposing the familiar row/area count exponents in an abstract system does not imply tau^-1 or additive two-term behavior. At the crossover even the two correct separate asymptotic laws do not add: the exact function above is not their sum. This does not disprove a plate-specific law with stronger uniform source and recovery estimates.

## 12. Consequences and remaining work (stage 512)

G305–G306 determine the hard-shear optimum in the general strict-target full-field model, with no assumption of membrane positivity beyond G1. G307–G309 determine what uniform spectral information is necessary for the G293 saturation expansion, rather than assuming a fixed minimum eigenvalue. G310–G311 show that the two-parameter additive conjecture of §7 cannot be a universal theorem on the abstract class. All preserve linear shear. Remaining: prove force-weighted source conditions and their sharp rate for physical plate Green operators, including rectangular footprint resonances, free boundaries, changing contact and arbitrary optimal layouts; transfer these estimates uniformly to optimized price. Exact finite-load placement and missing G179–G224 remain open. No FE, specimen tests, numerical parameter fit, or new independent proof verification. The first journal manuscript is unchanged; these are developments of the general theory.

