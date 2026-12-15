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

## 13. Common membrane energy space and compatible lifts (G312–G313; stages 513–515)

Keep G293 hypotheses for membrane condensation at a fixed target: Q=Q0[w]+M[z] after completing the square, contact depends only on w, M coercive on the complement of its genuine rigid kernel R. Both free longitudinal edges and positive connector clearance of the reference remain. Shear is linear with two fixed nonnegative directional ratios and a bounded finite footprint observation. All work uses the full squared-energy convention. In this section t is the scalar shear multiplier of G293 (t=K tau in G298); avoid confusing it with plate thickness.

**G312.** On the fixed normalized membrane Hilbert space Z=M^(1/2)R^perp set A_N=T_N M^(-1/2), J_N=A_N A_N*, C_N=A_N* A_N. The positive spectra, including multiplicities, of J_N and C_N coincide. This follows from the singular-vector correspondence; C_N has the same finite rank. The field space of C_N does not change with N. For a compatible lift z(w) with A_N z(w)=L_N w, the resolvent identity gives
$$
S_{t,N}[w]=\langle z,t C_N(I+t C_N)^{-1}z\rangle,\qquad
S_{\infty,N}[w]=\|\Pi_N z\|^2,
$$
where Pi_N is orthogonal projection onto (ker C_N)^perp. Hence
$$
S_{\infty,N}[w]-S_{t,N}[w]=\langle\Pi_N z,(I+t C_N)^{-1}\Pi_N z\rangle.\tag{G312}
$$
The choice of lift is immaterial modulo ker C_N. Proof: insert A_N z for L_Nw in G293, use (I+t A_N A_N*)A_N=A_N(I+t C_N), then spectral decomposition. No small-eigenvalue lower bound. Incompatible directions retain the divergent t||P0 L_Nw||² term and cannot use this finite hard-energy identity.

**G313.** Define continuum observation on Z and rigid coordinates r in finite-dimensional R by bounded norm-continuous maps a_p:Z->R^r and b_p:R->R^r (r is the number of retained shear channels here, not the rigid vector). Absorb the directional stiffness square roots in these maps. For a probability mu on compact P define
$$
U_\mu=\int a_p^*a_p\,d\mu,\quad V_\mu=\int a_p^*b_p\,d\mu,\quad W_\mu=\int b_p^*b_p\,d\mu,
\quad C_\mu=U_\mu-V_\mu W_\mu^\dagger V_\mu^* .
$$
This is exact because minimizing integral ||a_p z+b_p r||² over r is a weighted least squares problem; ker W annihilates V. Equivalently C_mu=A_mu* P_(ran B_mu)^perp A_mu with A_mu z(p)=a_p z, B_mu r(p)=b_p r in L²(mu). The range of B_mu is finite dimensional and closed. For atomic mu these are exactly the G312 operators. If mu has full support in P, C_mu z=0 iff there is a single rigid r with a_p z+b_p r=0 for every p in P: the minimizing r exists and continuity upgrades almost-everywhere zero to pointwise zero. Consequently ker C_mu is contained in ker C_muN for ANY atomic measure on P. More generally full support is only needed on the common allowed support used in this comparison. A continuum-compatible lift satisfies L_p w=a_p z(w)+b_p r(w) before rigid projection at every p. It is therefore a lift for every discretization; signs of the arbitrary rigid vector can be reversed consistently. For two free parallel plates with slip v1-v2-e1 grad w1-e2 grad w2, v1=e1 grad w1, v2=-e2 grad w2 is an H¹ lift when w in H² and these membrane fields satisfy end constraints. For the completed square include M^-1 D w in the lift. This does not impose the lift on the actual displacement; it is an admissible comparison. In general networks a common lift must satisfy all edge slips simultaneously (cycle compatibility and boundary conditions); it is not automatic.

If mu_j converges weakly to a full-support mu, all three blocks U,V,W converge in norm: each integrand is a norm-continuous compact-valued map on compact P and can be approximated uniformly by a finite partition of unity. The rigid Gram matrices have fixed common kernel ker W_mu contained in ker W_mu_j; on its finite-dimensional complement W_mu is positive definite, so for large j the complement is invertible with uniform lower bound. Hence C_mu_j->C_mu in norm, including the pseudoinverse term. If a,b are Lipschitz and mu_j sufficiently close, the same proof with the resolvent identity on the rigid complement gives
$$
\delta_j=\|C_{\mu_j}-C_\mu\|\le c W_1(\mu_j,\mu).\tag{G313}
$$
Here W_1 is the transport distance (infimum of expected distance over couplings); use any coupling directly to bound the three block differences. Constants depend on the fixed rigid Gram gap, observation norms and Lipschitz constants, not the discrete rank. Fixed interior translated footprint averages are Lipschitz for membrane H¹ fields (and H² plate slopes): extend to a bounded H¹ extension on a Lipschitz component, then ||v(.+h)-v||_L²<=|h| ||grad v||_L² and Cauchy-Schwarz against the fixed L² footprint. This is not a point-slope estimate. For varying shapes, orientations, boundary clips or nonsmooth stiffness ratios the stated Lipschitz bound must be replaced by the actual observation modulus. On a compact regular d-dimensional support a partition of diameter h=O(N^-1/d) with <=N cells and mass-matched representative points gives W_1<=h, provided this geometric covering bound holds. No restriction on the optimal arrangement is made by constructing one recovery rule.

## 14. Joint resolvent estimate and source regularity (G314; stages 516–517)

For C=C_mu and C_N=C_muN of G313, let Pi be the projection onto (ker C)^perp and z=Pi z(w). This replacement does not alter the discrete observations because ker C subset ker C_N after rigid projection. Define the total hard-continuum to soft-discrete gap, not just the fixed-layout saturation deficit:
$$
D_N(t;z)=S_{\infty,\mu}[w]-S_{t,N}[w]
=\langle z,(I+t C_N)^{-1}z\rangle\ge0.
$$
Exactly, D_N=||(I-Pi_N)z||²+<Pi_N z,(I+t C_N)^-1 Pi_N z>. Thus count loss and finite-stiffness loss use the same lifted field and operator. For delta=||C_N-C|| and a=t^-1+delta,
$$
\boxed{D_N(t;z)\le 2\langle z,a(C+aI)^{-1}z\rangle.}\tag{G314a}
$$
Proof: scalar monotonicity in the regularization parameter gives (I+t C_N)^-1<=a(C_N+aI)^-1. Also C+aI<=C_N+(a+delta)I<=2(C_N+aI); inverse order proves the result. This comparison needs no lower spectral gap, commutativity or fixed rank. For each fixed compatible z in (ker C)^perp the right side tends to zero as a->0 by spectral dominated convergence; uniformly for norm-compact lift families by a finite net and contraction. For source z=C^(alpha/2) h, 0<alpha<=1,
$$
\boxed{D_N(t;z)\le 2c_\alpha\|h\|^2(t^{-1}+\delta)^\alpha,\quad
c_\alpha=\alpha^\alpha(1-\alpha)^{1-\alpha},\quad c_1=1.}\tag{G314b}
$$
Proof maximize x^alpha/(1+x) with x=lambda/a. Uniform source norm on a family gives a uniform rate. In particular G313's mass-matched recovery gives O((t^-1+N^-1/d)^alpha), a general sufficient energy bound, NOT a sharp count exponent or an unconditional price rate. No source condition follows from energy-bounded w alone. This is a mechanical use of the classical Tikhonov filter/source condition (background: https://doi.org/10.1080/01630563.2021.2007948); the perturbation comparison is proved above.

## 15. Actual free-edge periodic plate strip: shear compliance symbol (G315; stages 518–519)

Now specialize to a mechanically explicit consequence, not an assumption of G312–G314. Two parallel isotropic Kirchhoff-Love strips periodic in x of length L, y intervals with both longitudinal edges free, one fixed interior common screw row y=y0. Fixed rectangular footprint halfwidth h in x, c in y, 0<h<L/2 and transverse rectangle strictly inside both plates. Independent in-plane fields, free relative translations; periodicity excludes nonperiodic in-plane rotation. Take membrane energy per longitudinal period length (divide physical energy by L), row Fourier inner product (1/L) integral dx, and accordingly stiffness per length. Equivalently multiply all energies and stiffnesses by L to return to total units. Use Fourier wave k_m=2pi m/L. In this application take both directional shear ratios constant positive, absorbed by a fixed invertible diagonal observation scaling (formulas below use unit ratios for readability; general constant ratios conjugate H by that scaling). Let b_y=(2c)^-1 1_[y0-c,y0+c], chi_m=sinc(k_m h), alpha=2h/L in (0,1).

For sheet i with plane-stress membrane Lamé coefficients mu_i=E_i thickness_i/[2(1+nu_i)], lambda_i=E_i thickness_i nu_i/(1-nu_i²), define M_{i,k} from the exact free-edge membrane form
$$
M_{i,k}[U,V]=\int_{I_i}\{\lambda_i|ikU+V'|²+2\mu_i(|ikU|²+|V'|²)+\mu_i|U'+ikV|²\}\,dy .
$$
Assume elastic positivity mu_i>0, lambda_i+mu_i>0. Let B_i(U,V)=integral b_y (U,V)dy. For m!=0,
$$
H_m=\sum_{i=1}^2 B_i M_{i,k_m}^{-1}B_i^*,\qquad
J_m=\chi_m^2 H_m.\tag{G315a}
$$
Incidence signs disappear in this two-sheet compliance sum. This is exact at all nonzero modes, with inverses from the existing free-edge strip Green transfer. H_m positive definite: B_i* injective for nonzero vector, inverse positive. Free relative translations remove the mean row channel, so set J_0=0 in the projected problem (do not treat the raw k=0 Green inverse as invertible).

The principal limit is
$$
\boxed{k_m^2 H_m\longrightarrow H_*=\frac1{2c}\sum_{i=1}^2
\begin{pmatrix}(\lambda_i+2\mu_i)^{-1}&0\\0&\mu_i^{-1}\end{pmatrix}.}\tag{G315b}
$$
Proof: periodic strip Korn inequality with lower-order L² term implies M_{i,k}>=C k² I on L² for large |k|, uniformly in k; equivalently apply Korn's second inequality to each Fourier mode and absorb the lower-order term. Thus k² M_{i,k}^{-1} are uniformly bounded. For smooth compactly supported vector phi(y) in the strip, k^-2 M_{i,k} phi->D_i phi in L² with D_i=diag(lambda_i+2mu_i,mu_i), since derivative terms carry at most one power of k. Compact support satisfies the natural free traction conditions; use the differential operator associated with the form. Applying the uniformly bounded rescaled inverse to this convergence gives k² M_{i,k}^{-1} D_i phi->phi. Density of these tests and uniform bound give strong convergence to D_i^-1 on L²; apply to b_y times constant vectors (no smoothness of b_y required). Integral b_y²=1/(2c) yields H_*. This proof retains the actual free edges; no infinite-plane replacement is required for the leading term. By positivity at the finitely many remaining nonzero k, constants 0<c1<=c2<infinity exist such that
$$
c_1 |m|^{-2}I\preceq H_m\preceq c_2 |m|^{-2}I,\quad m\ne0.
$$
In particular J_m has order |m|^-4 multiplied by sin²(pi alpha m) for the fixed rectangular footprint, including exact zeros. This is the spectrum in row Fourier coordinates, not the full two-dimensional elastic eigenvalue spectrum.

## 16. Exact aliases for discrete row sampling (G316; stage 520)

Let d(x) be the two-vector unaveraged-in-x prescribed slip demand after transverse footprint averaging and completed-square coupling (eccentric slopes retained). Its Fourier coefficients d_m define b_m=chi_m d_m; do not confuse b_m with the rigid map of §13. Suppose d in H¹(periodic row), as holds for a transverse fixed L² average of H¹ membrane field or H² slope. Then b continuous and Fourier series absolutely summable. For the continuum row after rigid projection,
$$
S_{\infty,\mathrm{row}}=\sum_{m\ne0:\chi_m\ne0} d_m^*H_m^{-1}d_m,\qquad
S_{t,\mathrm{row}}=\sum_{m\ne0} b_m^*(t^{-1}I+J_m)^{-1}b_m.
$$
The hard series converges by the two-sided bound. Nonzero modes with chi_m=0 are unobserved, not assigned infinite cost; b_m=0 exactly.

For N equally spaced sites x_j=j L/N, weights 1/N, use the discrete Fourier transform with scalar product N^-1 sum. Translation invariance gives block circulant compliance, and Fourier series of the raw covariance gives aliases (absolute convergence of J_m). For residue r modulo N, other than zero,
$$
J_{N,r}=\sum_{\ell\in\mathbb Z}J_{r+\ell N},\quad
b_{N,r}=\sum_{\ell\in\mathbb Z}b_{r+\ell N},\qquad
\boxed{S_{t,N}=\sum_{r\ne0\bmod N} b_{N,r}^*(t^{-1}I+J_{N,r})^{-1}b_{N,r}.}\tag{G316}
$$
The zero residue is removed by relative translations, including all its aliases. If all J in a residue vanish then b sum vanishes, and the term is zero for any t. In hard limit use J_N,r pseudoinverse; b lies in its range. The covariance and b sums include complex conjugacy for real fields; sum all positive/negative frequencies without an extra half. To derive normalization explicitly, a row kernel with coefficients J_m sampled at x_j-x_l, multiplied by 1/N in the operator, acts on e^(2pi i rj/N) by sum J_{r+lN}. Discrete b coefficients follow from the same finite character orthogonality. Thus no missing N factor. This exact expression is for a prescribed regular row, not the unrestricted optimal arrangement.

## 17. Joint upper rates, arithmetic resonance and a sharp fixed-mode correction (G317–G318; stages 521–524)

Define D_N=S_inf,row-S_t,N, nonnegative by G312–G314 (or by Cauchy-Schwarz on each alias block). For low modes 0<|m|<N/2 with chi_m!=0, the alias correction R_m,N=sum_{l!=0}J_(m+lN) obeys 0<=R<=C N^-4 I, using the symbol bound and |sin|<=1. For a demand with only this low mode in its residue the energy gap satisfies
$$
b_m^*[J_m^{-1}-(J_m+R_{m,N}+t^{-1}I)^{-1}]b_m
\le C d_m^*H_m^{-1}d_m\min\left(1,\frac{(t^{-1}+N^{-4})|m|^4}{\sin^2(\pi\alpha m)}\right).
$$
Proof: normalize by J_m^(1/2), use I-(I+X)^-1<=min in quadratic norm of I and X for X PSD. For arbitrary d split at |m|<N/2 (boundary/Nyquist and zero-observable modes handled by the high or invisible part). The high part contributes at most its hard energy. D_N is a PSD quadratic form in d (Cauchy-Schwarz on each residue), so sqrt(D_N) obeys the triangle inequality and D_N<=2(D_low+D_high). Thus
$$
D_N\le C\sum_{0<|m|<N/2,\ \chi_m\ne0}|m|²|d_m|²
\min\left(1,\frac{(t^{-1}+N^{-4})|m|^4}{\sin^2(\pi\alpha m)}\right)
+C\sum_{|m|\ge N/2}|m|²|d_m|².\tag{G317a}
$$
The mean d is removed; it does not enter either side.

If alpha rational, all nonzero sine values are bounded away from zero. More generally suppose |sin(pi alpha m)|>=c |m|^-kappa on all observable nonzero m (kappa=0 for rational alpha; a Diophantine lower bound for irrationals). For d in H^(1+beta), beta>0, use min(1,x)<=x^gamma, gamma=min(1,beta/(2+kappa)), and the high tail:
$$
\boxed{D_N\le C\|d\|_{H^{1+\beta}}²
[(t^{-1}+N^{-4})^\gamma+N^{-2\beta}].}\tag{G317b}
$$
Constants depend on fixed footprint, moduli, row and arithmetic bound, not N,t. This is a sufficient energy bound for the given row/demand; not a statement about all critical fields or optimized buckling price. For the continuum t-only gap the exact criterion for O(t^-1) for this d is
$$
\sum_{m\ne0:\chi_m\ne0}\frac{|m|^6 |d_m|²}{\sin²(\pi\alpha m)}<\infty .
$$
Indeed t D_cont(t) increases to sum b_m*J_m^-2 b_m, by monotone convergence; the two-sided H_m bounds yield equivalence with the stated series. For irrational alpha without any Diophantine lower bound one cannot deduce a power rate just from arbitrary finite Sobolev regularity. Even a smooth demand can be constructed for a Liouville alpha: select rapidly growing m_j with |sin(pi alpha m_j)|<=m_j^-j², choose d_(±m_j)=m_j^-j e for fixed real vector e, zero otherwise (start j>=3). Every finite Sobolev norm finite; at t_j=m_j^4/sin²(pi alpha m_j), the m_j channel gives D_cont>=c m_j^(2-2j), which dominates t_j^-epsilon for any fixed epsilon>0 along sufficiently large j. This is a smooth prescribed slip-demand example, not a demonstration that the optimized critical field has such arithmetic behavior. Exact resonances for rational alpha are omitted, whereas very small nonzero sine is not omitted.

**G318 (sharp finite harmonic limit).** For fixed nonzero observable m, with N>2|m|, define theta_N={N alpha}. Along any subsequence theta_N->theta, dominated convergence of the alias sum using G315 yields
$$
N^4 R_{m,N}\to H_*\,c_m(\theta),\quad
c_m(\theta)=\frac{L²}{4\pi^4\alpha²}
\sum_{\ell\ne0}\frac{\sin²(\pi(\alpha m+\ell\theta))}{|\ell|^4}.
$$
Equivalently the series is zeta(4)-cos(2pi alpha m) Re Li_4(exp(2pi i theta)), since the odd sine contributions cancel between l and -l. It is strictly positive for observable m for every theta: if all terms vanished, the equations for l=1,2 imply alpha m integer, contrary to observability. Rational alpha with denominator q and N a multiple of q gives c_m=L² zeta(4) sin²(pi alpha m)/(2 pi^4 alpha²). Matrix resolvent expansion at the fixed positive J_m, uniformly for t->infinity and N->infinity along the subsequence:
$$
\boxed{
D_{m,N}(t)=
t^{-1}\|J_m^{-1}b_m\|²+
N^{-4}c_m(\theta)\langle J_m^{-1}b_m,H_*J_m^{-1}b_m\rangle
+o(t^{-1}+N^{-4}).}\tag{G318}
$$
Proof: J_m+R+t^-1 I inverse = J_m^-1-J_m^-1(R+t^-1 I)J_m^-1+O((||R||+t^-1)²) with fixed constants. For a fixed trigonometric polynomial, all distinct nonzero modes have distinct nonzero residues for large N, so sum these formulas over observable modes; for real demands conjugate pairs are included. The crossover of the shear-energy loss in this class is t of order N^4, not necessarily the crossover of normal opening energy or optimal price. No finite-mode assumption is used for G312–G317, and G318 explicitly restricts only its sharp coefficient to fixed finite Fourier support. In particular it does not contradict the abstract nonadditivity example G311. On unrestricted N for irrational alpha the N^-4 coefficient can oscillate with theta_N; no single constant is asserted.

## 18. Conditional transfer from joint energy to optimized target price (G319; stages 525–526)

Return to arbitrary geometry and common support with a full-support probability mu, continuum-compatible lift for every w, and contact cone independent of membrane field. Use G293 target condensation at the prescribed sigma*. Write A_n,mu[w]=integral g_p(w)² dmu. For K>0 define the hard form F_h(K)=Q0+K A_n,mu+S_inf,mu and soft discrete F_N(K,t)=Q0+K A_n,muN+S_t,N with t=K tau. Assume K_*>0 is a feasible hard threshold for this fixed mu, K_ref>K_* satisfies F_h(K_ref)[w]>=m_ref ||w||² on H_b, m_ref>0, and the comparison is uniform on H_b unit fields:
$$
D_N(K_*\tau;z(w))\le e_{N,\tau}\|w\|²,\quad
|A_{n,\mu_N}[w]-A_{n,\mu}[w]|\le \eta_N\|w\|².
$$
The first may follow from G314 with bounded source map on the relevant full space; it is not supplied merely by H² regularity or by G318 on a finite field family. By monotonicity in t and affinity of hard form in K,
$$
\boxed{
K_N(\tau)\le K_*+(K_\mathrm{ref}-K_*)\frac{e_{N,\tau}+K_\mathrm{ref}\eta_N}{m_\mathrm{ref}}
}\tag{G319}
$$
when the fraction <=1 and the recovery has <=N sites. Proof: take K equal to RHS; interpolate hard forms between K_* and K_ref to get margin e+K_ref eta; subtract the uniform soft and normal errors. No prescribed critical mode or active set. If K_* is also the global hard price of G305, subtract its global lower bound to get a two-parameter optimized-price enclosure. Otherwise G319 is only an upper bound using this chosen mu. A full-support hard optimum need not exist; then strict reference mixing and quantitative control of the resulting constants are required. Likewise compactness of a critical set alone does not ensure the uniform form estimate on all w; a stable-complement reduction and uniform near-critical estimates would be an alternative not proved here. The result is a sufficient transfer principle, not the sought universal sharp law.

## 19. Status after G319 (stage 526)

G312–G314 give a common fixed Hilbert-space representation and an exact, geometry-independent count/shear resolvent estimate for compatible lifts. G315–G318 identify the actual periodic free-edge one-row membrane symbol, its rectangular-footprint arithmetic zeros, exact finite-count aliases, sufficient joint regularity-dependent rates, and a sharp correction for fixed finite Fourier demands. G319 states the additional uniform conditions that turn an energy bound into a whole-structure price bound. The model retains simple linear shear and eccentricity. General optimal-location, multiple rows with interacting footprints, variable contact, nonperiodic geometry, sharp force regularity for actual critical fields, and the global sharp joint price law remain open. G315–G318 use a single uniform row only as a mechanical specialization, not as a general design restriction. No new numerical simulations, FE, fitting, or independent proof review; manuscript scope unchanged.

## 20. Strong, not uniform, shear convergence and a stable-slice theorem (G320–G323; stages 527–531)

Use the G293 fixed-target reduction and G312–G314 common compatible lift. Write V_b for the real bending Hilbert space, H_b for the closed convex homogeneous contact cone. Assume Q0 has a finite-dimensional nonpositive spectral block and a positive gap on its orthogonal complement, in the V_b metric. This follows for the uncoupled bending B_b-sigma G_b of the reference (B_b has finite kernel and G_b compact); for a general completed-square Q0 it must be checked. Let Z:V_b->Z_m be the bounded compatible lift projected onto (ker C_mu)^perp for a fixed full-support probability mu on the common allowed support. Define the normal forms A=A_n,mu and A_N=A_n,muN. The recovery measures have <=N sites on that support, converge weakly to mu and hence satisfy ||A_N-A||->0 and C_N->C_mu by G313. With t=K tau, the exact condensed forms are
$$
F_h(K)=Q_0+KA+Z^*Z,\qquad
F_N(K)=Q_0+KA_N+Z^*Z-D_N(K\tau),\quad
D_N(t)=Z^*(I+tC_N)^{-1}Z .
$$
These identities retain all bending fields and contact. Assume K_*>0, F_h(K_*)>=0 on H_b, and a K_ref>K_* with F_h(K_ref)[u]>=m_ref ||u||² on H_b (m_ref>0). Full-support hard design at K_* is not asserted in arbitrary placement problems. The joint limit means N,tau->infinity independently.

**G320.** D_N(t) is PSD and ||D_N(t)||<=M_D=||Z||². G314 gives D_N(t)[u]->0 for every fixed u; therefore D_N(t)u->0 in norm since
$$
\boxed{\|D_N(t)u\|²\le M_D D_N(t)[u].}\tag{G320}
$$
Here forms are identified with bounded self-adjoint operators by the V_b inner product. Pointwise strong convergence does not imply norm convergence. For example if C_mu is injective compact of infinite rank and Z=I, every finite-rank C_N has an infinite-dimensional nullspace, so ||D_N||=1 for all N,t. This is why the uniform source assumption of G319 is too restrictive in general.

**G321 (uniform stable complement with invisible neutral modes).** Split V_b=E_- plus W by the negative spectral subspace of Q0, retaining the neutral directions in W. Use orthogonal projections in the chosen Hilbert metric. If E_- empty, the target needs no connectors. Otherwise E_- is finite dimensional and Q0>=0 on W with finite kernel and positive gap off it. Set
$$
R=\ker(Q_0|_W)\cap\ker A\cap\ker Z,\qquad P_R^\perp=\Pi_{R^\perp}.
$$
R is a finite-dimensional subspace of the original bending space; it need not be a legitimate kinematic gauge. It annihilates Q0 globally by the spectral split, A_N by full support of mu and continuity of normal observations, and the soft/hard shear terms by Zr=0. Thus all F_N(K), F_h(K) and their differences annihilate R, including cross work. The strict hard reference implies H_b intersect R={0}. Consequently
$$
\|u\|\le C_H\|\Pi_{R^\perp}u\|\quad(u\in H_b).
$$
Otherwise unit u_j in H_b with projected norm->0 converge strongly along a subsequence to a unit vector of R, by finite dimensionality, contradiction. This estimate preserves the original contact cone; no relative neutral motion is deleted from it.

For K=K_* or K_ref the soft forms converge strongly to F_h(K), not necessarily in norm. They have Q0 plus PSD uniformly bounded additions. For any bounded weakly convergent u_j->u and joint sequence, expand at u and use strong operator convergence for cross terms, nonnegativity of the additions and the gap of Q0 off its finite nonpositive block. With c0>0 the positive spectral gap this gives
$$
\liminf_j \{F_{N_j}(K)[u_j]-F_h(K)[u]-c_0\|u_j-u\|²\}\ge0 .
$$
In particular F_h(K_*)|W is coercive on W intersect R^perp: a unit sequence of energy tending to zero has a weak limit in its kernel R, hence zero there, while the Q0 gap prevents vanishing energy. The same argument and the displayed lower estimate give a uniform c_W>0 for sufficiently large N,tau:
$$
\boxed{F_N(K_*)[v]\ge c_W\|\Pi_{R^\perp}v\|²\quad(v\in W),\qquad
F_N(K_{\rm ref})[u]\ge c_{\rm ref}\|u\|²\quad(u\in H_b).}\tag{G321}
$$
For the second assertion apply the estimate to a contradicting unit sequence, obtaining a positive lower bound min(m_ref,c0) for its liminf; take any smaller positive c_ref. The constants are joint-uniform along the recovery for large N,tau; this is a qualitative coercivity threshold, not an explicit integer N_0. No membrane spectral lower bound or uniform D_N norm estimate is used.

**G322 (exact stable-slice transfer inequality).** For feasible a in E_- let u_a minimize F_h(K_*) on H_b intersect {Pi_E_- u=a}. Define m(a)=F_h(K_*)[u_a]>=0. Coercivity on W modulo R and the cone bound above make minimizing sequences bounded: expand at the fixed a, bound cross work by a constant times ||a|| ||Pi_Rperp v||, and complete the square. Weak closedness of slice and weak lower semicontinuity of the positive W quadratic give attainment. The minimizer need not be unique in R; all form values and estimates of E u_a below are independent of that ambiguity. For any feasible u=u_a+v, v in W, minimality on the convex slice gives F_h(K_*)(u_a,v)>=0 (one-sided derivative). Put Delta A=A_N-A, E=K_* Delta A-D_N(K_* tau). Then G321 and completion of the square on W intersect R^perp yield
$$
\boxed{F_N(K_*)[u]\ge m(a)+E[u_a]-c_W^{-1}\|E u_a|_{W\cap R^\perp}\|².}\tag{G322a}
$$
In particular
$$
F_N(K_*)[u]\ge m(a)-K_*|\Delta A[u_a]|
 -(1+2M_D/c_W)D_N(K_*\tau)[u_a]
 -2K_*² c_W^{-1}\|\Delta A u_a\|² .\tag{G322b}
$$
All bilinear terms use the no-half convention. This follows from (x+y)^2<=2x²+2y² and G320. Crucially it does not expand in ||D_N||. The corresponding exact slice infimum is m(a)+E[u_a]-sup_{v in W,u_a+v in H_b}{-2F_h(u_a,v)-2E(u_a,v)-F_N(K_*)[v]}, which requires neither an unchanged active contact set nor an approximate free release.

For quantitative use define M=||F_h(K_*)|| and the family of hard slice minimizers with ||a||<=1, m(a)<=M. They have uniformly bounded V_b norm by the completion-of-square and cone bound, even if the set of feasible a has a boundary where its fibers vary. Every unit test u in H_b has a in this family since m(a)<=F_h(K_*)[u]<=M. Let alpha_N=sup over this family |Delta A[u_a]|, b_N=sup ||Delta A u_a||, d_N(t)=sup D_N(t)[u_a]. Define
$$
\epsilon_{N,\tau}=K_*\alpha_N+2K_*² b_N²/c_W+
(1+2M_D/c_W)d_N(K_*\tau).
$$
G322 implies F_N(K_*)>=-epsilon_{N,tau}||u||² on H_b. Only this family of minimizers, not all fields of bounded energy, is tested for the rates. The statement of the inequality needs no compactness or uniform regularity of that family. It does not assert d_N->0 for every abstract cone without more information.

**G323 (price transfer with no uniform full-space source condition).** For fixed tau the original full form is affine in K; minimizing over membrane coordinates makes F_N(K)[u] concave in K for each u. Alternatively t C_N(I+t C_N)^-1 is operator concave in t. Interpolate the two bounds at K_* and K_ref with theta=epsilon/(c_ref+epsilon). The interpolated condensed form is nonnegative on H_b. Hence for the global price with this recovery allowed,
$$
\boxed{K_N^\star(\tau)\le K_*+(K_{\rm ref}-K_*)
 \frac{\epsilon_{N,\tau}}{c_{\rm ref}+\epsilon_{N,\tau}}.}\tag{G323}
$$
If K_*=K_h of G305 this is a global excess enclosure; otherwise it is an upper bound relative to the chosen hard design. It is not an elementary evaluation of the optimal locations. Unlike G319, only direct normal work and normal residual on the hard slice family, and scalar shear deficit on that family, enter the quantitative bound. The squared residual makes exact moment/quadrature cancellation useful. No simple eigenvalue, differentiable contact set or full-space source regularity is assumed. In the bilateral case one may instead use the kernel of F_h(K_*) and its positive complement, with the same completion-of-square bound and only the critical eigenspace as test family. For a general cone, replacing the whole slice family by the hard critical set without a growth/recovery argument is not justified.

## 21. Reaction measure on hard slices, with no assumed slip smoothness (G324; stages 532–533)

Suppose the contact cone is H_b={u:Gamma u>=0 on compact contact domain D_c}, Gamma:V_b->C(D_c) bounded, and there is an opening lift r0 in W with Gamma r0=1. This is a mechanical condition, not a generic property of convex cones. For the two periodic parallel plates with initially touching frictionless contact over the closed overlap, constant relative transverse opening is in ker Q0 and hence W (subtract only common gauge if necessary). Both longitudinal edges remain free; all installed points have fixed positive clearance. Do not require a uniformly positive actual critical gap.

Let u_a be any of the bounded hard slice minimizers of G322. For v in W with Gamma v>=0, u_a+sv is feasible for s>=0, so the functional ell(v)=F_h(K_*)(u_a,v) is nonnegative. If Gamma v=0 use both signs to obtain ell(v)=0. It factors through Gamma(W). Furthermore
$$
|\ell(v)|\le \ell(r_0)\|\Gamma v\|_\infty
$$
by testing ||Gamma v||_inf r0 +/- v. The induced functional on the subspace Gamma(W) containing constants is positive and has norm equal to its value at 1. Extend it to C(D_c) preserving its norm by Hahn-Banach; equality of norm and value at 1 implies positivity (test 0<=f<=1 and use 1-f). The Riesz representation theorem gives a nonnegative finite Radon measure lambda_a such that
$$
\boxed{F_h(K_*)(u_a,v)=\int_{D_c}\Gamma v\,d\lambda_a
\quad(v\in W),\qquad
\lambda_a(D_c)=F_h(K_*)(u_a,r_0)\le C\|u_a\|.}\tag{G324}
$$
This is stationarity on the fixed-negative-coordinate slice, not the assertion of a unique contact multiplier. Complementarity on u_a itself is not needed and is not asserted by this particular extension. The total reaction bound is uniform on the slice family. For actual zero-energy hard critical u, the same argument on all V_b also gives integral Gamma u d lambda=0. If the opening direction is absent from W, the above proof cannot be used on that slice without a different constraint qualification. The bilateral case has lambda=0. This derives force regularity from a geometric opening lift and the equilibrium, not a prescribed contact-active set.

## 22. Uniform free-edge bending Green bound (G325; stages 534–535)

Specialize now to the same two periodic Kirchhoff-Love strips, fixed positive thickness and elastic moduli, fixed longitudinal compressive prestress, with membrane geometric work and bending-membrane coupling absent (the reference form). Use the energy per length convention of G315. The cone is frictionless touching overlap; free longitudinal edges, fixed interior common row, fixed symmetric rectangular shear footprint. Constant relative translations are free in the membrane problem. Both shear ratios constant positive (unit ratios below; fixed diagonal scalings do not change the estimates). This is a physical specialization of the general G320–G324, not a general geometry assumption.

For k=2pi m/L, the uncoupled bending Fourier form of plate i is
$$
q_{i,k}[w]=D_i\int_{I_i}
 (|w''|²+k^4|w|²-2\nu_i k²\operatorname{Re}(w''\bar w)
 +2(1-\nu_i)k²|w'|²)\,dy-\sigma_* t_i k²\int_{I_i}|w|²dy .
$$
For |nu_i|<1, D_i>0 and fixed sigma_*, sufficiently large |k|, it is uniformly comparable to ||w''||²+k²||w'||²+k⁴||w||² (constants include D_i). Natural free conditions are those in the earlier strip Green formula. All sufficiently high Fourier modes lie in W when using a translation-invariant H² inner product and the spectral split of Q0. No restriction on the high modes themselves is made.

Let G_{i,k}(y,z) be the inverse kernel with evaluation load at z, including z at a free endpoint via the variational definition. There are constants C,gamma>0 independent of large |k| and of y,z in the whole closed strip such that
$$
\boxed{|G_{i,k}(y,z)|\le C |k|^{-3}e^{-\gamma |k||y-z|},\qquad
|\partial_yG_{i,k}(y,z)|\le C |k|^{-2}e^{-\gamma |k||y-z|}.}\tag{G325}
$$
Proof without replacing the strip by an infinite plane: rescale s=|k| y and divide the form by |k|³. On an interval of length |k| times the physical width (>=1 for high k) the rescaled form a_k is bounded and uniformly coercive on H², by the displayed expression (the stress term is lower by k^-2). For the unit evaluation inverse U at s0, take weight omega=exp(phi), phi=gamma(sqrt(1+(s-s0)²)-1). Then |phi'|+|phi''|<=2gamma, omega(s0)=1. The derivative product rule in the displayed form gives
$$
|a_k(U,\omega²U)-a_k(\omega U,\omega U)|\le C\gamma\|\omega U\|_{H²}²
\quad(0<\gamma<=1).
$$
Indeed substitute omega U for U; for each derivative of order at most two the extra terms have factors phi', phi'' or (phi')² and bounded coefficients, and Cauchy-Schwarz controls all products. For complex fields use the real part. The form domain is all H² in the transverse interval, so the test omega²U needs no essential boundary condition. For gamma small, absorb the error by coercivity; RHS a_k(U,omega²U)=overline{U(s0)} is bounded by C||omega U||_H² using the one-dimensional trace bound uniform on intervals of length >=1 (use unit subintervals, including endpoints). Thus weighted H² norm <=C. The same trace bound for the function and first derivative, and |phi'|<=gamma, give |U(s)|+|U'(s)|<=C exp(-gamma |s-s0|), adjusting C for the square root offset. Scaling back the point-source inverse gives the factors |k|^-3 and |k|^-2. This proof includes natural free edges and arbitrary finite measure forcing; it is not an interior-only asymptotic. Reciprocity follows from the self-adjoint positive high-k form. Standard Kirchhoff-Love H² variational coercivity is consistent with the background formulation in https://doi.org/10.1093/imanum/drab062 ; the scaled kernel estimate above is derived directly, not imported from that paper.

## 23. Critical/slice slip and gap regularity from equilibrium (G326; stages 536–537)

Continue the single common row of G315. The hard normal design uses uniform row measure dx/L (probability). Denote the gap by g(x) at that interior level. The two-vector d_m is the Fourier coefficient of the eccentric slope demand before longitudinal box averaging and after transverse box averaging. Write E_m for this bounded observation on bending fields (include e1,e2); its components are averages of ik w_i and w_i' with fixed transverse box density and signs. Let Q_{b,m} be the direct sum of the two bare bending Fourier forms. Hard shear after membrane condensation contributes E_m* H_m^-1 E_m at observable nonzero m (chi_m!=0); at exact zero it contributes zero. Mean removed by free relative translations. This is G315/G316 at continuum hard limit, not a pointwise slope evaluation.

By G324 the reaction lambda_a has bounded mass uniformly on the hard slice family. The normal purchase force -K_*g dx/L on the row has bounded total variation because H² controls the continuous gap. Therefore for all sufficiently high |m| the bare plus hard-shear equilibrium on W is
$$
(Q_{b,m}+E_m^*H_m^{-1}E_m)w_m=f_m
\quad(\chi_m\ne0),
$$
with f_m a vector of finite complex transverse measures of total variation <=C uniformly in a,m. At chi_m=0 omit the E term. This follows by testing all Fourier fields in W; Fourier projection of each normal or contact measure has TV at most the original TV (up to the consistent period normalization). No pressure smoothness, absolutely continuous contact reaction, or stationarity in the excluded negative block is assumed.

Let w_m^0=Q_{b,m}^{-1}f_m. G325 gives sup_y|w_m^0(y)|<=C |m|^-3. The averaged slope demand obeys the sharper bound
$$
|d_m^0|=|E_m w_m^0|\le C |m|^{-3}.
$$
For the x derivative integrate |k| times the first Green bound against the fixed transverse box: integral exp(-gamma |k||y-z|)dy<=2/(gamma|k|). For the y derivative use the second bound and the same integral; multiplying by fixed 1/(2c) and eccentricities does not change the power. This works uniformly even for measure forces at a free edge, and also bounds the point value of Q_b,m^-1 E_m^* applied to a port vector by C|m|^-3 times its norm (self-adjointness, evaluate the averaged derivative of the kernel with its source at the point). It does not apply to an unaveraged point slope.

For observable m, applying E_m to the full equilibrium gives
$$
d_m=(I+R_m H_m^{-1})^{-1}d_m^0,\qquad R_m=E_mQ_{b,m}^{-1}E_m^*\succeq0.
$$
Because H_m is SPD with condition number uniformly bounded by G315, conjugate I+R_m H_m^-1 to I+H_m^-1/2 R_m H_m^-1/2 to bound the inverse uniformly. Thus |d_m|<=C |m|^-3. At invisible modes d=d0. Also w_m=w_m^0-Q_b,m^-1 E_m^*H_m^-1 d_m, where ||H_m^-1 d_m||<=C |m|^-1. The correction in point values is O(|m|^-4), so the row gap satisfies |g_m|<=C |m|^-3. Finitely many low modes are bounded by the V_b bound on the slice family and bounded observations. In summary,
$$
\boxed{|d_m|+|g_m|\le C(1+|m|)^{-3}
\quad\text{uniformly over the hard slice family}.}\tag{G326}
$$
This proves d,g in H^s of the row for every s<5/2, with uniform norm at each fixed such s; in particular the endpoint dyadic bound sum_{M<=|m|<2M}(|d_m|²+|g_m|²)<=C M^-5 also holds. It is an upper estimate, not a claim of optimal regularity or membership in H^(5/2). It is derived from hard equilibrium with possibly singular contact reactions and retains eccentric shear. It is not a uniform bound on arbitrary H² bending fields or on arbitrary soft eigenmodes. No arithmetic restriction on footprint width is used for G326.

## 24. Joint price upper law for the physical permitted-row class (G327–G328; stages 538–541)

For the recovery of N equally spaced sites and equal relative weights on the single permitted row, the normal quadrature error Delta A has uniform estimates on the hard slice family:
$$
|\Delta A[u_a]|\le C N^{-3},\qquad
\|\Delta A u_a\|_{V_b^*}\le C N^{-3/2}.\tag{G327a}
$$
Proof: from G326, the Fourier convolution for g² obeys |(g²)_m|<=C(1+|m|)^-3: split the convolution into |j|>=|m|/2 or |m-j|>=|m|/2 and use summability. The uniform-rule error is the sum of nonzero N-multiple coefficients, hence O(N^-3). For a test v, its row gap belongs to H^(3/2) with norm bounded by ||v||_Vb (interior trace H², or high-k point trace from the scaled H² norm). The product of that gap with g_a is bounded in H^(3/2) by the one-dimensional Sobolev algebra inequality and the uniform H^(3/2) norm from G326. The discrepancy of the N-grid probability from dx/L has H^(-3/2) norm O(N^-3/2), by summing (1+|lN|²)^(-3/2) over l!=0. Duality proves the second estimate. All normal work uses point openings, not point membrane observations. This yields the squared residual order N^-3 in G323 without requiring a full form norm rate.

For shear, define alpha=2h/L and the explicit arithmetic modulus
$$
\mathcal R_\alpha(a)=\sum_{\substack{m\ge1\\\sin(\pi\alpha m)\ne0}}
m^{-4}\min\{1,a m^4/\sin^2(\pi\alpha m)\},\qquad a>0.
$$
G317a and G326, including high-frequency sum_{m>=N/2}m^-4<=C N^-3, give
$$
\boxed{\sup_{u_a}D_N(t)[u_a]\le C[\mathcal R_\alpha(t^{-1}+N^{-4})+N^{-3}].}\tag{G327b}
$$
For every fixed alpha in (0,1), R_alpha(a)->0 by dominated convergence; no rationality, genericity or Diophantine hypothesis is needed for this modulus. Exact zeros are omitted, not interpreted as very small nonzero channels. If a quantitative lower bound |sin(pi alpha m)|>=c m^-kappa holds on observed modes, p=4+2kappa>3. Split at m approximately a^-1/p; sum a m^(p-4) below and m^-4 above, obtaining R_alpha(a)<=C a^(3/p) for a<=1. Rational alpha is included with kappa=0. This uses the endpoint coefficient bound directly and avoids an arbitrary epsilon loss from the Sobolev exponent. No universal matching lower bound in alpha is inferred.

**G328 (unilateral physical row-price theorem).** Restrict the permitted dictionary to the one fixed interior row; normal weights and longitudinal site locations remain arbitrary in the definition of K_N,row^*. The full hard shear constraint is all observations on this row. Translation invariance of the original periodic full energy and cone, and linearity of normal work on the hard constraint, allow any hard feasible measure to be averaged over translations, giving uniform row measure of the same mass. Thus the optimal hard price on this dictionary is attained at K_* dx/L (G305 compactness); assume K_*=K_h,row^*>0 and the strict attainable target regime of G1 for the row combined observations. The strict finite reference averaged in x and restricted to the hard-shear space yields a strict hard reference at uniform row measure. More explicitly: strict full form >=c(||w||²+||v||²) on the full cone; minimizing over compatible membrane fields retains >=c||w||², then averaging the normal measure preserves that inequality by translation isometries. Increase K_ref above K_* if necessary. Hence the hard margin required in G321–G323 holds; no assumption of hard-optimal critical mode is used. In this periodic free-membrane model the compatible lift of G313 exists for all w by taking the eccentric slopes as membrane displacements (no essential membrane constraints). The finite nonpositive bending block and W opening lift are as in G324–G325. All constants depend on the fixed plates, target, row, footprint and hard/reference margins.

Apply G323 with G327a,b and t=K_* tau. The recovery is an admissible N-site design; every soft design on the row has price >=hard row price. Thus for all sufficiently large N,tau jointly,
$$
\boxed{0\le K_{N,\mathrm{row}}^\star(\tau)-K_{h,\mathrm{row}}^\star
\le C[N^{-3}+\mathcal R_\alpha((K_*\tau)^{-1}+N^{-4})].}\tag{G328a}
$$
If the observed sine lower bound holds with kappa>=0,
$$
\boxed{K_{N,\mathrm{row}}^\star(\tau)-K_{h,\mathrm{row}}^\star
\le C[N^{-3}+((K_*\tau)^{-1}+N^{-4})^{3/(4+2\kappa)}].}\tag{G328b}
$$
In particular for rational fixed footprint alpha, subadditivity of the power 3/4 gives the explicit law
$$
\boxed{0\le K_{N,\mathrm{row}}^\star(\tau)-K_{h,\mathrm{row}}^\star
\le C(N^{-3}+\tau^{-3/4}).}\tag{G328c}
$$
The corresponding sufficient balance of the two upper terms is tau of order N^4. Neither the rate nor the balance is asserted sharp. G318's fixed-harmonic N^-4 shear loss cannot replace G327b in this contact-driven family: summing arbitrarily many high modes produces the weaker N^-3 upper order even for rational width. This theorem covers unilateral contact, competing modes, arbitrary normal weights and positions *on the prescribed row*; only the recovery is regular. It does not prove the hard optimum over the entire two-dimensional overlap lies on a single row. K_h,row may differ from the global hard price; the bound is not a global full-overlap excess estimate. If the row cannot reach the target strictly, K_h=0, essential membrane constraints invalidate the common lift, or the opening direction is absent, the stated quantitative transfer does not apply. The general G305 limit still has its own scope.

## 25. Status after G328 (stage 541)

G320–G323 replace the full-space uniform error hypothesis of G319 by hard-slice energy and residual tests, with a uniform positive complement derived from strong (not norm) shear convergence; invisible relative neutral motions are retained in the cone. G324 supplies finite reaction measures on slices under an opening lift. G325–G326 derive actual free-edge high-frequency decay and uniform hard-slice slip/gap coefficients O(m^-3), without assuming Sobolev source regularity or finitely many harmonics. G327–G328 transfer this to an explicit optimized-price upper law for a single permitted periodic row, including an arithmetic-free convergent modulus and the rational-width N^-3+tau^-3/4 bound. These are upper bounds, not sharp two-term asymptotics. The physical sharp lower bound, possible improvements from contact cancellation, multiple interacting rows (mean/alias rigid projection must be redone), full-overlap free placement, nonperiodic geometries and general networks lacking a common compatible lift or opening lift remain open. No numerical FE, experiment, fitted data or independent proof review performed. No change to the first journal manuscript.

## 26. Hard dual attainment and an exact excess identity (G329; stages 542–543)

Return to the original full energy space V and G1 assumptions, with bounded norm-continuous normal observation g_p and vector shear observation T_p (including the square roots of fixed directional ratios), compact P, prescribed prestress and a weakly closed homogeneous cone H. In the force-recovery part below H is also convex. No membrane elimination, compatible lift, periodicity, or a prescribed contact-active set is needed for G329 or G333–G335. Use Q=B-sigma_*G with nonnegative target, H_t=H intersect all ker T_p, and
$$
L_{\xi,\tau}[u]=Q[u]+S_{n,\xi}[u]+\tau S_{t,\xi}[u],\quad
S_{n,\xi}=\int g_p^*g_p\,d\xi,\quad S_{t,\xi}=\int T_p^*T_p\,d\xi.
$$
Cost is normal stiffness mass, not a monetary or combined normal/shear cost. Assume a finite reference xi_ref with L_(xi_ref,tau0)>=c_ref ||u||² on H, c_ref>0, tau0>0. Let xi_h be ANY optimal hard measure of G305, with mass K_h>0 (zero-cost cases can be treated separately). All energy identities use the no-half convention.

**G329.** There is a finite positive Radon measure nu on the weakly compact unit ball of H_t with
$$
\Phi(p)=\int g_p(u)^2\,d\nu(u)\le1,\qquad
-\int Q[u]\,d\nu(u)=K_h.
$$
Proof: G306/G2 supplies maximizing finite lists. Normalize each nonzero field to norm one, using its squared norm as the dual atom weight. Restrict the strict reference to H_t; on it shear vanishes. For a feasible list of value d, c_ref nu(V)<=integral (Q+S_n,xi_ref)[u]dnu<=K_ref-d. Thus a maximizing sequence has bounded mass. The weak unit ball is compact metrizable (V separable); extract a weak measure limit. Each g_p is finite rank, so g_p(u)^2 is weakly continuous on this ball, preserving feasibility at each p. Q is weakly lower semicontinuous since B>=0 and G compact; Portmanteau gives upper semicontinuity of the objective. Weak duality bounds the limit objective by K_h, proving attainment. No atomic attainment or finite contact multiplier is asserted. Norm and bilinear integrals are measurable on this ball. Zero fields may have weight but have no work.

Complementarity, from integrating the hard stability inequality, gives L_h[u]=(Q+S_n,xi_h)[u]=0 for nu-a.e. u and Phi=1 xi_h-a.e. This holds for EVERY hard optimum with the same certificate. For any soft feasible measure xi of mass K:
$$
\boxed{K-K_h=\int_P(1-\Phi)\,d\xi+\int L_{\xi,\tau}[u]\,d\nu(u).}\tag{G329}
$$
All dual fields lie in H_t, so their shear work is zero for every layout. Both terms on the right are nonnegative. This is an exact lower-bound mechanism independent of the support of xi_h; it does not require optimality or bounded spectral rank of xi.

## 27. Shear-invisible variations and a lower count bound for unrestricted placement (G330–G331; stages 544–547)

The next physical lower bound concerns two parallel Kirchhoff–Love sheets, common overlap D, free longitudinal edges in the reference, fixed positive clearance of P from the overlap boundary, frictionless initially touching contact, and slip v1-v2-e1 grad w1-e2 grad w2 averaged on fixed footprints. Independent membrane fields and no essential constraints on variations supported in the interior overlap. Use H² bending and H¹ membrane spaces on Lipschitz strips/overlap with the usual extension and multiplication bounds (periodic x allowed). For nonperiodic ends take P with positive clearance there too, or verify admissible cutoff and end conditions separately. Q bounded on full V; no need for positive membrane block in this proof. Let g=w1-w2 in D, choose orientation so g>=0. For any real smooth q of compact support in D with 0<=q<=1, define V_q u by
$$
\delta w_1=qg/2,\quad \delta w_2=-qg/2,\qquad
\delta v_1=e_1\nabla\delta w_1+e_2\nabla\delta w_2,\quad \delta v_2=0.
$$
Extend the compactly supported corrections by zero to each sheet. All gauges, if used, are removed by their harmless common representatives. Then delta g=qg, delta s=0 pointwise, so T_p V_q u=0 for all p, for either directional shear ratio. For u in H_t, u+s V_q u lies in H_t for |s|<=1, since gap becomes (1+s q)g and contact elsewhere is unchanged. The H² algebra bound in dimension two gives ||V_q u||_V<=C||q||_H² ||u||_V; the derivative in the membrane correction is in H¹. Thus the variation uses the actual full field, not a prescribed normal mode. For a general network this construction is valid only when there is a corresponding bounded shear-invisible, contact-preserving local variation; cycles or essential constraints can obstruct it. Background multiplication theorem: https://r-grande.github.io/Expository/Products%20in%20Sobolev%20Spaces.pdf (H^s algebra for s>d/2); the variation and price estimates are derived here.

**G330 (exact empty-site test).** Let xi be any feasible soft N-atomic measure, and q vanish at every purchased location. For nu-a.e. u, L_h[u]=0 and the two-sided feasible variation give L_h(u,V_q u)=0 by differentiating its nonnegative quadratic at s=0. At the actual purchased sites both normal and shear observations of the correction vanish. Hence
$$
L_{\xi,\tau}(u,V_q u)=-\int q\,g_p(u)^2d\xi_h(p),\qquad
L_{\xi,\tau}[V_q u]=Q[V_q u].
$$
Test u+s V_q u for 0<=s<=1, then integrate and use G329 and complementarity Phi=1 xi_h-a.e.:
$$
\boxed{K-K_h\ge 2s I_q-s^2 C_0\|q\|_{H²}^2,\qquad
I_q=\int q\,d\xi_h,\quad 0\le s\le1.}\tag{G330a}
$$
Here C_0 may be any positive bound >=||Q|| C_lift² integral ||u||²dnu. It is independent of layout, count and shear ratio tau. If J_q=C_0||q||_H²², optimizing the scalar s gives
$$
K-K_h\ge
\begin{cases}I_q^2/J_q,&0\le I_q\le J_q,\ J_q>0,\\
2I_q-J_q,&I_q>J_q.
\end{cases}
$$
Take zero when I_q=J_q=0. Thus a convenient bound is I_q²/(J_q+I_q) with zero convention; no small-amplitude assumption on q is made. This is not a claim that all hard critical gap traces are uniformly positive. Dual saturation supplies the aggregate normal coverage exactly. Shear cannot eliminate this lower bound, even at arbitrarily high stiffness, because the test is shear-invisible.

**G331 (concentration law).** Let zeta be any nonzero diffuse positive submeasure of xi_h, M=zeta(P)>0. It may be xi_h itself. Define omega_zeta(r)=sup_{p in P} zeta(B(p,r)), Euclidean balls (periodic distance in x if applicable). For h<=h0 choose a smooth grid partition of unity on a neighborhood of P with supports of diameter <=C_g h, bounded overlap and derivatives of order j<=2 bounded by C h^-j. Such functions are obtained by rescaling and normalizing translates of a fixed smooth nonnegative bump covering a square grid, or by using periodic charts; constants are independent of h. Mark every partition function nonzero at any purchased p_i. At most C N functions are marked. Their sum b lies in [0,1], equals 1 at every purchased p_i, and has support in the union of B(p_i,C_g h). Let q0 be a fixed smooth cutoff supported in D with q0=1 on P, 0<=q0<=1, and put q=q0(1-b). Then q vanishes at all sites, 0<=q<=1, and
$$
I_q\ge M-N\omega_\zeta(C_g h),\qquad
\|q\|_{H²(D)}²\le C(1+Nh^{-2}).
$$
For the norm bound use bounded overlap pointwise on derivatives, each marked support has area O(h²), and each derivative of order j contributes O(h^(2-2j)); multiplying by the fixed q0 adds only lower derivative terms and a constant. There is no site-separation condition, even if all N sites nearly coincide. Then whenever N omega_zeta(C_g h)<=M/2,
$$
\boxed{K_N^\star(\tau)-K_h\ge \frac{c}{1+Nh^{-2}}.}\tag{G331a}
$$
Constants depend on the fixed hard optimum/certificate, submeasure mass and mechanical domains, not on N, tau, or the chosen layout. For arbitrary atomless zeta the concentration function tends uniformly to zero (compactness plus absence of atoms), so an h>0 exists for every finite N; this proves a strict finite-count gap for every tau, including the infimum at infinite tau. It also precludes an alternative finite hard optimum under these physical variation assumptions.

If zeta satisfies the upper mass bound zeta(B(p,r))<=C r^d for 0<r<=r0, 0<d<=2, choose h=c_d N^-1/d small enough. Then
$$
\boxed{K_N^\star(\tau)-K_h\ge c_d' N^{-(1+2/d)}.}\tag{G331b}
$$
This needs an upper local mass bound on a nonzero portion of a hard optimum, not a smooth density, fixed rows or a lower bound on a selected critical gap. It is consistent with the earlier bump estimates but removes their prescribed empty-patch coverage assumption by using dual saturation and a mask of occupied cells.

In the full-overlap periodic two-strip reference, P=T_L times a compact transverse allowed interval with fixed positive clearance. The full contact cone, prescribed energy and hard space H_t are invariant under simultaneous longitudinal translations (constant ratios and translation-invariant footprints). Average any hard optimum over those translations, preserving mass and stability on H_t. The resulting measure is xi_h=dx/L times a finite transverse measure eta, not necessarily a finite row mixture. Its ball mass is <=2 K_h r/L for r<L/2. Consequently, for the GLOBAL optimum over the entire allowed overlap, irrespective of the actual transverse placement,
$$
\boxed{K_{N,\mathrm{overlap}}^\star(\tau)-K_{h,\mathrm{overlap}}^\star\ge c N^{-3}.}\tag{G331c}
$$
This uses K_h>0 and strict reachability on the full dictionary. If a nonzero submeasure of the averaged optimum has bounded area density, G331b with d=2 gives the stronger c N^-2 lower bound. A uniform transverse density, or a finite set of optimal rows, is NOT established. On the single permitted row of G328, the uniform hard optimum gives d=1 and the same lower exponent. These results are lower bounds, not sharp coefficients. If the hard normal price vanishes they do not supply a positive constant. The physical local variation is a substantive hypothesis and cannot be applied automatically to general folded networks.

## 28. A layout-independent lower bound on the finite-shear loss (G332; stage 548)

Use G329 again in the full space. Let W_m be any closed linear subspace of the lineality H intersect (-H) such that g_p(v)=0 for all v in W_m and all p (e.g. pure membrane variations for frictionless parallel sheets). Convexity of H makes u+s v admissible for all real s. This is more general than the specific membrane condensation. Define r_u in W_m as the Riesz representative of Q(u,.) restricted to W_m, using the chosen V norm. Put
$$
R_m=\int\|r_u\|^2d\nu,\qquad
M=\|Q\|+1,\qquad C_t=\sup_{p\in P}\|T_p|_{W_m}\|^2.
$$
The harmless 1 here is a fixed positive form-norm unit; any positive upper bound for Q[v]/||v||² on W_m is sufficient. For u in H_t, L_(xi,tau)(u,v)=Q(u,v). Stability on the full affine line yields
$$
|Q(u,v)|^2\le L_{\xi,\tau}[u]L_{\xi,\tau}[v]
\le L_{\xi,\tau}[u](M+\tau K C_t)\|v\|^2.
$$
Take v=r_u, integrate and use G329:
$$
\boxed{(K-K_h)(M+\tau K C_t)\ge R_m.}\tag{G332a}
$$
If R_m>0 and C_t>0, solve the quadratic for delta=K-K_h:
$$
\boxed{\delta\ge
\frac{2R_m}{M+\tau C_t K_h+
\sqrt{(M+\tau C_t K_h)^2+4\tau C_t R_m}}.}\tag{G332b}
$$
For C_t=0 take delta>=R_m/M. In the strict joint limit G305, R_m>0, K_h>0 and C_t>0 give liminf tau delta>=R_m/(C_t K_h). The lower bound is exact as an inequality for all N and tau; it is not a proof that the physical sharp shear exponent is 1. It is nontrivial only if a hard certificate carries nonzero membrane reaction work. If there is a family of such certificates, any one can be used and one may maximize the lower bounds over them. If R_m=0 there is no positive shear lower bound from this test. Indeed in the actual uncoupled flat plate model with zero eccentricity, Q=Q_b+M_m, M_m>=0, s observes only v, and contact/normal observation depends only on w, minimization v=0 proves price independent of tau for every N. Thus a universal strictly positive shear correction cannot follow merely from a linear shear channel. For nonzero eccentricity the reaction condition must be checked, not assumed.

Combine G331 and G332 using max(x,y)>=(x+y)/2. For the full-overlap periodic reference with R_m>0 and K_h>0, for large tau,N:
$$
K_{N,\mathrm{overlap}}^\star(\tau)-K_{h,\mathrm{overlap}}^\star
\ge c_1 N^{-3}+c_2\tau^{-1},
$$
with reduced positive constants. A d-dimensional diffuse submeasure replaces N^-3 by N^-(1+2/d). On the single rational-width row, G328 supplies the matching COUNT order for tau>=constant N^4, but not a matching shear exponent: lower tau^-1 and upper tau^-3/4 remain distinct. No sharp crossover follows.

## 29. Hard force approximation without membrane lifts (G333; stages 549–550)

Now return to the arbitrary full-field convex cone H of G1. Let Q=A^*A-Z^*Z, where A is the square root of the positive spectral part of Q and Z maps the negative spectral subspace to Euclidean coordinates weighted by square roots of its negative eigenvalues. Negative dimension m is finite by the compact geometric perturbation of B and its finite kernel. No positive gap for Q is required in the argument below; only the finite negative dimension. If m=0, no connectors are needed. Let xi_h be a hard optimum, possibly with incomplete support. Put D u=(Au,g_.u in L²(xi_h)). Hard feasibility is equivalent to ||Zu||<=||Du|| on H_t.

For every unit direction a in R^m, separating the cone image (a dot Zu,Du) of H_t from the open cone t>||y||, as in G52, gives y_a with ||y_a||<=1 and
$$
D^*y_a-Z^*a\in H_t^*.
$$
Positive dual convention H^*={l:l(u)>=0 on H}. The bipolar identity is
$$
\boxed{H_t^*=\overline{H^*+\operatorname{span}\{T_p^*f:p\in P,\ f\in\mathbb R^{r}\}}^{\|\cdot\|}.}\tag{G333a}
$$
Proof: the positive dual of the sum inside the closure is exactly H intersect all ker T_p, since the linear span contains both signs. Apply the bipolar theorem for closed convex cones and identify Hilbert duals. The closure is essential: no closed-range, constraint qualification or exact hard shear multiplier is presumed. Background separation/bipolar theorem: https://link.springer.com/article/10.1007/s43069-023-00279-4 ; the following constructive certificate is derived from it and G52.

Fix epsilon>0 (in the units of the normalized inequality ||Zu||<=||Du||). Choose a finite net of unit directions a_j of radius <=epsilon/(2||Z||), with ||Z||>0. For each a_j use G333a to choose l_j in H^* and finitely many port force vectors f_ji, on a common union p_1,...,p_q, with
$$
\|D^*y_j-Z^*a_j-l_j-\sum_i T_{p_i}^* f_{ji}\|\le\epsilon/2,\quad \|y_j\|\le1.
$$
Zero-pad omitted forces. Signs of the f's in the next norm estimate are irrelevant. Since l_j(u)>=0, Cauchy–Schwarz in weighted port space and approximation of the maximizing direction imply for every u in H
$$
\boxed{\|Zu\|\le\|Du\|+
F_\epsilon\left(\sum_i\omega_i\|T_{p_i}u\|²\right)^{1/2}
+\epsilon\|u\|.}\tag{G333b}
$$
Here omega_i>0 sum 1 and F_epsilon²=max_j sum_i ||f_ji||²/omega_i. There always exist finite q and F_epsilon for every epsilon>0: discard zero columns and use any strictly positive weights. If all f=0, omit the shear reserve entirely, F=0. The maximum over the net is upgraded to the norm by the additive epsilon/2 bound, not a fixed finite-mode approximation. All u in the original cone are tested. No restrictions on shape, contact activity, number of components, location of xi_h, or existence of a membrane lift. The certificate may become costly as epsilon decreases; no universal bound on q(epsilon), F_epsilon is claimed.

## 30. Optimal sharing of the shear-force reserve (G334; stage 551)

For the finite certificate family of G333 the best common weights solve an exact finite-dimensional convex perspective problem:
$$
F_\epsilon^2=\min_{\omega\in\Delta_q}\max_j\sum_i\frac{\|f_{ji}\|^2}{\omega_i}.
$$
After deleting all-zero columns, objective is coercive at the simplex boundary (some j has nonzero force in each column), so an interior minimizer exists. Equivalently use 0/0=0, positive/0=infinity. The exact dual is
$$
\boxed{F_\epsilon^2=\max_{\pi\in\Delta_J}
\left(\sum_i\sqrt{\sum_j\pi_j\|f_{ji}\|^2}\right)^2.}\tag{G334a}
$$
Proof: express the maximum as maximum over probability pi; the cost is convex in omega, affine in pi. Apply convex minimax with compact pi on the open positive simplex, or truncate omega_i>=delta and let delta decrease to zero. For fixed pi use Cauchy–Schwarz to minimize sum_i a_i/omega_i at omega_i proportional to sqrt(a_i), with zero coefficients by a limiting weight. The maximum is attained by continuity. At an optimal pi paired with a primal minimizer, stationarity in omega gives
$$
\boxed{\omega_i^\star=\frac{\sqrt{\sum_j\pi_j^\star\|f_{ji}\|^2}}{\sum_k\sqrt{\sum_j\pi_j^\star\|f_{jk}\|^2}}.}\tag{G334b}
$$
If nonzero columns remain, F>0 and every such maximizing pi has positive aggregate in each column, since a saddle with the strictly positive primal minimizer has F²>0 and the Lagrange multiplier for sum weights equals F². At zero total force no reserve is needed. This optimizes the common force certificate, not the entire placement problem. Different destabilizing directions can use different forces, but the locations and weights purchased must be shared.

## 31. Quantitative whole-domain recovery with arbitrary hard-optimal support (G335; stages 552–553)

Let xi_(h,n) be any mass-matched n-atomic approximation of xi_h with normal form error eta_n=||S_n,xi_(h,n)-S_n,xi_h||. Such approximations exist by compactness and norm continuity of g_p^*g_p; on a compact metric cover of mesh h, eta_n<=K_h omega_g(h), where omega_g is the operator-norm modulus of that normal rank-one form (choose representatives and assign cell masses). No requirement that xi_h have full support. If K_h=0 use zero measure. Take the G333 certificate on q sites, optimized weights of G334 (or any certificate weights), reserve mass b>0 and add b sum omega_i delta_pi. Unlike G313–G328, the reserve sites need not lie on support xi_h. Since all actual connectors have both normal and tau-scaled shear channels, ignoring their added normal work and ignoring shear work of the normal quadrature is conservative and mechanically legitimate.

Write z0=||Z||, t=b tau, F=F_epsilon. G333b gives
$$
\|Zu\|\le\sqrt{1+F²/t}\,[\|Du\|²+t\sum_i\omega_i\|T_{p_i}u\|²]^{1/2}+\epsilon\|u\|.
$$
Therefore, using (x-e)_+²>=x²-2ex for x,e>=0,
$$
Q[u]+S_{n,\xi_h}[u]+t\sum_i\omega_i\|T_{p_i}u\|²
\ge -\left(z_0^2\frac{F²}{t+F²}+2\epsilon z_0\right)\|u\|².
$$
Replace xi_h by xi_(h,n), add the other nonnegative connector work. The purchased measure xi0 has mass K_h+b and satisfies L_(xi0,tau)>=-E ||u||² on H where
$$
E=\eta_n+2\epsilon z_0+z_0²\frac{F_\epsilon²}{b\tau+F_\epsilon²}.
$$
When F=0 and b=0 interpret the last fraction as zero; otherwise take b>0. For tau>=tau0 the strict reference still has L_ref>=c_ref||u||². Mix xi0 with xi_ref in fraction E/(c_ref+E); affine full-form dependence on xi at fixed tau makes the result stable on H. If n_ref is the reference count, the total count is at most n+q+n_ref (coincidences can only reduce it), and
$$
\boxed{0\le K_{n+q+n_{\rm ref}}^\star(\tau)-K_h
\le b+(K_{\rm ref}-K_h-b)\frac{E}{c_{\rm ref}+E}.}\tag{G335a}
$$
The right side is the exact excess of the constructed design. K_ref is the strict reference mass, K_ref>=K_h. A simpler (weaker) bound uses C_ref=K_ref/c_ref:
$$
K_{n+q+n_{\rm ref}}^\star(\tau)-K_h
\le b+C_{\rm ref}\left(\eta_n+2\epsilon z_0+\frac{z_0²F_\epsilon²}{b\tau}\right).
$$
If F>0, minimize the last b-dependent terms by choosing b=z0 F_epsilon sqrt(C_ref/tau):
$$
\boxed{K_{n+q+n_{\rm ref}}^\star(\tau)-K_h
\le C_{\rm ref}(\eta_n+2\epsilon z_0)
+2z_0 F_\epsilon\sqrt{C_{\rm ref}/\tau}.}\tag{G335b}
$$
If F=0 no b term, use b=0 and q=0. This is an explicit two-parameter recovery bound valid for every chosen finite force certificate, including arbitrary plate networks or full-overlap placement with no common compatible membrane lift. Taking n->infinity, tau->infinity at fixed epsilon, then epsilon->0, reproduces the joint hard limit G305 constructively. It is quantitatively useful when force effort and count are controlled as epsilon decreases. For example if all unit a admit exact certificates (epsilon=0) on a common fixed finite force set with sup directional effort F<infinity, the same inequality directly gives O(eta_n+tau^-1/2); this is an additional exact-certificate condition, not a universal rate. For a compact regular d-dimensional spatial dictionary and norm-Hölder normal observations of exponent gamma, mesh quadrature gives eta_n=O(n^-gamma/d), with gamma<1 available for point H² openings in two dimensions via Sobolev embedding. This crude upper rate is not the sharp row/area law. More refined moment matching and force estimates can improve it. If shear force ports are already purchased with adequate positive weights, the reserve b can be avoided in a separate construction; no such assumption is used here.

## 32. Two-sided consequences and scope (G336; stage 554)

The geometry-independent core is G329 (hard critical dual and exact cost identity), G332 (finite shear lower bound whenever an appropriate normal-invisible lineality subspace and nonzero residual exist), G333–G335 (approximate hard-force representation, exact common allocation, and finite-count recovery). They use full fields and linear shear, and do not require G293 membrane condensation, single/multiple rows, periodicity, a full-support hard optimum or a fixed active contact set. They do require the stated G1 gap/compactness and strict reference; convexity for the directional force and lineality arguments. The local count bound G330–G331 is proved for the compatible two-parallel-sheet variation, not for all networks. The full-overlap periodic lower bound c N^-3 is genuinely independent of chosen connector locations and does not assert a hard optimal row arrangement. A diffuse submeasure with bounded d-dimensional mass gives the stronger stated exponent where applicable. For a rational-width single permitted row, combining G328 and G331–G332 gives, under R_m>0,
$$
c(N^{-3}+\tau^{-1})\le K_{N,row}^\star(\tau)-K_{h,row}^\star
\le C(N^{-3}+\tau^{-3/4})
$$
for sufficiently large N,tau (without R_m>0 keep only N^-3 below). In particular the count-dominated range tau>=c0 N^4 has two-sided Theta(N^-3), not a sharp coefficient. For full-overlap placement no matching upper N^-3 is proved here; the hard measure can have area support or more complicated transverse structure. Remaining decisive tasks are sharp physical force-effort/count estimates in G333, the exact shear exponent, classification of hard optimal transverse measures, and general network local variation compatibility. The formulas contain no fitted constants; bounding constants are mechanical and certificate dependent. No numerical FE, experiments, full regression or independent proof audit was run; the first journal manuscript is unchanged.

## 33. Local hard-gap equilibrium with symmetric eccentricity (G337; stages 555–556)

Retain the full-field model and strict target hypotheses of G329, with frictionless initially touching contact and point normal opening, fixed finite shear footprints, prescribed prestress, and simple diagonal linear normal/shear springs. For this physical specialization take two identical isotropic Kirchhoff–Love strips, periodic x of length L, both longitudinal edges free, overlap D_c=T_L times (0,o), and P=T_L times [epsilon,o-epsilon] with fixed positive clearance. The uncoupled bending/membrane form of the reference is used: the geometric work is longitudinal bending work with prescribed equal compressive stress sigma_*; no membrane geometric work or bending/membrane coupling. Equal eccentricity e_1=e_2=e in the convention s=A_p(v_1-v_2-e_1 grad w_1-e_2 grad w_2). The directional shear ratios may be nonnegative; for the translation symmetry conclusion below they and the footprint law are translation invariant. The local argument is not restricted to one row. Use energies per longitudinal length, area measure dA=dx/L dy, normal stiffness measure xi of total per-length mass K. All distributional differential identities use dA as reference (equivalently multiply the measure equations by L for ordinary dx dy). D_s=Et_s³/[12(1-nu_p²)] is the single-plate bending stiffness, D_r=D_s/2, b=sigma_* t_s/D_s. Do not confuse Poisson ratio nu_p with the hard dual measure nu. The gap g=w_1-w_2 is nonnegative on the closed overlap.

For any hard optimum xi_h and any hard zero-energy field u in H_t, L_h=Q+S_n,xi_h satisfies L_h[u]=0. On the linear hard space X_t, the functional ell(v)=L_h(u,v) is nonnegative whenever Gamma v>=0 (one-sided test u+sv), and annihilates ker Gamma by testing both signs. The global constant relative opening r0 has Gamma r0=1 and is shear invisible, because slopes vanish; it is permitted by the reference free/periodic conditions. As in G324, bound |ell(v)|<=ell(r0)||Gamma v||_infinity, extend the induced positive functional on Gamma(X_t) containing constants to C(closed overlap) by Hahn–Banach preserving norm, and use Riesz representation. There exists a positive finite measure lambda_u such that
$$
L_h(u,v)=\int \Gamma v\,d\lambda_u\quad(v\in X_t),\quad
\lambda_u(D_c^{cl})=L_h(u,r_0),\quad g\,\lambda_u=0.
$$
The last assertion follows from v=u and nonnegative gap. On the G329 weak unit-ball hard dual fields, the mass bound is uniform since L_h bounded. No uniqueness of contact pressure or fixed active set is needed. The same construction works for the bilateral case with lambda=0.

For any smooth periodic test psi compactly supported in the open transverse overlap, take delta w_1=psi/2, delta w_2=-psi/2, delta v_i=0. Then delta g=psi and delta s=0 for every footprint, since e_1=e_2 and all slope changes cancel before averaging. Extend by zero to the components, preserving essential conditions and harmless common gauges. Thus the test lies in X_t even when psi has arbitrary sign. In the symmetric plate form the bending virtual work equals the relative form D_r times the isotropic Kirchhoff bilinear form of g and psi on the overlap; integration by parts against interior tests gives D_r Delta²g. The geometric work gives +(sigma_* t_s/2) g_xx in the distributional operator (compression subtracts sigma_* t_s/2 integral g_x psi_x). Normal work gives g xi_h. Consequently
$$
\boxed{D_r(\Delta²g+b g_{xx})\,dA+g\,\xi_h=\lambda_u\quad\text{on }D_c.}\tag{G337}
$$
The first term denotes a distribution, not an a priori density; the equation implies it is a measure. Reactions at the physical overlap boundary do not enter interior tests. This is an exact equation on the entire open overlap, not an assumption of zero shear in the actual finite-stiffness model. The hard fields and optimal measure still depend on the full shear constraints, component domains and contact. The local decoupling does not imply that the global gap solves a separate boundary value problem independent of the remaining fields.

The same proof applies to unequal constant isotropic plates if D_1,D_2>0, the Poisson ratios may differ (the interior isotropic differential operator is D_i Delta²), prescribed longitudinal membrane forces satisfy N_1/D_1=N_2/D_2=b, and e_1 D_2=e_2 D_1. Use delta w_1=a psi, delta w_2=-(1-a)psi, a=D_2/(D_1+D_2), D_r=D_1D_2/(D_1+D_2). Assume uncoupled membrane/bending forms as above, and an admissible global opening lift for the contact representation. Otherwise the scalar decoupling G337 does not follow; the general uniqueness theorem below does not require these coefficient equalities.

## 34. Uniqueness of the hard optimal normal measure (G338; stage 557)

This result uses G329 and the general local variation mechanism of G330, not the special decoupled equilibrium G337. Let P be compact and the hard optimum attained at positive finite price K_h. Assume the following multiplier-variation property: for a dense linear class of real continuous scalar tests q on P (uniform norm), for every hard critical field u in the support of a common hard dual, there is V_q u in X_t such that u+s V_q u belongs to H_t for all sufficiently small positive and negative s, and
$$
g_p(V_q u)=q(p)g_p(u)\quad(p\in P).
$$
There is no need for a uniform amplitude bound to prove uniqueness. In G330 for two parallel sheets use arbitrary real smooth q supported in the open overlap, delta w_1=qg/2, delta w_2=-qg/2, delta v_1=e_1 grad delta w_1+e_2 grad delta w_2, delta v_2=0. Then gap=(1+s q)g and all shear changes vanish. Smooth cutoff tests are uniformly dense on compact interior P (polynomial approximation in local coordinates, or periodic smooth approximation and extension). Different elastic moduli, thicknesses, eccentricities, and even nonperiodic domains are allowed if the admissible variations of G330 exist. For a multi-component network the multiplier property must be verified, including cycles and compatibility; it is not presumed.

Let xi_1,xi_2 be any two hard optima. G329 supplies one common dual nu, and for nu-a.e. u both L_1[u]=L_2[u]=0. Differentiate the two nonnegative energy polynomials along the two-sided variation:
$$
L_1(u,V_q u)=L_2(u,V_q u)=0.
$$
Subtract to eliminate the entire structural form Q:
$$
\int q(p)g_p(u)^2\,d(\xi_1-\xi_2)(p)=0.
$$
Integrate over nu; the integrand on the left is measurable because it is expressed solely by the bounded observations and q. By complementarity Phi=1 for both xi_1 and xi_2 almost everywhere. Hence
$$
\int q\,d(\xi_1-\xi_2)=0.
$$
By density and the finiteness of the measures,
$$
\boxed{\xi_1=\xi_2.}\tag{G338}
$$
For K_h=0 uniqueness of the zero positive measure is immediate. No simple critical eigenvalue, finite dual support, full-support hard measure, positive membrane block, reflection symmetry, or scalar plate equation is required. This also works for an arbitrary target form Q on the energy space provided the hard price, common dual and variation conditions hold. In particular if a symmetry group preserves the full target form, contact, shear kernels and allowed normal dictionary (including cost), it sends the unique hard optimum to itself. In the periodic reference, longitudinal translations therefore enforce xi_h=dx/L times eta(y) for the UNIQUE optimum (not merely the existence of a symmetrized one). Reflection, when an actual symmetry of the full two-sheet geometry and observations, similarly implies a symmetric eta. No conclusion about uniqueness of individual critical modes or finite soft-optimal designs follows.

A quantitative version for arbitrary hard-feasible xi of mass K>=K_h is available under the uniform G330 product bound. Let nu be the hard dual, L_h[u]=0 and q a real smooth cutoff test with ||q||_infty<=1. Write delta=K-K_h, Phi<=1. For nu-a.e. u, the cross work L_xi(u,V_q u)=integral q g_p(u)^2 d(xi-xi_h). Test both signs with common 0<s<=1, integrate and choose the sign of the integral. Since T_p V_q u=0 and g_p(V_q u)=qg_p(u), the integrated quadratic work is bounded above by J=C_0||q||_H²²+K||q||_infty² (use Phi<=1); this also holds for soft feasible xi at any tau. G329 bounds the integrated base energy by delta. Therefore
$$
2s\left|\int q\Phi\,d(\xi-\xi_h)\right|\le\delta+s²J,\quad
\left|\int q\,d(\xi-\xi_h)\right|\le\delta+\inf_{0<s\le1}(\delta/(2s)+sJ/2).
$$
The second inequality uses integral (1-Phi) dxi<=delta. For delta<=J the infimum is sqrt(delta J), otherwise it is (delta+J)/2; zero cases by a limit. Thus small excess implies quantitative weak closeness to the unique hard optimum, uniformly in tau, without choosing a layout. The H² multiplier norm and normalization of q are on the physical overlap, not on the space of normal point observations alone. The rate applies to tests, not total variation convergence of atomic layouts to a diffuse optimum.

## 35. Exposure regularity and exact distributional recovery (G339–G340; stages 558–560)

Use the physical scalar-decoupling conditions of G337. Let nu be a common attained hard dual from G329 supported on the weak unit ball; in this section all formulas for its fields are asserted nu-a.e. Work on a compact interior transverse neighborhood of P. Uniform H² bounds for g and bounded total variation of the RHS of G337 imply
$$
\|g\|_{W^{3,p}(D')}\le C_p,\quad 1<p<2,\qquad
\|g\|_{C^{1,\beta}(D')}\le C_\beta,\quad 0<\beta<1
$$
on every smaller compact interior substrip D'. To justify: write Delta²g=mu where mu=(lambda_u-g xi_h)/D_r-b g_xx dA is a finite signed measure locally, uniformly bounded by the contact mass estimate, the normal mass and H² norm. Localize the RHS with a smooth cutoff equal to one on a larger interior patch. The two-dimensional biharmonic fundamental solution is |x|² log|x|/(8 pi) for ordinary Lebesgue measure. Its derivatives through order three are locally L^p for p<2 (third derivatives O(1/|x|)); convolution of a finite measure with these truncated kernels has bounded W^{3,p} norm on a fixed patch by Minkowski. The difference between g and this potential is biharmonic on the larger patch; standard interior derivative estimates bound it on the smaller patch by its local L² norm, itself uniformly bounded. Use finitely many charts for the period and compact transverse region. The stated C^{1,beta} follows by taking p sufficiently close to 2 and Sobolev embedding. Second derivatives are also uniformly in every finite L^q by W^{1,p} embedding with p approaching 2. This proves only interior estimates, sufficient because clearance is fixed; no claim at the physical overlap boundary. Background fundamental solution and biharmonic regularity: https://doi.org/10.1007/s10231-021-01178-3 . The following exposure identities are derived directly.

Define full exposure on the overlap by Phi(x,y)=integral g_u(x,y)^2 dnu(u). The hard dual guarantees Phi<=1 on P and Phi=1 xi_h-a.e. Derivative identity (test using smooth compactly supported functions):
$$
\begin{aligned}
\Delta²(g²)&=2g\Delta²g+8\nabla g\cdot\nabla\Delta g+2(\Delta g)^2+4|\nabla²g|_F²,\\
\Delta²\Phi&=\mathcal F\,dA-\frac{2}{D_r}\Phi\,\xi_h,\\
\mathcal F(x,y)&=\int[8\nabla g\cdot\nabla\Delta g+2(\Delta g)^2+4|\nabla²g|_F²-2b g g_{xx}]\,d\nu.
\end{aligned}
$$
The first equation is understood in distributions with g Delta²g a well-defined product of a continuous function and a finite measure. Verify it by mollifying g locally (periodic mollification in x), applying the smooth product rule, then using W^{3,p}, C^1 convergence on smaller patches, strong L^{2p} convergence of second derivatives, and weak measure convergence of Delta²g convolved with the mollifier; g times the convolved measure converges distributionally by uniform convergence and uniformly bounded measure mass. The contact contribution cancels exactly since g lambda_u=0. All residual terms are uniformly L^p on compact interior sets for each 1<p<2. Weakly measurable derivative integrands can be realized by smooth local convolutions and strong local L^p limits; integrate using the uniform estimates and finite dual mass. No measurable selection of lambda_u is required: its term has already vanished field by field.

Since Phi xi_h=xi_h on all of P (and xi_h=0 outside),
$$
\boxed{\xi_h=\frac{D_r}{2}\big(\mathcal F\,dA-\Delta²\Phi\big)\quad\text{on the open overlap}.}\tag{G339}
$$
Here Delta²Phi denotes the distribution represented by a measure with the dA convention, not necessarily an ordinary function. This is an inverse mechanical identity for the optimal measure from a hard dual exposure; it does not calculate the hard dual fields without solving the original constrained problem. It is valid for any common hard dual and any hard optimum and independently yields uniqueness under G337. G338 is more general because it needs neither this PDE nor regularity.

Now periodic translation symmetry gives the unique xi_h=dx/L d eta(y). The hard dual need not itself be translation invariant; average its exposure in x, defining
$$
\phi(y)=\int_{\mathcal H_t}\frac1L\int_0^L g_u(x,y)^2 dx\,d\nu(u).
$$
Thus phi<=1 on the permitted interval I=[epsilon,o-epsilon], and phi=1 eta-a.e. (hence on S=supp eta by continuity). Let F(y)=L^-1 integral mathcal F(x,y) dx. Periodicity cancels the x derivative terms in the average of Delta²Phi, giving
$$
\boxed{\phi^{(4)}=F(y)\,dy-\frac{2}{D_r}\eta,\qquad
\eta=\frac{D_r}{2}(F\,dy-D\phi''').}\tag{G340a}
$$
An equivalent expression, useful for computing transverse forces, is
$$
\boxed{
F(y)=\int_{\mathcal H_t}\frac1L\int_0^L
[8g_y g_{yyy}+6g_{yy}²-4g_{xx}g_{yy}-2g_{xx}²+2b g_x²]\,dx\,d\nu(u).
}\tag{G340b}
$$
Derive by taking four y derivatives of g², substituting G337 for g_yyyy, and integrating the g g_xxyy, g g_xxxx, g g_xx terms by parts in x. Apply the same mollification proof as above; both expressions agree as L^p functions. In particular F is in L^p on a neighborhood of I for every 1<p<2. A distribution whose fourth derivative is a finite measure on an interval has a representative phi in C², phi'' locally Lipschitz and f=phi''' in BV_loc: integrate the measure once to a BV primitive, then integrate three more times, differing only by a polynomial of degree at most three. The third derivative has one-sided traces and a finite variation measure across the entire closed permitted interval because it lies in the interior overlap. This regularity follows from the mechanical equation even for arbitrary singular contact pressures and arbitrary optimal eta; it is not imposed on eta.

## 36. Intrinsic row/area decomposition: exclusion of singular continuous transverse mass (G341; stages 561–562)

Let S=supp eta subset I, compact. At an interior point y of I in S, phi(y)=1 and phi<=1 locally imply phi'(y)=0, phi''(y)<=0. At every interior accumulation point of S, phi''(y)=0 (use phi'(y_j)=0 along distinct support points and differentiability of phi'). At a point y which is accumulated by S on BOTH sides, one-sided traces f(y+), f(y-) of f=phi''' vanish. Indeed phi'(y+h)=phi'(y)+h phi''(y)+integral_0^h (h-t) f(y+t)dt, with the oriented integral also for h<0. Since phi'=phi''=0 at y, the expansion is phi'(y+h)=f(y+)h²/2+o(h²) for h>0, and analogously f(y-) on the left. Sequences of interior support points with phi'=0 approaching from both sides give the assertion.

All points of S except the bilateral accumulation set are countable: each with a missing one-sided neighborhood is an endpoint of a complementary interval or an isolated point (complement open with countably many components); include the two permitted endpoints. Thus every non-atomic part of eta is concentrated on the bilateral accumulation set, where f is continuous in the precise BV representative and equals zero. Use the standard BV locality property: the diffuse part of Df gives zero total variation to any level set of the precise representative f (Ambrosio, Fusco and Pallara, Functions of Bounded Variation and Free Discontinuity Problems, Proposition 3.92; equivalent consequence of the BV coarea/chain rule). At these points f has no jump, so the whole Df vanishes there as a restricted measure. This property does not say that the derivative vanishes on an arbitrary set where the function is only Lebesgue-a.e. zero. Applying it to (G340a) proves that the non-atomic part of eta is absolutely continuous, with its density determined almost everywhere by the residual F on S. In detail, on the bilateral accumulation set Df=0, and the omitted set is countable and has zero Lebesgue mass; outside S eta=0. At a point y the atom of Df is f(y+)-f(y-), because F dy has none. Therefore
$$
\boxed{
\eta=\rho(y)dy+\sum_j k_j\delta_{y_j},\qquad
\rho(y)=\frac{D_r}{2}F(y)\mathbf1_S(y)\quad\text{a.e.},\qquad
k_j=\frac{D_r}{2}\big(f(y_j-)-f(y_j+)\big)>0 .
}\tag{G341}
$$
Here rho>=0 belongs to L^p(I) for every 1<p<2, the distinct y_j are at most countable, and sum k_j+integral rho=K_h. Every atom is an isolated support point or an endpoint of a complementary interval, or a permitted endpoint; it cannot be a bilateral accumulation point of S. Traces at permitted endpoints use the physical interior neighborhood, so the formula applies there too. There is NO singular continuous transverse measure. No initial assumption of a density, finite rows, or regularity of contact pressure was used. The standard BV locality fact can also be checked by the chain rule for clipped scalar functions and coarea; it is not a new result of this research.

For the full optimum this yields a decomposition into longitudinal rows and a true area density:
$$
\boxed{d\xi_h=\frac{dx}{L}\rho(y)dy+\sum_j k_j\frac{dx}{L}\delta_{y_j}(dy).}
$$
The row weights are per-length stiffness masses in the present convention. Any portion of S with positive length where F>0 a.e. contributes area mass; if S has zero length the measure is purely atomic transversely. An absolutely continuous component need not have an interval as its support, and purely atomic need not mean finitely many rows. These distinctions are important: G341 excludes a Cantor *measure* component, not all possible complicated support sets or countably accumulating rows.

A finite-row sufficient criterion is that all interior support points have strictly negative phi'' and that neither permitted endpoint is an accumulation point of S. Compactness and the preceding accumulation test then imply finiteness. More quantitatively if phi''<=-kappa<0 at every interior support point and L_2 is a Lipschitz constant for phi'' on I, any two interior support points are separated by at least kappa/L_2 (if L_2=0 at most one). Otherwise phi''<0 between them, contradicting phi'=0 at both. Thus at most 1+floor(|I| L_2/kappa) interior rows plus two endpoints; an infinite sequence cannot escape to a permitted endpoint under this uniform separation. This is a diagnostic, not an assertion that the reference satisfies strict curvature for all parameters.

## 37. Consequences for count rates and generalization (G342; stages 563–564)

For G337/G341, if the computed residual gives integral rho>0, then there exists a bounded nonzero area-density submeasure of xi_h (truncate rho at a finite level). Apply G331b with d=2:
$$
\boxed{K_{N,\mathrm{overlap}}^\star(\tau)-K_h\ge c N^{-2}\quad\text{if }\int_I\rho>0.}\tag{G342a}
$$
If rho=0 and K_h>0, the universal full-overlap lower c N^-3 of G331c still holds; a pure row optimum alone does not establish a matching upper rate. In particular the hard shear space uses observations throughout P, not just the normal-support rows. Even a finite normal row measure may require off-row shear reserve ports for recovery (G333–G335); G328 is not a proof of a matching unrestricted-overlap upper bound. If the hard membrane residual R_m of G332 is nonzero, add a reduced positive c tau^-1 to these lower bounds in the strict joint regime. The actual choice between positive area mass and pure rows for given physical parameters requires solving or certifying the hard fields and F on S. No sharp coefficient, numerical location, finite row count, or sharp shear exponent is claimed from this classification.

The proof of G338 is geometry independent once the multiplier variation is available. For a general multi-component dictionary, a sufficient abstract condition is: for every q from a uniformly dense test class on the PORT dictionary (which may include connector-type labels, not merely coordinates), there exists a two-sided hard-compatible variation scaling each normal observation by q(p). Then the same uniqueness proof applies verbatim. A common spatial multiplier that cannot distinguish multiple connector types proves equality only of the corresponding projected measures, not of each type-specific measure. Graph cycles, component rotations and mixed normal directions may obstruct the full property. The scalar structure G337–G341 is proved for the stated parallel-plate decoupling class; extending it to unequal incompatible eccentricities or general folded networks would require an appropriate coupled exposure equation and a measure-locality analysis. No assumption about a particular optimal mode, equal weights, chosen row geometry, finite harmonic expansion or fixed contact active set was introduced. All results use the simple linear shear law. No FE, full numerical execution, experiments, fitted data or independent proof review were performed. The journal manuscript remains unchanged.

## 38. Finite-shear continuous optimal measure: normal identification (G343; stages 565–567)

Use G1 and G329's compactness assumptions on the full energy space V, fixed target Q=B-sigma_*G, compact port dictionary P, bounded norm-continuous point normal openings g_p and bounded averaged shear observations T_p including fixed directional ratios. Fix finite tau>=0 for which there is a finite strictly coercive reference on the original homogeneous cone H (for tau>=tau0 the reference of G329 works). Minimize normal stiffness mass over ALL finite positive measures, without a count constraint:
$$
K_\infty(\tau)=\min_{\xi\ge0}\{\xi(P): L_{\xi,\tau}=Q+\int(g_p^*g_p+\tau T_p^*T_p)d\xi\ge0\text{ on }H\}.
$$
The minimum exists by bounded-mass weak measure compactness. The G329 dual proof applied to the combined observation on H gives an attained positive finite measure nu_tau on the weak unit ball, with
$$
\Phi_n(p)=\int g_p(u)^2d\nu_\tau,\qquad
\Phi_t(p)=\int\|T_pu\|^2d\nu_\tau,\qquad
\Psi=\Phi_n+\tau\Phi_t\le1,\qquad -\int Q[u]d\nu_\tau=K_\infty(\tau).
$$
The two exposure functions are continuous, by the common energy bound and norm continuity. Any two optima xi_1,xi_2 share this certificate, so L_i[u]=0 nu_tau-a.e. and Psi=1 xi_i-a.e. The same exact excess identity as G329 holds with Psi in place of Phi and K_infty(tau) in place of K_h, for every feasible xi of mass K.

Assume that for every real q in a uniformly dense linear class of continuous port tests, and every relevant critical u, a two-sided feasible variation V_q u exists with g_p(V_q u)=q(p)g_p(u) and T_p V_q u=0 at EVERY port. Here u need not be hard-compatible. For two parallel plates the G330 local product variation has these properties even for soft fields: gap scales by (1+s q), whereas the existing slip remains unchanged (its increment vanishes before averaging). The cutoff is supported inside the physical overlap and the kinematic variations must be admissible. No equal thickness, equal eccentricity or periodicity is needed.

Differentiate each nonnegative L_i[u+s V_q u] at zero. Subtract; shear cross work is zero, giving integral q g_p(u)^2 d(xi_1-xi_2)=0. Integrate over nu_tau and use density:
$$
\boxed{\Phi_n\,\xi_1=\Phi_n\,\xi_2.}\tag{G343}
$$
The measures coincide on {Phi_n>0}: restrict to {Phi_n>=1/j} and divide by the bounded positive weight, then take the increasing union. Any difference is supported on the closed pure-shear saturated set {Phi_n=0,Psi=1}. If that set is empty, or consists of a single port (total mass is fixed), the continuous optimum is unique. This is sufficient, not necessary: there can be further shear identification on that set. It is not a uniqueness claim for the nonconvex N-atom optimization. At tau=0 the set is empty automatically. At zero optimum mass the positive zero measure is unique.

Quantitative version: for any feasible xi, delta=K-K_infty(tau), use the product bound of G330 and ||q||_infty<=1. Integrated quadratic work of V_q u is bounded above by J=C_0||q||_H²²+K||q||_infty², since Phi_n<=1 and shear increment is zero; take C_0 positive and large enough. Subtract critical stationarity at xi_* and test both signs with 0<s<=1. The excess identity bounds the integrated base work by delta. Therefore
$$
\left|\int q\Phi_n\,d(\xi-\xi_*)\right|
\le\inf_{0<s\le1}(\delta/(2s)+sJ/2)
=\begin{cases}\sqrt{\delta J},&\delta\le J,\\(\delta+J)/2,&\delta>J,\end{cases}
$$
with the zero cases by a limit. This is a weighted weak identification estimate, not total variation convergence. The constants may depend on the fixed tau and its certificate; no uniform soft-to-hard rate is inferred.

## 39. Exact local network compatibility for portwise multipliers (G344; stages 568–570)

This is a generalization of G330/G338/G343 for co-oriented parallel components, not a replacement of the separate folded-section mechanics. On a common open physical patch U in which all the participating components have admissible compactly supported variations, let n plates have m oriented interfaces. Include ALL local normal contact constraints that would be affected, even if an edge is not purchased; a non-purchasable edge may have q_e=0. The constant incidence matrix A is n by m, columns having +1 and -1 at the two endpoints. Let E be the constant n by m matrix of signed eccentricity coefficients in the convention
$$
g=A^T w,\qquad s^{(j)}=A^T v^{(j)}-E^T\partial_j w,\quad j=1,2 .
$$
The physical shear observation is any of the specified bounded averages of these slips; preserving the pointwise slip increments preserves all such observations. Local gap constraints are homogeneous with the oriented g_e>=0 where contact applies. All plate transverse variables are expressed in the same normal direction; this model does not cover arbitrary rotated normals without deriving new kinematics. Keep H² bending and H¹ membrane fields. Let
$$
P_c=I-A^T(AA^T)^\dagger A,\quad
W_c=\ker(P_c E^T),\quad
\mathcal G=A^T W_c\subset\mathbb R^m .
$$
P_c projects orthogonally onto the cycle space ker A, and (A^T)^dagger is the Moore–Penrose inverse. Define L:W_c->G by Lw=A^Tw, using Euclidean norms on these fixed finite-dimensional subspaces.

For a prescribed compactly supported increment d(x) in H²(U;R^m), there exist compactly supported full-field changes delta w,delta v with delta g=d and delta s=0 pointwise if and only if d(x) belongs to G almost everywhere. For necessity, delta s=0 gives P_c E^T partial_j delta w=0 for both j, so P_c E^T delta w is constant on each connected patch; compact support makes it zero (each component used has a nonempty outside region). Thus delta w lies in W_c and d=A^T delta w. For sufficiency, use the constant minimum Euclidean norm right inverse of L on G:
$$
\boxed{\delta w=L^\dagger d,\qquad
\delta v^{(j)}=(A^T)^\dagger E^T\partial_j\delta w.}\tag{G344a}
$$
Because delta w is in W_c, each E^T partial_j delta w belongs to ran A^T. Therefore the slip cancellation is exact. All fields have the required H²/H¹ regularity and compact support. This is the exact criterion for the specified stronger POINTWISE local cancellation, not necessity for mere cancellation of averaged observations (the latter may allow more variations). Essential end constraints or additional contact outside the common patch must still be checked; compact support is used to avoid them.

For a forest, rank A=m, P_c=0 and G=R^m. Thus arbitrary edgewise multipliers q_e in smooth compactly supported test classes are allowed: take d_e=q_e g_e. The new gaps are (1+s q_e)g_e, feasible for sufficiently small positive and negative s. H² is an algebra in two dimensions, so the local variations have the product norm bounds used in G330. If the allowed port sets are compact interior to such a common patch (or covered by finitely many compatible local patches with independent smooth test cutoffs), these tests are dense for every labelled edge dictionary. Consequently G338 gives uniqueness of the hard normal measure on each labelled interface of this forest, with arbitrary moduli, eccentricities, normal and shear ratios and finite footprints as above. G343 gives weighted identification for finite tau on each interface. No equality of the actual displacements of the plates is assumed.

For cyclic graphs an individual edge e can be tested independently whenever its coordinate vector e_e belongs to G; use d=q_e g_e e_e. Hence the hard optimal measures coincide on each such edge, even if other edges cannot be identified by this method; the soft analogue identifies Phi_n,e xi_e. If e_e is in G then e_e must be in ran A^T, which holds exactly for bridge edges (an edge in a cycle has a cycle vector with nonzero e component; a bridge has zero component in every circulation, by the cut balance). Eccentricity compatibility may exclude some bridges from G; forest edges are all included. More generally any prescribed multiplier vector q with diag(g(x))q(x) in G for each relevant field admits (G344a). Thus cycles create explicit kinematic restrictions, rather than just a loss in an abstract estimate. This theorem does not assert that uniqueness is impossible on cyclic edges; alternative averaged-slip or coupled variations may identify them.

## 40. Exact support diagnostics from the transverse exposure equation (G345; stages 571–573)

Use G337–G341's scalar-decoupling periodic physical class, equal plates and equal eccentricity or the stated proportional unequal-plate conditions, with contact and all interior overlap positions allowed. Write I=[a,b] for the fixed positive-clearance transverse interval, phi<=1, eta supported in S subset {phi=1}, phi in C², phi''' in BV, and
$$
D^4\phi=F(y)dy-\frac{2}{D_r}\eta,\quad F\in L^p(I),\ 1<p<2 .
$$
Use the distributional derivative notation D^4, not the plate modulus. On an interval [l,r] subset I whose endpoints are saturated and have phi'(l)=phi'(r)=0 (automatic for interior saturation), the function h=phi-1 satisfies clamped endpoint values h=h'=0. Testing the measure equation on the open interval by h gives the exact identity
$$
\boxed{\int_l^r|\phi''|²dy=\int_l^r F(y)(\phi(y)-1)dy.}\tag{G345a}
$$
Justification: h is H²_0(l,r); approximate by smooth compactly supported functions in H², hence uniformly, so integration against the finite derivative measure converges. The normal measure term is zero since h eta=0. Endpoint atoms give no work. This is a scalar exposure test, not a physical clamped boundary assumption on either plate.

If F>=0 a.e. on [l,r], then the RHS is nonpositive. It follows that phi''=0 there, and the clamped conditions give phi identically 1. The exposure equation then gives eta=(D_r/2)F dy on the OPEN interval. In particular if F is positive on a set of positive length between two such saturated points, positive area mass is forced, and no row atom is inside that interval. The same conclusion excludes a gap with phi<1 anywhere between the endpoints. Conversely an unsaturated interval between two stationary saturated points requires integral F(1-phi)<0, so F must be negative on a subset of positive length. This is a necessary sign test for separated saturation components; it is not a claim that any sign-changing F produces two rows.

A complementary finite-row criterion: if F<0 a.e. throughout an interval J subset I, then D²(phi'')=F dy-(2/D_r)eta is a strictly negative measure on every nonempty open subinterval of J. Hence the continuous phi'' is strictly concave there. It cannot have three distinct zeros (strict concavity makes the middle value strictly above the secant). If there are r interior saturation points in J and e saturated endpoints of J (e<=2), the derivative phi' has at least r+(r+e-1) distinct zeros by Rolle between consecutive saturated points and stationarity at interiors. A second Rolle gives at least 2r+e-2 distinct zeros of phi'' when this number is positive. Therefore
$$
\boxed{2r+e\le4.}\tag{G345b}
$$
If infinitely many interior points existed, select any three to contradict the same bound. The endpoint count applies to closed J, with phi'' continuous up to endpoints; all Rolle zeros lie in its interior. In particular on the full I with F<0 a.e., the hard measure is purely row-atomic, with at most two interior rows and at most three rows total (three requires both endpoints and one interior). The area density formula of G341 also directly gives rho=0. With F only nonpositive one cannot assert strict concavity or this counting bound. Neither sign of F is automatic from compression, positivity of shear stiffness or elastic moduli; F includes competing terms in G340b.

These are complementary, analytical sufficient diagnostics from the actual equilibrium residual. For a known exposure one can also compute the exact area mass by global balance:
$$
\boxed{K_{\rm area}=\frac{D_r}{2}\int_S F(y)dy
=K_h-\frac{D_r}{2}\sum_{y\in I}(\phi'''(y-)-\phi'''(y+)).}\tag{G345c}
$$
The sum is over positive-mass atoms (equivalently all nonzero jumps on I), convergent by BV and G341. At allowed endpoints use traces from the physical interior neighborhood. This is a necessary and sufficient area/non-area diagnostic given the hard certificate, not an elementary formula for that certificate from geometric parameters alone.

## 41. General exact onset derivative and limiting normal design (G346; stages 574–576)

Return to the full-field hard problem of G305/G329, arbitrary geometry and hard space H_t independent of the load parameter s, prescribed G>=0 compact, and normal observations independent of s. Define the hard-shear-only onset load
$$
s_0=\inf_{u\in H_t,G[u]=1}B[u],
$$
assumed finite and nonnegative, with a nonempty normalization set. Here s denotes the stress/load parameter, not slip. Assume a finite strict reference at some s_1>s_0 on H_t (the full strict reference of G329 at s_1 suffices). Its normal measure xi_ref has mass K_ref and hard margin c_ref>0 in the chosen energy norm. All hypotheses of G329 for the hard problem hold uniformly for s in [s_0,s_1]. Write Q_0=B-s_0G>=0 on H_t and K_h(s) for the hard normal optimum at s. Then K_h(s_0)=0, K_h(s_0+d)>0 for d>0 by the definition of s_0, and
$$
0<K_h(s_0+d)\le \frac{d}{s_1-s_0}K_{\rm ref}\quad(0<d\le s_1-s_0)
$$
by interpolating Q_0 and the strict reference form at s_1. Define the entire hard-free zero set C_0={u in H_t: Q_0[u]=0}, retaining any mechanically admissible neutral modes. Define the onset dual constant
$$
J_0=\sup_{\nu\ge0,\ \operatorname{supp}\nu\subset C_0\cap\{\|u\|\le1\},\
\int g_p(u)^2d\nu\le1\ \forall p}
\int G[u]d\nu .
$$
Use finite positive Radon measures on the weak unit ball; by homogeneous rescaling this is also a supremum over arbitrary finite lists/energy-normalized dual fields when restricted to finite lists for the lower bound. We do not require finite-list attainment. The strict reference on C_0 gives c_ref||u||²+(s_1-s_0)G[u]<=S_n,ref[u], hence J_0<=K_ref/(s_1-s_0). For each d choose the attained G329 dual nu_d with total mass <=K_ref/c_ref, obtainable by using norm-one atoms in the approximating finite lists before taking their weak measure limit. Then
$$
K_h(s_0+d)=d\int G[u]d\nu_d-\int Q_0[u]d\nu_d .
$$
Every feasible onset dual nu gives K_h(s_0+d)>=d integral G dnu by weak duality. Conversely, along any d->0 sequence extract a weak measure limit of nu_d in the weak compact metrizable unit ball of H_t. Norm-continuous bounded observations preserve all constraints; G is weakly continuous on the ball. The identity above and K_h>=0 imply integral Q_0 dnu_d<=d integral G dnu_d->0. Weak lower semicontinuity of Q_0 (compact G, B>=0), and Q_0>=0 on H_t, show the limit nu_0 is concentrated on C_0. Thus limsup K_h/d<=integral G dnu_0<=J_0; the opposite inequality was already shown. In particular the onset dual maximum is attained by such a limit and every cluster limit of these bounded-mass optimal duals is onset optimal. Consequently
$$
\boxed{K_h(s_0+d)=d J_0+o(d),\qquad d\downarrow0.}\tag{G346a}
$$
This is an exact right derivative, independent of modal simplicity or unchanged contact. Its value is an optimization over hard-free critical fields, not an elementary number for arbitrary geometry. A nonzero G-critical field exists under the finite-kernel gap and strict reference, or the result is still valid as a slope formula without separately asserting positivity of J_0.

Moreover set zeta_d=xi_h(s_0+d)/d. Its mass is bounded by K_ref/(s_1-s_0), and every weak measure cluster point zeta_0 satisfies
$$
\int g_p(u)^2d\zeta_0(p)\ge G[u]\quad(u\in C_0),
\qquad \zeta_0(P)=J_0 .
$$
This follows by applying hard feasibility to each fixed u in C_0 before dividing by d. Every positive measure zeta satisfying these onset inequalities has mass at least J_0 by weak duality with every onset dual. Hence zeta_0 is an optimizer of the exact onset primal:
$$
\boxed{J_0=\min_{\zeta\ge0}\{\zeta(P):\int g_p(u)^2d\zeta\ge G[u]\ \forall u\in C_0\}.}\tag{G346b}
$$
This proves the onset primal-dual equality and attainment directly by the parametric limit, including the unilateral cone. If its minimizer is unique the entire normalized hard design converges to it; uniqueness of xi_h at positive d does NOT by itself imply uniqueness of the onset minimizer. No assertion about a fixed finite number of screws is made at this step.

## 42. Near-onset finite-row theorem from free-hard exposures (G347–G348; stages 577–580)

Use the scalar-decoupling periodic class G337–G341 with the assumptions of G346 (strict reference at a fixed higher target), and let phi_d be the transverse exposure of one bounded-mass optimal hard dual nu_d at s_0+d. The normal mass is O(d) by G346. The uniform energy bound on the weak unit ball, the opening lift of G337 and the contact extension give a uniform bound on reaction measure mass for all its critical fields as d decreases. The coefficients of Q_s are uniformly bounded in this interval. The G339 interior potential estimate therefore gives uniform W^{3,p} gap bounds on a fixed neighborhood of the entire allowed interval I, and G340 gives
$$
\|F_d\|_{L^p(I')}\le C_p,\qquad
|D^4\phi_d|(I')\le C
$$
on a slightly larger compact interior interval I', for each fixed 1<p<2. Together with a uniform sup bound on phi_d there, this implies a uniform Lipschitz bound on phi_d'' on I: integrate the finite measure four times to obtain a uniformly bounded C² primitive with Lipschitz second derivative on I', up to a cubic polynomial. The polynomial coefficients are bounded by the sup bound on the difference on a fixed positive-length interval (finite-dimensional norm equivalence). Thus phi_d are precompact in C²(I). Any subsequence of duals weakly converging to an onset optimizer nu_0 has
$$
\boxed{\phi_d\longrightarrow\phi_0\text{ in }C²(I),\qquad
\phi_0(y)=\int\frac1L\int_0^L g_u(x,y)^2 dx\,d\nu_0(u).}\tag{G347}
$$
To identify the limit, the g observation is finite-rank and weakly continuous on the unit ball, uniformly equicontinuous in position by operator norm continuity; finite nets in the compact allowed dictionary therefore give uniform convergence of the unaveraged exposure, hence of its x average. C² precompactness then gives the asserted stronger convergence along the dual-convergent subsequence. No Fourier truncation, smooth contact pressure or simple eigenvalue is assumed. The same conclusion for a fixed onset certificate can only be used if it is the actual subsequential limit or all possible limiting exposures have the stated property.

**G348 (structural onset test).** Suppose every possible bounded-mass optimal onset exposure limit has at most M saturated transverse points (where phi_0=1), each of which satisfies one of the following nondegeneracy tests:
- interior point: phi_0''<0;
- left endpoint: phi_0'<0, or phi_0'=0 and phi_0''<0;
- right endpoint: phi_0'>0, or phi_0'=0 and phi_0''<0.

A sufficient way to verify the hypothesis is that all onset dual optimizers in the bounded-mass class have these properties, or that their transverse exposure is unique and passes the test. Then for all sufficiently small positive d the unique full-overlap hard normal design is supported on at most M longitudinal rows; in particular it has no area component. Proof: if not, choose a contradicting sequence d->0, extract an onset dual limit by G346 and C² convergence by G347. Choose disjoint small neighborhoods of its finite saturated set. By continuity and compactness the complement has a strict exposure gap, so phi_d<1 there for large indices. Near an interior maximum or endpoint with zero slope and negative curvature, phi_d''<0 uniformly on that neighborhood. A strictly concave function bounded above by 1 cannot have two points of equality (its value between them would exceed 1). Near an endpoint with nonzero slope the derivative retains its strict sign, so only the endpoint can saturate. Each neighborhood can therefore support at most one row. Since eta_d is supported in the saturated set, the contradicting sequence is impossible. The argument also shows any surviving row near a nondegenerate maximum converges to that maximum along the sequence; no positive mass at every candidate is asserted. For a unique limiting exposure with finite saturated set, the normalized onset primal zeta_0 of G346 is supported on those candidate rows: pair its feasibility with the onset dual, integrate to get equality and saturation, or use support localization. In the periodic model, average in x to write its row weights; translation invariance of the positive-d unique measures already gives this structure for cluster limits.

With a specified limiting exposure having candidates y_1,...,y_M, the normalized leading row weights solve exactly
$$
\min_{a_j\ge0}\sum_j a_j,\qquad
\sum_j a_j\,\frac1L\int_0^L g_u(x,y_j)^2dx\ge G[u]\quad(u\in C_0),
$$
and the minimum is J_0. This is a finite set of unknown weights but still potentially infinitely many field inequalities. In the bilateral case with a finite-dimensional hard-free kernel, choose a basis and it becomes one finite positive-semidefinite matrix inequality; for unilateral contact do not replace its cone by the linear span. If that row-weight problem has a unique solution and the limiting exposure is unique, the leading normalized row masses converge to those weights (zero weights may disappear). A nonzero endpoint slope forces the corresponding candidate row to stay at the allowed endpoint if it is used, never at the physical free edge. This is a way to decide row structure from the hard-free onset problem rather than from a prescribed finite-load arrangement. It does not prove that actual onset exposures for every reference geometry satisfy the curvature/sign test, nor does it determine the transition load at which area mass first appears.

## 43. Scope and remaining work (stage 581)

G343 extends identification to finite shear for continuous design, conditional on normal coverage for full uniqueness. G344 supplies an exact pointwise local shear-compatibility criterion for co-oriented parallel networks, with independent portwise multipliers and hard uniqueness for forests, and explicit restrictions on cyclic edges. It does not apply directly to folded-section kinematics. G345 gives residual-sign support diagnostics (including a finite-row bound for a strictly negative residual); G346 proves the exact hard onset price derivative and onset design optimization for arbitrary geometry; G347–G348 turn nondegenerate limiting exposures into a rigorous finite-row theorem near onset in the physical scalar-decoupling class. The latter does not assume the finite-load design is a row design. Actual onset exposures, sign/curvature verification for specified benchmark parameters, positive area regime at finite load, the sharp joint shear/count exponent and full-overlap upper count recovery remain open. The general theory still uses a fixed prestress, homogeneous contact and bounded finite-footprint linear shear, not design-dependent prestress or frictional nonlinear slip. These are analytical identities, certificates and conditional structure theorems, not a universal elementary evaluation of arbitrary optimal geometry. No FE, full numerical run, fitted data, experimental or independent proof validation; journal manuscript unchanged.

## 44. Exact finite-increment law for the full continuous design (G349; stages 582–583)

Retain G1/G329/G343: separable full energy Hilbert space V, weakly closed homogeneous cone H (convex for the earlier contact/variation results), bounded nonnegative elastic B with finite-dimensional kernel and a gap, compact nonnegative G, prescribed prestress, compact port dictionary P, norm-continuous bounded finite-rank normal g_p and shear T_p observations. Point normal opening is allowed by H² embedding; membrane and slope observations retain the actual finite footprint. No prescribed mode, plate equality, periodicity, membrane elimination or fixed active contact set is required in this section. Use the original squared-energy convention without a half and normal stiffness mass as cost. At finite parameters x=(s,tau), tau>=0, define
$$
L_x(\xi)[u]=B[u]-sG[u]+\int_P(g_p(u)^2+\tau\|T_pu\|^2)d\xi(p),\qquad
K(x)=\min_{\xi\ge0}\{\xi(P):L_x(\xi)\ge0\text{ on }H\}.
$$
K is the CONTINUOUS design price K_infty, not the nonconvex N-atom optimum. Hard versions below replace H by H_t and omit shear work; the hard space is independent of load. Allow several independent nonnegative shear multipliers by replacing tau T* T by the corresponding sum of port forms. A common finite strict reference at the point of interest implies one in a relative neighborhood of admissible parameters, by boundedness of all coefficient forms. We work only in the strict attainable regime. At each such parameter there is a primal optimum by compactness and a dual optimum by G329/G343.

Write U for the weak unit ball of H, or of H_t for hard design. A dual nu is a finite nonnegative Radon measure on U with combined exposure <=1 on P. Define
$$
J_G(\nu)=\int_U G[u]d\nu,\qquad
J_t(\xi,\nu)=\int_P\int_U\|T_pu\|²d\nu(u)d\xi(p).
$$
For multiple shear parameters define J_t,j separately. The Lagrangian is
$$
\mathscr L_x(\xi,\nu)=\xi(P)-\int_U L_x(\xi)[u]d\nu(u).
$$
At any primal and dual optimum, its value is K(x), and the saddle inequalities hold against every finite positive trial measure on either side. Indeed primal feasibility gives mathscr L<=K for all nu at an optimal xi; dual feasibility gives mathscr L>=K for all xi at an optimal nu, by expansion and the dual objective. No saddle continuity of B in the weak field topology is needed.

For two parameters x_1,x_2 in the strict regime and arbitrary corresponding primal/dual optimal pairs (xi_i,nu_i), subtract the Lagrangians at fixed xi,nu:
$$
\mathscr L_{x_2}-\mathscr L_{x_1}=(s_2-s_1)J_G(\nu)-(\tau_2-\tau_1)J_t(\xi,\nu).
$$
Apply the saddle inequalities at the cross pairs (xi_2,nu_1) and (xi_1,nu_2). This proves the exact, finite-increment bounds
$$
\boxed{\Delta s J_G(\nu_1)-\Delta\tau J_t(\xi_2,\nu_1)
\le K(x_2)-K(x_1)
\le\Delta s J_G(\nu_2)-\Delta\tau J_t(\xi_1,\nu_2).}\tag{G349}
$$
There is no small-change assumption or eigenvalue simplicity. For several shear parameters sum their individual terms. For hard price use only the load terms on H_t. These are comparisons of global continuous optima; for prescribed layouts use their own fixed-support duals, not the unrestricted dual as a sharp fixed-layout derivative.

## 45. General saddle directional derivative and mechanical price sensitivities (G350–G351; stages 584–587)

Fix x in the strict regime, with common strict reference mass K_ref and margin c_ref>0 on a relative neighborhood. All primal optimizers have mass <=K_ref. For duals it is important to distinguish mass in the weak unit ball from the integral of squared field norm. The reference inequality bounds the latter by (K_ref-K)/c_ref. To obtain a bounded MASS representative, use the finite-list approximating duals of G2/G329 with each nonzero atom rescaled to norm one, then extract weak limits. This gives at least one optimal dual at each parameter with mass <=M=K_ref/c_ref (enlarge M by any fixed positive amount if desired). Do not claim the mass bound for arbitrary unnormalized dual representations. Define X(x) as the convex set of optimal primal measures and Y(x) as the optimal dual measures with mass <=M. Both sets are nonempty compact convex in weak measure topologies. For X use closed feasibility inequalities and bounded mass. For Y use weak continuity of finite-rank port observations and G, and upper semicontinuity of the dual objective (B weakly lower semicontinuous). The weak unit ball of the closed cone is compact metrizable. All mixed J_t are jointly continuous on these bounded measure sets: the kernel (p,u)->||T_pu||² is jointly continuous on P times U by finite rank at fixed p, norm continuity in p, and the uniform field norm bound. Approximate the continuous kernel uniformly by finite sums of product functions, or use compactness and equicontinuity.

G349 implies local Lipschitz continuity of K in the parameters by taking these uniformly bounded primal and dual optimizers. If x_j->x, any weak cluster limit of such optimizers is optimal at x: for primal feasibility pass each fixed field inequality, and for dual use closed feasibility and upper semicontinuity of objective, combined with K(x_j)->K(x) and weak duality. The same argument works on H_t for hard load variation.

For any admissible direction h=(a,b) (or vector b for several shear ratios), put
$$
D_h(\xi,\nu)=a J_G(\nu)-b J_t(\xi,\nu).
$$
Then the right directional derivative, including Hadamard directions h_j->h with x+epsilon_j h_j admissible, is
$$
\boxed{
K'(x;h)=\min_{\xi\in X(x)}\max_{\nu\in Y(x)}D_h(\xi,\nu)
=\max_{\nu\in Y(x)}\min_{\xi\in X(x)}D_h(\xi,\nu).
}\tag{G350}
$$
Proof: select bounded optimal pairs at the perturbed parameters, and pass to cluster limits xi',nu' in X(x),Y(x). Divide G349 by epsilon_j. For every fixed base optimal nu the lower inequality gives liminf >=D_h(xi',nu), hence >=min_X max_Y D_h. More precisely select a subsequence realizing the liminf before extracting xi'. For every fixed base optimal xi the upper inequality gives limsup <=D_h(xi,nu'), hence <=max_Y min_X D_h, using a subsequence realizing the limsup. Compactness and continuity justify both limits. The middle quantities coincide by convex minimax for continuous affine functions on compact convex sets. This proves the directional limit and shows it is independent of the sufficiently large common mass bound chosen. The proof is a direct mechanical saddle-envelope argument, related to the standard general parametric envelope theorem (background: https://www.sciencedirect.com/science/article/abs/pii/S0022053121001265); no differentiability of optimal mode shapes, locations, active contact or eigenvalues is invoked.

In particular for fixed tau (or the hard problem), the price is convex and nondecreasing in s, since the dual feasible set is independent of s and the objective is affine with nonnegative slope J_G. Its left/right ordinary derivatives at an interior load are
$$
\boxed{\partial_s^-K=\min_{Y(x)}J_G,\qquad \partial_s^+K=\max_{Y(x)}J_G.}\tag{G351a}
$$
For hard design these hold with its hard dual set. At s>0 and K>0, every optimal dual has sJ_G=K+integral B dnu>=K, so both slopes are >=K/s>0. Hence the price is strictly increasing wherever positive. On any compact load interval within the strict positive-price regime its inverse, the optimal continuous critical-load frontier versus K, is well-defined there. Its one-sided derivatives are 1/partial_s^-K and 1/partial_s^+K on the respective sides (ordinary inverse difference quotients). This does not assert finite attainment at the global invisible ceiling.

For tau>0, the shear slopes are
$$
\boxed{\partial_\tau^+K=-\max_{X(x)}\min_{Y(x)}J_t,\qquad
\partial_\tau^-K=-\min_{X(x)}\max_{Y(x)}J_t.}\tag{G351b}
$$
Here the left ordinary derivative is minus the directional derivative in direction -1. The right derivative is nonpositive, as is the left. Complementarity gives for any optimal pair
$$
\int_P\Phi_n(p)d\xi+\tau J_t(\xi,\nu)=K .
$$
Consequently -K/tau<=both shear slopes<=0. The exact finite counterpart, independently of differentiability, follows from monotonicity and scaling any design at tau_2 down to tau_1 with its normal mass multiplied by tau_2/tau_1:
$$
\boxed{\frac{\tau_1}{\tau_2}K(s,\tau_1)\le K(s,\tau_2)\le K(s,\tau_1),\quad 0<\tau_1\le\tau_2.}\tag{G351c}
$$
For a unique primal xi, the two shear derivatives are minus the minimum and maximum respectively of the dual shear work (right uses minimum, left maximum). For unique primal and a unique dual work vector (J_G,J_t), the full directional derivative is linear, so the value is differentiable in the finite-dimensional interior parameter space by the Hadamard statement. In particular if all optimal pairs give the same J_t and J_G, this holds without uniqueness of either measure. Zero derivative is not equivalent to zero eccentricity or to irrelevance of shear for a finite change.

No general convexity in tau: take a one-dimensional abstract displacement u, H=R, B[u]=0, G[u]=u², s=1, two ports with (g²,T²) coefficients (2,1) and (1,2). Then K(tau)=1/max(2+tau,1+2tau) exactly, with strict references at all finite tau>=0. At tau=1 the left slope is -1/9 and right slope is -2/9, so K is not convex there. This is a finite-dimensional illustration of switching optimal supports, not a realization of the free-edge plate geometry. It checks the order of extrema in G351b. The fixed-load normal/shear law itself stays linear.

## 46. Hard-limit identification of soft optimal duals and designs (G352; stages 588–589)

Fix a strictly attainable target s and let tau->infinity. Keep the full dictionary of shear observations, including ports outside the normal support. Use G305's joint/continuous limit K(s,tau)->K_h(s) (also follows from G335). Assume a common strict finite reference for tau>=tau0. Choose soft optimal duals with uniformly bounded mass M by the normalization argument in G350, and let xi_tau be any soft continuous optimum. Their masses are bounded. For any weak measure limit nu_h of these duals on the weak unit ball of H,
$$
\int_U\|T_pu\|²d\nu_\tau(u)\le1/\tau\quad(p\in P)
$$
implies the limit integral is zero for each p. Use a countable dense set of ports (compact metric P), and continuity of the observations in p, to conclude nu_h is concentrated on H_t. The normal exposures remain <=1. By weak upper semicontinuity of the objective and price convergence, nu_h is an optimal hard dual. Every weak limit of xi_tau is a hard optimum: test soft feasibility on each hard-compatible u (all shear work exactly zero), pass weak limits, and use mass convergence. If G338 or G344 supplies hard uniqueness then the whole family converges weakly to xi_h, uniformly in the sense that every choice of optimal xi_tau has this limit. This proof applies regardless of full support of xi_h and does not use a compatible membrane lift.

Let Phi_n,tau(p)=integral g_p² dnu_tau. Bounded-mass weak convergence of the duals gives uniform convergence of normal exposures on P along convergent subsequences, by joint continuity and compactness. The hard optimal dual set with mass <=M is compact, and its image in C(P) is compact. Thus
$$
\boxed{\operatorname{dist}_{C(P)}(\Phi_{n,\tau},\{\Phi_h:\nu_h\text{ hard optimal},\ \nu_h(U)\le M\})\longrightarrow0.}\tag{G352a}
$$
The convergence is uniform over bounded-mass optimal soft certificates, by the preceding sequential compactness argument. On the support S_h of any fixed hard optimum, every hard optimal exposure equals one by complementarity and continuity. Equicontinuity of the compact exposure family implies a fixed neighborhood of S_h on which all these hard exposures exceed 3/4. For all large tau, every selected bounded-mass soft certificate therefore has Phi_n,tau>1/2 on that same neighborhood. In the uniqueness class G343 this excludes ambiguity of the soft measure in the neighborhood of the actual hard normal support. It does not exclude purely shear purchases far from the support.

Furthermore when the hard measure is unique,
$$
\boxed{\tau J_t(\xi_\tau,\nu_\tau)\longrightarrow0.}\tag{G352b}
$$
Indeed by soft complementary saturation it equals K(s,tau)-integral Phi_n,tau dxi_tau. On any joint cluster subsequence the latter integral tends to integral Phi_h dxi_h=K_h by uniform exposure convergence and weak primal convergence. In fact the argument also works without hard uniqueness, since any cluster hard primal and hard dual are complementary. It bounds the *fraction of dual work* from shear as stiffness increases; it does not show actual individual shear force tends to zero (force involves tau rather than sqrt(tau)).

## 47. Quantitative suppression of soft design nonuniqueness (G353; stage 590)

Now impose the two-sided shear-invisible multiplier property of G343, valid for the reference two parallel plates and the labelled forest class of G344 (with admissible compactly supported kinematics). Take one bounded-mass optimal soft dual at each tau and set P_shear,tau={p:Phi_n,tau(p)=0, Psi_tau(p)=1}. Every pair of soft continuous optima xi_1,xi_2 coincides off this set by G343. By G352a, for all sufficiently large tau there exists a hard optimal certificate with exposure Phi_h,tau satisfying ||Phi_n,tau-Phi_h,tau||_infty<=1/2. This hard certificate can depend on tau, but is shared by both soft optima. On P_shear,tau it has Phi_h,tau<=1/2. Apply the exact hard excess identity G329 to EACH soft optimum, with this hard certificate:
$$
\frac12\xi_i(P_{\rm shear,\tau})\le
\int_P(1-\Phi_{h,\tau})d\xi_i\le K(s,\tau)-K_h(s).
$$
Their difference is supported on P_shear,tau. In the convention ||mu||_TV=|mu|(P), we obtain
$$
\boxed{\|\xi_1-\xi_2\|_{\rm TV}\le4[K(s,\tau)-K_h(s)]\qquad(\tau\ \text{sufficiently large}).}\tag{G353}
$$
This is a bound on the DIAMETER of the set of continuous soft optimal measures, not total variation convergence of discrete designs to a diffuse optimum. It requires the multiplier identification property, not exact uniqueness at finite tau. The hard-optimal measure uniqueness in that class already follows from G338. Uniform existence of the hard certificate in this proof follows from the compactness of bounded-mass hard duals and G352a, not an assumed rate of multiplier convergence. For fixed target with zero hard price the same argument is valid; more simply both soft masses themselves tend to zero. No rate for K-K_h is inferred here; any previously proved rate for this continuous full-dictionary class can be substituted. Single-row rates cannot be used for the full overlap without establishing the corresponding price comparison.

## 48. Full-load regularity of hard designs and the structural transition obstruction (G354–G355; stages 591–595)

Use the physical scalar-decoupling class G337–G341: free longitudinal edges, periodic x, fixed positive clearance from all relevant physical edges, initially touching frictionless contact, uncoupled bending/membrane energy, equal eccentricity and equal plates or the explicitly proportional unequal class of G337. Retain the entire allowed transverse interval I and full hard shear dictionary. At all loads in a compact interval J within the strict attainable regime choose a common finite strict reference at the upper load (if only a local regime is needed, take a neighborhood). By G338 the hard normal optimum is unique and by translation invariance xi_h(s)=dx/L eta_s(dy). Write K_h(s) for its mass. From G350 with hard space, K_h is locally Lipschitz in load, and hard primal measures are weakly continuous in s (compactness, fixed normal observations, feasibility and unique limit).

There is also a quantitative weak norm estimate on the physical overlap. For s_1<=s_2 in J, the design at s_2 is hard feasible at s_1 since G>=0. Apply the quantitative G338 variation estimate using a bounded-mass optimal dual at s_1. Its constants can be uniform on J because the base Q_s are uniformly bounded, reference and dual masses bounded, and the mechanical multiplier estimate independent of s. For smooth real q with compact interior support, normalize by ||q||_H² (embedding controls ||q||_infty) and use the optimized two-sided test. For small ds, price difference is O(ds) and the integrated variation energy is uniformly bounded on normalized tests; choosing test amplitude proportional to sqrt(ds) (reduced by a fixed embedding constant if necessary) gives
$$
\boxed{\left|\int q\,d(\xi_h(s_2)-\xi_h(s_1))\right|\le C|s_2-s_1|^{1/2}\|q\|_{H²}.}\tag{G354a}
$$
For larger ds on a fixed compact interval enlarge C using bounded masses. No differentiability of the measure or support is asserted. Via a cutoff identically one on P this is an H^-2 type bound on the ambient overlap. In particular it implies weak stability of optimal transverse distributions; it is not a total variation bound between different loads.

Let nu_s be a bounded-mass hard optimal dual and phi_s its longitudinally averaged normal exposure. The same G337 reaction-mass argument and local biharmonic measure estimate as G347 work uniformly on J (no onset assumption needed). Therefore
$$
\|F_s\|_{L^p(I')}\le C_p,\quad |D^4\phi_s|(I')\le C,\quad
\sup_s\|\phi_s\|_{C^{2,1}(I)}<\infty,\qquad 1<p<2,
$$
where I' is a fixed larger compact interior neighborhood and C^{2,1} denotes Lipschitz second derivative. Derive the last bound by integrating the measure four times and bounding the residual cubic polynomial from the uniform sup norm, as in G347. For any s_j->s and weak cluster dual nu_s, its optimality follows from G350 on the hard space. Uniform convergence of exposures follows from compact joint continuity and the fixed full dictionary. Precompactness in C² then gives
$$
\boxed{\phi_{s_j}\to\phi_s\text{ in }C²(I)\text{ along every dual-convergent subsequence}.}\tag{G354b}
$$
The limit exposure is that of the limit certificate, not necessarily a unique function at a load.

Write the intrinsic G341 decomposition eta_s=rho_s dy+eta_s^at. G341 and the uniform F bound give sup_s||rho_s||_Lp<=D_r C_p/2 for any fixed 1<p<2. Given s_j->s, choose a subsequence realizing limsup integral rho_sj. By reflexivity extract a weak L^p limit rho_bar>=0. Since eta_sj>=rho_sj dy and eta_sj->eta_s weakly, positivity against continuous nonnegative tests implies eta_s>=rho_bar dy. Uniqueness of the Lebesgue decomposition gives rho_s>=rho_bar a.e. Hence
$$
\boxed{\limsup_{s'\to s}K_{\rm area}(s')\le K_{\rm area}(s),\qquad
K_{\rm area}(s)=\int_I\rho_sdy.}\tag{G354c}
$$
Thus area mass is upper semicontinuous. At a purely row-atomic load, any nearby area mass must vanish in the limit. This does NOT prove lower semicontinuity or continuity at a load with positive area, nor monotonicity with load. Small row atoms may converge to a density. No universal single transition or interval of area dominance follows.

**G355 (general local finite-row persistence and transition degeneracy).** Let s_* be an interior strictly attainable load in this scalar-decoupling class. Suppose every cluster exposure of bounded-mass optimal hard duals at loads tending to s_* has at most M saturated points in I, and each passes the nondegeneracy conditions of G348 (strict negative curvature at interior stationary maxima, inward strictly negative slope at permitted endpoints, or zero slope and negative curvature there). Then in some load neighborhood of s_* every optimal hard design is supported on at most M longitudinal rows. It suffices that every bounded-mass hard optimal dual at s_* passes the test, since all cluster limits are optimal. Proof is exactly localization by C² convergence G354b: complement of the finite saturated neighborhoods has strict exposure gap, each neighborhood retains strict concavity or monotonicity and hence at most one saturation point. Argue by contradiction and subsequence if the limiting exposure is not unique. This extends G348 away from onset.

Conversely, suppose there are loads s_j->s_* at which K_area(s_j)>0. For each j select a point y_j in the interior permitted interval belonging to a bilateral accumulation set of the support of the absolutely continuous part (positive mass implies such points exist; the excluded one-sided accumulation failures and endpoints are countable). At such points phi_sj=1, phi_sj'=0, phi_sj''=0 by G341, for any chosen optimal dual. Extract bounded-mass dual and spatial subsequences and apply G354b. There exists an actual hard optimal dual at s_* and a point y_* in the CLOSED allowed interval such that
$$
\boxed{\phi_{s_*}(y_*)=1,\qquad\phi_{s_*}'(y_*)=0,\qquad\phi_{s_*}''(y_*)=0.}\tag{G355}
$$
The limit may be a permitted endpoint, still interior to the physical overlap. These equalities are necessary for an area-support sequence to approach a strict target, not sufficient for the appearance of area. In particular if s_tr=inf{s>s_0:K_area(s)>0} lies in the interior strict regime, with a sequence of positive-area loads tending to it, G355 is an exact degeneracy condition at the first possible onset of area support. If s_tr=s_0, use G346/G347 and the corresponding onset dual cluster limit for the same argument; if the set is empty or the limit is at the invisible ceiling, no such interior criterion is asserted. The set of area-positive loads need not be an interval; this definition does not presume irreversibility. Computing the transition value still requires the hard mechanical certificate. It is not obtained by a sign assumption on a guessed mode.

## 49. Status after G355 (stage 596)

The general full-field continuous price now has exact finite-increment comparisons and a Hadamard directional sensitivity formula for simultaneous load and simple linear shear parameters, including nonsimple critical fields, multiple optimal designs and changes in contact. Convex load law, inverse frontier slopes, shear elasticity bounds and an explicit nonconvex-shear example delimit what is universally true. Hard-limit dual compactness yields vanishing relative dual shear work, and, under multiplier identification, an O(price excess) TV diameter bound for soft optima. The scalar-decoupling physical class has full-load weak design stability, C² exposure compactness, upper semicontinuity of area mass and a necessary degenerate-exposure condition for a row-to-area transition. No general assertion of a finite transition load, monotonic area mass, or actual nondegeneracy at the benchmark parameters. The count-constrained problem, sharp shear and count coefficients, and coupled exposure equations for general folded geometries remain open. These are exact analytical identities and variational characterizations, not an elementary evaluation of arbitrary optimal coordinates. No FE, full numerical run, fitting, experiment or independent mathematical audit was performed; journal manuscript unchanged.

## 50. Force identifiability at finite shear (G356–G357; stages 597–600)

Retain G343's continuous finite-shear problem on the full mechanical energy space, strict reference, common attained dual nu and the G330-type two-sided shear-invisible normal multiplier property. Let tau>0, with directional nonnegative ratios r_j, T_j=sqrt(r_j) s_j. For the two co-oriented parallel plates, use the same uncoupled frictionless normal contact, relative opening g=w1-w2, and averaged slip
$$
s_j(p)=\mathcal A_p(v_{1j}-v_{2j}-e_1\partial_jw_1-e_2\partial_jw_2).
$$
The fixed, normalized footprint is a translation of one integrable compactly supported kernel a, for each direction if desired (the same kernel is used in the displayed formulas). The support of every footprint is contained in the common open overlap, with positive clearance, as in the reference rectangular footprint c<epsilon. Use the actual component domains and boundary conditions; arbitrary smooth membrane variations supported on the common overlap are admissible and contact-invisible. No point evaluation of H¹ membrane displacement or H² slope is used. All force measures below use the no-half energy convention; if tau=0 G338's normal argument alone proves uniqueness in this class.

Let xi_1,xi_2 be continuous soft optima at this tau, delta=xi_1-xi_2. Every common dual critical u is zero-energy for both, so two-sided pure membrane variations in component j of plate 1 give, after subtracting stationarity,
$$
\int r_j(p)s_j(u,p)\mathcal A_p v\,d\delta(p)=0
\quad (v\in C_c^\infty(D_c)).
$$
Define the finite signed measure f_{j,u}=r_j s_j(u,.) delta (ratios bounded; averaged slip is continuous on P and bounded by the energy norm). The force difference is the adjoint average, which is convolution with the reflected footprint if A_p v=int a(x-p)v(x)dx. Equivalently choose a as the actual force-spreading kernel, then the following notation has no reflection ambiguity:
$$
\boxed{\mathcal A^*f_{j,u}=a*f_{j,u}=0.}\tag{G356}
$$
For the symmetric rectangle the reflection is immaterial. Testing on the overlap gives the equality on the entire plane or periodic cylinder by support clearance. No regularity of the actual contact reaction is needed for this stationarity test. For a forest of co-oriented plates on a common patch with all participating footprints compactly contained in it, the same statement holds edge by edge: choose the vector of membrane variations via a constant right inverse of A^T to isolate each edge (G344). Other affected contact edges must be included in the graph; no claim for an arbitrary folded graph is made.

**G357 (injective force transfer gives unconditional soft uniqueness within this kinematic class).** Suppose convolution on finite signed port measures is injective, for each active direction. Then f_{j,u}=0 for nu-a.e. u. Multiply by the bounded slip s_j(u,.) and integrate over nu to get Phi_t delta=0. In detail for every continuous port test q, integral q r_j s_j² ddelta=0 for the common full-measure family of u; integrate using boundedness and measurability of the observations. Together with G343, Phi_n delta=0 and (Phi_n+tau Phi_t) delta=delta by complementary saturation, hence
$$
\boxed{\xi_1=\xi_2.}\tag{G357}
$$
There is no requirement of positive normal coverage on the saturated set. Vanishing ratios cause no difficulty: their force and exposure vanish, and only active directions need the injectivity argument.

For compactly supported nonperiodic footprints in R² with nonzero integral, convolution is injective on finite signed measures. Its Fourier transform is real analytic and not identically zero, so the set of nonzeros is dense; the continuous Fourier transform of f must be zero there and hence everywhere. Fourier uniqueness for finite measures gives f=0. For a normalized rectangle this is immediate from the product of sinc functions. Thus on nonperiodic two parallel plates (or the stated forest patches with independent tests and bounded compactly supported footprints), the continuous finite-tau optimum is unique whenever the previous strict/reference and multiplier hypotheses hold. No special elastic constants or preassigned row pattern. This proves uniqueness of stiffness measure, not of the critical fields or of a fixed-count discrete optimum. For nonperiodic plates the full finite footprint must lie in the common overlap; if truncated by physical boundaries or position dependent the injectivity proof must be redone.

For a periodic x cylinder with period L and rectangular half-widths h,c, use the Fourier series in x and ordinary Fourier transform in y. Put alpha=2h/L in (0,1). At longitudinal frequency m the multiplier is chi_m sinc(c k_y), where chi_m=sin(pi alpha m)/(pi alpha m), chi_0=1. If alpha is irrational, chi_m never vanishes; transverse convolution is injective for each m by continuity across the isolated sinc zeros. This proves full continuous soft uniqueness in the periodic reference for irrational alpha. The proof is qualitative and is not a lower bound on the Fourier multipliers (small divisors can be arbitrarily severe).

## 51. Rational widths and intrinsic uniqueness in the translation-invariant class (G358; stages 601–602)

Keep the periodic cylinder, same rectangular footprint, translation invariant geometry, energy, contact, directional ratios (may depend on y) and port dictionary. Convexity and averaging any continuous optimum over longitudinal translations supply at least one optimal measure xi=dx/L eta(dy). For two such optima delta=dx/L delta_eta(dy). Even when alpha=p/q in lowest terms is rational, the G356 force difference has Fourier measure at m equal to r_j(y) (s_j)_m(y) delta_eta(dy), with normalization dx/L. Since s_j is itself obtained by averaging with the same footprint, (s_j)_m=0 for every invisible m in q Z minus {0}, identically at all allowed y. At all other m the force transfer multiplier chi_m is nonzero and G356 implies the Fourier measure is zero by transverse injectivity. All modes of the force difference therefore vanish, including the initially invisible ones. By G357's exposure argument:
$$
\boxed{\text{There is exactly one translation-invariant continuous soft optimum for every fixed }0<\alpha<1.}\tag{G358a}
$$
This is not a proof that all soft optima at rational width are invariant. It removes any ambiguity in the transverse distribution obtained by averaging an arbitrary optimum. At irrational width G357 already gives full uniqueness and hence invariance by symmetry.

More generally at rational width, for arbitrary two optima the G356 force measure f_{j,u} has longitudinal Fourier modes supported only on nonzero multiples of q. Equivalently it is invariant under translation by L/q and its x-averaged transverse measure vanishes. The equivalence follows from uniqueness of Fourier coefficients of finite measures on the cylinder; the transverse sinc zeros do not permit additional null measures. Thus any remaining difference must satisfy both
$$
\boxed{\Phi_n\delta=0,\quad
r_j s_j(u,.)\delta\ \text{is }L/q\text{-translation invariant with zero longitudinal mean}
\quad(\nu\text{-a.e. }u).}\tag{G358b}
$$
This is a necessary restriction, not a sufficient stability certificate or proof of actual nonuniqueness. Its force condition is exact for the transfer nullspace. Together with G353 it separates arithmetic invisibility of the footprint from mechanical nonuniqueness. A different footprint must be analyzed via its actual transform; no arithmetic requirement is placed on the basic model itself.

## 52. Exact gap equations for unequal plates with finite shear, and removal of the prestress proportionality restriction (G359–G360; stages 603–607)

Consider two constant isotropic Kirchhoff–Love parallel plates, possibly unequal D_i>0, Poisson ratios, in-plane moduli, longitudinal prestress resultants N_i, and signed eccentricities e_i in the slip convention above. Bending and membrane forms are uncoupled and geometric work is the prescribed longitudinal bending work -N_i int w_{i,x} psi_x on each component; no membrane geometric work or additional bending-membrane coupling in this specialization. The geometry may be nonperiodic for local equations; use a common area measure dA=dx/L dy in the periodic case, ordinary area otherwise, and normalize the footprint so int a(x-p)dA(x)=1. The mechanical coefficient N_i includes the chosen target load. All contact is initially touching frictionless; assume a globally admissible constant relative opening r0 with gap 1 (as in the free-longitudinal-edge reference), which is shear invisible. For arbitrary finite tau, use the G337 positive functional extension on the full space (not just X_t) to obtain a positive finite lambda_u with
$$
L_{\xi,\tau}(u,v)=\int\Gamma v\,d\lambda_u,\qquad
g\lambda_u=0,\qquad \lambda_u(D_c^{cl})=L_{\xi,\tau}(u,r_0).
$$
This holds for the common dual zero-energy fields of a finite-shear optimum. The total mass bound is uniform for bounded-energy fields, bounded stiffness mass and finite tau in a bounded interval. Bilateral contact has lambda=0. No unique multiplier is asserted.

Define the distributed shear force per area
$$
R_j(x)=\tau\int_P a(x-p) r_j(p)s_j(u,p)\,d\xi(p).
$$
For the fixed normalized rectangle a is bounded and BV. Thus R in L^infty, and div R a finite signed measure on the overlap; TV is bounded by tau times K, the fixed footprint BV norm and the energy bound. The same statements hold for other fixed bounded BV kernels. No uniform hard-limit bound follows solely from these estimates. For each smooth interior test on a single plate bending field, keeping membrane variation zero, the shear virtual work is -e_i int R dot grad psi, hence contributes +e_i div R to the distributional equation. Normal spring work has opposite signs on the two plates. Writing a vector equation as measures (differential terms are distributions with reference dA), obtain
$$
\begin{aligned}
(D_1\Delta^2 w_1+N_1w_{1,xx})dA+g\xi+e_1\operatorname{div}R&=\lambda_u,\\
(D_2\Delta^2 w_2+N_2w_{2,xx})dA-g\xi+e_2\operatorname{div}R&=-\lambda_u.
\end{aligned}
$$
Here div R denotes the measure distribution with the same dA normalization. This follows directly from the interior isotropic plate operator, independent of Poisson ratio except through D_i. Both equations apply on the open overlap only; no new physical boundary conditions are imposed. Define
$$
D_r=(D_1^{-1}+D_2^{-1})^{-1},\quad b_i=N_i/D_i,\quad
H_u=b_1 w_{1,xx}-b_2 w_{2,xx},\quad
\gamma=D_r(e_1/D_1-e_2/D_2).
$$
Multiply the equations by D_r/D_i and subtract:
$$
\boxed{D_r(\Delta^2g+H_u)dA+g\xi+\gamma\operatorname{div}R=\lambda_u.}\tag{G359a}
$$
All signs follow from the stipulated slip convention. This is the exact finite-shear coupled gap equation for arbitrary e_i and N_i. H_u is L², not necessarily a multiple of g_xx. In particular the equation remains scalar in its leading normal operator despite unequal plate moduli. By the local fundamental-solution argument of G339, both individual w_i and g are uniformly W^{3,p}_loc, 1<p<2, on bounded finite parameter ranges: the right sides for Delta²w_i are finite measures plus L² densities; the proof uses fixed interior clearance. The constants may grow with tau. Let Phi_n=int g² dnu as in G343, and define
$$
\mathcal F_u=8\nabla g\cdot\nabla\Delta g+2(\Delta g)^2+4|\nabla^2g|_F²-2gH_u,\qquad
\mathcal F=\int \mathcal F_u d\nu .
$$
Then F is locally in L^p, 1<p<2. Multiply (G359a) by g and use the G339 product rule justified by mollification and measure regularity, and g lambda_u=0. This gives the exact weighted reconstruction:
$$
\boxed{\Phi_n\,\xi=\frac{D_r}{2}(\mathcal F\,dA-\Delta^2\Phi_n)-\gamma\int g\,\operatorname{div}R_u\,d\nu(u).}\tag{G359b}
$$
The force measure term is well defined (uniform TV on the bounded finite parameter range, bounded continuous g, and weak measurability by integration against smooth tests and the force representation). The contact pressure has canceled. At finite tau, Phi_n xi is NOT generally xi: only Phi_n+tau Phi_t=1 on the optimal support. In particular one may not apply G341's hard saturated-set proof to Phi_n at finite tau. The extra force term can be singular for a rectangular footprint. This reconstruction is exact conditional on the full dual fields, not a solution of those fields by themselves.

**G360 (hard structural extension without proportional prestress).** In the hard problem, no finite shear multiplier is presumed. If the eccentricities satisfy e_1 D_2=e_2 D_1, keep the G337 variation delta w_1=D_r psi/D_1, delta w_2=-D_r psi/D_2, delta v_i=0, which preserves all shear observations exactly, and use the hard contact measure extension on X_t. Without imposing any relationship between N_1 and N_2, it gives
$$
\boxed{D_r(\Delta^2 g+H_u)dA+g\xi_h=\lambda_u.}\tag{G360a}
$$
H_u in L² is sufficient for every local gap regularity and exposure product step of G339. In particular with F defined above, hard complementarity Phi xi_h=xi_h gives the same exact reconstruction xi_h=D_r/2(F dA-Delta²Phi). No proportional prestress assumption remains. In the periodic class, longitudinal averaging gives D^4 phi=Fbar dy-2 eta/D_r exactly as in G340. The explicit residual from integrating by parts in x becomes
$$
\boxed{\bar F(y)=\int\frac1L\int_0^L[8g_y g_{yyy}+6g_{yy}^2-4g_{xx}g_{yy}-2g_{xx}^2
+2g_x(b_1 w_{1,x}-b_2 w_{2,x})]dx\,d\nu(u).}\tag{G360b}
$$
The x integrals involving the individual w_i are legitimate using H² and periodicity; only g needs the stronger local regularity. Thus G341's no-singular-continuous transverse mass theorem, G345 residual-sign diagnostics, and G347–G348/G354–G355 exposure compactness and transition tests hold with this changed residual under their remaining hypotheses, with N_i varying boundedly and continuously with the target where appropriate. In particular all unequal thickness/material and unequal longitudinal resultant cases with stiffness-proportional eccentricity are covered; equal plates with arbitrary unequal prescribed longitudinal stresses and equal eccentricity are included. The actual hard price may depend on the full shear constraint even when its local gap equation contains no explicit R.

For nonproportional eccentricity in the hard problem, (G359a) would require a justified hard force representation with adequate measure regularity. The norm closure in G333 is not such a representation. Neither this result nor the finite-tau equation supplies an unqualified hard G341 for arbitrary eccentricities; do not pass the finite-tau measure bound to infinity without additional control. General folded networks require new kinematics.

## 53. Exact transverse obstacle reconstruction (G361; stages 608–610)

Work in the hard periodic class G337 or G360 where D^4 phi=Fbar dy-(2/D_r)eta, phi<=1 on I, and eta supported on {phi=1}. To avoid conflict with plate notation write f=Fbar. Fix an interval J=[a,b] subset I and the actual four traces phi(a),phi'(a),phi(b),phi'(b). All tests are on the EXPOSURE, not plate edge conditions. Prescribe these traces and regard f in L^p, p>1, as given data from the actual mechanical fields. Let C be the closed convex set of H²(J) functions v<=1 with those traces. It is nonempty since phi is in it. Put
$$
\mathscr E(v)=\frac12\int_J |v''|²dy-\int_J f v\,dy .
$$
For any feasible v, difference z=v-phi is in H²_0(J), so weak integration by parts against the measure equation gives
$$
\mathscr E(v)-\mathscr E(\phi)=\frac12\int_J |z''|²dy-\int_{(a,b)} z\,d\mu,\qquad \mu=2\eta/D_r .
$$
Since z<=0 on the support of mu, both terms nonnegative. Equality only for z=0 by its traces. Therefore
$$
\boxed{\phi=\operatorname*{argmin}_{v\in C}\mathscr E(v).}\tag{G361a}
$$
This proves a strictly convex scalar inverse reconstruction, no assumed row count or contact pressure regularity. It is exact with frozen actual f and traces; the mechanical system still has to supply them self-consistently. Atoms at a,b are not determined by this local problem (their traces are determined by exterior fields). All measure equations here are on (a,b).

Translate to [0,l], l=b-a. Let H be the cubic Hermite polynomial with the four traces. The Green kernel of the inverse fourth derivative on H²_0 is symmetric, for 0<=x<=z<=l given by
$$
\boxed{G_l(x,z)=\frac{x^2(l-z)^2[3lz-(l+2z)x]}{6l^3},\qquad
G_l(z,z)=\frac{z^3(l-z)^3}{3l^3}.}\tag{G361b}
$$
The kernel is positive on the open square, as 3lz-(l+2z)x>=2z(l-z)>0 when x<=z. At the diagonal G,G_x,G_xx are continuous and the right minus left G_xxx is one, and the kernel and first derivative vanish at endpoints. These identities were verified by symbolic differentiation (SymPy), so no numerical beam approximation or external positivity theorem is needed. Let phi_f=H+int G_l f. Then
$$
\boxed{\phi(x)=\phi_f(x)-\int_{(0,l)} G_l(x,z)d\mu(z).}\tag{G361c}
$$
For any finite positive candidate mu, if this expression is <=1 and equals one mu-a.e., it solves G361a by the same energy identity and hence is the unique exposure and interior reaction. Thus this is an exact necessary and sufficient Green certificate for a proposed interior row/area measure, not merely a necessary stationarity condition. The matrix G_l(z_i,z_j) for distinct interior points is positive definite: it is the Gram matrix of the Riesz representatives of independent point evaluations in H²_0 with inner product int v''w''. Hence for a proposed finite row set, weights alpha_i are exactly the solution of G alpha=phi_f(z_i)-1; additionally require alpha>=0 and global upper-obstacle inequality, including stationarity at interior saturation. No finite row assumption is used in G361a.

## 54. Necessary and sufficient area nucleation test in a positive-residual region (G362; stages 611–613)

Assume in G361 that both endpoint exposure values are strictly below one and f>0 a.e. on J; endpoint slopes may be arbitrary compatible traces. From G345, any two interior saturated points force the interval between them to saturate, since f>=0. Therefore the saturation set is empty, a singleton or a closed interval in the interior of J. If it is a nondegenerate interval, its interior reaction is f dy (in the mu=2 eta/D_r convention), so it has positive area mass. No atom in the interior of that plateau; atoms can occur at its endpoints.

If phi_f<=1 everywhere, mu=0 solves G361a and there is no interior normal mass, even if phi_f touches the obstacle. Otherwise mu is nonzero (by G361c). Define
$$
h(z)=\frac{(\phi_f(z)-1)_+}{\sqrt{G_l(z,z)}}\quad(0<z<l),\qquad
H_*=\max h>0.
$$
Extend by zero at endpoints, possible because endpoint values <1. A singleton reaction at z would have alpha=(phi_f(z)-1)/G_l(z,z)>0 and must satisfy phi_f(x)-1<=alpha G_l(x,z) for all x. Cauchy–Schwarz in the clamped energy space gives G_l(x,z)<=sqrt(G_l(x,x)G_l(z,z)), strictly for distinct interior x,z since evaluations are independent. Thus a feasible singleton z MUST be a maximizer of h, and moreover the unique maximizer. Conversely if that candidate satisfies the full inequality it is exactly the unique reconstructed solution by G361. This yields a complete scalar classification for these data:
$$
\boxed{
\begin{array}{ll}
\max\phi_f\le1:&\mu=0;\\
H_*>0,\ \exists z\in\operatorname{argmax}h:\ 
\phi_f(x)-1\le\frac{\phi_f(z)-1}{G_l(z,z)}G_l(x,z)\ \forall x:
&\mu=\frac{\phi_f(z)-1}{G_l(z,z)}\delta_z;\\
\text{otherwise}:&\mu\text{ has positive absolutely continuous mass on an interval}.
\end{array}}\tag{G362a}
$$
The row stiffness is D_r/2 times the stated alpha. In particular two distinct global positive maximizers of h are SUFFICIENT for a nondegenerate area plateau. Another sufficient test (for any candidate maximizer; exclude every maximizer if several) follows by evaluating the second derivative of the proposed row exposure. Since
$$
G_{l,xx}(z,z)=-2z²(l-z)²/l³,
$$
the proposed row would have curvature
$$
\boxed{\phi_{\rm row}''(z)=\phi_f''(z)+\frac{2\alpha z²(l-z)²}{l³}.}\tag{G362b}
$$
If positive, that candidate cannot satisfy the upper obstacle; for a unique maximizer, this forces area. Nonpositive curvature alone is not sufficient for a global row certificate. These criteria depend on f and the mechanical boundary traces, not just on local degeneracy phi''=0. They supply a sufficient area mechanism missing from G355 without presuming that f>0 everywhere in an actual structure. They do not by themselves determine the load s_tr, because f and traces change with the hard mechanical solution.

## 55. Elementary exact row-to-area threshold for a scalar exposure cell (G363; stages 614–616)

As an analytic check and an explicit local transition law, solve G361 on [-ell,ell] with constant positive residual f and symmetric traces phi(+-ell)=1-a, phi'(+-ell)=0, a>0. These are GIVEN exposure traces and residual, not physical clamped plates or an assertion that arbitrary mechanical fields generate constant residual. Write beta=f ell^4/a. Because the unique scalar solution is even, use y=|x|.

If beta<=24, free exposure phi=1-a+f(ell²-x²)^2/24 is feasible; mu=0. If 24<beta<=72, take a point reaction at x=0 with alpha=f ell-24a/ell³. On 0<=y<=ell,
$$
\boxed{\phi(y)=1+\tfrac12 c y²-\tfrac{\alpha}{12}y³+\tfrac{f}{24}y⁴,\quad
c=f\ell²/12-6a/\ell²,\quad \mu=\alpha\delta_0.}\tag{G363a}
$$
Check: phi(0)=1, slope zero; jump in third derivative at zero is -alpha; phi'(ell)=0, phi(ell)=1-a. Here alpha>0 and c<=0. On y>0 the derivative is y(c-alpha y/4+f y²/6), whose quadratic factor is convex and has endpoints c<=0, 0, hence is <=0. Thus phi<=1, proving the certificate, including beta=72 where the center curvature vanishes. At beta=24 alpha=0 and the free solution touches. No area mass at either threshold.

For beta>72, put d=(72a/f)^(1/4)<ell and r=ell-d. Then
$$
\boxed{
\begin{aligned}
\phi(y)&=1 &&(0\le y\le r),\\
\phi(y)&=1-\frac{fd}{18}(y-r)^3+\frac f{24}(y-r)^4 &&(r<y\le\ell),\\
\mu&=f\mathbf 1_{(-r,r)}dx+\frac{fd}{3}(\delta_{-r}+\delta_r).
\end{aligned}}\tag{G363b}
$$
On the outer interval, phi'=(f/6)(y-r)²(y-r-d)<=0, and phi(ell)=1-fd⁴/72=1-a, phi'(ell)=0. At r the first two derivatives agree with the plateau, while the third derivative jumps down by fd/3, and the reflected endpoint has the same jump. Inside the plateau phi''''=0, so mu density f exactly. All conditions of G361 are satisfied, hence uniqueness proves these formulas without presupposing the solution's structure. At beta down to 72 the two atoms coalesce into the G363a atom alpha=2 f ell/3, and the plateau shrinks to zero. Normal stiffness mass is D_r/2 times mu. The exact thresholds and area mass are
$$
\boxed{
f_{\rm first}=24a/\ell^4,\qquad f_{\rm area}=72a/\ell^4,\qquad
K_{\rm area}=D_r f[\ell-(72a/f)^{1/4}]_+ .
}\tag{G363c}
$$
At the area threshold the center is a degenerate but still atomic solution, explicitly illustrating why G355 is necessary rather than sufficient. With a and ell fixed, near f_area from above, r=ell(f-f_area)/(4 f_area)+o(f-f_area), so K_area=(D_r ell/4)(f-f_area)+o(f-f_area). This is an exact scalar obstacle-cell law, not a universal mechanical transition coefficient or a numerical benchmark. The formula uses the no-half convention and mu=2 eta/D_r. No prediction of f or a from unspecified plate parameters is made.

## 56. Scope after G363 (stage 617)

G356–G358 close continuous soft uniqueness for nonperiodic fixed-footprint two-plate/compatible forest configurations and the irrational rectangular periodic reference, and uniqueness of the translation-invariant soft design for every width. They use both normal and shear information, not a normal coverage assumption. Rational full uniqueness remains open; force nullspace constraints are necessary. G359 gives the full finite-tau unequal-plate gap and normal-weighted reconstruction with the actual distributed shear force. G360 removes the proportional prestress hypothesis of G337's hard structure, while preserving stiffness-proportional eccentricity. G361–G362 solve the local exposure reconstruction and classify area nucleation for positive residual with strictly unsaturated endpoint traces by an exact Green certificate. G363 solves a symmetric constant-residual cell in elementary closed form. The actual reference residual/sign/traces must still be determined from the whole mechanical problem; no physical transition load follows from the cell thresholds alone. Sharp count/shear rates and a hard measure-regularity theorem for arbitrary eccentricities remain open. The only new computation was symbolic checking of the clamped Green kernel's diagonal jumps and endpoint traces; no FE, full numerical execution, fitted parameters, experiment or independent mathematical review. Journal manuscript unchanged.

## 57. Distributional hard shear reaction without proportional eccentricities (G364; stages 618–620)

Retain the full model G329/G359 and the simple linear normal and averaged tangential spring law. In the following local specialization the plates are constant isotropic Kirchhoff–Love parallel sheets, possibly unequal D_i>0, membrane Lamé stiffnesses lambda_i,mu_i (mu_i>0, lambda_i+mu_i>0), arbitrary signed eccentricities e_i in the established convention, and independent prescribed longitudinal resultant N_i. Use uncoupled bending and membrane elasticity; the geometric work is longitudinal bending work. Write C_i=lambda_i+2mu_i>0 (plane-stress extensional longitudinal modulus, including thickness), Sigma_i=2mu_i eps(v_i)+lambda_i div(v_i) I. The reference remains periodic in x with both longitudinal edges free and P strictly interior, with actual finite footprints contained in the overlap. The local equations also hold nonperiodically. Use dA=dx/L dy in the periodic reference, ordinary area otherwise, and all distributional differential operators relative to this convention. We retain the global admissible constant relative opening lift of G337; no assumption that the hard shear constraints force unaveraged slip to vanish is made. For simplicity in writing vector hard constraints both directional ratios are strictly positive; with missing channels the same local virtual work proof applies to the active subspace, but the two-direction scalar simplification in G367 uses both channels.

For a soft critical field, pure membrane variations give on the common open overlap
$$
R_\tau=\operatorname{div}\Sigma_1=-\operatorname{div}\Sigma_2.
$$
This equals the force spreading of G359. In particular for every compact interior subdomain O,
$$
\|R_\tau\|_{H^{-1}(O)}\le C\|v_1\|_{H^1(O)}
$$
independently of tau, even though its total variation as a measure may grow. This is a bound on the DISTRIBUTED reaction, not on the individual port force measure prior to spreading.

For a hard critical field u of L_h=Q+S_n,xi_h, use the positive contact functional extension of G337 on the hard linear space X_t to obtain a finite positive lambda with L_h(u,z)=int Gamma z d lambda for z in X_t and g lambda=0. Its mass is uniformly bounded for unit-ball hard dual fields, since the constant opening lift is fixed and normal mass bounded. Pure common membrane variations delta v1=delta v2 with compact support belong to X_t, so div(Sigma1+Sigma2)=0. Define
$$
\boxed{R_h=\operatorname{div}\Sigma_1=-\operatorname{div}\Sigma_2\in H^{-1}_{loc}.}\tag{G364a}
$$
This definition does not require the range of the averaging operator to be closed, or an exact bounded port-force multiplier. On a patch outside the union of footprint supports, independent membrane tests are hard-compatible and imply R_h=0 there. More generally all pure membrane variations whose averaged relative slip is zero have zero work against R_h.

To obtain the bending equations, use arbitrary compact interior psi in plate 1 and take delta w1=psi, delta w2=0, delta v1=e1 grad psi, delta v2=0. This has delta t=0 before averaging, so lies in X_t. Membrane work is -e1<R_h,grad psi>=e1<div R_h,psi>. For plate 2 take delta w2=psi, delta w1=0, delta v1=e2 grad psi, delta v2=0; again delta t=0. Contact gives opposite signs. Consequently
$$
\boxed{
\begin{aligned}
D_1\Delta^2 w_1+N_1w_{1,xx}+e_1\operatorname{div}R_h&=f,\\
D_2\Delta^2 w_2+N_2w_{2,xx}+e_2\operatorname{div}R_h&=-f,\qquad f=\lambda-g\xi_h .
\end{aligned}}\tag{G364b}
$$
Here and below measures are identified with distributions relative to dA. All tests are interior; no artificial physical end conditions are imposed. Formula (G359a) therefore holds in the hard problem for arbitrary eccentricity, IN DISTRIBUTIONS, with R_h in place of the finite-tau force. Its highest-order shear term is only H^-2 a priori. This removes the eccentricity proportionality restriction for the exact equations, not for the stronger uncorrected gap regularity claimed in G360. For soft critical fields converging weakly in V to a hard field the distributed forces converge distributionally to the same R_h by the membrane stress identity, independently of whether the unsmeared port forces converge.

## 58. Corrected bending moments and uniform interior regularity (G365; stages 621–622)

Put d_i=div v_i, l_i=N_i w_{i,xx}, D_r=(D_1^-1+D_2^-1)^-1, H_u=l_1/D_1-l_2/D_2, gamma=D_r(e_1/D_1-e_2/D_2). Isotropic membrane equilibrium gives div R_h=C_1 Delta d_1=-C_2 Delta d_2. Define
$$
m_1=D_1\Delta w_1+e_1 C_1 d_1,\quad
m_2=D_2\Delta w_2+e_2 C_1 d_1,\quad h=C_1d_1+C_2d_2 .
$$
These are L² functions. Direct substitution in G364 gives the three second-order equations
$$
\boxed{\Delta m_1=f-l_1,\quad\Delta m_2=-f-l_2,\quad\Delta h=0.}\tag{G365a}
$$
In particular the corrected relative moment m_g=D_r Delta g+gamma C_1 d_1=D_r(m_1/D_1-m_2/D_2) satisfies
$$
\boxed{\Delta m_g=f-D_r H_u.}\tag{G365b}
$$
These equations also hold for soft fields with xi and lambda at finite tau and R_tau instead of R_h. The L² bounds for m_i and h and measure bounds of the RHS are uniform for unit-ball critical fields, bounded masses and bounded load parameters, independently of tau: the opening lift has no shear work. The logarithmic fundamental solution of the Laplacian in two dimensions has first derivative O(1/r). Localize the finite measure RHS and convolve with this kernel; on a smaller compact interior patch the difference is harmonic, with its derivatives bounded by its local L² norm. Minkowski gives uniform W^{1,p}_loc bounds for m_i and m_g for every 1<p<2, and h is smooth inside the overlap. This is a genuine regularity result even with arbitrary eccentricity and arbitrary finite footprint. It is NOT a uniform W^{3,p} bound for g itself, since Delta g differs from m_g/D_r by an L² membrane divergence. The standard fundamental-solution argument is the second-order counterpart of the measure-load regularity used in G339 (background: https://link.springer.com/article/10.1007/s10231-021-01178-3).

## 59. Weak exposure reconstruction for arbitrary eccentricity (G366; stages 623–625)

For the hard optimum let nu be an attained bounded-mass common dual of G329 and Phi=int g² dnu. For each relevant field put a=gamma C_1/D_r. The identity of G365 reads Delta(Delta g+a d_1)=(lambda-g xi_h)/D_r-H_u. Use compactly supported H² product tests q g; this is legitimate because H² in dimension two is an algebra, g is continuous and the RHS is a finite measure. In distributions the following identities hold for g in H², d_1 in L²:
$$
\begin{aligned}
\Delta^2(g^2)-2g\Delta^2g&=8\operatorname{div}(\nabla g\,\Delta g)-6(\Delta g)^2+4|\nabla^2g|_F^2,\\
g\Delta d_1&=\Delta(gd_1)-2\operatorname{div}(d_1\nabla g)+d_1\Delta g.
\end{aligned}
$$
Here products with H^-2 distributions mean testing against g q, not multiplication by a discontinuous coefficient. Verify by smoothing locally in H² and L², using H²->C^0, H¹->L^r for finite r, and convergence of the quadratic products in L¹. These formulas use no third derivative of g as an ordinary function. Multiply the moment equation by 2g and use contact complementarity g lambda=0 and hard dual saturation Phi xi_h=xi_h. Define
$$
M= \Phi_{\,\Delta} +2a\int gd_1d\nu,\quad \Phi_{\,\Delta}:=\Delta\Phi,\qquad
J=\int(8\nabla g\,\Delta g+4a d_1\nabla g)d\nu,
$$
$$
F_0=\int[-6(\Delta g)^2+4|\nabla^2g|_F^2-2a d_1\Delta g-2g H_u]d\nu .
$$
Then M is L² locally, J is L^p locally for 1<p<2, and F_0 is L¹, by the uniform energy bound on dual fields and finite dual mass. Derivative integrands are measurable using local convolution and strong Sobolev limits. The exact weak reconstruction is
$$
\boxed{\xi_h=\frac{D_r}{2}\left(F_0\,dA+\operatorname{div}J-\Delta M\right).}\tag{G366a}
$$
No measurable selection of contact pressure is needed after its contribution cancels field by field. For finite tau the same formula gives Phi_n xi on the left instead of xi_h, using the corresponding soft dual and corrected moments; do not replace Phi_n xi by xi in the soft case.

For the periodic reference (arbitrary unequal plates and eccentricities, invariant dictionary), hard uniqueness G338 and symmetry imply xi_h=dx/L eta(dy). Let angle brackets denote longitudinal average, phi=<Phi>, m=phi''+2a<int g d_1 dnu>, j=<J_y>, f_0=<F_0>. All are defined on an interior neighborhood of the allowed interval I. Averaging G366a over x gives
$$
D^2m=Dj+f_0dy-2\eta/D_r.
$$
Since f_0dy-2eta/D_r is a finite measure, the distribution m'-j has a BV representative b_0, obtained by taking a primitive of that measure and adding a constant. In particular m is W^{1,p} locally. We get
$$
\boxed{\eta=\frac{D_r}{2}(f_0dy-Db_0),\qquad b_0=m'-j.}\tag{G366b}
$$
The mass at any permitted y_j is exactly D_r/2 [b_0(y_j-)-b_0(y_j+)], with traces taken in the larger physical interior neighborhood. This is a closed distributional inverse law and corrected flux jump formula for arbitrary eccentricity. It does NOT show that the diffuse derivative of b_0 vanishes on saturated sets: when a is nonzero, b_0 is not simply phi'''. Thus the G341 exclusion of singular continuous mass cannot be silently extended from this equation. For a=0, the stronger G339 regularity recovers the old classical exposure identity (the divergence form is equivalent to it).

## 60. Exact slip-divergence reduction and effective relative bending rigidity (G367; stages 626–628)

Continue G364–G365, for both active shear directions. Set q=div t=d_1-d_2-e_1 Delta w_1-e_2 Delta w_2 in L². This is the divergence of the UNAVERAGED relative slip, not the discrete or averaged slip. Define
$$
S=1/C_1+1/C_2+e_1^2/D_1+e_2^2/D_2,\quad \zeta=e_1/D_1-e_2/D_2,\quad
\theta=1-D_r\zeta^2/S .
$$
From the definitions of m_i and h, eliminate Delta w_i and d_2 to get the exact algebraic identity
$$
C_1d_1=S^{-1}(q+h/C_2+e_1m_1/D_1+e_2m_2/D_2).
$$
Applying Delta and G365a yields
$$
\boxed{\operatorname{div}R_h=S^{-1}(\Delta q+\zeta f-e_1l_1/D_1-e_2l_2/D_2).}\tag{G367a}
$$
This holds also at finite tau with soft f. The hard averaged-slip constraint by itself does not imply q=0. Substitution into the exact relative gap equation gives
$$
\boxed{
D_{\rm eff}\Delta^2g+\frac{D_rH_u-\gamma S^{-1}(e_1l_1/D_1+e_2l_2/D_2)}{\theta}
+\frac{\gamma}{S\theta}\Delta q=f,\qquad
D_{\rm eff}=\frac{D_r}{\theta}.}\tag{G367b}
$$
Here gamma=D_r zeta. Weighted Cauchy–Schwarz gives D_r zeta²<=e_1²/D_1+e_2²/D_2<S, so theta>0. Equivalently, with c=(1,-1)^T, e=(e_1,e_2)^T, D=diag(D_i) and C_rel=(1/C_1+1/C_2)^-1, Sherman–Morrison yields
$$
\boxed{D_{\rm eff}=\left[c^T(D+C_{\rm rel}ee^T)^{-1}c\right]^{-1}\ge D_r.}\tag{G367c}
$$
Equality holds precisely when zeta=0. The matrix agreement and positive denominator were checked symbolically with SymPy: S/D_eff=(1/C_1+1/C_2)(1/D_1+1/D_2)+(e_1+e_2)^2/(D_1D_2). This corrected rigidity is the coefficient after separating the unaveraged slip-divergence term; it is not the assertion that every finite-footprint hard problem is equivalent to replacing D_r by D_eff in the earlier scalar model. Units: D_i has bending-force-length units, C_i extensional force/length, e_i length, S length/force, theta dimensionless.

A useful sufficient regularity theorem follows. If Delta q is locally L^p for some p>1 (in particular if q=0 or harmonic on the neighborhood), G367b has a finite measure RHS and lower-order L²+L^p density. The biharmonic potential argument of G339 gives g in W^{3,r}_loc for every 1<r<2; then the G339 product formula applies with D_eff and lower-order residual
$$
H_{\rm eff}=[D_rH_u-\gamma S^{-1}(e_1l_1/D_1+e_2l_2/D_2)+\gamma S^{-1}\Delta q]/D_r .
$$
Indeed G367b becomes D_eff(Delta²g+H_eff)=f. With uniform bounds on Delta q over the unit-ball dual fields, the residual exposure is L^r for 1<r<min(2,p); contact cancels and hard dual saturation again gives xi_h=D_eff/2(F_eff dA-Delta²Phi), where F_eff=integral [8 grad g dot grad Delta g+2(Delta g)²+4|Hess g|²-2g H_eff] dnu. Longitudinal averaging and G341 then give the row/area decomposition with no singular continuous transverse mass, without proportional eccentricities, UNDER this additional local slip-divergence regularity. The pointwise-hard model is one sufficient case, but is a different stronger constraint than the original finite-footprint hard model. No point observations of H¹ or slopes are introduced into the finite connector model. Establishing the sufficient regularity on the entire permitted interval for the original full averaged hard dictionary remains open.

## 61. Multi-component closed matrix elimination (G368; stages 629–632)

Use the co-oriented parallel graph kinematics of G344 on a common open physical patch, all affected normal contact interfaces included. Constant incidence A (n by m), eccentricity matrix E (n by m), diagonal positive D=diag(D_i), C=diag(C_i), l_i=N_i w_{i,xx}, g=A^T w, t^(j)=A^T v^(j)-E^T partial_j w, d_i=div v_i and q=A^T d-E^T Delta w=div t componentwise. Both shear directions are active on each edge considered. Define f=lambda-g xi edgewise (a separate positive normal measure per labelled edge, and componentwise contact complementarity). Assume the hard critical contact functional admits the indicated finite edge reaction measures on X_t; this follows from the positive extension of G337 if an admissible hard-compatible global constant strictly positive edge-opening lift exists, or take bilateral lambda=0. For cycles a positive opening lift need not exist, so the contact representation is an explicit hypothesis. The local equations are valid without a particular arrangement of normal support or simple critical mode.

For finite shear the edge-spread force vectors R_e and r_e=div R_e are actual distributions, and
$$
D\Delta^2 w+l+E r=A f,\qquad C\Delta d=A r.
$$
For hard critical fields the scalar force-divergence vector r can be constructed WITHOUT a bounded port multiplier. Let P_c=I-A^T(AA^T)^dagger A. Contact-invisible local membrane tests with A^T delta v=0 imply div Sigma in ran A; put R_0=A^dagger div Sigma (vector of spatial vector distributions), r_0=div R_0=A^dagger C Delta d. For any smooth compactly supported delta w taking values in W_c=ker(P_c E^T), use delta v^(j)=(A^T)^dagger E^T partial_j delta w (G344); the combined variation lies in X_t. Its stationarity after subtracting contact implies that b=A f-l-D Delta²w-E r_0 annihilates W_c. Thus b takes values distributionally in W_c^perp=ran(E P_c). Set r=r_0+(E P_c)^dagger b; the second term lies in ker A by the minimum norm property. Both displayed equations then hold on the patch. This constructs only a divergence distribution on cyclic edges, not an exact port-force multiplier. On a forest P_c=0 and the full distributed membrane force R_0 is uniquely determined by membrane equilibrium and is H^-1 locally with an energy bound. Any ambiguity in r is in ker A intersect ker E and has no virtual work in these equations.

Taking Delta q and eliminating Delta²w gives
$$
S_m r=\Delta q+E^TD^{-1}(A f-l),\qquad S_m=A^TC^{-1}A+E^TD^{-1}E.
$$
S_m is symmetric positive semidefinite, ker S_m=ker A intersect ker E. Its right side lies in its range by the already proved equilibrium (also by testing against its kernel). All expressions are distributional; the constant Moore–Penrose inverse acts on the finite edge coordinates. Consequently
$$
\boxed{\begin{aligned}
r&=S_m^\dagger[\Delta q+E^TD^{-1}(A f-l)]\pmod{\ker S_m},\\
\Delta^2g&=J_m f-A^TD^{-1}(I-E S_m^\dagger E^TD^{-1})l-A^TD^{-1}E S_m^\dagger\Delta q,\\
J_m&=A^TD^{-1}A-A^TD^{-1}E S_m^\dagger E^TD^{-1}A .
\end{aligned}}\tag{G368a}
$$
For proof of positivity put U=(D^-1/2 E; C^-1/2 A) and V=(D^-1/2 A;0), vertically stacked. S_m=U^TU, and
$$
\boxed{J_m=V^T(I-U(U^TU)^\dagger U^T)V\succeq0.}\tag{G368b}
$$
For a forest, ker A={0} and J_m is positive definite: if Vx=Uy, then Ay=0 so y=0, then Ax=0 so x=0. In this case the effective rigidity matrix is J_m^-1. It can equivalently be written, by Woodbury,
$$
J_m=A^T[D+E(A^TC^{-1}A)^{-1}E^T]^{-1}A .
$$
For a single edge, A=(1,-1)^T, E=(e_1,e_2)^T, this reduces exactly to 1/D_eff in G367c. For cycles the exact possible kernel is {x: exists y with Ay=0 and Ax=Ey}; in particular ker A is contained in ker J_m. One must not invert J_m on the full edge space in that case. Normal contact measures, actual averaged-slip constraints and boundary conditions remain part of the global problem; the matrix identity is an exact local coupled elimination, not a claim that edge gaps are independent or that the pointwise constraint q=0 follows from hard averaging. Arbitrary folded normals and different physical patches require their own compatible kinematics; no scalar forest theorem is applied to them.

## 62. General hard-dual strong quadratic convergence (G369; stages 633–634)

Return to the geometry-independent model of G1/G352. Use the elastic gap and finite-dimensional kernel: E=B+P_0 is a coercive bounded quadratic norm equivalent to V, with P_0 the squared Hilbert norm on ker B (or any fixed finite-rank positive form controlling the kernel). Let tau_j tend to infinity at a fixed strictly attainable target, and choose bounded-mass optimal soft duals nu_j on the weak unit ball with weak measure limit nu_h. G352 makes nu_h a hard optimum. The compactness of G gives integral G dnu_j -> integral G dnu_h. Because the dual objectives are exactly K(s,tau_j)=s integral G dnu_j-integral B dnu_j and tend to K_h(s), we obtain
$$
\boxed{\int E[u]\,d\nu_j\longrightarrow\int E[u]\,d\nu_h.}\tag{G369a}
$$
The P_0 part converges by finite rank. This upgrades mere weak field-measure convergence in a useful way. Choose an E-orthonormal Hilbert basis and the first M E-orthogonal projection P_M. Each finite projection energy integral converges by weak continuity of finitely many linear functionals. Subtract it from (G369a), and then let M->infinity:
$$
\lim_{M\to\infty}\limsup_{j\to\infty}\int\|(I-P_M)u\|_E^2d\nu_j=0.
$$
Consequently for EVERY bounded bilinear form Q_b on V, integral Q_b[u]dnu_j -> integral Q_b[u]dnu_h: approximate by Q_b[P_M u], use Cauchy–Schwarz with the uniformly bounded energy integral and the tail estimate, then pass the finite-dimensional limit. Equivalently the positive second-moment operators in the E Hilbert space converge in trace norm: truncate to P_M, estimate the off-diagonal trace norms by the square root of the product of diagonal trace masses (factor the positive covariance through its square root), and bound the tail block by its trace. This proves convergence of bounded quadratic mechanical work including membrane and bending strains; no strong convergence of individual mode representatives, fixed contact set, or uniqueness of hard dual is presumed. The statement applies along every weakly convergent bounded-mass dual subsequence, and the distance of these covariances to the hard optimal covariance set tends to zero by compactness. In particular products in G366 integrated against a smooth spatial test are bounded bilinear forms on V, and their integrals converge to the hard corrected exposure identity. For terms involving the normal measure use uniform convergence of the normal exposure in G352 and weak convergence of optimal primal measures; the product measures Phi_n,j xi_j converge weakly to Phi_h xi_h=xi_h on each joint cluster sequence. This justifies the soft-to-hard passage in G366 without a uniform measure bound on R_tau. It does not imply trace-norm convergence of arbitrary unbounded derivative observables or individual port reactions.

## 63. Scope after G369 (stage 635)

The proportional-eccentricity restriction is now removed for the exact hard distributional equilibrium of two plates. G364–G366 supply an energy-controlled distributed force, uniform corrected-moment regularity and a weak exposure reconstruction with an exact jump formula. G367 identifies the precise additional quantity Delta div(unaveraged slip) that prevents the stronger scalar structure theorem from following automatically, and gives effective rigidity and a sufficient regularity criterion for the arbitrary-eccentricity hard row/area decomposition. G368 extends the exact coupled local equations to co-oriented networks using incidence/eccentricity matrices and a pseudoinverse; contact representation and admissible local variations are essential. G369 establishes general strong convergence of quadratic dual work and justifies passing the weak reconstruction to the hard limit. The original finite-footprint hard constraint is retained; the pointwise-hard special case is distinguished, not substituted. The regularity of unaveraged slip divergence for the actual full overlap, finite physical transition load, sharp joint count/shear recovery, and folded geometry extension remain open. Symbolic algebra checked the single-edge effective rigidity and the one-dimensional product-rule specialization; no FE, full numerical run, fitted parameters, experiments or independent proof audit. Journal manuscript unchanged.

## 64. Exact nullspace of the full rectangular hard dictionary (G370; stage 636)

Retain the G364–G369 model with both active tangential directions, arbitrary constant isotropic plate coefficients and eccentricities, periodic longitudinal coordinate x in T_L, all transverse port centers in I=[a,b] with a<b, and fixed rectangular footprint half-widths h,c>0, 2h<L. Its full physical coverage J=[a-c,b+c] is strictly interior to the common overlap (fixed positive clearance). Both physical longitudinal edges remain free. The normal dictionary is the full T_L times I, and the hard tangential dictionary is the same; this is not the hard constraint at only the purchased normal ports. Use dA=dx/L dy and the no-half energy convention. Below the word bilateral means absence of unilateral normal contact (lambda=0), not a zero-gap constraint. In the unilateral case retain the G337 opening lift and finite contact measure. We do not impose pointwise hard slip.

Write t=v1-v2-e1 grad w1-e2 grad w2 in H¹ on the common overlap. For any longitudinal Fourier mode m, k_m=2 pi m/L, chi_m=sinc(k_m h), the hard constraint is precisely
$$
\chi_m\int_{y-c}^{y+c}t_m(Y)dY=0\quad (y\in I).
$$
Let O be the orthogonal longitudinal Fourier projection onto observable modes chi_m !=0 and P_0=I-O onto the invisible modes (P_0 in this section is not a rigid-mode form). If alpha=2h/L is irrational, O=I. If alpha=p/q in lowest terms, P_0=P_q-P_mean, where P_q is averaging the q shifts jL/q and P_mean is the full longitudinal mean. Hence both O and P_0 extend boundedly to each L^p, Sobolev space used below, and finite signed measures; there is no small-divisor inversion. In particular, the zero mode is observable.

Set T=2c, A_0=a-c, B_0=b+c. Differentiation of the moving integral in y gives (Ot)(x,y+T)=(Ot)(x,y) on A_0<y<B_0-T, in H¹. Conversely this periodicity and zero mean on the first period give the moving integral zero everywhere on I. Thus
$$
\boxed{Ot\text{ is the restriction to }J\text{ of an }H^1(\mathbb T_L\times\mathbb T_T)
\text{ field with zero transverse mean; }P_0t\text{ is unconstrained by averaging}.}\tag{G370}
$$
To see the extension, restrict to the first period and use equality of its two traces (which follows from the shift identity and H¹ continuity into L²_x); repeat by translation, including the final partial period. This applies even when b-a<T. For q=div t (scalar, distinct from the denominator q in the preceding rational-width sentence), Oq is the restriction of an L² periodic field with zero transverse mean, since both x differentiation and the periodic y derivative preserve this property. No smoothness of q follows from periodicity alone. Conversely the conclusion about q alone does not imply the entire vector hard constraint; G370 is the exact constraint on t.

## 65. Folded reaction equilibrium without a port multiplier (G371; stages 637–638)

Use the actual distributed hard reaction R in H^-1 from G364; its support in the common overlap is contained in T_L times J, because every membrane test supported outside that closed coverage is invisible. If a smooth relative membrane test is in the invisible longitudinal modes, it is hard-compatible everywhere. If it is observable and equals a smooth T-periodic field of zero transverse mean on J, it is also hard-compatible. Such tests extend into the physical overlap by a smooth cutoff identically one on a neighborhood of J; the clearance makes this possible. The latter cutoff is not applied inside J. By stationarity, their reaction work vanishes. Consequently P_0 R=0, and the distributional periodization of R onto T_L times T_T is independent of the transverse phase:
$$
\boxed{\mathfrak P_T R(x,z)=F(x),\qquad P_0F=0,\quad F\in H^{-1}(\mathbb T_L;\mathbb R^2).}\tag{G371a}
$$
Here periodization is the pushforward under y mod T after the extension by zero in the transverse coordinate (well-defined since R vanishes off the interior compact coverage); equivalently test against a smooth periodic function times the cutoff. The transverse-independent value is F=(1/T) times the pushforward integrating y, in the convention dx/L dz on the phase cylinder. Its H^-1_x bound follows by testing R against a vector x-function in H¹_x times the fixed cutoff. Annihilation of every zero-transverse-mean observable test and of all invisible tests proves the identity, including any reaction supported on the endpoints of J. In particular no assumption that R is a finite measure is used.

Partition the phase circle at the images of A_0 and B_0 (at most two points). On each open phase interval U the number n of transverse copies y_j(z)=z+jT in the interior of J is constant; use any local real phase coordinate and enumerate these copies. It is at least one. Write v_j(x,z)=v(x,y_j(z)) for fields, with the corresponding pullbacks for measures. Since Oq is periodic on J, its copies coincide. Periodization commutes with distributional differentiation, and on U the periodized div R is just the sum of its n copies. Set H_u=l1/D1-l2/D2, B_e=e1 l1/D1+e2 l2/D2, l_i=N_i w_i,xx, f=lambda-g xi_h as before, and S,zeta from G367. Use G367a, namely S div R=Delta q+zeta f-B_e. With C_F(x)=partial_x F_x(x) (F_x is the longitudinal component), we obtain the exact equations on U
$$
\boxed{
\begin{aligned}
\Delta (P_0 q_j)&=-\zeta P_0f_j+P_0 B_{e,j},\\
\Delta (Oq)_j&=\frac{S}{n}C_F-\frac{\zeta}{n}\sum_{k=1}^n O f_k+\frac1n\sum_{k=1}^n O B_{e,k}.
\end{aligned}}\tag{G371b}
$$
Here Delta=partial_x²+partial_z² in every translated sheet; C_F is transverse independent, has zero longitudinal mean, and belongs to H^-2_x. There are no additional seam terms on the OPEN phase intervals. No conclusion across a seam is made by these formulas, and the physical boundary conditions on the original plates are unchanged. This gives a direct evaluation of Delta q from the actual hard constraint, up to one transverse-independent longitudinal distribution determined by global equilibrium.

## 66. Closed phase-coupled flexibility, local gap regularity and exposure equation (G372–G373; stages 639–643)

On U define a projection \mathcal T on stacks of n functions of x (and by the same averaging on measures) by
$$
(\mathcal T v)_j=P_0 v_j+\frac1n\sum_{k=1}^n O v_k .
$$
It is the orthogonal projection in the direct-sum L²(dx/L) space onto all invisible modes plus the observable modes common to the n copies. Indeed P_0 O=0 and both longitudinal projections are self-adjoint idempotents; averaging the copy coordinates is another commuting orthogonal projection. Define
$$
J_*=\frac1{D_r}-\frac{\zeta^2}{S}=\frac1{D_{\rm eff}}>0,\qquad \kappa=\frac{\zeta^2}{S}\ge0,\qquad
\mathcal J=J_* I+\kappa\mathcal T .
$$
Substitute G371b into Delta²g=J_* f-H_u-(zeta/S)Delta q+(zeta/S)B_e (G367). In stack notation,
$$
\boxed{\Delta^2\mathbf g=\mathcal J\mathbf f+\mathbf L-\frac{\zeta}{n}C_F\mathbf1,\qquad
\mathbf L=-\mathbf H+\frac{\zeta}{S}(I-\mathcal T)\mathbf B_e.}\tag{G372a}
$$
Here L is L² on each phase patch; J is a constant bounded positive operator in x and copy coordinates, explicitly defined even at rational widths. Its inverse and exact spectral bounds are
$$
\boxed{\mathcal J^{-1}=D_{\rm eff}(I-\mathcal T)+D_r\mathcal T,\qquad
D_{\rm eff}^{-1}I\preceq\mathcal J\preceq D_r^{-1}I.}\tag{G372b}
$$
These identities follow by splitting into the two orthogonal projection spaces. They are a local phase-coupled constitutive flexibility for the actual averaged hard problem, not a replacement for the full structural eigenproblem. The unobserved longitudinal modes have the original relative rigidity D_r. Observable copies with zero sum have effective rigidity D_eff; their common mode has rigidity D_r. If n=1, T=I and the relative flexibility is exactly 1/D_r on this patch, still with the transverse-independent reaction term. No assertion that shear has no global effect follows.

Regularity: on any compact subinterval of U, solve the zero-longitudinal-mean periodic equation partial_x^4 v_F=-(zeta/n)C_F on T_L. Its Fourier series is v_F,m=-(zeta/n)C_F,m/k_m^4 for m!=0, zero for m=0. Since C_F is H^-2_x this is H²_x with a norm controlled by the original energy. View v_F as independent of z on each copy. Then Delta²(g_j-v_F) is a finite measure plus L² density, since T maps finite measures boundedly. The localized biharmonic fundamental-solution argument of G339 gives g_j-v_F in W^{3,p}_loc, 1<p<2, uniformly for bounded-energy critical fields with bounded normal and reaction mass on fixed compact phase subpatches. The x-only term v_F is C^{1,1/2} by the one-dimensional H² embedding (one may use any smaller Holder exponent). Thus g_j is C¹ locally and partial_z³g_j is L^p locally, although the full third x derivative of v_F need not be L^p. This is actual gap regularity for arbitrary eccentricity and the ORIGINAL averaged dictionary, away from the finitely many translated seam lines. The seam points of I comprise at most the intersections of I with A_0+T Z and B_0+T Z; they may carry atoms and require exterior matching for their weights.

For the hard optimal dual nu, let phi_j(z)=integral int_TL g_j(x,z)^2 dx/L dnu. We keep the G338 hard uniqueness and translation symmetry, so each copied normal force is g_j(x,z) dx/L eta_j(dz), where eta_j is the translate of the transverse optimal measure eta, extended by zero outside I. Let
$$
M_{jk}(z)=\int \langle e_j g_j(\cdot,z),\mathcal J(e_k g_k(\cdot,z))\rangle_{L²_x{}^n}d\nu(u).
$$
Here e_j inserts a function in copy j; M is a continuous symmetric matrix locally, by the uniform regularity or uniform H²-to-C^0 continuity of the fields on the original strip. Its key bound is
$$
\boxed{M(z)\succeq J_*\operatorname{diag}(\phi_1(z),\ldots,\phi_n(z)).}\tag{G373a}
$$
Indeed the quadratic form on a vector r is integral <(r_j g_j)_j,J(r_j g_j)_j>dnu. Define a vector of signed transverse contact-work measures by
$$
\Lambda_j(dz)=\int_{\mathcal H_t}\int_{\mathbb T_L}g_j(x,z)(\mathcal J\boldsymbol\lambda)_j(dx,dz)d\nu(u).
$$
The direct J_* term vanishes by local contact complementarity; the phase coupling term need not vanish. If the choice of contact reactions is not measurably parametrized, use instead the distributional difference obtained by subtracting the normal-force and lower-order terms in the equation below field by field; its uniformly bounded measure representation gives the same integrated signed measure through weak measurability of those terms. For a chosen measurable reaction one can use the displayed formula literally. There is no need to assume uniqueness of contact multipliers. In the bilateral case Lambda=0.

The exact longitudinally averaged exposure equations are
$$
\boxed{D_z^4\boldsymbol\phi=\mathbf F_{\rm reg}(z)dz-2M(z)\boldsymbol\eta+2\boldsymbol\Lambda.}\tag{G373b}
$$
For completeness F_reg,j is the integral over dual fields and x of
$$
8g_{j,z}g_{j,zzz}+6g_{j,zz}^2-4g_{j,xx}g_{j,zz}-2g_{j,xx}^2+2g_j L_j
$$
plus the density -(2zeta/n) integral <C_F,g_j(.,z)>_x dnu. The last duality is H^-2_x,H²_x, defined a.e. z, not the multiplication of arbitrary distributions. Derivation: differentiate g_j² four times in z, substitute G372a for Delta²g_j, and integrate the mixed and pure x derivatives against g_j by parts twice in x. To justify all steps, mollify locally in both coordinates, test in z by a compact smooth function and pass to the limit. H² convergence and uniform g convergence justify testing the measure loads; g_z converges uniformly locally (the x-only part has zero z derivative), g_zzz in L^p, the Hessian terms converge in L¹, and the transverse-independent C_F term pairs with L²_z H²_x convergence. Equivalently apply the weak H² product identity of G366. F_reg is locally L¹; in fact locally L^p_z for each 1<p<2: the regular part has third derivatives in L^p and second derivatives in all finite L^r (choose the local regularity exponent closer to two), and the x-only second derivative is L²_x independent of z; Cauchy–Schwarz in x bounds cross products. The C_F pairing is L²_z. Bounds are uniform on fixed compact phase subpatches for bounded-mass duals and fixed mechanical parameters, but not asserted uniform to the seams. With contact, measurability of Lambda in the weak sense follows directly from G373b before integration: its fieldwise pairing against smooth z-tests equals the other measurable expressions (C_F is linear in the membrane stress), and the uniform measure bound extends the pairing to continuous tests.

Since the RHS is a finite measure locally, each phi_j is C² with locally Lipschitz second derivative and BV third derivative on U. This statement now holds even for nonproportional eccentricity, for the original hard averaging and for both contact conventions on these open phase patches. It is stronger than G366's corrected-flux regularity but does not give global C² across seams.

## 67. Exclusion of singular continuous optimal normal mass by matrix positivity (G374; stages 644–647)

Assume first the bilateral problem (lambda=0), with strict feasibility, full hard dictionary and G338 uniqueness as above. No symmetry of material constants or proportionality of eccentricities is imposed. On each phase patch, eta_j is supported where phi_j=1 and within the allowed I in the original coordinate; phi_j<=1 on that allowed interval. Exclude the finitely many phases of allowed interval endpoints (a,b) as well as the coverage seams; for this rectangle those endpoint phases are A_0+c and B_0-c mod T, so at most four phase points total. They have no mass for any nonatomic measure. On the remaining open phase patches every copy is either entirely permitted or not permitted. Work on compact interior subintervals and exhaust them.

Let omega=sum_j eta_j^sc be the positive common singular continuous dominating measure of the copied normal measures; let r_j=d eta_j^sc/d omega>=0, sum r_j=1 omega-a.e. In each copy, all but countably many points of supp eta_j in the permitted interior are bilateral accumulation points. There phi_j'=phi_j''=0 and both traces of phi_j''' are zero, by the G341 Taylor argument. The diffuse BV derivative of phi_j''' gives zero mass to that level set of its precise representative (Ambrosio–Fusco–Pallara, Functions of Bounded Variation, Prop. 3.92). Hence the singular continuous part of D⁴phi_j vanishes on {r_j>0}, omega-a.e. In particular the density of D⁴phi_j with respect to omega is zero wherever r_j>0. From G373b with Lambda=0 and the absolute continuity of F_reg dz,
$$
(Mr)_j=0\quad\text{where }r_j>0,\qquad
0=r^T M r\ge J_*\sum_j\phi_j r_j²=J_*\sum_j r_j²>0
$$
if omega is nonzero. Here the equality phi_j=1 on r_j>0 is crucial; off-diagonal entries of M need not have any sign. This contradiction proves
$$
\boxed{\eta^{sc}=0,\qquad \eta=\rho(y)dy+\sum_j k_j\delta_{y_j}.}\tag{G374a}
$$
The finite excluded seam and endpoint phases cannot carry nonatomic mass, so exhaustion gives the global result on I. The density is nonnegative and L¹ globally, locally L^p, 1<p<2, away from the finite seam/endpoint set as follows also from G375. No global L^p bound near the seams, finite row count or actual support selection is proved. This extends G341 to arbitrary unequal plate stiffness and arbitrary eccentricities in the bilateral periodic rectangular case, without substituting a pointwise hard constraint.

For the unilateral problem the same proof gives an exact necessary balance, not a contradiction in general. Decompose Lambda relative to omega and put ell=dLambda/domega. On r_j>0 the equations imply (Mr)_j=ell_j; hence
$$
\boxed{r^T\ell=r^TMr\ge J_*\sum_j r_j²\ge J_*/n\quad\omega\text{-a.e.}}\tag{G374b}
$$
This is a necessary contact-mediated work condition for any singular continuous normal mass on a phase patch. In particular if the projection of every relevant contact measure to the transverse coordinate has no singular continuous part there (or more generally the coupling work Lambda has no singular continuous component), omega must vanish. More generally it suffices that r^T ell<=0. No such contact regularity or sign is presumed in the actual unilateral model. The direct contact work cancels but the coupled work g_j (T lambda)_j generally does not. Thus G374a is not yet an unconditional theorem for arbitrary-eccentricity unilateral contact.

## 68. Closed active-set density and atomic recovery; forest extension (G375; stages 648–650)

Under the bilateral hypotheses of G374, on an open phase patch let \mathcal A(z)={j:rho_j(z)>0} at Lebesgue-a.e. point, where rho_j are the copied densities. BV locality as above gives D⁴phi_j's absolutely continuous density zero almost everywhere on this set. The matrix M_AA is positive definite with eigenvalues >=J_*, because all corresponding phi_j=1. The exact local density law is
$$
\boxed{\boldsymbol\rho_{\mathcal A}=\tfrac12 M_{\mathcal A\mathcal A}^{-1}(\mathbf F_{\rm reg})_{\mathcal A},\qquad \rho_j=0\ (j\notin\mathcal A).}\tag{G375a}
$$
This implies the local L^p bound for rho on compact phase subpatches. Likewise at any phase z_0 not excluded as a seam or endpoint, let \mathcal B index the copies carrying positive atomic weights k_j. If Delta_3 phi_j=phi_j'''(z_0+)-phi_j'''(z_0-), then from G373b
$$
\boxed{\mathbf k_{\mathcal B}=-\tfrac12 M_{\mathcal B\mathcal B}(z_0)^{-1}(\Delta_3\boldsymbol\phi)_{\mathcal B}.}\tag{G375b}
$$
The full jump equations also hold on the inactive copies, which can exhibit jumps due to the coupled forces. In the presence of contact replace F_reg by F_reg+2 Lambda_ac density in the density formula and Delta_3 phi by Delta_3 phi-2 Lambda({z_0}) in the atomic formula; the formulas apply on the specified active sets independently of whether a singular continuous component is present. These are inverse reconstruction identities given the actual dual fields, not a finite-dimensional solution of their global optimization. Normal measure positivity and full feasibility remain essential.

The same phase mechanism and bilateral no-singular-continuous theorem extend to a co-oriented forest of n_p parallel plates on a common open overlap with independent membrane edge tests G344, a common periodic longitudinal coordinate, common fixed rectangular footprint and common full hard port interval I on every edge. Different stiffnesses, prestresses and arbitrary constant signed eccentricity matrix E are allowed. Use the A,D,C matrices of G368; normal measures and gaps are edge labelled. The entire union of footprints must have interior clearance and the full hard variation/strict reference hypotheses must hold. For a forest S_m is SPD and distributed edge forces R=A^dagger div Sigma exist in H^-1. Independent membrane tests via a constant right inverse of A^T establish G371a for every edge. Normal gaps on each edge can be tested independently using G344, so G338 gives unique hard measures, all longitudinally invariant. Put
$$
J_{\rm base}=A^TD^{-1}A,\quad K_c=A^TD^{-1}E S_m^{-1}E^TD^{-1}A,\quad J_m=J_{\rm base}-K_c\succ0 .
$$
Let the phase projection T act identically on each edge. From G368 and the same periodization of S_m r=Delta q+E^TD^{-1}(A f-l), the stack normal-load coefficient is
$$
\boxed{\mathcal J_{\rm net}=J_m(I-\mathcal T)+J_{\rm base}\mathcal T,\qquad
\mathcal J_{\rm net}^{-1}=J_m^{-1}(I-\mathcal T)+J_{\rm base}^{-1}\mathcal T.}\tag{G375c}
$$
Matrices act on the edge coordinate, commuting with T. Explicit lower-order term is -A^TD^-1 l+A^TD^-1 E S_m^-1(I-T)E^TD^-1 l; the transverse-independent distribution is -(1/n)A^TD^-1 E C_F, with n the number of phase copies, and C_F=partial_x of the vector of periodized longitudinal edge forces. To verify, sum the observable equation for Delta q on U: its common copy equals S_m C_F/n - (1/n)sum O E^TD^-1(A f-l). In the invisible modes r=0 gives Delta q=-P_0 E^TD^-1(A f-l). Substitute into G368. This is exactly the single-edge G372 calculation with commuting constant matrices. Positivity bound is \mathcal J_net >=lambda_min(J_m) I, since K_c>=0. The x-only particular solution is constructed componentwise as above, yielding the same local exposure identity and regularity per edge and copy. Define M on the combined edge-copy index by the Gram formula of G373a; M>=lambda_min(J_m) diag(phi). Apply the G374 proof with omega the sum of all edge-copy singular continuous measures. Therefore every labelled hard optimal normal measure in this bilateral forest class has only row atoms and an absolutely continuous component; the density/jump formulas G375a,b use the enlarged Gram matrix. For unilateral contact the corresponding necessary balance G374b holds with J_* replaced by lambda_min(J_m) and n replaced by the total number of edge-copy coordinates. Cyclic graphs, unequal footprint periods or different port intervals do not automatically admit this common-phase projection; G368 remains the general local identity but the present positivity and regularity proof does not silently extend to those cases. Folded normals also need their own kinematics.

## 69. Status after G375 (stage 651)

G370 solves the exact rectangular averaging nullspace. G371 obtains periodized force equilibrium and evaluates the slip-divergence term on phase patches without inverting small Fourier multipliers or requiring a bounded port-force representation. G372–G373 give a closed positive phase-coupled flexibility and exposure equation, with local C² transverse exposure for arbitrary eccentricity away from finitely many seams. G374 closes the no-singular-continuous theorem for the bilateral periodic rectangular parallel-plate problem, and gives an exact necessary cross-contact-work condition in the unilateral problem. G375 supplies coupled density and atomic jump inversions and the common-footprint co-oriented forest extension. No claim of universal row count, physical transition load, uniform regularity across phase seams, sharp joint count/shear law or arbitrary-eccentricity unilateral no-Cantor theorem. The remaining contact-work obstruction is explicit. The existing equal/proportional eccentricity unilateral G341/G360 is unchanged. Proof uses exact translation identities, Hilbert projections, the existing measure-potential argument and standard BV diffuse locality (background https://doi.org/10.1093/oso/9780198502456.003.0003). No FE, full numerical execution, fitted data, experimental or independent mathematical validation; journal manuscript unchanged.

## 70. Exact diffuse reconstruction with unilateral contact (G376; stages 652–654)

Retain G370–G375, in particular the actual full averaged rectangular hard dictionary, constant co-oriented isotropic plates, both tangential directions, fixed interior clearance, prescribed prestress, no-half energy convention and periodic longitudinal coordinate. Work on the open phase patches of G373, further excluding the finitely many permitted endpoint phases, so each copied port is entirely permitted or entirely unpermitted. The unilateral contact is homogeneous, frictionless, initially touching. A hard optimum is attained with a bounded-mass hard optimal dual under the strict-reference assumptions of G329. The statements below do not assume a finite number of longitudinal Fourier modes, pointwise hard slip, or a finite number of normal rows. The general full-field model with finite linear normal/shear springs is unchanged.

For two plates or the common-footprint forest, let m_0>0 denote the flexibility lower bound (J_* for two plates and lambda_min(J_m) for the forest). On a phase patch the exact G373b equation holds:
$$
D^4\boldsymbol\phi=\mathbf F_{\rm reg}dz-2M\boldsymbol\eta+2\boldsymbol\Lambda,\qquad
M\succeq m_0\operatorname{diag}(\phi_j).
$$
Use diff to denote the entire nonatomic part of a finite measure, i.e. its absolutely continuous and singular continuous parts, and sc for the singular continuous part alone. For a signed measure take the same decomposition componentwise. Define S_j={z:phi_j(z)=1} on the permitted portion only and let S_j^b be its bilateral accumulation set, restricted to S_j. This removes at most countably many points of S_j. Because phi<=1 on permitted intervals, G341's Taylor argument yields phi'=phi''=0 and both traces of phi''' zero at these points. Standard diffuse BV locality (AFP, Prop. 3.92, chapter DOI 10.1093/oso/9780198502456.003.0003) implies the restriction of (D^4 phi_j)^diff to S_j^b is zero. Every nonatomic eta_j is supported on S_j^b.

For a fixed compact phase subpatch, set theta=dz+sum_j |Lambda_j|^diff; all measures are restricted to the subpatch. First show that eta_j^diff << theta. Let omega=sum_j eta_j^diff and decompose omega into its part singular to theta and its absolutely continuous part. On a theta-null set supporting that singular part, write r_j=d eta_j^diff/d omega, r_j>=0, sum r_j=1 omega-a.e. Taking measure densities of G373b on S_j^b, where r_j>0, gives (M r)_j=0. Multiplying by r_j and summing contradicts r^T M r >=m_0 sum r_j²>0. Hence the singular-to-theta part is zero. Now at theta-a.e. point define the active set A(z)={j:z in S_j^b}; this set can contain components with zero density. Taking theta densities on every such set, with zero normal densities outside A, gives
$$
\boxed{\eta_j^{\rm diff}\ll\theta,\qquad
\frac{d\boldsymbol\eta_{\mathcal A}^{\rm diff}}{d\theta}
=M_{\mathcal A\mathcal A}^{-1}\left[
\tfrac12(\mathbf F_{\rm reg})_{\mathcal A}\frac{dz}{d\theta}
+\frac{d\boldsymbol\Lambda_{\mathcal A}^{\rm diff}}{d\theta}\right].}\tag{G376}
$$
The inverse exists because phi_j=1 on A. The inactive vector is zero, and an empty A needs no inverse. This uses the full saturated accumulation set, not a guessed active contact configuration. The formula is exact for the actual dual and contact work, not sufficient by itself to determine those fields. In particular eta^sc is absolutely continuous with respect to sum |Lambda_j|^sc; on the singular part only the contact-work term remains. A negative component in a proposed reconstructed positive measure invalidates the proposed certificate. These arguments exhaust all open patches; the excluded finite phase points can carry atoms only.

## 71. Quantitative singular-contact transfer and a complete uncoupled-region result (G377; stages 655–657)

For the single two-plate interface, retain the notation J_*=1/D_eff, kappa=zeta²/S and T for the phase projection of G372. Let nu be the common bounded-mass optimal dual, and choose G_max as a uniform bound on the absolute gap on the coverage J over its unit-ball fields (Sobolev embedding); g>=0 there. Define the positive transverse contact measure
$$
\beta(E)=\int\sum_{j=1}^n \lambda_{j,u}(\mathbb T_L\times E)d\nu(u)
$$
on a phase patch. The individual reaction on the open overlap is unique as a distribution: for any smooth compactly supported prescribed gap psi choose delta w1=psi and delta v1=e1 grad psi, all other components zero; this is a hard-compatible gap lift. Its work determines the reaction pairing against psi, so local positive reactions agree. Weak measurability follows from the bounded bilinear work on these fixed lifts and the uniform mass bound; extend to continuous tests and then Borel sets. Thus beta is well-defined without imposing measurable selection of boundary multipliers. If there is an admissible constant opening r0 with B(r0,u)=G(r0,u)=0, as in the free/periodic reference, the total physical reaction mass is int g dxi_h by the contact extension; hence
$$
\int\lambda_u(\overline D_c)d\nu(u)
=\int_P\int g_p(u)d\nu\,d\xi_h
\le \sqrt{\nu(U)}K_h .
$$
This global upper bound holds under the stated zero-elastic/geometric-work opening condition; the local construction and estimates need only the uniform reaction mass bound of G364. Do not confuse the aggregate beta^sc with the integral of the individual singular components; their Lebesgue decompositions need not commute.

For any Borel phase set, self-adjointness of T under longitudinal measure/function pairing gives
$$
\sum_j\int r_j\,d\Lambda_j
=\kappa\int\sum_j\int_{\mathbb T_L}
[\mathcal T(r g)]_j\,d\lambda_{j,u}\,d\nu(u)
$$
when r_j(z) are bounded real measurable tests (include the indicator of that set). The direct J_* term is zero by g_j lambda_j=0. Both sides are defined first for continuous tests and then by bounded Borel integration. Since the projection acts only in x and the copy index at fixed phase, its action preserves support in z. Uniform sup norm bounds on T imply each Lambda_j << beta. Consequently G376 implies omega=sum eta_j^sc << beta^sc. For omega-a.e. write r_j=d eta_j^sc/d omega, sum r_j=1, r_j>=0. The exact G374b equality gives the lower bound J_*/n times omega in the paired contact identity.

If alpha=2h/L is irrational, T(rg)_j=(1/n)sum_k r_k g_k, so at every contact point it is between zero and G_max/n. Thus, as positive measures on a fixed open phase patch,
$$
\boxed{\omega\le \frac{\kappa G_{\max}}{J_*}\,\beta^{\rm sc}.}\tag{G377a}
$$
For clarity, integrate the G374b bound on any Borel subset of a null, nonatomic carrier of omega, and use the displayed contact identity with its r; extend r by zero elsewhere. Since omega<<beta^sc, the right-hand bound may be restricted to the singular continuous part of beta. If the longitudinal width is rational, P_0=P_q-P_mean and O=I-P_0. For a nonnegative r_j g_j bounded by r_j G_max, |P_0(r_jg_j)|<=r_j G_max and |O(r_jg_j)|<=2r_j G_max. Therefore |T(rg)_j|<=G_max(1+2/n) and the same proof gives the (not claimed sharp) bound
$$
\boxed{\omega\le \frac{\kappa G_{\max}(n+2)}{J_*}\,\beta^{\rm sc}.}\tag{G377b}
$$
These are domination of transverse measures, not just total mass estimates. At kappa=0 the contact term vanishes exactly as before. The bounds give no contradiction when beta has nonzero singular continuous mass; no sign condition is silently assumed. They localize any singular normal design to a singular transverse contact reaction and quantify its maximum mass. For a global estimate sum the disjoint phase patches, using the largest applicable constant and the global contact mass bound when available.

There is a stronger statement where n=1: T=I for every longitudinal width, so J=(1/D_r)I and Lambda=0 by local contact complementarity. Thus eta^sc=0 on every permitted region with only one covered transverse copy. This conclusion does NOT require proportional eccentricity or vanishing contact reaction. In particular let w=b-a be the width of the permitted center interval. In coordinates with A_0=a-c at phase zero, J has length T+w, T=2c. If 0<w<=c, I=[c,c+w] lies in the one-copy phase interval (w,T), except possibly its endpoints. All excluded endpoints/seams are finite and cannot carry nonatomic mass. Hence
$$
\boxed{0<b-a\le c\ \Longrightarrow\ 
\eta=\rho\,dy+\sum_j k_j\delta_{y_j}
\quad\text{for the original unilateral two-plate averaged hard problem}.}\tag{G377c}
$$
Both physical plate edges remain free and the center/footprint clearance is still required. This is a theorem for this width regime, not an assumption imposed on the general model. For larger permitted widths the same conclusion holds locally in every one-copy phase region, and G376/G377a,b cover the other regions.

## 72. Phase seam atom recovery without unproved classical traces (G378; stages 658–659)

Retain the two-plate physical class of G366 with arbitrary eccentricities, and the full periodic hard dictionary (rectangular for comparison with G370). The corrected relative moment m_g=D_r Delta g+gamma C_1 div v_1 has local W^{1,p}, p<2, uniformly on the whole physical interior neighborhood of I, independently of phase seams. In G366 let b_0=m'-j be the global transverse BV flux, m=<Delta Phi+2a int g d_1 dnu>, a=gamma C_1/D_r. Using Delta(g²)=2g Delta g+2|grad g|² and the definitions of j and m_g, integration by parts in x gives the explicit first-derivative expression
$$
\boxed{
b_0(y)=\frac{2}{D_r}\int\left\langle
g\,\partial_y m_g-g_y m_g\right\rangle_x d\nu
+8\int\langle g_x g_{xy}\rangle_x d\nu .}\tag{G378a}
$$
Indeed m=(2/D_r)int<g m_g>dnu+2int<|grad g|²>dnu. Subtract j= int<8 g_y Delta g+4a d_1 g_y>dnu from m', use m_g/D_r=Delta g+a d_1, and use <g_y g_xx>=-<g_x g_xy>. Every product is locally L¹, the product differentiation follows by mollification in H² and W^{1,p} (g is continuous and bounded, grad g is in every finite L^r, m_g in L²); hence the identity holds distributionally and a.e. The BV representative is supplied by G366b, not by an assumed classical trace of each product.

For every y_0 in I, including all phase seams and permitted endpoints,
$$
\boxed{k(y_0)=\eta(\{y_0\})=\frac{D_r}{2}
\lim_{\epsilon\downarrow0}\left[
\frac1\epsilon\int_{y_0-\epsilon}^{y_0}b_0(y)dy-
\frac1\epsilon\int_{y_0}^{y_0+\epsilon}b_0(y)dy\right].}\tag{G378b}
$$
The limits exist by BV one-sided traces, taken inside the larger physical interior neighborhood, and the formula follows from Db_0=f_0 dy-2 eta/D_r. No classical fourth derivative or global C² regularity across seams is required. It is an exact seam reconstruction in terms of the full bending and membrane fields; it does not determine those fields, nor prove additional seam smoothness. The equation also implies m is W^{1,p} locally with derivative b_0+j, so m has a continuous representative across a seam. This continuity is for the corrected exposure moment, not necessarily phi''. All weights from G375b on ordinary phase patches must agree with this global formula. No half-energy or per-period factor is introduced.

## 73. Cyclic phase equilibrium on the mechanically effective quotient (G379; stages 660–662)

Extend G375c to a finite co-oriented parallel graph with cycles, common open overlap, constant A,E,D,C as in G368, common fixed rectangular footprint, both shear directions active, identical full allowed interval I on every labelled edge, and periodic longitudinal coordinate. Assume the full hard problem is strictly attainable and has the contact representation of G368 (automatic in the bilateral problem with lambda=0; in unilateral contact it requires the stated positive-opening lift or another proof). A translation-invariant optimal normal measure exists on each labelled edge by averaging an arbitrary continuous optimum over x (feasibility is convex, mass invariant). We select such an optimum; do not infer cyclic uniqueness or invariance of all optima from the forest argument. All critical fields remain full fields.

Use G368 to construct r, a vector of force-divergence distributions, chosen orthogonal in edge coordinates to ker S_m=ker A intersect ker E:
$$
D\Delta^2 w+l+E r=A f,\qquad C\Delta d=A r,\quad
S_m r=\Delta q+E^TD^{-1}(A f-l).
$$
This r is locally H^-2 with energy and finite normal/contact mass bounds: G368's constant matrix construction uses D Delta²w, membrane derivatives, L² l and finite measures (H² in two dimensions embeds continuously in C^0 on compact patches). It is uniquely specified by Ar and Er on the effective quotient. Outside the union of closed footprints, arbitrary compact bending and membrane variations are hard-compatible. They imply Ar=Er=0 there, so this representative is zero. Its support is thus compact in transverse physical interior J. It is not asserted to be the divergence of an actual bounded edge-force multiplier for cyclic edges.

For arbitrary invisible smooth bending and membrane tests, the averaged slip increments vanish. After subtracting the contact work, stationarity and the equilibrium equations imply P_0 Ar=P_0 Er=0; hence P_0 r=0 in the effective quotient. More explicitly for Ar use a pure membrane variation grad psi in each component (the work is int Sigma:Hess psi=<C Delta d,psi>); for Er use a pure bending test psi. For observable tests choose smooth functions of x and phase, T-periodic in y on a neighborhood of J, of zero transverse mean. Grad psi and the derivatives of psi retain zero transverse mean and periodicity, so these pure membrane-gradient or pure bending variations are hard-compatible by G370. Extend by a cutoff identically one on a neighborhood of J, as in G371. Consequently the periodizations of Ar and Er annihilate all such zero-mean tests and are independent of transverse phase. Injectivity of [A;E] on (ker S_m)^perp now yields
$$
\boxed{\mathfrak P_T r=\mathbf C_F(x),\qquad P_0\mathbf C_F=0,\quad
\mathbf C_F\in H^{-2}(\mathbb T_L;\mathbb R^m).}\tag{G379a}
$$
Here m is the number of graph edges; the phase copy number is n. This proof needs no independent edge variation on a cycle. The transverse mean in G379a is not presumed zero in x. The quotient reaction may include cycle stresses.

Apply the projection T of G372 to each edge, commuting with the constant edge matrices. The copied Oq coincide by the actual hard dictionary. Periodizing the S_m equation on each open phase patch and using invisible reaction zero gives
$$
\Delta\mathbf q=\frac1n S_m\mathbf C_F\mathbf1
-\mathcal T E^TD^{-1}(A\mathbf f-\mathbf l).
$$
Substitute into G368:
$$
\boxed{\begin{aligned}
\Delta^2\mathbf g&=\mathcal J_{\rm cyc}\mathbf f+\mathbf L
-\frac1n A^TD^{-1}E\mathbf C_F\mathbf1,\\
\mathcal J_{\rm cyc}&=J_m(I-\mathcal T)+J_{\rm base}\mathcal T,\\
J_{\rm base}&=A^TD^{-1}A,\quad
J_m=J_{\rm base}-A^TD^{-1}E S_m^\dagger E^TD^{-1}A,\\
\mathbf L&=-A^TD^{-1}\mathbf l+
 A^TD^{-1}E S_m^\dagger(I-\mathcal T)E^TD^{-1}\mathbf l .
\end{aligned}}\tag{G379b}
$$
S_m^dagger S_m acts as identity on C_F because r was chosen in the effective quotient. The operators are positive semidefinite, not necessarily invertible, and the exact inverse on the effective subspace is the Moore–Penrose inverse
$$
\boxed{\mathcal J_{\rm cyc}^{\dagger}
=J_m^\dagger(I-\mathcal T)+J_{\rm base}^\dagger\mathcal T.}\tag{G379c}
$$
This follows by orthogonally splitting the projection and the finite edge matrices. No inversion of a small Fourier multiplier is used.

The same local regularity and exposure identity as G373 apply to any selected translation-invariant optimum: the coefficient maps finite measures boundedly, L is L², the x-dependent term is H^-2_x and independent of z. For its nonzero longitudinal frequencies solve partial_x^4 v_F=the corresponding term by division by k_m^4, giving an H²_x field independent of z. For its longitudinal mean use a constant vector times z^4/24 as a local particular solution. The remaining field satisfies a biharmonic measure equation, giving W^{3,p} locally for p<2. Consequently the G373 exposure product argument gives C² transverse exposures with BV third derivatives on each compact open patch and locally L¹ regular residual (indeed L^p, p<2 as in G373). The additional polynomial is smooth, and the x-only distribution pairs with H²_x traces a.e. z. The Gram matrix M now uses the combined edge-copy index and J_cyc. These statements preserve all compatibility constraints and the original free physical edge conditions.

## 74. Positive normal loads cannot disappear into the cyclic kernel (G380; stages 663–665)

The essential additional fact is the compatibility of actual gaps with the effective flexibility. Set P_c=I-A^T(AA^T)^dagger A, W_c=ker(P_c E^T) as in G344. Let psi=P_c E^T w. Since P_c A^T=0,
$$
P_c O t^{(y)}=-\partial_y O\psi .
$$
By G370, the left side is periodic in y on J with zero integral over any complete transverse period. Therefore O psi(y+T)=O psi(y) whenever both copies are in J, as an H² trace identity. Thus (I-T)w belongs to W_c in component coordinates at every phase where the copies are defined (with equality a.e. in x, extended to traces by H² regularity). This uses only actual averaged shear compatibility, not unaveraged zero slip. Also g=A^T w.

Recall from G368 that
$$
\ker J_m=\{h:\exists y,\ Ay=0,\ Ah=Ey\},\qquad
\ker J_{\rm base}=\ker A .
$$
For any h in ker J_m and w_c in W_c, <A^T w_c,h>=<w_c,E y>=0, since y in ker A and P_c E^T w_c=0. Hence the difference-observable part of g is in ran J_m, and its T-projected part is in ran J_base. It follows that on the x/copy/edge Hilbert space, for each actual hard field and phase,
$$
\boxed{\mathbf g\in\operatorname{ran}\mathcal J_{\rm cyc}.}\tag{G380a}
$$
The range is closed because the two constant finite matrices act on complementary orthogonal projection spaces. Let j_+ be the smallest strictly positive eigenvalue among J_m and J_base, ignoring a matrix with no positive eigenvalues; a nontrivial graph has J_base nonzero. Let P_J=J_cyc^dagger J_cyc. Then J_cyc>=j_+ P_J. For a real vector r on the combined edge-copy indices, define h=(r_i g_i)_i. At each phase integrate the Hilbert-space identity <g,h>=<g,P_J h> over the dual:
$$
\sum_i r_i\phi_i=\int\langle \mathbf g,P_J h\rangle d\nu,\quad
r^T M r=\int\langle h,\mathcal J_{\rm cyc}h\rangle d\nu .
$$
Cauchy–Schwarz, including integration over the dual, proves
$$
\boxed{
r^T M r\ge j_+\frac{(\sum_i r_i\phi_i)^2}{\sum_i\phi_i}
}\tag{G380b}
$$
whenever the denominator is positive; if it is zero all these gap observations vanish and the bound is interpreted as zero. This holds for signed r, but gives strict positivity on nonnegative nonzero vectors supported on saturated indices even if M is singular. On such indices phi_i=1; for a probability vector r the bound is >=j_+/C_phi, with C_phi a uniform finite upper bound for sum phi_i on the phase patch. C_phi follows from the energy embedding, finite number of copies and finite dual mass; some copies are outside the allowed port interval and their phi need not be <=1. This is a mechanical compatibility bound, not full positive definiteness of M. It replaces the forest coercivity step without a graph-tree restriction.

## 75. Cyclic bilateral structure and measure/weight reconstruction (G381; stages 666–668)

Under G379–G380 with lambda=0, select a translation-invariant hard optimum as described. Let omega=sum eta_i^sc in a phase patch and r_i=d eta_i^sc/d omega. As in G374, diffuse BV locality on saturated bilateral accumulation sets and the exact exposure equation give (M r)_i=0 wherever r_i>0. Then r^T M r=0. But sum r_i phi_i=1 and G380b gives r^T M r>=j_+/C_phi>0. This contradiction excludes every nonzero omega. Exhaust open patches and omit their finitely many boundary phases, which carry no nonatomic mass. We have proved
$$
\boxed{
\text{Every longitudinally invariant hard optimum in this bilateral cyclic/forest class has }
\eta_e=\rho_e(y)dy+\sum_j k_{e,j}\delta_{y_{e,j}}
\text{ on each labelled edge}.}\tag{G381a}
$$
At least one such optimum exists by convex averaging. It is not a theorem that every noninvariant optimum has this representation, nor that the optimum on a cyclic graph is unique. Arbitrary moduli, independent eccentricities and prescribed longitudinal resultants are allowed within the stated co-oriented constant-coefficient common-footprint class. No proportional eccentricity or pointwise hard slip assumption. In unilateral contact, G380b yields instead the necessary condition r^T ell=r^T M r>=j_+/C_phi for the singular contact density ell of G374. Under the G368 contact representation, the absolute continuity of diffuse normal measures relative to dz+sum |Lambda_i|^diff in G376 also follows with this same probability-vector contradiction. The cross-contact term itself is not eliminated.

For an active set A of positive diffuse or atomic weights, the corresponding linear reconstruction is M_AA x=b (b is half the regular forcing plus contact density, or minus half the third-derivative jump plus contact atom, in the appropriate measure convention of G375/G376). Here M_AA may be singular. Since an actual optimal field and measures solve it, b belongs to its range. All algebraic solutions are
$$
\boxed{x=M_{\mathcal A\mathcal A}^\dagger b+z,\qquad z\in\ker M_{\mathcal A\mathcal A},\quad x\ge0.}\tag{G381b}
$$
The inactive equations, saturation, global positivity and full structural feasibility must still hold. Crucially G380b gives sum z_i=0 for each kernel vector on saturated indices, so the total weight on this phase/active set is uniquely recovered even if individual labelled weights are not:
$$
\boxed{\mathbf1^T x=\mathbf1^T M_{\mathcal A\mathcal A}^\dagger b.}\tag{G381c}
$$
This mass identification is for a fixed actual certificate and fixed active set; it is not uniqueness of global designs. For the non-atomic reconstruction use the theta of G376 and the full saturated bilateral accumulation set, so the formula holds theta-a.e. In the bilateral case theta=dz, and the density is locally L^p on phase patches even without a lower bound on the positive eigenvalues of M_AA itself: dot Mx=b with x>=0 to obtain j_+ (sum x)^2/C_phi<=x^T b<=||b||_infty sum x. Thus sum x<=C_phi||b||_infty/j_+ for nonzero x. No global L^p bound near phase seams is inferred.

## 76. Status after G381 (stage 669)

G376–G377 give exact diffuse reconstruction with contact, domination of singular continuous normal mass by the singular transverse contact reaction, and unconditional exclusion of singular continuous mass in the one-copy phase region (in particular for the full interval b-a<=c, arbitrary eccentricities and unilateral contact). The unrestricted unilateral cross-contact regularity problem is not solved. G378 gives a global exact corrected flux and seam atom formula for two plates, without an unjustified classical trace at seams. G379–G381 extend the phase-coupled equilibrium and bilateral row/area decomposition to cyclic co-oriented graphs with common rectangular footprints: the cyclic flexibility is semidefinite, but actual hard gaps are in its range and positive saturated loads obey a coercive mass bound. Invariant optima exist, not necessarily unique; pseudoinverse reconstruction identifies total active weight for a fixed certificate. General folded normals, distinct footprints, actual physical transition loads and sharp finite-count/shear rates remain open. The proof uses exact virtual work, finite-dimensional range/kernel algebra, the G339 measure-potential argument and BV locality; no full numerical computation, FE, fit, experiment or independent mathematical audit. Journal manuscript unchanged.

## 77. Improved contact transfer constant (G382; stage 670)

Retain the single-interface, arbitrary-eccentricity unilateral periodic rectangular class of G370–G377, including full hard shear dictionary, fixed interior clearance and a strictly attainable target. For this sharpening take irrational longitudinal footprint fraction, so the phase projection T is the common-copy average with no invisible longitudinal modes. All notation is as in G377: J_*=1/D_eff, kappa=zeta²/S, G_max the uniform absolute gap bound over unit-ball dual fields, beta the aggregate transverse positive contact reaction and omega=sum eta_j^sc on an open phase patch with n covered copies. The aggregate beta^sc is its own Lebesgue decomposition, not the average of individual decompositions. Use r_j=d eta_j^sc/d omega, r>=0, sum r=1. At a contact point of copy j, g_j=0. Therefore for the work test h_i=r_i g_i,
$$
0\le(\mathcal T h)_j\le \frac{G_{\max}}n(1-r_j),\qquad r^TMr\ge J_*\sum_i r_i².
$$
On an omega carrier, the exact contact identity G374b/G377, applied with Borel tests r divided by sum r_i² (bounded away from zero), gives
$$
\omega\le \frac{\kappa G_{\max}}{J_*}\,
\max_{r\in\Delta_n,j}\frac{1-r_j}{n\sum_i r_i²}\,\beta^{sc}.
$$
For n=1 this is zero. For n>=2, put b=1-r_j; the sum of squares is minimized at equal remaining coordinates, and the scalar ratio is b/[n((1-b)²+b²/(n-1))]. Its derivative has the sign of 1-n b²/(n-1); the maximum is attained at b=sqrt((n-1)/n). Thus
$$
\boxed{\omega\le c_n G_{\max}(D_{\rm eff}/D_r-1)\beta^{sc},\quad
c_1=0,\quad c_n=\tfrac12\sqrt{(n-1)/n}(1+\sqrt{(n-1)/n}).}\tag{G382}
$$
This is a sharp algebraic improvement of this particular estimate, not a sharp constant for an actual plate solution. The corresponding values for n=2,3,4,10 are about 0.6036,0.7416,0.8080,0.9243. Rational longitudinal widths retain G377b. The general multi-copy unilateral exclusion is NOT established: beta^sc may not be discarded without a further mechanical regularity theorem. The remaining sections give a geometry-independent spectral route which does not require transverse contact regularity or an exposure PDE.

## 78. Objective spatial port construction for arbitrary panel orientations (G383; stages 671–673)

This extends, rather than replaces, the folded-wall kinematics already in GENERAL_SPECTRAL_CONTROL §10/G15. Take a finite set of bounded planar Kirchhoff–Love panels with reference charts X_i(y)=o_i+E_i y, E_i a 3-by-2 isometry with oriented normal n_i, and fields v_i in H¹(Omega_i;R²), w_i in H²(Omega_i). The signed thickness coordinate r gives the global displacement
$$
U_i(y,r)=E_i v_i(y)+n_i w_i(y)-r E_i\nabla w_i(y).
$$
Use actual closed linear support and fold constraints on these fields, including compatible displacement traces and specified rotation relations. No artificial edges, predetermined buckling waves, equal moduli or parallel normals. In particular the reference two plates keep both longitudinal edges free and strictly interior connectors. Independent walls may have arbitrary spatial orientations. Positive membrane and bending forms, together with Korn and second-order Poincare modulo their finite-dimensional kernels, give the elastic gap on the closed compatible subspace as in §10. Check rigid kernels for the actual supports. The geometric form G is prescribed, nonnegative and compact in the energy metric (e.g. bounded compressive resultants acting on transverse gradients); no design-dependent prestate claim. Let H be the actual closed convex homogeneous admissible cone, e.g. the initial-touching frictionless nonpenetration constraints given by bounded gap maps and positive tests. This includes an H¹ contribution to an inclined gap defined a.e., not necessarily pointwise continuous.

At each port p between panels i and j, prescribe physically matched material/offset coordinates or a justified reference transport to a common comparison location. For actual finite footprints, use normalized L² averaging kernels with bounded pullbacks and norm-continuous observation dependence on the compact port dictionary; for example translated internal footprints of fixed positive area. Define relative displacement d_p as the difference of the two averaged global displacements. Let (a_p,b_p,c_p) be the orthonormal connector frame, a_p the normal channel and b_p,c_p the tangential channels. For nonnegative fixed directional coefficients r_n,r_1,r_2, per unit cost and finite tau>=0 put
$$
\boxed{
C_{p,\tau}u=\operatorname{diag}(\sqrt{r_n},\sqrt{\tau r_1},\sqrt{\tau r_2})
[a_p\ b_p\ c_p]^T d_p(u).}\tag{G383a}
$$
The actual force components are k_n times gap and k_t times slip, with k_n=k r_n, k_tj=k tau r_j for purchased mass k. Equivalently the global translational spring tensor is
$$
\boxed{K_p=k[r_n a_pa_p^T+\tau r_1 b_pb_p^T+\tau r_2 c_pc_p^T].}\tag{G383b}
$$
Virtual work follows by polarization of k|C_{p,tau}u|² in the established no-half form; physical forces are conjugate to the displacement jump. A common orthogonal rotation of frames and displacements leaves these energies unchanged. No independent rotational spring or nonlinear shear law. For the co-oriented parallel reference the normal channel is the gap w1-w2 (a point normal observation is legitimate by H² embedding), and the averaged tangential channels reduce to the established signed-eccentricity formula. For general inclined interfaces a projected normal channel may involve H¹ membrane displacement or H² slopes; its unregularized point value is NOT a bounded observation. Retain the footprint in such a channel.

For clarity, rigid-body objectivity requires the compared reference locations to coincide or an objective connector transport. If two distinct attachment locations X_i,X_j are used, subtracting their raw displacements gives a nonzero increment for a common infinitesimal rotation. One admissible linear rigid-transport prescription, if appropriate to the specified connector, is to compare U_i(X_i)+omega_i cross (X_p-X_i) and U_j(X_j)+omega_j cross (X_p-X_j) at a common X_p, with rotation fields
$$
\omega_i=-n_i\times E_i\nabla w_i+
\tfrac12(\partial_1v_{i2}-\partial_2v_{i1})n_i.
$$
These rotations are L², so transport terms are to be averaged too. On a component rigid motion t_i+omega_i^rigid cross X they reproduce exactly that motion at X_p; hence common rigid work vanishes. This is a possible explicitly stated kinematic transport, not an assertion that every separated connector has this law. Use the actual mechanical transport if different; do not add this prescription to a matched-point connector unnecessarily. All subsequent abstract results apply to any bounded objective observation family C with the G1 assumptions, whether derived by this construction or supplied directly. For heterogeneous normal/shear coefficients use continuous finite channel matrices as above, with zero channels allowed. The general spectral result needs no scalar decoupling, full-rank membrane block, common footprint periods, or acyclic graph.

## 79. Exact rigid-motion rank and cycle compatibility (G384; stages 674–676)

For this finite-dimensional subproblem only, consider independently rigid unrestrained spatial components prior to any fold/support constraints, with motions t_i+omega_i cross X. Use a common global origin, compatible common comparison locations with the same average first moment for both sides of a port (or the objective transport in G383), and linear observations in translation. Put x_i=(t_i,omega_i) in R^6 and denote by [X]_cross the matrix with [X]_cross v=X cross v. For a port p on edge e=(i,j) at comparison centroid X_p, its rigid restriction is
$$
\boxed{C_{p,\tau}^{rig}x=B_p(x_i-x_j),\qquad
 B_p=\operatorname{diag}(\sqrt{r_n},\sqrt{\tau r_1},\sqrt{\tau r_2})Q_p^T[I_3\ -[X_p]_{\times}].}\tag{G384a}
$$
For matched reference parallel plates the normal point and shear footprint centroid may differ; use the corresponding centroid in EACH row of B_p, and the rank statements for a full three-channel common point below assume the three centroids coincide. Arbitrary orientations and anisotropic or vanishing channel weights are allowed in the rank formula. On each edge stack its purchased B_p for positive stiffness mass, write B_e and W_e=ker B_e. With incidence A in R^(n_p by m), c connected components, and any full-column cycle basis Z of ker A, relative twists d=(A^T tensor I_6)x are characterized exactly by (Z^T tensor I_6)d=0. This follows from ran A^T=(ker A)^perp in each of six coordinates. The kernel of the complete rigid observation consists of relative twists d_e in W_e with this cycle compatibility, plus independent common twists on the c connected components. Thus
$$
\boxed{
\dim\ker C^{rig}
=6c+\sum_e\dim W_e-
\operatorname{rank}\big[(Z^T\otimes I_6)|_{\oplus_e W_e}\big].}\tag{G384b}
$$
For a forest the last rank is zero, so the rank is sum_e rank B_e. For cycles the rank is computed by the displayed compatibility matrix; summing edge ranks independently is generally incorrect. Supports/folds restrict the original rigid vector space to a linear subspace R_adm: then use the rank of the stacked C^{rig} restricted to that subspace, quotienting only its actual common zero-work gauges. Homogeneous unilateral constraints restrict it further to a cone; for G1's rigid obstruction test use the intersection of that cone with the observation kernel. In particular rank deficiency is not by itself a count theorem for unilateral buckling.

For a single pair, with all three positive channels evaluated at the same centroid, the common-relative twist invisibility equations are t+omega cross X_p=0 at all purchased centroids. At one point rank is 3; at two distinct points omega must be parallel to their separation, leaving one rotation and giving rank 5. At three noncollinear points omega=0 and t=0, so rank is 6. Any larger collinear set still has rank 5. For only normal channels in a fixed direction a, the row is [a^T,(X_p cross a)^T]; its rank is 1 plus the affine dimension (0,1,2) of the projections of the nonempty centroid set onto a^perp. This follows by subtracting the first row and using the invertible cross-product rotation on a^perp. Thus finite positive shear may change the invisible rigid space fundamentally even when the elastic law is simple. These are rigid observability counts, NOT sufficient counts for stability of all deformational modes and not universal minimum screw counts. No assertion that every physical connector acts at a common centroid. The full-field spectral test below retains all components.

## 80. A positive-reference spectral theorem for the complete cone (G385; stages 677–679)

Return to arbitrary geometry and the G1 assumptions. Use a real separable Hilbert energy space V with bounded nonnegative elastic B, a gap off its finite-dimensional kernel, compact nonnegative G, compact norm-continuous finite-rank port family C_p,tau, and a closed convex homogeneous cone H. Prescribed nonnegative target s; tau finite unless a hard constraint is explicitly imposed. Construct a coercive reference form E0=B+R0, where R0 is the squared original Hilbert projection norm onto ker B (or another fixed finite-rank positive correction controlling that kernel). E0 is an equivalent norm, not an added physical spring: the correction is subtracted exactly below. In the E0 inner product identify forms with their Riesz operators. Write R and G for the corresponding nonnegative compact operators and
$$
D_s=R+sG,\qquad S_{\xi,\tau}=\int C_{p,\tau}^*C_{p,\tau}\,d\xi,\qquad
A_{\xi,\tau}=I+S_{\xi,\tau}\succeq I.
$$
The complete stability form is exactly A-D_s, with no change to original gauges or rigid fields. Define the nonnegative constrained spectral index
$$
\mathcal R_H(A,D_s)=\sup_{u\in H\setminus0}
\frac{\langle D_su,u\rangle_{E0}}{\langle Au,u\rangle_{E0}},
$$
zero if H={0}. This supremum is attained on the A-unit ball by weak compactness and compactness of D_s; if positive the maximizer is A-unit. Thus stability is equivalent to R_H<=1, and strict energy coercivity on H (relative to E0) is equivalent to R_H<1 for bounded A. This includes equality and poles of the bare B-sG; no inverse of that indefinite operator is taken. The cone need not have interior. With H^*={ell:<ell,u>_E0>=0 for all u in H}, let Pi_H^A denote orthogonal projection in the positive A metric. Support-function evaluation on the cone's A-unit ball and the positive square root of D_s give
$$
\boxed{
\mathcal R_H(A,D_s)=\sup_{\|z\|_{E0}\le1}
\|\Pi_H^A A^{-1}D_s^{1/2}z\|_A²
=\sup_{\|z\|\le1}\min_{\ell\in H^*}
\langle D_s^{1/2}z+\ell,A^{-1}(D_s^{1/2}z+\ell)\rangle_{E0}.}\tag{G385a}
$$
Proof: interchange the two suprema over the A-unit cone ball and E0-unit z ball in the bilinear form <D_s^1/2 z,u>. For w=A^-1 D_s^1/2 z, write w=p+q with p=Pi_H^A w, q in the A-polar cone, <p,q>_A=0 (projection variational inequality and conicity). The supremum of <w,u>_A on the unit cone ball is ||p||_A, including p=0. The distance-to-polar formula follows from the same orthogonal splitting: q=-A^-1 ell, ell in H^*, and p=A^-1(D_s^1/2 z+ell). The closest point is attained, so the minimum is exact. The ell is an admissible contact functional; representation as a finite measure and its regularity are separate questions. This is a target index rather than G52's minimum-price dual.

For bilateral H=V,
$$
\boxed{\mathcal R_V(A,D_s)=\lambda_{\max}(D_s^{1/2}A^{-1}D_s^{1/2}).}\tag{G385b}
$$
For any installed finite normal-shear layout let W be the stack of weighted C_p,tau rows, including sqrt(k_i). Since S=W*W, the exact positive Green inverse is
$$
\boxed{A^{-1}=I-W^*(I+WW^*)^{-1}W.}\tag{G385c}
$$
Multiplication by I+W*W verifies the identity directly. No unstable/pole inversion, no assumption of independent ports or strictly positive k_i, no truncation of physical deformation space. In the original coordinates E0^-1 is the reference Green operator and WW* is its full port Gram matrix. Its evaluation still needs the full structural Green problem. For a continuous design, S is bounded compact (norm integral of compact forms); the positive inverse exists, and e.g. the convergent operator geometric series A^-1=(1/c)sum_{j>=0}(I-A/c)^j with c>=||A|| and c>0 provides an exact representation. These identities do not solve arbitrary optimal locations in elementary functions.

## 81. Uniform compact-spectrum tail and exact finite-contact Gram problem (G386; stages 680–683)

Take the ordered positive spectrum lambda_i of G in the E0 norm, padding with zeros if finite rank, and its orthogonal spectral truncation G_m. Keep the entire finite-rank R in D_{s,m}=R+sG_m. For every cone H, every purchased A>=I, and also every closed linear hard subspace X intersected with H, the elementary operator inequality 0<=D_s-D_{s,m}<=s lambda_{m+1} I gives
$$
\boxed{
\mathcal R_{H\cap X}(A,D_{s,m})\le
\mathcal R_{H\cap X}(A,D_s)\le
\mathcal R_{H\cap X}(A,D_{s,m})+s\lambda_{m+1}.}\tag{G386a}
$$
The error is uniform in connector positions, stiffness mass, finite shear ratio and contact active set. The truncated index omits only a certified compact geometric-work tail, not a guessed displacement-mode truncation. No numerical value of lambda_{m+1} has been established for arbitrary panel geometry; to certify an application use an analytical enclosure of this E0-normalized eigenvalue. R is exact and never truncated. An arbitrary rank approximation with a valid PSD residual norm bound may substitute for the exact G spectrum.

For finitely many unilateral tests l_j in V, H_j={u:<l_j,u>>=0 for each test}; for finitely many homogeneous hard linear constraints t_a let X=intersection ker <t_a, .>. Write D_{s,m}=sum_{i=1}^d b_i tensor b_i using its positive spectral factors or any finite factorization. Let B_0 be the list of b_i followed by l_j, and T_0 the list of hard test Riesz vectors t_a. Define the A-orthogonal projection P_X^A. For u in X, projection onto the finite-dimensional span
$$
Z=\operatorname{span}\{P_X^A A^{-1}b_i,\ P_X^A A^{-1}l_j\}
$$
in the A metric preserves every numerator and inequality pairing and cannot increase the denominator. Thus the truncated conic maximum is EXACTLY the maximum on Z intersect H_j; if all numerator pairings vanish it is zero. No Galerkin approximation of the positive displacement block.

The Gram matrix in this span is obtained without constructing these infinite-dimensional vectors explicitly:
$$
\boxed{
H_Z=B_0^*A^{-1}B_0-
B_0^*A^{-1}T_0(T_0^*A^{-1}T_0)^\dagger T_0^*A^{-1}B_0.}\tag{G386b}
$$
Here lists are column operators; empty hard list means the second term is zero. This is the orthogonal projector off the span of A^-1 t_a in the A metric, with a pseudoinverse accommodating redundant constraints. It uses the exact A inverse G385c for finite layouts. For u=sum coefficient alpha_i P_X^A A^-1 (B_0)_i, the index on the finite cone is
$$
\boxed{
\max_{\alpha:\,(H_Z\alpha)_{d+j}\ge0,\ \alpha^TH_Z\alpha>0}
\frac{\sum_{i=1}^d (H_Z\alpha)_i²}{\alpha^TH_Z\alpha}.}\tag{G386c}
$$
The zero cone is assigned value zero. Quotient ker H_Z, which contributes neither numerator nor constraints, or whiten by the positive eigenvalues of H_Z. In the resulting Euclidean space this is a nonnegative symmetric Rayleigh quotient on a polyhedral cone. For completeness its exact value can be found by finite active-face enumeration: for every subset J of inequality indices impose equality on those rows, restrict the symmetric numerator to that linear subspace, and retain its largest eigenvalue only if its top eigenspace contains a nonzero vector satisfying ALL inequalities. Ignore zero subspaces. Take the largest retained value (zero if cone is zero). Proof: at a maximum of positive value on the unit cone sphere, take its actual active equality set. All remaining inequalities are strict and permit small variations in both directions inside that equality subspace. Stationarity gives a restricted eigenvector; if a higher restricted eigenvalue existed, an arbitrarily small perturbation toward an orthogonal higher eigenvector would increase the Rayleigh quotient while preserving feasibility. Thus its eigenvalue is the largest on that subspace. Conversely each retained eigenvector is feasible. At maximum zero any nonzero feasible vector attains it and the same argument applies. Multiplicity is handled by testing the entire top eigenspace, not an arbitrary eigenvector. No enumeration of physical contact areas or assumption of one active set in advance. Cone-constrained eigenvalues are a known mathematical subject (background https://www.sciencedirect.com/science/article/pii/S0024379503005536); this derivation is direct, and the new mechanical content is the positive full-field Green reduction and uniform tail estimate. Complexity can be exponential in the finite contact tests; not a claim of an efficient algorithm for arbitrary continuum contact.

## 82. Two-sided convergence for arbitrary continuum contact and hard shear (G387; stages 684–687)

Fix a closed convex homogeneous cone H in separable V. By separation, H is the intersection of the nonnegative halfspaces of H^*. Choose a countable norm-dense sequence of unit dual tests in H^* (if H^*={0}, omit tests). For actual L² nonpenetration maps use a countable dense set of nonnegative L² test functions and the corresponding bounded pullback functionals instead. Let H_j be the finite outer cones, H_j decreasing to H. For the full hard shear problem set X_t=intersection_{p in P} ker T_p, using the original averaged observations, not unaveraged pointwise slip. Enumerate all active shear components at a dense port sequence; X_j the common kernel of the first finitely many observations decreases to X_t by norm continuity. For the soft problem use X_j=X_t=V. The normal-only A is used in the hard case, with hard constraints defined over the FULL dictionary, not just installed normal sites. Positive finite soft shear is included in A in the soft case. Define the exact outer bound U_{m,j}=R_{H_j intersect X_j}(A,D_{s,m})+s lambda_{m+1} by G386. Choose a countable dense sequence of nonzero fields v_l in H intersect X_t (or soft H), dense in its unit sphere in E0; their construction must preserve actual contact and shear constraints. When the set is zero use lower bound zero. Define
$$
L_j=\max_{\ell\le j}\frac{D_s[v_\ell]}{A[v_\ell]},\qquad
\boxed{L_j\le\mathcal R_{H\cap X_t}(A,D_s)\le U_{m,j}.}\tag{G387a}
$$
The admissible lower list is an analytical construction requirement; one may use projection of an ambient dense list onto the true cone intersected with X_t, or any exactly feasible fields. Merely sampling ambient modes and rejecting negative gaps need not be dense. The lower ratios may also use the PSD truncated D_{s,m}, with the same limiting conclusion as m,j increase.

For convergence of the upper bound, first apply the full compact D_s on the outer decreasing cones. Take maximizers in their A-unit balls; any weak cluster point is in every fixed closed outer cone and equality subspace, hence in H intersect X_t, and has A-norm <=1. Compactness of D_s preserves the numerator. This proves convergence of the outer indices to the exact index, even without strict positivity at the target and without simple eigenvalue. Then use G386a and lambda_{m+1}->0 for the truncated version; the upper bound converges along any m,j->infinity. The lower bound increases to the exact supremum by density. Taking minimum over preceding upper bounds if desired makes them monotonically decreasing. In particular one can characterize the full hard spectral test without assuming closed range of the infinite observation operator or regular contact pressure.

The convergence is uniform on compact parameter/design sets of bounded mass and finite shear ratios (or normal mass on a fixed hard dictionary). In detail, for A,A'>=I and D,D'>=0 bounded by a fixed M,
$$
|\mathcal R_K(A,D)-\mathcal R_K(A',D')|
\le\|D-D'\|+M\|A-A'\|
$$
for any fixed K by comparing quotients on E0-unit vectors. The same bound holds for finite feasible lists and every outer cone, and s lambda_{m+1} varies uniformly on bounded load intervals. For the compact set of measures of mass <=K0, norm continuity of C_p,tau and compactness of P imply norm continuity of S under weak measure convergence and finite tau convergence. To see this approximate the compact operator-valued continuous dictionary uniformly by finite sums of fixed operators times continuous scalar partition-of-unity functions. Thus the parameter images (A,D) are compact in norm; equicontinuity plus pointwise convergence gives uniform convergence by a finite-net argument. This applies to all finite layouts of bounded count as well as the continuum, without moving the physical boundaries or introducing a fictitious point shear constraint. It is not a uniform contact approximation theorem over unbounded stiffness ratios; that limit is handled by X_t and the separate hard recovery theorems.

## 83. Certified optimal-price brackets and the count-boundary caveat (G388; stages 688–690)

Use the general target test with fixed s,tau (or the hard X_t) and a compact admissible design set of nonnegative measures of mass <=K0. It can be the whole continuous set or the set of at most N atoms, which is compact by parametrization with compact P^N and a closed bounded weight simplex, including zero weights and coincidences. For K(s) or K_N(s) within this cap, minimize mass subject to the true index <=1. Use +infinity for infeasible minima. Define lower and upper price problems by the finite tests:
$$
\boxed{
K^-_{m,j}=\min_{\xi:L_j(\xi)\le1}\xi(P)
\ \le\ K^\star\ \le\
K^+_{m,j}=\min_{\xi:U_{m,j}(\xi)\le1}\xi(P).}\tag{G388a}
$$
All three are over the same design set. A certified upper-test layout is a true stable design, and failure of the lower test excludes a design. Minima, when finite, exist by continuity and compactness. These are analytic characterizations with global location optimization still present, not a claim that the optimizer can be found by an elementary formula. The lower prices converge to K^star, including infeasibility within the cap: take minimizing subsequences and use uniform index convergence to obtain a true feasible limiting design, with mass convergence. If no such feasible design exists compactness and uniform convergence exclude all lower-test designs eventually.

The upper prices converge whenever strictly stable admissible designs approach the exact minimum price within the cap, by testing each such design for sufficiently large m,j. For the continuous design problem at a strictly attainable target and K0>K^star, this condition follows by mixing an optimum with a fixed strict reference in an arbitrarily small positive fraction. The stability form is affine in the design for fixed tau (or on fixed hard X_t); hence the mixture is strictly coercive. Its mass approaches the optimal mass and eventually lies inside the cap. Therefore
$$
\boxed{\lim K^-_{m,j}=\lim K^+_{m,j}=K^\star
\quad\text{for the continuous strictly attainable problem with }K_0>K^\star.}\tag{G388b}
$$
For a fixed count N the same upper convergence is conditional: mixing can add sites, and an equality-only feasible optimum may have no strict nearby N-site design. Do not infer upper convergence at such a boundary from uniform value convergence alone. With a finite strict reference of N_ref sites and cap >K_N, mixing gives instead the count-augmented statement
$$
\boxed{\limsup_{m,j\to\infty}K^+_{m,j;N+N_{\rm ref}}\le K_N.}\tag{G388c}
$$
This is not equality in general because the augmented design class is larger. For a hard normal design with strict reference, X_t remains fixed in this mixing. The results cover arbitrary spatial orientations with the G383 bounded observation construction, general graph topology, simultaneous normal/shear channels, arbitrary multiplicity, and homogeneous contact. The price bounds use analytical Green quantities, geometric spectral tails and actual contact test sequences; an independent numerical certification of these inputs for a physical benchmark is a separate task.

## 84. Status after G388 (stage 691)

G382 improves the irrational-width singular-contact transfer estimate with an exact algebraic coefficient, but does not close multi-copy unilateral contact regularity. G383 supplies an objective full three-dimensional normal/shear port formulation for arbitrary planar panel orientations and explicit treatment of reference-location transport. G384 gives exact rigid rank with cycles and elementary one/two/three-centroid observability counts; these are not full buckling counts. G385 gives a positive-reference cone spectral theorem with finite-port Woodbury Green inverse. G386 gives a geometry-independent compact geometric-spectrum error bound and an exact finite-contact matrix reduction including redundant hard constraints. G387 supplies two-sided uniform spectral convergence on compact bounded design sets for continuum contact and the actual full hard averaging constraints. G388 supplies certified price brackets and the precise fixed-count upper-convergence caveat. No modal ansatz, parallelism, equal thicknesses or tree assumption is needed for G385–G388 beyond their stated Hilbert/coercivity/compactness/cone assumptions. The full physical Green inverse and eigenvalue tail require evaluation or certification for a specified geometry; there is no elementary solution of all optimal coordinates. The arbitrary-eccentricity multi-copy unilateral structure, folded-wall local exposure PDE, sharp joint count/shear law and actual transition load remain open. No FE, large numerical execution, fitting, experiment or independent mathematical audit; journal manuscript unchanged.

## 85. Compact positive reference corrections and the exact zero harmonic (G389; stages 692–693)

Continue G383–G388 with the original prescribed nonnegative geometric work, fixed homogeneous contact, bounded objective normal/shear observations, and all actual fold/support constraints. A reference correction need not be finite rank: any bounded nonnegative compact form R_0 such that E_0=B+R_0 is coercive is admissible. In its Riesz metric the physical stability form is exactly A-D_s, A=I+S_xi,tau, D_s=R+sG; R represents R_0, not a physical connector. The proof of G385, the compact convergence of G387 and price arguments of G388 hold unchanged. For G386 replace its tail by any certified PSD approximation 0<=D_{s,h}<=D_s<=D_{s,h}+epsilon I. This generalization avoids inverting an indefinite bare operator or discarding relative rigid fields.

For the explicit periodic strip construction below, take rectangular panels T_L times I_i with widths b_i>0, common longitudinal periodicity L, positive elastic membrane and bending energies, and longitudinally invariant linear folds/supports when using the assembled Fourier Green formula. Different orientations, widths, thicknesses, elastic moduli and fixed eccentricities are allowed. The reference two sheets retain both longitudinal edges free and all physical connector footprints strictly interior. Normalize ALL energies, forces and measures consistently by dx/L dy (or multiply all by L for total units). Let bar denote the longitudinal mean, and choose on the independent product of panels
$$
\boxed{R_0[u]=\sum_i\int_{I_i}(\rho_i|\bar v_i|^2+\eta_i|\bar w_i|^2)dy,\qquad \rho_i,\eta_i>0.}\tag{G389}
$$
The constants have the units needed to convert the squared displacements and transverse integration into the reference energy. The periodic elastic kernel on each panel consists of constant membrane translations and transverse affine functions of y (assuming no extra degeneracy of the positive constitutive law). R_0 is positive on this kernel and compact by Rellich, so the usual finite-kernel gap gives coercivity of E_0 by a normalized weak sequence contradiction. Restriction to any closed compatible subspace preserves this coercivity. This choice is diagonal in longitudinal Fourier modes, adds a local mass term ONLY to the zero harmonic and eliminates its pole. Neither R_0 nor the reference norm changes any actual stability constraint. If working in nonperiodic or other geometries, use a suitable coercive compact correction or the original finite-rank correction; do not assume the periodic kernel description there.

## 86. Explicit geometric-work tail without computing eigenvalues (G390; stages 694–697)

For a collection of rectangular panels (periodic or other closed linear supports, arbitrary spatial orientations), suppose
$$
G[u]=\sum_i\int_{\Omega_i}\nabla w_i^*N_i(x,y)\nabla w_i\,dA,\quad
0\preceq N_i\preceq \bar N_i I,\quad B[u]\ge\sum_i d_i\int_{\Omega_i}|\nabla^2 w_i|_F^2dA,\quad d_i>0.
$$
N_i may vary measurably and need not be strictly positive. For isotropic uncoupled KL elasticity d_i=D_i(1-|nu_i|) is a valid bound. A constitutive law with membrane/bending coupling must supply its own positive Hessian bound. These inequalities are the hypotheses for the explicit constants, not new restrictions on the abstract G385 theorem. Use any reference E_0>=B that controls its kernel. The same formulas use normalized dA=dx/L dy in the periodic model. Partition the panel charts into rectangular cells Q with longest side h_Q; no physical cell boundary condition is imposed. On each cell define G_h by projecting the vector N_i^{1/2} grad w_i in L²(Q;R²) onto the at-most-two-dimensional span {N_i^{1/2} c:c constant}. Equivalently, set A_Q=int_Q N_i dA, b_Q(u)=int_Q N_i grad w_i dA. Then
$$
\boxed{G_h[u]=\sum_Q b_Q(u)^*A_Q^\dagger b_Q(u),\qquad 0\le G-G_h.}\tag{G390a}
$$
The range condition b_Q in ran A_Q follows because A_Q a=0 implies N_i^{1/2}a=0 a.e. This is a true finite-rank positive form, not a Galerkin displacement restriction. To bound its residual, use the unweighted cell mean of grad w as a competing constant in this orthogonal projection. The sharp rectangular mean-zero Poincare constant is h_Q²/pi², by the first nonzero Neumann cosine eigenvalue (or the tensor product of one-dimensional inequalities). Thus
$$
0\le G[u]-G_h[u]\le
\sum_i \frac{\bar N_i}{\pi^2}\max_{Q\subset\Omega_i}h_Q^2
\int_{\Omega_i}|\nabla^2w_i|_F^2dA.
$$
Consequently
$$
\boxed{0\preceq G-G_h\preceq\epsilon_g E_0,\qquad
\epsilon_g=\max_i\frac{\bar N_i h_i^2}{\pi^2 d_i},\qquad
\lambda_{r+1}(G)\le\epsilon_g,\quad
r=\sum_Q\operatorname{rank} A_Q.}\tag{G390b}
$$
Here h_i is the largest cell side on panel i and lambda is in the E_0 metric. The eigenvalue statement follows by testing on ker G_h of codimension <=r in the min-max principle. For uniaxial fixed-direction resultants rank A_Q<=1 even with a spatially varying magnitude. For constant N_i, G_h is the sum of the exact cell-average gradient forms. If rectangular cell sides are <=h, a panel L_i by b_i needs ceil(L_i/h)ceil(b_i/h) cells; hence r=O(h^-2), the geometric tail is O(1/r) along this construction, with an explicit finite bound for every partition. No assertion of a sharp Weyl coefficient or general membrane-gradient geometric work. On nonrectangular charts a proven cell Poincare constant can replace h_Q/pi; no universal rectangle constant is assumed there.

For the reference correction G389, partition each transverse interval into subintervals of maximum length delta_i. Orthogonally project bar v onto piecewise constants (two coordinates/cell) and bar w onto piecewise affine functions (two scalar coordinates/cell) in L². Let R_{0,h} be the sum of the corresponding squared projected norms times rho_i,eta_i. It is PSD and <=R_0. The mean Poincare inequality bounds the membrane residual by rho_i delta_i²/pi² ||bar v_i'||². For the affine projection use the explicit competitor with derivative mean bar w_i' and with matching mean bar w_i; apply Poincare twice to obtain eta_i delta_i^4/pi^4 ||bar w_i''||². If the zero-mode membrane energy controls a_{0,i}||bar v_i'||², a_{0,i}>0, and the bending energy controls d_i||bar w_i''||² separately (uncoupled reference), then
$$
\boxed{\epsilon_R=\max_i\max\left\{\frac{\rho_i\delta_i^2}{\pi^2 a_{0,i}},
\frac{\eta_i\delta_i^4}{\pi^4 d_i}\right\},\qquad
0\preceq R_0-R_{0,h}\preceq\epsilon_R E_0.}\tag{G390c}
$$
For isotropic membrane elasticity B_m>=a_i||eps v||², a_i=2 min(mu_i,lambda_i+mu_i)>0, one may take a_{0,i}=a_i/2. For other positive coupled forms use an explicitly established simultaneous lower bound for these derivatives or sum separate residual bounds conservatively. The finite-rank D_{s,h}=R_h+sG_h now obeys the G386 tail with epsilon=epsilon_R+s epsilon_g. If using a finite-rank R_0 keep it exactly, epsilon_R=0. Both bounds are independent of the connector stiffness, locations, contact set and actual modal multiplicity. In physical units epsilon is dimensionless after multiplying the geometric tail by s. The sharp rectangle constant follows directly from cosine separation; background https://link.springer.com/article/10.1007/s13324-024-00900-7 .

## 87. Exact eight-state Green transfer for the positive full panel (G391; stages 698–701)

For the G389 periodic class take k=2 pi m/L, all m in Z, with complex Fourier coefficients and real fields obtained by conjugate pairing. Use each panel's local coordinates and displacement state q=(U,V,W,theta)^T, theta=W', where U,V are membrane components and W is the transverse displacement amplitude. Introduce d=(U',V',theta')^T, so q'=F q+L d, F_{34}=1 with other entries zero, L=(e_1,e_2,e_4) in four-dimensional state coordinates. In this section L is a 4-by-3 matrix, not the longitudinal period. The exact mode energy density can be written
$$
q^*H q+2\operatorname{Re}(d^*Jq)+d^*K d,\qquad H=H^*,\ K=K^*\succ0.
$$
These matrices are obtained by substituting the physical strain vectors in the constitutive law. For isotropic uncoupled plates, the membrane density is
$$
\lambda|ikU+V'|^2+2\mu(|ikU|^2+|V'|^2)+\mu|U'+ikV|^2,
$$
and bending density is
$$
D(|W''|^2+k^4|W|^2-2\nu k^2\operatorname{Re}(W''\bar W)+2(1-\nu)k^2|\theta|^2).
$$
Add rho(|U|²+|V|²)+eta|W|² only at k=0. For example K=diag(mu,lambda+2mu,D), J_{13}=0, J_{12}=i k mu, J_{21}=i k lambda, J_{33}=-D nu k², all other J entries zero; H=diag((lambda+2mu)k²,mu k²,Dk^4,2D(1-nu)k²) plus the stated zero-mode terms. Indices start at one. General constant positive anisotropic or coupled constitutive matrices enter the same construction provided K>0. The reference is longitudinally invariant; the geometric work need not be invariant because it is NOT included in the reference inverse. For piecewise transverse coefficients use piecewise propagators and physical continuity/force equilibrium or the stated interface maps.

A general mode load is int(f_q^* q+f_d^* d)dy, plus endpoint evaluation; all work is in the no-half polarized convention. Introduce the conjugate force p with
$$
Kd+Jq-f_d=L^*p,\qquad p'=Hq+J^*d-f_q-F^*p.
$$
These equations follow from integration by parts with q'=Fq+Ld: the weak internal work minus the applied distributed work is [p^*delta q] at the ends (with conjugation convention equivalently tested in the first argument). Eliminating d gives
$$
\boxed{
\frac{d}{dy}\binom q p=
\begin{pmatrix}
F-LK^{-1}J&LK^{-1}L^*\\
H-J^*K^{-1}J&J^*K^{-1}L^*-F^*
\end{pmatrix}\binom q p+
\binom{LK^{-1}f_d}{J^*K^{-1}f_d-f_q}.
}\tag{G391a}
$$
Denote the 8-by-8 matrix by M_k and the forcing by f. The exact propagator and solution on a homogeneous interval are
$$
\boxed{z(y)=e^{(y-y_0)M_k}z(y_0)+\int_{y_0}^y e^{(y-t)M_k}f(t)dt,\quad z=(q,p).}\tag{G391b}
$$
For bounded variable transverse coefficients and uniformly positive K use the ordered Peano–Baker series of M_k instead: the n-fold ordered integral has norm <=(int||M_k||)^n/n!, giving absolute uniform convergence on a finite interval. Sources in q may be finite measures (in particular a legitimate W point force), giving a jump p^+-p^-=-f_q({y}); derivative-load kernels are retained as L², not illicit point observations. The actual reference force p includes the f_d term as required by weak work. The matrix is Hamiltonian in the complex symplectic pairing: its diagonal blocks are negative adjoints and its off-diagonal blocks Hermitian, ensuring reciprocal work for the homogeneous propagation.

For bending with no derivative forcing, p_4=D(W''-nu k²W), p_3=-D[W'''-(2-nu)k²W']. A free end has p=0. At the left edge the outward traction is -p(a), at the right +p(b); hence a unit left-edge W load requires D[W'''-(2-nu)k²W'](a)=+1, at the right -1, exactly the existing GREEN_FUNCTION.md convention. A unit interior W load gives the positive jump of D W''' equal to one. Symbolic checks using SymPy returned zero for the p_3 identity. There is no use of a simple-root decay basis, so coalescent roots and zero k cause no division by a root difference. Evaluation of large exponential matrices can still be ill-conditioned; exact formulas are not an unconditional floating-point certificate.

## 88. Closed whole-section Green assembly including arbitrary linear folds (G392; stages 702–705)

For each panel/segment at fixed k, let the complete homogeneous transfer be partitioned as
$$
\binom{q_b}{p_b}=
\begin{pmatrix}T_{11}&T_{12}\\T_{21}&T_{22}\end{pmatrix}
\binom{q_a}{p_a}+\binom{h_q}{h_p},
$$
where the last vector is the exact distributed-load propagation from G391. T_{12} is invertible: if q_a=q_b=0 for a homogeneous solution, the positive energy and vanishing endpoint work imply the field is zero, hence p_a=0. This uses the coercive E_0 for each independent panel including k=0, not the indefinite target operator. The ODE determines p from the zero field: L^*p=0 leaves only its third coordinate and the fourth equation forces that coordinate to zero. Thus the four-by-four block is injective and invertible.

Eliminating p_a gives the outward endpoint traction vector t=(-p_a,p_b)^T=K_{\partial} q_{\partial}+h_{\partial}, q_{\partial}=(q_a,q_b)^T, with the exact Dirichlet-to-Neumann matrix and load vector
$$
\boxed{
K_{\partial}=
\begin{pmatrix}
T_{12}^{-1}T_{11}&-T_{12}^{-1}\\
T_{21}-T_{22}T_{12}^{-1}T_{11}&T_{22}T_{12}^{-1}
\end{pmatrix},\qquad
h_{\partial}=\binom{T_{12}^{-1}h_q}{h_p-T_{22}T_{12}^{-1}h_q}.}\tag{G392a}
$$
K_boundary is Hermitian positive definite for the chosen reference: its quadratic form is exactly the energy of the nonzero homogeneous field with the given endpoints, by virtual work. Reciprocity follows from the energy identity, not post-hoc symmetrization.

Stack all panel endpoints, K_b=blockdiag(K_boundary,i), h_b stacked. Let Q_k be a full-column basis of the endpoint subspace allowed by ALL physical longitudinal fold and support equations at this k. It can be obtained as the nullspace of the actual trace matrix, allowing linear k dependence from axial derivatives and arbitrary constant frame/eccentricity transformations. For instance translations use E_i(U,V)^T+n_i W, and a prescribed dihedral rotation relation uses the corresponding signed slopes about the common tangent. Do not impose equality of all local q components on differently oriented walls unless physically specified. Free independent endpoints have all four coordinates available. If the prescribed boundary force vector is F_b, constrained virtual work gives
$$
\boxed{
q_{\partial}=Q_k(Q_k^*K_bQ_k)^{-1}Q_k^*(F_b-h_b).}\tag{G392b}
$$
For a zero-dimensional allowed subspace take q_boundary=0. The matrix inverted is positive definite on the chosen basis. Each interior field follows from G391b and p_a=T12^-1(q_b-T11 q_a-h_q). This is the full section Green response at each Fourier mode, not a finite cross-sectional displacement discretization; every transverse deformation is retained. Arbitrary cycles or branching of the fold graph cause no difficulty as long as the actual linear constraints are consistent. No use of independent edge-gap coordinates is required. End/support conditions that mix longitudinal harmonics are not diagonal in k, so G392b as a separate-mode formula must not be used for them.

The general closed linear constraint reduction is nevertheless exact in any geometry with an evaluable unconstrained positive Green inverse. For the product reference Hilbert space and bounded linear constraint map T, the response to a load f in ker T is the reference-orthogonal projection of the unconstrained response onto ker T. For finite test lists of constraint functionals with Riesz vectors t_a, its Gram formula is exactly G386b with A=I. For a countable dense set of constraint tests, the projections onto the decreasing kernels converge strongly to the projection onto the true kernel: their squared norms decrease, and orthogonal projection identities make the sequence Cauchy. This yields a convergent series/Gram-limit representation for non-diagonal support constraints, but does not itself give a quantitative rate or an explicit nonperiodic physical panel Green kernel. The periodic section formula above is the explicit physical application in this stage, not an assertion that all finite-length end supports have been solved in elementary form.

## 89. Certified Fourier Green tails, including shear (G393; stages 706–710)

Use G389–G392 with uncoupled positive isotropic (or separately bounded) membrane and bending energies, common periodic L and constant longitudinal coefficients and fold constraints. For large nonzero k, B_i>=d_i(||W''||²+2k²||W'||²+k^4||W||²), with d_i as in G390. This implies norm bounds for W and its slopes immediately. We also obtain an explicit membrane L² high-mode bound without requiring a precomputed Korn constant. Write a_i>0 for the lower bound multiplying the squared symmetric strain; then
$$
B_{m,i}\ge a_i(\|ikU\|²+\|V'\|²+\tfrac12\|U'+ikV\|²).
$$
For |k|b_i>=1 partition the transverse interval into floor(|k|b_i) equal cells of length h with 1/|k|<=h<=2/|k|. On one cell choose phi=6t(h-t)/h³, 0<=t<=h. It is nonnegative, has integral one and vanishes at endpoints. Exact polynomial integration gives ||phi||²=6/(5h), ||phi'||²=12/h³ (checked by SymPy). Put S=U'+ikV. Integration by parts yields ik int phi V=int phi S+int phi' U. Also ||V-int phi V||<=h||V'||, by the fundamental theorem and averaging. Therefore
$$
\|V\|\le h\|V'\|+\frac{\sqrt{6/5}}{|k|}\|S\|+\frac{\sqrt{12}}{|k|h}\|U\|.
$$
Use (x+y+z)^2<=3(x²+y²+z²), sum cells, and add ||U||² to obtain the explicit conservative bound
$$
\boxed{\|v_k\|²\le\frac{37}{a_i k^2}B_{m,i,k},\qquad
\|\nabla v_k\|²\le\frac{116}{a_i}B_{m,i,k}.}\tag{G393a}
$$
For the second bound, ||grad v||²=k²||v||²+||V'||²+||U'||², ||U'||²<=2||S||²+2k²||V||²; constants 37+1+4+74=116 suffice. The constants are not claimed sharp. This controls averaged membrane displacements and, if needed, averaged rotation transport terms from G383. No point H¹ displacement or H² slope is introduced.

For any y in the closed panel interval, the fundamental theorem applied to |W|² gives |W(y)|²<=b_i^-1||W||²+2||W||||W'||. Thus the energy-dual squared norm of a unit W point load in mode k is bounded by
$$
\boxed{\mathcal C_{i,k}^{\rm pt}\le
\frac1{d_i}\left(\frac1{b_i k^4}+\frac{\sqrt2}{|k|^3}\right).}\tag{G393b}
$$
This is valid at both free edges too, although installed connectors remain interior. No approximate infinite-plane kernel is used. For a real point load at x_0, its Fourier multiplier has modulus one under dx/L normalization, so the omitted compliance over |m|>M, M>=1, is bounded by
$$
\frac{2}{d_i}\left[
\frac{(L/2\pi)^4}{3b_i M^3}
+\frac{\sqrt2(L/2\pi)^3}{2M^2}\right].\tag{G393c}
$$
Here sum_{m>M} m^-p<=M^(1-p)/(p-1). A gap difference at two independent panels has the sum of the two bounds in the product reference; restriction by compatible folds only decreases the dual norm. If multiple point loads act on the same panel, use the squared sum of their dual norms, or a direct matrix bound; do not blindly sum squared norms on the same panel.

For a general load row in the installed-port, contact, geometric-factor or hard-test Gram, retain its exact Fourier coefficients: a linear combination of legitimate W point loads plus distributed kernels multiplying v,W,grad W,grad v in L². For |k|b_i>=1, the squared energy-dual norm of a single distributed term is bounded by its Fourier kernel squared L² norm times the corresponding constant from G393a or
$$
\|W\|²\le B_b/(d_i k^4),\quad
\|\nabla W\|²\le 3 B_b/(2d_i k²).
$$
The latter is a safe sum of the separate bounds. Combine multiple terms on a panel by the triangle inequality in the dual norm, or by Cauchy–Schwarz across the separately controlled elastic blocks. Sum independent panel squared bounds before imposing folds. Use M large enough that |k_{M+1}| min b_i>=1. Parseval guarantees summability of the squared L² kernels, so their residual bounds converge to zero, including the averaged rotation term even when no explicit Fourier decay rate is assumed. Actual rectangular footprint coefficients have the explicit sinc factor and cell integrals; the tail of an arbitrary supplied L² kernel must itself be bounded to obtain a numerical certificate. For fixed constant kernel and interval the Fourier coefficient is an elementary exponential integral. For cell-average derivative loads use the very same L² kernel calculation; no derivative of a discontinuous cell indicator needs evaluation as an ordinary function.

For a finite list of load rows B_0, denote the complete uninstalled reference Gram by K=B_0 E_0^{-1}B_0^*, where the inverse is on the compatible panel subspace. The exact Fourier sum K_M over |m|<=M is positive semidefinite and monotone, since the section space is an orthogonal direct sum in this reference. Each mode is obtained by G391–G392. If e_l(M) bounds the squared dual tail of load l by the foregoing formulas, positivity and trace bound imply
$$
\boxed{K_M\preceq K\preceq K_M+\Big(\sum_l e_l(M)\Big)I.}\tag{G393d}
$$
The statement assumes a fixed dimensional scaling of all load rows (otherwise the identity bound is expressed in the chosen scaled coordinates). The tail bound holds for the compatible folded section by restriction, so no uncoupled approximation is made to the retained modes. The exact Fourier series converges in energy for each load, and K_M converges in finite matrix norm. Installed discrete screws generally break longitudinal invariance; do NOT Fourier-diagonalize their stiffness. Instead include their weighted observations in B_0 and use G394 or G385c after forming the reference Green Gram. Contact also remains globally coupled across harmonics.

## 90. Loewner-safe finite spectral certificates from imperfect Green matrices (G394; stages 711–714)

This is an algebraic extension of G386 applicable to any geometry. Fix a finite list of observation rows on the full reference energy space: W (all installed weighted normal/shear rows, possibly empty in the hard problem except normal rows), D (a factor list of the positive finite-rank D_{s,h}, not the bending rigidity), L_c (finite contact inequalities), and T_h (finite exact hard constraints). Stack them as F. Let K=F F^* in the E_0 metric, i.e. the same uninstalled reference Green Gram as G393. For any finite coordinate vector y, the least E_0 norm squared of a field with Fu=y is y^*K^dagger y if y in ran K, infinity otherwise. This follows by orthogonal projection onto ran F^* and the finite Moore–Penrose formula. The joint observation image of the installed A-unit ball is exactly
$$
\boxed{\mathcal E_A(K)=\{y\in\operatorname{ran}K:
y^*K^\dagger y+\|y_W\|^2\le1\}.}\tag{G394a}
$$
The minimizer of the reference energy also minimizes A for fixed y because connector energy depends only on y_W. All quantities are real for physical loads; complex Fourier mode pairing reconstructs the real Gram. The finite truncated spectral index on the finite contact/hard constraints is therefore
$$
\boxed{\mathcal V(K)=\max_{y\in\mathcal E_A(K),\ y_{L_c}\ge0,\ y_{T_h}=0}\|y_D\|^2.}\tag{G394b}
$$
This is equivalent to G386 but uses a single UNINSTALLED Gram, with no subtraction involving a poorly conditioned inverse of a hard-constraint Gram. It remains a finite polyhedral-cone Rayleigh problem after whitening the range of K and including the positive W cost; the same exact active-face enumeration applies.

If K^-<=K<=K^+ in Loewner order, then their reference observation ellipsoids E(K)={y in ran K:y^*K^dagger y<=1} are nested. Proof: the support function of E(K) in any direction z is sqrt(z^*Kz), and support-function order implies containment of closed convex sets. For installed ellipsoids the same holds: at any fixed y with ||y_W||²<1, test membership of y/sqrt(1-||y_W||²) in the reference ellipsoid; when ||y_W||²=1 only y=0 could have zero reference norm, hence such y is impossible. Intersection with the same finite constraints preserves inclusion. Consequently
$$
\boxed{\mathcal V(K^-)\le\mathcal V(K)\le\mathcal V(K^+).}\tag{G394c}
$$
In particular take K^-=K_M, K^+=K_M+(sum e_l)I from G393d. This certificate is valid even for singular or redundant observations and does not require estimating the perturbation of a pseudoinverse at a changing rank. For fixed finite lists, the lower matrices have eventually the same range as K (they increase to it, and any persistent missing dimension would contradict positivity of K on its finite range). More quantitatively, when ||K-K_M||<=epsilon and lambda_+(K)>0 is its smallest positive eigenvalue, K_M >= (1-epsilon/lambda_+(K))K for epsilon<lambda_+. Thus scaling any feasible exact coordinate by sqrt(1-epsilon/lambda_+) yields a feasible lower-ellipsoid coordinate, even with installed W and all homogeneous constraints. The lower index converges. The upper ellipsoids converge in the sense needed for the maxima: bounded maximizing y have cluster limits in E(K) by the support function inequalities; to include the W penalty use the equivalent inequalities (z^*y)^2 <= (1-||y_W||²) z^*K^+z for every z, with ||y_W||²<=1. Passing to the limit preserves these and the finite homogeneous contact/hard constraints. The upper index converges as well. At K=0 the same conclusion is immediate. The bounds concern fixed finite test lists; no uniform rank gap across all layouts is presumed.

For the actual continuum cone H and hard space X_t, the finite outer tests give a valid upper certificate
$$
\boxed{\mathcal R_{H\cap X_t}(A,D_s)\le \mathcal V(K^+)+\epsilon_R+s\epsilon_g.}\tag{G394d}
$$
Use G390 to construct D_{s,h}; for a soft problem omit hard rows and include both normal/shear rows in W. For a hard problem enumerate the actual full averaged shear dictionary, never just the purchased sites. For a true lower bound use genuinely admissible fields as in G387; V(K^-) computed with outer contact tests alone is NOT a lower bound for the continuum-constrained index. It is a lower bound for the finite-test truncated index only. For fixed finite lists increase M, then refine geometric/reference truncation and dense outer contact/hard lists, or choose M adaptively so that the finite upper error is <=1/j at level j. With the G387 lower sequence this gives convergent exact spectral brackets and the G388 price brackets under its stated strictness and count conditions. This is an ordered constructive analytical limit, not a proved uniform simultaneous rate in every index. No discretization of the positive deformation block except the certified Fourier tail, no contact active region predetermined, and all physical linear screw shear channels retained.

## 91. Status after G394 (stage 715)

G389 extends the positive-reference theory to compact corrections and resolves the zero Fourier harmonic without removing relative rigid modes. G390 gives explicit geometry/material bounds on the geometric and periodic reference spectral tails using weighted cell projections, without computing G's eigenfunctions. G391–G392 derive the exact full membrane/bending eight-state Green transfer, the positive endpoint stiffness and arbitrary longitudinally invariant linear fold assembly, including zero mode, different physical orientations and cycles. G393 establishes explicit high-frequency membrane and bending point/average Green bounds; G394 transfers Loewner Gram enclosures to stable finite spectral certificates without unstable pseudoinverse perturbation assumptions. The symbolic polynomial integrals and bending traction identity were checked with SymPy; no full FE, full numerical benchmark, outward-rounded physical Green evaluation or independent audit was performed. General nonperiodic panel kernels and quantitative non-diagonal support approximation, certified numerical evaluation at high exponentials, general unilateral multi-copy contact structure, actual transition loads and sharp joint count/shear laws remain open. Closed form here means exact matrix exponentials, ordered series, finite Gram matrices and rigorous convergent limits; it is not an elementary global optimizer of all screw coordinates. Journal manuscript unchanged.


## 92. Explicit extension and coercive reference on finite rectangular panels (G395; stages 716–720)

Keep the G383 objective three-channel linear screw law, including fixed-area averaged tangential slip and, where bounded, point normal opening. The prestate is prescribed, the contact cone is homogeneous, and physical connectors are strictly interior in the reference. The following construction removes longitudinal periodicity, not the small-strain Kirchhoff–Love model. It uses no longitudinal or transverse modal ansatz for the physical displacement. All coordinates in §§92–96 may first be nondimensionalized with a fixed length, displacement and energy scale, identical for all equations and loads; below use ordinary area integrals and Euclidean derivative norms in these coordinates. To restore physical units scale the bilinear forms and dual loads together; no auxiliary periodic area is a physical load normalization.

Let each rectangular panel be (0,a)x(0,b), with positive a,b and independent product space Y=prod_i(H¹(Omega_i;R²) x H²(Omega_i)), with Omega_i the actual rectangle. Write the squared norm as ||v||²+||grad v||²+||w||²+2||grad w||²+||Hess w||² summed over panels. Suppose the measurable elastic constitutive energy has bounds alpha_i(||eps v||²+||Hess w||²)<=B_i<=beta_i(||eps v||²+||Hess w||²), 0<alpha_i<=beta_i<infty; this permits uniformly positive membrane/bending coupling, different materials and orientations. Let R0=sum_i rho_i(||v||²+||w||²), rho_i>0. This compact correction acts on ALL harmonics and is not an installed spring. E0=B+R0 is the positive reference, with R0 subtracted exactly in the stability form.

Here are explicit norm constants avoiding a hidden boundary Korn constant. Extend a scalar f across the left side in its normal coordinate x by 3f(-x)-2f(-2x), for -a/2<x<0, and across the right by 3f(2a-x)-2f(3a-2x), a<x<3a/2. Values and first normal derivatives match at the seams; tangential traces match too. Use the same rule for H¹ components when only an ordinary Sobolev extension is needed. Repeat in y. Each derivative up to order two has strip norm <=11 times its original norm by change of variables, so the extended derivative norm including the original and both strips is <=sqrt(1+2*121)<16 times the original norm in each direction. The two-axis bound is 256. Choose a product cutoff chi equal to 1 on the rectangle and on each outer strip equal to 1-3s²+2s³, s the normalized distance from the physical side; it and its normal derivative vanish at the outer boundary. Extend periodically on the auxiliary torus of periods 2a,2b. Put d1=||grad chi||_infty, d2=||Hess chi||_infty (Frobenius). Both are explicitly bounded by polynomial derivatives, e.g. d1<=3 sqrt(a^-2+b^-2), d2<=24(a^-2+b^-2)+9 sqrt(2)/(ab). Product differentiation with the above derivative norm yields a bounded right inverse J of restriction R from the torus product Z to Y, with
$$
\boxed{\|R\|\le1,\quad RJ=I,\quad \|J\|\le C_E=\max_i 1024(1+d_{1,i}+d_{2,i}).}\tag{G395a}
$$
The torus norm uses exactly the same integrated derivatives; by Parseval it has weights (1+|k|²)^m. The cutoff estimate follows by the triangle inequality: for m=2 the additional terms have norm at most (sqrt(2)d1+d2)||f||+2d1||grad f||, dominated by (3d1+d2)||f||_{H²,weighted}; m=1 is simpler.

For explicit Korn control, use a different H¹ vector extension across each side: tangential component has coefficients (3,-2), normal component (-3,4) at the same two reflected arguments. Both value traces match. The coefficients in the symmetric strain components nn,tt,nt are respectively (3,-8), (3,-2), (-3,4). The right-side derivatives have the same negative reflection factors. Thus L² displacement and strain norms separately increase by at most 16 per axis (for vector/tensor components use the same coefficient maximum and triangle inequality). Multiplication by chi adds only sym(v tensor grad chi). Periodic Fourier modes satisfy |k|²|vhat|²<=2|sym(i vhat tensor k)|², including k=0. Restrict back to the physical rectangle to obtain
$$
\|\nabla v\|²\le 4(256)^2(\|\epsilon v\|²+d_1²\|v\|²).
$$
For w, on each interval of length a use phi=6x(a-x)/a³, integral one, zero endpoints and ||phi'||²=12/a³. The fundamental theorem gives ||w'-int phi w'||<=a||w''||, while integration by parts gives sqrt(a)|int phi w'|<=sqrt(12)||w||/a. Apply along both coordinates and integrate the other:
$$
\|\nabla w\|²\le2\max(a,b)^2\|\nabla²w\|²+24(a^{-2}+b^{-2})\|w\|².
$$
Consequently define per panel
$$
c_i=\max\{4(256)^2,\ 1+4(256)^2d_1²,\ 1+4\max(a,b)^2,\ 1+48(a^{-2}+b^{-2})\}.
$$
With m0=min_i min(alpha_i,rho_i)/c_i and M0=max_i max(beta_i,rho_i), one has
$$
\boxed{m_0\|u\|_Y²\le E_0[u]\le M_0\|u\|_Y².}\tag{G395b}
$$
These intentionally conservative constants are explicit; no sharp convergence speed is inferred. The auxiliary extension is only an analytic tool. Free edges remain free, and all mechanically admissible relative rigid/affine fields remain in Y. Actual folds/supports will be imposed separately.

## 93. Exact nonperiodic whole-panel Green series from a redundant Fourier system (G396; stages 721–725)

Let Z have the auxiliary torus product Sobolev inner product above, with orthonormal basis e_l: Fourier functions normalized by torus area and divided by (1+|k|²)^{m/2}, m=1 for membrane components, m=2 for bending. Use real sine/cosine pairs or complex conjugate coefficients, equivalently. Let F_l=R e_l be their restrictions. They are NOT required to be orthogonal on the physical panel. Define bounded positive A_Z on Z by
$$
(z,A_Z z')_Z=E_0(Rz,Rz'),\qquad (z,b_f)_Z=f(Rz)
$$
(using the corresponding real or Hermitian convention for duals), for any continuous physical load f. Its explicit matrix entries are E0(F_l,F_h), and load coefficients f(F_l); the integrals are over the actual physical rectangles. For constant/piecewise constant coefficients on rectangular subregions they are elementary exponential integrals, including the zero frequencies; for arbitrary bounded measurable material the integrals themselves are input quantities. No boundary conditions have been assigned to the physical rectangle by this representation.

Let Z_0=(ker R)^perp. For z in Z_0, z is the minimum-Z-norm extension of Rz and ||z||<=||JRz||<=C_E||Rz||_Y. Thus A_Z has kernel ker R and on Z_0 has spectral bounds a0=m0/C_E² and b0=M0 (if using larger valid bounds, replace accordingly). In particular b_f lies in Z_0. Put theta=2/(a0+b0), q=(b0-a0)/(b0+a0)<1. The exact Riesz response of the finite free panel product is
$$
\boxed{G_0 f=R\,\theta\sum_{n=0}^\infty(I-\theta A_Z)^n b_f.}\tag{G396a}
$$
The geometric tail after n=p is bounded in Y by theta q^{p+1}||b_f||_Z/(1-q). Proof: the powers contract on Z_0; their sum solves A_Z z=b_f there; surjectivity of R then gives E0(G0 f,u)=f(u) for every u in Y. This is the natural free-boundary weak Green inverse (with the specified reference mass), including boundary traction loads whenever bounded. The proof uses the lower bound on Z_0 only, not a false inverse on all of Z. On unrestricted Z there is an infinite-dimensional redundant kernel. For numerical evaluation the rate may be extremely conservative. The exact series has no finite-dimensional displacement restriction. Its inner matrix products are bounded operator products, not absolutely convergent arbitrary reordering of multiple infinite sums. For fixed p they may be evaluated with nested Fourier projections by strong convergence, followed by p->infty; a practical error test independent of that order is G397.

For any finite list of normal point loads, averaged shear, support/fold trace tests, contact tests, or geometric-factor rows f_j, the uninstalled reference Gram entries are
$$
\boxed{K_{ij}=f_i(G_0 f_j)=\theta\sum_{n=0}^\infty(b_i,(I-\theta A_Z)^n b_j)_Z.}\tag{G396b}
$$
The series is absolutely convergent termwise with respect to n, reciprocal before any rounding, and valid for arbitrary aspect ratios and component counts. A point normal kernel is obtained by taking f_j as the bounded H² evaluation; general membrane or slope point kernels are not asserted. This is a closed operator series in the accepted sense of AGENTS.md, not a finite elementary expression. For nonrectangular domains the abstract result still holds if a bounded right inverse of an explicit restriction representation and two-sided E0 bounds are supplied; the explicit rectangular constants do not transfer automatically.

## 94. Two-sided finite Green Gram enclosures by a dual residual (G397; stages 726–730)

For finite Fourier index cutoff J let Y_J be the span of the restricted basis and solve the positive reference Riesz equation on this span (eliminate any redundant columns exactly). Let g_{j,J} denote the result and r_j=f_j-E0(g_{j,J},.). Then K_J=(E0(g_{i,J},g_{j,J})) and K-K_J is the Gram of the exact energy errors. Restriction Fourier spans are dense by G395a, so g_{j,J}->G0 f_j in energy. Since r_j(u)=r_j(RJu), Parseval and G395 give
$$
\boxed{e_j= \frac{C_E²}{m_0}\sum_\ell |r_j(F_\ell)|²\ \ge\ \|G_0f_j-g_{j,J}\|_{E_0}²,\qquad
K_J\preceq K\preceq K_J+(\sum_j e_j)I.}\tag{G397a}
$$
The identity matrix is in consistently scaled observation coordinates. For the residual upper bound the full Fourier sum need not be left unevaluated. Every row of the form sum_{|alpha|<=m} int h_alpha D^alpha u, h_alpha in L², has squared torus-dual tail bounded, term by term, by the Parseval tail of the zero-extended h_alpha: |k^alpha|²/(1+|k|²)^m<=1. That tail is ||h_alpha||² minus the retained Fourier squares. Combine the square roots of tail bounds by triangle inequality for multiple terms in a row, and add independent panel/component squared tails. The residual E0(g_{j,J},.) has precisely such kernels even for variable bounded coefficients. Boundary trace rows expressed through a bounded volume lift, or supplied by another rigorously bounded dual Fourier tail, can be treated too; no generic computable tail for an unspecified bounded functional is promised.

For a unit bending point row, using auxiliary area A_T=4ab, c=min(pi/a,pi/b), and q=max(|n1|,|n2|), the shell q has 8q modes, |k|>=cq, so at integer cutoff L>=1
$$
\boxed{\sum_{q>L}|F_k(x_0)|²\le \frac{4}{A_T c^4 L²}.}\tag{G397b}
$$
This follows by sum_{q>L} q^-3<=1/(2L²). It holds on the closed physical rectangle for the mathematical evaluation row, not permission to install an edge connector. Arbitrarily located interior normal points and all L² footprint-averaged shear channels therefore have explicitly certifiable tails. Combine point and distributed residual terms before squaring via the same triangle bound. Choose the residual cutoff independently of J and increase until its tail is below the desired error. Exact full residual norm goes to zero as J increases by continuity and energy convergence. The resulting bracket converges for each fixed finite list; with outward-rounded integrals, linear algebra and residual bounds it is also a numerical certificate. This paragraph is a derivation of the enclosure, not a reported interval evaluation of a physical benchmark.

## 95. General non-diagonal support and fold elimination (G398; stages 731–735)

Let X be the closed physical linear subspace of Y imposing the actual end supports, folds and common gauge (if used). No physical periodicity or separability is needed. Let X=intersection_j ker t_j for bounded scalar tests t_j. Such a countable total family exists in the separable Hilbert setting by taking a dense family of Riesz vectors in X^perp. For concrete trace equalities one may take dense dual trace tests on the actual sides, with the correct spatial orientation and rotation maps. For first M tests, assemble the uninstalled joint Gram from G396–G397, blocks K_ff,K_ft,K_tt. The exact finite-test Green on X_M is
$$
\boxed{K_{X_M}=K_{ff}-K_{ft}K_{tt}^{\dagger}K_{tf},\qquad
K_X=\lim_{M\to\infty}K_{X_M}.}\tag{G398a}
$$
Here daggers are exact range inverses; no subtraction of unrelated singular matrices. Proof: subtract the E0-orthogonal projection onto span of the t_j Riesz vectors. These nested projections converge strongly by the Pythagorean identity, yielding decreasing Loewner Grams with the true constrained Green as limit. The construction includes arbitrary coupled end constraints, unequal lengths, cycles and longitudinally varying linear support relations. It does NOT prescribe which rotation relations hold physically across a fold.

A conditional quantitative estimate is also available. Suppose X=ker T for bounded T:Y->Z_t into a Hilbert trace space, T has closed range and a right inverse on its range with norm beta in the E0 norm. For finite-test Riesz responses g_{j,M}=P_{X_M}G0 f_j,
$$
0\preceq K_{X_M}-K_X\preceq \beta²\sum_j\|Tg_{j,M}\|_{Z_t}² I.\tag{G398b}
$$
Indeed P_X g_{j,M}=P_X G0 f_j, and the distance from g_{j,M} to X is at most the norm of the lift of T g_{j,M}. The error Gram and trace bound prove the inequality. A specific trace lifting estimate must be furnished to evaluate beta; closed range or a uniform constant for arbitrary coupled support tests is NOT inferred. Without it, (G398a) is still exact and monotonically convergent with no asserted universal rate.

For rigorous finite outer stability tests it is preferable not to evaluate the Schur difference using imperfect Grams. Keep the unconstrained joint Gram K with support tests as extra homogeneous equality rows in G394b. Loewner monotonicity survives the equalities. A true lower stability-index witness must satisfy ALL physical supports, contact and hard constraints, not just the finite tests. Dense outer support tests are handled by the same bounded weak-compactness argument of G387: a sequence of maximizing fields with bounded energy has a weak cluster point obeying every eventually tested equality and inequality, and compact geometric/reference work converges. This proves convergence in the ordered/adaptive limit but not a uniform trace-projection rate. Exact folds and free longitudinal edges of the original reference are unchanged.

## 96. Whole-domain spectral characteristic without artificial poles (G399; stages 736–739)

In the physical compatible Hilbert space X with E0 metric use the notation of G389: R0 represented by R_c, geometric work by G, installed screw stiffness by W*W, where W is the stack of the square-root weighted G383 normal and shear observations (zero channels allowed). The target pencil is L_s+W*W with L_s=I-R_c-sG. This is real selfadjoint for real s. R_c is compact by Rellich and the bounded compressive transverse-gradient geometric form is compact; more general geometric forms require their own compactness proof. In particular no membrane-gradient initial stress is silently included in this assertion.

Here a full rectangular panel gives an explicit Hilbert–Schmidt certificate. G390b bounds G by positive finite-rank cell projections with rank O(h^-2) and residual O(h²). For R_c in G395, project both membrane and bending displacements onto cell constants; the Poincare bound on the mass residual is <= max_i rho_i h_i²/(pi² m0) in E0 units. Its rank is at most three times the cell count. Thus the eigenvalues of each positive compact operator have O(j^-1) upper bounds by choosing square meshes of increasing integer divisions and using min-max. Both are Hilbert–Schmidt; restriction to X only reduces the variational bounds. A finite list of installed ports is not necessary for this argument if the installed operator remains bounded and nonnegative. Put A=I+W*W (or its bounded positive distributed analogue), and define
$$
T_s=A^{-1/2}(R_c+sG)A^{-1/2}.
$$
For real s the pole-free regularized determinant is
$$
\boxed{\mathcal D(s)=\prod_{\ell}(1-\mu_\ell(T_s))e^{\mu_\ell(T_s)}.}\tag{G399a}
$$
Nonzero eigenvalues are repeated with multiplicity; zero terms are one. The product converges because sum |mu_l|²<infty and log[(1-mu)e^mu]=O(mu²) for sufficiently small |mu|. Any finitely many larger factors are retained including zero factors. Hence its zero set is exactly the bilateral singular set, with geometric nullity equal to multiplicity of eigenvalue 1 of T_s, not necessarily the order of the scalar determinant as a function of s. It does not divide by an uninstalled eigenvalue, so multiple free poles and invisible modes are retained. R_c must be subtracted; common gauge modes must be removed physically if a nontrivial load spectrum is sought. A surviving zero-energy/zero-geometric-work mechanism can make the determinant vanish identically, not a buckling load at every s. If the installed physical elastic form is coercive then the usual first positive root is the bilateral critical load, as in G8. The determinant itself is not a contact criterion or an inertia count.

For finite W, an alternative explicit bordered characteristic complements the existing G4/G8 inertia identities. At ANY fixed real s let Z_s=ker L_s, Q the orthogonal projection onto its complement, Z an orthonormal inclusion of the kernel coordinates, H_s=WQ(L_s|_{Z_s^perp})^{-1}QW*, W_z=WZ. The inverse on the complement exists by compactness, including at a pole (negative eigenvalues on that complement are retained). Writing p=Wu and u=Zz-Q(L_s|_{Z_s^perp})^{-1}QW*p yields the exact finite system
$$
\boxed{
\begin{pmatrix}0&W_z^*\\-W_z&I+H_s\end{pmatrix}\binom{z}{p}=0.}\tag{G399b}
$$
Its kernel maps bijectively to the installed pencil kernel: the first row enforces solvability in the bare kernel, the second enforces p=Wu; a zero reconstructed u gives p=z=0. If the bare kernel is empty, the determinant is det(I+H_s); if not, use the actual bordered matrix without dividing by the bare determinant. In particular dim ker(installed pencil)>=dim ker L_s-rank W_z, representing exactly the surviving invisible bare modes as a subspace, without claiming that these exhaust the installed nullity. This is a singularity test, not a PSD test, so use G8 for inertia and G400 for unilateral stability.

## 97. General finite-length full-cone spectral certificate with simple screw shear (G400; stages 740–743)

For the original homogeneous admissible cone H in X use the positive-reference quotient
$$
\boxed{\mathscr R(s)=
\sup_{u\in H\setminus\{0\}}\frac{R_0[u]+sG[u]}{E_0[u]+\|Wu\|²}.}\tag{G400a}
$$
The empty nonzero-cone case may be assigned index zero. Stability (nonnegative incremental quadratic work) is equivalent to R<=1, directly by subtraction, regardless of multiplicity, rigid modes, nonparallel orientations or contact active regions. At finite shear the linear channels W contain sqrt(k_n) delta_n and sqrt(k_s1),sqrt(k_s2) times the two averaged slips, with no nonlinear bolt law. For infinite shear retain the full actual specified hard dictionary as equalities, not merely a finite purchased-site surrogate. The cone and compatible space must be those of the given prestate. If G is nonnegative, the stability interval is monotone in s; the critical load is the supremum of nonnegative stable targets, with the usual possible infinity and zero cases.

For a finite outer list of support/contact/hard tests, approximate D_s=R_c+sG from below as in G390 and G399 with 0<=D_s-D_{s,h}<=epsilon I for s>=0; reference mass cell residual and geometric residual are independent of screw positions and stiffness. Stack their factor rows, W and the finite equality/inequality rows in F; compute the uninstalled Gram via G396–G397. G394 then yields the rigorous upper index V(K^+)+epsilon. Independently use actual feasible fields to bound from below. For fixed finite lists first refine the Gram until its required tolerance is reached; then refine the geometric/reference factors and the outer lists, or use an adaptive diagonal as G394. Weak compactness, compact work and dense actual tests give convergence to the exact index; admissible lower fields can be taken from a dense set in the cone in the abstract separable space. Constructing such fields efficiently and with quantitative rates in arbitrary contact geometry remains a separate problem. No fixed active region or presumed deformation wavelength is introduced. If a valid bracket straddles 1 it does not certify stability or instability; strictness is needed for finite termination and fixed-count price upper convergence retains G388's caveat.

The combination G395–G400 is an analytical extension of G389–G394 to finite rectangular panels with non-diagonal linear supports, arbitrary orientations and bounded positive constitutive coupling under the stated compact geometric-work hypotheses. It is not a new elementary global placement optimizer. Matrix entries, norm bounds and residual formulas are given on the full physical domains. The result remains valid for the original two free-longitudinal-edge sheets with strictly interior screw footprints. Finite length is now supported by an explicit reference series, whereas a single-mode periodic transfer is merely an efficient special case.

## 98. Status after G400 (stage 744)

New: explicit finite rectangular panel extension/coercivity, exact redundant-Fourier reference Green series with geometric outer error, computable residual-based Green Gram enclosures for point opening and distributed shear, general non-diagonal support/fold elimination (quantitative if a stable lift is known), pole-free bilateral determinant and finite pole border, and integration into the complete unilateral spectral certificate. No additional screw constitutive complexity. No periodic physical end condition. The reference correction is exactly removed. The auxiliary Fourier representation retains all admissible fields.

Verification: small exact SymPy checks of reflection, cutoff, redundant frame identity, residual identity and bordered nullity were executed; see verification/finite_panel_series_checks.py. They do not prove the continuum arguments or validate physical loads. No full FE, full regression suite, outward-rounded physical Green evaluation, independent mathematical audit, external theorem build or experiment was performed. Open: actual reference/folded benchmark evaluation; stable lift constants for specific non-diagonal support maps; quantitative simultaneous contact/hard-list refinement; general nonrectangular charts without supplied extension/energy constants; G179–G224 recovery; actual transition, finite-layout global optimizer and sharp joint count/shear law. The journal manuscript is unchanged. The new determinant is a bilateral singularity diagnostic, not a replacement for the G400 cone or G8 inertia test.


## 99. Exact observation-deficit envelope for an arbitrary homogeneous contact cone (G401; stages 745–749)

The existing G6–G9 already solve bilateral endpoint and reaction-price classification; G303–G304 cover a specific membrane-condensed fixed-normal shear limit. The new question is full-field simultaneous normal/shear hardening on a fixed finite physical layout with an arbitrary closed convex homogeneous contact cone, and in particular which rate is possible without a contact regularity hypothesis.

Use the actual compatible space V of G383/G400, with a fixed positive reference norm, common gauges removed only when justified. All bilinear forms are real, in the no-common-half convention, and all equations may be expressed in consistently nondimensionalized load/energy/port coordinates. B is bounded nonnegative, G bounded nonnegative compact, H a weakly closed homogeneous cone. For actual linear screws let C=(C_n,C_t) be the stack of bounded observations including base directional square-root weights and signed eccentricities. C_t contains the two averaged tangential slips, C_n the legitimate point gap or averaged normal channel. Both longitudinal edges of the original reference remain free and actual footprints strictly interior. Zero base channels are omitted. For a common multiplier kappa>0 define lambda(kappa)=inf_{u in H,G[u]=1}(B[u]+kappa||Cu||²). The exact hard ceiling is
$$
d=\inf_{u\in H\cap\ker C,\ G[u]=1}B[u].
$$
Assume for this section that B[u]+||Cu||²>=c||u||² on H, c>0, and a hard normalized field exists (so d finite). This coercivity is a physical observability hypothesis, not a deletion of relative rigid modes. It follows for B coercive off a finite kernel if H intersect ker B intersect ker C={0}, by the usual compact-kernel contradiction. If H has no G-positive field the critical load is infinite; if only the hard normalized set is empty the limit is infinity by the compactness proof below. If the observability hypothesis fails, use G400 directly; the normalized compactness and rates below are not automatic.

For r>=0 introduce the exact hard deficit modulus
$$
F(r)=\max_{\substack{u\in H,\ G[u]=1\\\|Cu\|\le r}}(d-B[u]).
\tag{G401a}
$$
This is a nonnegative nondecreasing function bounded above by d. Attainment: test a hard minimizer (itself attained by coercivity on the hard cone and compact G); a maximizing sequence can have B<=d+1, so bounded r implies a bounded energy norm; weak subsequences preserve the constraints and G normalization and the deficit is weakly upper semicontinuous. Also F(0)=0 and F(r)->0 as r downarrow 0 by the same compactness argument. F can fail to be concave.

Then the exact finite-kappa deficit is
$$
\boxed{d-\lambda(\kappa)=\sup_{r\ge0}\{F(r)-\kappa r²\}.}\tag{G401b}
$$
Indeed every normalized field supplies r=||Cu|| for one inequality; every maximizing field of F(r) has penalty at most kappa r² for the other. The supremum is attained for kappa>0 (alternatively take a minimizing field for lambda). In particular lambda is nondecreasing concave and continuous for kappa>0, and lambda(kappa)->d, with no active region fixed. For d=infinity, if lambda(kappa_j) bounded along kappa_j->infinity, bounded near-minimizers would converge weakly to a hard normalized field, a contradiction. No assertion of a finite deficit in that case.

The EXACT endpoint threshold in the finite d case is
$$
\boxed{\kappa_*=\sup_{r>0}\frac{F(r)}{r²}\in[0,\infty],\qquad
\lambda(\kappa)=d\ \Longleftrightarrow\ \kappa\ge\kappa_*.}\tag{G401c}
$$
This is a reformulation of the full-field target penalty ratio, now in a single nonnegative scalar argument. The relevant new information is the modulus and its duality with saturation, not a new elementary global location optimizer.

## 100. Sharp modulus-to-saturation theorem, without a prescribed power (G402; stages 750–754)

Suppose F(r)~a r^beta as r downarrow 0 with a>0, 0<beta<2. Every r maximizing G401b can be confined to r<=sqrt(d/kappa) since the value at zero is zero. For any epsilon>0, bound F(r) between (a-epsilon)r^beta and (a+epsilon)r^beta on that shrinking region. The maximum over all r>=0 of A r^beta-kappa r² is attained at r=(A beta/(2 kappa))^(1/(2-beta)). For the lower bound evaluate this explicit point, which tends to zero; for the upper maximize the upper power globally. Sending epsilon to zero gives
$$
\boxed{
d-\lambda(\kappa)\sim
a(1-\beta/2)(a\beta/2)^{\beta/(2-\beta)}
\kappa^{-\beta/(2-\beta)}.}\tag{G402a}
$$
A one-sided F(r)<=A r^beta near zero gives the corresponding upper order and coefficient bound, and a lower power bound gives the corresponding lower estimate. If F(r)=O(r²) near zero, G401c gives a finite exact endpoint because F<=d elsewhere. In particular beta=1 gives coefficient a²/4, not a universal unit coefficient. If F/r² is unbounded, no finite endpoint. No assertion that a power asymptote exists in the general cone.

An exact inverse relation clarifies what finite-load data determine. Put f(t)=F(sqrt(t)), t>=0, Delta(k)=d-lambda(k), and include Delta(0)=sup_t f(t) (the unconstrained infimum of B, not necessarily attained). Define
$$
\widehat f(t)=\inf_{k\ge0}\{\Delta(k)+kt\}.
\tag{G402b}
$$
This is the smallest upper semicontinuous nondecreasing concave majorant of f on [0,infinity): each supporting affine majorant has nonnegative slope (negative slopes cannot majorize f>=0 on an unbounded interval); separation of the hypograph of a closed concave function or elementary supporting lines gives the reverse characterization. At t=0 both sides are zero by saturation. Each affine function majorizes f by G401b, and using the infimum preserves concavity and upper semicontinuity. Also sup_t(hat f(t)-kt)=Delta(k), since hat f<=Delta(k)+kt and hat f>=f. Thus load measurements determine the concave majorant, not necessarily f itself. This is a scalar closed convex duality identity, not a claim that the original cone geometry is known from the load.

## 101. Contact regularity is the missing mechanical condition (G403; stages 755–759)

The following sufficient hypothesis is local on the normalized sublevel B<=d, ||Cu||<=r0; all such fields are bounded by G401 coercivity. Suppose the distance to the true hard cone H0=H intersect ker C obeys
$$
\operatorname{dist}(u,H_0)\le L\|Cu\|^\gamma,\qquad 0<\gamma\le1,
\tag{G403a}
$$
on that sublevel, in the fixed energy norm. Use h=P_{H0}u (or a near-best lift; H0 is closed convex), so ||h|| is bounded. The hard target form Q_d=B-dG is nonnegative on H0, even for G[h]=0 since B>=0. Hence for G[u]=1,
$$
d-B[u]=-Q_d[u]\le Q_d[h]-Q_d[u]
\le\|Q_d\|\,(\|h\|+\|u\|)\|h-u\|.
$$
Taking F maximizers gives F(r)<=A r^gamma with an explicit A from the sublevel radius, L and ||Q_d||. G402 implies deficit O(kappa^-gamma/(2-gamma)). In particular linear metric regularity gives O(1/kappa). This estimate needs neither an isolated mode nor a preselected contact region. A bounded right inverse of C in the ambient space alone DOES NOT establish G403a: the corrected field may violate unilateral contact.

For finitely many linear contact inequalities H={u:Lu>=0}, L:V->R^m, G403a with gamma=1 does hold. Let D=(L,C), P=ran D, a finite-dimensional subspace, and D^dagger its bounded minimal lift. In P the hard feasible polyhedral cone is P intersect {l>=0,c=0}. The finite-dimensional Hoffman error bound for linear equalities/inequalities gives dist_P((Lu,Cu),P intersect {l>=0,c=0})<=h||Cu|| for Lu>=0. For completeness, on each active face the nearest-point residual belongs to a cone generated by finitely many inequality normals and equality normals; take a linearly independent subset of the active generators modulo the equality space, with nonnegative inequality coefficients (eliminate dependent generators while preserving signs). In each such subset the norm of the coefficients is bounded by the reciprocal of the smallest positive singular value of its generator matrix. Dotting the residual with the difference of the original and projected points bounds the squared residual by coefficient norm times the violated constraint norm; active inequalities contribute only their negative violations. Taking the maximum over the finite independent subsets gives a finite h (zero-dimensional trivial cases omitted). Lift the correction by D^dagger to get dist(u,H0)<=||D^dagger||h||Cu||. This proof includes redundant contact and connector rows. The constant may diverge as the contact list grows. A true continuum contact cone is not replaced by a fixed finite list.

## 102. Exact finite-contact saturation dichotomy and coefficient selector (G404; stages 760–765)

In addition to G401, suppose B+||C.||² is coercive on ALL V, not just H, and H has finitely many homogeneous linear inequalities Lu>=0. For each subset I of contact rows let V_I={u:L_i u=0,i in I}. Write lambda_I(kappa) for the unconstrained bilateral first quotient on V_I, infinity if no G-positive field. At any positive kappa with finite lambda, choose a normalized minimizing u and let I be its actual zero rows. The target form is nonnegative on H and zero on u. For every v in V_I both u+tv and u-tv are feasible for sufficiently small |t| (finitely many strictly positive other rows). Expanding the quadratic gives Q_installed(u,v)=0 and Q_installed[v]>=0. Therefore lambda(kappa)=lambda_I(kappa). Conversely any normalized bilateral first field in V_I that satisfies all inequalities is a trial field for the cone. Thus
$$
\boxed{\lambda(\kappa)=
\min_{I:\ E_I(\kappa)\cap H\cap\{G=1\}\ne\varnothing}
\lambda_I(\kappa),}\tag{G404a}
$$
where E_I is the bilateral first eigenspace. The set is nonempty; testing an entire multiple eigenspace is necessary, not one chosen eigenvector. The count is finite, including I empty.

Let d_I be the hard ceiling of V_I. Each lambda_I increases to d_I by the bilateral compactness argument. Only I with d_I=d can be selected along an unbounded sequence of kappa, because lambda->d. For each such I the G6–G9 reaction decomposition, or G405 below with a common multiplier, gives either exact finite attainment when its hard first-eigenspace reaction R_I is zero, or
$$
d-\lambda_I(\kappa)=a_I/\kappa+O(\kappa^{-2}),\qquad a_I>0.
$$
Here a_I is the largest eigenvalue of R_I R_I^* in G-orthonormal hard coordinates and the Euclidean attainable port coordinates (base square-root weights already in C). If the port range is zero, take a_I=0. There are finitely many candidates; all d_I differing from d are eventually excluded. The continuous function kappa(d-lambda(kappa)) has all its cluster points in the finite set of a_I, with 0 for endpoint faces. It is bounded, so its cluster set at infinity is connected (intermediate value theorem between any separated subsequential values). Consequently it converges to one candidate a_*. If a_*=0, some zero-reaction face must be selected at arbitrarily large kappa; on that face the bilateral endpoint is exact, hence the cone reaches d at finite kappa and stays there. If a_*>0, no finite endpoint and the first-order law is exact:
$$
\boxed{\text{finite exact attainment, or }\quad
d-\lambda(\kappa)\sim a_*/\kappa,\quad a_*>0.}\tag{G404b}
$$
Indeed once the cluster coefficient is selected, all other coefficients are eventually excluded and the remainder is O(kappa^-2), since finitely many face remainders are involved. This improves the generic error-bound rate for finite contact. Selection is by G404a, not by simply maximizing a_I over all equality faces without checking feasibility. G404 does not establish a uniform rate as contact tests become dense, nor an exact coefficient for continuum unilateral contact.

## 103. Uniform bilateral anisotropic normal/shear hardening (G405; stages 766–771)

For fixed finite layout, H=V, keep the full-space coercivity B+||C.||²>=c||.||² and assume a finite hard d. This refines the earlier total-price expansion G9 for independent normal and shear stiffness multipliers tending to infinity at arbitrary relative speeds. Write Z=ran C with its induced Euclidean metric, H_n=P_n^*P_n, H_t=P_t^*P_t where P_n,P_t are coordinate restrictions; H_n+H_t=I_Z even when the channel observations are redundant. Set
$$
D=k_n H_n+k_t H_t,\qquad k_{\min}=\min(k_n,k_t)>0.
$$
If a block is absent its H is zero, so a lower bound on D on Z can be used instead of k_min. All actual base per-site/directional stiffness factors are included in C, and k_n,k_t are dimensionless multipliers. No independent rotational spring.

Choose hard first eigenspace U G-orthonormal, Y={v:G(U,v)=0}, F=Y intersect ker C, lift J:Z->Y. The bounded positive inverse on F near s=d exists by the hard complementary gap; if F is zero omit it. Set Rz=Q_d(U,Jz), and M(s)=J^*Q_s J-L_s^*(Q_s|_F)^-1 L_s with L_s=Q_s(F,J). R does not depend on the lift in Y since Q_d(U,F)=0. For s=d-delta, G6/G9 square completion gives after eliminating F the exact form
$$
\delta|a|²+2a^T Rz+z^T(D+M(s))z.
$$
For s in a fixed neighborhood below d choose a finite M_*>=sup ||M(s)||. At large k_min, D+M(s)>0, and stability iff
$$
\delta I-R(D+M(d-\delta))^{-1}R^*\succeq0.
\tag{G405a}
$$
Since lambda tends to d when k_min->infinity (comparison to the common multiplier), at the actual first load this matrix has smallest eigenvalue zero: a strict positive margin would give coercivity of every block and permit a larger load. The Schur expression is valid also at delta=0. Thus with A(D)=lambda_max(RD^-1R^*) and epsilon=M_*/k_min<1,
$$
\boxed{\frac{A(D)}{1+\epsilon}
\le d-\lambda(k_n,k_t)\le
\frac{A(D)}{1-\epsilon}.}\tag{G405b}
$$
Use (1-epsilon)D<=D+M<=(1+epsilon)D and inverse order. If R=0, d is exactly attained once D+M(d)>=0. Otherwise A(D)>0 for every finite positive D and
$$
d-\lambda(k_n,k_t)=A(D)[1+O(k_{\min}^{-1})].
\tag{G405c}
$$
This is a uniform RELATIVE estimate, even when one multiplier grows arbitrarily faster than the other. For an independent full product range Z, D^-1 is block diagonal, so A(D)=lambda_max(R_n R_n^*/k_n+R_t R_t^*/k_t). With one hard mode this is a sum of the two squared reaction norms divided by their multipliers; with multiple modes the maximum of the combined reaction matrix is generally not the sum of the two maxima. For redundant ports use the compressed D on Z, not separate inverses of H_n,H_t. With k_n=k_t=kappa recover A=||R||²/kappa and O(kappa^-2) absolute remainder, as used in G404. If d=0 and B>=0 then R=0 (polarization of B on hard null fields), so the exact zero ceiling is consistent. These are fixed-layout results, not estimates uniform in count or shrinking footprints.

## 104. Exact two-channel cone envelope and counterexamples to universal hardening powers (G406; stages 772–778)

For G401 with both channel groups define
$$
F_{nt}(r_n,r_t)=\max_{\substack{u\in H,G[u]=1\\
\|C_nu\|\le r_n,\ \|C_tu\|\le r_t}}(d-B[u]).
$$
The same compactness and elementary penalty argument gives
$$
\boxed{d-\lambda(k_n,k_t)=\sup_{r_n,r_t\ge0}
\{F_{nt}(r_n,r_t)-k_n r_n²-k_t r_t²\}.}\tag{G406a}
$$
The exact finite endpoint region is the intersection of closed half-spaces k_n r_n²+k_t r_t²>=F_nt(r_n,r_t) for every nonnegative pair. It is convex and upward closed, possibly empty. For a target s<=d replace F_nt by F_nt-(d-s) on the right; this is the exact normal/shear stiffness feasibility region for that layout. Along any fixed positive ratio one can use G402 on its weighted radial modulus. This is not a generally separable formula or an optimized count law.

**Counterexample 1 (arbitrarily slow positive powers with just one finite port).** In real coordinates (x,y,z) choose B=x²+y²-2yz+2z²>0 off zero, G=z², C=x. Let H be z>=0, x>=0, |y|^p<=xz^(p-1), p>1 (at z=0 require y=0). This is the closed convex epigraph cone of the perspective of |y|^p, so it is an intersection of homogeneous linear inequalities. At G=1 one has z=1, hard x=0 implies y=0 and d=2. The exact minimizer has x=y^p and y in (0,1), unique by strict convexity, satisfying
$$
y+p(1+\kappa)y^{2p-1}=1.
$$
Thus y~(p kappa)^-1/(2p-1), and direct substitution gives
$$
\boxed{d-\lambda(\kappa)=
(2-1/p)y-(1-1/p)y²
\sim (2-1/p)p^{-1/(2p-1)}\kappa^{-1/(2p-1)}.}\tag{G406b}
$$
This independently agrees with G402 since F(r)~2r^(1/p). All assumptions of G401 hold, rank C=1, and B itself is positive definite. The hard contact geometry, not an increasing port rank or vanishing Green eigenvalue, changes the rate. One can add any coercive stable field or independent shear channel without changing the critical minimizer. This is an abstract contact-cone counterexample, not a claimed physical Kirchhoff–Love plate realization.

**Counterexample 2 (no positive power law).** Replace |y|^p by an even convex h(y) equal to exp(-1/|y|) for 0<|y|<=1/4, h(0)=0, and extend linearly with its positive tangent slope for |y|>=1/4. It is convex, since h''=exp(-1/y)(1-2y)/y^4>0 on the positive small interval, and derivatives match at the continuation point. Use the closed perspective epigraph cone x>=z h(y/z), z>0 with its closure at z=0. At z=1, hard y=0, d=2. The positive minimizer y->0 by G401 and satisfies y+(1+kappa)exp(-2/y)/y²=1 for large kappa. Hence 2/y=log(1+kappa)-2 log y-log(1-y), which implies y~2/log kappa because y log y->0. The deficit is 2y-y²-(1-y)y²=2y-2y²+y³, so
$$
\boxed{d-\lambda(\kappa)\sim4/\log\kappa.}\tag{G406c}
$$
This rules out a universal positive power even for a fixed finite port and a coercive full quadratic form under the general cone hypotheses. Determining the actual physical cone modulus, or showing additional regularity for it, is indispensable; do not identify a general abstract epigraph with a specific two-sheet contact geometry.

## 105. Status after G406 (stage 779)

New: exact scalar and two-channel deficit envelopes, endpoint criterion and inverse concave majorant; sharp modulus-to-rate transfer including coefficient; local contact-to-hard metric regularity bound; finite-contact exact face selector and finite endpoint versus inverse-first-power dichotomy; uniform relative bilateral two-channel reaction asymptote even at diverging stiffness ratio; explicit arbitrary slower-power and logarithmic abstract counterexamples. These extend G6–G9 and G303–G304 rather than re-proving their price classifications. No prescribed single buckling mode, symmetric geometry, fixed unilateral active region or complicated screw constitutive law is used. G401–G403 require normalized compactness/coercivity on H; G404–G405 require coercivity on the whole compatible space and finite contact list for G404 or bilateral contact-free space for G405. True continuum-contact exponents and coefficients are NOT determined by finite face selection; no claim that the abstract counterexamples occur in the reference plate. Open: actual reference/folded Green and reaction evaluation; proof of continuum contact regularity or explicit physical counterexample; layout-uniform reaction/deficit bounds as count changes, finite-placement optimization and sharp joint count/shear law; G179–G224 recovery. Journal unchanged. Small exact symbolic checks executed, not a continuum proof audit or full FE.


## 106. Exact shear-compatible lift and a normal-stiffness-uniform shear estimate (G407; stages 780–784)

Continue G401–G406 with the full compatible space V, fixed prescribed prestress, nonnegative B and compact nonnegative G, and weakly closed convex homogeneous contact cone H. Keep all physical relative rigid modes; assume B+||C_n.||²+||C_t.||² >= c||.||² on H after legitimate common gauges only, as in G401. Both observation groups are finite, bounded, and include square roots of fixed base stiffnesses. Actual tangential channels are finite-area averaged linear slips, with signed eccentricities. The dimensionless multipliers k_n,k_t refer to the common fixed stiffness scales, not to a stiffness ratio. Work in the same energy/no-common-half and load convention throughout, with fixed nondimensional length and observation scales when logarithms are used. Assume the simultaneous hard ceiling d is finite and G-positive hard fields exist.

Define the closed linear space L = (H intersect -H) intersect ker C_n. A sufficient condition for eliminating shear without changing contact or normal port work is
$$
\boxed{C_t L=C_t V.}\tag{G407a}
$$
This is an exact finite-rank test: for an orthogonal projector P_L in the chosen positive reference metric, ran(C_t P_L C_t*)=ran C_t. On the common range a bounded right inverse is
$$
J_t=P_L C_t^*(C_tP_L C_t^*)^\dagger,\qquad C_t J_t=I_{\operatorname{ran}C_t}.
\tag{G407b}
$$
For real physical row matrices the adjoints are reference Riesz adjoints, not a discretized transpose of a point slope. If u in H, then h=u-J_t C_tu belongs to H (addition of any lineality vector preserves a convex cone), C_nh=C_nu and C_th=0. One can use any smaller closed admissible lift subspace inside L. If G has only transverse-gradient work and the lift is purely membrane, G[h]=G[u] exactly; otherwise the normalization is controlled as below.

Let d_t(k_n)=inf_{H intersect ker C_t,G=1}(B+k_n||C_n.||²). Then for all k_n,k_t>=1,
$$
\boxed{0\le d_t(k_n)-\lambda(k_n,k_t)\le A_t²/(4k_t).}\tag{G407c}
$$
Here A_t is a finite constant independent of k_n and k_t, for this fixed layout. Proof: take an attained normalized soft minimizer (or a bounded near-minimizing sequence). Its value is <=d; hence ||u||<=M=sqrt(d/c) and ||C_tu||<=sqrt(d/k_t). If r_t=||C_tu||, then ||h-u||<=||J_t||r_t. For r_t<=1, ||h||<=M+||J_t|| and boundedness of B,G yields |B[h]-B[u]|<=b r_t and |G[h]-1|<=g r_t with b=||B||(2M+||J_t||)||J_t|| and g defined identically with G. The unnormalized normal work is unchanged and B[u]+k_n||C_nu||²<=d. When g r_t<=1/2, dividing by G[h] gives d_t(k_n)<= B[u]+k_n||C_nu||²+2(b+dg)r_t. For larger r_t use d_t<=d and nonnegative B+normal work, increasing the constant to A_t=max(2(b+dg),d/r_*) with r_*=min(1,1/(2g)) (take 1/(2g)=infinity when g=0). Therefore d_t-lambda<=A_t r_t-k_t r_t²<=A_t²/(4k_t). If d=0 the result is immediate. No assumption of isolated critical modes or fixed active contact, and no restriction on the ratio k_n/k_t. Unlike the shear-only expansion G304, this is a uniform one-sided rate with a varying normal multiplier; it is not a sharp coefficient. The finite lift may be ill-conditioned as sites move, counts grow or footprints shrink.

For a general finite multi-panel network with contact and normal observations depending only on transverse fields, a purely membrane lift subspace is contained in L. Test its actual shear observation range rather than assuming it. In the co-oriented two-sheet reference with independent membrane fields and fixed signed eccentricity e_i on each sheet, every slope-slip contribution is the same averaged observation applied to the admissible membrane field e_i grad w_i (H¹). With free membrane fields this proves (G407a) on the membrane subspace, even for redundant or rational-period footprint rows. With essential ends the same conclusion holds if compactly supported H¹ membrane increments are admissible and all finite footprints have positive clearance: multiply e_i grad w_i by a smooth cutoff equal to one on their union. It also holds for co-oriented networks when the signed offset field is common per panel over all its ports and the lift respects the actual supports. Different offsets per port, inclined normal channels depending on membrane displacement, and membrane-coupled folds need their own range test; do not assume the reference argument applies.

## 107. Local two-dimensional borderline estimates on physical panels (G408; stages 785–788)

The next results apply to the physical parallel two-plate overlap, without a prescribed contact region or mode. Work in a fixed length unit and take a finite set of distinct point-normal positions p_i strictly inside the overlap with positive clearance (coincident positive-weight rows may be grouped). Choose disjoint closed disks of a common fixed radius R_i>0 inside both panels, with a surrounding slightly larger interior neighborhood; the radii need not be uniform in a sequence of layouts. In a periodic direction use local charts and disks avoiding seams or the equivalent torus chart. Finite-length end conditions may be arbitrary homogeneous linear trace conditions admitting compactly supported variations in these disks. For the two sheets assume the normal gap is g=w_1-w_2>=0 everywhere in the overlap, as in the original model, with point normal springs; no enforced zero slope observation. The H² norm of g is controlled by the full reference norm.

For a scalar H² field g in the disk neighborhood and h in H¹ there, standard cutoff to a larger auxiliary periodic square gives, for 0<rho<R_i/e and x with |x-p_i|=rho,
$$
|g(x)-g(p_i)|\le C\|g\|_{H²}\rho\sqrt{1+\log(R_i/\rho)},\qquad
\int_{|x-p_i|<\rho}|h|²\le C\|h\|_{H¹}²\rho²(1+\log(R_i/\rho)).
\tag{G408a}
$$
Constants depend on the fixed neighborhood and units. Here is a Fourier proof, avoiding an illicit Lipschitz bound at critical Sobolev regularity. Multiply the field by a smooth cutoff equal to one on the disk, supported in the neighborhood, and extend by zero periodically in a containing square. For h split Fourier coefficients at |k|=1/rho. The low part has squared sup bounded by C||h||_{H¹}² sum_{|k|<=1/rho}(1+|k|²)^-1 <= C||h||²(1+log(1/rho)); the high part has global squared L² <=rho²||h||_{H¹}². Integrate the low part on the disk and use |a+b|²<=2(|a|²+|b|²). For g use Cauchy–Schwarz and the sum of min(4,|k|²rho²)/(1+|k|²)^2. In two dimensions the low part is O(rho² log(1/rho)) and the high part O(rho²), by counting square shells with O(j) modes. Constants absorb the fixed length R_i. This proves both inequalities, including for h=each component of grad g.

The estimates are uniform on the bounded near-minimizing sublevels of G401. They require neither C¹ gap nor bounded point slopes. They also show that a simple single-scale point correction is not justified by a uniform H² bound: the borderline logarithm matters.

## 108. A positive point-contact repair with vanishing one-sided bending excess (G409; stages 789–795)

Let r be the dimensionless upper bound on the weighted normal point observation norm, and suppose 0<r sufficiently small. Since the retained point weights are strictly positive and fixed, 0<=g(p_i)<=c_i r. For one disk put L_r=log(1/r), T=sqrt(L_r), U=L_r/2 and J=log(U/T)>0. Require L_r>16 for estimates with J bounded below, or reduce r further. Define t=log(R_i/|x-p_i|), and
$$
\chi_i(x)=
\begin{cases}
0,&t\le T,\\
3s²-2s³,\ s=\log(t/T)/J,&T<t<U,\\
1,&t\ge U.
\end{cases}
\tag{G409a}
$$
Set chi_i(p_i)=1. This is a C¹ piecewise smooth radial cutoff supported inside radius R_i exp(-T), equal to one inside radius R_i exp(-U)=R_i sqrt(r). Its first derivatives vanish at both seams. On the transition annulus, for J>=1 and t>=1, differentiation gives
$$
|\nabla\chi_i|\le C/(rho\,tJ),\qquad
|\nabla²\chi_i|_F\le C/(rho² tJ).
\tag{G409b}
$$
For example s'=1/(tJ) in t and s''=-1/(t²J), while |grad t|=1/rho and |Hess t|_F=sqrt(2)/rho². The cubic derivatives are uniformly bounded. All constants are independent of r. These cutoffs do NOT correspond to shrinking actual bolt footprints; they are proof variations.

Put g'= (1-sum_i chi_i)g. Since supports are disjoint, 0<=g'<=g and g'(p_i)=0. Thus the original continuous contact cone is satisfied, not a sampled approximation. On a disk
$$
\nabla²g'=(1-\chi_i)\nabla²g+E_i,\quad
E_i=-2\operatorname{sym}(\nabla\chi_i\otimes\nabla g)-g\nabla²\chi_i.
$$
We now give the actual energy bound. Partition the transition annulus into t-bands of length one (partial bands allowed), so radius in each band differs by at most e. By G408a the squared L² of grad g in such a band is <=C rho²(1+t) on the fixed H² sublevel. Also |g-g(p_i)|²<=C rho²(1+t). Multiplying these estimates by the squared derivative bounds and integrating the pointwise term shows that each band's contribution to ||E_i||², excluding the constant g(p_i), is <=C/(J² t). Sum from T to U to obtain <=C/J (since sum 1/t<=C+log(U/T)). The constant term contributes at most
$$
C r² J^{-2}\int_{R_i e^{-U}}^{R_i e^{-T}}\rho^{-3}t^{-2}\,d\rho
\le C r² e^{2U}\le Cr.
$$
Hence
$$
\boxed{\|E_i\|_{L²}\le C(J^{-1/2}+\sqrt r),\qquad
\|g'-g\|_{H¹}\le C\left(e^{-T}\sqrt{1+T}+\sqrt r\right).}\tag{G409c}
$$
For the second inequality, chi_i grad g is bounded by the disk H¹ estimate for grad g, chi_i g by bounded sup times disk radius, and g grad chi_i by the same point-difference annulus estimate (one fewer inverse power of rho, so its squared integral is <=C e^{-2T}(1+T) plus Cr). Inside the inner disk there are no cutoff derivative terms. This proves the claimed H¹ bound with fixed constants. No assertion that ||g'-g||_{H²}->0 uniformly is made: the term chi_i Hess g can retain a finite norm on a bounded H² family.

Assume first identical, or more generally proportionally stiff, uncoupled bending tensors on the two sheets in these disks: B_b=sum_i integral a_i Q_x(Hess w_i) with a_1,a_2>0 constant and Q_x the same measurable uniformly positive bounded quadratic form there. Outside the disks the two tensors may differ. The original identical isotropic reference satisfies this exactly. Define m=(a_1 w_1+a_2 w_2)/(a_1+a_2); reconstruct on each disk
$$
w_1'=w_1-\frac{a_2}{a_1+a_2}\chi_i g,\qquad
w_2'=w_2+\frac{a_1}{a_1+a_2}\chi_i g.
\tag{G409d}
$$
The weighted mean is unchanged and the gap equals g'. The exact identity
$$
a_1Q_x(\nabla² w_1)+a_2Q_x(\nabla² w_2)
=(a_1+a_2)Q_x(\nabla² m)+\frac{a_1a_2}{a_1+a_2}Q_x(\nabla² g)
$$
is valid by polarization. In the gap part the principal Hessian term (1-chi_i)Hess g does not increase Q_x. The triangle inequality in the positive quadratic metric and G409c give
$$
\boxed{B_b[w']-B_b[w]\le C J^{-1/2}+C\sqrt r.}\tag{G409e}
$$
This is a ONE-SIDED energy estimate and is why no uniform H² distance claim is needed. The membrane field is unchanged in this step. The variations vanish on a neighborhood of each disk boundary and are admissible H² fields; no changes to physical free edges or connector positions. The G409e proof does not cover arbitrary unrelated bending tensors or membrane/bending constitutive coupling in the disks, where the mean-gap cross term need not cancel. This is an explicit physical subcase of the general G401 envelope, not a theorem for every spatial contact network.

## 109. Continuum-contact joint saturation bound for the full two-sheet model (G410; stages 796–801)

Combine G409 with G407 for the actual pair. Require the shear lift to be purely membrane (so it does not change the repaired gap), B to be the sum of the positive bending and membrane forms without coupling in the disks, and G to be the prescribed compact transverse-gradient work with bounded coefficients. Outside disks the bending correction is zero. Assume full B+||C_n.||²+||C_t.||² coercivity on H after common gauges and finite hard d as above. These assumptions allow arbitrary mode competition, active contact geometry, in-plane rigid modes as permitted by the actual observations, and unequal positive plate moduli with proportional tensors in the disks. No constant relative gap or finite-mode restriction is made.

For any normalized field with B<=d and ||C_nu||<=r, ||C_tu||<=r, its norm is uniformly bounded for r<=1. Apply G409 to w; since the tangential observations use fixed L² kernels of displacements/slopes, the change in C_t is bounded by C||w'-w||_{H¹}, not by a point slope. Correct its remaining slip by the membrane lift -J_t C_t(w',v). Its norm is <=C(r+e^{-T}sqrt(1+T)+sqrt r), and it does not disturb gap or C_n. The membrane energy increase is bounded by the same small order by bilinear expansion on the bounded sublevel (the coupling is absent wherever w is changed). G differs from 1 by at most C||w'-w||_{H¹}; divide the final field by sqrt(G) for small r. Both hard equalities and homogeneous contact are preserved by positive normalization. This yields a hard normalized trial with B no larger than B[u]+C J^-1/2+o(J^-1/2). Since d is its infimum, taking F(r) maximizers of G401 (each channel norm <=r when the combined norm <=r) gives
$$
\boxed{F(r)\le \frac{A}{\sqrt{\log\log(1/r)}}\quad(0<r<r_0).}\tag{G410a}
$$
Indeed J=log(U/T)=0.5 log L_r-log 2. Constants A,r0 depend on the actual finite layout, geometry, bounded energy and lift; they are not claimed numerically evaluated. This is a guaranteed upper modulus for the real continuum contact model. It is not a power expansion and is deliberately conservative; it does not rule out a much faster physical rate.

A stronger separated conclusion follows by taking a minimizer of d_t(k_n), already hard in shear, with B+k_n||C_n||²<=d. Apply the same repair with r=||C_n||<=sqrt(d/k_n), and correct only the O(||w'-w||_{H¹}) induced slip. If r=0 it is already hard. Thus, for sufficiently large k_n,
$$
0\le d-d_t(k_n)\le \frac{A_n}{\sqrt{\log\log k_n}}.
$$
With G407, for independent hardening multipliers (each at least one, k_n sufficiently large),
$$
\boxed{0\le d-\lambda(k_n,k_t)
\le \frac{A_n}{\sqrt{\log\log k_n}}+\frac{A_t²}{4k_t}.}\tag{G410b}
$$
All logarithms are of dimensionless variables in the fixed scales. This is a joint UPPER bound, not an additive asymptotic equality, and there is no restriction on relative rates of divergence. It is for a FIXED finite point-normal layout, not a uniform N->infinity result or the full continuously distributed hard normal dictionary. Averaged normal observations over positive footprints, nonproportional bending at a contact site and general folded contact need different repairs. The point-normal correction here uses the actual complete two-dimensional domains and the physical linear shear law, not the abstract epigraph examples of G406.

## 110. A general hard-field directional lower bound, including multiple critical fields (G411; stages 802–805)

Retain the general hypotheses of G401, not those specific to G409. For any normalized hard critical field z (B[z]=d, G[z]=1, Cz=0) and any v in H with Cv nonzero, z+epsilon v is admissible by convexity and homogeneity for epsilon>=0. Let Q_d=B-dG. The exact quotient after normalization gives, with D= k_n||C_nv||²+k_t||C_tv||²,
$$
d-\lambda(k_n,k_t)\ge
\frac{-2\epsilon Q_d(z,v)-\epsilon²(Q_d[v]+D)}
{1+2\epsilon G(z,v)+\epsilon²G[v]} .
\tag{G411a}
$$
Take the positive part or supremum including epsilon=0; the denominator is positive for sufficiently small epsilon. For Q_d(z,v)<0, D->infinity, choose epsilon=-Q_d(z,v)/D, obtaining
$$
d-\lambda(k_n,k_t)\ge \frac{Q_d(z,v)_-²}{D}\,[1+O(D^{-1})].
\tag{G411b}
$$
The lower bound is an asymptotic estimate along a fixed pair (z,v); the O term may have either sign and a safe lower factor is 1-C/D for sufficiently large D. It is uniform in the normal/shear ratio for this pair since D alone enters the formula. When Cv=0, Q_d(z,v)>=0 by testing z+epsilon v in the hard cone. For common multiplier kappa the liminf of kappa(d-lambda) is at least sup_{z critical,v in H,Cv!=0} Q_d(z,v)_-²/||Cv||², possibly infinite. This is the directional reaction part of the earlier G25–G27 mechanism; no equality is asserted without the required contact-splitting estimates. G411a may be evaluated with actual full-domain Green or admissible trial fields; it does not require the contact multipliers to be finite measures.

Together G407, G410 and G411 separate a normal contact repair obstruction from the regular finite-rank membrane shear lift. An observed slow rate in the full model need not come from the shear spring law. A sharp physical normal coefficient still requires further critical-field regularity and a matching lower/upper argument.

## 111. Status after G411 (stage 806)

G407 provides a general exact lineality/range lift criterion and normal-stiffness-uniform inverse shear upper rate. G408–G410 derive a two-dimensional, contact-preserving point repair and explicit qualitative logarithmic-logarithmic upper order for the physical parallel two-sheet model with locally proportional uncoupled bending tensors and a pure membrane shear lift. G411 gives general one-sided hard reaction lower tests (related to earlier G25–G27), including arbitrary ratios and multiple hard fields. No selected active contact region, modal restriction or nonlinear screw law. Constants have not been evaluated on the reference geometry, and the normal estimate is not sharp. General arbitrary oriented/folded networks retain G407 if their actual lineality/range test holds; the point repair cannot be silently extended to them. Remaining: sharpen the physical modulus using actual hard critical-field regularity and force balance; prove matching rates; actual reference and folded Green/reaction benchmarks; general nonproportional/coupled repairs, layout-uniform estimates, global count/location optimizer, row/area transition, and G179–G224 recovery. Journal unchanged. Small exact symbolic checks executed in this session; no full FE, full regression suite, physical interval evaluation, independent mathematical audit, external proof build or experiments.


## 112. Exact shear relaxation on the full contact cone (G412; stage 807)

Continue G401/G407 with fixed finite bounded point-normal and averaged linear shear rows, prescribed compact nonnegative G, bounded nonnegative B, a closed convex homogeneous contact cone H, and B+||C_n.||²+||C_t.||² coercive on H. Remove only legitimate common gauges; keep the two-sheet reference with free longitudinal edges and positive connector clearance. All scales are fixed, including dimensionless stiffness multipliers and observation units. Assume finite simultaneous hard ceiling d. Use a bounded right inverse J_t on Z_t=ran C_t with range contained in (H intersect -H) intersect ker C_n, as in G407. For this section additionally require G[J_t p]=0 for every p in Z_t (hence G(J_t p,u)=0 by positivity). A pure membrane lift and transverse-gradient geometric work satisfy this without an assumption about the contact region. Do not silently assume it for inclined contact or a design-dependent prestate.

There is an exact bijection u=h+J_t p between H and (H intersect ker C_t) times Z_t: p=C_tu, h=u-J_t p. It preserves C_nu=C_nh and G[u]=G[h]. In the fixed reference metric define M=J_t* B J_t>=0 and R(h)=J_t* B h, where B in products denotes its Riesz operator. For k_t>0, completing the square gives
$$
p_* = -(M+k_t I_{Z_t})^{-1}R(h),
$$
$$
\boxed{\lambda(k_n,k_t)=
\inf_{h\in H\cap\ker C_t,\ G[h]=1}
\{B[h]+k_n\|C_nh\|²-R(h)^T(M+k_t I)^{-1}R(h)\}.}\tag{G412a}
$$
This eliminates exactly the finite shear coordinates, not all the membrane fields; h retains the full shear-invisible membrane subspace and all bending fields. The formula is independent of the chosen right inverse because the original minimization is unchanged, although the individual reduced coordinates and M can depend on that choice. It works with redundant channels using the actual attainable range Z_t; no inverse on a spurious zero channel. No assumed modal multiplicity, fixed active region or proportional material tensors. It differs from G293's full membrane condensation: it needs no invertible membrane energy block, but it does need the contact-preserving G-null lift. The remaining minimization over h is not an elementary closed placement solution.

For fixed k_n>=1 let Z_n be the normalized minimizer set of B+k_n||C_n.||² on H intersect ker C_t, and d_t its value. Coercivity on that cone and compact G give existence, boundedness and weak sequential compactness of Z_n. For k_t>=1 the original soft minimizers are uniformly bounded by sqrt(d/c), and their h are bounded independently of k_n,k_t. Expand the finite inverse in (G412a):
$$
\|(M+k_t I)^{-1}-k_t^{-1}I\|\le\|M\|/k_t².
$$
Testing hard shear minimizers gives the lower deficit; testing reduced minimizers gives the upper, since their unrelaxed energy is at least d_t. Every subsequential weak limit of reduced minimizers as k_t->infinity at fixed k_n belongs to Z_n, by lower semicontinuity and the O(k_t^-1) correction. R has finite rank so its values converge along those subsequences. Consequently
$$
\boxed{d_t(k_n)-\lambda(k_n,k_t)=
k_t^{-1}\max_{h\in Z_n}\|R(h)\|²+o(k_t^{-1}).}\tag{G412b}
$$
At a hard shear minimizer R(h) is invariant under changing the G-null lift: the difference of two lifts is a two-sided admissible direction invisible to both port groups and G, and stationarity gives zero B pairing. If the coefficient vanishes, only little-o is proved here. The inverse expansion is uniform on the bounded sublevel even as k_n changes; the selection of Z_n in (G412b) is a FIXED k_n statement, not an interchange of hard-normal and shear limits.

## 113. Uniform shear reactions and exact local equilibrium (G413; stage 808)

Under G407's range condition alone, without the G-null assumption of G412, let u be a soft normalized critical field, k_n,k_t>=1, lambda its quotient, and Q_lambda=B-lambda G. For every p in Z_t, both u+epsilon J_t p and u-epsilon J_t p remain in H for small epsilon. The installed target form is nonnegative on H and zero at u. Its first variation therefore vanishes in these directions. With the no-common-half energy convention,
$$
\boxed{k_t C_tu=-J_t^*Q_\lambda u,\qquad
\|k_t C_tu\|\le \|J_t\|(\|B\|+d\|G\|)\sqrt{d/c}.}\tag{G413a}
$$
The equality holds on Z_t (the observation C_tu already lies there). Actual physical tangential forces include the fixed base square-root stiffness factors in C_t; do not identify the weighted vector with raw force components. This proves slip O(k_t^-1), not just the O(k_t^-1/2) energy bound, independently of normal hardening for fixed layout. It does not bound individual normal reactions.

In a local disk of the parallel pair with no other contacts, use the physical gap g=w_1-w_2>=0. For a test eta in C_c^infinity of the disk let V_eta have transverse increments (eta/2,-eta/2) and zero membrane increment. The distribution
$$
p(\eta)=Q_\lambda(u,V_\eta)+k_n(C_nu,C_nV_\eta)+k_t(C_tu,C_tV_\eta)
\tag{G413b}
$$
is positive: eta>=0 gives a feasible positive variation. A positive distribution is a locally finite positive Radon measure (bound on each compact set by a positive cutoff and extend the order-zero functional to continuous tests). On any compact subset of g>0 both variation signs are feasible since g is continuous; thus p is supported on g=0 locally. This is the exact weak gap equilibrium for arbitrary bounded positive constitutive coupling in the disk, with all membrane and geometric terms retained in Q_lambda. For a normal point row of base weight a_i, its term is k_n a_i g(p_i) eta(p_i). For an uncoupled homogeneous isotropic identical pair, the bending term is D_s/2 times int Hessian bilinear gap test with the usual isotropic Poisson combination; the geometric term is the actual relative transverse stress work, not assumed equal without the appropriate stress data. The averaged shear term is bounded uniformly in k_n,k_t for each fixed test by G413a. For a fixed cutoff eta equal to one at a single site, the difference between p(eta) and k_n a_i g(p_i) is uniformly bounded by the energy and shear reaction bounds. Hence pressure and point force may cancel in the weak equilibrium; neither their individual uniform boundedness nor an atom of hard pressure follows. At a hard point eta>=0 need not be an allowed variation if eta(p_i)>0, so the positive measure argument cannot be transported unchanged through the hard equality. The identity gives a precise local force-balance starting point for sharper physical regularity; no uniform C¹ or H^{2+s} estimate is inferred.

## 114. Logarithmic Hardy control and a whole-field contraction lemma (G414; stage 809)

Here are stronger bounds than the shell-by-shell estimate G408a. In a fixed disk of radius R (using a larger interior neighborhood if needed) put rho=|x-p|, t=log(R/rho), and integrate over t>=2. For scalar or vector h in H¹ and w in H²,
$$
\int_{\rho<Re^{-2}}\frac{|h|²}{\rho²t²}\,dx\le C\|h\|_{H¹}²,\qquad
\int_{\rho<Re^{-2}}\frac{|w-w(p)|²}{\rho⁴t²}\,dx\le C\|w\|_{H²}².\tag{G414a}
$$
Proof of the first: in polar coordinates the left is int |h(t,theta)|²/t² dt dtheta, while int |h_t|² dt dtheta is bounded by the radial H¹ energy. Choose a starting trace t0 in [1,2] with bounded squared angular L² by averaging over that annulus. On [t0,L], integration by parts of 1/t gives an upper bound by the starting trace divided by t0 plus 2(int |h|²/t²)^1/2(int |h_t|²)^1/2 (discard the nonpositive final boundary term). Absorb and let L->infinity. Approximation by smooth functions and Fatou extend the estimate. For w use
(w(rho,theta)-w(p))/rho = int_0^infty e^-s w_r(rho e^-s,theta) ds
first for smooth functions. Jensen, the first estimate for grad w and (t+s)/t<=1+s/2 for t>=2 bound its weighted squared integral by a constant times ||grad w||_{H¹}²; integrate e^-s(1+s/2)². Smooth approximation in H² on the disk neighborhood preserves point values by H² continuity and proves the result by Fatou. These statements require no point value of h or grad w.

For any nonnegative elastic quadratic form Q_x on a strain vector a, 0<chi<=1, and error e, convexity gives
$$
\boxed{Q_x((1-\chi)a+e)\le(1-\chi)Q_x(a)+Q_x(e)/\chi.}\tag{G414b}
$$
This retains the energy contraction instead of estimating the cross term by an unweighted triangle inequality. Choose the smooth step P(s)=35s^4-84s^5+70s^6-20s^7 for 0<=s<=1. It is increasing since P'=140s³(1-s)³; derivatives through third order vanish at endpoints, and P(0)=0,P(1)=1. Both |P'|²/P and |P''|²/P are bounded: near zero P~35s⁴ and the derivatives have orders 3,2, respectively; elsewhere use continuity. Define chi by the cutoff G409a with this P in place of its cubic, on T<t<U, T=sqrt(log(1/r)), U=log(1/r)/2, J=log(U/T), with r small enough J>=1. Then
$$
|\nabla\chi|²/\chi\le C/(\rho²t²J²),\qquad
|\nabla²\chi|²/\chi\le C/(\rho⁴t²J²)
\tag{G414c}
$$
on the transition (set zero when chi=0). Apply G414a to h=v or grad w. The constant mismatch |w(p)-c_w|<=C r contributes at most C r² e^{2U}/J²=Cr/J² to the integral of |w-c_w|²|Hess chi|²/chi. Hence the combined membrane and bending strain commutator has squared weighted L² norm O(J^-2), uniformly on bounded H¹/H² sublevels. This is a true one-sided energy estimate, not uniform strong H² convergence.

## 115. Extension to nonproportional and coupled panels, including local contact networks (G415; stage 810)

In a parallel two-panel overlap, take disjoint fixed interior disks at the distinct normal point sites as in G409. Allow arbitrary bounded uniformly positive local membrane/bending constitutive tensors, including their cross terms, and distinct materials, thicknesses and anisotropies; the elastic energy is the integral of a positive quadratic form of (sym grad v,Hess w) on each panel. Do not require the tensors to be proportional or smooth. Supports admit these compactly supported variations. The normal gap is w_1-w_2>=0 (initially touching, frictionless) and the hard normal rows are positive-weight point differences. On a disk choose c_w=w_2(p). For both panels put
$$
v_i'=(1-\chi)v_i,\qquad
w_i'=(1-\chi)w_i+\chi c_w.
\tag{G415a}
$$
The gap becomes (1-chi)g, preserving the full inequality, and the normal point rows vanish. The strain vector on EACH panel is (1-chi) times its old strain plus the commutator consisting of -sym(v_i tensor grad chi) and -2 sym(grad chi tensor grad w_i)-(w_i-c_w) Hess chi. Since |w_i(p)-c_w|<=Cr, G414a,c and the constitutive upper bound give int Q_x(e)/chi<=C/J² on that disk. In the core chi=1 strains vanish, outside the cutoff they are unchanged. Apply G414b to the ENTIRE coupled strain vector to obtain
$$
B[u']-B[u]\le C/J².\tag{G415b}
$$
This avoids the weighted mean-gap tensor identity needed by G409; no proportionality or absence of constitutive coupling in the disks is needed. The membrane L² and bending H¹ changes are O(e^-T sqrt(1+T)+sqrt r) on the bounded sublevel: use G408a for the shrinking disk terms and bound first-derivative cutoff terms by the outer radius times the weighted second-derivative-scale integrals in G414a,c (or the point difference inequality of G408). The constant mismatch in the gradient term is at most O(sqrt r) by direct annulus integration. No bound of this small order on the membrane H¹ or bending H² change is claimed.

The construction also applies to a finite local co-oriented parallel panel network with point normal differences and unilateral pairwise gap inequalities of the form w_i-w_j>=0. At each site take a disk contained in the domains of ALL panels participating in any affected local contact or point row, with the local contact graph constant on the disk; include all overlapping affected panels, and do not cut across an intervening physical edge or incompatible fold. The point-value vector q=(w_i(p)) satisfies the local contact inequalities; choose a vector c of constants satisfying those same inequalities and all hard normal equalities at the site, with ||q-c||<=Cr by the finite-dimensional polyhedral error bound G403 (the hard feasible cone is nonempty since c=0 works). In (G415a) replace c_w on each panel by its c_i. Every repaired gap is a convex interpolation of the actual gap and a feasible constant gap. Every hard point row vanishes, and all commutator estimates still hold. This allows different local contact graphs and redundant normal rows. It is not a statement for arbitrary inclined gaps that depend on slopes/membrane fields, a contact graph changing through a site, or an arbitrary folded seam.

Use G407 with a purely membrane lift, L² footprint kernels in v and grad w, prescribed transverse-gradient G, and the coercive bounded sublevel of G401. Then the shear observation changes by the small lower-order norm just estimated; correct it with J_t as before. B bounded (including its cross terms) bounds the added energy by O(r+e^-T sqrt(1+T)+sqrt r); normalize by positive sqrt(G), whose difference from one is the same small order. It follows that
$$
\boxed{F(r)\le C/[\log\log(1/r)]²,\quad
0\le d-\lambda(k_n,k_t)\le C_n/[\log\log k_n]²+A_t²/(4k_t).}\tag{G415c}
$$
For the second inequality first use a normalized minimizer of d_t(k_n), already hard in shear, with r=||C_nu||<=sqrt(d/k_n); repair it and correct the induced slip, then apply G407c. If r=0 no repair is needed. All sufficiently large k_n and k_t>=1 are permitted independently. Constants are fixed-layout, with fixed length/observation scales, and not evaluated for a benchmark. This improves the (log log)^(-1/2) upper bound and extends its mechanical scope; it is not a sharp physical rate or equality.

## 116. Positivity removes a borderline angular obstruction for the proportional pair (G416; stage 811)

For the locally proportional uncoupled bending pair of G409 there is a stronger estimate using the nonnegative gap itself instead of repairing all strain fields. For g>=0 in H² on a disk and g0=g(p), on any annulus a<rho<b<=R,
$$
\boxed{
\int_{a<\rho<b}\left(\frac{|\nabla g|²}{\rho²}+\frac{|g|²}{\rho⁴}\right)dx
\le C\left(\|\nabla²g\|_{L²(\text{disk})}²+\frac{g0²}{a²}\right).}\tag{G416a}
$$
Proof: first work with smooth nonnegative g and angular Fourier modes g_n(rho), with mean m=g_0(rho) (here m(0)=g0). In polar orthonormal coordinates the Hessian entries of mode n are g_n'', T_n=g_n'/rho-n²g_n/rho² and i n M_n=i n(g_n'/rho-g_n/rho²). Parseval bounds their integrated squared norms by the Hessian norm. For |n|>=2, (n²-1)g_n/rho²=M_n-T_n, so the sums of squared n²g_n/rho² and g_n'/rho are controlled by the Hessian norm using n²/(n²-1)<=4/3 and |n|>=2; the angular gradient term follows too. For the mean, int |m'|²/rho drho is controlled by T_0. Also
$$
\int_0^R |m(\rho)-g0|²/\rho³\,d\rho
\le \int_0^R |m'(\rho)|²/\rho\,d\rho
$$
by the radial identity used in G414, now Jensen and translation of unweighted dt integrals (t=log(R/rho)). Nonnegativity gives |g_1|,|g_{-1}|<=m pointwise, so their squared rho^-2 terms in area are bounded by the mean estimate and Cg0²/a². Their radial derivatives divided by rho equal T_n+g_n/rho²; angular gradient terms are already bounded. Summing proves (G416a). For a nonsmooth g use nonnegative smooth convolution on a slightly smaller disk, convergence in H² locally and convergence of point values; fix annuli strictly interior first, then exhaust. The bound involves the original disk Hessian only. It is the nonnegative gap constraint that controls the first angular harmonics; no analogous unweighted estimate for arbitrary sign-changing H² functions is asserted.

For r small choose now T=log(1/r)/4, U=log(1/r)/2, J_1=U-T, and the same polynomial P with s=(t-T)/J_1 on the transition, zero before and one after. Then |grad chi|²/chi<=C/(rho² J_1²), |Hess chi|²/chi<=C/(rho⁴ J_1²). The inner radius a=R sqrt(r), and g0<=Cr makes g0²/a²<=Cr. Apply G416a to obtain an O(J_1^-2) weighted commutator energy. Keep the weighted bending mean exactly fixed via G409d, contract only the gap Hessian using G414b; the membrane is unchanged during this normal repair. The H¹ changes are exponentially small in T (bounded by C e^-T sqrt(1+T)+C sqrt r from G408a and G416a). Correct the resulting averaged shear via the pure membrane lift and normalize G as in G410. The resulting stronger estimate is
$$
\boxed{
F(r)\le C/[\log(1/r)]²,\qquad
0\le d-\lambda(k_n,k_t)\le C_n/[\log k_n]²+A_t²/(4k_t).
}\tag{G416b}
$$
The assumptions for this strengthened version are the locally proportional uncoupled bending pair of G409/G410; G415 remains available when this decomposition fails. The normal term is an UPPER bound, not an asymptotic equivalent. No finite-contact approximation or assumption that the real minimizer has a particular angular shape. This does not prove a positive power, matching coefficient, or uniform count limit. Further progress requires actual hard critical-field regularity and contact reaction estimates beyond bounded H² sublevels.

## 117. Status after G416 (stage 811)

New: exact finite shear-coordinate relaxation with a contact-preserving G-null lift; sharp first-order shear coefficient at fixed normal stiffness; uniform weighted shear reaction bound and local positive-pressure equilibrium; weighted Hardy and strain contraction estimates; extension of the point-normal repair to arbitrary nonproportional membrane/bending coupled materials on parallel local contact graphs; stronger logarithmic-logarithmic upper bound there, and inverse squared logarithmic upper bound for the proportional nonnegative-gap pair. All actual normal point positions remain interior and shear uses fixed finite footprints. G412 and G413 are general operator results under their stated lift/coercivity hypotheses, not a proof of those hypotheses for every folded network. The new normal estimates do not settle the sharp physical saturation rate, individual hard pressure/normal reaction regularity, averaged normal ports, inclined contact or arbitrary seam repairs. No uniformity as count increases, actual reference/folded Green computation, finite-location optimizer or sharp joint count/shear law. G179–G224 remain missing. Journal unchanged. Small exact symbolic checks of the new cutoff, energy inequality identity, angular algebra and shear elimination were actually executed in this session; no full regression, FE, independent continuum audit, experiment or external proof build.


## 118. Scale-invariant compatible affine repair for coupled parallel panels (G417; stage 812)

The bounded-sublevel repairs G415–G416 do not exploit the minimizing property of critical fields. The following continuation does so and obtains a positive-power normal hardening upper bound, not a sharp asymptotic. Keep the full G401/G407 model: fixed prescribed compact nonnegative G, bounded nonnegative B, homogeneous convex closed contact cone, fixed finite interior normal point rows and fixed L² footprint-averaged linear shear rows, positive normal base weights, common gauges removed only when justified, B+||C_n.||²+||C_t.||²>=c||.||² on H, finite simultaneous hard ceiling d. Use fixed nondimensional length, stiffness and field units. Assume G is bounded transverse-gradient work and the G407 right inverse J_t is purely membrane, normal-invisible and contact-lineality preserving. This is the actual range test, not a generic assertion for folded panels. For d=0 all critical loads are zero and the deficit results are trivial.

In a local disk centered at a normal site p, allow any finite set of co-oriented parallel panels, arbitrary positive bounded measurable membrane/bending tensors including cross terms, and a constant local contact graph of inequalities w_i-w_j>=0. Require that all panels affected by any local contact or point row contain the disk and that compactly supported changes there satisfy actual supports; no crossing of a physical edge, different local chart, or folded seam. At a shared site group all normal point rows, including redundant ones. Distinct sites have disjoint fixed outer disks of a common radius R0<=1, possible by positive clearance and finite count. Use actual normal point differences (not a positive-area normal average); the reference two plates satisfy these geometric requirements, subject to the stated shear-lift and coercivity checks. Both longitudinal edges remain free. None of these hypotheses specifies the critical mode, active contact set or equality of materials.

For a normalized field u of bounded reference norm write r=||C_nu||. On a disk of radius R<=R0, rescale y=(x-p)/R, V_i(y)=v_i(p+Ry), W_i(y)=w_i(p+Ry)/R. In 2D, the integrated squared symmetric gradient of V and squared Hessian of W on the unit disk equal those of v and w on the physical disk. Let E_p(R) denote the actual sum of local elastic energies B_i over these disks on the participating panels. Uniform constitutive lower and upper bounds identify E_p(R) with the summed squared strain norms, with constants independent of R.

Construct affine targets on the unit disk as follows. For each W_i choose an affine approximant through its value at zero and with slope equal to its mean gradient. The remainder has H² and sup norm <=C||Hess W_i|| by the fixed-domain Poincare inequalities and H² point continuity (first subtract an affine with mean-zero remainder and mean-zero gradient, then subtract its remaining value at zero). Let q_i=W_i(0). The center vector q satisfies the local gap inequalities and the violations of hard normal point equalities are O(r/R), because the finite positive base weights are fixed. By the finite polyhedral error bound proved in G403 there is c satisfying the local gap inequalities and hard normal equalities with ||q-c||<=C r/R. Next choose slopes b_i close to the initial affine slopes so that the targets a_i(y)=c_i+b_i dot y satisfy the local contact inequalities throughout the square [-1/2,1/2]^2. It suffices to impose the inequalities at its four vertices, which lie inside the unit disk. At the initial slopes and corrected center c the violations are bounded by C(sqrt(E_p(R))+r/R), since the actual W_i are feasible and their affine approximation errors are bounded in sup norm. The slope system with fixed c is feasible (zero slopes work). The finite linear inequality error bound has a constant depending on its fixed coefficient matrix, not on the right-hand side determined by c; the active-generator proof of G403 gives exactly this uniformity. Thus slopes can be corrected by at most C(sqrt(E_p(R))+r/R), and
$$
\|W_i-a_i\|_{H²}\le C(\sqrt{E_p(R)}+r/R),\qquad
|(W_i-a_i)(0)|\le Cr/R.
\tag{G417a}
$$
This order of choosing centers and slopes is essential: a center error merely O(sqrt(E_p(R))) would not suffice in the weighted commutator estimate. For each V_i choose an in-plane infinitesimal rigid displacement ell_i (translation plus skew linear part) with ||V_i-ell_i||_{H¹}<=C||sym grad V_i||. This is Korn's inequality modulo the rigid motions on the fixed unit disk; its constant is fixed, not evaluated here. The affine targets and rigid displacements have zero physical bending and membrane strain respectively. They are only proof variations, not imposed modes of the structure.

Use G414's seventh-order polynomial P and double-log cutoff chi on the unit disk with t=log(1/|y|), T=2, U=2 exp(J), J>=1 fixed, chi=P(log(t/T)/J) on T<t<U, zero for t<=T, one for t>=U. Put theta=exp(-U), so the core is |y|<=theta and the support is inside the above square. On the disk define
$$
V_i'=(1-\chi)V_i+\chi\ell_i,\qquad
W_i'=(1-\chi)W_i+\chi a_i.
\tag{G417b}
$$
Transform back to physical fields and leave them unchanged outside. All gaps are convex interpolations of feasible gaps; all normal point rows at p vanish; other sites are untouched. This uses the actual continuum inequalities everywhere, not sampling them. The slope constraints at the four vertices concern only the auxiliary AFFINE target and guarantee its feasibility throughout its support; they are not a discretization of the physical contact field.

In the scaled strain vector the principal term is (1-chi) times the original strain. The membrane error is -sym((V_i-ell_i) tensor grad chi); the bending error is -2 sym(grad chi tensor grad(W_i-a_i))-(W_i-a_i) Hess chi. Apply G414a,c to the scaled remainders with their center values subtracted in the bending estimate, and G417a. The weighted squared errors integrate to at most
$$
C J^{-2} E_p(R)+C_J r²/R².
$$
Indeed the center mismatch contributes a constant times (r/R)² times the finite integral of |Hess chi|²/chi, bounded for each fixed U; all remaining terms are controlled by the unit-disk weighted Hardy inequalities and G417a. The coefficient C of J^-2 E_p(R) is independent of J. Here and below C_J may grow as J grows; no uniformity in theta->0 is claimed. Convex energy contraction G414b, applied to each entire coupled strain vector, gives
$$
\boxed{B[u']-B[u]\le -E_p(\theta R)+C J^{-2}E_p(R)+C_J r²/R².}\tag{G417c}
$$
The negative core term has coefficient one, since the target strain is zero there. This is valid for nonproportional, anisotropic and coupled elastic tensors; there is no need to decouple gap and mean energies.

Because the cutoff is fixed in the unit coordinates, G417a also bounds the scaled H¹/H² changes by C_J(sqrt(E_p(R))+r/R). On returning to the physical disk the membrane L² and bending H¹ changes satisfy
$$
\|\Delta v\|_{L²}+\|\Delta w\|_{H¹}\le C_J R(\sqrt{E_p(R)}+r/R)\le C_J(R+r)
\tag{G417d}
$$
on the bounded energy sublevel, R<=1. For R>=r the full H¹/H² norms of the repaired fields are uniformly bounded (constant may depend on J), by the same scaling estimates. Restore the ORIGINAL shear observation by adding J_t(C_tu-C_tu'), a purely membrane direction. This keeps all normal rows and all contact feasible, and its norm is O(C_J(R+r)) by the fixed L² footprint observation estimate on the lower-order changes. The additional B change is at most C_J(R+r) on these bounded fields, including membrane/bending cross terms. G changes by at most C_J(R+r) since it uses transverse gradients. Therefore the final repaired field h obeys
$$
\boxed{
C_th=C_tu,\quad C_nh\text{ is }C_nu\text{ with the rows at }p\text{ zeroed},\quad
B[h]-B[u]\le-E_p(\theta R)+C J^{-2}E_p(R)+C_J(r²/R²+R+r),\quad
|G[h]-G[u]|\le C_J(R+r).
}\tag{G417e}
$$
For R>=r these estimates are uniform in R and both stiffness multipliers for a fixed layout. If r=0 all positive R<=R0 are allowed. The shear correction may be global but its cost is included, not assumed zero. No point evaluation of membrane or slope was used.

## 119. Local energy decay of actual critical fields (G418; stage 813)

Use G417 on an attained normalized critical field of the finite-stiffness cone problem with k_n,k_t>=1. Existence and uniform boundedness follow from G401 compact G and coercivity. The same proof applies to the problem already hard in shear with k_n>=1, or to the simultaneous hard critical problem (then r=0). Denote its load by s<=d. The corresponding target form is nonnegative on its entire feasible cone, so the repaired h of G417e satisfies the unnormalized inequality E_installed[h]>=s G[h], even if G[h]=0. The shear energy is unchanged (or its equality preserved); the normal energy at p is removed and other rows unchanged. In the simultaneous hard problem all hard equalities stay satisfied. Subtract the critical identity at u. Choose J once sufficiently large so C/J²<=q0=1/2, and use r<=R<=1 to absorb R+r into C R. Then
$$
\boxed{E_p(\theta R)\le q_0 E_p(R)+C_*(R+r²/R²),\qquad r\le R\le R_0.}\tag{G418a}
$$
For the soft problem the nonnegative removed normal penalty could be retained on the left; it is dropped here. This inequality uses stationarity in the form of global cone minimization, not merely a bounded H² sublevel. C_* depends on the fixed theta, material bounds, local graphs, lift and global energy bounds but not on R,r,k_n,k_t. If r=0 it applies at every positive radius.

Take R_j=theta^j R0 and choose any fixed
$$
0<\eta<\min\{1,\ \log(q_0)/\log(\theta)\}.
$$
The range is nonempty since 0<theta,q0<1. Then q0<theta^eta. Iterating (G418a) yields, for R_j>=r (and all j when r=0),
$$
\boxed{E_p(R_j)\le C(R_j^\eta+r²/R_j²).}\tag{G418b}
$$
Proof: the initial term q0^j E_p(R0)<=C R_j^eta. Bound each R_l by a constant times R_l^eta and sum the geometric series with ratio q0/theta^eta<1. The second forcing has sum r² R_{j-1}^-2 sum_{m=0}^{j-1}(q0 theta²)^m <=C r²/R_j². For j=0 increase C. Monotonicity of the nonnegative local energy and adjacent-radius comparison extend the estimate to all r<=R<=R0, with fixed multiplicative constants (use the next larger lattice radius). The estimate is for actual critical fields, not every normalized field defining the modulus F. A positive exponent is established by this constructive argument, but the extremely conservative choice of theta need not yield an engineering-useful numerical exponent. No numerical value of the underlying constants or eta for the reference is claimed.

For simultaneous hard minimizers, (G418b) gives the genuine uniform local elastic energy decay O(R^eta) at every installed point. This is a new regularity result based on the full coupled energy and continuum contact, without a pressure regularity assumption.

## 120. A positive-power normal hardening theorem uniform in shear (G419; stage 814)

Let d_n(k_t) be the critical load with all normal rows hard and finite shear multiplier k_t. For a finite-stiffness critical minimizer u with r=||C_nu||, r<=sqrt(d/k_n). If r=0 it is a hard-normal admissible trial, hence lambda=d_n(k_t). Otherwise for sufficiently large k_n take a lattice radius R comparable to r^{2/(2+eta)} at every site; it lies between r and R0 for sufficiently small r. By (G418b),
$$
E_p(R)+r²/R²+R\le C r^\beta,\qquad
\beta=\frac{2\eta}{2+\eta}\in(0,1).
$$
Repair all the finitely many disjoint disks by G417b with that radius, then restore the original shear observations with one J_t correction. The sum of the lower-order changes is O(R+r) with a fixed-layout constant; the full fields before the lift remain bounded as in G417. All normal rows are zero, all contact inequalities are satisfied, and shear work is unchanged exactly. The total B increase is at most C r^beta by G417c and (G418b); the G change is O(R+r)=O(r^beta). The repaired h is an admissible hard-normal trial; d_n(k_t) G[h]<=B[h]+k_t||C_th||². Since d_n(k_t)<=d, subtracting the original critical energy gives the crucial stronger estimate
$$
\boxed{0\le d_n(k_t)-\lambda(k_n,k_t)
\le A r^\beta-k_n r².}\tag{G419a}
$$
This holds uniformly for k_t>=1, sufficiently large k_n, fixed layout. It also holds with d replacing d_n and d_t(k_n) replacing lambda for critical fields with shear already hard, by the same proof (the lift restores zero shear). No need to bound the normal reactions first. For r=0 use the exact equality case.

Maximize the right side over r>=0 by the elementary scalar calculation of G402. With alpha=beta/(2-beta)=eta/2 and A_n=A(1-beta/2)(A beta/2)^alpha,
$$
\boxed{
0\le d_n(k_t)-\lambda(k_n,k_t)\le A_n k_n^{-\eta/2},\qquad
0\le d-d_t(k_n)\le A_n k_n^{-\eta/2}.
}\tag{G419b}
$$
Increase the common A if needed to cover both problems. Finally combine with G407c:
$$
\boxed{
0\le d-\lambda(k_n,k_t)
\le A_n k_n^{-\eta/2}+\frac{A_t²}{4k_t}.
}\tag{G419c}
$$
Both multipliers may tend to infinity at arbitrary relative speeds. This supersedes the conservative logarithmic upper bounds G415–G416 for the local parallel class of G417, including nonproportional coupled tensors and compatible finite local contact graphs. It is an upper rate, not an asymptotic equality, a sharp exponent, or a claim that F(r) itself obeys this power bound on every bounded field. The energy-decay argument needs actual minimization. A scalar upper modulus for F could instead be recovered for its concave majorant using G402b and the common-multiplier consequence, but the resulting exponent is an upper estimate, not the exact behavior of the original modulus.

An improved uniform bound for the weighted normal slips and reactions follows from nonnegativity in (G419a):
$$
\boxed{\|C_nu\|=r\le (A/k_n)^{(2+\eta)/4},\qquad
\|k_n C_nu\|\le A^{(2+\eta)/4}k_n^{(2-\eta)/4}.}\tag{G419d}
$$
The reaction bound may still grow; no uniform normal force bound or exact asymptotic is proved. Actual physical forces include the base weights. G413 still gives O(1) weighted shear reactions under the lift condition. Constants and eta depend on the layout and local interior clearances; no uniform count limit or shrinking-footprint result follows.

## 121. Differentiability at hard normal sites and a contact-pressure moment (G420; stage 815)

For a simultaneous hard critical field z, G418b implies each participating transverse field has int_{D_R}|Hess w_i|²<=C R^eta. Apply the scaled affine Poincare estimate of G417a, now without a contact slope projection: with b_i(R) the average gradient on D_R,
$$
\sup_{D_R}|w_i(x)-w_i(p)-b_i(R)\cdot(x-p)|\le C R^{1+\eta/2}.
$$
The gradient Poincare estimate gives ||grad w_i-b_i(R)||_{L²(D_R)}<=C R^{1+\eta/2}. Thus |b_i(R/2)-b_i(R)|<=C R^{eta/2} by averaging over the smaller disk. Summing dyadically, b_i(R) converges to b_i^* and |b_i(R)-b_i^*|<=C R^{eta/2} (intermediate radii by comparable-disk averaging). Therefore
$$
\boxed{|w_i(x)-w_i(p)-b_i^*\cdot(x-p)|\le C |x-p|^{1+\eta/2}.}\tag{G420a}
$$
This proves actual differentiability at the hard point for critical fields; it does not assert continuous gradients on a neighborhood or bounded point slopes for arbitrary H² fields. For a contacting pair with g=w_i-w_j>=0 and g(p)=0, the derivative of g at its interior minimum is zero. Consequently
$$
\boxed{0\le g(x)\le C |x-p|^{1+\eta/2}.}\tag{G420b}
$$
No prescribed order of contact or assumed active region has entered the argument. This is an upper vanishing order, not an exact local expansion with a nonzero leading term.

For a two-sheet disk with no other contacts, define the hard gap pressure distribution on the punctured disk by
$$
p_h(\varphi)=Q_d(z,V_\varphi-J_tC_tV_\varphi),
$$
where V_varphi has transverse increments (varphi/2,-varphi/2) and zero membrane increment, and varphi is a smooth compactly supported test away from the hard point and other sites. The correction preserves normal rows, removes shear observation and is contact-lineality preserving. A nonnegative varphi is a hard-feasible one-sided increment, so p_h is positive, hence a positive Radon measure locally on the punctured disk. On g>0 both variation signs are feasible; the measure is supported on g=0 there. This defines the pressure through the actual hard-compatible weak equilibrium; it does not assume a finite pressure measure across the hard point.

For an annulus R/2<=|x-p|<=R in the fixed disk, choose a nonnegative test equal to one on the annulus, supported in R/4<|x-p|<2R, with H² norm <=C/R and H¹ norm <=C for R<=1 (ordinary rescaled smooth radial cutoff). Then G418b with r=0 bounds the local elastic pairing by C R^{eta/2-1}; the geometric pairing is bounded by the global gradient norm and the test H¹ norm. The J_t correction has bounded norm by the L² footprint estimate, hence its pairing is O(1). Positivity gives
$$
p_h(\{R/2\le |x-p|\le R\})\le C R^{\eta/2-1}.
$$
Summing dyadic annuli establishes
$$
\boxed{\int_{0<|x-p|<R_0/2}|x-p|^s\,dp_h(x)<\infty\qquad(s>1-\eta/2).}\tag{G420c}
$$
This weighted moment does not prove finite total pressure, an atom at the site, or a bounded normal reaction. No equality with the limit of soft pressures on the entire disk is asserted. For a multi-copy contact network the individual pair pressure requires its own compatible variation or multiplier representation; the punctured pressure conclusion here is only for the two-sheet disk.

## 122. Status after G420 (stage 815)

New: scale-invariant local affine repair preserving continuum contact with arbitrary locally positive coupled materials on compatible co-oriented parallel networks; actual critical-field energy contraction and positive-power local decay; a positive-power normal saturation upper theorem uniform in shear, improved weighted normal slip/reaction bound, and hard point differentiability with a punctured contact-pressure moment for the two-sheet disk. The normal exponent is explicitly related to the contraction constants (eta below log(q0)/log(theta)), but those constants and a useful numerical eta have not been evaluated. This is a proof of an upper power rate, not a sharp asymptotic or an exact value of F's leading power. The G417 hypotheses are substantive: fixed finite interior point sites, local common parallel charts and constant compatible contact graphs, prescribed geometric work, actual pure membrane lift and coercivity. No arbitrary inclined contact, averaged normal ports, fold/seam crossing, changing count, design-dependent prestate or global placement optimizer has been solved. G179–G224 recovery, actual reference/folded Green/reaction benchmarks, independent mathematical audit, and sharp normal/joint coefficients remain open. Journal unchanged. Executed small exact algebra checks for exponent transfer, slip exponent, seven recurrence sums and two-dimensional bending scaling; no full regression, FE, physical interval evaluation or experiments.


## 123. Compensated pressure and the exact hard-point distribution (G421; stage 816)

Continue G401/G407/G420. Fixed prescribed compact nonnegative G, bounded nonnegative B, weakly closed convex homogeneous contact cone H, fixed finite bounded point-normal and averaged linear shear ports, B+||C_n.||²+||C_t.||²>=c||.||² on H, finite simultaneous hard ceiling d. Use fixed nondimensional length, energy, load and stiffness scales; no common half in the forms. Keep all physical relative rigid modes. For the physical pressure statements assume the local two-sheet disk hypotheses of G420: parallel sheets, an isolated interior normal point p with no other local contacts, positive fixed base point weight a, gap g=w_1-w_2>=0, a pure membrane contact-lineality normal-invisible right inverse J_t for C_t, transverse-gradient G, and the G417–G420 regularity hypotheses. Multiple coincident identical normal rows may be grouped by adding their base weights. Do not treat averaged normal or inclined point-slope rows as point gaps. Both longitudinal edges of the reference sheets remain free and the disks lie strictly inside the overlap.

Let z be any simultaneous hard normalized critical field and define the bounded local functional on compactly supported H² gap tests
$$
T(\phi)=Q_d(z,V_\phi-J_t C_t V_\phi),\qquad Q_d=B-dG,
$$
where V_phi changes the two transverse fields by (phi/2,-phi/2), leaves membrane fields zero, and vanishes outside the disk. Its shear observation after correction is zero. On the punctured disk T is the positive measure mu of G420c supported on the hard zero gap. Choose a smooth compactly supported cutoff chi, 0<=chi<=1, equal to one near p. Then the following identity holds for every smooth compactly supported test and, by continuity, every H² test in H²_0 of the disk:
$$
\boxed{
T(\phi)=T(\chi)\phi(p)+
\int_{x\ne p}[\phi(x)-\phi(p)\chi(x)]\,d\mu(x).
}\tag{G421a}
$$
This is an exact compensated-pressure representation, including the case of infinite total pressure near p. To prove convergence, choose s with 1-eta/2<s<1 in G420c. The G408 point continuity estimate bounds |phi(x)-phi(p)| by C||phi||_{H²} rho sqrt(1+log(R/rho)), hence by C_s||phi||_{H²}rho^s near p. Away from p the measure is locally finite. The compensated integral is consequently a bounded linear functional in H². To prove equality, first let a smooth psi satisfy psi(p)=0. For a standard shrinking radial cutoff chi_R equal to one near p and supported in D_R, psi chi_R has bounded H² norm: psi=O(R), grad psi=O(1) and the first and second cutoff derivatives are O(R^-1), O(R^-2) on area O(R²). Its derivatives are supported in shrinking disks, so it converges weakly to zero in H². Thus T(psi chi_R)->0. The remaining test avoids p and T equals the punctured measure there; dominated convergence using the weighted moment proves T(psi)=int psi dmu. Apply this to psi=phi-phi(p)chi and extend by density in H²_0. There are no independent point dipoles in (G421a); the proof does not assign a point value to an arbitrary H² slope. Change of chi leaves the functional invariant.

If mu has finite mass near p, define the signed effective normal reaction
$$
\boxed{F_p=\int\chi\,d\mu-T(\chi),\qquad T(\phi)=\int\phi\,d\mu-F_p\phi(p).}\tag{G421b}
$$
F_p is independent of the cutoff (difference of two cutoffs vanishes near p). The measure in (G421b) is extended by zero mass at p, a convention that makes F_p unique; adding a pressure atom at p and the same amount to the force would leave T unchanged. The sign is positive for a tensile spring reaction opposing opening in the no-half convention. If mu has infinite mass near p, no finite Radon pressure plus finite scalar point reaction can represent T on the whole disk: restricting such a representation away from p would give exactly mu. This is a genuine distinction between a bounded weak equilibrium functional and finite individual reactions. No finite-mass theorem is claimed here.

## 124. Infinite pressure forces nonclassical normal saturation (G422; stage 817)

For any hard normalized z with infinite punctured pressure mass at even one isolated normal site, take smooth nonnegative bumps phi_R supported in D_R, phi_R(p)=1, phi_R<=1, equal to one on a smaller disk. For small R these are supported where chi=1. By (G421a),
$$
T(\phi_R)=T(\chi)-\int(\chi-\phi_R)\,d\mu\longrightarrow-\infty.
$$
The divergence follows by Fatou for the nonnegative integrand converging to chi off p, which has infinite integral; each compensated integral is finite. The direction v_R=V_phi_R-J_t C_t V_phi_R lies in H, has zero shear, and only the normal point at p is observed, with squared norm a. For each fixed R use the exact directional trial G411a,b with D=k_n a. No k_t enters its numerator or denominator. Taking first k_n->infinity then R->0 gives
$$
\boxed{\lim_{k_n\to\infty} k_n[d-\lambda(k_n,k_t)]=+\infty}
\tag{G422}
$$
uniformly in the sense that the assertion holds along EVERY choice of finite k_t>=1, including k_t->infinity at arbitrary speed, and also if shear is already hard. Indeed for any desired bound choose one fixed R giving the required directional coefficient and then take k_n large; the trial has zero shear. This is a lower obstruction, consistent with the upper power of G419. It does not assert that a real reference hard minimizer has infinite pressure, nor that divergence requires infinite pressure. In particular it excludes the inverse-first-power NORMAL deficit law (even on the hard-shear slice) if such a critical field exists.

## 125. Exact directional reaction coefficient for finite-mass pressure (G423; stage 818)

Assume every installed normal site lies in one of the isolated two-sheet disks of G421, disjoint supports, all local punctured pressures of a given simultaneous hard critical field z have finite mass near their site. Denote the signed forces of (G421b) by F_i and base weights by a_i>0. All gaps at normal sites of an admissible v are nonnegative. Let R_t(z)=J_t*Q_d z on Z_t=ran C_t. Define the coefficient for any positive channel multipliers b_n,b_t by
$$
L_z(b_n,b_t)=\sup_{v\in H,\ Cv\ne0}
\frac{[Q_d(z,v)]_-²}{b_n||C_nv||²+b_t||C_tv||²}.
$$
If the observation range is zero take the supremum as zero. Then
$$
\boxed{
L_z(b_n,b_t)=
\frac{1}{b_n}\sum_i\frac{(F_i^+)²}{a_i}
+\frac{||R_t(z)||²}{b_t}.
}\tag{G423a}
$$
Proof of upper bound: for any v in H first remove its shear observation using the lineality lift, obtaining v0 with unchanged gaps and normal observation. Let g_v be its local gap (unchanged by the pure membrane lift). Subtract the sum of V_(chi_i g_v)-J_t C_t V_(chi_i g_v), with cutoffs equal to one at their site, supported in their disk, 0<=chi_i<=1. The remaining field belongs to H intersect ker C: every affected gap is multiplied by 1-chi_i locally, all other gaps unchanged, all normal rows and shear vanish. Since z is hard-critical, its Q_d pairing with any such hard feasible field is nonnegative by the one-sided z+epsilon direction test. The removed gap increments have nonnegative pressure work by (G421b), which extends to H²_0 tests by boundedness and H² continuity. Thus
$$
Q_d(z,v)\ge-\sum_i F_i g_v(p_i)+\langle R_t(z),C_tv\rangle .
$$
Weighted Cauchy–Schwarz, using g_v(p_i)>=0, gives the upper bound. For the reverse, prescribe arbitrary nonnegative opening values q_i and arbitrary attainable tangential vector h in Z_t. Choose nonnegative shrinking gap bumps at the sites with heights q_i, correct their shear to zero with J_t and add J_t h. This is in H, has the desired normal and shear observations, and its pressure work tends to zero by finite mass and absence of an atom at p in the punctured measure convention. The pairing tends to -sum F_i q_i+<R_t,h>. The squared negative-part quotient therefore reaches the stated supremum by taking q_i=F_i^+/(b_n a_i), h=-R_t/b_t. If these are all zero the upper bound itself gives zero. This also proves invariance of R_t(z) under changing the normal-invisible contact-lineality lift (the difference is hard-feasible in both signs).

Along a common scale k_n=kappa b_n, k_t=kappa b_t, G411 now gives
$$
\boxed{\liminf_{\kappa\to\infty}\kappa[d-\lambda(\kappa b_n,\kappa b_t)]
\ge\sup_{z\in{\cal Z}_d} L_z(b_n,b_t).}\tag{G423b}
$$
For each z with infinite pressure use L_z=infinity by G422. Multiple critical modes are not selected in advance. Even if every z has finite pressure, the supremum need not be finite without a uniform bound. A positive directional coefficient excludes finite endpoint attainment. A zero coefficient does NOT by itself prove a finite endpoint, and the formula is not a matching upper bound on the deficit; it identifies exactly the directional reaction part of G25/G411. A full sharp law still needs uniform repair or control of near-critical directions. The normal term involves positive parts because opening is unilateral; replacing F_i^+ by |F_i| would incorrectly count compressive effective reactions. The shear term uses actual attainable weighted port coordinates, not raw unweighted physical forces.

## 126. Soft force limits and contact-pressure concentration (G424; stage 819)

Use k_n,k_t->infinity (or already hard shear). For attained normalized soft minimizers u_j, coercivity and compact G yield weak subsequences u_j->z with G[z]=1, Cz=0, B[z]=d; indeed installed loads tend to d by G401 and nonnegative B/penalties imply B[u_j]->d, total penalty tends to zero. If B has a gap off a finite-dimensional kernel in the ambient reference space, this also gives strong convergence: B[u_j-z]->0 controls the complementary norm, while weak convergence controls the finite kernel. No strong convergence is needed for the following fixed-test argument.

For the local soft pressures p_j of G413b put f_j=k_{n,j}a g_j(p)>=0. Testing with the shear-corrected direction yields
$$
p_j(\phi)=T_j(\phi)+f_j\phi(p),\qquad
T_j(\phi)=Q_{\lambda_j}(u_j,V_\phi-J_t C_t V_\phi).
$$
For already-hard shear the same identity defines the local positive measure by the hard-shear-compatible variations. T_j(phi)->T(phi) on each fixed test, by weak convergence and load convergence. Away from p this implies vague convergence of positive measures to mu: uniform local mass follows by testing a nonnegative cutoff equal to one on the compact set, then smooth approximation. In particular for chi as in G421, liminf p_j(chi)>=int chi dmu by testing smooth cutoffs avoiding p and exhausting the punctured support. Hence
$$
\boxed{\liminf_j f_j\ge\max(0,F_p)\quad\text{if }\mu\text{ is finite near }p,\qquad
f_j\to+\infty\quad\text{if }\mu\text{ has infinite mass near }p.}\tag{G424a}
$$
If f_j->f<infinity along a subsequence, the pressure converges locally as a positive measure to
$$
\boxed{\mu+(f-F_p)\delta_p,\qquad f-F_p\ge0.}\tag{G424b}
$$
In this formula mu carries zero atom at p by convention; finite force ensures finite punctured mass. Proof: convergence on smooth tests gives T+f delta_p, positivity gives the sign of the atom and uniform local mass, and (G421b) gives the displayed measure. Thus even a finite punctured hard pressure does not prove convergence of soft force to F_p: concentration at the site can add an atom. If force is bounded but its limit is not specified, the same statement applies to each cluster subsequence. Neither a uniform bound on all soft normal forces nor the absence of an atom is established by this argument. For a sequence with unbounded f_j and finite mu, cancellation of force and pressure remains possible. All statements are local; no claim that arbitrary folded contact multipliers are positive individual measures is made.

## 127. General exact load-force integral and a necessary and sufficient inverse-rate criterion (G425; stage 820)

This section returns to the general G401 Hilbert cone model, without the isolated-disk hypotheses. Fix finite layout and either hold one multiplier fixed at a positive value (the other may already be hard), or use a common ray kappa b_n,kappa b_t with fixed b_n,b_t>0. Work on the corresponding closed cone with fixed hard equalities. Write L(k)=inf_{H',G=1}(A[u]+k||D u||²), where A includes fixed nonnegative elastic and fixed spring work and D is the variable observation (weighted stack on a ray). Require A+||D.||² coercive on H', compact G and finite hard ceiling d_D. The hard equality is D=0; for normal-only hardening with fixed shear, d_D=d_n(k_t), not necessarily the simultaneous d. For k>=1, minimizers exist and have a uniform reference bound since L<=d_D. Let Z(k) be their set and define r_min²(k),r_max²(k) as the minimum and maximum of ||Du||² on Z(k), attained by weak compactness and finite-rank D. Then
$$
\boxed{L'_+(k)=r_{\min}²(k),\qquad L'_-(k)=r_{\max}²(k).}\tag{G425a}
$$
For the right derivative use a minimizer at k as an upper trial at k+h, and a minimizer at k+h as a lower trial. Along h downarrow 0 the latter has weak limits in Z(k) because L is locally Lipschitz (uniform observation bound), A weakly lower semicontinuous and D finite rank. Taking limits squeezes the derivative to the minimum. The left derivative follows identically with reversed sign. In particular any selected reaction r²(t) lies between the one-sided derivatives; they agree except at at most countably many t by concavity. The monotone locally Lipschitz L tends to d_D, giving the exact integral
$$
\boxed{d_D-L(k)=\int_k^\infty L'(t)\,dt
=\int_k^\infty\frac{\|f(t)\|²}{t²}\,dt,\qquad f(t)=tD u_t.}\tag{G425b}
$$
The squared reaction norm in the integrand is independent of the chosen minimizer almost everywhere. On the exceptional set choose any value (Lebesgue measurable after completion); no mode continuation is required. The integral is an exact identity, not a numerical quadrature prescription.

Consequently
$$
\boxed{d_D-L(k)=O(k^{-1})
\quad\Longleftrightarrow\quad
\sup_{k\ge k_0,\ u\in Z(k)} k||Du||<\infty.}\tag{G425c}
$$
The reverse implication follows immediately by integration. For necessity concavity bounds r_max²(k)<= [L(k)-L(k/2)]/(k/2)<=2[d_D-L(k/2)]/k=O(k^-2) for large k. The same proof is uniform in an external fixed multiplier if coercivity, finite ceiling cap and the assumed rate/reaction constants are uniform in that parameter. This is a criterion for the actual variational critical forces, not just for the reactions of the hard fields. In particular finite pressure in G423 is not sufficient until boundedness of soft normal forces is proved.

More generally if d_D-L(k)~A k^-alpha with A>0, alpha>0, concavity and difference quotients at (1-epsilon)k and (1+epsilon)k squeeze BOTH derivatives to alpha A k^(-alpha-1), by first taking k->infinity for fixed epsilon and then epsilon->0. Thus for every critical minimizer,
$$
\boxed{\|kD u_k\|\sim\sqrt{\alpha A}\ k^{(1-\alpha)/2}.}\tag{G425d}
$$
Conversely if the reaction norm has this asymptotic almost everywhere with the stated constant, (G425b) and elementary power integration give the original load asymptotic. For alpha=1 this identifies the sharp coefficient as the limiting squared weighted reaction norm; alpha>1 forces reactions to vanish. The finite-endpoint case has zero observations on all minimizers at every interior stiffness above the endpoint. As a check the scalar homogeneous cone x,z>=0 with B=(x-z)²+z², G=z², D=x has d=2, x=1/(1+k), deficit 1/(1+k) and f=k/(1+k), verifying all these relations exactly. It is an abstract example, not a plate calculation.

## 128. Status after G425 (stage 820)

New: exact compensated distribution at isolated hard point, obstruction to inverse normal saturation if punctured pressure has infinite mass, exact directional coefficient with finite pressure including unilateral signs and shear, soft force/pressure concentration classification along hard-limit subsequences, and general load-force integral with iff inverse-rate criterion and power-law reaction equivalence. The pressure identities exploit G420's actual regularity and require the isolated parallel two-sheet local geometry and compatible pure membrane shear lift. The integral and reaction-rate equivalence are general fixed-layout cone results with the stated coercivity and compactness. No universal finite pressure or uniform normal force bound has been proved; no matching upper coefficient is claimed for physical normal contact, no proof of absence of contact concentration, and no numerical exponent/force for the reference. Arbitrary inclined/folded contact, averaged normal ports, count-uniform estimates, global placement, design-dependent prestress and G179–G224 recovery remain open. Journal unchanged. Executed exact SymPy checks for weighted directional optimization, signed point balance, power derivative and the scalar cone example; no full regression, independent continuum audit, FE, physical interval evaluation or experiments.


## 129. Local biharmonic singularity lemma with finite pressure and averaged shear (G426; stage 821)

Continue G401/G407/G412/G421–G425 with fixed prescribed compact nonnegative G, bounded nonnegative B, a closed convex homogeneous contact cone H, fixed finite bounded point-normal and averaged linear shear ports, B+||C_n.||²+||C_t.||²>=c||.||² on H, and finite simultaneous hard ceiling d. Use fixed nondimensional length, energy, observation and stiffness scales and the no-common-half convention. Keep legitimate relative rigid modes; both reference longitudinal edges remain free, and physical connectors have positive clearance. The next two sections concern an isolated interior normal point in a parallel two-sheet disk as in G421, with an actual pure membrane shear lift J_t and G given by bounded transverse-gradient work. Assume in that disk constant isotropic uncoupled bending tensors with possibly unequal D_1,D_2>0 (the Poisson ratios may differ), and no local membrane/bending constitutive cross terms. No symmetry of the mode or contact set is assumed. The general coupled parallel energy estimates G417–G420 do not require these extra local constitutive hypotheses, but the explicit scalar singularity below does.

Put D_r=(D_1^-1+D_2^-1)^-1. For a test gap phi use transverse variations (D_r phi/D_1,-D_r phi/D_2), which produce gap phi, and correct the shear by -J_t C_t of that variation. The difference from the half-gap variation of G421 is a common transverse change plus its shear correction, hence a two-sided hard-feasible direction with zero Q_d pairing at a hard critical field. The same holds for soft critical fields with the corresponding installed target form. Compact support and constant isotropic bending give the distributional bending pairing D_r Delta²g: int Hess w:Hess phi=int Delta w Delta phi for these tests, independently of Poisson ratio. The geometric pairing and the shear correction term are bounded functionals of grad phi representable by L² vector kernels (fixed averaged slopes and bounded prestress). Thus locally
$$
D_r\Delta^2g=\nu+\operatorname{div}b,\qquad b\in L²,\tag{G426a}
$$
where for finite hard punctured pressure nu=mu-F_p delta_p in the zero-atom convention of G421, and for finite stiffness nu=p_soft-f_p delta_p with f_p=k_n a g(p). In the hard equation assume finite punctured mass near p; in the soft equation pressure is locally finite by G413/G424 at each fixed stiffness. This equation also covers the hard-shear slice. No uniform bound on the measure or normal force is asserted here. For a soft pressure at an ordinary contact point away from installed points the point-force term is absent.

We give a local expansion applicable to ANY scalar H² field g satisfying (G426a) with a locally finite signed measure nu and b in L². At an interior center p write nu=A delta_p+nu_0 with nu_0({p})=0 (finite signed total variation locally). Then
$$
\boxed{g(p+x)=g(p)+\nabla g(p)\cdot x+\frac{A}{8\pi D_r}|x|²\log|x|+o(|x|²|\log|x||).}\tag{G426b}
$$
The gradient in this assertion is an actual derivative of the equilibrium field, not a bounded point observation on arbitrary H². All remainders are uniform in the direction of x for this fixed field. To prove the formula translate p to zero, localize the RHS by a smooth cutoff equal to one on a smaller disk, and use the fundamental solution Phi(x)=|x|² log|x|/(8 pi). Away from zero Delta Phi=(log|x|+1)/(2 pi), and its flux on a circle equals one, so Delta²Phi=delta_0. Subtract the convolution potentials of the localized measure and vector-divergence source divided by D_r. The difference is biharmonic on the smaller disk and smooth by the constant-coefficient interior elliptic regularity (equivalently apply the harmonic Weyl lemma twice locally). Its first-order Taylor remainder is O(|x|²).

Phi and its first derivative are continuous locally, and thus the finite measure convolution is C¹ there. For r=|x|, its first-order Taylor kernel remainder is bounded by C r²(1+|log r|) uniformly in |y|<=2r by scaling (including y=0), and by C r²(1+|log|y||) for 2r<|y| in the fixed bounded support by Taylor on the segment. For nu_0 split at any fixed small radius epsilon, bound the near part by C r²(1+|log r|)|nu_0|(D_epsilon), and the outer part by C_epsilon r² |nu_0|(support) when r<epsilon/2. Divide by r²|log r|, let r->0 and then epsilon->0, using zero atom. This proves the claimed little-o for the atomless measure, with no density assumption.

For the divergence source the potential is a sum of first derivatives of Phi convolved with localized L² kernels. Its derivative exists continuously since D²Phi is locally L² and translations are continuous in L² (use a fixed larger smooth kernel truncation, which adds only smooth terms on the local patch). For the first-order Taylor remainder of K=grad Phi, the L² norm in |y|<=2r is O(r²): scaling K(ru)=r K(u)+(r log r)u/(4 pi) shows the linear logarithmic part cancels exactly in the Taylor remainder, leaving r times a unit-scale remainder whose L² norm is uniformly bounded in unit directions by local square integrability of K and grad K. Area scaling supplies the second r. On 2r<|y| in a fixed bounded disk, |D²K(y)|<=C/|y|, so Taylor bounds the remainder pointwise by C r²/|y| and its L² norm by C r² sqrt(1+|log r|). Cauchy–Schwarz gives o(r²|log r|) for the full divergence potential. This proves G426b, with the point atom as the only coefficient at the stated logarithmic order. Fixed nondimensional length inside the logarithm is understood; changing it only adds a quadratic term absorbed in the remainder. No uniform asymptotic in stiffness follows from this fixed-field expansion.

## 130. Sign, contact isolation and absence of soft pressure atoms (G427; stage 822)

Under G426's local assumptions, let z be a simultaneous hard critical field with finite punctured pressure at the site. Since g(p)=0 and g>=0, the derivative of g at p vanishes. Use A=-F_p in (G426b):
$$
\boxed{g(p+x)=\frac{F_p}{8\pi D_r}|x|²\log(1/|x|)+o(|x|²\log(1/|x|)).}\tag{G427a}
$$
It follows that F_p>=0. If F_p>0, g is strictly positive in a whole sufficiently small punctured disk, hence mu vanishes there by its support property. Conversely if the punctured pressure has nonzero mass in every neighborhood of p and is finite near p, then F_p=0. Zero F_p alone does not imply non-isolation; the next order of the gap is not classified. This replaces F_p^+ by F_p in G423 for the stated locally isotropic finite-pressure class. For nonproportional anisotropy or local constitutive coupling retain G423's positive part until a suitable fundamental-solution theorem is proved.

For each finite-stiffness soft critical field under these local material hypotheses, the positive contact pressure has no atom at any interior contact point in the disk. If the point is not an installed site, its measure atom would have A>0 in G426b, while g=0 and grad g=0 at that point. The negative leading logarithmic term would violate g>=0. At an installed site with g(p)>0 pressure vanishes locally by continuity; at an installed site with g(p)=0 its normal spring force is zero, so a positive pressure atom would give the same contradiction. Thus the absence of atoms holds at fixed stiffness (also for finite normal stiffness and already-hard shear), not for weak limits. A sequence of atomless measures can concentrate and create an atom, exactly as allowed by G424.

One sufficient no-concentration condition is available without a regularity claim: if p_j are soft pressures converging off p as in G424 and there is a uniform local vanishing mass modulus lim_{R downarrow0} sup_j p_j(D_R(p))=0 (discarding any finite initial segment is harmless for a sequence of atomless soft measures), then their limit has no atom at p and f_j->F_p. To see boundedness first use a fixed small disk with uniformly bounded mass and a nonnegative test chi supported there, chi(p)=1; the fixed-test force identity of G424 bounds f_j. Every cluster then has f-F_p as atom coefficient, forced to zero by the mass modulus, hence convergence. A fixed neighborhood free of soft contact for all sufficiently large j is an immediate sufficient condition. Hard gap isolation from G427a is NOT sufficient to assert this uniform neighborhood or modulus for the soft sequence; shrinking contact rings or sets are not excluded by fixed-field convergence. Nor do G426–G427 prove finite punctured pressure at an arbitrary hard site. This is the remaining normal-force obstruction of G425 in this material class.

## 131. Uniform joint shear correction without prescribing a normal rate (G428; stage 823)

Return to the general G401/G412 model, with any number/orientation of panels and bounded finite vector ports. The only extra lift assumptions are precisely those in G412: J_t maps Z_t=ran C_t into (H intersect -H) intersect ker C_n intersect ker G. It need not be a pure membrane lift if these abstract conditions hold. Neither a local pressure representation, homogeneous material, proportional stiffness, finite number of contact tests nor an assumed single critical mode is needed for this section. Fixed layout and prescribed G are essential. Put
$$
{\cal X}=\{h\in H\cap\ker C_t:G[h]=1\},\quad
E_n[h]=B[h]+k_n||C_nh||²,\quad
S[h]=||J_t^*Bh||².
$$
Write d_t(k_n)=inf_X E_n, Delta_n(k_n)=d-d_t(k_n), tau=1/k_t. As in G412 let M=J_t*BJ_t>=0 on the actual attainable shear range. Exact elimination gives
$$
d-\lambda(k_n,k_t)=\sup_{h\in{\cal X}}
\{d-E_n[h]+\langle R(h),(M+k_t I)^{-1}R(h)\rangle\},\quad R(h)=J_t^*Bh.
$$
For k_n>=1, E_n[h]>=c||h||² on X, so S[h]<=K E_n[h] for K=||J_t*B||²/c. For k_t>2K (if K=0 all shear corrections vanish) the reduced energy and the approximate E_n-tau S are at least E_n/2. Their infima are <=d by testing any simultaneous hard minimizer; attained minimizers have E_n<=2d (or use near-minimizers E_n<=2(d+1)). Existence of the approximate minimizer follows by weak compactness, compact G and finite rank R. The exact reduced minimizer also follows from G412 or the original cone problem. On these bounded sublevels the resolvent error is at most 2(d+1)K||M|| tau². Comparison at the two respective minimizers therefore proves
$$
\boxed{
d-\lambda(k_n,k_t)=
\sup_{h\in{\cal X}}\{d-E_n[h]+\tau S[h]\}+O(\tau²),
}\tag{G428a}
$$
with an absolute remainder uniform in ALL k_n>=1, even diverging arbitrarily faster or slower than k_t. In fact the exact value is no larger than the approximate supremum since (M+k_t I)^-1<=tau I; the error bound gives the other side. This is not a finite-mode truncation: all h retain the complete field and physical contact cone.

Let Z_d be all simultaneous hard normalized minimizers, and S_min,S_max the minimum and maximum of S on Z_d. Both exist because Z_d is weakly compact and R finite rank. For any sequence k_n,k_t->infinity, any sequence of exact or approximate reduced minimizers has bounded E_n<=d+O(tau), hence all weak cluster points are in Z_d, since C_n tends to zero and G normalization is compact. Similarly any sequence of minimizers of E_n on X for k_n->infinity has all weak cluster points in Z_d. Therefore the limsup of S on the former sequences is <=S_max and the liminf of S on the latter is >=S_min. Evaluating G428a at E_n-minimizers and at the approximate reduced minimizers respectively, and separately testing a hard field attaining S_max, yields
$$
\boxed{
\max\{\Delta_n+\tau(S_{\min}-o(1)),\ \tau S_{\max}-O(\tau²)\}
\le d-\lambda(k_n,k_t)
\le \Delta_n+\tau(S_{\max}+o(1)).
}\tag{G428b}
$$
The little-o terms are uniform in the joint sense: they vanish along every sequence with min(k_n,k_t)->infinity (otherwise a violating sequence contradicts the compactness argument). The lower term involving Delta_n can also be intersected with the trivial lower bound Delta_n. This sharp first-order shear envelope relative to the UNKNOWN exact normal-only deficit does not assume any normal power rate. If the shear-only scale is negligible, tau=o(Delta_n) with Delta_n>0, then the joint deficit is asymptotic to Delta_n. If Delta_n=o(tau) and S_max>0, then the joint deficit is asymptotic to tau S_max. If S_max=0 the shear correction is o(tau); no nonzero equivalent is claimed.

In particular, if S has a common value S_* on the entire hard critical set (e.g. a single hard line with both signs admissible, or a singleton), the envelope collapses to the uniform joint expansion
$$
\boxed{d-\lambda(k_n,k_t)=\Delta_n(k_n)+S_*/k_t+o(k_t^{-1}).}\tag{G428c}
$$
This is a sufficient mode-independent coefficient condition, not an assumed property of the reference. It is valid at arbitrary relative hardening speeds, without a prior normal expansion and even when S_*=0 (additive error statement). The coefficient is invariant under allowed G-null lifts on Z_d by the hard two-sided stationarity argument of G412. G425 continues to characterize inverse normal hardening by the actual normal forces; nothing here bounds them.

## 132. Exact joint competition profile and failure of universal additivity (G429; stage 824)

Under G428 define the scaled normal excess e(h)=k_t(E_n[h]-d_t(k_n))>=0 and the profile
$$
P_{n,t}(a)=\max_{h\in{\cal X},\, e(h)\le a} S[h],\qquad a\ge0.
$$
The set is nonempty (E_n minimizer) and weakly compact for fixed a,k_n,k_t, and the maximum is attained by finite-rank continuity. It includes all critical and near-critical fields, not just the minimizers of E_n. The scalar identity
$$
\sup_{h\in{\cal X}}\{S[h]-e(h)\}=\sup_{a\ge0}\{P_{n,t}(a)-a\}
$$
follows by choosing a=e(h) for one direction and a maximizing field with e<=a for the other. Using S[h]<=K E_n[h]<=K(d+a/k_t), for k_t>2K the right side is bounded above by Kd-a/2, while a=0 gives a nonnegative value. Thus the scalar supremum can be restricted to 0<=a<=2Kd (if Kd=0 the deficit is purely normal). Consequently
$$
\boxed{
d-\lambda(k_n,k_t)=\Delta_n(k_n)+\frac1{k_t}
\max_{0\le a\le2Kd}(P_{n,t}(a)-a)+O(k_t^{-2}).
}\tag{G429a}
$$
The maximum exists because the joint field supremum is attained for the approximate reduced problem, or by upper semicontinuity of the profile on a compact interval via weak compactness. This formula gives an exact first-order competition selector even when the hard critical set is multiple and the normal deficit has no known rate. The profile is still a full-field variational quantity; it is not claimed to be an elementary function or a solved global layout optimizer. If it converges uniformly to P on the stated compact interval along a specified joint scaling, the first-order shear correction coefficient converges to max(P(a)-a); no uniform profile convergence is presumed.

A finite-dimensional exact counterexample to universal additivity (distinct from a physical plate realization): take two independent pairs (x_1,z_1),(x_2,z_2), H=R^4, B=sum_i[(x_i-z_i)²+z_i²], G=z_1²+z_2², C_n=x_1, C_t=x_2. Alternatively impose x_1,z_1>=0; the minimizers with x_1=z_1/(1+k_n)>=0 remain available and the shear lift is unchanged. All hypotheses of G428 hold; J_t adds x_2, is G-null, and the simultaneous hard ceiling is 2. Minimizing x_i gives exactly
$$
\lambda(k_n,k_t)=2-\max\{(1+k_n)^{-1},(1+k_t)^{-1}\}.
$$
Here Delta_n=(1+k_n)^-1 and S_min=0,S_max=1 on the normalized hard set z_1²+z_2²=1 (with the stated signs if unilateral). The two separate maxima cannot be added: for k_n=k_t=k, the true leading coefficient is 1, not 2. This is consistent with the bilateral matrix selection G405 and explains why knowledge of a normal-only rate and a shear-only coefficient does not, in general, determine an additive joint law. A single common hard coefficient or an actual near-critical selector is needed.

## 133. Status after G429 (stage 824)

New: local isotropic finite-measure biharmonic expansion with the exact logarithmic point-force coefficient and averaged shear/lower-order L² divergence remainder; sign of finite hard effective normal force, contact isolation when positive, absence of pressure atoms at finite stiffness in those interior disks, and a sufficient no-concentration criterion. General G-null shear-lift result: uniform reciprocal-shear expansion and bounds relative to the exact normal-only deficit at arbitrary joint speeds, additive expansion if the hard critical set has constant squared shear reaction, and a bounded scalar competition profile with an exact counterexample to universal additivity. The local point expansion requires finite punctured hard pressure and constant isotropic uncoupled bending in the disk; unequal rigidities and Poisson ratios allowed. It does NOT prove finite hard pressure, uniform soft force bounds, absence of limiting concentration or a sharp normal rate for the reference. G428–G429 retain arbitrary contact cones under the stated fixed-layout lift/coercivity hypotheses; normal-only optimization and the competition profile are not elementary closed forms. Averaged normal and arbitrary inclined/folded contact, layout/count-uniform bounds, actual reference/folded Green/reaction benchmarks, global placement, design-dependent prestress and G179–G224 recovery remain open. Journal unchanged. Small exact SymPy checks actually executed for biharmonic flux and sign, resolvent error and competing-branch envelope. No full regression, independent continuum audit, FE, physical interval evaluation or experiments.


## 134. A physical local crack-contact solution with infinite pressure (G430; stage 825)

The finite-pressure hypothesis of G426–G427 is not a consequence of the local isotropic plate equation, H² regularity and contact complementarity alone. Here is an exact mechanical local counterexample (not a global buckling eigenfield). Use a common interior disk D_1 in fixed nondimensional length and field units; two identical homogeneous isotropic KL sheets, bending rigidity D_s, the same Poisson ratio in (-1,1/2), uncoupled positive membrane energy, initially touching frictionless contact g=w_1-w_2>=0, and a single point-normal connector at its center p=0 with base weight a>0. Put D_r=D_s/2. Define polar angle 0<=theta<=2 pi measured from the positive horizontal ray. On the whole plane put
$$
g_*(r,\theta)=r^{3/2}(3\sin(\theta/2)-\sin(3\theta/2))
=4r^{3/2}\sin^3(\theta/2).
\tag{G430a}
$$
This continuous single-valued function is nonnegative, vanishes precisely on the positive ray including the origin, is C¹ there, and belongs to H² on bounded disks: away from the origin each piece is smooth, its first derivatives match on the ray, and its Hessian is O(r^-1/2). At zero its derivative is zero. No point evaluation of an arbitrary H² slope is used. Compute
$$
\Delta g_*=6r^{-1/2}\sin(\theta/2),\qquad \Delta^2 g_*=0
$$
off the ray. The Laplacian is continuous across the ray away from the origin; its angular derivative jumps from -3 r^-1/2 at 2 pi to +3 r^-1/2 at 0. Hence on the punctured disk
$$
D_r\Delta^2 g_* = 6D_r r^{-3/2}\,dr\ \text{on the positive ray}.
\tag{G430b}
$$
Here dr is line measure along the ray, not area measure. The pressure is positive, supported on contact and has infinite mass at the tip. It satisfies the weighted moment for every power s>1/2. Also int_{D_R}|Delta g_*|²=36 pi R. For any compactly supported smooth test v on the plane the exact compensated distribution is
$$
\boxed{T_*(v)=\int_{\mathbb R²}\Delta g_*\Delta v
=6\int_0^\infty \frac{v(s,0)-v(0)}{s^{3/2}}\,ds.}\tag{G430c}
$$
To prove it, integrate by parts on r>epsilon, splitting at the ray. The ray contribution is 6 int_epsilon^infinity v(s,0)s^-3/2 ds. At the inner circle the outward normal is -e_r; the boundary pairing (Delta g_*) partial_n v-v partial_n Delta g_* gives -12 epsilon^-1/2 v(0)+O(sqrt(epsilon)), since int_0^{2 pi} sin(theta/2)dtheta=4. This exactly subtracts the divergent constant 6 v(0) int_epsilon^infinity s^-3/2 ds. The volume integral on the deleted disk tends to zero by H² integrability. This proves G430c, including its sign and normalization. By G408 or the fixed-domain H² point continuity estimate the integral near zero converges absolutely and continuously on compactly supported H² tests in a fixed disk. Density extends the identity to H²_0 of any disk, with extension by zero. No finite scalar delta coefficient plus a locally finite positive pressure can represent this distribution; see G421.

It is not merely a formal PDE field. Prescribe the outer displacement AND normal derivative traces of w_1=g_*/2 and w_2=-g_*/2 on D_1 (the disk is a local clamped-trace patch, not a change to the free longitudinal edges of the global reference). Require the actual contact inequality on the entire disk, and the hard central point gap g(0)=0. Take the membrane traces zero and allow all compatible H¹ membrane variations. Include simple linear shear channels exactly as in G293, with fixed L² averaging footprints in the disk and equal positive interface eccentricity magnitudes e: slip A_i[v_1-v_2-e grad w_1-e grad w_2]. These are the sign conventions of §1. All shear stiffnesses can be arbitrary nonnegative, including hard shear. In terms of mean m=(w_1+w_2)/2, slip is A_i[v_1-v_2-2e grad m]. It vanishes identically for m=v_1=v_2=0, independently of g. The elastic bending energy decomposes into the positive mean part and D_r times the isotropic gap bending form. Mean and membrane energy and shear work attain their common lower bound zero for these fields, for EVERY feasible gap. This constructs a genuine local two-sheet model including simple shear, with exact symmetry-induced decoupling in this example only; do not infer decoupling for the general model.

Thus the local hard problem reduces to minimizing D_r times the isotropic gap bending energy on g=g_*+v, v in H²_0(D_1), g>=0, g(0)=0. For variations with zero clamped trace the bilinear Hessian pairing equals the Laplacian pairing even when the first argument is g_* (use compactly supported tests and density). The bending energy difference is exactly
$$
D_r(2T_*(v)+\|\Delta v\|_2²).
$$
For hard feasible v, v(0)=0 and v(s,0)>=0 on the positive ray because g_* vanishes there; outside the disk extend v by zero. Hence T_*(v)>=0. The squared Laplacian norm is coercive on H²_0, so g_* is the UNIQUE hard minimizer of the local gap energy. This is a full 2D local obstacle problem with prescribed nonhomogeneous outer trace, no geometric work in this patch problem, and not a normalized global buckling minimization. It rigorously refutes a purely local universal finite-pressure claim for the isotropic mechanics of G426. It does NOT prove that the rectangular free-edge reference has an infinite-pressure critical mode. The full structural prestress, external supports and spectral normalization may impose additional restrictions.

## 135. Exact square-root hardening law for the local mechanical example (G431; stage 826)

Keep all the local patch data of G430. Now replace the hard central normal equality by k_n a g(0)². Because the shear and mean/membrane energies minimize to zero at every gap, their exact inclusion does not change this patch's scalar value for ANY shear multiplier or already-hard shear. Define E_h to be the hard minimum bending energy and E(k_n) the local soft minimum total energy. They have dimensions of energy in the chosen scaling, NOT critical load or stress. The exact difference by the preceding gap reduction is
$$
E_h-E(k_n)=\sup_{v\in H^2_0(D_1),\ g_*+v\ge0}
\{-2D_r T_*(v)-D_r\|\Delta v\|²-k_n a v(0)²\}.
$$
Existence and uniqueness of the soft gap minimizer follow from coercivity of the strictly convex quadratic on the affine clamped-trace space, weakly closed convex contact, and point continuity. Let L=sqrt(D_r/(k_n a)) in the fixed scales. Homogeneity g_*(L y)=L^{3/2}g_*(y) gives the bijective change v(x)=L^{3/2}V(x/L), with V in H²_0(D_{1/L}), extension by zero. Then T_*(v)=L T_*(V), ||Delta v||²=L||Delta V||² and k_n a v(0)²=D_r L V(0)². Consequently
$$
\boxed{E_h-E(k_n)=D_r L\,\mathcal C(1/L),\quad
\mathcal C(R)=\sup_{\substack{V\in H^2_0(D_R)\\g_*+V\ge0}}
[-2T_*(V)-\|\Delta V\|²-V(0)²].}\tag{G431a}
$$
Extend V by zero; contact then holds on the whole plane. C(R) is nonnegative, nondecreasing in R by zero extension. We next prove a positive finite limiting constant with explicit bounds, not assume a blow-up optimizer.

Let q=V(0)>=0 and H=||Delta V||_2. On the entire positive ray V>=0. For any R'>0, t in (0,1), the affine-annihilating observation
$$
\ell(V)=V(tR',0)-(1-t)V(0)-tV(R',0)
$$
has homogeneous bending dual norm squared
$$
(R')² t(1-t)\mathsf H(t)/(4\pi),\qquad
\mathsf H(t)=-t\log t-(1-t)\log(1-t).
\tag{G431b}
$$
Indeed use the whole-plane biharmonic fundamental solution of G426 with the three point coefficients 1,-(1-t),-t. Their zeroth and first moments vanish, making the potential K grow at most logarithmically at infinity, Delta K=O(r^-2) and its first derivative O(r^-3). The logarithmic singularities of Delta K at the three points are square integrable. Distributional integration by parts gives int Delta K Delta V=ell(V) and int |Delta K|²=sum_{i,j} c_i c_j Phi(x_i-x_j); the latter follows by large-radius cutoff (boundary terms vanish by the stated decay) or regularizing the point kernels. Evaluating the pair distances gives exactly G431b; the log R' coefficient cancels. Density covers the compactly supported H² V. Thus Cauchy–Schwarz and V(R',0)>=0 give
$$
V(tR',0)-q\ge -tq-H R'\sqrt{t(1-t)\mathsf H(t)/(4\pi)}.
$$
Since -(1-t)log(1-t)<=t, the integral of the square-root factor against t^-3/2 dt on (0,1) is <=c_0=sqrt(3/pi): bound it by (4 pi)^-1/2 int_0^1 t^-1/2 sqrt(1-log t)dt, and use Jensen with normalized density (1/2)t^-1/2 whose mean of -log t is 2. Integrate the displayed lower bound on s<R', and use V(s,0)>=0 on s>=R'. G430c gives
$$
T_*(V)\ge-6(4q/\sqrt{R'}+c_0 H\sqrt{R'}).
$$
Optimize R'=4q/(c_0 H) for q,H>0, with q=0 giving T_*(V)>=0 and H=0 implying V=0. It follows that
$$
-T_*(V)\le24\sqrt{c_0}\sqrt{qH},\qquad
-2T_*(V)-H²-q²\le288c_0
$$
by q²+H²>=2qH and maximizing the remaining quadratic in sqrt(qH). This bound is independent of the support radius. For a lower bound take the nonnegative radial bump W(x)=(1-|x|²)_+², where the subscript means the polynomial on the unit disk and zero outside (not the square of a negative exterior value). It has continuous first derivatives across the circle and is in H²_0(D_1). Direct integration gives W(0)=1, T_*(W)=-128/7, ||Delta W||²=64 pi/3. Use V(x)=b W(x/R') with b>=0, feasible since g_*>=0. The supremum over b is (128/7)² R'/[(R')²+64 pi/3], maximized at R'=sqrt(64 pi/3). This bump fits every sufficiently large disk. Hence
$$
\boxed{
0<\frac{1024}{49}\sqrt{\frac3\pi}
\le\mathcal C_\infty:=\lim_{R\to\infty}\mathcal C(R)
\le288\sqrt{\frac3\pi}<\infty.}\tag{G431c}
$$
Combining with the exact scaling proves the sharp exponent and exact variational coefficient
$$
\boxed{E_h-E(k_n)\sim
\frac{D_r^{3/2}}{\sqrt a}\mathcal C_\infty\, k_n^{-1/2}.}\tag{G431d}
$$
The constant C_infty is defined by a monotone whole-plane limit of full contact problems and is bounded explicitly; its elementary value or a maximizing whole-plane field is NOT determined. The upper and lower bounds do not purport to be equal. The amplitude of g_* and outer disk trace were fixed by G430, and the coefficient uses that normalization and units. For this local example the square-root exponent is exact, with no numerical fit, irrespective of linear shear stiffness due to its actual symmetry. It is not a computed exponent for a globally normalized eigenvalue.

## 136. Exact reaction exponent for the local example (G432; stage 827)

The soft patch energy is concave, increasing in k_n, with derivative a g_{k_n}(0)² by the same minimizing difference-quotient proof as G425 (here an affine space with fixed traces, no spectral normalization; compactness comes from clamped coercivity). Apply the concave regular-variation derivative squeeze of G425 to G431d. Write A_loc=D_r^{3/2} C_infty/sqrt(a)>0. Then
$$
\boxed{
g_{k_n}(0)\sim\sqrt{\frac{A_{\rm loc}}{2a}}\,k_n^{-3/4},
\quad
f_n(k_n)=k_n a g_{k_n}(0)\sim
\sqrt{\frac{a A_{\rm loc}}{2}}\,k_n^{1/4}.
}\tag{G432}
$$
The raw normal force grows without bound, even though its gap tends to zero and the total penalty work tends to zero. The weighted force k_n sqrt(a) g has coefficient sqrt(A_loc/2). Shear reactions in this exact patch minimizer are zero for the reason proved in G430; this does not assert zero shear for a global buckling field or a general asymmetric pair. In particular these results show a realizable local infinite-pressure mechanism and nonclassical penalty law in the actual 2D bending mechanics, not merely an epigraph cone. They do not settle G425 for the reference eigenproblem.

## 137. A general quantitative pressure-tail obstruction to fast spectral saturation (G433; stage 828)

Return to the normalized GLOBAL cone buckling problem of G401/G411/G420–G422, finite fixed interior point layout, fixed prescribed G, and actual normal-invisible pure membrane shear lift. The following implication is not restricted to the crack field of G430. Let z be any simultaneous hard normalized critical field, and choose one isolated two-sheet contact disk of G421 with normal point weight a and positive punctured pressure mu. Fix a smaller radius R0 where chi=1. Put
$$
M(R)=\mu(\{R<|x-p|<R_0\}),\quad
\psi(t)=(1-t²)^2\ (0\le t\le1),\quad \psi(t)=0\ (t>1),
\quad \phi_R(x)=\psi(|x-p|/R).
$$
Define M_b(R)=-T(phi_R), where T is the actual hard functional of G421a. The compensated formula applies to this H²_0 test; G420 supplies a weighted moment with exponent <1. From positivity,
$$
M_b(R)=\int(\chi-\phi_R)d\mu-T(\chi)\ge M(R)-T(\chi)
$$
for R<R0, with all integrals compensated as in G421. Also |M_b(R)|<=C/R by the boundedness of T in H². Let v_R be the corresponding unit-gap variation corrected to zero shear, as in G421. It lies in H, has only the normal point at p observed with squared norm a, has B[v_R]<=C_b/R² and G[v_R]<=C_g, |G(z,v_R)|<=sqrt(C_g). These follow by rescaling the compact gap bump in 2D, fixed bounded constitutive tensors, bounded transverse-gradient G, and the bounded pure membrane lift of its O(1) averaged slip. Choose C_b>0 sufficiently large, and a small R. In G411a use amplitude epsilon=M_b(R)_+/(C_b/R²+k_n a). The numerator is at least M_b(R)_+²/(C_b/R²+k_n a) because Q_d[v_R]<=B[v_R]. At k_n=R^-2, epsilon=O(R), and the denominator is 1+O(R). Therefore
$$
\boxed{
d-\lambda(R^{-2},k_t)\ge
c_b R² M_b(R)_+²,\qquad
d-\lambda(k_n,\infty)\le C k_n^{-\alpha}\ \Longrightarrow\
M(R)=O(1+R^{\alpha-1}).
}\tag{G433a}
$$
Here lambda(k_n,infinity)=d_t(k_n), the already-hard-shear problem; the lower inequality holds for all k_t>=1 including hard shear. The constants are fixed-layout and may depend on the chosen hard field. In the implication alpha>0. In particular alpha>=1 forces finite punctured pressure, and a measured/proved tail M(R)~c R^-sigma with sigma>0 excludes any upper spectral power alpha>1-sigma. This strengthens G422 to a quantitative obstruction. It does not show existence of a critical field with a particular tail.

For the locally isotropic uncoupled material of G426 the lower-bound coefficient can be made explicit. Assume the actual pressure tail M(R)~c_mu R^-sigma with c_mu>0 and 0<sigma<1 (consistent with the available weighted moment). This is an assumption on the actual hard field in this conditional result, not a prescribed pressure in the global model. The gap variation with weights D_r/D_i of G426 has the same T pairing. Tonelli and the layer-cake representation give, up to the fixed finite cutoff term,
$$
M_b(R)=\int_0^R[-\psi'(s/R)/R]M(s)\,ds+O(1)
\sim c_\mu R^{-\sigma} I_\sigma,\qquad
I_\sigma=\frac8{(2-\sigma)(4-\sigma)} .
$$
For the limit use M(Rt)<=2c_mu (Rt)^-sigma for small R and the integrable kernel -psi'(t)=4t(1-t²). In the bending term, compact support, the isotropic constant tensors and weighted gap variation give exactly D_r (64 pi/3)/R². Shear correction costs O(1) because of its bounded norm and no local membrane/bending coupling; geometric work is O(1). Thus Q_d[v_R]=b/R²+O(1) with b=D_r 64 pi/3. Choose R=h/sqrt(k_n), h>0 fixed. In G411a the exact minimizing quadratic amplitude M_b(R)/(Q_d[v_R]+k_n a) tends to zero (the coefficient in the denominator is positive for large k_n), and G normalization denominator tends to one. This yields
$$
\liminf_{k_n\to\infty} k_n^{1-\sigma}(d-\lambda(k_n,k_t))
\ge (c_\mu I_\sigma)^2 h^{-2\sigma}/(a+b/h²).
$$
It holds along every sequence of k_t>=1, including hard shear, since the trial's shear is identically zero. Maximize over h by h²=(1-sigma)b/(sigma a). We obtain
$$
\boxed{
\liminf_{k_n\to\infty} k_n^{1-\sigma}(d-\lambda(k_n,k_t))
\ge
(c_\mu I_\sigma)^2\,\sigma^\sigma(1-\sigma)^{1-\sigma}
a^{\sigma-1} b^{-\sigma}.
}\tag{G433b}
$$
This is an explicit optimized radial-bump LOWER coefficient, not the sharp global coefficient. For the G430 local pressure c_mu=12D_r, sigma=1/2, it recovers the same lower constant D_r^{3/2}/sqrt(a) times (1024/49)sqrt(3/pi) as G431c; this is an algebraic consistency check only because the local patch is not a global eigenfield. The global upper rate remains G419 for its applicable class, or a sharper result must be proved separately. No mode, active contact region or shear ratio is assumed in the implication G433a. G428–G429 remain the exact joint shear-selection results.

## 138. Status after G433 (stage 828)

New: an exact r^(3/2) nonnegative 2D isotropic crack-contact field with positive infinite-mass punctured pressure, proved to be the unique gap minimizer of a local two-plate clamped-trace obstacle problem including the actual simple averaged shear law (decoupled there by equal sheet symmetry); exact square-root energy hardening exponent and reaction growth exponent for this patch, with an exact variational limiting constant and explicit positive finite bounds; general quantitative pressure-tail obstruction for global critical fields and an optimized lower coefficient when an actual pressure tail is known. The patch has nonhomogeneous outer traces, no geometric work, and is NOT a global buckling counterexample or a change to the free longitudinal edges of the reference. The local example shows that a universal finite-pressure proof based only on the interior equilibrium and positivity is impossible. It neither proves nor refutes finite pressure in the actual globally normalized rectangular reference. The constant in G431 has not been evaluated sharply; no exact elementary whole-plane optimizer is claimed. G433b requires the actual tail law and local isotropic tensors, G433a only the prior local gap/lift conditions. No universal sharp global normal rate or mixed coefficient, no arbitrary inclined/folded or averaged-normal extension, no count-uniform estimates, global placement, design-dependent prestress, actual reference/folded numerical reaction benchmarks or G179–G224 recovery. Journal unchanged. Executed exact SymPy checks for angular solution, pressure jump, bending and bump integrals, Green Gram, scaling, bounds and optimized pressure-tail trial; no full regression, FE, independent continuum audit or physical experiment.


## 139. Classification of homogeneous subquadratic contact tips (G434; stage 829)

Keep the actual full-field model, bounded averaged linear shear ports and the fixed positive interior clearance. This local theorem concerns the scalar constant isotropic relative bending operator of G426 (unequal positive sheet rigidities are allowed), NOT a general anisotropic or membrane-coupled principal operator. Let g=r^beta f(theta) be nonzero, nonnegative, homogeneous on the plane, locally H², with 1<beta<2, and D_r Delta²g a positive distribution on the punctured plane supported on {g=0}. No topology, number of contact rays, symmetry, or angular positivity interval is prescribed. A positive distribution is a Radon measure away from the origin. Put m=beta-1 in (0,1). On a fixed annulus f is periodic H² and hence C¹. At every zero f'=0 by nonnegativity. On any component (0,omega) of {f>0}, after rotation, the angular equation is
$$
(\partial_\theta²+(\beta-2)²)(\partial_\theta²+\beta²)f=0.
$$
The clamped conditions at theta=0 give
$$
f=A[\cos(\beta\theta)-\cos((\beta-2)\theta)]
+B[\sin(\beta\theta)-\frac{\beta}{\beta-2}\sin((\beta-2)\theta)].
$$
The determinant of the two remaining endpoint conditions f(omega)=f'(omega)=0 is
$$
\frac4{m-1}[m²\sin²\omega-\sin²(m\omega)].
\tag{G434a}
$$
This follows by direct expansion of the two basis functions and their first derivatives. For 0<omega<=pi, strict concavity of sin on [0,pi] implies sin(m omega)>m sin(omega), so the determinant cannot vanish. Thus every positivity component has length >pi; there can be at most one. If f>0 everywhere, periodicity and the Fourier equation require one of beta or |beta-2| to be an integer, impossible in this open interval. Since g is nonzero there is one positivity interval.

If its length is <2 pi, the complementary interval has positive length and f=0 there. At a boundary ray away from the origin, the distribution Delta²g contains a normal derivative of a line delta if Delta g jumps. Such a derivative cannot be part of a measure: test with uniformly bounded smooth functions whose normal derivative on a compact segment of the ray diverges. Since f=f'=0 and the other side is zero, this requires f''=0 at the two ends. At the initial end f''=-4m A, so A=0. At omega in (pi,2 pi), f'(omega)=0 gives cos(beta omega)=cos((beta-2)omega), hence sin(m omega) sin(omega)=0. Here sin(omega) is nonzero; m omega is an integer multiple n pi. Then f(omega)=B(-1)^n sin(omega) [1+beta/(beta-2)], nonzero unless B=0 (m>0). Contradiction.

Therefore omega=2 pi, the contact set is one ray. The determinant requires sin(2 pi m)=0, giving m=1/2. For beta=3/2 the two basis functions satisfy the endpoint value and derivative conditions, but f''(0)=-2A and f''(2 pi)=2A. Positivity of the punctured pressure again requires no jump of Delta g, so A=0. The remaining basis is minus 4 sin³(theta/2); nonnegativity requires B<0. Writing a positive amplitude c=-B, the exact classification is
$$
\boxed{\beta=3/2,\qquad
g=c r^{3/2}(3\sin(\theta/2)-\sin(3\theta/2)),\quad c>0.}\tag{G434b}
$$
The converse including sign and H² admissibility is G430: the pressure is 6D_r c r^-3/2 dr on that ray. This is exhaustive only in the homogeneous nonzero subquadratic scalar isotropic class. Quadratic/logarithmic, nonhomogeneous, anisotropic and coupled limits are not classified. It neither assumes nor proves that the global reference admits a homogeneous blow-up.

## 140. Transfer from an actual critical gap to the homogeneous classification (G435; stage 830)

Use the isolated interior two-sheet disk, fixed prescribed prestress, weighted gap variation and actual normal-invisible pure membrane shear lift of G421/G426. Without a finite pressure assumption, their punctured equation is D_r Delta²g=mu+div b with b in L² locally: this follows from the same weighted bending pairing on tests supported away from p; the pressure is the positive punctured distribution of G421. It is supported on contact. Translate p to zero. Suppose along R_j down to zero, g_j(y)=R_j^-beta g(R_j y) converges weakly in H² on each bounded disk to a nonzero homogeneous field h of degree beta in (1,2). The assumption is on the actual normalized hard global field; no assumption on contact topology is added.

For any smooth compact test phi supported away from zero,
$$
D_r\int\Delta g_j\Delta\phi
=R_j^{2-\beta}\left[\mu(\phi(\cdot/R_j))
-\int b\cdot\nabla[\phi(\cdot/R_j)]\right].
$$
The second term tends to zero since the L² norm of the rescaled test gradient is unchanged in two dimensions, b is locally L² and 2-beta>0. Hence D_r Delta²h is a positive distribution on the punctured plane, supported on {h=0}: weak H² convergence gives strong uniform convergence on compact subsets by the compact two-dimensional Sobolev embedding (or by subsequence and uniqueness), so a test supported where h>0 eventually lies in {g_j>0}. Consequently G434 applies. The normalized limit, with arbitrary orientation, MUST have beta=3/2 and amplitude c>0. The scaled positive pressures converge distributionally and vaguely on compact punctured annuli (use a nonnegative test equal to one on the compact set to bound mass). No convergence of total pressure through the origin follows. In particular this proves a selection rule for any actual subquadratic homogeneous blow-up, without prescribing a ray or ignoring the linear shear. Existence, uniqueness and homogeneity of such blow-ups for global critical fields remain open.

## 141. Full contact-cell spectral lower coefficient from actual blow-ups (G436; stage 831)

This improves the radial test of G433b when an actual gap blow-up is available. Keep the same hypotheses as G435, and a fixed finite layout. Let z be a simultaneous hard critical field, G[z]=1, B[z]=d. At an isolated normal site with weight a>0, suppose R^-3/2 g(R.) converges weakly in H² on every fixed disk to c g_* of G430, c>0, as R tends to zero (rotation is immaterial). For a subsequential limit only, the conclusion below holds along the corresponding stiffness subsequence. Set
$$
R=\sqrt{D_r/(k_n a)}.
$$
For any V compactly supported in H² of the plane with c g_*+V>=0, choose a nonnegative smooth compact cutoff chi equal to one on its support. Uniform convergence on a disk containing the support implies g_R+V+epsilon chi>=0 for all sufficiently small R at each epsilon>0. Outside the support of V the addition is nonnegative. Put W=V+epsilon chi. Introduce the physical gap increment R^(3/2)W(x/R), split into the two sheets with weights D_r/D_i of G426 and subtract its exact pure membrane shear lift. Denote the full increment by v_R. It preserves all contact constraints (isolated two-sheet disk), leaves other normal sites unchanged, and has C_t v_R=0. The pure membrane correction has norm O(R^(3/2)): the L² norm of the transverse gradient and hence all fixed L²-averaged slips are O(R^(3/2)). It does not change contact or geometric work under the G426 lift assumptions. The normal gap increment at the site is R^(3/2)W(0). For compactly supported H² tests the weak bending pairing and geometric/shear estimates give
$$
Q_d(z,v_R)=D_r R \int\Delta g_R\Delta W+o(R),\quad
Q_d[v_R]=D_r R\|\Delta W\|²+o(R),\quad
k_n\|C_nv_R\|²=D_r R W(0)².
$$
Indeed the lower-order geometric and shear pairing is bounded by the fixed L² divergence kernel times the gradient norm O(R^(3/2)); the pure membrane self-energy and geometric self-work are O(R³). The compact-support isotropic bending identity is independent of the two Poisson ratios. Also G[z+v_R]=1+o(1)>0. Evaluate the full Rayleigh quotient on z+v_R, with zero shear penalty for ANY k_t including hard shear:
$$
\liminf_{k_n\to\infty}
\sqrt{k_n}(d-\lambda(k_n,k_t))
\ge\frac{D_r^{3/2}}{\sqrt a}
[-2c T_*(W)-\|\Delta W\|²-W(0)²].
$$
First take the stiffness limit, then epsilon down to zero. T_* is continuous on H² tests supported in the fixed disk by G430. Now take the supremum over all compactly supported V satisfying the cell obstacle. Scaling V=c V_0 identifies exactly c² C_infty of G431, not merely the nonnegative radial bump. Thus
$$
\boxed{\liminf_{k_n\to\infty}\sqrt{k_n}
(d-\lambda(k_n,k_t))
\ge c² D_r^{3/2}a^{-1/2}\mathcal C_\infty.}\tag{G436a}
$$
The inequality holds for arbitrary shear hardening speeds, uniformly in the sense of all sequences, and does not require the soft minimizing gap to have the same topology. C_infty is the exact variational cell constant bounded in G431; its sharp elementary value is unknown. If only a sequence R_j gives the limit, use k_n,j=D_r/(a R_j²); then the liminf is along that sequence only.

For finitely many distinct isolated sites of the SAME normalized hard field, each possessing the full blow-up limit with amplitude c_i and rigidity D_ri, take disjoint fixed disks and sum the rescaled increments, using R_i=sqrt(D_ri/(k_n a_i)). Local bending self-works add exactly, the cross geometric and global membrane-lift works are O(k_n^-3/2) by the finite number of sites and gradient estimates, and the normal observation matrix is diagonal for these local variations. Feasibility survives in each disk and elsewhere. Repeat the limit for independent compact tests at every site and take their separate suprema:
$$
\boxed{\liminf_{k_n\to\infty}\sqrt{k_n}
(d-\lambda(k_n,k_t))
\ge\mathcal C_\infty\sum_i
c_i² D_{ri}^{3/2}/\sqrt{a_i}.}\tag{G436b}
$$
The sum is over sites of one hard field, not independent maxima from different modes. This does not prove a matching upper bound, actual blow-up existence, uniformity in count or a sharp global coefficient. The use of a global hard field, rather than a prescribed local outer trace, is essential.

## 142. General contact-residual characterization of saturation (G437; stage 832)

Return to G425 with arbitrary fixed finite normal/shear ports, any number/orientation of walls, any weakly closed convex homogeneous contact cone H' in a Hilbert space V', and no local material, topology, shear lift, spectral multiplicity or active-set hypothesis. V' may be a closed linear subspace with exact hard constraints, e.g. ker C_t. Retain the G425 hypotheses: bounded nonnegative A, compact nonnegative G, bounded finite-rank D, A+||D.||² coercive on H', finite hard ceiling d_D. D is the weighted normal stack on a fixed-shear slice, the shear stack, or the combined weighted stack for any fixed positive ray of linear normal and shear stiffnesses. All adjoints below use the fixed reference metric on V' and Euclidean observation metric. No point evaluation of unregularized membrane displacement/slopes is introduced.

For a normalized minimizing field u at k>=1, write L=L(k), f=kDu, T=(A-LG)u (Riesz vector), and define the full equilibrium/contact residual
$$
P=T+D^* f.
$$
The feasible one-sided direction u+t v for v in H', t>=0, in the Rayleigh quotient proves <P,v>>=0. Also <P,u>=0 by normalization and stationarity of the quotient along u. Thus P is in the positive dual cone and is complementary, without requiring the existence of individual contact multipliers or a measure representation. On the bilateral space P=0. In a physical contact model P is the weak contact-reaction functional after support/hard constraints have been incorporated in V'.

Let Z=ran D and define J=(DD^*|_Z)^-1 D, taking J=0 for Z={0}. This is a fixed bounded map from V' to Z; the inverse exists on the actual attainable finite-dimensional observation range. Since f belongs to Z, JD^*f=f. Hence
$$
\boxed{f=JP-JT,\qquad
\|f-JP\|\le C_T,\quad
\|P\|\le C_0+\|D\|\|f\|.}\tag{G437a}
$$
Here C_0=(||A||+d_D||G||) sqrt(d_D/c) with c the coercivity constant of A+||D.||², and C_T=||J|| C_0, since 0<=L<=d_D and ||u||²<=d_D/c. Also ||f||<=||J|| ||P||+C_T. No full-row-rank assumption is needed. The constants depend on the layout, metric and ray, not k or the chosen minimizer. This recovers actual reaction magnitudes from the projected dual residual even when pressure measures cannot be separated.

For every 0<alpha<=1, G425 and concavity give the following exact order equivalence (all minimizing fields at each k):
$$
\boxed{
d_D-L(k)=O(k^{-\alpha})
\ \Longleftrightarrow\
\sup_{u\in Z(k)}\|P(k,u)\|=O(k^{(1-\alpha)/2})
\ \Longleftrightarrow\
\sup_{u\in Z(k)}\|JP(k,u)\|=O(k^{(1-\alpha)/2}).
}\tag{G437b}
$$
Here Z(k) denotes the set of normalized critical minimizers, distinct from Z=ran D. Proof: the rate implies ||f||²=k²||Du||²<=2k[d_D-L(k/2)]=O(k^(1-alpha)) by the left difference quotient of the concave load. Conversely that force estimate integrates by G425b since alpha>0. The residual inequalities above give both equivalences because the exponent is nonnegative. In particular bounded weak contact residual is necessary and sufficient for classical inverse hardening. For alpha>1 the bounded additive T cannot be discarded.

For 0<alpha<1 and A_* >0, the sharp coefficient also transfers:
$$
\boxed{d_D-L(k)\sim A_* k^{-\alpha}
\ \Longleftrightarrow\
\|JP(k,u)\|\sim\sqrt{\alpha A_*}\,k^{(1-\alpha)/2}
\quad\text{uniformly over }u\in Z(k).}\tag{G437c}
$$
Use G425d for necessity and G425b for sufficiency, noting the O(1) error in (G437a) is negligible at the growing scale. Almost-everywhere convergence for a choice of minimizing fields suffices for the integral direction. At alpha=1 the exact coefficient is from JP-JT, not JP alone. This is a geometry-independent order and coefficient criterion, not a closed elementary evaluation of P.

A local pressure version follows in the isolated disks of G424: with base weight a_i, let p_i be the positive soft pressure, choose a fixed nonnegative smooth chi_i supported in its disk and equal to one on a smaller disk. The actual weighted force satisfies f_i=[p_i(chi_i)-T_i(chi_i)]/sqrt(a_i), with T_i(chi_i) uniformly bounded by full-field energy and fixed shear-corrected tests. Thus (G437b) is equivalently an O(k^((1-alpha)/2)) bound on all these local pressure tests when they cover all variable normal sites on the hard-shear slice. For alpha<1 the corresponding weighted Euclidean pressure vector has the same asymptotic norm as f. Positivity controls the masses on the smaller disks; the outer annular parts are uniformly bounded by fixed tests away from the sites. No hard pressure mass assumption is sufficient by itself; actual soft residuals or pressures are required. No statement about distinct contact multipliers in general folded networks is inferred from this local corollary.

## 143. General joint inverse-rate test without shear elimination (G438; stage 833)

Take any fixed finite layout in G401, with both linear normal and shear channels and the simultaneous finite hard ceiling d. Require B+||C_n.||²+||C_t.||² coercive on H. Let P_diag be the G437 residual on the common ray k_n=k_t=k, D=(C_n,C_t). Monotonicity in both penalties yields, without any contact-lineality lift,
$$
\boxed{
d-\lambda(k_n,k_t)=O(k_n^{-1}+k_t^{-1})
\ \text{uniformly for }k_n,k_t\ge1
\quad\Longleftrightarrow\quad
\sup_{k\ge1,u\in Z_{\rm diag}(k)}\|P_{\rm diag}(k,u)\|<\infty.}\tag{G438a}
$$
The forward implication follows by taking the diagonal and G437b. Conversely set k=min(k_n,k_t); monotonicity bounds the joint deficit by the diagonal deficit, and 1/k<=1/k_n+1/k_t. The same proof for 0<alpha<=1 gives a uniform O(k_n^-alpha+k_t^-alpha) bound iff the diagonal residual is O(k^((1-alpha)/2)). This is a joint bound, not an additive asymptotic. It covers arbitrary relative speeds and general folded orientations wherever G401 applies, even with no pure membrane lift. In the G428 lift class the sharper separation Delta_n+O(k_t^-1) remains available and a nonclassical normal exponent need not be imposed on the shear channel. Neither the diagonal criterion nor its local counterpart determines the coefficient when two competing modes switch. No uniformity as the number of ports or their geometry changes is asserted.

## 144. Status after G438 (stage 833)

G434 classifies all nonzero homogeneous scalar isotropic subquadratic contact tips: a single ray and exponent 3/2, without an assumed angular contact topology. G435 proves the conditional transfer from actual homogeneous global blow-ups, including the averaged linear shear lower-order source. G436 gives a full variational contact-cell LOWER spectral coefficient for actual crack blow-ups, adding contributions of distinct sites in a single normalized hard field. G437 identifies rate and (for nonclassical powers) coefficient directly from the projected full weak contact residual for arbitrary fixed finite normal/shear ports and homogeneous convex cones. G438 is a geometry-independent necessary/sufficient diagonal test for uniform joint inverse hardening without any shear lift. None imposes a particular global mode or changes the reference boundary conditions. Existence and homogeneity of actual blow-ups, exclusion/occurrence in the reference, matching global upper coefficient, elementary C_infty evaluation, anisotropic/coupled singularity classification, count-uniform constants, actual Green/reaction benchmarks and independent review remain open. No modification of the journal theorem scope. The small exact symbolic determinant, seam, jump, scaling and reaction identities in the accompanying verification script were executed; no full suite, FE or physical validation.


## 145. Exact force-coordinate stability theorem for a general contact cone (G439; stage 834)

Use G385's positive reference metric E0=B+R0 (B bounded nonnegative with gap off its finite-dimensional kernel; R0 finite-rank positive correction controlling that kernel), in the full mechanically compatible space V. Write all Riesz operators, norms, adjoints and projections in E0. Thus B=I-R in these coordinates, R>=0 finite rank, G>=0 compact, D_s=R+sG for prescribed s>=0. H is any weakly closed convex homogeneous contact cone. C=(C_n,C_t) is the finite stack of bounded point-normal or footprint-averaged normal observations and averaged linear shear observations with actual eccentricities and base directional square-root weights. Arbitrary wall orientation, coupled elasticity, redundant ports, and relative rigid fields are allowed. The reference correction is exactly subtracted, not an installed spring. Both reference longitudinal edges remain free; connectors remain strictly interior. Use consistently nondimensionalized energy, load, port and stiffness units and the no-common-half convention.

For fixed finite positive stiffness matrix K on the Euclidean stacked port space, define A_K=I+C*KC and b=D_s^(1/2)z. In particular K=diag(k_n I_n,k_t I_t), with one or both blocks omitted if absent. For a virtual force coordinate f put
$$
\rho_b(f)=\|\Pi_H(b-C^*f)\|_{E_0}.
$$
Pi_H is the orthogonal projection in E0, not a local contact-point truncation. The exact support identity is
$$
\boxed{\mathcal R_H(A_K,D_s)=
\max_{\|z\|\le1}\min_f
\{\rho_{D_s^{1/2}z}(f)^2+f^TK^{-1}f\}.}\tag{G439a}
$$
This is valid at arbitrary target, including poles and equality. Stability is equivalent to the right side <=1. For a general positive semidefinite K, restrict f to ran K and replace K^-1 by K^dagger (or diagonalize and drop zero eigenchannels). No full-row-rank assumption on C is needed. Individual hard channels can first be imposed as linear equalities by restricting V and H, compressing B,G,R and using the inherited positive metric.

Proof. For fixed b the squared support of the A_K-unit cone ball equals
$$
j_K(b)=\sup_{u\in H}\{2\langle b,u\rangle-\|u\|^2-\|K^{1/2}Cu\|^2\}.
$$
The equality follows by optimizing the nonnegative scaling of each cone direction. This strongly concave quadratic has a unique maximizer u_b by coercivity and closed convexity. Put f_b=KCu_b. The first variation is exactly the E0 projection inequality for u_b=Pi_H(b-C*f_b), and orthogonality of its polar remainder to u_b follows by testing zero and 2u_b. For any f, complete the square in the spring term:
$$
-\|K^{1/2}Cu\|^2\le-2\langle f,Cu\rangle+f^TK^{-1}f .
$$
Taking the supremum over u gives j_K(b)<=rho_b(f)^2+f^TK^-1 f, with equality at f_b by the projection inequality. Thus the inner minimum is exact; it is attained and unique for K>0. The virtual field u_b and virtual force f_b solve a convex driven problem, not necessarily the actual normalized buckling eigenfield. They should not be identified with the G425 critical reactions without the appropriate outer maximizing and normalization steps. The outer maximum follows by taking the supremum over b in the compact set D_s^(1/2) of the closed unit ball and interchanging the two suprema, as in G385. Continuity of the support norm follows from A_K>=I. Equivalently a feasible target is characterized by the existence, FOR EACH b, of a force f with rho_b(f)^2+f^TK^-1 f<=1. A single f shared by all b is generally not sufficient and is not required.

For all channels hard, set X=ker C and let K=k I, k->infinity. For each b, the maximizing u_b(k) remains bounded and Cu_b(k)->0 from the nonnegative value and the penalty. A weak cluster limit belongs to H intersect X, giving convergence of j_k(b) to the same quadratic support problem on H intersect X; the reverse bound is from hard trials. On the force side the decreasing positive penalties give convergence to inf_f rho_b(f)^2, by testing each fixed f. Consequently
$$
\boxed{\inf_f\rho_b(f)^2=\|\Pi_{H\cap X}b\|^2.}\tag{G439b}
$$
The infimum need not be attained at hard stiffness. This is precisely where unbounded pressure/force certificates can occur. These formulas are exact projections and finite-force reductions of the complete fields. Evaluation of the full contact projection and the outer spectral maximum remains a variational task in general; no elementary solution of arbitrary contact or optimal layout is claimed.

## 146. A static approximate force certificate and necessary/sufficient saturation orders (G440; stage 835)

Continue G439, with fixed finite C and G independent of design. Require B[u]+||Cu||²>=c||u||² on H, c>0 in E0, and a finite positive hard load d=inf_{H intersect X,G=1}B. These are G401's existence hypotheses. The zero ceiling case is trivial (all installed loads are zero), and the infinite ceiling does not have a finite-deficit rate. Let lambda(k) denote the installed load with common multiplier k>=1, Delta(k)=d-lambda(k), and define the target index excess eta(k)=R_H(I+k C*C,D_d)-1>=0. The hard normalized minimizer exists by G401. Then
$$
\boxed{
\frac{\Delta(k)}{d(1+\|R\|/c)}
\le\eta(k)\le\|G\|\Delta(k).}\tag{G440a}
$$
Indeed on every feasible field D_d[u]-A_k[u]<=Delta G[u] (including G[u]=0 by nonnegative elastic/spring energy) and A_k>=I. For the other direction test an actual minimizing G-normalized field, whose A_k-work is lambda(k)+R[u]<=d+||R||d/c by coercivity. The same proof works with independent positive channel multipliers >=1. This compares the index to the physical stress deficit without claiming equality of their sharp coefficients.

Put B_d={D_d^(1/2)z:||z||<=1}, a compact set, and for epsilon>=0 define M(epsilon) as the least radius M>=0 such that
$$
\forall b\in B_d\quad\exists f,\quad
\|f\|\le M,\qquad \rho_b(f)\le1+\epsilon.
$$
Use infinity for an impossible finite radius. Unlike G437 this test contains no actual soft critical minimizer, no contact pressure decomposition and no assumed local exponent. It uses only the known hard target and the static cone/observation maps. The following exact closed ratio holds:
$$
\boxed{M(\epsilon)=
\sup_{\substack{u\in H,\ \|u\|=1\\\|Cu\|>0}}
\frac{(\sqrt{D_d[u]}-1-\epsilon)_+}{\|Cu\|}.}\tag{G440b}
$$
Empty sup is zero. Invisible directions satisfy D_d[u]<=||u||² because the hard target is stable, including G[u]=0. Proof: rho_b(f)<=1+epsilon iff b-C*f lies in the sum of the reference closed ball of radius 1+epsilon and the polar cone -H*. This is Moreau's orthogonal projection decomposition; the reverse follows by pairing with unit cone fields. The sum of that ball, C* of the Euclidean closed M-ball, and -H* is weakly closed and convex: the two bounded terms are weakly compact, the cone is weakly closed. Separation says it contains B_d iff for every u in H,
$$
\|D_d^{1/2}u\|\le(1+\epsilon)\|u\|+M\|Cu\|.
$$
Outside H the support of -H* is infinite. This gives G440b including endpoint equality and redundant ports. In particular M(epsilon)<infinity for epsilon>0: otherwise there are unit cone fields with Cu->0 and sqrt(D_d[u])>1+epsilon; weak compactness, compact D_d and hard stability give a contradiction. No assertion M(0)<infinity follows merely from that compactness.

G439 implies for every epsilon with finite M(epsilon)
$$
\boxed{\eta(k)\le(1+\epsilon)^2-1+M(\epsilon)^2/k.}\tag{G440c}
$$
For each forcing the exact individual tradeoff is m_b(t)=min{||f||:rho_b(f)<=t} (infinity if empty). Then
$$
\mathcal R_H(A_k,D_d)=
\max_{b\in B_d}\inf_{t\ge0}\{t^2+m_b(t)^2/k\}.
\tag{G440d}
$$
For finite k the original force minimum is attained; substituting its t=rho_b(f) proves equality with the infimum. Taking the worst M first as in G440c is an upper bound, not a justified exchange of min and max.

For 0<alpha<=1 set beta=2alpha/(1+alpha). The following are equivalent:
$$
\boxed{\begin{aligned}
&d-\lambda(k)=O(k^{-\alpha}),\\
&(\sqrt{D_d[u]}-1)_+\le L\|Cu\|^\beta
\quad(u\in H,\ \|u\|=1),\\
&M(\epsilon)=O(\epsilon^{-(1-\alpha)/(2\alpha)})
\quad(\epsilon\downarrow0).
\end{aligned}}\tag{G440e}
$$
For alpha=1 the third condition is equivalently M(0)<infinity. Proof of necessity of the middle condition: write r=||Cu|| on the unit cone sphere. For every k>=1,
$$
D_d[u]-1\le k r²+A_*\|G\|k^{-\alpha}
$$
for a positive rate bound A_*. For small r>0 optimize at k=(alpha A_*||G||/r²)^(1/(1+alpha)); the resulting upper bound is
$$
(1+\alpha)\alpha^{-\alpha/(1+\alpha)}
(A_*\|G\|)^{1/(1+\alpha)} r^{2\alpha/(1+\alpha)}.
$$
For r=0 take k->infinity. Large r are covered by bounded D_d. Since sqrt(t)-1<=(t-1)/2 for t>=1 this gives the middle condition. Conversely D_d[u]-1<= (sqrt(||D_d||)+1)L r^beta whenever the left side is positive. Maximize the resulting upper bound minus k r² explicitly in r>=0; for 0<beta<2 the maximum of a r^beta-k r² is a(1-beta/2)(a beta/(2k))^(beta/(2-beta)). The index quotient denominator is >=1 and hard fields give eta>=0. G440a transfers the order, with beta/(2-beta)=alpha.

For beta<1, G440b and the middle condition give M(epsilon)<=beta L^(1/beta)(1-beta)^((1-beta)/beta) epsilon^(-(1-beta)/beta) by maximizing (L r^beta-epsilon)_+/r. If beta=1, M(0)<=L. Conversely G440c with epsilon proportional to k^-1/(1+2p), p=(1-alpha)/(2alpha)>0, proves eta=O(k^-alpha). For p=0 bounded M(epsilon) as epsilon->0 gives M(0)<infinity directly from G440b and then the same inverse rate. Thus the geometry-independent exact exponent relation for the static force radius is
$$
\boxed{p=\frac{1-\alpha}{2\alpha},\qquad \alpha=\frac1{1+2p}.}\tag{G440f}
$$
This is an order equivalence, not a claim that either asymptotic power or its sharp coefficient must exist. It covers arbitrarily slow rates consistent with G406 and gives a static alternative to G425/G437's actual-reaction tests. For example an observed/proved force-certificate growth M(epsilon) of exact order epsilon^-1/2 corresponds to the upper spectral rate k^-1/2 and rules out any larger upper exponent (but need not imply a sharp equivalent). The force radius is a worst-forcing virtual certificate and its exponent p is not the critical reaction exponent of G425.

## 147. Separate channel exponents and uniform structural families (G441; stage 836)

Keep G440's assumptions with any fixed finite number m of groups of linear port channels C_j (including normal and two simple shear groups); C is their stack. Give each group its own multiplier k_j>=1, set r_j=||C_j u|| on the reference unit cone sphere, and choose arbitrary 0<alpha_j<=1. Put beta_j=2alpha_j/(1+alpha_j). The hard ceiling d uses ALL these groups simultaneously. Then
$$
\boxed{\begin{aligned}
&d-\lambda(k_1,\ldots,k_m)=
O\left(\sum_{j=1}^m k_j^{-\alpha_j}\right)
\quad\text{uniformly in all }k_j\ge1\\
&\Longleftrightarrow\
(\sqrt{D_d[u]}-1)_+\le
\sum_{j=1}^m L_j r_j^{\beta_j}
\quad(u\in H,\ \|u\|=1).
\end{aligned}}\tag{G441a}
$$
For necessity the target inequality gives D_d[u]-1<=sum_j(k_j r_j²+A_j||G||k_j^-alpha_j). Optimize each k_j independently by the G440e formula. At zero r_j take its k_j to infinity. If any r_j exceeds its small-r cutoff, boundedness of D_d directly bounds the left side by a constant times that term. This gives the static bound with finite constants L_j. For sufficiency multiply the static bound by sqrt(||D_d||)+1 and independently maximize each a_j r_j^beta_j-k_j r_j². The index excess is bounded by the sum of those maxima since A_K[u]>=1 on the unit sphere; G440a transfers it to the load. This is uniform in arbitrary relative speeds and requires neither shear elimination nor independent observation ranges, nor a local contact model. It is not a sum of leading coefficients.

There is an exact static force-box version valid for any epsilon>=0 and nonnegative numbers M_j:
$$
\boxed{\begin{aligned}
&\forall b\in B_d\quad\exists(f_1,\ldots,f_m),\
\|f_j\|\le M_j,\
\left\|\Pi_H\left(b-\sum_j C_j^* f_j\right)\right\|\le1+\epsilon\\
&\Longleftrightarrow\
\sqrt{D_d[u]}\le 1+\epsilon+\sum_j M_j r_j
\quad(u\in H,\ \|u\|=1).
\end{aligned}}\tag{G441b}
$$
Apply the same closed convex sum separation as in G440b, with the independent force balls; their support functions add. In particular eta<=2epsilon+epsilon²+sum_j M_j²/k_j by G439. For a general positive definite K, the corresponding force ellipsoid f^T K^-1 f<=M² has support M||K^(1/2)Cu||; use this support in the same separation. No inverse of a singular observation Gram matrix is used.

Equivalences G440e and G441a also hold UNIFORMLY over a family of structures or installed layouts (including varying finite count and rank), provided the number of groups m is fixed, the positive-reference normalizations have uniform bounds on ||R|| and ||G||, the finite positive hard ceilings are bounded above, and the cone-coercivity constants c have a common positive lower bound. If d=0 for some members treat their zero deficits separately (the static left side is then zero because D_0=R<=I). Proof: all estimates just used depend only on these bounds, the rate constants or the static constants and exponents; no minimum singular value of C occurs. For necessity the large-r cutoff argument uses the uniform bound on D_d and does not require bounded port rank or an upper bound on ||C||. For sufficiency the uniform transfer uses the upper bound on d(1+||R||/c). This is a count-uniform CRITERION, not proof that the actual physical varying-count family satisfies the required static estimate or uniform coercivity. Moving footprints, vanishing weights, rigid rank changes and design-dependent prestress must be checked, not hidden in the normalization.

## 148. Uniform contact refinement even at infinite connector stiffness for fixed layout (G442; stage 837)

Use G439's positive reference, fixed finite port groups C_j, fixed prescribed G, and any nested weakly closed convex homogeneous outer cones H_l decreasing to H (for example finite dual contact tests as in G387). For any k=(k_1,...,k_m) in the COMPACT extended orthant [0,infinity]^m, define the index I_l(s,k) of G385 on H_l with hard equality C_j u=0 whenever k_j=infinity. Finite k_j contribute their usual nonnegative energy including zero. Define I(s,k) on H analogously. A zero feasible cone has index zero. For any S<infinity,
$$
\boxed{\sup_{\substack{0\le s\le S\\ k\in[0,\infty]^m}}
|I_l(s,k)-I(s,k)|\longrightarrow0.}\tag{G442a}
$$
This strengthens G387's bounded-soft-stiffness uniform convergence for a FIXED observation map. No pressure modulus, strict target stability or finite active contact area is assumed.

Proof of continuity on the compactified parameter set (topology k_j/(1+k_j) in [0,1]). For either any fixed H_l or H, take a converging sequence of (s,k). Normalize maximizers in the corresponding finite-penalty unit ball, with hard equalities for infinite groups. Their E0 norms are <=1; weak subsequences exist. If a limiting multiplier is infinite, its observed coordinate tends to zero (already zero when hard; otherwise bounded by k_j^-1/2). At finite limiting multipliers, weak lower semicontinuity of the reference norm and convergence of finite-dimensional observations give a limiting admissible unit-ball field. Compact D_s and its norm-continuity in s give convergence of the numerator, proving the upper semicontinuity. For the lower semicontinuity test any field feasible for the limiting hard equalities. Its observations in those channels are exactly zero regardless of the nearby multipliers. Every other channel is eventually finite and its work converges. Rescale to the nearby unit ball if needed. Taking the supremum proves continuity, including the zero-cone case.

For fixed parameters, I_l decreases to I by the compact-numerator weak limit argument on nested cones (all hard equalities fixed). Since these continuous functions decrease to a continuous function on a compact domain, Dini's theorem gives uniform convergence; alternatively choose a violating sequence of parameters, take a compact cluster point, and compare with each fixed outer cone before passing l->infinity. This also handles simultaneous contact and stiffness limits in any order for the index, but gives no quantitative mesh rate.

If the compact geometric numerator is truncated by G386, retain all R and use a certified eigenvalue tail delta_m=s lambda_{m+1}(G). The error bound in G386 holds with hard channels and all stiffness multipliers because the denominator is >=||u||². Thus the contact and spectral truncations converge jointly and uniformly in all stiffness multipliers for this fixed layout. A finite contact/finite spectral Gram evaluation may impose every designated hard channel exactly, as in G386b. Uniform ABSOLUTE index convergence does not resolve a deficit tending to zero relatively, nor imply convergence of asymptotic coefficients obtained by hardening at fixed contact resolution.

For the actual normalized loads, assume in addition the G440 coercivity and a finite hard d. Then B+||C.||² is uniformly coercive on H_l for all sufficiently large l. Otherwise take unit fields u_l in nested H_l with B[u_l]+||Cu_l||²->0; a weak cluster point belongs to H with both terms zero, hence is zero. The gap off ker B and finite-dimensional ker B force strong norm convergence to zero, contradiction. For k_j>=1, including infinite, the installed load on each cone is <=d by a hard H trial; normalized minimizing fields are therefore uniformly bounded. Compact G preserves normalization, weak limits respect limiting hard channels, and the finite penalties and B are lower semicontinuous. Hard-feasible fixed trials give the reverse limit when the multipliers vary. Consequently the load functions are continuous on [1,infinity]^m for all sufficiently large l and H, increase pointwise to the true load by nested-cone compactness, and converge uniformly there by the same compactness argument:
$$
\boxed{\sup_{k\in[1,\infty]^m}
|\lambda_{H_l}(k)-\lambda_H(k)|\longrightarrow0.}\tag{G442b}
$$
This is again absolute load error only. The fixed layout and prescribed G are essential to this proof.

## 149. Exact counterexample to uniform refinement over moving hard layouts (G443; stage 838)

The fixed observation map in G442 cannot simply be replaced by a compact norm-continuous dictionary of changing ports and unbounded stiffness. Consider the following exact finite-dimensional counterexample (not a physical plate). Use V=R³, B=I, G=diag(1,0,1/2), R=0, H_l={x>=0, |y|<=x/l, z arbitrary}, H={x>=0,y=0,z arbitrary}. These closed convex homogeneous cones decrease to H. Let the one scalar linear observation depend continuously on q in [0,1] by C_q(x,y,z)=y-qx. The true hard cone for q>0 has x=y=0, hence hard load d=2; for q=0 it has first load 1. For s=1 and finite k, on H
$$
\mathcal R_H(I+k C_q^* C_q,G)
=\max\{(1+kq²)^{-1},1/2\}.
$$
Choose q_l=1/(2l), k_l=4l² (all finite). Then the exact index is 1/2. The outer cone contains (1,q_l,0), with C_q_l=0, so its index is at least 1/(1+q_l²). Therefore
$$
\boxed{\liminf_{l\to\infty}
[\mathcal R_{H_l}(I+k_l C_{q_l}^* C_{q_l},G)-
\mathcal R_H(I+k_l C_{q_l}^* C_{q_l},G)]\ge1/2.}\tag{G443}
$$
Even uniform positive B and a compact continuous family of ports do not suffice. The load version likewise fails: the true load is 2 on that sequence and the outer trial has quotient 1+q_l². This example does not invalidate G442 for any single fixed q. Uniform design/count convergence at hard stiffness needs additional uniform geometry/compatibility or a separate construction. G441's uniform static rate criterion applies when its hypotheses and static bound hold, but does not automatically supply such contact approximation control.

## 150. Status after G443 (stage 838)

G439 gives an exact force-coordinate projection criterion for full cone stability at all targets, including poles and arbitrary independent linear normal/shear stiffnesses, and a hard-limit force infimum that need not attain. G440 replaces soft critical-mode reaction estimates by an equivalent static approximate force-certificate criterion, with explicit order conversion. G441 characterizes different channel exponents uniformly in their relative speeds and supplies a structure/count-uniform criterion under stated uniform energy and static bounds. G442 proves uniform absolute contact/spectral refinement over the complete stiffness orthant, including hard channels, for a fixed layout. G443 proves why this uniformity cannot be inferred for moving layouts. These results do not depend on a homogeneous contact-tip assumption, nor solve the actual static modulus, global optimal layout, sharp mixed coefficient or physical count-uniform bounds. G434–G436 remain conditional local-to-global results. No universal elementary closed form for arbitrary contact is claimed. The small exact algebra checks in the accompanying script were executed; no full regression, FE, independent continuum audit, or reference/folded benchmark evaluation. The journal scope is unchanged.


## 151. Exact optimized joint-budget dual for a common screw distribution (G444; stage 839)

Return to G1/G439 in the full compatible Hilbert space V, using a fixed positive reference norm E0. B is bounded nonnegative with a gap off its finite-dimensional kernel, G compact nonnegative and prescribed, H a weakly closed convex homogeneous contact cone. P is a nonempty compact metric permitted port dictionary. For j=1,...,m, C_{j,p}:V->R^{r_j} are bounded norm-continuous finite observations, with fixed finite m. They include the legitimate normal point or footprint gap and simple linear averaged tangential slips, with actual eccentricities and any fixed base square-root channel weights. Pad zero channels where necessary. Reference longitudinal edges remain free and actual sites strictly interior. Use consistently scaled stiffness/energy/length units and no common half in the forms. No prescribed mode, active contact set, row pattern, or membrane elimination is used.

For a probability measure nu on P put S_{j,nu}[u]=int |C_{j,p}u|² dnu(p). The main design model has COMMON site weights: total nonnegative group budgets K=(K_j) buy the energy B+sum K_j S_{j,nu}. Thus at each site its group strengths are in the prescribed total-budget ratios. Define
$$
\Lambda_N(K)=\sup_{\nu:\#\operatorname{supp}\nu\le N}\inf_{u\in H,G[u]=1}
(B[u]+\sum_j K_j S_{j,\nu}[u]),
$$
and Lambda_infty without the count constraint. This models total group budgets, NOT a per-screw multiplier held fixed when count changes. Because springs are nonnegative, spending all of a common budget vector is admissible and never reduces the load. Independent group measures are a separate optional design class; they can share a union of sites, but their weights need not be proportional. Assume a finite simultaneous dictionary ceiling d and observability H intersect ker B intersect X={0}, where X=intersection_{p,j} ker C_{j,p}, after legitimate common gauges only. Then
$$
d=\min_{u\in H\cap X,G[u]=1}B[u].
$$
Coercivity on H intersect X follows by the finite-kernel gap and weak compactness, so the minimum exists. Nonnegative loads are bounded above by d. If d=0 every load is zero; below consider d>0.

For finite lists U=(u_i) in H, let b_U=sum B[u_i], g_U=sum G[u_i], h_{j,U}(p)=sum_i|C_{j,p}u_i|². The exact optimized dual is
$$
\boxed{\Lambda_\infty(K)=\inf_{U:g_U=1}
\{b_U+\max_{p\in P}\sum_j K_j h_{j,U}(p)\}.}\tag{G444a}
$$
The dual infimum need not attain at a finite list. The primal optimum exists: probabilities on compact P are weakly compact, and the infimum over fields is upper semicontinuous in nu. This also applies to the count-constrained set of probabilities, which is compact by parametrizing at most N sites with zero weights and coincidences permitted.

Proof: sum the stability inequalities on each list to obtain the upper bound. If a target s is not achievable, the closed field-test constraints on the compact probability space have empty intersection. Some finite collection has empty intersection. The compact convex set of its achievable spring-work vectors is disjoint from the translated positive orthant of required works. Strict separation gives nonnegative weights on tests, absorbed by multiplying each field by the square root of its weight. The resulting list has b_U+max_p sum_j K_j h_{j,U}(p)<s g_U because the supremum of a continuous linear integral over probabilities is its maximum over P. Since b_U and the spring terms are nonnegative, g_U>0 for s>0; normalize the list by g_U^(-1/2). Let s decrease to the actual optimized load. This proves equality without a minimax exchange over nonconvex individual eigenfields. The case s<=0 is automatic by B>=0.

If instead group measures nu_j are independently optimized over probabilities, exactly the same proof gives
$$
\boxed{\Lambda_{\rm ind}(K)=\inf_{U:g_U=1}
\{b_U+\sum_j K_j\max_P h_{j,U}\}.}\tag{G444b}
$$
The common distribution is retained in G444a; replacing its max of sum by sum of maxima is generally wrong. For example B=I on R², G=I, P={p1,p2}; only C_{n,p1}(x,y)=x and C_{t,p2}(x,y)=y are nonzero. Independent budgets K,L>0 give load 1+min(K,L), while common weights (a,1-a) give 1+min(Ka,L(1-a)), with optimum a=L/(K+L) and load 1+KL/(K+L). This example illustrates the budget distinction only (its dictionary hard ceiling is infinite, so it is not used in the subsequent finite-ceiling theorem).

Existence of a fixed finite anchor probability nu_0 and positive a_j with B+sum a_j S_{j,nu_0}>=c||.||² on H follows from the kernel assumption: choose finitely many observations whose kernels have intersection X on ker B (finite dimension), include their sites in one probability with positive weights, and use the finite-kernel gap contradiction. Equivalently a full-support probability gives coercivity. Fix such an anchor with N_0 sites. A full-support probability nu_* exists by assigning positive summable masses to a countable dense subset of compact metric P. B+sum S_{j,nu_*} is coercive on H by the same argument. As min_j K_j->infinity, normalized minimizers for this fixed nu_* are bounded, each S_{j,nu_*} tends to zero, and weak limits satisfy all dictionary observations by continuity in p, compact G and positivity. Thus Lambda_infty(K)->d. No uniformity of arbitrary moving hard layouts is claimed.

## 152. A static mixture modulus and exact optimized separate saturation orders (G445; stage 840)

Continue G444. For r in the nonnegative orthant define the squared-observation mixture modulus
$$
D(r)=\sup\{d-b_U:g_U=1,\ \max_{p\in P}h_{j,U}(p)\le r_j\ (j=1,...,m)\}.
$$
Include arbitrary finite list lengths. This is a joint function of the budgets' dual observation variables, not a local hard-field reaction norm. A dictionary-hard normalized trial gives D>=0, D(0)=0; also D<=d. It is nondecreasing coordinatewise and concave: concatenate lists scaled by square roots of a convex combination, and use max of sum <= sum of maxima. Supremum attainment is not required.

Put Delta_ind=d-Lambda_ind and Delta_infty=d-Lambda_infty. Then
$$
\boxed{\begin{aligned}
\Delta_{\rm ind}(K)&=\sup_{r\ge0}\{D(r)-\sum_j K_j r_j\},\\
\Delta_{\rm ind}(K)&\le\Delta_\infty(K)
\le\Delta_{\rm ind}(K/m).
\end{aligned}}\tag{G445a}
$$
The first equality follows from the actual maxima of a list for one direction and nearly maximizing lists under the caps r_j for the other. The inequalities follow for every list from (1/m)sum_j K_j max h_j <= max_p sum_j K_j h_j(p) <= sum_j K_j max h_j, because h_j>=0. Here K/m scales every group by 1/m, not the number of sites. In particular D(r)->0 as max r_j->0 by testing the first formula at arbitrarily large common K and using G444 convergence. The inequalities are not equality in general; G444's common-weight formula is the exact one.

For prescribed exponents alpha_j>0 put b_j=alpha_j/(1+alpha_j), which lie in (0,1). The following two conditions are equivalent:
$$
\boxed{\begin{aligned}
&d-\Lambda_\infty(K)=O(\sum_j K_j^{-\alpha_j})
\quad\text{uniformly for }K_j\ge1,\\
&D(r)\le\sum_j L_j r_j^{b_j}\quad(r_j\ge0)
\quad\text{for finite constants }L_j.
\end{aligned}}\tag{G445b}
$$
The same equivalence holds for the independent design optimum. Proof of necessity: from G445a, D(r)<=Delta_infty(K)+sum K_j r_j. Independently minimize each A_j K_j^-alpha_j+K_j r_j over K_j>=1, using K_j=(alpha_j A_j/r_j)^(1/(1+alpha_j)) for small r_j>0. The coefficient is (1+alpha_j)alpha_j^(-alpha_j/(1+alpha_j)) A_j^(1/(1+alpha_j)); at r_j=0 send K_j to infinity. If any r_j exceeds its fixed positive cutoff, D<=d is already controlled by that power. For sufficiency, use G445a and maximize each L_j r_j^b_j-(K_j/m)r_j explicitly; the maximum is
$$
L_j(1-b_j)(m L_j b_j/K_j)^{b_j/(1-b_j)}
$$
(with zero for L_j=0). This gives the asserted separate rates for all relative budget speeds; the proof for independent design omits m. No restriction alpha<=1 is needed for this scalar equivalence. No existence of a power, sharp coefficient, or additivity of leading coefficients is presumed. Importantly, the static bound is on mixtures under a COMMON maximum over p within each group; separately maximizing each field's observation does not yield this theorem. This is a design-level counterpart of the fixed-layout G441.

## 153. Mass-preserving transport with an exact quadratic error (G446; stage 841)

For a cover of P by m_h sets with representative points at distance <=h from every assigned point, choose a Borel partition and map T_h to those representatives. For any probability nu let nu_h=(T_h)_#nu, with exactly the cell masses at the chosen sites. This single map preserves common screw weights for ALL channel groups. Put
$$
\omega_j(h)=\sup_{\operatorname{dist}(p,q)\le h}\|C_{j,p}-C_{j,q}\|_{V\to R^{r_j}}.
$$
These moduli tend to zero. In the fixed reference metric, Minkowski's inequality in L²(nu) gives
$$
\left|\sqrt{S_{j,\nu}[u]}-\sqrt{S_{j,\nu_h}[u]}\right|
\le\omega_j(h)\|u\|.
\tag{G446a}
$$
This is sharper in stiffness dependence than directly subtracting quadratic observation forms. For positive t_j<q_j, complete a scalar square (x,y>=0):
$$
q_j x²+\frac{t_j q_j}{q_j-t_j}y²-t_j(x+y)²
=\frac{((q_j-t_j)x-t_j y)^2}{q_j-t_j}.
$$
Substitute x=sqrt(S_{j,nu_h}), y=omega_j(h)||u|| and use G446a:
$$
\boxed{t_j S_{j,\nu}[u]\le q_j S_{j,\nu_h}[u]
+\frac{t_j q_j}{q_j-t_j}\omega_j(h)^2\|u\|².}\tag{G446b}
$$
Zero t_j gives zero error; zero omega allows equality q_j=t_j. The coefficient is sharp for this scalar information alone. All bounds hold uniformly in nu, contact, and number of occupied sites, without a lower singular value of the port Gram matrix.

For G385's positive-reference index let e=sum_j t_j q_j/(q_j-t_j) omega_j². Since A_{q,nu_h}>=I, (G446b) gives A_{t,nu}<=A_{q,nu_h}+e I<=(1+e)A_{q,nu_h}. Hence at EVERY target s>=0,
$$
\boxed{\mathcal R_H(A_{q,\nu_h},D_s)
\le(1+e)\mathcal R_H(A_{t,\nu},D_s).}\tag{G446c}
$$
No hard inverse or spectral gap of the installed observation stack is used. Interchanging nu and nu_h gives the reverse comparison with interchanged softened/installed budgets by G446a. This is a constructive comparison, not the false uniform moving-hard-layout assertion G443; a softened comparison budget is essential.

## 154. Joint optimized count/stiffness recovery with an explicit finite-budget bound (G447; stage 842)

Use the fixed finite anchor nu_0,a_j,c,N_0 from G444. Take K_j>0 and reserve a common fraction theta in (0,1) with theta K_j>=a_j for all j. Set q_j=(1-theta)K_j, choose 0<t_j<q_j, and let nu be a relaxed optimizer at t. Form the at-most-(N_0+m_h)-site probability
$$
\nu_{\rm rec}=\theta\nu_0+(1-\theta)\nu_h.
$$
It is an admissible common-weight screw installation, spending exactly K_j in group j. All positions are in P, no boundary installation is added. Define e as in G446b. The installed physical energy E_rec=B+sum K_j S_{j,nu_rec} controls c||u||² on H by the anchor and positivity. By G446b,
$$
B+\sum t_j S_{j,\nu}\le E_{\rm rec}+e\|u\|²
\le(1+e/c)E_{\rm rec}\quad\text{on }H.
$$
Test all normalized fields and take the infimum. For N>=N_0+m_h:
$$
\boxed{\frac{\Lambda_\infty(t)}{1+e/c}
\le\Lambda_N(K)\le\Lambda_\infty(K)\le d.}\tag{G447a}
$$
This holds at finite budgets even with multiple modes and continuum unilateral contact. The relaxed optimizer could be replaced by a nearly optimal distribution; no optimizer structure is assumed. The anchor supplies uniform control of relative rigid modes without deleting them. In the independent-group variant use a common grid for all transported measures and their separate masses, and the same anchor in every group; the argument remains valid. Do not mix the independent optimum with the common-weight recovery class.

For K_j>=2a_j use theta=1/2, q_j=K_j/2 and t_j<=K_j/4, so e<=2sum t_j omega_j². Writing Delta_N=d-Lambda_N yields
$$
\boxed{0\le\Delta_N(K)\le\Delta_\infty(t)
+\frac{2d}{c}\sum_j t_j\omega_j(h)^2.}\tag{G447b}
$$
Indeed d-Lambda_infty(t)/(1+e/c) <= Delta_infty(t)+de/c. The first term is the exact relaxed finite-budget loss; the second is a constructive count loss. All limits and optimization are over full fields. This is an upper bound, not a decomposition into sharp asymptotic contributions.

In particular, let N->infinity and min K_j->infinity with arbitrary relative speeds. Take h=h_N->0 sufficiently slowly that m_h<=N-N_0, and choose t_j=min(K_j/4,1/omega_j(h)) with the second entry infinite if omega_j=0. For sufficiently large parameters t_j>=1; t_j->infinity and t_j omega_j²<=omega_j->0. G444 and G447b give the full joint optimized ceiling limit
$$
\boxed{\lim_{N\to\infty,\ \min_j K_j\to\infty}\Lambda_N(K)=d.}\tag{G447c}
$$
This is a quantitative recovery route through G447b, not a uniform convergence statement for every moving layout. It uses no continuity of finite-layout hard ceilings, and no exchange of a hard limit with a count-constrained maximum. It does not assert attainment of d at finite count or finite budget.

If a static mixture estimate of G445 proves Delta_infty(t)<=sum A_j t_j^-alpha_j with A_j>0, alpha_j>0 for t_j>=1, define W_j=2d omega_j(h)²/c. For sufficiently small h and sufficiently large budgets select the explicit comparison stiffness
$$
t_j=\min\{K_j/4,(\alpha_j A_j/W_j)^{1/(1+\alpha_j)}\},
$$
using infinity for W_j=0. The latter unconstrained minimizer follows by differentiating A_j t^-alpha_j+W_j t, a strictly convex function for t>0. On t_j<=that minimizer the error satisfies W_j t_j<=alpha_j A_j t_j^-alpha_j. Consequently
$$
\boxed{\Delta_N(K)\le
\sum_j(1+\alpha_j)A_j
\left[(4/K_j)^{\alpha_j}+
(W_j/(\alpha_j A_j))^{\alpha_j/(1+\alpha_j)}\right].}\tag{G447d}
$$
This uses max(x,y)<=x+y after evaluating t_j^-alpha_j; a slightly tighter bound replaces the plus inside brackets by max. All constants are explicit once the static mixture bound and anchor are known. No sharp general power of N or physical alpha_j is inferred from G447 alone. The bound is valid for unequal total normal/shear budgets, and specializes to fixed positive ratios without changing the linear shear law.

## 155. Closed physical transport moduli and dimension-dependent count bound (G448; stage 843)

This application evaluates the observation modulus in G446, not the still unknown physical mixture modulus of G445. Consider a finite collection of plate components with bounded H² extensions of transverse fields and H¹ extensions of membrane fields into R² in their material charts (e.g. rectangles or regular extension domains); fixed positive interior clearance; fixed translated finite L² footprints within each chart; and a fixed positive reference norm controlling these Sobolev norms. Compare positions in the same chart/port family, with fixed connector frame, base weights and eccentricities there. A finite union of compact such families is covered separately. Arbitrary norm-continuous other port geometries still satisfy G446-G447 with their actual moduli. No contact topology or global mode is assumed.

For w in H²(R²) use the unitary two-dimensional Fourier normalization w(x)=(2pi)^-1 int exp(i x.xi) hat w(xi) dxi, and norm squared int (1+|xi|²)²|hat w|². For 0<h<=1 and |x-y|<=h, Cauchy-Schwarz, |exp(i xi.(x-y))-1|<=min(2,h|xi|), and polar integration give
$$
\begin{aligned}
|w(x)-w(y)|²
&\le \frac{\|w\|_{H²}²}{2\pi}
\left[h²\int_0^{1/h}\frac{r³}{(1+r²)^2}dr+
4\int_{1/h}^\infty\frac{r}{(1+r²)^2}dr\right]\\
&=\frac{\|w\|_{H²}²}{2\pi}
\left[\frac{h²}{2}\left(\log(1+h^{-2})+
\frac1{1+h^{-2}}-1\right)+\frac2{1+h^{-2}}\right]\\
&\le\frac{\|w\|_{H²}² h²}{2\pi}
\left[\frac12\log(1+h^{-2})+2\right].
\end{aligned}\tag{G448a}
$$
A fixed nondimensional length unit is understood in h and the logarithm. This avoids an arbitrary Hölder exponent strictly below one, without asserting a point slope bound. The normal gap is a linear combination of legitimate point transverse observations on the adjoining plates in parallel gap charts. By extension and the triangle inequality, a bound with the actual extension, coordinate and base-weight constants follows:
$$
\omega_n(h)^2\le L_n^2 h²(1+\log(1/h)).
$$
Normal observations mixing a point H¹ membrane field are not covered and are not admissible without regularization; averaged normals can use the next estimate.

For a fixed L² averaging kernel phi with unit integral, any H¹ scalar/vector field v satisfies
$$
|\mathcal A_{p+h}v-\mathcal A_p v|
\le\|\phi\|_2\|v(\cdot+h)-v\|_2
\le\|\phi\|_2 |h|\|\nabla v\|_2 .
$$
The last inequality follows by integration of the directional derivative along segments for smooth fields and density in H¹ (extensions allow all translates). Apply to membrane fields and to gradients of H² transverse fields. Thus the actual bounded averaged slip including signed fixed eccentricities has
$$
\boxed{\omega_t(h)\le L_t h,\qquad
\omega_n(h)\le L_n h\sqrt{1+\log(1/h)}.}\tag{G448b}
$$
This comparison is on the full elastic space and independent of contact. The constants include extension and norm-equivalence factors, footprint L² norm, eccentricity, chart geometry and fixed weights; they are not evaluated for arbitrary folded panels. If footprint sizes shrink or weights/frames vary, the actual modulus and constants must be reassessed.

Suppose a compact permitted set has covers with m_h<=C_P h^{-d_P}, d_P>0 (e.g. fixed finite smooth rows with d_P=1, or regular planar allowed regions with d_P=2). Choose h proportional to (N-N_0)^(-1/d_P), with covering constant large enough and N sufficiently large. Whenever the actual static mixture estimate in G445 supplies normal/shear exponents alpha_n,alpha_t, G447d and G448b give the conditional explicit count-budget upper law, writing n=N-N_0:
$$
\boxed{\begin{aligned}
d-\Lambda_N(K_n,K_t)=O\big(&K_n^{-\alpha_n}+K_t^{-\alpha_t}\\
&+ n^{-2\alpha_n/[d_P(1+\alpha_n)]}
(1+\log n)^{\alpha_n/(1+\alpha_n)}\\
&+ n^{-2\alpha_t/[d_P(1+\alpha_t)]}\big).
\end{aligned}}\tag{G448c}
$$
It holds for the chosen recovery (hence the optimized value) at arbitrary relative count/budget speeds. It is conservative and not the sharp row N^-3 or area N^-2 stiffness-price law at a fixed target in the journal model. Here the quantity is a load deficit to the simultaneous dictionary-hard ceiling. Neither a power for the actual physical mixture modulus, a matching lower count bound, nor a sharp common crossover coefficient is proved. The general theorems G444-G447 require only bounded norm-continuous port families, not the specific application charts used to evaluate G448.

## 156. Status after G448 (stage 843)

G444 gives the exact common-weight optimized budget dual (with the independent-group comparison distinguished), G445 gives a static mixture criterion for arbitrary separate optimized saturation orders, G446 proves a uniform mass-preserving quadratic transport estimate, G447 gives constructive two-sided optimized count/budget brackets and a joint ceiling recovery with explicit softened comparison strengths, and G448 evaluates the physical normal-point and simple averaged-shear transport moduli and conditional count powers. This bypasses the moving-layout obstruction G443 by constructing one admissible recovery rather than asserting uniformity of every moving hard layout. No local blow-up shape, prescribed active set, or fixed mode is needed for the general results. Actual static mixture bounds for physical structures, sharp joint rate and coefficient, global finite-count optimal coordinates, anisotropic contact-tip classification, design-dependent prestress, G179-G224 recovery, reference/folded benchmark values and independent continuum audit remain open. The journal scope is unchanged. The accompanying exact small symbolic checks were executed; no full regression, FE or experiment was performed.


## 157. Exact physical observation increments and their sharp orders (G449; stage 844)

Keep G448's full plate domains and legitimate linear screw observations, with fixed finite averaging footprints for shear and point transverse opening for normal channels. The following exact constants first concern the standard whole-plane Sobolev reference norms; they are NOT automatically the elastic Green compliance of a finite supported panel. Use a fixed nondimensional length unit, unitary two-dimensional Fourier transform with inverse factor (2pi)^-1, and H^s norm squared int (1+|xi|²)^s |hat w|² dxi.

For a scalar normal point observation, the H²-dual Gram is the translation-invariant kernel
$$
K(x)=\frac1{(2\pi)^2}\int_{\mathbb R²}\frac{e^{i x\cdot\xi}}{(1+|\xi|²)^2}d\xi
=\frac1{4\pi}\int_0^\infty e^{-t-|x|²/(4t)}dt.
$$
The second equality follows from (1+r²)^-2=int_0^infty t exp[-t(1+r²)]dt, absolute integrability of the combined Gaussian integral, and the two-dimensional Fourier Gaussian. In particular K(0)=1/(4pi). For h=|x|>0 substitute t=(h/2)e^v in the last integral; its odd sinh contribution vanishes and the even integral is h int_0^infty exp(-h cosh v)cosh v dv=h K_1(h), where K_1 is the modified Bessel function of the second kind. Hence the exact difference norm is
$$
\boxed{\|\delta_x-\delta_y\|_{(H²)^*}²=
\frac{1-h K_1(h)}{2\pi},\quad h=|x-y|.}\tag{G449a}
$$
The logarithmic coefficient can also be proved directly without a special-function expansion. Indeed the integral for 1-h K_1(h) is int_0^infty e^-t(1-exp[-h²/(4t)])dt. On 0<t<h² the integral is O(h²); on h²<t<1 replace 1-exp[-h²/(4t)] by h²/(4t) with error bounded by C h^4/t², whose integral is O(h²); replacing e^-t by one on that interval costs O(h²). On t>1 the integral is O(h²). Thus
$$
\boxed{\|\delta_x-\delta_y\|_{(H²)^*}²
=\frac{h²}{4\pi}\log(1/h)+O(h²).}\tag{G449b}
$$
This both verifies and sharpens the order in G448a. For points in a fixed interior disk of a finite plate whose energy reference norm is equivalent to H² (including any other components), use the exact whole-plane Riesz representer of the difference, divided by its norm, and multiply by a smooth cutoff equal to one on the disk and supported in the interior. Multiplication has bounded H² norm independent of h and preserves the two point values. Place this scalar field on a transverse component with a nonzero normal observation, all other unconstrained fields zero, whenever compactly supported such variations are compatible with the supports/folds. It gives the matching lower order, up to fixed constants, on that ambient space. The upper order follows by extension. This is a sharp local observation NORM order; no sharp transport error of an optimal measure, contact-restricted observation norm, or global buckling rate follows from it alone.

For a fixed nonzero real L² footprint phi, scalar H¹ averaging A_p v=int phi(x-p)v(x)dx (normalized integral one when it is a physical average), Plancherel gives
$$
\|A_{p+h e}-A_p\|_{(H¹)^*}²
=\int_{\mathbb R²}\frac{4\sin²(h\xi\cdot e/2)}{1+|\xi|²}|\hat\phi(\xi)|²d\xi ,
$$
for unit e. By dominated convergence after division by h², using (xi.e)²/(1+|xi|²)<=1,
$$
\boxed{\lim_{h\downarrow0}h^{-2}\|A_{p+h e}-A_p\|_{(H¹)^*}²
=\int\frac{(\xi\cdot e)^2}{1+|\xi|²}|\hat\phi(\xi)|²d\xi>0.}\tag{G449c}
$$
The strict sign holds because a nonzero L² Fourier transform cannot be supported on a line of zero area. The vector shear observation includes independent membrane fields and averaged H² slopes with fixed signed eccentricities; its upper Lipschitz estimate remains G448b, and a nonzero independently admissible membrane channel on an interior footprint gives a lower order h by the same cutoff argument (or a smooth compact test with a nonzero averaged directional derivative). No point slope or point H¹ evaluation is introduced. Varying footprints, frame or coupled kinematic restrictions need their own moduli. These exact whole-plane expressions can be used as reference bounds or consistency checks on the physical Green functions, but do not replace their boundary conditions.

## 158. Deterministic stratified operator cubature and improved fixed-budget count error (G450; stage 845)

Return to G444's general compact norm-continuous finite-port dictionary, arbitrary weakly closed convex homogeneous contact cone, fixed prescribed G, and finite dictionary ceiling d. Use common probability site weights and total group budgets t_j. Define the positive finite-rank operator A_t(p)=sum_j t_j C_{j,p}^* C_{j,p} in the fixed energy reference metric, and its Hilbert-Schmidt modulus delta_t(h)=sup_{dist(p,q)<=h}||A_t(p)-A_t(q)||_HS. All integrals are Bochner integrals in the real Hilbert space of self-adjoint Hilbert-Schmidt operators. If M_j=sup_p||C_{j,p}|| and the output dimension is r_j, then
$$
\delta_t(h)\le \sum_j 2t_j M_j\sqrt{r_j}\,\omega_j(h).
\tag{G450a}
$$
This follows by subtracting C* C and bounding the two products in Hilbert-Schmidt norm; C_p-C_q has rank <=r_j. No pointwise derivative of the normal observation is assumed.

Partition P into at most m_h cells of diameter <=2h as in G446. For an arbitrary probability nu, let w_i be the positive cell masses and let mu_i be its conditional probability on each cell. For an integer n>=1 use n_i=ceil(n w_i) representatives in that cell, each with weight w_i/n_i. The total count is <=n+m_h; repetitions may be grouped. There exists an atomic probability nu_q of that count, preserving every cell's mass, such that
$$
\boxed{
\left\|\int A_t\,d\nu_q-\int A_t\,d\nu\right\|_{\rm op}
\le\left\|\int A_t\,d(\nu_q-\nu)\right\|_{\rm HS}
\le\frac{\delta_t(2h)}{\sqrt{2n}}.}\tag{G450b}
$$
Proof: independent samples from each conditional measure have zero mean centered operator increment; the variance in a Hilbert space is half the mean squared distance between two independent copies. Hence the expected squared norm of the total error is at most sum_i (w_i²/n_i) delta_t(2h)²/2<=delta_t(2h)²/(2n). A deterministic construction is also available: choose the representatives sequentially, with current accumulated centered error E, by minimizing ||E+(w_i/n_i)(A_t(p)-mean_i)||_HS² on the compact support of mu_i. Its conditional expectation equals ||E||_HS²+(w_i/n_i)² variance_i, so the minimizing choice never exceeds this increment. Sum the inequalities. Cell supports may lie in cell closures; assign the representatives to their originating cell for the mass statement (if cells are not closed the selected location can be on a common boundary). All representatives belong to P and remain at the stated diameter from the conditional support. Thus this is a deterministic existence/selection rule using only the actual port Green Gram inner products, not a random numerical approximation. The local minimization over a general compact set is not claimed elementary. For instance the inner products of rank-one or vector port products are computed by traces of products of the cross-port Gram matrices C_{j,p} C_{l,q}^*.

For fixed budgets K and a relaxed optimizer nu whose installed physical form E_nu=B+int A_K dnu is coercive on H with constant c_K>0 (automatic if B itself is coercive there), take t=K in G450b. Put e=delta_K(2h)/sqrt(2n). The recovered form is >=(1-e/c_K)E_nu on H, so
$$
\boxed{0\le\Lambda_\infty(K)-\Lambda_{n+m_h}(K)
\le \Lambda_\infty(K)e/c_K.}\tag{G450c}
$$
Use the trivial upper bound d if the displayed estimate is larger. If no such optimizer coercivity is known, the anchor construction below is the applicable version. For m_h<=C_P h^-d_P, choose n and m_h each of order N/2. Under G448's physical moduli this gives, at fixed budgets and coercive relaxed optimum, an absolute optimal load loss upper bound of order
$$
N^{-1/2-1/d_P}(K_n\sqrt{1+\log N}+K_t)/c_K
$$
times fixed bounded load and observation constants. This is an upper order and not the sharp fixed-target discretization law of the journal.

More generally retain the anchor of G447 with theta K_j>=a_j and t_j<q_j=(1-theta)K_j. Apply G450b to a relaxed optimizer at t; install the common probability theta nu_0+(1-theta)nu_q. Because q_j>=t_j and the anchor controls c||u||², the relaxed physical energy at t is <=(1+e/c) times the recovered energy at K, with e=delta_t(2h)/sqrt(2n). Thus, for N>=N_0+n+m_h,
$$
\boxed{\Lambda_N(K)\ge\frac{\Lambda_\infty(t)}{1+e/c}.}\tag{G450d}
$$
This may be combined by taking the better of this construction and G447's separate transport construction, not by assuming that one layout achieves both independent error estimates. With theta=1/2,t_j<=K_j/4, the former has e<=sum t_j W_j, where W_j=2M_j sqrt(r_j) omega_j(2h)/sqrt(2n). The elementary optimization of G447d now applies with the coefficient d W_j/c. For a two-dimensional allowed set (h of order N^-1/2), the normal count term for a relaxed exponent alpha_n>0 becomes
$$
O(N^{-\alpha_n/(1+\alpha_n)}
(1+\log N)^{\alpha_n/[2(1+\alpha_n)]}),
$$
improving the logarithmic factor in G448c; the shear power is unchanged. For d_P>2 the algebraic count power from this construction is (1/2+1/d_P)alpha_j/(1+alpha_j); for d_P<2 the earlier squared transport may give the better power. The relaxed exponents still have to be proved mechanically. No rank independence of the installed stack or uniform hard-layout continuity is required.

## 159. General dictionary-hard virtual-work lower bound (G451; stage 846)

Use G444 with d finite, positive, and a normalized actual dictionary-hard critical field z in H intersect X, G[z]=1, B[z]=d. Q_d=B-dG in the chosen full reference norm. For any v in H (or any increment with z+s v in H for every sufficiently small s>=0), let q=(-Q_d(z,v))_+. Suppose q>0 and let A>0 bound Q_d[v]+S[v] from above for a proposed installed energy S. With v in H the entire ray is feasible by convexity. For the local increment version choose s small enough, or reduce q to ensure it. Since every dictionary port annihilates z, the Rayleigh deficit of z+s v is exactly
$$
\frac{2qs-s²(Q_d[v]+S[v])}{G[z+s v]}.
$$
Choose s=q/A. The numerator is >=q²/A>0, which also ensures G[z+s v]>0 (B+S>=0). Cauchy-Schwarz for G gives G[z+s v]<=(1+s sqrt(G[v]))². Therefore
$$
\boxed{d-\lambda_S\ge
\frac{q²/A}{(1+q\sqrt{G[v]}/A)^2}.}\tag{G451a}
$$
This is a full-field lower bound including normalization, not merely a negative target-work test. One can use q_0 in (0,q] in place of q throughout by choosing s=q_0/A.

For the common probability model of G444 a single upper bound works for EVERY layout of any count:
$$
A=B[v]+\max_{p\in P}\sum_j K_j |C_{j,p}v|².
$$
If necessary enlarge it by any positive number. On a positive ray K_j=k b_j, b_j>0, put M_b(v)=max_p sum b_j|C_{j,p}v|². When q>0, M_b(v)>0: otherwise z+t v is hard feasible and Q_d would be negative for sufficiently small t. Thus
$$
\boxed{\liminf_{k\to\infty} k(d-\Lambda_{N(k)}(k b))
\ge\sup_{z,v: q>0}\frac{q²}{M_b(v)}.}\tag{G451b}
$$
The supremum is over dictionary-hard normalized critical z and v in H; an empty supremum is zero. It applies for arbitrary count including infinity, and infinite supremum is allowed. Proof take the limit for each fixed test before taking the supremum. In particular if a destabilizing hard virtual work exists, no finite-budget design attains d and no rate faster than inverse common stiffness is possible. If v is invisible to all other groups, the same bound holds in terms of just the remaining budget, regardless of the other groups' sizes or hard constraints. This is the optimized load counterpart of one-sided reaction price tests such as G25; absence of such a test does not by itself prove finite attainment or a sharp inverse coefficient. All hard modes are allowed, no assumed multiplicity or active contact set. This lower estimate uses only admissible increments; one cannot substitute an arbitrary signed normal gap at a closed contact.

## 160. Layout-independent count obstruction from actual hard reaction work (G452; stage 847)

The following specialization connects the general lower bound to physical plate observations. It is conditional on a nonzero destabilizing work of an ACTUAL dictionary-hard global field, not on a prescribed modal shape. Let a compact regular patch of dimension d_P=1 or 2 in the permitted interior dictionary contain at least 2N mutually disjoint material-chart disks of radius h=c_* N^-1/d_P for all sufficiently large N. For a row this follows by equally spaced centers on a positive-length regular arc (or a straight chart interval); for an area use an interior square grid. The patch and its disk neighborhood must admit compactly supported nonnegative gap increments V_phi preserving all other contact/support constraints and exactly invisible to ALL shear channels of the dictionary. For an isolated parallel pair, with no competing ports/contact on the local neighborhood except those of this pair, take delta w_1=phi/2, delta w_2=-phi/2, delta v_1=e_1 grad(delta w_1)+e_2 grad(delta w_2), delta v_2=0. This cancels the actual unaveraged slip, hence every fixed footprint average, before stiffness is applied. These fields are in H²/H¹, compactly supported and gap-nonnegative for phi>=0. A different compatible local lift can be used with the same estimates. The normal observation is legitimate point gap with support in the disk. If other normal ports see these increments, exclude their locations from the support as well; the theorem assumes the same count controls these physical point locations in the patch. It does NOT apply to an arbitrary inclined/folded network without checking this compatibility.

Suppose a normalized actual simultaneous dictionary-hard global field z satisfies on this patch
$$
-Q_d(z,V_\phi)\ge q_* \int\phi\,d\sigma \quad(\phi\ge0,\ \phi\text{ smooth compactly supported in the neighborhood}),
\tag{G452a}
$$
where q_*>0 and sigma is the row length or area measure on the patch (a positive density bounded below would also suffice). This sign is an additional physical reaction condition. It is not asserted for all hard fields. In particular, in the identical uncoupled equal-prestress/equal-eccentricity scalar gap equation, a hard gap identically zero on an open area gives zero local gap work there for the shear-free symmetric gap increment, so this condition need not hold on an area. Other mechanisms, edges, or a coupled operator require actual evaluation.

For any layout of at most N screws at least N of the disjoint disks have no normal site; take N such disks. Use a fixed smooth nonnegative unit bump, supported strictly inside each disk and bounded below on its half-radius disk, and sum the corresponding physical increments v. The row or area mass of each bump is >=c h^d_P for regular centers. All normal point observations of the installation vanish, and all shear observations vanish exactly by the compatible lift. The sum is feasible, because supports are disjoint and each adds nonnegative gap. The bounded positive elastic constitutive tensors and rescaling of the full Hessian and membrane gradient give
$$
q=-Q_d(z,v)\ge c_1 N h^{d_P}\ge q_0>0,\quad
B[v]\le C_b N h^{-2},\quad
G[v]\le C_g N h^{-2}.
$$
For the last bound use bounded G and a fixed energy reference norm controlling the H²/H¹ norms; sharper transverse-gradient G work is not needed. All constants are independent of layout and count. Take A=C_A N h^-2 large enough to control B[v], and choose s=q_0/A in G451a, with q_0 the fixed lower work bound. Then s sqrt(G[v])<=C h/sqrt(N), so the normalization factor is bounded uniformly and tends to one. Hence for ALL nonnegative normal and shear stiffnesses, including hard equalities at these installed points,
$$
\boxed{d-\Lambda_N(K_n,K_t)\ge c_*' N^{-(1+2/d_P)}.}\tag{G452b}
$$
For the hard installed problems apply the same trial directly (it satisfies those hard equalities); taking sup over layouts does not alter the bound. In particular the dictionary ceiling cannot be attained by any finite layout when (G452a) holds: for any finite layout a positive-radius empty patch disk supplies a strictly negative hard target direction. The same proof with one bump suffices for small N where the packing formula was only asymptotic. For d_P=1 this is N^-3; for d_P=2 it is N^-2, now for the CEILING LOAD deficit rather than the fixed-target stiffness price of G331 and the journal.

Since each gap increment is shear invisible, a fixed bump with (G452a) and positive max normal visibility also gives the G451 inverse-budget lower bound, uniformly in any shear stiffness. Combining the two lower bounds using max(a,b)>=(a+b)/2 gives
$$
\boxed{d-\Lambda_N(K_n,K_t)\ge
c_2 N^{-(1+2/d_P)}+c_3 K_n^{-1}}
\tag{G452c}
$$
for sufficiently large N,K_n, uniformly in K_t (including its hard limit). If a separate shear-sensitive normal-invisible destabilizing admissible increment exists, the corresponding c_4 K_t^-1 can be added after reducing constants. No such increment is assumed universally. These are lower orders with unknown physical constants, not matching upper bounds or sharp coefficients, and do not establish that the negative reaction condition occurs in the actual reference.

## 161. Exact optimized finite-ceiling counterexample with no universal positive power (G453; stage 848)

A general theorem cannot prescribe positive count and budget powers from compact norm-continuity, even Lipschitz continuity, finite hard ceiling and linear normal/shear alone. This is an abstract Hilbert-space example, NOT a plate realization. Let V=R plus ell², u=(x,y), H=V (or the convex halfspace x>=0), G=x², B=b x²+sum_i (y_i-a_i x)² with b>0 and positive nonincreasing a_i such that sum a_i²<infinity. B is bounded and coercive since x is controlled by b x² and y by the shifted square and x. G is rank one. On compact P={0} union {p_i=1/i:i>=1}, give each nonzero site the two bounded linear channels
$$
C_{n,p_i}u=i^{-2}y_i,\quad C_{t,p_i}u=i^{-2}y_i,
$$
both zero at 0. Redundancy of the two channels is allowed by the general theory; both budgets contribute nontrivially. If desired append a zero second tangential channel. For i<j the norm difference of either observation is <=sqrt(2)i^-2 while |p_i-p_j|>=1/[i(i+1)]>=i^-2/2; the difference at zero is i^-2<=p_i. Thus the dictionary is Lipschitz even in a one-dimensional compact spatial metric. The common hard space has y=0 and the finite ceiling is d=b+sum a_i². The same fixed-field normalization is used throughout.

Let k=K_n+K_t>0, s_i=k i^-4 and nu_i be the common probability weights. Minimizing each y_i at x=1 gives exactly y_i=a_i/(1+s_i nu_i), so the optimized deficit is
$$
\boxed{d-\Lambda_N(K_n,K_t)=
\min_{\nu_i\ge0,\ \sum\nu_i\le1,\ \#\{i:\nu_i>0\}\le N}
\sum_{i\ge1}\frac{a_i²}{1+s_i\nu_i}.}\tag{G453a}
$$
Unused probability may be placed at zero but an optimum for N>=1,k>0 spends it at nonzero sites (strict gain). The selected sites can be the first m integers, m<=N: replacing a selected higher index by a smaller unselected index cannot decrease a_i² s_i nu/(1+s_i nu), since both a_i and s_i are nonincreasing. Optimize on the first N sites. Strict concavity of that gain in each active weight and the elementary derivative equality give
$$
H_m=\frac{1+\sum_{i=1}^{m}s_i^{-1}}
{\sum_{i=1}^{m}a_i/\sqrt{s_i}},\qquad
\nu_i=H_m a_i/\sqrt{s_i}-1/s_i\quad(i<=m).
$$
Take the active m with H_m a_m sqrt(s_m)>1, and if m<N additionally H_m a_{m+1} sqrt(s_{m+1})<=1. At a zero weight delete it. Existence for finite N follows from compact simplex maximization; the derivative conditions certify global optimality by the concavity tangent bound. For N=infinity the unique positive multiplier is obtained from sum_i(H a_i/sqrt(s_i)-1/s_i)_+=1; at each finite H only finitely many terms are positive since a_i sqrt(s_i)->0, the sum is continuous increasing once positive and unbounded. The same tangent bound certifies the unrestricted optimum. The exact piecewise closed solution is
$$
\boxed{d-\Lambda_N=\sum_{i>m}a_i²+
\frac{(\sum_{i=1}^{m}a_i/\sqrt{s_i})²}{1+\sum_{i=1}^{m}1/s_i}.}\tag{G453b}
$$
This is not a fitted asymptotic. At fixed count, the unobserved sum is >=sum_{i>N}a_i² for any layout; the first N sites with equal weights realize that lower limit as k->infinity. Thus
$$
\boxed{\lim_{k\to\infty}(d-\Lambda_N)=\sum_{i>N}a_i².}\tag{G453c}
$$
No finite count attains d even at hard installed stiffness. In particular take a_i²=1/[(i+1)(log(i+1))²], which is positive nonincreasing and summable. Integral comparison gives the tail asymptotic 1/log N, so there is no general positive count power even for the Lipschitz dictionary. For the relaxed budget problem, for i>=ceil(k^(1/4)), s_i<=1 and nu_i<=1, so the deficit is at least half the tail, of order 1/log k. Conversely take m=floor(k^(1/10)) and equal weights on the first m; their individual denominator is >=1+k/m^5 and the rest is the tail. Hence
$$
\boxed{d-\Lambda_\infty(K_n,K_t)=\Theta(1/\log(K_n+K_t))\quad(K_n+K_t\to\infty).}\tag{G453d}
$$
The arbitrary joint limit of G447c is consistent with this example, while ANY general unconditional positive separate powers are excluded. Both the exact count tail and the budget rate can be further slowed by choosing slower summable decreasing tails, e.g. additional iterated logarithms. This is a precise obstruction to the requested universal power law on the abstract class; it does not disprove physical plate-specific exponents derived from stronger continuum regularity.

## 162. Scope and consolidated consequences (G454; stage 849)

G449 evaluates exact whole-plane reference observation increments (including normal logarithmic coefficient and averaged shear directional limit). G450 gives deterministic common-weight stratified operator cubature and an improved finite-budget/count upper estimate, requiring optimizer coercivity for the direct fixed-budget result or a separate anchor for joint recovery. G451 obtains an exact one-sided global Rayleigh lower estimate, uniform in layout, and a hard-work obstruction to faster-than-inverse common hardening. G452 converts an actual negative hard-gap work density plus a compatible local shear-free lift into row/area ceiling-load count lower orders and an inverse normal-budget lower bound. This is a conditional mechanical application; its sign condition is NOT established for the reference. G453 proves, by an exact optimized finite-ceiling linear normal/shear example with Lipschitz observations, that neither count nor budget powers can be specified from the general assumptions alone.

The combined upper and lower bounds do not match unconditionally. The actual physical mixture modulus, existence or exclusion of the required hard virtual-work density, sharp coefficients, homogeneous blow-up existence, uniformity for arbitrary folds/footprints, design-dependent prestress, G179-G224 recovery, actual reference/folded numerical Green/reaction benchmarks and independent continuum audit remain open. No change to the journal theorem scope. The accompanying small algebra script was executed; its initial direct symbolic integral-to-Bessel simplification did not reduce to zero, then a symbolic Bessel differential identity and exact substitution identity replaced that unsupported simplification. The analytic integral representation above is proved directly. No full regression, FE or experiment was performed.


## 163. Exact graph Schur complement for multicomponent anisotropic bending (G455; stage 850)

**Correction G461:** the following Hessian minimum is a pointwise relaxation, not the general compatible differential condensation. See §170 for the exact Fourier symbol and counterexample. Consider an arbitrary finite component graph and anisotropic/coupled Kirchhoff–Love bending. It is an interior principal-energy identity; it does not change the free longitudinal edges, positive connector clearance, admissible relative affine fields, or any prescribed global support subspace.

Let there be m transverse component fields w=(w_1,...,w_m) and q oriented interface gaps g=Lw, where L is the q by m incidence/kinematic matrix. It need not be a tree or have independent rows. For each component set
$$
H(w_a)=(w_{a,xx},\sqrt2\,w_{a,xy},w_{a,yy})^T,
\qquad H(w)=(H(w_1)^T,\ldots,H(w_m)^T)^T.
$$
Let the constant principal bending tensor \mathbb D be any real symmetric positive-definite 3m by 3m matrix; off-diagonal component blocks allow coupled bending. The principal energy, with the repository's no-common-half convention, is
$$
\mathcal B[w]=\int_\Omega H(w)^T\mathbb D H(w)\,dx.
$$
Write \mathbb L=L\otimes I_3 and H(g)=(H(g_1)^T,...,H(g_q)^T)^T. Compatibility is exactly H(g)\in\operatorname{ran}\mathbb L (and g itself belongs to the corresponding graph range, modulo the retained affine gauges).

Put
$$
S_L=\mathbb L\mathbb D^{-1}\mathbb L^T,\qquad
\mathbb D_{\rm eff}=S_L^\dagger\quad\hbox{on }\operatorname{ran}\mathbb L.
$$
For every compatible gap-Hessian vector \Gamma, the finite-dimensional constrained minimum is
$$
\boxed{
\min_{\mathbb L H=\Gamma}H^T\mathbb D H
=\Gamma^T S_L^\dagger\Gamma,\qquad
H_*=\mathbb D^{-1}\mathbb L^T S_L^\dagger\Gamma.
}\tag{G455a}
$$
Indeed, the Lagrange multiplier equations give \mathbb D H+\mathbb L^T\lambda=0 and \mathbb L H=\Gamma; substitution gives the displayed pseudoinverse formula. The algebraic minimizer is a constant linear combination of gap-Hessian entries, but need not itself be a compatible Hessian. Thus (G455a) is a pointwise lower relaxation unless compatibility is separately proved, even on the whole plane. See G461 for the exact displacement-amplitude reduction. Retain the actual global trace restrictions.

For \xi=(\xi_x,\xi_y), define
$$
v(\xi)=(\xi_x^2,\sqrt2\,\xi_x\xi_y,\xi_y^2)^T,\qquad
\mathbb H_q(\xi)=I_q\otimes v(\xi).
$$
The resulting q by q relaxed Hessian quartic symbol is (not in general the compatible differential symbol)
$$
\boxed{\mathbb P_{\rm eff}(\xi)
=\mathbb H_q(\xi)^T S_L^\dagger\mathbb H_q(\xi).}\tag{G455b}
$$
It is positive definite on the compatible gap-amplitude space for every \xi\ne0. If L has cycles or redundant interfaces, the pseudoinverse and restriction to \operatorname{ran}L are essential; treating all q gaps as independent would introduce nonphysical modes. For one interface between two uncoupled plates this reduces, in Hessian coordinates, to the familiar exact parallel sum
$$
D_{\rm rel}=(D_1^{-1}+D_2^{-1})^{-1}.
$$
This formula is valid as a pointwise Hessian relaxation for full anisotropic 3 by 3 tensors; the corresponding differential reduction requires G461a.

## 164. Two-component screw shear, exact membrane shorting and its tip order (G456; stage 851)

Keep the screw shear law deliberately simple. For screw i joining components a(i),b(i), let \phi_i be a fixed smooth footprint strictly inside both components, let T_i map into its two local tangent directions, and let e_a,e_b be the signed eccentricity offsets. The measured slip is
$$
s_i=\int_\Omega\phi_i(x-p_i)\,
T_i\{v_{b(i)}-v_{a(i)}-e_{a(i)}\nabla w_{a(i)}
-e_{b(i)}\nabla w_{b(i)}\}\,dx\in\mathbb R^2.
$$
Use the quadratic spring work s_i^T K_{t,i}s_i with K_{t,i}\succeq0; the normal point gap or fixed-footprint gap has its own nonnegative quadratic spring. There is no friction law, nonlinear bearing law, point H^1 membrane evaluation, or point H^2 slope. The two tangential directions are retained independently.

**Correction G462:** arbitrary matrix stiffness requires projection in the whitened stiffness metric. The formula below applies without rigid observations or in a valid fixed projected metric; the general formula is G462a. For a fixed finite screw layout the exact scalar-ray identity remains G293. In the notation of that theorem, if \ell(w) is the projected footprint/eccentricity slip target and J\succeq0 is the membrane compliance Gram matrix, then for a positive shear matrix K_t
$$
\boxed{S_{\rm sh,cond}[w]
=\langle\ell(w),(K_t^{-1}+J)^{-1}\ell(w)\rangle.}\tag{G456a}
$$
Use the range restriction/pseudoinverse limit for semidefinite K_t. This is an exact finite-rank quadratic form; it is not an added local bending stiffness. The two shear components at every screw are already included in K_t and \ell.

After membrane condensation, fixed smooth footprints turn every shear contribution to the local gap equation into a finite sum of smooth or L^2 sources. Bounded prescribed prestress contributes a divergence source. Thus on an interior patch, only when a compatible constant local quartic reduction is independently valid and the principal hypotheses and shear lift in G462 hold, the reduced hard-gap equation has the form
$$
\boxed{\mathbb P_{\rm eff}(D)g
=\mu+\operatorname{div}b+f,\qquad b,f\in L^2_{\rm loc},}\tag{G456b}
$$
where \mu is the punctured normal contact reaction, positive in the dual contact cone. In general use the full field equation G462b. This statement is for a fixed finite layout, fixed nonshrinking footprints, bounded membrane response and bounded prescribed geometric coefficients. It does not assert a count-uniform L^2 bound as the layout changes.

The lower-order terms disappear in any nonzero subquadratic homogeneous blow-up. If g_R(x)=R^{-\beta}g(Rx), 1<\beta<2, and \varphi is a fixed compact test, the rescaled divergence and L^2 source terms are bounded respectively by
$$
R^{2-\beta}\|b\|_{L^2(B_{cR})}\|\nabla\varphi\|_2,\qquad
R^{3-\beta}\|f\|_{L^2(B_{cR})}\|\varphi\|_2,
$$
and both tend to zero. Consequently the principal anisotropic bending symbol, not the fixed-footprint screw shear, determines the leading homogeneous tip equation. Shear still affects the global critical field, its amplitude, the finite-stiffness response and the global matching problem. If shear stiffness tends to infinity at an arbitrary speed, an exact normal-invisible membrane lift is still needed to make the comparison trials shear-free; without that lift no uniform-in-k_t conclusion is claimed. Shrinking footprints and point-slope shear ports are outside this result.

## 165. Cone-valued reaction measures and the matrix Mellin contact pencil (G457; stage 852)

Let E=\operatorname{ran}L be the compatible gap space from G455 and set K_E=K\cap E. Work in E; assume K_E is pointed and has nonempty relative interior after quotienting any lineality gauges. Write K_E^* for its dual cone in E. The compatible gap satisfies g(x)\in K_E. On the punctured neighborhood the positive reaction is a K_E^*-valued distribution. For every k\in K_E, the scalar distribution \langle k,\mu\rangle is positive; every positive distribution is a Radon measure. Choosing dim(E) linearly independent vectors in K_E therefore shows that
$$
\boxed{\mu\in\mathcal M_{\rm loc}(\mathbb R^2\setminus\{0\};K_E^*),\qquad
\langle g,\mu\rangle=0,\qquad
\operatorname{supp}\mu\subset\{x:g(x)\in\partial K\}.}\tag{G457a}
$$
No finite total reaction mass at a contact tip is assumed. The measure is locally finite on punctured neighborhoods; its mass may diverge as the tip is approached, in which case the full H^2-dual reaction is understood through the compensated extension, as in G421 and G430.

Suppose a nonzero blow-up exists:
$$
g_{R_j}(x)=R_j^{-\beta}g(R_jx)\rightharpoonup h(x)
=r^\beta\Phi(\theta),\qquad 1<\beta<2.
$$
The rescaled positive measures have locally bounded mass on compact punctured annuli by testing (G456b) against nonnegative cone-valued cutoffs. A subsequence converges vaguely there, and the lower-order terms vanish by G456. Hence
$$
\boxed{\mathbb P_{\rm eff}(D)h=\mu_0
\quad\hbox{on }\mathbb R^2\setminus\{0\},\quad
\mu_0\in\mathcal M_{\rm loc}(K_E^*),\quad
h\in K,\quad\langle h,\mu_0\rangle=0.}\tag{G457b}
$$

Define the angular Mellin pencil by the exact identity
$$
\mathbb P_{\rm eff}(D)\,[r^\beta\Phi(\theta)]
=r^{\beta-4}\mathscr M_\beta\Phi(\theta).
$$
Here \mathscr M_\beta is an explicitly determined fourth-order matrix differential operator on the circle; its coefficients are obtained by substituting
\partial_x=r^{-1}(\beta\cos\theta-\sin\theta\,\partial_\theta),
\quad
\partial_y=r^{-1}(\beta\sin\theta+\cos\theta\,\partial_\theta)
successively through the four derivatives, decrementing \beta by one after each derivative. It is polynomial in \beta and analytic-periodic in \theta. On every open angular interval where \Phi\in\operatorname{int}K, complementarity gives \mathscr M_\beta\Phi=0. On contact intervals the angular reaction belongs to K^* and is complementary to \Phi. Across contact rays, all coefficients of \delta',\delta'',\delta''' in the fourth-order distribution must vanish; these are the conormal transmission conditions. The remaining \delta coefficient must lie in K^*.

For a fixed finite polyhedral face itinerary with prescribed angles, first project the angular equation onto each face span, as corrected in G465. On that span write the projected equation as a first-order system Y'=A_\beta(\theta)Y with Y consisting of the projected angular amplitude and its first three derivatives. Its fundamental transfer matrix is defined by
$$
\partial_\theta T_\beta(\theta,\theta_0)
=A_\beta(\theta)T_\beta(\theta,\theta_0),\qquad
T_\beta(\theta_0,\theta_0)=I.
$$
The active-face, periodicity and conormal matching conditions form a finite real matrix system M_{\mathfrak F}(\beta)c=0. Thus the admissible homogeneities for that face itinerary are exactly the real roots
$$
\boxed{\Delta_{\mathfrak F}(\beta)
:=\det(M_{\mathfrak F}(\beta)^TM_{\mathfrak F}(\beta))=0,}\tag{G457c}
$$
together with the cone-positivity and reaction-sign inequalities. This is a finite-dimensional analytic/transcendental characteristic equation, not a finite-element approximation. For a general nonpolyhedral K the same statement is the angular variational inequality (G457b), without a finite face enumeration. The determinant is a classification device; it does not assert that every root is physically admissible or that a blow-up exists. In particular, no universal exponent is imposed on arbitrary vector contact systems.

## 166. Closed scalar anisotropic factorization and the one-ray exponent (G458; stage 853)

Now take one scalar gap and a constant strongly elliptic real quartic symbol P(\xi)>0 for \xi\ne0. Every positive binary quartic factors over the reals as
$$
P(\xi)=c\,Q_1(\xi)Q_2(\xi),\qquad c>0,
$$
with Q_1,Q_2 positive-definite quadratic forms. To see this, P(1,t) has no real roots; pair its four complex roots into conjugate pairs. Write the upper-half-plane roots as \lambda_j=u_j+iv_j, v_j>0, so that
$$
Q_j(1,\lambda_j)=0,\qquad
Q_j(\xi)=|\lambda_j|^2\xi_x^2-2u_j\xi_x\xi_y+\xi_y^2
$$
up to a positive scalar. The complex linear form z_j=x+\lambda_j y is annihilated by Q_j(D) when applied to any analytic function of z_j.

Assume the homogeneous positivity set is the slit plane \mathbb R^2\setminus\Gamma, with the single contact ray \Gamma=\{(x,0):x\ge0\}, and h is nonzero, nonnegative, homogeneous of degree \beta\in(1,2), locally H^2, with P(D)h a positive measure on the punctured plane supported on \Gamma. On the slit plane every homogeneous solution of P(D)h=0 for distinct Q_1,Q_2 has the form
$$
h(x,y)=\operatorname{Re}\{A z_1^\beta+B z_2^\beta\},
$$
where the powers use the continuous branches with arguments increasing from 0 to 2\pi around the positive ray. The clamped contact traces h=\partial_y h=0 on both sides give
$$
\begin{gathered}
\operatorname{Re}(A+B)=
\operatorname{Re}(e^{2\pi i\beta}(A+B))=0,\\
\operatorname{Re}(A\lambda_1+B\lambda_2)=
\operatorname{Re}(e^{2\pi i(\beta-1)}
(A\lambda_1+B\lambda_2))=0.
\end{gathered}
$$
Since \lambda_1\ne\lambda_2, A+B and A\lambda_1+B\lambda_2 cannot both vanish unless A=B=0. A nonzero solution therefore requires \sin(2\pi\beta)=0. In the open subquadratic interval this gives
$$
\boxed{\beta=3/2.}\tag{G458a}
$$
The measure condition excludes a dipole on the ray. Equivalently, the jump of h_{yy} must vanish; at \beta=3/2 this is
$$
\operatorname{Re}(A\lambda_1^2+B\lambda_2^2)=0.
$$
For distinct factors these three real moment equations have rank three and determine (A,B) up to one real multiplier. An explicit choice is
$$
\gamma=\frac{\operatorname{Im}(\lambda_1\lambda_2)}
{\operatorname{Im}(\lambda_1+\lambda_2)},\qquad
A=i a_0\frac{\gamma-\lambda_2}{\lambda_1-\lambda_2},\qquad
B=i a_0\frac{\lambda_1-\gamma}{\lambda_1-\lambda_2},
\quad a_0\in\mathbb R.
$$
Indeed A+B=i a_0, A\lambda_1+B\lambda_2=i a_0\gamma, and
A\lambda_1^2+B\lambda_2^2
=i a_0[\gamma(\lambda_1+\lambda_2)-\lambda_1\lambda_2],
whose real part is zero by the definition of \gamma.

The positive punctured reaction density is
$$
\boxed{
P(D)h=
-\frac34 P(0,1)\operatorname{Re}(A\lambda_1^3+B\lambda_2^3)
\,x^{-3/2}\,dx\otimes\delta_0(dy)
\quad\hbox{on }\Gamma\setminus\{0\}.}\tag{G458b}
$$
This follows by taking the jump of the third normal derivative; all lower jumps vanish. The coefficient must be positive, and the explicit angular profile must satisfy h>0 off \Gamma. These two inequalities are the exact remaining admissibility test. The result is a necessary-and-sufficient closed-form classification within the distinct-factor, single-ray homogeneous class. It does not assume isotropy, equal sheet rigidities or a particular orientation of the anisotropic axes.

If Q_1=Q_2, the complex-power basis is repeated and is replaced by its derivative limit. A real linear change of coordinates transforms Q_1(D)^2 to the biharmonic operator. G434 then gives the same exponent 3/2 and the transformed isotropic profile. Thus the repeated-factor case is included without dividing by \lambda_1-\lambda_2.

## 167. Exact orthotropic contact-tip solution and positive infinite reaction (G459; stage 854)

A fully explicit non-isotropic example verifies that the preceding classification is not merely formal. Take
$$
P(\xi)=(\xi_x^2+\xi_y^2)(\xi_x^2+4\xi_y^2)
=\xi_x^4+5\xi_x^2\xi_y^2+4\xi_y^4.
$$
Its bending energy is
$$
\mathcal B_P[V]=\int_{\mathbb R^2}
(V_{xx}^2+5V_{xy}^2+4V_{yy}^2)\,dx,
$$
whose Hessian-coordinate matrix is \operatorname{diag}(1,5/2,4)>0. The factors have \lambda_1=i,\lambda_2=i/2. Choose A=-i/2, B=i. With the positive-ray branch convention,
$$
\boxed{
h_P(x,y)=\frac12\operatorname{Im}(x+iy)^{3/2}
-\operatorname{Im}(x+\tfrac i2y)^{3/2}.}\tag{G459a}
$$
It is homogeneous of degree 3/2, belongs to H^2_{\rm loc}, vanishes on the positive x-axis and is strictly positive elsewhere. Positivity has a short exact proof. For t>0 put F(t)=\operatorname{Im}(x+ity)^{3/2}, write x+ity=\rho e^{i\vartheta} with the slit-plane branch 0<\vartheta<2\pi, and differentiate:
$$
tF'(t)-F(t)
=\rho^{3/2}\left[
\frac32\sin\vartheta\cos(\vartheta/2)
-\sin(3\vartheta/2)\right]
=\rho^{3/2}\sin^3(\vartheta/2)>0.
$$
Hence F(t)/t is strictly increasing, so F(1/2)<F(1)/2 and h_P>0 off the ray. On the negative x-axis the limiting value is |x|^{3/2}/2; on the positive ray it is zero.

The first two normal traces and the second-normal jump vanish. Since
\operatorname{Re}(A\lambda_1^3+B\lambda_2^3)=-3/8 and P(0,1)=4, the punctured reaction is exactly
$$
\boxed{P(D)h_P=\frac98\,x^{-3/2}\,dx\otimes\delta_0(dy)
\quad\hbox{on }\Gamma\setminus\{0\}.}\tag{G459b}
$$
The mass is infinite at the tip. Its H^2-continuous homogeneous extension is compensated:
$$
\boxed{
T_P(V)=\frac98\int_0^\infty
\frac{V(s,0)-V(0,0)}{s^{3/2}}\,ds.}\tag{G459c}
$$
The integral converges for compactly supported H^2 tests by the two-dimensional point-increment estimate. The subtraction is essential; (G459b) is a positive Radon measure only away from the origin. The compensated formula is the unique homogeneous extension of degree -5/2: two extensions differ by a distribution supported at the origin, whose homogeneous degrees are -2-j for integers j\ge0, never -5/2.

This is an exact anisotropic orthotropic contact-tip solution with positive reaction, not an isotropic example in rescaled notation. It establishes that the 3/2 single-ray profile survives at least this genuinely distinct-factor orthotropic tensor, while its angular shape and pressure coefficient change. It does not establish that every positive quartic has a positive one-ray profile; the admissibility inequalities in G458 must be checked for the chosen tensor.

## 168. Anisotropic square-root penalty cell and conditional global buckling transfer (G460; stage 855)

The same homogeneity gives an exact local normal-spring law. Consider the clamped-trace local obstacle problem with outer trace h_P, contact h_P+V\ge0, V\in H^2_0(D_1), and one soft normal point spring k_n a V(0)^2, a>0. The hard minimizer is V=0 because V(0)=0 and V(s,0)\ge0 on the contact ray imply T_P(V)\ge0. Expanding the quadratic energy gives
$$
E_h-E(k_n)=
\sup_{\substack{V\in H^2_0(D_1)\\h_P+V\ge0}}
\{-2T_P(V)-\mathcal B_P[V]-k_n a V(0)^2\}.
$$
Let P=D_*\bar P with D_*>0 and normalize h_P consistently. Under
$$
R=\sqrt{\frac{D_*}{k_n a}},\qquad V(x)=R^{3/2}W(x/R),
$$
the contact constraint is unchanged in scaled variables and the three work terms all acquire the common factor D_*R. Therefore
$$
\boxed{
E_h-E(k_n)=D_*R\,\mathcal C_{\bar P}(1/R),\quad
\mathcal C_{\bar P}(L)=
\sup_{\substack{W\in H^2_0(D_L)\\h_P+W\ge0}}
[-2T_{\bar P}(W)-\mathcal B_{\bar P}[W]-W(0)^2].}\tag{G460a}
$$
Zero extension makes \mathcal C_{\bar P}(L) nondecreasing. Uniform finiteness follows by ellipticity equivalence with the H^2 bending norm and the same three-point affine-annihilating estimate used in G431; the exact isotropic dual norm is replaced by its bound multiplied by the inverse square root of the lower ellipticity constant. Strict positivity follows from a compact bump with W(0)>0 and W\ge0.

For the normalization in G459, take W_0(x)=(1-|x|^2)_+^2. Direct integration gives
$$
T_P(W_0)=-\frac{24}{7},\qquad
\mathcal B_P[W_0]=\frac{160\pi}{3}.
$$
The trial bW_0(x/L), optimized over b and L, gives the explicit positive bound
$$
\boxed{
\mathcal C_{P,\infty}\ge
\frac{(24/7)^2}{2\sqrt{160\pi/3}}
=\frac{72}{49\sqrt{10\pi/3}}>0.}\tag{G460b}
$$
The upper estimate just described proves \mathcal C_{P,\infty}<\infty. Hence the local energy law is exact:
$$
\boxed{
E_h-E(k_n)\sim
\frac{D_*^{3/2}}{\sqrt a}\,
\mathcal C_{P,\infty}\,k_n^{-1/2}.}\tag{G460c}
$$
The constant is a well-defined whole-plane variational cell constant; its elementary closed value is not claimed.

There is also a global spectral consequence, conditional on an actual global critical field. If a normalized hard critical gap has the blow-up
R^{-3/2}g(R\cdot)\rightharpoonup c h_P, c>0, at an isolated interior normal site, and the finite-footprint shear channels admit the exact normal-invisible membrane lift of G421, the G436 rescaled full-field trial applies with the anisotropic cell. For every shear-hardening sequence, including arbitrary k_t growth,
$$
\boxed{
\liminf_{k_n\to\infty}\sqrt{k_n}\,
[d-\lambda(k_n,k_t)]
\ge
c^2\frac{D_*^{3/2}}{\sqrt a}\mathcal C_{P,\infty}.}\tag{G460d}
$$
For finitely many distinct isolated sites of the same normalized hard field, the right side adds their individual coefficients. This is a lower bound, not a matching global equivalent. Existence of this blow-up in the free-edge reference, its amplitude and a matching upper bound remain open.

## 169. Scope after G460 (stage 855)

G455 gives a pointwise graph Hessian relaxation, with cycle compatibility retained; G461 corrects its earlier differential interpretation. G456 retains two linear averaged shear components per screw; see G462 for general weighted rigid/shear condensation and precise principal hypotheses and lift for the local equation. G457 converts the full vector contact reaction into a cone-valued Radon measure on punctured neighborhoods and defines the finite-dimensional matrix Mellin/face determinant for homogeneous exponents. G458 proves the 3/2 exponent for the scalar distinct-factor one-ray class and gives its explicit coefficient and admissibility test. G459 supplies a genuinely orthotropic positive profile and its compensated infinite reaction. G460 proves its local square-root penalty law and transfers the cell lower coefficient to the global spectral problem when an actual global blow-up and shear lift exist.

The following are deliberately not asserted: a universal exponent for every vector cone/contact topology; positivity of the distinct-factor profile for every positive quartic without checking G458's angular inequality; existence, uniqueness or homogeneity of blow-ups for the actual free-edge reference; a global matching upper coefficient; count-uniform estimates for changing footprints; arbitrary inclined/folded contact without the corresponding graph/contact lift; or design-dependent prestress. The journal manuscript scope is unchanged. No FE, experiment or full regression was run. The new SymPy script checks exact algebra and cell integrals only; the continuum arguments are proved above and still require independent review.


## 170. Compatible differential Schur reduction (G461; stage 856)

G455a minimizes independent Hessian coordinates, not in general Hessians of displacement fields. This is an interior compatibility issue, not merely a boundary issue. Let W be the real m-dimensional full transverse-amplitude space in a common interior chart, L:W->E=ran L the constant gap map, H_m(xi)=I_m tensor (xi_x²,sqrt(2)xi_x xi_y,xi_y²)^T, and P(xi)=H_m(xi)^T D H_m(xi) the full symmetric positive quartic for a constant positive Hessian tensor D. Retain relative affine modes in the global problem. At every real xi !=0 the exact compatible principal minimization is
$$
\boxed{P_{\rm red}(\xi)=[L P(\xi)^{-1} L^T]^{-1}_E,\qquad
\widehat w_*=P(\xi)^{-1}L^T P_{\rm red}(\xi)\widehat g.}\tag{G461a}
$$
This follows by constrained quadratic minimization over displacement amplitudes. Use the pseudoinverse in redundant ambient coordinates. The reconstruction multiplier is smooth and degree zero, hence bounded in the whole-plane homogeneous bending space; Parseval proves the minimized energy identity there and for nonzero frequencies on a periodic common chart. Handle affine/zero-frequency conditions separately. It is not the finite-supported-panel Green inverse. Since G455a minimizes over a larger set of Hessian vectors,
$$
P_{\rm red}(\xi)\succeq H_q(\xi)^T S_L^\dagger H_q(\xi).
$$
Equality for all gap amplitudes at a frequency holds exactly when the G455a minimizer for Gamma=H_q(xi)g lies in ran H_m(xi) for every g. Two independent sheets give P_red=P_1 P_2/(P_1+P_2), generally rational, not quartic polynomial. For D_1=I_3,D_2=diag(2,1,1), xi=(1,1), the exact value is 20/9, the relaxed value 13/6. Both tensors are positive. Proportional tensors or a separately proved compatible reconstruction are valid special cases. Use the FULL matrix differential operator for general local contact; do not replace it by the relaxed quartic. Write H_c={w in W:Lw in K_E} with K_E the actual compatible gap cone, and restrict W if there are additional everywhere linear equalities. H_c^*=L^T K_E^* since L maps onto E. The reaction is a measure only on the punctured neighborhood of an isolated hard point. The point itself can have a compensated distribution or a constraint force. Reference free longitudinal edges, interior clearance and prescribed prestress are unchanged.

## 171. Exact weighted shear reduction and full principal equations (G462; stage 857)

Retain two linear tangential footprint averages per screw, with actual eccentricities and consistent signed orientations, as in G293. For any finite K_t>=0, including unequal directional weights, eliminate the coercive membrane complement after the G293 completion of the square. In its notation let R_m be the membrane rigid space, M the positive membrane energy operator on R_m^perp, B_s the raw membrane observation and E_s the bending target including the completed-square correction. Define
$$
U=K_t^{1/2}B_sR_m,\quad\Pi=\Pi_{U^\perp},\quad
T=\Pi K_t^{1/2}B_s|_{R_m^\perp},\quad
\ell=\Pi K_t^{1/2}E_s w,\quad J=TM^{-1}T^*.
$$
Here U is the range subspace. Minimizing over rigid fields projects the weighted residual; coercive square completion gives
$$
\boxed{S_t[w]=\inf_z\{M[z]+\|Tz-\ell\|²\}=\ell^T(I+J)^{-1}\ell.}\tag{G462a}
$$
This works even for zero/singular K_t. Projection depends on K_t. For K_t=diag(1,4) and raw rigid direction (1,1), the residual metric is (4/5)[[1,-1],[-1,1]], not an unweighted projection followed by arbitrary multiplication. In the absence of rigid observations, or with a valid fixed projected metric, the (K_t^-1+J_raw)^-1 representation applies for positive K_t. The hard limit imposes actual attainable slip equalities, not deletion of incompatible channels.

For the local tip theorem assume constant full bending principal tensor, no unaccounted membrane/bending principal coupling, bounded transverse-gradient prescribed geometric work, fixed finite L²-averaged shear ports. A fixed soft field, or hard field with the bounded pure membrane normal-invisible shear lift of G421/G426, satisfies on a punctured interior patch
$$
P(D)w=L^T\mu+\operatorname{div}b+f,\qquad b,f\in L²_{\rm loc}.\tag{G462b}
$$
Here D in P(D) means ordinary derivatives (total order four). The finite soft shear reaction contributes an L² pairing with slopes; for hard shear use the lift to cancel the transverse test's slip and its membrane work is bounded by the same gradient norm. Contact tests in the lineality of H_c have zero residual, so the positive punctured reaction lies in H_c^*. No finite pressure at the point is assumed. The divergence/L² terms vanish in an H² weak blow-up R^-beta w(Rx), 1<beta<2: testing with fixed rescaled smooth test gives respective bounds R^(2-beta)||b||_local||grad test|| and R^(3-beta)||f||_local||test||. Mixed principal membrane-bending coupling requires its own mixed-order system, not an automatic lower-order assertion. The full-field cone stability theorem remains valid within its own hypotheses.

## 172. General anisotropic matrix slit representation with repeated roots (G463; stage 858)

Take the FULL constant quartic P(xi)=sum_{j=0}^4 A_j xi_x^(4-j) xi_y^j on W, with real symmetric coefficients, P(xi)>=c|xi|^4 I. Put A_4=P(0,1)>0. Define the 4m by 4m block companion and row selector
$$
M=\begin{pmatrix}
0&I&0&0\\0&0&I&0\\0&0&0&I\\
-A_4^{-1}A_0&-A_4^{-1}A_1&-A_4^{-1}A_2&-A_4^{-1}A_3
\end{pmatrix},\qquad R_0=(I,0,0,0).
$$
Its characteristic polynomial is det P(1,t)/det A_4; it has no real roots, 2m roots in each half-plane counting multiplicity. Let Pi_+ be the complex spectral projector onto the upper-half-plane generalized eigenspace. Pi_++conj(Pi_+)=I; compute it by the finite resolvent contour or Hermite polynomial interpolation, including Jordan blocks.

Let Gamma={x>=0,y=0}. Every real homogeneous solution of degree beta in (1,2) of P(D)h=0 on the slit plane is exactly
$$
\boxed{h(x,y)=\operatorname{Re}\{R_0(xI+yM)_+^\beta c\},\quad c\in\operatorname{ran}\Pi_+.}\tag{G463a}
$$
Use the holomorphic power on that spectral subspace with arg(x+y lambda) in (0,2pi), continued to the negative axis. In each Jordan block this is a finite Taylor polynomial in the nilpotent part. The PDE follows by differentiating four times and using sum A_j R_0 M^j=0. At x>0 on the upper side the j-th normal trace, j=0,1,2,3, is (beta)_j x^(beta-j) Re(c_j), with (beta)_j the falling factorial and c_j=R_0 M^j c the j-th block. The map c->Re c is a real-linear bijection from ran Pi_+ to R^(4m), with inverse a->2Pi_+a. Thus all real initial angular traces are realized (the angular-to-normal derivative map at (1,0) is triangular with nonzero diagonal). The angular ODE has leading coefficient P(n_theta)>0 and order four; initial-value uniqueness proves completeness on the slit. Lower-side traces have the common phase exp(2pi i beta) inside Re because j is integer. This is a closed matrix function, including repeated/defective roots, not an angular discretization. Classical complex-variable Stroh/Lekhnitskii bending methods are background: https://www.sciencedirect.com/science/article/pii/0022509694900698 and https://academic.oup.com/jom/article/doi/10.1093/jom/ufac031/6808330. The next unilateral selection is derived here without a priority claim.

## 173. General one-reaction-ray quantization by positive line compliance (G464; stage 859)

Assume h is a nonzero homogeneous H²_loc full field of degree beta in (1,2), P(D)h a vector measure on the punctured plane supported on the single ray Gamma, and that reaction complementary to h there, as for L^T mu with h in H_c and mu in K_E^*. There may be other zero gaps without reaction away from Gamma. No all-gaps-closed, identical sheet, separable anisotropy, simple root or scalar gap assumption is made. Then
$$
\boxed{\beta=3/2,\qquad h(x,0)=0\quad(x>0).}\tag{G464a}
$$
Proof. By G463 write h using c. The H² regularity implies matching h and first derivatives across Gamma (piecewise smooth traces). The remaining derivative-of-delta term has coefficient A_4[h_yy], since tangential derivatives of continuous lower traces match. The measure property and A_4>0 give [h_yy]=0, leaving the delta coefficient A_4[h_yyy]. Define a=(1-exp(2pi i beta))c and a_j its four blocks. Then Re a_0=Re a_1=Re a_2=0. Put v=Re a_3. By G463 a=2Pi_+(0,0,0,v)^T. The line reaction coefficient is
$$
F=(\beta)_3 A_4 v,\qquad P(D)h=F x^{\beta-3}\,dx\otimes\delta_0(dy)\quad(x>0).\tag{G464b}
$$
Since beta is noninteger, F=0 would imply a=0,c=0,h=0.

Define the real positive line-compliance matrix
$$
\mathsf S=\frac1{2\pi}\int_{-\infty}^{\infty}P(1,t)^{-1}\,dt>0 .
$$
Convergence and strict positivity follow from ellipticity. Entries are rational integrals, equivalently residues including higher poles. Form the decaying full-line function
$$
u(y)=
\begin{cases}
R_0 e^{iyM}a,&y>0,\\
-R_0 e^{iyM}\bar a,&y<0 .
\end{cases}
$$
Its derivatives through second order match since Re a_j=0 for j<=2. Its third derivative jump is -2i v. Thus P(1,-i partial_y)u=-2i A_4 v delta_0, without other singular terms. Fourier inversion in y (inverse factor 1/(2pi) for the nonunitary forward transform) gives a_0=u(0)=-2i S A_4 v. Since (1-exp(2pi i beta))^-1=(1+i cot(pi beta))/2,
$$
\boxed{h(x,0)=\frac{\cot(\pi\beta)}{(\beta)_3}\,x^\beta\mathsf S F.}\tag{G464c}
$$
Complementarity gives F^T h(x,0)=0. Since F^T S F>0 and (beta)_3!=0, cot(pi beta)=0. This proves G464a; h_y also vanishes on the ray at beta=3/2 by Re a_1=0. All gaps of this homogeneous full field vanish there as a CONSEQUENCE. The proof uses the full matrix P and remains valid when G461a is rational. No positivity of the angular profile elsewhere is implied by selection alone.

Conversely for any nonzero F in H_c^*, the only possible profile is
$$
\boxed{h_F(x,y)=-\frac83\operatorname{Re}\{R_0(xI+yM)_+^{3/2}\Pi_+(0,0,0,A_4^{-1}F)^T\}.}\tag{G464d}
$$
At beta=3/2, c=Pi_+(0,0,0,v)^T with v=-8 A_4^-1 F/3. Its traces and jump give exactly F x^-3/2 on Gamma; H²_loc follows from matching first derivatives and O(r^-1/2) Hessian. It is admissible iff h_F lies in H_c at every angle. This is a finite-dimensional force cone characterized by the exact angular inequalities; nonzero admissible F need not exist for every tensor/cone by this argument. The homogeneous extension is
$$
\langle P(D)h_F,V\rangle=\int_0^\infty F^T[V(s,0)-V(0)]s^{-3/2}\,ds.\tag{G464e}
$$
The integral converges for smooth compact tests and extends to compact H² tests by point-increment continuity. Both distributions agree away from zero and have degree -5/2, unlike any distribution supported at zero (degrees -2-j). Thus the extension is unique. This is a compensated distribution, not globally a positive measure.

## 174. Exact nonseparable two-gap tip and corrected face system (G465; stage 860)

Use a two-dimensional independent gap space, K=R_+², p_1=(xi_x²+xi_y²)², p_2=(xi_x²+xi_y²)(xi_x²+4xi_y²), and
$$
T=\begin{pmatrix}1&1\\1&2\end{pmatrix},\quad P_g(\xi)=T^{-T}\operatorname{diag}(p_1,p_2)T^{-1}.
$$
The Hessian tensor is positive by congruence, and the symbol is not a scalar quartic times a fixed matrix. For G430's isotropic g_* (unit rigidity) and G459's positive h_P,
$$
\boxed{g=T(g_*,8h_P)^T,\qquad P_g(D)g=(3,3)^T x^{-3/2}\,dx\otimes\delta_0(dy)}\tag{G465a}
$$
on the punctured plane. The diagonal reaction is (6,9)^T and T^-T(6,9)^T=(3,3)^T. Both gaps and reactions have the required signs; both distinct and repeated quartic roots occur. It can be represented as a constant positive bending tensor on three component fields by choosing two independent incidence gaps and a complementary common mean, with displayed gap energy and independent positive mean bending energy. This is a mathematically coupled local plate model, not an arbitrary uncoupled three-sheet realization or the global reference eigenfield. The G462 simple two-component shear model can be included; transfer of the local principal tip under full hardening still uses the stated lift.

Correct G457's general finite face transfer: on an open angular interval in the relative interior of face F of H_c, let U_F be an orthonormal basis of span F. Write Phi=U_F a and solve U_F^T M_beta(U_F a)=0 since the complementary reaction annihilates span F. Leading coefficient U_F^T P(n_theta)U_F>0 gives a first-order analytic system of dimension 4 dim F (zero face has no free amplitudes). Reconstruct unprojected reaction and check its dual sign and Phi in relint F. At endpoints match full Phi,Phi',Phi''; the last match follows from measure property and ellipticity. Remaining delta coefficient P(n_theta)[Phi'''] must be dual and complementary. Close the circle likewise. For prescribed endpoint angles the homogeneous matching matrix gives the kernel test (Gram determinant zero for a nontrivial amplitude, plus sign inequalities). Unknown endpoints are extra nonlinear variables. Infinite face switching and nonpolyhedral cones are not reduced to a finite determinant. G464 solves the one-reaction-ray case without any face itinerary.

## 175. General matrix one-ray penalty cell and conditional full spectral transfer (G466; stage 861)

Let h=h_F be admissible in G464d and use point penalty k |N V(0)|² with F in ran N^T (e.g. all weighted gaps at this site). Assume there exists b in H_c with F^T b>0, automatic for a nonzero dual force on a full-dimensional cone. Use fixed nondimensional units, full constant principal bending energy B_P, clamped local traces of h on a unit disk. Because h=0 on Gamma and h+V in H_c, F^T V>=0 on the ray. G464e gives nonnegative hard virtual work if N V(0)=0, so h is the unique hard local bending minimizer. The exact soft energy gain is
$$
E_h-E(k)=\sup_{V\in H^2_0(D_1;W),\,h+V\in H_c}
[-2T_F(V)-B_P[V]-k|NV(0)|²].
$$
Set R=k^-1/2 and V(x)=R^(3/2) Z(x/R). Exactly as G431 the gain equals R C(1/R), with C(L) the same supremum on D_L with k=1. These suprema increase by zero extension. They are uniformly finite: for q=F^T Z(0)>=0 and H=B_P[Z]^(1/2), apply G431b's affine-annihilating three-point estimate to F^T Z. Its Laplacian norm is at most |F| H/sqrt(c) by ellipticity and Parseval. The integral bound in G431 with c_0=sqrt(3/pi) gives
$$
-T_F(Z)\le 4\sqrt{c_0 |F| q H/\sqrt c}.
$$
Indeed the bound before minimizing is 4q/sqrt(l)+c_0||Delta(F^TZ)|| sqrt(l) for arbitrary l>0; q=0 follows by positivity. Since F=N^T f_0 for some f_0, q<=|f_0||NZ(0)|. Young's inequality bounds the gain uniformly by a finite constant times |F||f_0|/sqrt(c). For a positive lower bound take W=b(1-r²)_+² (polynomial inside disk and zero outside); put J=-T_F(W)>0, A=B_P[W]>0 and B=|NW(0)|²>0. All nonnegative multiples are feasible additions. Optimizing amplitude of W(x/l) gives gain J² l/(A+B l²), optimized at l=sqrt(A/B). Therefore
$$
\boxed{0<\frac{J²}{2\sqrt{AB}}\le C_\infty<\infty,\qquad E_h-E(k)\sim C_\infty k^{-1/2}.}\tag{G466a}
$$
If P=D_* times a dimensionless symbol, restore R=sqrt(D_*/k) and factor D_*^(3/2) with the correspondingly normalized C. This is the exact local bending exponent and variational coefficient, not an elementary evaluated constant. Concavity/derivative squeeze as in G432 gives the weighted reaction norm asymptotic sqrt(C_infty/2) k^(1/4).

For an actual normalized global simultaneous hard field z, suppose its full transverse field (after removal of a compatible affine part with zero gaps, if needed) has this full H² weak blow-up at an isolated interior site, with an exact pure membrane shear lift, no other local contacts beyond H_c, principal hypotheses of G462 and H_c having nonempty interior in the retained amplitude space. The G436 trial works componentwise: for any compact Z feasible for h+Z add epsilon times a nonnegative cutoff times an interior cone vector to absorb the uniform rescaled error (compact H² embedding); use transverse increment R^(3/2)Z(x/R) and cancel its actual averaged slip by the lift. The lift and gradient terms have norm O(R^(3/2)), so self-work O(R³) and fixed hard residual pairing o(R); bending and point terms are order R. The G-normalization tends to one. First take stiffness limit, then epsilon->0, then supremize over Z. Thus liminf sqrt(k)(d-lambda(k,k_t))>=C_infty uniformly along arbitrary shear sequences, with displayed normalization and actual blow-up. For subsequential blow-up only the corresponding stiffness subsequence is covered. This is a conditional global LOWER bound; no matching upper, actual global homogeneous blow-up existence, uniformity in count or solution of global placement is inferred.

## 176. Scope after G466 (stage 861)

G461–G466 correct the incompatible Hessian relaxation and unweighted matrix shear substitution, give exact compatible principal Fourier reduction, weighted rigid/shear shorting, full matrix slit solution including repeated roots, unilateral one-reaction-ray quantization and explicit force-to-field reconstruction, a coupled two-gap tip and general local square-root cell. G464 derives all full-field traces zero on the reaction ray rather than imposing all gaps closed. The reaction support (one ray) and homogeneity remain hypotheses. Arbitrary multiple/diffuse reaction supports, actual global blow-up existence, mixed membrane-bending principal systems, global matching upper coefficients, reference/folded Green/reaction benchmarks, general placement, design-dependent prestress, G179–G224 recovery and independent continuum audit remain open. No journal theorem changed. Symbolic checks were executed; no FE or full regression.


## 177. Angular reaction Green representation without a prescribed contact itinerary (G467; stage 862)

Retain the full compatible transverse space W and constant strongly elliptic symmetric matrix quartic P from G461–G464; use the actual closed convex contact cone H_c in W (restrict any imposed linear equalities first). For the physical transfer retain G462's principal hypotheses, fixed finite averaged two-component linear screw shear, prescribed G, and interior sites. The following homogeneous principal theorem itself needs no finite-ray, polyhedral-cone, active-face or isotropy assumption.

Fix 1<beta<2, sigma=2-beta, e_theta=(cos theta,sin theta). Every homogeneous punctured vector Radon reaction of degree beta-4 as a distribution can be written uniquely in polar measure coordinates
$$
d\mu(r,\theta)=r^{-1-\sigma}\,dr\,d\mathfrak f(\theta),
$$
where mathfrak f is a finite W-valued measure on the circle. Indeed on a compact annulus the measure is finite, and the change to log r converts the radial homogeneity into translation invariance after multiplying by r^sigma. Uniqueness of Lebesgue measure in that variable gives the product. For a dual-valued reaction the angular measure is H_c^*-valued (polar density in H_c^* relative to its total variation). Its full homogeneous extension on compact smooth tests is
$$
\boxed{T_{\mathfrak f}(V)=
\int_{\mathbb S^1}\int_0^\infty
d\mathfrak f(\theta)^T[V(r e_\theta)-V(0)]\,r^{-1-\sigma}dr.}\tag{G467a}
$$
This is also continuous on H² tests with any fixed compact support, by G449's point-increment bound (or any Hölder exponent strictly between sigma and 1). Near infinity the constant subtraction is integrable. The unique homogeneous extension follows because degree beta-4 is strictly between -3 and -2, not the degree of a point-supported distribution.

For each theta rotate the physical coordinates by theta: x'=x dot e_theta, y'=x dot (-sin theta,cos theta), and form M_theta,Pi_theta,A4_theta of G463 for the rotated quartic. Define the angular response operator K_beta(phi,theta):W->W by evaluating the following homogeneous function at x=e_phi:
$$
\boxed{H_{\beta,\theta,F}(x)=
\operatorname{Re}\left\{R_0(x'I+y'M_\theta)_+^\beta
\frac{2\Pi_\theta(0,0,0,A_{4,\theta}^{-1}F)^T}
{(\beta)_3(1-e^{2\pi i\beta})}\right\}.}\tag{G467b}
$$
The slit phase and falling factorial are as in G463. The proof of G464 before imposing complementarity shows that H has matching traces through second order on this ray and exactly the line reaction F r^{beta-3}dr. It belongs to H²_loc, including at the origin. Its full source is G467a for the single atom F delta_theta by homogeneity. These formulas remain valid at repeated roots by holomorphic matrix calculus; the projectors and their derivatives in the rotation parameter are controlled on compact sets by a separating resolvent contour locally in theta. On the unit circle the function and first two angular derivatives are uniformly bounded in theta for fixed beta and P: on either side use the holomorphic formula and its finite one-sided traces, and compactness of the rotated coefficients. The same bounds give a uniform H²(B_R) bound for each unit F, since the radial Hessian behaves as O(r^{beta-2}).

It follows that the general homogeneous response is exactly
$$
\boxed{\Phi(\phi)=\int_{\mathbb S^1}K_\beta(\phi,\theta)d\mathfrak f(\theta),\qquad h(r,\phi)=r^\beta\Phi(\phi).}\tag{G467c}
$$
The integral is a bounded H²_loc superposition, satisfies the distributional equation by testing and Fubini, and has a continuous angular profile. Uniqueness: subtract two homogeneous solutions with the same punctured reaction. Their full fourth-order distribution is supported at zero and homogeneous of degree beta-4, hence zero. Elliptic regularity makes the difference smooth at zero, where a noninteger homogeneous smooth function of degree in (1,2) must vanish (Taylor expansion). This proves completeness, not simply a construction of some profiles. This is an analytical matrix-function/measure-integral representation, not an elementary solution of the unknown reaction measure.

The exact general contact classification is therefore the following nonlinear spectral feasibility condition in beta and a finite nonzero angular measure:
$$
\boxed{\begin{gathered}
d\mathfrak f\in H_c^*,\qquad K_\beta\mathfrak f(\phi)\in H_c\quad\forall\phi,\\
\int_{\mathbb S^1}(K_\beta\mathfrak f)^T\,d\mathfrak f=0.
\end{gathered}}\tag{G467d}
$$
Since the integrand pairing with the polar density is nonnegative, the single integral equality is equivalent to complementarity almost everywhere with respect to the measure. Conversely these conditions and G467c imply the full punctured homogeneous contact system. The normalized measure can be taken to have total variation one, since the equations are positively homogeneous. No reciprocity of the angular inverse at a fixed beta for general anisotropy is assumed. The kernel's diagonal is exactly cot(pi beta) S_theta/(beta)_3 by G464c. In the case of J distinct finite reaction directions the trace system is a block matrix with entries K_beta(theta_i,theta_j); the global angular sign condition and componentwise complementary forces still must be checked. Unknown directions are additional variables, not prescribed by the theorem. Diffuse and singular angular measures are included without a finite face enumeration. The actual global existence of a homogeneous blow-up remains a separate problem.

## 178. Closed isotropic matrix angular kernel and general interaction restrictions (G468; stage 863)

For the important subclass P(xi)=D |xi|^4 with any constant symmetric positive definite component stiffness matrix D, write a=beta-1 in (0,1), sigma=1-a. The angular operator is D (partial_theta²+beta²)(partial_theta²+sigma²). With circular angular distance t in [0,pi], define
$$
\boxed{G_\beta(t)=
\frac{\cos[\sigma(\pi-t)]/\sigma+\cos[\beta(\pi-t)]/\beta}
{8a\sin(\pi a)},\qquad
K_\beta(\phi,\theta)=G_\beta(t)D^{-1}.}\tag{G468a}
$$
Proof: the periodic Green function of partial_theta²+b² is cos[b(pi-t)]/(2b sin(pi b)) for noninteger b, verified by periodicity and unit first derivative jump. Partial fractions for the two factors, with beta²-sigma²=4a and sin(pi beta)=-sin(pi sigma), yield G468a. Alternatively its first two derivatives match across zero, and its third derivative jump is one. In particular
$$
G_\beta(\pi)=\frac{1}{4a\beta\sigma\sin(\pi a)}>0,\qquad
\frac{G_\beta(0)}{G_\beta(\pi)}=\cos(\pi\beta)=-\cos(\pi a).
\tag{G468b}
$$
For a scalar or vector finite angular measure define f_n=int exp(-in theta)dmathfrak f(theta). The exact integrated complementarity from G467d becomes
$$
\boxed{\sum_{n\in\mathbb Z}
\frac{f_n^*D^{-1}f_n}{(\beta²-n²)(\sigma²-n²)}=0.}\tag{G468c}
$$
The common 1/(2pi) cancels; the series converges absolutely by bounded measure Fourier coefficients and O(n^-4). Only n=+/-1 have negative denominator. Thus every nonzero complementary reaction has nonzero first angular moment; a vector measure invariant under theta->theta+pi is impossible. The force vector can differ on opposite rays, which is not excluded by this condition.

Assume additionally that the dual cone is acute in the D^-1 metric, i.e. F^TD^-1 H>=0 for all F,H in H_c^*. Then no nonzero complementary profile has beta>3/2. Indeed for a>1/2 the numerator of G468a, written as C(u)=cos(sigma u)/sigma+cos(beta u)/beta for u=pi-t, has derivative -2 sin u cos(a u). Its minimum on [0,pi] occurs at u=pi/(2a), where C=sin(u)(1/sigma-1/beta)>0. Thus the complementarity double integral is strictly positive: the vector measure has nonzero total force when the cone is full dimensional, and all metric products are nonnegative. At a=1/2, G_beta(0)=0 and G_beta(t)>0 for t>0 (the same derivative argument). Equality then forces metric orthogonality of forces on distinct directions. More precisely write f(theta)=dmathfrak f/d|mathfrak f|; the double integral of the nonnegative kernel times f(phi)^TD^-1 f(theta) is zero, so the integrated forces of any disjoint angular Borel sets are orthogonal. Any positive-mass set has nonzero force because an interior cone vector pairs strictly positively with all unit dual vectors. There can therefore be at most dim W positive-mass disjoint angular sets: the measure is a finite sum of at most dim W atoms with pairwise D^-1 orthogonal forces. Conversely such atoms give complementarity; the actual cone sign still must be checked (it holds for independent nonnegative components with diagonal D). This is a general reaction-topology restriction within the stated acute metric class, not an assertion that the physical gap compliance of an arbitrary graph is acute.

## 179. Exact two-opposite-ray solution and continuous range of exponents (G469; stage 864)

Consider TWO independent scalar gap inequalities g_1,g_2>=0 with isotropic matrix bending P_g(xi)=S^-1 |xi|^4, S a symmetric positive definite 2 by 2 compliance matrix. More generally S=L D^-1 L^T for two independent gaps of uncoupled isotropic plates and full component D>0. Put rho=S_12/sqrt(S_11 S_22) in (-1,1). Seek positive reactions f_1 e_1 and f_2 e_2 on two opposite rays theta=0 and pi, respectively, and no other reaction. Here e_1,e_2 denote the gap coordinate unit vectors, not angular directions. G468b gives the two necessary complementary trace equations
$$
\begin{pmatrix}
S_{11}G_\beta(0)&S_{12}G_\beta(\pi)\\
S_{12}G_\beta(\pi)&S_{22}G_\beta(0)
\end{pmatrix}
\binom{f_1}{f_2}=0.
$$
For positive forces, they are solved by
$$
\boxed{
\cos(\pi\beta)=-\rho,\qquad
\beta=1+\frac{\arccos\rho}{\pi},\qquad
f_1\sqrt{S_{11}}=f_2\sqrt{S_{22}}>0.}\tag{G469a}
$$
For rho=0 the trace equations give beta=3/2 but do not constrain the positive force ratio; the displayed equal normalized amplitude remains one admissible choice. For rho!=0 the ratio is necessary.

The GLOBAL sign of the angular profile is not merely assumed. For the common normalized amplitude one, the gap profile is
$$
\Phi_1(\theta)=\sqrt{S_{11}}\,[G_\beta(t)+\rho G_\beta(\pi-t)],\quad
\Phi_2(\theta)=\sqrt{S_{22}}\,[G_\beta(\pi-t)+\rho G_\beta(t)]
$$
where t is the angular distance to the first ray. Substituting rho=cos(pi a) in G468a gives the exact closed identity
$$
G_\beta(t)+\rho G_\beta(\pi-t)=
H_a(t):=\frac{\sin[(1-a)t]/(1-a)-\sin[(1+a)t]/(1+a)}{8a}.
\tag{G469b}
$$
Now H_a(0)=0 and H_a'(t)=sin(t)sin(a t)/(4a)>0 for 0<t<pi. Hence gap 1 vanishes only on its own reaction ray, and gap 2 only on the opposite ray. Both are positive everywhere else; both contact reactions have the correct sign. This proves sufficiency, including H²_loc and complementarity, via G467. The two-ray ansatz is a solved class, not a claim that arbitrary reactions are opposite. For rho=0 arbitrary positive amplitudes work by decoupling. For arbitrary SPD S with equal diagonal and correlation rho chosen in (-1,1), this realizes EVERY beta in (1,2) in a coupled two-gap local model. Consequently there is no universal 3/2 law for general vector contact. The sign of cross compliance determines whether this class is below, at or above 3/2. No change in the linear spring law is involved.

## 180. Uncoupled three-plate realization and exact finite averaged shear compatibility (G470; stage 865)

For three independent parallel identical Kirchhoff–Love plates with unit isotropic bending rigidity and two successive initially touching frictionless interfaces, take full field w in R³, D=I and
$$
L=\begin{pmatrix}1&-1&0\\0&1&-1\end{pmatrix},
\qquad S=LL^T=\begin{pmatrix}2&-1\\-1&2\end{pmatrix}.
$$
The opposite signs of the shared middle plate in successive gaps are essential; both inequalities Lw>=0 have the consistent through-thickness ordering. The physical common chart is interior to all sheets. No cross-component constitutive bending coupling is needed. G469 gives rho=-1/2, beta=5/3. In full fields set
$$
\boxed{
w(r,\theta)=r^{5/3}L^T
\binom{G_{5/3}(t)}{G_{5/3}(\pi-t)},\qquad
Lw=r^{5/3}\binom{2H_{2/3}(t)}{2H_{2/3}(\pi-t)}.}\tag{G470a}
$$
The source is L^T e_1 on the first ray and L^T e_2 on the opposite ray, each times r^{-4/3}dr. Thus total reaction mass near the central point is infinite with tail order R^-1/3, and both gaps vanish at the point. Unit rigidities and unit reaction amplitudes are a normalization. Unequal positive sheet rigidities D_a yield
$$
\rho=-\frac{D_2^{-1}}{\sqrt{(D_1^{-1}+D_2^{-1})(D_2^{-1}+D_3^{-1})}},
\quad
\beta=1+\frac{\arccos\rho}{\pi}\in(3/2,2).
$$
This is a genuine uncoupled local bending model with physical gap signs; it is NOT a computed normalized global free-edge column eigenfield or a claim that the two-plate reference has this exponent. Its clamped local boundary data can be chosen from w, with hard point gap constraints as in G471.

The simple linear screw shear can be included without changing the leading principal exponent under an exact finite-port lift. State that lift precisely. Let B_s be the actual bounded membrane observation, E_s the raw bending slip (here no mixed principal energy), and let the permitted pure membrane subspace preserve every normal observation and contact constraint. For the fixed layout:
$$
\boxed{\operatorname{ran}E_s\subset\operatorname{ran}B_s
\ \Longleftrightarrow\ \ker B_s^*\subset\ker E_s^*.}\tag{G470b}
$$
The finite observation ranges are closed. Choose a bounded right inverse J of B_s on its actual range (e.g. minimum reference membrane norm via the finite Gram pseudoinverse). Then J E_s cancels the slip exactly for any transverse increment; ||J E_s w||_{H¹}<=C||E_s w||<=C'||grad w||_2 for fixed L² footprints and fixed signed eccentricities. For a common-chart parallel tree of component interfaces with freely admissible compactly supported membrane variations and constant signed eccentricities per interface, the range condition for compact transverse increments follows constructively: root the tree, prescribe the root membrane variation zero, and recursively prescribe the membrane difference across each edge to equal its signed slope target. The fields are H¹ and compactly supported when the transverse increment is compactly supported. This establishes range inclusion for these increments, including any fixed number of averaged screws on each edge. To estimate the cost use the bounded finite-port right inverse, NOT the norm of the pointwise recursive slope field (which may be of principal Hessian order). On a graph with cycles the analogous pointwise construction requires signed slope targets to sum to zero around every cycle; it is a sufficient test, not a necessary condition for the actual averaged observations. The exact range criterion is G470b, with E_s restricted to the increments of interest if appropriate. On folded/inclined interfaces or different charts/eccentricities, check the actual normal-invisible subspace and port ranges. All constants are fixed-layout, not uniform in count or shrinking footprints.

For the three-plate chain under these conditions, hardening both shear directions does not prevent the local comparison variations. The proof preserves normal gaps and all weighted slips exactly, including for anisotropic positive semidefinite K_t, using the weighted identity G462 for general finite stiffness. For the physical full local patch with membrane energy the exact leading cell requires the membrane energy to be lower order under the lift and compatible boundary data; it is not asserted that the membrane energy vanishes. The global transfer in G472 explicitly accounts for it.

## 181. Exact arbitrary angular reaction penalty exponent with explicit bounds (G471; stage 866)

Let h be any nonzero admissible homogeneous field from G467 of degree beta in (1,2), with nonzero dual angular measure mathfrak f, total vector F=int dmathfrak f, M=|mathfrak f|(S¹), sigma=2-beta. Assume H_c is full-dimensional in retained W and N is the weighted normal point observation, with F=N^T f_0 for some f_0. In particular all constrained interface gaps can be observed at the central point. Use a unit disk with clamped transverse trace of h, constant principal bending B_P with ellipticity P(xi)>=c |xi|^4 I, no factor 1/2, nondimensional units. Because h(0)=0 and h+V in H_c, the scalar F^T V(0) is nonnegative, and f(theta)^T V(r e_theta)>=0 for |mathfrak f|-almost every theta and all r>0 by complementarity of h. Thus T_mathfrak f(V)>=0 for every hard-feasible V with NV(0)=0. The unique hard bending minimizer is h. The soft bending gain is exactly the supremum of -2T(V)-B_P[V]-k|NV(0)|² over compact clamped disk increments with h+V feasible. Under R=k^-1/2, V(x)=R^beta Z(x/R), each term scales as R^(2beta-2), so
$$
E_h-E(k)=k^{-(\beta-1)}\mathcal C(\sqrt k)
$$
where C(L) is the same supremum with k=1 on disk of radius L. It is nondecreasing by zero extension.

Here is a uniform explicit upper bound independent of support radius and reaction topology. Put Q=F^T Z(0)>=0, H=sqrt(B_P[Z]), n=|NZ(0)|. For the scalar function f(theta)^T Z on each ray use G431b at s=t l with outer value at l nonnegative. After integration in r and angle, using |f(theta)|=1 relative to total variation,
$$
-T_{\mathfrak f}(Z)
\le A_\sigma Q l^{-\sigma}
+B_\sigma H l^{1-\sigma},\qquad
A_\sigma=\frac1{\sigma(1-\sigma)},\quad
B_\sigma=\frac{M}{\sqrt c}\frac{\sqrt{1+1/(1-\sigma)}}{\sqrt{4\pi}(1-\sigma)} .
$$
Indeed the inner interpolation error is <=l H/sqrt(c) sqrt(t(1-t) entropy(t)/(4pi)); use entropy(t)<=t(1-log t), then Jensen with density (1-sigma)t^-sigma on (0,1). The q term inside l integrates to q l^-sigma/(1-sigma) and the tail to q l^-sigma/sigma. These estimates also handle zero Q or H by limits. Minimize over l: for positive Q,H use l=sigma A_sigma Q/[(1-sigma)B_sigma H]. Since Q<=|f_0| n, this gives -T<=C_* n^(1-sigma) H^sigma with
$$
C_*=\frac{(A_\sigma|f_0|)^{1-\sigma} B_\sigma^\sigma}
{\sigma^\sigma(1-\sigma)^{1-\sigma}}.
$$
Because n^(1-sigma)H^sigma<=sqrt(n²+H²), maximizing 2 C_* sqrt(n²+H²)-n²-H² gives C(L)<=C_*².

For an explicit positive lower bound choose b in int H_c, W=b psi(|x|) with psi=(1-r²)^2 inside unit disk and zero outside. Set A=B_P[W]>0, B=|Nb|²>0 (F^Tb>0 implies B>0), J=-T(W). The radial integral gives
$$
J=F^Tb\,\frac8{\sigma(2-\sigma)(4-\sigma)}.
$$
Use nonnegative multiples of W(x/l), feasible by conic addition. Optimize the amplitude to get J² l^(2-2sigma)/(A+B l²), then choose l²=(1-sigma)A/(sigma B). Consequently
$$
\boxed{0<J²\sigma^\sigma(1-\sigma)^{1-\sigma} A^{-\sigma} B^{\sigma-1}
\le \mathcal C_\infty\le C_*²<\infty.}\tag{G471a}
$$
The bump fits sufficiently large disks. Thus for EVERY admissible homogeneous angular reaction in this class,
$$
\boxed{
E_h-E(k)\sim\mathcal C_\infty k^{-(\beta-1)},\qquad
|kNV_k(0)|\sim\sqrt{(\beta-1)\mathcal C_\infty}\, k^{(2-\beta)/2}.}\tag{G471b}
$$
The second follows from the one-sided derivative squeeze for the concave minimized energy: slopes are the squared normal observation of the unique soft minimizer; compare finite differences at (1+epsilon)k and (1-epsilon)k and then let epsilon->0. Existence/uniqueness on finite disks follow by coercivity on H²_0 and convex closed feasibility. The coefficient is an exact variational cell constant with explicit bounds, not asserted elementary. With P=D_* times a dimensionless symbol and fixed normalized h, restore R=sqrt(D_*/k), multiplying the deficit coefficient by D_*^beta. For beta=3/2 this reduces to the G466 exponent. For G470's identical stack beta=5/3, the local bending deficit is proportional to k^-2/3 and the weighted point reaction grows as k^1/6. With general two-gap rho the exponent of the local energy deficit is arccos(rho)/pi. These are local bending energy results, not unconditional global critical-load equivalents.

## 182. Conditional full-field transfer and remaining scope (G472; stage 867)

Take a fixed finite interior normal/shear layout, an actual normalized simultaneous hard global critical field z (G[z]=1,B[z]=d), prescribed G, full principal assumptions of G462, and an isolated site or coincident group of normal observations N. Suppose after removal of a compatible affine part with zero gaps, its full transverse field has a nonzero weak H²_loc homogeneous blow-up h of degree beta in (1,2) with the punctured contact system of G467, and the actual pure membrane lift of G470b exists on the relevant variations. Assume the local contact cone has nonempty interior in the retained amplitude space and no other local contact constraints than those used in the cell. Suppose F in ran N^T as in G471. For any compact feasible cell trial Z, add epsilon times a nonnegative cutoff times an interior cone vector to absorb the uniform difference between the rescaled z and h on its support (compact embedding). The scaled increment R^beta Z(x/R) has Hessian norm O(R^(beta-1)), gradient norm O(R^beta), and weighted point observation R^beta NZ(0). Its averaged slip is O(R^beta); use the bounded finite-port membrane right inverse, whose H¹ cost is O(R^beta), preserving all normals/contact and exactly cancelling shear. The geometric, membrane and lower-order self-works are O(R^(2beta)); cross works against the fixed hard field are O(R^beta)=o(R^(2beta-2)) since beta<2. The principal hard cross work divided by R^(2beta-2) converges by weak H²_loc blow-up; normal spring cross work is zero at the hard point; bending self-work is exact to leading order. G normalization tends to one. With R=k^-1/2, take the limit, then epsilon->0, then supremize over compact cell trials:
$$
\boxed{\liminf_{k\to\infty} k^{\beta-1}[d-\lambda(k,k_t)]\ge\mathcal C_\infty.}\tag{G472a}
$$
This holds along arbitrary shear sequences, including already-hard shear, because the variation has zero slip. Along only a subsequential blow-up it holds on the corresponding stiffness subsequence. Distinct disjoint sites of the same normalized z permit adding the compact trials: if exponents differ, the slowest decay dominates the leading lower order, with coefficients adding for sites having that exponent. The global lift can be applied to the total transverse increment; its lower-order cost remains negligible for finitely many sites. Do not assume any global matching upper bound, any particular blow-up in the actual two-sheet reference, or independence of cell amplitudes of different global eigenfields.

G467–G472 solve the homogeneous principal representation and exact feasibility criterion with general angular measures, derive the scalar-times-matrix kernel and acute-metric topology restriction, solve the two-opposite-ray class and give a physical uncoupled three-sheet local exponent 5/3, prove the exact finite-port shear compatibility criterion and general homogeneous penalty exponent, and transfer a conditional lower coefficient to full buckling. They do NOT solve unknown beta/measure for every anisotropic tensor, prove global blow-up existence/homogeneity, establish matching global upper coefficients, cover mixed principal membrane-bending systems without new analysis, or provide count-uniform estimates for changing layouts. Reference free longitudinal edges and positive interior clearance are unchanged; no journal theorem scope is changed. The actual reference/folded Green/reaction benchmarks, general placement, design-dependent prestress, G179–G224 recovery and independent continuum audit remain open. The new small symbolic script was executed; no FE, full regression or experiment.


## 183. Necessity of opposite reaction directions for two interacting gaps (G473; stage 868)

Use G468's isotropic spatial symbol with two independent nonnegative gap components and SPD compliance S. Suppose each gap has exactly one positive angular reaction atom, at angles theta_1,theta_2, and there are no other reactions. This section removes the prescribed opposite-direction hypothesis from G469 WITHIN this two-atom class. Write rho=S_12/sqrt(S_11 S_22), t in [0,pi] for angular separation, a=beta-1 in (0,1). If rho=0 the gaps decouple and each forces beta=3/2, with arbitrary directions and positive amplitudes. Suppose rho!=0.

For distinct directions the vanishing complementary traces are
$$
S_{11}f_1 G_\beta(0)+S_{12}f_2G_\beta(t)=0,\quad
S_{22}f_2 G_\beta(0)+S_{12}f_1G_\beta(t)=0 .
$$
Each gap is differentiable and nonnegative on the circle, so its derivative at its own zero is zero. Since the self-kernel derivative is zero, if 0<t<pi, cross interaction forces G_beta'(t)=0. The exact derivative from G468a is
$$
G_\beta'(t)=\frac{\sin t\,\cos[a(\pi-t)]}{4a\sin(\pi a)}.
$$
For a<=1/2 there is no interior zero. For a>1/2 the only interior zero t_*=pi-pi/(2a) is a strict minimum, with 0<G_beta(t_*)<G_beta(0), as established by the sign calculation of G468. The determinant of the trace equations would then require |rho|=G_beta(0)/G_beta(t_*)>1, contradicting SPD. Therefore
$$
\boxed{\rho\ne0,\ \theta_1\ne\theta_2\ \Longrightarrow\ 
\theta_2=\theta_1+\pi\pmod{2\pi},\quad
\beta=1+\arccos(\rho)/\pi.}\tag{G473}
$$
Sufficiency, force ratio and global gap signs are exactly G469. If both atoms have the same direction, G464 gives beta=3/2; equivalently the kernel is nonnegative, vanishing only at zero, and the profile is admissible precisely when S(f_1,f_2)^T is componentwise nonnegative. This classifies all configurations of exactly one positive atom per gap for two interacting isotropic gaps, including the coincident and decoupled cases. It does not exclude additional atoms or diffuse reactions in the true global field, nor assert opposite directions for general anisotropy.

## 184. Bipartite compliance theorem and exact arbitrary-length plate chain (G474; stage 869)

Take q independent nonnegative gaps with isotropic spatial bending and SPD compliance S. Let H=diag(S_ii), and suppose S_ij<=0 for i!=j and the graph of its nonzero off-diagonal entries is connected and bipartite (q=1 allowed). Put
$$
C=I-H^{-1/2}S H^{-1/2}.
$$
C is real symmetric entrywise nonnegative with zero diagonal, and its largest eigenvalue r_C satisfies 0<=r_C<1 by SPD. A positive eigenvector v for r_C exists: maximize the Rayleigh quotient on the sphere and replace a maximizer by its componentwise absolute value, which cannot reduce the quotient; connectivity and the eigen-equation exclude zero entries. For q=1 take v=1. The positive eigenvector is unique up to scaling in the connected case: for two positive eigenvectors at r_C, subtract the largest nonnegative multiple of one from the other that leaves a nonnegative vector, which has a zero entry; connectivity forces that difference to vanish. Any strictly positive eigenvector has eigenvalue r_C by orthogonality to v.

Assign one reaction ray to each gap, with opposite directions for the two color classes, and strictly positive force f_i at gap i on its assigned ray. The complementary trace equations reduce exactly to
$$
[\cos(\pi\beta)I-C]H^{1/2}f=0 .
$$
Consequently the unique subquadratic exponent in this class and the positive force vector are
$$
\boxed{\beta=2-\frac{\arccos r_C}{\pi},\qquad f=H^{-1/2}v.}\tag{G474a}
$$
Overall positive amplitude is arbitrary. To establish sufficiency rather than only a determinant condition, put a=beta-1, so cos(pi a)=-r_C. For t the angular distance to gap i's own ray, its profile is
$$
\Phi_i(t)=S_{ii} f_i[G_\beta(t)-r_C G_\beta(\pi-t)]
=S_{ii}f_i H_a(t),
$$
using G469b; H_a(0)=0 and H_a'(t)=sin(t)sin(at)/(4a)>0 for 0<t<pi. All gaps are strictly positive away from their respective ray, and all reactions are complementary with the correct sign. This is a closed spectral formula on a general bipartite compliance graph; it is not a classification of arbitrary angular arrangements. A disconnected graph may be treated blockwise; a common beta across simultaneously active blocks requires matching their selected eigenvalues. The actual compliance of arbitrary cyclic/folded interfaces need not satisfy this sign or independent-gap hypothesis.

For m>=2 independent parallel identical isotropic Kirchhoff–Love sheets of unit rigidity, with consistent through-thickness ordering and m-1 successive gap inequalities, L_i=e_i^T-e_{i+1}^T and S=LL^T=tridiag(-1,2,-1). Then C has off-diagonal neighbor entries 1/2. For v_i=sin(i pi/m), i=1,...,m-1, the sine addition identity gives C v=cos(pi/m)v, with v_0=v_m=0. Positivity identifies this as the largest eigenvalue. In particular
$$
\boxed{\beta_m=2-1/m,\quad f_i=c_1\sin(i\pi/m),\quad c_1>0.}\tag{G474b}
$$
The full sheet field is w=r^beta L^T q(theta), where q_i(theta)=f_i G_beta(dist(theta,theta_i)) and theta_i alternate between 0 and pi. For unequal positive sheet rigidities D_a replace S by L diag(D_a^-1)L^T and w by r^beta diag(D_a^-1)L^T q; G474a still applies. These are exact local principal fields for uncoupled physical plate stacks, with clamped outer traces chosen from the field, not computed global free-edge column eigenfields. At the central point observing all successive gaps ensures F in ran N^T in G471; the fixed finite tree shear lift of G470 applies to compact variations with consistent signed offsets. Keep the two simple averaged linear shear components and actual normal point observations, not point membrane or point slope ports.

G471 now gives local bending deficit of order k_n^-(1-1/m), weighted force of order k_n^(1/(2m)), and weighted opening of order k_n^(-1+1/(2m)), with the exact positive variational coefficient of that theorem and force coefficient sqrt((1-1/m) C_infty). The m=2,3 cases reproduce 3/2,5/3. Each statement fixes m; as m grows the constants and principal profile may change without a uniform bound. The limit m->infinity does not establish a continuum-stack limit.

## 185. Hard-field growth and pressure-tail control of the full residual (G475; stage 870)

We now derive a matching GLOBAL upper order under explicit mechanical and spectral conditions, without assuming the soft field has a homogeneous blow-up or that its active set agrees with the hard field. This complements rather than replaces G419 and G433.

Use the G401 fixed-layout full field V, weakly closed convex homogeneous contact cone H, bounded nonnegative elastic B, compact nonnegative prescribed G, bounded finite normal and averaged shear ports C_n,C_t, and positive finite simultaneous hard ceiling d. Use the already-hard-shear problem X=H intersect ker C_t, G[u]=1, normal penalty k||C_nu||²; Q_d=B-dG. Let Z be its simultaneous hard normalized minimizer set. Assume the following physical local conditions; they are satisfied at the level of compatible variations for common-chart parallel independent gaps with all participating gap values observed at each site and the G470 finite-port shear lift, but their required hard growth must still be proved for the actual eigenfields.

There are finitely many disjoint strictly interior disks around normal sites p_i, all nonzero normal observations are gap values there, and in each disk the local gap field g_i is a bounded linear restriction of the full field into H²(disk;E_i). E_i is a finite-dimensional compatible gap space and local contact is a fixed full-dimensional closed convex cone K_i in E_i. Assume each site's weighted normal rows control the norm of the local gap value in E_i, in particular g_i(z)(p_i)=0 for z in Z and |g_i(u)(p_i)|<=C||C_nu||. Lineality may first be removed from the local gap coordinates if unobserved, provided it has no contact effect. Assume a bounded local gap lift for compact H² tests, restoring zero shear by a bounded pure membrane normal-invisible contact-lineality lift as in G470/G412. For tests supported in the disk it changes the corresponding gap by the test and has no effect on other contact regions or normal sites. Thus cutting the gap out with a smooth cutoff 0<=chi_i<=1 (equal to one on a smaller disk) preserves contact, and the remaining field is hard-normal and hard-shear admissible. For common parallel independent or compatible graph gaps this transverse lift is a constant right inverse of the actual gap map (not the invalid energy-minimizing Hessian reconstruction of G455); impose support compatibility. The local residual functional T_{z,i} of a lifted test is Q_d(z,lift(test)), bounded in H². Assume the lift cost of its shear correction is bounded by the local gradient/L² norms; no count-uniform constant is assumed.

On the punctured disk T_{z,i} is a positive K_i^*-valued Radon measure mu_{z,i} by positive variations and a spanning set of cone directions, and is complementary to g_i(z): use both signs of a compact variation proportional to g_i(z), bounded scalar factors preserve the cone, and approximate in H². For a fixed 0<sigma<1 put beta=2-sigma. Assume uniformly over z in Z, sites i, and sufficiently small R,
$$
\sup_{B_R(p_i)}|g_i(z)|\le C R^\beta,\qquad
|\mu_{z,i}|(\{R<|x-p_i|<R_0\})\le C R^{-\sigma}.
\tag{G475a}
$$
These are hypotheses on actual hard fields, not guessed pressure or contact shape. A sufficient local source of both bounds is a uniform full transverse Hessian growth estimate ||D²w_z||_{B_R}<=C R^(beta-1) under the constant principal and lower-order/lift assumptions of G462 and the compatible compact variations just specified. The scaled affine Poincare and dyadic gradient-average argument of G420 gives an affine first-order expansion with error O(R^beta). The hard gap is zero at the site; because K_i is full-dimensional and the gap has its values in K_i, its affine derivative belongs to the lineality of K_i (use both signs of each direction); remove any lineality as above. For the pointed contact coordinates the derivative is zero. On each annulus test with a radial nonnegative cutoff times an interior cone vector, whose pairing with unit dual vectors is bounded below. Its Hessian norm is O(1/R), gradient norm O(1). The principal residual work is O(R^(beta-2)), and bounded lower-order/lift work O(1). Sum dyadic annuli to R_0. Thus the growth estimate implies G475a for these contact coordinates. In particular an actual full weak H²_loc blow-up of degree beta after a compatible affine part, along ALL small scales with uniform bounds in z, supplies this growth estimate; a single subsequence alone does not.

By the weighted moment for any gamma in (sigma,1), obtained by summing dyadic pressure tails, G421's compensation proof componentwise gives for compact tests
$$
T_{z,i}(v)=a_{z,i}^Tv(p_i)+
\int [v(x)-\chi_i(x)v(p_i)]^T\,d\mu_{z,i}(x).
$$
Here a_{z,i} is the vector functional evaluated on chi_i times constant vectors and is uniformly bounded on bounded Z. There is no independent point dipole: the shrinking cutoff test with zero point value converges weakly to zero in H² as in G421. For any u in X, cutting off chi_i g_i(u) by the compatible lifts gives a remainder h in the simultaneous hard cone. Hard stationarity Q_d(z,h)>=0 follows from Q_d[z+t h]>=0 for t>=0 and Q_d[z]=0, since Q_d is nonnegative on the simultaneous hard cone even without normalization. Thus
$$
Q_d(z,u-z)\ge\sum_i T_{z,i}(\chi_i g_i(u)).
$$
The compensation integral outside a smaller disk of radius R (on the support of chi_i) is bounded below by -C r R^-sigma, where r=||C_nu||, since the nonnegative cutoff times g_i(u) pairs nonnegatively with mu. Inside the small disk the term with g_i(z) vanishes by complementarity, so only v=g_i(u-z) minus its point value matters.

Write H_0=||u-z|| in the full reference Hilbert norm. For the local vector v on B_R, choose affine slope A equal to the average gradient. Scaled H² Sobolev embedding with exponent gamma and affine Poincare give
$$
|v(x)-v(p_i)-A(x-p_i)|\le C R H_0(|x-p_i|/R)^\gamma
$$
for |x-p_i|<=R/2 (use the corresponding estimate on B_R for endpoints). For every unit dual direction F in K_i^*, evaluate F^T g_i(u)>=0 at p_i+/- (R/2)e for an arbitrary unit spatial e. Since |g_i(z)|<=C R^beta and |v(p_i)|<=C r, the two inequalities imply
$$
|F^T A e|\le C(r/R+R^{\beta-1}+H_0).
$$
Thus the negative part of the compensated integrand for such F at distance s<=R/2 is at most C(r+R^beta+RH_0)(s/R)^gamma. The measure polar density is a unit dual direction, and the integral of (s/R)^gamma over this inner disk is <=C R^-sigma by dyadic summation using gamma>sigma. The outer bound already covers the other annuli. Include the bounded point coefficients. This proves the full residual estimate
$$
\boxed{-Q_d(z,u-z)\le C\big[r R^{-\sigma}
+H_0 R^{1-\sigma}+R^{\beta-\sigma}\big]}\tag{G475b}
$$
for every small R, uniformly on Z. No assumption on the shape, sign of an unconstrained increment, or measure homogeneity is needed. The estimate uses the actual soft feasible gap to control the affine slope of the difference; it does not incorrectly assume that the difference itself is nonnegative off the hard contact set. If the observations leave a relevant contact gap unobserved at the site, or no such contact-preserving cutoff lift exists, this theorem cannot be applied without new analysis.

## 186. A global second-order spectral criterion, including multiple critical modes (G476; stage 871)

The term H_0 in G475b must be absorbed in a genuine second-order spectral estimate; merely using hard stationarity would be insufficient. Here is a sufficient criterion that retains the entire critical set without assuming a unique mode.

In addition to G401's coercivity on H assume on the ambient linear space of hard-shear fields that
$$
B[v]+\|C_n v\|²+\|R_f v\|²\ge c_0\|v\|²
$$
for a finite-rank bounded rigid stabilization R_f. This follows for ordinary coercive elastic forms modulo a finite elastic kernel with its Korn/Poincare gap; it is a separate ambient hypothesis and does NOT remove physical relative rigid degrees of freedom from the energy. Let Z be the simultaneous hard normalized minimizer set. It is strongly compact: bounded by G401, weak subsequences preserve hard feasibility and G=1; lower semicontinuity and the hard minimum give B convergence to d. The quadratic difference has B tending to zero, finite-rank stabilization and ports tending to zero, hence norm convergence by the ambient estimate. For any sequence of exact normal-penalized minimizers in X with k->infinity, energy<=d, boundedness, vanishing normal ports, compact G and the same argument imply dist(u,Z)->0 in the reference norm. This does not give a rate.

Define the limiting weak secant set T_* as the set of all weak limits of
$$
v_j=(u_j-z_j)/\|u_j-z_j\|,
$$
where u_j in X, G[u_j]=1, z_j is any nearest point of Z to u_j, 0<dist(u_j,Z)->0, and C_n v_j->0. Each such limit lies in ker C_n intersect ker C_t, has norm<=1, and is G-orthogonal to the strong cluster point z of z_j (normalization identity). The sufficient spectral condition is
$$
Q_d[v]\ge\gamma\|v\|²\quad(v\in T_*)\qquad(\gamma>0).
\tag{G476a}
$$
It is a condition on limiting feasible secants, not a claim about the full hard unconstrained spectrum or a guaranteed consequence of a spectral gap between two selected modes. For a finite hard critical set it follows, for example, if the same inequality holds on each closed tangent cone T_H(z) intersect ker C_n intersect ker C_t intersect {G(z,v)=0}. Indeed u_j-z is a tangent secant after z_j becomes fixed on the subsequence, and this convex tangent cone is weakly closed. An even stronger readily spectral-testable sufficient condition is positivity on the whole indicated hard linear G-orthogonal space, if valid. None is automatic for general unilateral contact. For a continuum of hard modes use T_*; it accounts for nearest-mode selection. In particular an empty T_* makes the condition vacuous; the contradiction below would then produce a member.

For any fixed 0<c_1<min(c_0,gamma), there exist a neighborhood of Z and k_0 such that for every normalized u in X in that neighborhood, choosing a nearest z in Z,
$$
\boxed{Q_d[u-z]+(k/2)\|C_nu\|²\ge c_1\|u-z\|²,\qquad k\ge k_0.}\tag{G476b}
$$
Proof by contradiction: otherwise take k_j->infinity, nonzero differences with dist->0 violating the inequality. The unit differences v_j have bounded Q_d, hence C_n v_j->0. Pass to a weak limit v in T_*. Compactness of G and R_f and the ambient coercivity applied to v_j-v give
$$
\liminf Q_d[v_j]\ge Q_d[v]+c_0(1-\|v\|²)\ge\min(\gamma,c_0).
$$
Here B cross terms vanish by weak convergence and normal ports of the difference vanish. The nonnegative penalty cannot destroy this bound, contradiction. For exact hard u in Z the inequality is trivial. This argument handles infinite-dimensional deviations and does not replace the cone by a finite contact discretization. Establishing G476a from an actual global plate spectrum remains necessary; no general proof is inferred from local contact regularity.

## 187. Matching full spectral powers from pressure growth, with linear shear (G477; stage 872)

Assume G475 and G476, at fixed layout, with uniform hard growth exponent beta=2-sigma. For a normal-soft, shear-hard normalized minimizer u and nearest z in Z, the exact identity is
$$
d-d_t(k)=-2Q_d(z,u-z)-Q_d[u-z]-k r²,\qquad r=\|C_nu\|.
$$
It follows from G normalization and Q_d[z]=0. Use G476b to reserve half of the normal penalty, apply G475b with R=k^-1/2 in fixed nondimensional scales, and denote H_0=||u-z||. For large k,
$$
d-d_t(k)\le 2C[rR^{-\sigma}+H_0R^{1-\sigma}+R^{\beta-\sigma}]
-c_1 H_0²-(k/2)r².
$$
Complete squares in r and H_0 (or maximize each scalar quadratic). The three resulting powers R^-2sigma/k, R^(2-2sigma), R^(beta-sigma) are all k^-(1-sigma). Therefore
$$
\boxed{0\le d-d_t(k)\le C' k^{-(\beta-1)},\quad
C'=2C²+ C²/c_1+2C.}\tag{G477a}
$$
This is a full-field upper order with an explicit constant in the stated residual and gap constants; it is not a sharp coefficient. No local soft homogeneity, angular reaction shape, unique hard mode or relative normal/shear stiffness growth is assumed. The same completion, retaining e.g. half of the two remaining negative squares, yields H_0=O(k^-(beta-1)/2) and r=O(k^-beta/2) for actual minimizers (the deficit is nonnegative).

For the general joint normal/shear problem, additionally use G412/G428's bounded contact-lineality, normal-invisible, G-null shear lift J_t, as holds for the fixed pure membrane correction when G depends only on transverse gradients. The exact finite-rank shear shorting and uniform O(1/k_t) bound G428 yield
$$
\boxed{0\le d-\lambda(k_n,k_t)\le C' k_n^{-(\beta-1)}+C_t/k_t.}\tag{G477b}
$$
If at least one actual z in Z has a nonzero admissible homogeneous blow-up of degree beta at a normal site satisfying G472, with all-small-scale convergence and compatible lift, G472 gives a strictly positive lower constant for the normal term, even when shear is hard. If in addition S_max=max_{z in Z}||J_t^*Bz||²>0, G428 gives a strictly positive inverse shear lower constant. Combining max(a,b)>=(a+b)/2 proves the matching joint order
$$
\boxed{d-\lambda(k_n,k_t)=
\Theta(k_n^{-(\beta-1)}+k_t^{-1})
\quad(\min(k_n,k_t)\to\infty).}\tag{G477c}
$$
All bounds hold uniformly in the relative speed of hardening at this fixed layout. If S_max=0 no positive inverse-shear lower bound is claimed; if only the normal term is present, the matching normal order is valid on the already-hard-shear slice. For finite hard fields/sites with different actual all-scale degrees, take the smallest degree that occurs, provided all hard fields satisfy the uniform upper growth/tail assumptions at that degree and one attains it with a nonzero blow-up. Larger degrees then obey those bounds automatically at small scales. This is a conditional selection theorem: it identifies the governing power once the actual hard-field regularity and the second-order spectral condition are proved. It does not prove which homogeneous tip a particular global eigenfield selects or that every hard field has a homogeneous expansion. The sharp leading coefficient and its mode competition at comparable shear scale remain open; when S is constant over Z use G428c's additive shear correction to the actual normal deficit, not an assumed additive normal-cell equivalent.

## 188. Scope after G477 (stage 872)

G473 removes the presumed opposite directions for exactly one reaction atom per interacting isotropic gap in the two-gap case. G474 solves the connected bipartite signed-compliance class and yields the explicit arbitrary-length independent identical-plate chain beta_m=2-1/m. G475 derives a pressure-tail and actual hard-growth upper bound on the full residual for local compatible point observations; G476 supplies a separate quantitative second-order gap via limiting feasible secants to the full hard critical set; G477 combines these with the previously proved lower transfer and linear shear reduction to match joint global POWERS under explicit hypotheses. This is not a proof of G475a/G476a for the actual free-edge reference or folded member, nor an exact global leading coefficient. In particular no homogeneity/existence theorem, unrestricted multi-ray or diffuse classification, arbitrary mixed principal membrane-bending system, design-dependent prestress, count-uniform placement result, reference/folded Green/reaction benchmarks, G179–G224 recovery or independent continuum audit has been completed. Fixed positive connector clearance, full plate domains and all legitimate relative rigid modes remain unchanged. No journal theorem is altered. The small exact algebra script was executed; no FE, full regression or experiment.


## 189. Load-dependent exact shear shorting without the G-null hypothesis (G478; stage 873)

Continue G401 with fixed finite bounded point-normal and averaged two-component linear shear observations, prescribed compact nonnegative G, bounded nonnegative B, a weakly closed convex homogeneous contact cone H, B+||C_n.||²+||C_t.||² coercive on H, and finite positive simultaneous hard ceiling d. Use fixed reference metric, dimensionless stiffnesses and no common half in the forms. Keep all admissible relative rigid modes, positive clearance and actual free longitudinal edges. Assume only the G407 bounded right inverse J_t:Z_t=ran C_t -> (H intersect -H) intersect ker C_n, C_t J_t=I. Unlike G412 and G428, DO NOT require G[J_t p]=0. All stiffness-independent prestress terms are retained.

For s in [0,d], put Q_s=B-sG, M_s=J_t^* Q_s J_t, R_s(h)=J_t^* Q_s h (using Riesz operators). The exact bijection u=h+J_t p, h in H intersect ker C_t, p in Z_t preserves normal observations and contact, but not necessarily G. For k_t>sup_s||M_s|| (the supremum is finite), the target quadratic form is
$$
Q_s[u]+k_n||C_nu||²+k_t||C_tu||²
=Q_s[h]+k_n||C_nh||²+2p^TR_s(h)+p^T(k_tI+M_s)p .
$$
Complete the square to obtain
$$
\boxed{p_*(s,h)=-(k_tI+M_s)^{-1}R_s(h),\qquad
\mathcal Q_s[h]=Q_s[h]+k_n||C_nh||²-
R_s(h)^T(k_tI+M_s)^{-1}R_s(h).}\tag{G478a}
$$
The original buckling load is >=s iff this reduced target form is nonnegative for EVERY h in H intersect ker C_t, including G-null h. The equality is exact for all such targets, with no change of the prestate. The matrix M_s can be indefinite; it is k_t I+M_s that must be positive definite. The formula is a finite-dimensional inverse attached to the full retained field, not a closed elementary solution of the remaining cone problem. At an actual critical soft field the eliminated p is the minimizer at s=lambda, by two-sided variations in the lift. The G-null case recovers G412.

Let X={h in H intersect ker C_t:G[h]=1}, E_n[h]=B[h]+k_n||C_nh||², d_t(k_n)=inf_X E_n. Uniformly for k_n>=1 and large k_t, put tau=1/k_t. The exact soft minimizer is bounded by coercivity and lambda<=d; its decomposed h is bounded, and p_*(lambda,h)=O(tau). Thus G[h]=1+O(tau)>0 for an originally normalized soft field. Since the reduced target is nonnegative and zero at this h, its rescaling to G[h]=1 gives
$$
\lambda=\inf_X\{E_n[h]-R_\lambda(h)^T(k_tI+M_\lambda)^{-1}R_\lambda(h)\}.
$$
Evaluation at the rescaled minimizer yields 0<=d_t-lambda<=C tau, uniformly in k_n. On X, E_n>=c||h||²; the correction in braces and tau||R_{d_t}(h)||² are bounded by C tau E_n. Hence for sufficiently small tau both minimizations may be compared on the common bounded sublevel E_n<=2(d+1) (use near-minimizers if needed). The finite resolvent bound ||(k_tI+M_s)^-1-tau I||<=2tau² sup||M_s|| and ||R_lambda-R_{d_t}||=O(tau) in operator norm now give
$$
\boxed{\lambda(k_n,k_t)=
\inf_{h\in X}\{E_n[h]-k_t^{-1}||J_t^*Q_{d_t(k_n)}h||²\}
+O(k_t^{-2}).}\tag{G478b}
$$
The absolute remainder is uniform in k_n>=1, including arbitrary relative hardening speeds, at fixed layout. This is stronger than directly inserting s=d in a finite-normal problem. It does not replace the reduced target by a load-independent matrix at finite stiffness.

For fixed k_n the first-order shear coefficient is the maximum of ||J_t^*Q_{d_t}h||² over its hard-shear normalized minimizers, by compactness and the same bounded-sublevel comparison as G412. Jointly as min(k_n,k_t)->infinity, let Z_d be the simultaneous hard critical set and S(h)=||J_t^*Q_d h||²; set S_min and S_max its extrema on Z_d. Compact G, finite rank R_d, coercivity and d_t->d prove
$$
\max\{\Delta_n+k_t^{-1}(S_{\min}-o(1)),\
k_t^{-1}S_{\max}-O(k_t^{-2})\}
\le d-\lambda\le\Delta_n+k_t^{-1}(S_{\max}+o(1)),
\tag{G478c}
$$
where Delta_n=d-d_t. For the upper/first lower use G478b and convergence of minimizing sequences to Z_d weakly; the O(tau)||h||² corrections vanish, so the finite-rank coefficient converges along subsequences. For the second lower, evaluate G478a at s=lambda and at a normalized hard z maximizing S; d-lambda>=R_lambda(z)^T(k_tI+M_lambda)^-1R_lambda(z). This gives k_t^-1 S_max-O(k_t^-1 Delta_n+k_t^-2), or, more directly, the claimed k_t^-1 S_max-O(k_t^-2) lower bound by considering the normal-hard slice: its load differs from d by O(tau), and the full soft load is no greater. The difference of two allowed lifts is in hard contact lineality with zero normal and shear rows, hence hard two-sided stationarity makes R_d(z) independent of that choice. If S is constant over Z_d, d-lambda=Delta_n+S/k_t+o(k_t^-1) jointly. All statements need the contact-lineality right inverse, not merely a bounded ambient inverse. If its range condition fails, retain the original G401/G438 formulations.

## 190. Exact matrix fundamental kernel and pressure-to-growth implication (G479; stage 874)

Use the full constant strongly elliptic symmetric matrix quartic P of G461/G463 on a common interior chart in two dimensions, P(xi)>=c|xi|^4 I; never substitute the incompatible G455 Hessian relaxation. The Fourier convention in this section is forward integral exp(-i xi dot x), inverse factor (2pi)^-2. One real matrix fundamental solution is
$$
\boxed{\mathcal E_P(x)=\frac{1}{8\pi²}\int_{\mathbb S¹}
(x\cdot\omega)^2\log|x\cdot\omega|\,P(\omega)^{-1}d\omega.}\tag{G479a}
$$
Set t² log|t|=0 at t=0. To check the normalization, the one-dimensional transform of log|t| off zero is -pi/|tau| (differentiate and use the Fourier transform of pv 1/t, obtained by the sine integral); consequently that of t² log|t| is 2pi/|tau|³ off zero. The ridge transform in the transverse coordinate contributes 2pi delta(xi dot omega_perp). Angular integration of this delta for xi!=0 gives the two directions +/-xi/|xi| with weights 1/|xi|. Thus the transform of E_P equals P(xi)^-1 off zero. Under positive scaling E_P is degree two plus a quadratic-polynomial logarithmic term. P(D) annihilates that polynomial, so P(D)E_P is homogeneous of degree -2, its transform homogeneous of degree zero. The difference of that transform from I is supported at zero and homogeneous of degree zero, impossible for a nonzero point-supported distribution in dimension two. This proves P(D)E_P=I delta_0. For P=D|xi|^4 the log-r coefficient is D^-1 |x|²/(8pi), agreeing with G430. Polynomial terms in the fundamental solution are immaterial for the local estimates.

Let K=D² E_P (a Hessian-valued matrix). By differentiating the ridge twice,
$$
K_{ij}(x)=\frac1{8\pi²}\int \omega_i\omega_j
[2\log|x\cdot\omega|+3]P(\omega)^{-1}\,d\omega .
$$
Write K(r e)=A log r+B(e), with smooth bounded angular B (rotate the angular integral so that derivatives land on the smooth rotated weights, not on log|cos theta|). Thus |grad K(x)|<=C/|x|. For |y|=s<=R, cancellation of the log scale and splitting B_R into |x|<=2s and its complement show
$$
||K(\cdot-y)-K||_{L²(B_R)}
\le C s\sqrt{1+\log(R/s)}\le C_\gamma R(s/R)^\gamma,\quad 0<\gamma<1.
$$
On the inner region rescale by s: the constant log s cancels and the remaining logarithmic singularities at 0 and y/s are uniformly square integrable. On the outer region integrate the bound Cs/|x|. For s>=2R, the log form directly gives ||K(.-y)-K||_{B_R}<=C R(1+log(s/R)); for R<s<2R the same estimate follows by rescaling with R. These estimates are for the complete tensor, not a symmetrized scalar approximation.

Suppose an actual local hard field w solves on a fixed disk, in distributions including the hard point at 0,
$$
P(D)w=A_0\delta_0+\int [\delta_y-\delta_0]\,d\nu(y)
+\operatorname{div}b+f ,
\tag{G479b}
$$
where the measure is cut off inside a fixed larger interior disk, b,f locally L², A_0 bounded. More precisely the compensated integral acts on tests by int [V(y)-V(0)]^T dnu(y); the equation is understood only on the inner disk, and sources b,f may be truncated farther outside it. nu may be signed/vector valued. Assume for 0<sigma<1
$$
|\nu|(\{R<|y|<R_0\})\le C R^{-\sigma}
$$
and uniformly bounded mass away from the point. In a physical gap system nu=L^T(chi mu) using the actual gap map and a smooth cutoff, from G421/G475 compensation. The point coefficient also includes the cutoff compensation; it is bounded if the residual functional and cutoff are bounded. Any lineality is treated in the full W or quotient, not by an invalid local energy reduction. The local lower-order/principal and exact finite shear lift assumptions of G462 are needed to identify (G479b); without that equation this implication is not claimed.

The Hessian of the compensated convolution is int [K(x-y)-K(x)] dnu(y). Use the near bound with gamma>sigma on dyadic shells s~2^-j R; the sum is <= C R^(1-sigma) sum 2^-j(gamma-sigma). Use the far bound for s~2^j R; its sum is <=C R^(1-sigma) sum (1+j)2^-j sigma. Both converge, so the convolution is well defined in H²_loc and its Hessian norm on B_R is O(R^(1-sigma)). The zeroth and first derivatives also converge locally: E_P and grad E_P are locally Hölder of any exponent below one on bounded sets, and the same compensated moment is finite. For the bounded point source the norm of K on B_R is O(R(1+|log R|)). For the truncated divergence source split |y|<=2R and farther: Young's inequality with ||grad K||_{L¹(B_3R)}=O(R) bounds the near part by CR||b||_2; Cauchy–Schwarz and ||grad K||_{L²(annulus R to fixed radius)}=O(sqrt(1+|log R|)) bound the far part by CR sqrt(1+|log R|)||b||_2. The L² f source uses the bounded local L² norm of K and contributes O(R)||f||_2. A homogeneous-equation remainder is smooth by constant-coefficient interior elliptic regularity; on a fixed smaller disk its Hessian is bounded in terms of its H² norm on the larger one. All potential norms on fixed inner disks are bounded by the stated source bounds; thus the estimate is uniform when w has bounded H² norm and the source constants are uniform. We have proved
$$
\boxed{||D²w||_{L²(B_R)}=O(R^{1-\sigma}).}\tag{G479c}
$$
Dyadic affine Poincare as in G420 gives a first-order affine expansion with remainder O(R^(2-sigma)). For a hard gap zero at the point, its derivative belongs to the contact cone lineality by feasibility; on pointed contact coordinates the derivative vanishes. Hence ||g||_{L^\infty(B_R)}=O(R^(2-sigma)) for those coordinates. Conversely this HESSIAN growth, with the physical equation and dual cone pressure of G475, implies the pressure-tail bound by the nonnegative cutoff test there. Under these assumptions the pressure tail and the full Hessian growth are equivalent in order for 0<sigma<1 (not an asymptotic equality, nor a statement that the field has a homogeneous tangent). No assertion at the endpoint sigma=0 or sigma=1; log factors and different estimates may be needed. No specific contact directions, analytic contact boundary, or unique hard field have been used.

## 191. Local hard replacement: upper spectral bound without a global secant gap (G480; stage 875)

Here is a different sufficient route to G477's upper order that does NOT assume G476a, an isolated eigenmode, or a homogeneous blow-up. The replacement-family hypothesis below is explicit and must not be confused with a bound on just the globally critical hard fields. Work on the already-hard-shear linear subspace with actual contact cone H and target Q_d. Use the same fixed disjoint interior disks and complete point-gap observation, local compatible gap lifts and local cone assumptions of G475. For the physical pressure-only application require G462's constant principal and lower-order conditions on each disk. Require the exact pure membrane shear correction for compact transverse increments, with norm bounded by their gradient/L² norms; it need not be G-null. Local contact is independent of these membrane corrections. For clarity all observed contact coordinates are pointed (or take a compatible quotient with no unobserved constrained coordinates).

Let Y be the closed linear space of compact clamped transverse variations on the disks (H²_0 of each disk, extended by zero), together with their fixed linear normal-invisible shear corrections. Its norm ||y||_Y is the sum-of-squares Hessian norm of the transverse variations, equivalent to the full reference norm there by the bounded lift and Poincare. Local restrictions must be actual compatible component variations; not every arbitrary gap is independently available in a cyclic graph. Assume local coercivity
$$
Q_d[y]\ge c_Y||y||_Y²\quad(y\in Y),\quad c_Y>0 .
\tag{G480a}
$$
For positive definite principal bending, bounded lower-order geometric terms, and the indicated pure membrane lift, this follows by taking sufficiently small fixed disks: ||grad w||<=C R_0||D²w|| and ||w||<=C R_0²||D²w|| for clamped compact increments. The lift costs O(R_0)||D²w|| in membrane H¹; lower-order cross terms are O(R_0)||D²w||² and other lower-order work O(R_0²)||D²w||², while the principal bending is bounded below. For a different mixed principal system verify G480a directly. Local coercivity on Y does not imply, and does not require, positivity on global secants.

For each soft normalized shear-hard minimizer u of E_n with k>=1, define h=h(u) as the unique minimizer of Q_d on
$$
(u+Y)\cap H\cap\ker C_n .
$$
All fields already have hard shear. This set is nonempty: remove each point gap by multiplying the relevant gap field by 1-chi_i near its site and lifting the cutoff correction in Y, preserving the other constraints as in G475. The affine feasible set is convex and weakly closed. Q_d on u+Y is a strictly coercive quadratic in y plus a bounded linear term, so it has a unique minimizer. It is not required that G[h]=1. Since u is uniformly bounded and the fixed cutoff repair is bounded, the minimizing difference and h are uniformly bounded by coercivity; Q_d[h]>=0 since h is in the simultaneous hard cone. This is a local clamped-boundary minimization with exterior field held fixed except for the membrane shear correction, not a new global eigenproblem.

For all these h(u) assume their actual local dual pressure measures satisfy a common tail bound O(R^-sigma), with 0<sigma<1, and the physical equation of G479 with uniformly bounded lower-order sources and compensated point coefficients. Alternatively assume directly both local gap growth O(R^(2-sigma)) and the pressure-tail bound for these replacements. The pressure-only version follows from G479 under its stated conditions. The local equilibrium/positivity is obtained by the same feasible compact variation argument as G475, now using minimization on u+Y. Variations in the local contact lineality annihilate the residual; it can therefore be expressed by the compatible gap functional, not by a multiplier on independent inconsistent gaps. All constants must hold for the actual family of replacements. This is NOT a proven consequence of a tail bound on Z_d alone.

Write y=u-h, r=||C_nu|| and H_Y=||y||_Y. The residual estimate of G475 applies to Q_d(h,y) in this affine local problem: for a cutoff chi supported in the interior, (1-chi)y as a transverse increment with its corresponding linear lift is a feasible one-sided hard variation at h (the local gaps interpolate h and u, and the point value of the variation is zero). Hence its pairing is nonnegative. The inner residual has the compensated representation; use nonnegativity of the actual soft gaps at opposite points to bound affine slopes of the difference, exactly as G475, and use the uniform hard replacement growth. The pressure-tail dyadic estimate then yields, for small R,
$$
-Q_d(h,y)\le C[rR^{-\sigma}+H_Y R^{1-\sigma}+R^{2-2\sigma}].
$$
This argument does not assume that y itself has nonnegative gaps. More generally let M(R) uniformly bound the pointed hard replacement gap values in B_R, and W(R)>=1 bound both the outer pressure mass from R/2 to the fixed disk and the inner weighted moment int_{s<R/2}(s/R)^gamma d|mu| for some gamma in (0,1), and the point coefficients. The same proof gives -Q_d(h,y)<=C W(R)(r+R H_Y+M(R)). The moment must be finite and the compensation justified, e.g. by G421's weighted moment assumption. This version allows non-power moduli.

Since u is normalized and h is hard,
$$
d-d_t(k)=-Q_d[u]-kr²
\le -2Q_d(h,y)-c_Y H_Y²-kr² .
$$
Complete squares without using G476:
$$
\boxed{d-d_t(k)\le C_1\big[(k^{-1}+R²)W(R)^2+M(R)W(R)\big].}\tag{G480b}
$$
If the pressure-tail/growth hypotheses hold, take R=k^-1/2, W=O(R^-sigma), M=O(R^(2-sigma)), obtaining
$$
\boxed{0\le d-d_t(k)=O(k^{-(1-\sigma)}).}\tag{G480c}
$$
The same inequality retaining half the negative squares gives ||u-h(u)||_Y=O(k^-(1-sigma)/2) and ||C_nu||=O(k^-(2-sigma)/2); the distance here is to the LOCAL replacement, not a rate of distance to Z_d. The comparison does not require homogeneity of h, any global secant gap or soft active-set matching. It is an alternative sufficient hypothesis to G475–G477, not an unconditional weakening of every one of their assumptions. The normal-hardening rate follows even if the global minimizer set has degenerate secants. No count-uniform estimate follows from fixed disks and a fixed lift.

## 192. Nonhomogeneous pressure-tail lower bound for compatible vector contact (G481; stage 876)

Use an actual simultaneous hard normalized critical field z at one of the sites as in G475, with positive dual punctured pressure mu_z and compensated local functional T_z, full local pointed cone K_i, all relevant point gaps observed, and exact shear lift. Suppose for some interior vector b in K_i and 0<sigma<1,
$$
\int_{R<|x-p|<R_0} b^T d\mu_z(x)\ge c_L R^{-\sigma}
$$
for all sufficiently small R, where a fixed cutoff chi equals one on B_R0. For a full-dimensional cone and unit dual density, b pairs uniformly positively with unit dual vectors, so a lower bound on total variation implies this scalar condition. No angular limit or homogeneous blow-up is assumed. Let v_R be the compatible lifted transverse bump with gap b psi((x-p)/R), psi=(1-|x|²)_+², zero elsewhere, with exact shear correction. It lies in H, has zero shear, and changes no other point observations. Its gap is nonnegative; its point value is b. The compensated formula implies
$$
q_R=-Q_d(z,v_R)\ge \int_{R<|x-p|<R_0} b^T d\mu_z-T_z(\chi b)
\ge c R^{-\sigma}
$$
for small R: on the inner ball psi<=chi=1, on the outside psi=0 and chi>=0. B[v_R]<=C R^-2 and ||C_n v_R|| is fixed by scaling. The gradient work gives G[v_R]<=C in the transverse-gradient model; even a general bounded G gives G[v_R]<=C R^-2 by the reference norm. Set A_R=C'(R^-2+k) an upper bound on Q_d[v_R]+k||C_n v_R||², with C'>0 large enough. Testing z+t v_R in the soft Rayleigh quotient and choosing t=q_R/A_R gives
$$
d-\lambda(k,k_t)\ge
\frac{q_R²/A_R}{(1+(q_R/A_R)\sqrt{G[v_R]})²}.
$$
For R=k^-1/2 one can choose instead t=c R^-sigma/A_R using only the lower q_R bound. The numerator is >=c² R^-2sigma/A_R and the denominator tends to one even with G[v_R]=O(R^-2) since sigma<1. Hence
$$
\boxed{\liminf_{k\to\infty} k^{1-\sigma}
[d-\lambda(k,k_t)]>0.}\tag{G481}
$$
This is uniform in every shear stiffness, including hard shear, since the trial's slip is exactly zero and the hard field is shear-free. It uses no homogeneous blow-up, unlike G472. A subsequential tail lower bound yields a subsequential conclusion; a tail order alone does not determine a sharp coefficient. The argument extends G433's scalar pressure-tail obstruction to compatible vector-valued reactions and makes the use of nonnegative dual pressure explicit. If the total pressure is finite this divergent-tail theorem does not apply; G423's finite-force lower law is a different mechanism.

## 193. Conditional matching normal/shear power from actual pressures, without global gap or homogeneous tangent (G482; stage 877)

Assume G480's local replacement construction and uniform upper pressure-tail and growth (or G479 pressure-only hypothesis). Suppose one actual global hard field has the lower pressure tail in G481 at the SAME sigma, 0<sigma<1. Then
$$
\boxed{d-d_t(k)=\Theta(k^{-(1-\sigma)}).}\tag{G482a}
$$
This needs neither G476's global second-order secant gap nor an assumed homogeneous contact tip. The mechanical condition is a uniform upper tail on the local hard replacement family and a nonzero lower tail on at least one actual global hard field. These conditions are not verified for the reference simply by this theorem. If the same field has a homogeneous tangent of degree beta=2-sigma, the power agrees with G472/G477; homogeneity is no longer needed for the matching order.

With the G478 contact-lineality normal-invisible right inverse and S_max>0, the exact target shear relaxation adds the uniform bound O(k_t^-1) and a positive inverse shear lower order. Combining the two lower bounds (max>=half the sum) gives
$$
\boxed{d-\lambda(k_n,k_t)=
\Theta(k_n^{-(1-\sigma)}+k_t^{-1}),\qquad
\min(k_n,k_t)\to\infty.}\tag{G482b}
$$
This does not require G-null shear lifts, provided the actual compact local lift and lower-order assumptions of G479–G480 hold. If S_max=0 only the upper inverse-shear bound and the normal lower order are asserted; G478c refines the shear correction. For fixed budgets the crossover scales as k_t~k_n^(1-sigma) when both coefficients are positive. Exact additive leading coefficients are not inferred from order bounds.

G478–G482 extend exact target-form shear elimination, derive a normalized matrix fundamental kernel and pressure-tail/full Hessian growth equivalence for the stated principal system, replace the global secant-gap hypothesis by a local clamped-replacement pressure condition, and obtain a matching conditional full-field power without a homogeneous tangent. They do NOT establish uniform sharp pressure-tail bounds for the actual replacement family, lower-tail occurrence in the free-edge reference or folded member, a sharp coefficient, an arbitrary mixed principal system or a joint count/placement law. These are distinct from the fixed-layout global-hard-field hypothesis of G477. No new empirical benchmark, design-dependent prestress, G179–G224 recovery, independent continuum audit or journal change. Only the small symbolic script was executed; no FE or full regression.


## 194. Uniform pressure tails for local hard replacements from energy contraction (G483; stage 878)

Continue G478–G482 on fixed finite interior point-normal sites with prescribed G and two linear L² footprint-averaged tangential observations. Retain the G401 coercivity/compactness hypotheses and bounded pure membrane normal-invisible contact-lineality right inverse J_t. Assume the common-chart local geometry of G417, with positive bounded coupled membrane/bending strain tensors and bounded transverse-gradient geometric work. Each local contact is a compatible gap cone, independent of membrane variations; disks are disjoint and strictly interior. For use of the vector pressure functional and G480 additionally assume the complete point-gap observation and compatible local gap lift of G475. No active region or degree of homogeneity is specified.

Enlarge G480's local space Y to contain BOTH compact clamped transverse and compact H¹_0 membrane variations on these fixed disks, each corrected linearly by -J_t C_t of the raw variation. This is necessary for the coupled principal system below. On raw variations the norm is the sum of squared Hessian and symmetric-gradient norms, using fixed-domain scaled Korn and Poincare. The norm of the shear correction in the full reference space is O(R_0) times this strain norm (the observations depend on membrane L² and transverse gradient L²); for sufficiently small fixed R_0 the corrected norm is equivalent and the corrected range is closed. Uniform principal positivity and bounded lower-order geometric terms give Q_d[y]>=c_Y||y||_Y²: the raw strain energy controls the norm, the correction has O(R_0) relative norm, and geometric work is O(R_0²) for raw transverse increments. The pure membrane correction does not change the transverse gradients. All support and normal compatibility are checked on actual component fields. This is a fixed-layout small-disk argument, not uniform in shrinking port footprints or number.

For any bounded family of shear-hard fields u with feasible gaps, form the unique local hard replacement h(u)=argmin Q_d on (u+Y) intersect H intersect ker C_n. Existence, boundedness and uniqueness follow exactly as G480 by a bounded compatible cutoff repair and local coercivity. The family may include normalized soft critical fields and the normalized shear-hard parts of joint soft minimizers from G478. They need not be global minimizers. For any smaller disk around a site, apply G417b,e to h itself with r=0, including the compact membrane rigid repair and restoring hard shear. The difference is in Y by construction, and preserves every hard point equality. Local minimality Q_d[h]<=Q_d[h_repaired] therefore gives the same contraction as G418, uniformly over the replacement family:
$$
E_{h,p}(\theta R)\le q E_{h,p}(R)+C R,\qquad
E_{h,p}(R)\le C_\eta R^\eta,\quad
0<\eta<\min(1,\log q/\log\theta).
\tag{G483a}
$$
Here q<1 is obtained by fixing J in G417 sufficiently large; the second statement is the geometric iteration in G418. No G-normalization of h is used. G417's affine targets work for its finite polyhedral contact graphs. For a general fixed full-dimensional pointed compatible gap cone K in E=ran L with complete observation at the hard point, an alternative affine target is available: in scaled coordinates W=w(p+Ry)/R choose an affine approximant through its center with slope equal to the average gradient. The error in H² and sup norm is O(sqrt(E)). The center gap is zero, so feasibility at the opposite points +/-e_j/2 bounds the two projected gap slopes by O(sqrt(E)): for each unit dual direction their pairings are bounded in both signs by the affine error, and the dual spans E. Project the slopes onto ker L (bounded finite-dimensional right inverse), so the affine target has zero gap throughout. Its error has the same bound and center error zero. For any unobserved contact lineality use the compatible pointed quotient first. This establishes the hard r=0 repair and contraction for this more general cone without a polyhedral approximation. It does not assert such an affine repair for arbitrary spatially varying contact cones.

The dyadic gradient-average argument of G420 gives, uniformly,
$$
\sup_{B_R}|g_i(h)|\le C R^{1+\eta/2}.
$$
For each compact gap test use the bounded constant compatible transverse lift and its exact pure membrane shear correction; the local principal pairing against an annular nonnegative bump in an interior cone direction has absolute value <= C R^{\eta/2-1}, and the geometric and correction pairings are O(1). The positive punctured vector measure is obtained as in G475, using local minimality on u+Y; pairing with one interior cone vector controls its total variation. Summing dyadic annuli gives
$$
\boxed{|\mu_{h,i}|(\{R<|x-p|<R_0/2\})\le C R^{-(1-\eta/2)}.}\tag{G483b}
$$
Uniform compensated point coefficients follow from bounded h and fixed cutoff tests. The compensation proof G421 applies componentwise by the weighted moment for gamma>1-eta/2. For G480's residual calculation on the enlarged space, subtract the compatible cutoff lift of chi_i g_i(u) from y=u-h, rather than multiplying arbitrary membrane corrections by chi_i; the remaining direction reaches a hard feasible field in h+Y, so its first variation is nonnegative. The local gap difference has H² norm bounded by ||y||_Y, and the rest of G475/G480 is unchanged. This establishes the G480 upper hypotheses at a conservative exponent sigma=1-eta/2 without assuming a pressure growth law. Thus d-d_t(k_n)=O(k_n^-eta/2), and G478 gives
$$
\boxed{0\le d-\lambda(k_n,k_t)\le C_n k_n^{-\eta/2}+C_t k_t^{-1}.}\tag{G483c}
$$
This reproduces G419's conservative exponent in its original class by a different comparison family, and adds a proved pressure-tail bound on that family. It is not a sharp exponent, nor a lower tail, nor a global homogeneous tangent theorem. G419 already proves a positive power on its own class; do not claim priority over it. Constants are fixed-layout and may be poor. For a sharper sigma in G480 additional estimates are still necessary.

## 195. Compatible mixed membrane-bending principal symbol and compensated strain kernel (G484; stage 879)

Consider a common interior chart with constant real positive definite constitutive tensor on the full membrane and bending strains, including their cross terms. No equal-sheet or proportional bending assumption. Membrane amplitudes v are finite vectors in W_m and transverse amplitudes w in W_b; retain all actual supports and rigid modes globally. The whole-plane principal Fourier symbol has the Hermitian block form
$$
\mathscr A(\xi)=
\begin{pmatrix}A(\xi)&B_3(\xi)\\B_3(\xi)^*&D_4(\xi)\end{pmatrix}
$$
with real symmetric even blocks of degrees 2 and 4, respectively, and purely imaginary odd block B_3 of degree 3 (from i xi and -xi tensor xi in the strain maps). Positivity and the Fourier Korn inequality imply
$$
\mathscr A(\xi)\succeq c\,\operatorname{diag}(|\xi|^2 I_m,|\xi|^4 I_b),\quad \xi\ne0 .
$$
Eliminating the actual membrane amplitudes at each frequency yields the EXACT compatible principal Schur symbol and response
$$
\boxed{P_c=D_4-B_3^*A^{-1}B_3,\qquad
\widehat w=P_c^{-1}\widehat q,\quad
\widehat v=-A^{-1}B_3 P_c^{-1}\widehat q}\tag{G484a}
$$
for zero membrane forcing and transverse forcing q. P_c is a smooth real symmetric even homogeneous symbol of degree 4 with P_c>=c|xi|^4 I. It is generally rational. This is a Fourier reduction, NOT a local fourth-order differential equation with an arbitrary pointwise condensed constitutive tensor, and not a finite-domain Green inverse. It differs from finite screw shear elimination G462/G478, which is still applied to the actual observations.

The transverse inverse kernel has exactly the ridge expression G479a with P_c replacing P, as a tempered inverse Fourier kernel away from zero frequency:
$$
\boxed{\mathcal E_c(x)=\frac1{8\pi^2}\int_{\mathbb S^1}
(x\cdot\omega)^2\log|x\cdot\omega|\,P_c(\omega)^{-1}d\omega.}\tag{G484b}
$$
The Fourier calculation of G479 applies because the angular weight is smooth and even; for a rational symbol do not assert an unqualified distributional product at xi=0. For the response of each membrane derivative to q, the multiplier
$$
M_j(\xi)=-i\xi_j A^{-1}B_3 P_c^{-1}
$$
is real even of degree -2. More generally any real even smooth matrix multiplier M of degree -2 has the inverse kernel (off zero frequency)
$$
\boxed{\mathcal L_M(x)=-\frac1{4\pi^2}\int_{\mathbb S^1}\log|x\cdot\omega|\,M(\omega)d\omega.}\tag{G484c}
$$
Indeed the one-dimensional transform of log is -pi/|tau| off zero and the transverse delta contributes 2pi; the two angular directions contribute 2/|xi|. These kernels and the transverse Hessian of E_c have the form constant matrix times log r plus a smooth angular matrix. Rotation of the angular integrals differentiates the smooth weights, proving |grad kernel|<=C/r. Thus the near/far translation estimates of G479 hold for the entire strain response.

Here is a precise local consequence that avoids any zero-frequency ambiguity. Suppose the actual full mixed differential system has local sources
$$
\mathscr A(D)(v,w)^T=
\binom{f_m}{q+\operatorname{div}b_w+f_w},\qquad
q=A_0\delta_0+\int(\delta_y-\delta_0)d\nu(y),
\tag{G484d}
$$
with uniformly bounded L² f_m,b_w,f_w, bounded A_0 and a truncated vector pressure satisfying the G479 tail O(R^-sigma), 0<sigma<1. Here notation A(D) uses the Fourier symbol (derivatives with their i factors). For physical equilibrium on parallel common charts, membrane stationarity with compact membrane variations and exact finite shear lift gives an L² body force (fixed L² footprint membrane observations), while bounded transverse-gradient work and slope-averaged shear give L² lower-order transverse divergence forces. This also applies to the enlarged replacement minimization G483: for a raw test, the shear correction pairs with the fixed residual, producing a finite linear combination of footprint functionals. Require actual bounded residual and lift; additional membrane-gradient geometric terms are NOT automatically L² body forces and are outside this source hypothesis. Constant principal coefficients and a fixed compatible contact map are assumed on the patch.

Localize the sources by cutoffs in a larger disk, using the compensated representation for q, and apply the full block inverse with a smooth high-frequency cutoff vanishing near zero and equal to one for large |xi|. The highpass inverse applied to q (compact H^-2 source by the weighted moment), f_m and f_w+div b_w gives bounded H¹ membrane and H² transverse norms, by the homogeneous degrees of its blocks (-2,-3,-4). Its equation differs from the original localized sources by a smooth low-frequency term with bounded derivatives on compact sets. The difference from the actual field on the inner disk is smooth: multiply the coupled differential equation by the polynomial adjugate of the full symbol; its determinant is a scalar elliptic homogeneous polynomial of degree 2 dim W_m+4 dim W_b, so ordinary interior elliptic regularity applies to each component. The resulting interior derivative bounds are uniform on smaller fixed disks for bounded field norms and smooth source bounds. Highpass strain kernels differ from the displayed log kernels by smooth low-frequency corrections locally.

For f_m and div b_w the strain multipliers are imaginary odd of degree -1. Every such multiplier m can be written sum_j i xi_j m_j with m_j=-i xi_j m/|xi|² real even of degree -2. Thus their kernels are derivatives of G484c, bounded by C/r locally up to smooth terms. For f_w the strain kernels have degree -2 multipliers. Young's inequality near B_2R and the far Cauchy–Schwarz argument of G479 give O(R sqrt(1+|log R|)) for degree -1 terms and O(R) for degree -2 L² terms. The compensated pressure uses the same dyadic near/far estimates as G479, and the point source contributes O(R(1+|log R|)). Consequently
$$
\boxed{\|\nabla v\|_{L^2(B_R)}+\|D^2w\|_{L^2(B_R)}
\le C R^{1-\sigma}.}\tag{G484e}
$$
This is a full mixed principal strain estimate from pressure tails, not merely an effective transverse estimate. Conversely the annular positive dual test of G483 gives the tail bound from this growth when the physical compatible local pressure/lift hypotheses hold. Together with G480 on the enlarged locally coercive space, this extends the pressure-based upper order to this constant mixed principal class; G481's lower trial is unchanged (its coupled energy is O(R^-2)). No unrestricted mixed-order homogeneous contact classification or actual sharp pressure exponent is proved here.

## 196. Anisotropic and mixed finite-pressure point singularity and sign test (G485; stage 880)

Under G484's source hypotheses replace q by a locally finite signed transverse vector measure with atom a at the origin and atomless remainder. Define the positive matrix for each unit direction e,
$$
\mathsf A(e)=\frac1{8\pi^2}\int_{\mathbb S^1}(e\cdot\omega)^2P_c(\omega)^{-1}d\omega\succ0 .
$$
For uncoupled principal bending use P in place of P_c. The ridge formula gives E_c(re)=r² log r A(e)+r² B(e), with smooth angular B. Its gradient is continuous at zero and the Hessian is logarithmic plus smooth angular part. As in G426, the atomless measure potential has first-order Taylor remainder o(r²|log r|): split the source at a fixed small radius epsilon, use the uniform kernel Taylor bound C r²(1+|log r|) near and C_epsilon r² far, then send epsilon->0 using the zero atom. For the L² membrane forcing and transverse divergence forcing the highpass transverse multipliers have degree -3. Cauchy–Schwarz in Fourier space bounds the first-order Taylor remainder by C times
$$
\left(\int_{|\xi|\ge1}|e^{i\xi\cdot x}-1-i\xi\cdot x|^2|\xi|^{-6}d\xi\right)^{1/2}
=O(r²\sqrt{1+|\log r|}).
$$
Split at |xi|=1/r and use respectively the quadratic and linear exponential remainder bounds. The degree -4 L² transverse forcing has at most the same bound. The gradients exist continuously by integrability of the differentiated kernels against L² (or the same highpass Fourier Cauchy–Schwarz estimate). Smooth corrections have O(r²) remainder. We obtain the actual first-order derivative and uniform directional expansion
$$
\boxed{w(re)=w(0)+r\nabla w(0)e+r²\log r\,\mathsf A(e)a+o(r²|\log r|).}\tag{G485a}
$$
No point slope observation is introduced. Positivity of A(e) is strict because P_c^-1 is positive and (e dot omega)^2 is nonzero on positive angular measure. This extends G426 to full constant anisotropic/mixed principal systems under the explicit source hypothesis.

Let g=Lw be actual compatible gaps and K a fixed full-dimensional pointed cone in E=ran L, and suppose all gaps are hard-pinned to zero at the site, with finite punctured dual pressure, represented by L^T(mu-F delta_0) using zero pressure atom at the site. Then the derivative of g vanishes by cone feasibility in both spatial directions. Setting a=-L^T F gives
$$
\boxed{g(re)=r²\log(1/r)\,L\mathsf A(e)L^T F+o(r²\log(1/r)).}\tag{G485b}
$$
Hence L A(e)L^T F must belong to K for every e. If it lies in int K for all e, compactness of the circle gives a strictly interior gap in a punctured disk and hence zero local pressure there. In the scalar gap case F>=0, and F>0 isolates contact, for any such anisotropic or mixed principal symbol. This does not imply finite pressure in the first place. For general vector K the displayed family of cone inequalities is the exact necessary leading-log sign test, not a componentwise sign theorem for F.

At an ordinary soft contact point with no installed point force, a positive dual pressure atom F!=0 would give a=L^T F. Complementarity F^T g(0)=0 and nonnegativity F^Tg>=0 imply that its first derivative vanishes. The leading log term in this scalar pairing is r² log r F^T L A(e)L^T F<0, impossible since L maps onto E. Thus the soft pressure has no such atom, including at a site whose entire normal point force is zero. At an installed multi-gap site with nonzero other point forces cancellation is possible in the pairing, so this argument does NOT exclude every atom there. No no-concentration conclusion for varying soft or replacement fields follows from fixed-field atomlessness.

## 197. Finite-mass local replacement force bound and sharp joint coefficient (G486; stage 881)

Return to G480/G483 with fixed disjoint interior sites, all relevant gap values controlled, compatible local cutoff lifts, coercive local Y, G401 and G478. At site i write the weighted normal stack as N_i g_i(p_i), with N_i injective on the retained compatible gap space E_i, and g_i in K_i. The point stacks at distinct sites are independent observations (redundant rows at each site allowed). Retain the full field G, including possible nonzero geometric work of the shear lift as in G478. For each hard replacement h assume finite punctured dual pressure on the fixed cutoff supports, so its exact local functional is
$$
T_{h,i}(\varphi)=\int\varphi^T d\mu_{h,i}-F_{h,i}^T\varphi(p_i),\quad
F_{h,i}=\int\chi_i\,d\mu_{h,i}-T_{h,i}(\chi_i\,\cdot).
$$
The last expression denotes the vector representing the functional on constant vectors times chi_i. Define the force functional on the compatible cone
$$
\boxed{\mathcal L_i(F)=\max_{q\in K_i}(2F^Tq-\|N_iq\|²)
=\|\Pi_{N_i K_i}((N_i^\dagger)^T F)\|².}\tag{G486a}
$$
Proof: injectivity and finite dimension make N_i K_i closed; complete the Euclidean square and use the orthogonal cone decomposition (N_i^\dagger is the left Moore–Penrose inverse on its range). This is an evaluated projection formula, not a claim that arbitrary nonpolyhedral cone projection is elementary. For a scalar gap with weight a_i, L_i=(F^+)²/a_i.

Write u=h+y for the actual normalized shear-hard input of the replacement. Subtract the compatible lift of chi_i g_i(u) from y; the remainder reaches a hard admissible field in h+Y, so its pairing with Q_d h is nonnegative. Each removed test has nonnegative pressure work, thus Q_d(h,y)>=-sum F_{h,i}^T g_i(u)(p_i). Since Q_d[h]>=0 and Q_d[y]>=c_Y||y||², obtain the exact upper inequality
$$
\boxed{-Q_d[u]-k_n\|C_nu\|²
\le k_n^{-1}\sum_i\mathcal L_i(F_{h,i})-c_Y\|y\|_Y².}\tag{G486b}
$$
This gives inverse normal hardening WITHOUT a global spectral gap if the effective replacement forces are uniformly bounded. Uniform finite total pressure on the fixed cutoff supports is sufficient, by bounded cutoff work. This is the finite-mass endpoint missed by the strictly 0<sigma<1 power argument: no logarithmic loss is needed. It is not deduced from finite pressure of a single hard critical field.

For the sharp coefficient assume ambient coercivity modulo finite-rank stabilization as in G476 (on the hard-shear linear space; no secant gap), and uniformly vanishing pressure mass near the sites on the replacement family AND the global normalized simultaneous hard critical set Z:
$$
\lim_{\epsilon\downarrow0}\sup_h|\mu_{h,i}|(0<|x-p_i|<\epsilon)=0
$$
with uniformly bounded mass on fixed cutoff supports. Include in the replacement family the normalized shear-hard parts of all joint soft minimizers for min(k_n,k_t)->infty, as well as shear-hard normal-soft minimizers; all are bounded, their G normalization is possible by G478, and their unrelaxed E_n tends to d. This condition is a no-concentration hypothesis, not a consequence of fixed-field finite mass or atomlessness.

We prove the needed convergence rather than assume it. Compact G, bounded energies and ambient coercivity modulo finite rank imply any such u_j has a strong subsequence converging to z in Z, by the argument of G476 (B[u_j]->d, normal ports vanish). For its local replacement h_j choose the hard comparison field u_j plus the raw compact cutoff chi_i(z-u_j) in both fields and its shear correction, on each disk. This interpolates feasible gaps and pins the point to the hard value; it belongs to u_j+Y, and tends strongly to z by boundedness of fixed cutoffs and lift. Call it h_j^0. Strong convexity and local minimality give c_Y||h_j-h_j^0||_Y²<=Q_d[h_j^0]-Q_d[h_j]<=Q_d[h_j^0]->0. Therefore h_j->z strongly, regardless of global secant degeneracy. Local functionals converge in dual norm on fixed lifted test spaces; positivity and a fixed compact bump bound pressure masses away from the point and give weak measure convergence there. Uniform vanishing mass at the point now implies int chi_i dmu_{h_j,i}->int chi_i dmu_{z,i}. Hence F_{h_j,i}->F_{z,i}. The same argument for sequences in Z shows continuity of F_z on its strongly compact set under the stated uniform no-concentration condition.

Define L_n(z)=sum_i L_i(F_{z,i}) and S(z)=||J_t^*Q_d z||² as in G478, continuous on Z. Using G478a at a normalized shear-hard part u of a joint critical field gives the exact deficit identity
$$
d-\lambda=-Q_d[u]-k_n||C_nu||²+
R_\lambda(u)^T(k_t I+M_\lambda)^{-1}R_\lambda(u).
$$
Uniform boundedness and lambda->d give the last term k_t^-1 S(z)+o(k_t^-1) along any strong subsequence u->z. Apply G486b and force convergence; the resulting upper estimate is L_n(z)/k_n+S(z)/k_t+o(k_n^-1+k_t^-1). A subsequence contradiction gives the upper bound uniformly in relative speeds with the maximum over Z.

For the reverse fix any z in Z and desired point gaps q_i in K_i. Choose nonnegative cone-valued compact shrinking bumps q_i psi_i of these heights, lifted compatibly and with shear cancelled. Denote the fixed resulting direction v_epsilon. Its pressure work tends to zero as epsilon->0 by finite punctured mass, so Q_d(z,v_epsilon)->-sum F_{z,i}^T q_i. Use the trial z+k_n^-1 v_epsilon-k_t^-1 J_t R_d(z). It is contact feasible (conic addition and shear lineality), its normal and shear observations have the displayed scaling, and its G normalization tends to one. For each fixed epsilon the self and cross work of Q_d on the increment is O_epsilon((1/k_n+1/k_t)^2). Expand the quotient to first order, then let epsilon->0 and optimize q_i by G486a. To show uniform joint asymptotic, along any sequence pass to a subsequence on which (1/k_n)/(1/k_n+1/k_t) converges; maximize the corresponding weighted continuous functional on Z, choose that fixed z and its fixed optimal q_i, and use the above trial. Compactness of Z makes the maximum continuous in the weight. This establishes
$$
\boxed{
d-\lambda(k_n,k_t)=
\max_{z\in Z}\left\{\frac{L_n(z)}{k_n}+\frac{S(z)}{k_t}\right\}
+o(k_n^{-1}+k_t^{-1}).}\tag{G486c}
$$
This includes the already-hard-shear slice by omitting the shear term. It proves a SHARP conditional global coefficient in the finite-force nonconcentration class, without an isolated critical mode, homogeneous tip or global secant gap. In general the maximum of the sum is not the sum of separate maxima; the same hard field must provide both coefficients. If both maxima vanish this gives only a little-o bound, not finite attainment. For scalar locally constant anisotropic/mixed gaps under G485, finite hard F_z>=0 so the positive part can be dropped. Uniformity here is fixed layout, not across changing site count or geometry.

## 198. Scope after G486 (stage 881)

G483 supplies conservative uniform replacement pressure tails from the existing G417 energy contraction (and its hard complete-gap cone extension), without prescribing a pressure exponent or global secant gap. G484 keeps full mixed principal membrane-bending coupling through a compatible Fourier Schur symbol and log strain kernels; its pressure-growth implication assumes the stated actual lower-order source form. G485 extends finite-mass leading-log sign and isolation/ordinary atomlessness to this class. G486 proves a finite-force upper bound and a sharp joint maximum-over-modes coefficient conditional on uniform finite mass and nonconcentration on the replacement family and hard critical set. It does not establish those sharper conditions for the two-plate free-edge reference or folded member, prove the actual sharp divergent pressure exponent, classify all mixed homogeneous tips, give count-uniform placement or design-dependent prestress, recover G179–G224 or complete independent continuum audit. Actual positive interior clearances and linear averaged screw shear are unchanged. No journal theorem is altered. Only the small exact symbolic script was executed; no FE, full regression or experiment.


## 199. Strict radial defect inequality for the scalar biharmonic kernel (G487; stage 882)

Continue G483–G486. The aim is to remove the UNIFORM mass and nonconcentration hypotheses from the finite-pressure branch, not to assume that every hard field has finite pressure. Keep fixed finite strictly interior normal sites, actual compatible scalar gaps and positive base weights, prescribed G, the two linear L² footprint-averaged shear components and the normal-invisible contact-lineality pure membrane lift. Use the no-common-half convention and fixed nondimensional scales. The original two-sheet free longitudinal edges are not altered. The following kernel lemma is local and does not assume the gap, the critical mode or its contact set is radial.

For E(x)=a_* |x|² log|x|, a_*=1/(8 pi D_r)>0, define at x=r e, |e|=1, the radial Taylor defect of a differentiable function u by
$$
\mathcal D_{r,e}u=r e\cdot(\nabla u(re)-\nabla u(0))
-2[u(re)-u(0)-r e\cdot\nabla u(0)].
$$
It kills every polynomial of degree at most two. In particular D_{r,e}E=a_* r². For translated E the logarithmic scale term is quadratic and cancels:
$$
\mathcal D_{r,e}E(\cdot-y)=a_*r² J(e,y/r).
$$
Put a=|Y|², b=|e-Y|². Direct differentiation gives
$$
J(e,Y)=\frac{a+b-1}{2}\log(a/b)+b-a .
$$
At Y=e interpret by continuity, J=-1. For every |Y|>=1 there is the strict universal upper bound
$$
\boxed{J(e,Y)\le 3/5<1,\qquad |J(e,Y)|\le C/|Y|\ \ (|Y|\ge2).}\tag{G487a}
$$
Proof of the first inequality: if b>=a, use log(b/a)>=2(b-a)/(a+b) (differentiate in b/a>=1) to get J<=(b-a)/(a+b). Since b<=(sqrt a+1)² and sqrt a>=1, this ratio is <=3/5. If 0<b<a, the reverse triangle inequality gives a+b-1<=2 sqrt(ab), and sqrt(ab) log(a/b)<=a-b by sinh t>=t for t>=0. Thus J<=0. The far estimate follows from the third derivative bound C/|Y| on the unit Taylor segment; the radial defect cancels the entire quadratic Taylor term. The constant 3/5 is a sufficient uniform bound, not claimed sharp. The sign and the strict factor less than one are the essential properties.

Here is the source estimate required to use this lemma for actual plate equilibrium. On a fixed smaller disk write the scalar gap response as E convolved with the localized signed point/pressure source plus a remainder U from bounded lower-order sources and a smooth homogeneous-equation correction. Under the G426 or G484d constant-principal source hypotheses, in the scalar gap response the lower-order L² sources have high-frequency transverse multipliers of degree -3 or -4, smooth on the unit circle. The Fourier factor of the radial defect is
$$
H(t)=(it-2)e^{it}+2+it,\qquad |H(t)|\le C\min(|t|³,1+|t|).
$$
By Cauchy–Schwarz and radial integration over |xi|>=1, the L² norm of H(r e dot xi)|xi|^-3 is O(r²), uniformly in e (split at 1/r). For degree -4 it is O(r³ sqrt(1+|log r|)). If the degree -3 source family is strongly precompact in L², the first estimate improves to o(r²) uniformly in the family: approximate by a bounded-frequency family uniformly in L²; on bounded frequencies H=O(r³), and use the O(r²) estimate for the tail. Smooth remainders with bounded third derivatives contribute O(r³). Consequently
$$
\boxed{\sup_e|\mathcal D_{r,e}U|\le C r²,\qquad
\sup_e|\mathcal D_{r,e}U|=o(r²)\text{ for precompact lower-order sources}.}\tag{G487b}
$$
The little-o is uniform in such a family. In particular it is available for the actual isotropic two-sheet weak equations of G426 for strongly convergent fields and targets: the prestress and fixed averaged shear terms depend continuously on the fields in the energy norm, and the lift is fixed and bounded. No smooth footprint assumption or point membrane/slope evaluation is needed.

The smooth correction bound must be independent of the individual pressure mass. To see it, the combined localized distribution q=chi mu-F delta_0 equals chi times the actual bounded gap residual distribution (chi=1 near zero); multiplication by fixed smooth chi preserves its H^-2 norm. This is a bound on the combined distribution, not its total variation. The high-frequency inverse maps this bounded H^-2 source to bounded H² locally. The low-frequency part of the fundamental convolution with q on a fixed compact disk is smooth with bounded derivatives: the low-frequency Fourier kernel is smooth of polynomial growth and q has fixed compact support and bounded H^-2 norm. Subtract the localized potentials for q and the L² lower-order sources from the actual bounded field; the residual solves the homogeneous elliptic equation on a fixed smaller disk and has bounded interior derivatives by elliptic regularity. The same argument uses the polynomial adjugate of G484 for mixed principal systems. Thus G487b holds with constants independent of cancellation between a potentially large pressure and point force. Fixed finite individual measures ensure that the first derivatives of their potentials exist as in G426/G485.

## 200. Automatic uniform boundedness and nonconcentration of finite hard pressures (G488; stage 883)

At an isolated hard point translated to zero suppose the actual scalar gap g>=0, g(0)=0, with local residual T and positive punctured pressure mu, supported on g=0 away from zero. Use the isotropic equation of G426 with D_r>0 and bounded L² lower-order sources. For each member of a bounded family of such hard fields assume ONLY individual finite punctured mass on a fixed cutoff support. Do not assume a uniform mass bound. Fix smooth 0<=chi<=1 supported in an interior disk and equal to one on a smaller disk. The finite effective point force is
$$
F=\int\chi\,d\mu-T(\chi),\qquad
g=E*(\chi\mu-F\delta_0)+U
$$
on a smaller disk, with the remainder estimated by G487b. The cutoff work T(chi) is uniformly bounded by the energy bounds and fixed compatible test/lift. Positive pressures are uniformly bounded on every compact annulus away from zero by testing a fixed nonnegative bump. For finite mass G426–G427 imply F>=0, actual differentiability, grad g(0)=0, and if F>0, g>0 on some punctured disk (radius may depend on the field).

If F=0 the weighted mass is already bounded by T(chi). If F>0 and there is no contact in a fixed inner disk, its weighted mass is bounded by the annular estimate. Otherwise take a nearest punctured contact point x=r e inside that inner disk. Such a point exists by the isolation just proved and closedness of the zero set. The entire positive pressure support is at distance >=r. The actual g is C¹ locally (finite measure and L² sources as in G426), so g(re)=0 and grad g(re)=0. Thus D_{r,e}g=0. Applying G487a,b to the representation yields the exact identity and bound
$$
F=\int J(e,y/r)\chi(y)d\mu(y)+\frac{\mathcal D_{r,e}U}{a_*r²}
\le \tfrac35\int\chi\,d\mu+C .
$$
Combining with F=int chi dmu-T(chi), the weighted mass is <= (5/2)(C+|T(chi)|). In the no-near-contact case use the fixed annular bound. This proves
$$
\boxed{\sup_g\left(\int\chi\,d\mu+|F|\right)<\infty}\tag{G488a}
$$
for the individually finite-pressure family under the stated uniform energy/source bounds. No quantitative contact separation was assumed. This conclusion is special to the hard PINNED scalar gap; it is not a direct assertion about a soft gap whose point value and point derivative may be nonzero.

Next suppose a sequence of these hard fields converges strongly in energy to a hard feasible equilibrium (or locally stationary replacement) g_*; the targets converge and the lower-order sources converge strongly as in G487b. Assume fixed constitutive coefficients, sites, lift and support. The fixed-test residuals converge, so the positive punctured measures converge vaguely off zero (test positive cutoffs to get local mass bounds). G488a implies the limiting punctured pressure has finite mass on inner supports, even if this was not assumed for g_*. G485 gives F_*>=0. For a radius delta inside chi=1 with mu_*(boundary B_delta)=0,
$$
F_j-\mu_j(B_\delta\setminus\{0\})
\longrightarrow F_*-\mu_*(B_\delta\setminus\{0\}).\tag{G488b}
$$
Indeed the difference equals the fixed outer weighted integral minus T_j(chi), and the outer integral converges by vague convergence and the boundary zero-mass condition.

Suppose concentration occurred: along a subsequence mass at radii tending to zero stays >=epsilon>0. Choose delta arbitrarily small with mu_*(B_delta)<(1-3/5)epsilon/4 and boundary of zero mass. Then m_j=mu_j(B_delta punctured)>=epsilon, and G488b gives F_j>=m_j-mu_*(B_delta)-o(1)>0. Nearest contact radii r_j tend to zero because of the concentrated mass, while F_j>0 isolates each hard point individually. At each nearest contact use the radial identity, splitting at delta. The near integral is <=(3/5)m_j; the far integral tends to zero by G487a and the bounded outer mass; the remainder tends to zero by G487b. Hence F_j<=(3/5)m_j+o(1). G488b and F_*>=0 imply (1-3/5)m_j<=mu_*(B_delta)+o(1), contradiction. We have proved
$$
\boxed{
\lim_{\epsilon\downarrow0}\sup_j\mu_j(B_\epsilon\setminus\{0\})=0,\qquad
F_j\to F_* .}\tag{G488c}
$$
Finite initial members do not affect the limit. Thus the finite-punctured-pressure class is closed under this strong convergence among locally stationary pinned hard fields, with automatic uniform nonconcentration. On a strongly precompact family with locally stationary hard limits, all members individually finite, the same conclusions are uniform by a sequential contradiction. This is not a proof of individual finiteness: G430's scalar crack-tip solution still has infinite pressure, so finiteness cannot follow from these local constitutive and contact assumptions alone. Infinite-mass fields are not covered by the nearest-contact argument.

## 201. General scalar anisotropic radial-kernel criterion (G489; stage 884)

The previous proof has a direct extension beyond spatial isotropy, without a prescribed angular contact itinerary. Use one compatible scalar gap with constant anisotropic or mixed principal response, under G484/G485's source hypotheses and actual local contact equilibrium. Denote by E_g=L E_c L^T its scalar fundamental kernel (for pure bending replace P_c by P), and write E_g(re)=r² log r A_g(e)+r² B_g(e), A_g(e)>0. For the scalar gap, the measure and point coefficient are scalar. For e unit and |Y|>=1 set
$$
J_g(e,Y)=
\frac{ e\cdot[\nabla E_g(e-Y)-\nabla E_g(-Y)]
-2[E_g(e-Y)-E_g(-Y)-e\cdot\nabla E_g(-Y)]}{A_g(e)}.
$$
As before the scale-log quadratic term cancels, D_{r,e}E_g=r² A_g(e), and the translated radial defect is r² A_g(e) J_g(e,y/r). Its far bound is O(1/|Y|) because the third derivatives of the ridge kernel are O(1/r). The coefficient A_g has a positive minimum. The following purely constitutive test suffices:
$$
\boxed{\vartheta_g=\max(0,\sup_{|e|=1,\ |Y|\ge1}J_g(e,Y))<1.}\tag{G489a}
$$
It is an explicit kernel inequality, not an evaluated elementary number for every anisotropic material. Under it G488a,c hold with 3/5 replaced by vartheta_g. Indeed G485 gives F>=0 and point isolation when F>0; division of the radial identity by r² A_g(e) and G487b proves exactly the same estimates.

This class contains an open neighborhood of isotropic scalar gap response in the smooth even angular inverse-symbol topology. In detail let W(omega)=L P_c(omega)^-1 L^T for a unit direction omega (or the pure bending inverse). The ridge expression is linear in this scalar positive angular weight. Convergence of W in C³ on the circle implies uniform convergence of A_g and B_g with derivatives through third angular order: rotate the logarithmic angular integral and differentiate the smooth weight. On bounded sets E_g and grad E_g then converge uniformly, including zero by their r² log r and r log r bounds. The defect ratio converges uniformly for 1<=|Y|<=M by a positive lower bound for A_g. The tail |Y|>=M is uniformly O(1/M) from the third derivative estimates. Hence vartheta_g is continuous under such convergence. For a positive constant W the isotropic lemma gives vartheta_g<=3/5; strict inequality with one persists for all sufficiently small C³ perturbations. This is a sufficient open material class, not an assertion that arbitrary anisotropy satisfies the criterion. Multiple independent vector gaps do not follow from this scalar proof: a nearest contact of one component need not control the complete vector force.

## 202. Sharp finite-pressure branch without a separate nonconcentration hypothesis (G490; stage 885)

Use G401, G478, G483 and G486 with fixed finite interior sites, a scalar compatible gap at each site, a_i>0 base weights (C_nu)_i=sqrt(a_i) g_i(u)(p_i), and G488 or G489a at each site. Redundant identical rows can be grouped. Retain ambient coercivity modulo finite rank as in G476 (not the secant-gap assumption), local compatible cutoffs and both membrane/bending corrected variations in Y, the constant principal/source hypotheses and strong continuity of their lower-order L² sources. These conditions include the parallel isotropic two-sheet interior geometry when its actual global lift and coercivity hold; the two longitudinal edges remain free. The finite-pressure hypothesis here is that the actual local HARD replacements of the normalized critical soft fields at their ACTUAL target s=lambda(k_n,k_t) have individually finite punctured mass at all sites, for every sufficiently large k_n,k_t (and on the already-hard-shear slice if used). This hypothesis is not established for the reference. No uniform finite mass, nonconcentration, blow-up degree, critical multiplicity or global secant gap is assumed.

For normalized soft critical u let h be the unique minimizer of Q_s in (u+Y) intersect H intersect ker C_n, where all variations in Y have zero shear observation, so C_th=C_tu (possibly nonzero). Local coercivity is uniform for s<=d since Q_s>=Q_d on variations. Boundedness and existence follow by the fixed cutoff repair as in G483. G488a/G489 give a uniform bound on all finite effective replacement forces. For y=u-h, subtract the compatible cutoff gap lift of chi_i g_i(u) from y; the remaining direction reaches a hard-normal field in h+Y, hence its pairing with Q_s h is nonnegative by local minimality. Pressure work of the cutoff is nonnegative. Writing r_i=g_i(u)(p_i)>=0, we get
$$
Q_s[u]+k_n\sum_i a_i r_i²
\ge Q_s[h]-k_n^{-1} L_n(h)+c_Y\|y\|_Y²
+k_n\sum_i a_i\left(r_i-\frac{F_i(h)}{k_n a_i}\right)^2,\qquad
L_n(h)=\sum_i F_i(h)^2/a_i .
\tag{G490a}
$$
F_i(h)>=0 by G485 for these scalar finite hard pressures. This is a direct square completion at the actual target, not a comparison of different loads.

The installed target form is zero at u, and C_th=C_tu. Drop the last two terms of G490a, and decompose h=h_0+J_t p with h_0 simultaneous hard and p=C_th. By G478,
$$
(d-s)G[h_0]+Q_d[h_0]
\le k_n^{-1} L_n(h)
+R_s(h_0)^T(k_t I+M_s)^{-1}R_s(h_0).
\tag{G490b}
$$
The hard Q_d term is nonnegative. Along any min(k_n,k_t)->infinity, u has a strong subsequence to z in Z by the ambient coercivity argument of G476. The replacement h converges strongly to the same z: a hard-normal comparison in u+Y is obtained by fixed compact cutoffs of z-u in the disks and their shear correction (the shear observation remains C_tu); it tends to z strongly. Strong convexity of Q_s in Y bounds the squared difference from the minimizing h by the difference of target energies. That difference tends to zero: boundedness of h and vanishing normal rows and shear observations give liminf Q_s[h]>=0 by weak compactness, compact G and hard feasibility of weak limits; the comparison energy tends to zero. Hence h_0->z and G[h_0]->1. For the already-hard-shear slice omit the shear term. In particular G490b first gives a uniform O(1/k_n+1/k_t) bound.

All global hard normalized fields z have finite punctured pressure: otherwise G422 with a fixed shrinking positive bump direction of arbitrarily large negative work would force k[d-lambda(k,k)]->infinity, contradicting the just-proved diagonal inverse bound. Apply G488c to strongly converging replacement subsequences and to sequences in the strongly compact hard set Z. Thus F_i(h)->F_i(z), and the force functions on Z are continuous. The shear coefficient S(z)=||J_t^*Q_d z||² is also continuous and independent of lift on hard fields. G490b now gives the sharp upper bound of G486c without separately assuming any uniform mass or nonconcentration. The lower trial of G486 uses fixed nonnegative bumps with shrinking supports AFTER the stiffness limit; individual finite pressure at z suffices. We conclude
$$
\boxed{
d-\lambda(k_n,k_t)=
\max_{z\in Z}\left\{\frac{\sum_i F_i(z)^2/a_i}{k_n}
+\frac{\|J_t^*Q_d z\|²}{k_t}\right\}
+o(k_n^{-1}+k_t^{-1}).}\tag{G490c}
$$
The remainder is uniform in relative hardening speeds at fixed layout by the subsequence/compact-weight proof of G486. No assumption that the maxima of the normal and shear coefficients are achieved by the same mode separately is made. This is a sharp conditional coefficient with a materially weaker pressure hypothesis than G486 in the stated scalar class. It does not show that actual hard replacements always belong to the finite-pressure branch.

## 203. Actual reaction convergence and mode selection without a relative stiffness restriction (G491; stage 886)

In G490's hypotheses take any sequence of normalized joint soft critical fields u_j, s_j->d and min(k_n,k_t)->infinity, converging strongly along a subsequence to z in Z. Its actual-target hard replacements h_j->z and F_i(h_j)->F_i(z). The local minimality of u_j for Q_{s_j}+k_n||C_n.||² within u_j+Y is exact because shear observations are fixed and the full installed target is nonnegative everywhere and zero at u_j. For any fixed compact nonnegative bump v_epsilon with gap heights q_i=F_i(z)/a_i at the sites and zero shear, h_j+v_epsilon/k_n is feasible with the same shear observations. Therefore
$$
Q_{s_j}[u_j]+k_n\|C_nu_j\|²-Q_{s_j}[h_j]
\le k_n^{-1}(2Q_{s_j}(h_j,v_\epsilon)+\|C_nv_\epsilon\|²)
+k_n^{-2}Q_{s_j}[v_\epsilon].
$$
For fixed epsilon the first coefficient tends to 2Q_d(z,v_epsilon)+||C_nv_epsilon||². Let epsilon downarrow0 only after taking limsup with k_n->infinity. Since the finite hard pressure has no punctured mass in the shrinking support in the limit, this coefficient tends to -L_n(z). Combining with the exact square terms of G490a and L_n(h_j)->L_n(z) proves
$$
\boxed{
k_n\|u_j-h_j\|_Y²\to0,\qquad
k_n a_i g_i(u_j)(p_i)\to F_i(z)\quad\text{for every }i.}\tag{G491a}
$$
This argument uses actual-target local minimization, not division of the joint O(1/k_n+1/k_t) expansion by 1/k_n; it therefore applies even if shear dominates that expansion. For shear, decompose u_j=u_{0,j}+J_t p_j in the full problem and use the exact minimizing p_j of G478a (two-sided lift variations). Since u_{0,j}->z strongly,
$$
\boxed{k_t C_tu_j\to-J_t^*Q_d z.}\tag{G491b}
$$
These are weighted tangential forces; for the scalar normal rows k_n C_nu_j tends to F_i(z)/sqrt(a_i). The physical unweighted normal spring force in the no-half convention is k_n a_i g_i. No assertion of convergence to a unique hard field is needed.

Set tau_n=1/k_n, tau_t=1/k_t and assume tau_n/(tau_n+tau_t)->theta in [0,1] along the subsequence. The upper proof G490b is evaluated at its actual cluster z, whereas the matching lower bound is the maximum over Z. Thus every cluster z must satisfy
$$
\boxed{
z\in\arg\max_{\zeta\in Z}
[\theta L_n(\zeta)+(1-\theta)S(\zeta)] .}\tag{G491c}
$$
This is a necessary leading-order mode-selection rule. It does not imply that every maximizer occurs as a cluster (higher-order terms can select a subset), nor distinguish modes tied in both coefficients. At theta=0 or 1 the dominant group determines this necessary rule, but BOTH actual force convergences still hold by the separate local and shear arguments. As an additional consequence, the soft scalar pressure converges without concentration along these sequences: the G424 fixed-test identity gives limiting measure mu_z+(F_lim-F_z)delta_0, with F_lim=F_z by G491a, so the concentration coefficient vanishes. Positivity then gives uniformly vanishing local soft mass near the point along the sequence (finite initial terms have no atoms at the scalar site by G427/G485). This conclusion about soft pressure follows from the local energy comparison, not from directly applying the pinned-gap radial lemma to soft fields.

## 204. Scope after G491 (stage 886)

G487 proves a strict 3/5 radial-defect upper bound and the cancellation of lower-order Fourier terms. G488 proves automatic uniform mass bounds and nonconcentration for individually finite pinned scalar pressures, including strong-limit closure of that branch. G489 gives the explicit scalar anisotropic/mixed kernel criterion and its open isotropic neighborhood. G490 derives the sharp joint coefficient from individual finiteness of actual-target replacements, removing separate uniform mass/nonconcentration hypotheses in this class; G491 establishes both force limits at arbitrary relative stiffness speeds, necessary mode selection and consequent soft-pressure nonconcentration. No proof of individual finite pressure of actual reference replacements or exclusion of the infinite-pressure regime is given. General vector-gap radial estimates, sharp divergent pressure rates and coefficients, count-uniform placement, design-dependent prestress, actual reference/folded Green/reaction benchmarks, G179–G224 recovery and independent continuum audit remain open. Fixed positive connector clearance, full domains and simple linear averaged shear are unchanged. Journal theorems unchanged. The small symbolic script was executed; no FE, full regression or experiment.


## 205. Sharp radial contraction and a common elliptic metric (G492; stage 887)

Retain G487's notation, with \(a=|Y|^2,\ b=|e-Y|^2,\ |e|=1\). The exact sharp constant is
$$
\boxed{\theta_*=\sup_{|Y|\ge1}J(e,Y)=\mathrm e/2-1.}\tag{G492a}
$$
For \(b<a\) and \(a\ge1\), G487 gives \(J\le0\). For \(b\ge a\), put \(t=b/a\). Then
$$
J=a[t-1-(1+t)\log(t)/2]+\log(t)/2
\le t-1-t\log(t)/2,
$$
since \(\log t\ge2(t-1)/(t+1)\), \(a\ge1\). The last function has its global maximum at \(t=\mathrm e\). Equality is feasible at \(a=1,b=\mathrm e\): the distance between two unit vectors ranges from 0 to 2. This proves sharpness, not merely an upper bound.

For later cross-gap terms a bound on the entire plane is needed, because the nearest zero of one gap need not be nearest for another. In fact
$$
|J(e,Y)|\le2,\quad -1\le1-J(e,Y)\le3.\tag{G492b}
$$
Exchange \(a,b\) to reduce to \(b\ge a\). If \(a+b\ge1\), the triangle inequalities give \(0\le a+b-1\le2\sqrt{ab}\). Since \(\sqrt{ab}\log(b/a)\le b-a\) (the hyperbolic sine inequality), \(0\le J\le (b-a)/(a+b)\le1\). If \(a+b<1\), use \(0<1-a-b\le2\sqrt{ab}\) to obtain \(0\le J\le2(b-a)\le2\). Extend continuously at \(Y=0,e\); the limiting values are 1 and -1. The far estimate of G487 is unchanged. These global bounds need not be sharp.

The sharp exterior bound also holds for every scalar elliptic-square principal kernel \(E(x)=c|A x|^2\log|Ax|\), \(c>0\), \(A\) invertible, with no restriction on its condition number. Use coordinates \(X=Ax\), choose the nearest contact in the metric \(|Ax|\), and apply the same radial defect in \(X\). The defect kills quadratic polynomials, so a quadratic ambiguity in the fundamental kernel has no effect. Fixed invertible linear coordinate changes preserve the energy and lower-order source estimates of G487b, with constants allowed to depend on \(A\). This extends G489 beyond its open isotropic neighborhood for this entire elliptic-square class; arbitrary quartic symbols are not asserted to have this form.

## 206. A coupled vector-pressure contraction theorem (G493; stage 888)

At each fixed interior pin, use independent compatible gap coordinates \(g\in\mathbb R^m_+\), with ALL these gap values pinned to zero in the hard problem. The local gap tests have a bounded compatible right inverse with fixed compact cutoffs and the necessary averaged-shear correction, as in G483/G486. In one fixed linear spatial coordinate system the principal gap Green matrix is
$$
E(X)=M |X|^2\log |X|,\qquad M=M^T>0.
$$
This includes a common elliptic metric as in G492; \(M\) absorbs the positive dimensional normalization. Assume the G487b lower-source estimates componentwise, including the bounded smooth correction independently of pressure mass; for strongly convergent fields and targets assume the corresponding uniform little-o defect. These hold by the G487b Fourier argument for the common scalar principal kernel and bounded, strongly precompact degree -3/-4 lower sources. They are explicit local source hypotheses, not consequences of arbitrary geometric-stiffness operators.

Define \(\gamma_{jl}=1\) if \(M_{jl}\ge0\), and \(\gamma_{jl}=3\) otherwise. Suppose there exists \(w\in(0,\infty)^m\) with
$$
\boxed{\delta_j=(1-\theta_*) M_{jj} w_j
-\sum_{l\ne j}\gamma_{jl}|M_{jl}|w_l>0\quad(j=1,\dots,m).}\tag{G493a}
$$
The condition is finite and checkable: for the nonnegative matrix \(A_0\) with zero diagonal and entries \((A_0)_{jl}=\gamma_{jl}|M_{jl}|/[(1-\theta_*)M_{jj}]\), it is equivalent to \(\rho(A_0)<1\). Indeed \(A_0w<w\) bounds its weighted maximum-row norm strictly below one, and conversely \(w=(I-A_0)^{-1}\mathbf1=\sum_{k\ge0}A_0^k\mathbf1>0\). The inverse gives explicit weights. The signed coefficients exploit the one-sided bounds in G492b.

Consider a bounded family of actual locally stationary pinned hard fields, each having individually finite punctured component pressures \(\mu_l\ge0\) supported on \(g_l=0\). Fix a common nonnegative cutoff \(\chi=1\) near the pin. Write \(m_l=\int\chi\,d\mu_l,\ t_l=T_l(\chi)\), \(F=m-t\) and the exact local representation \(g=E*(\chi\mu-F\delta_0)+U\). The vector \(t\) is uniformly bounded by fixed compatible tests; annular pressures are uniformly bounded by positive tests. As in G487b, local equilibrium bounds the COMBINED source in \(H^{-2}\) independently of pressure mass. Finite measures give differentiability of all gaps and the leading logarithmic expansion of G485:
$$
g_j(r e)=-(MF)_j r^2\log r+o(r^2|\log r|).
$$
The affine terms vanish since \(g_j(0)=0\) is an interior minimum. Thus \((MF)_j\ge0\); strict positivity isolates the j-th zero. It is NOT necessary that \(F_j\ge0\).

Let \(R=\max_l m_l/w_l\), and choose j attaining it. For \(R\) large, \((MF)_j\ge R(M_{jj}w_j-\sum_{l\ne j}|M_{jl}|w_l)-O(1)>0\) by (G493a). If there is no j-contact in the fixed inner disk, its mass is bounded by the annular estimate and so is R. Otherwise the nearest punctured j-contact \(r e\) exists and is isolated from zero for this field. Both \(g_j\) and its gradient vanish there. Apply the radial defect to row j, giving
$$
(MF)_j=\sum_l M_{jl}\int J(e,Y/r)\chi(Y)d\mu_l(Y)+O(1).
$$
Only the j-th pressure support is guaranteed to satisfy \(|Y|\ge r\). Use G492a for that term and the entire-plane bound G492b for the other terms. Substituting \(F=m-t\) yields
$$
(1-\theta_*)M_{jj}m_j-\sum_{l\ne j}\gamma_{jl}|M_{jl}|m_l\le C.
$$
The left side is at least \(R\delta_j\), proving a uniform bound for every \(m_l\) and \(F_l\). This proof does not select a shared nearest contact, assume a common active set, or neglect cross-gap forces.

For strong energy/target convergence to a pinned locally stationary hard limit, bounded positive measures have subsequential weak measure limits \(\chi\mu_*+v\delta_0\), \(v\ge0\), by convergence of fixed residual tests away from zero. The limit has finite punctured mass, and \(F_{\rm seq}\to F_*+v\); its own leading log signs give \(MF_*\ge0\) componentwise. Suppose \(v\ne0\). Pick j maximizing \(v_j/w_j\). Then \((Mv)_j>0\), hence \((MF_{\rm seq})_j>0\) eventually, and j has punctured contacts at distances \(r\to0\) by concentration of its own measure. Apply the nearest-contact identity. At every fixed positive distance its kernel tends uniformly to zero by G487a; its remainder tends to zero by the uniform little-o of G487b. On the inner ball use G492a on the diagonal and G492b on off-diagonals; first pass to the sequence limit at a radius with zero limiting boundary mass, then shrink that radius. This gives
$$
(MF_*)_j+(1-\theta_*)M_{jj}v_j-\sum_{l\ne j}\gamma_{jl}|M_{jl}|v_l\le0,
$$
contradicting \((MF_*)_j\ge0\) and (G493a). Consequently \(v=0\), every component is nonconcentrating, and \(F_{\rm seq}\to F_*\). Finite initial members do not affect uniform vanishing mass. This proves the vector analog of G488 for this explicit coupling class, and strong-limit closure of the individually finite branch. No proof that every local hard pressure is individually finite is implied; no restriction on modal multiplicity, contact itinerary, or the number of retained gaps is used.

## 207. Mechanical realization and exact material threshold (G494; stage 889)

For parallel uncoupled isotropic plates with positive bending rigidities \(D_a\), let \(L\) be the independent signed incidence rows defining the gap coordinates. The principal compliance matrix is exactly
$$
M=(8\pi)^{-1}L\,\operatorname{diag}(D_a^{-1})L^T.
$$
This follows by applying the scalar biharmonic inverse to the equilibrium loads \(L^T\mu\) and taking the gaps by L; no independent minimization of incompatible membrane strains is used. If all plates have a common elliptic-square metric the same expression holds up to its common positive normalization. Linear footprint shear enters the lower source, not this principal matrix, under the source/lift hypotheses.

For the physical successive-gap three-sheet stack \(g_1=w_2-w_1,\ g_2=w_3-w_2\), with identical outer rigidities \(D_o\) and middle rigidity \(D_m\), the scaled M has diagonal \(D_o^{-1}+D_m^{-1}\) and off-diagonal \(-D_m^{-1}\). Equal weights give the exact threshold for the SUFFICIENT test (G493a):
$$
\boxed{D_m/D_o>3/(2-\mathrm e/2)-1.}\tag{G494a}
$$
Indeed its nonnegative test matrix has two equal off-diagonal entries and spectral radius equal to that entry. This is a nontrivial coupled physical class with two simultaneous gaps, not an assertion of necessity for pressure nonconcentration itself. Equal-rigidity three-sheet stacks do not pass this test; the earlier local singular examples G469/G470/G474 remain admissible. The two-sheet reference has just one independent gap and needs no coupling test. Its free longitudinal edges and strictly interior connector positions are unchanged.

## 208. Full vector normal–shear sharp law in the contraction class (G495; stage 890)

Use G490's actual-target local replacement, ambient finite-rank coercivity, compact prescribed G, fixed finite pin layout, G478's bounded normal-invisible contact-lineality shear right inverse (not necessarily G-null), and G486's complete gap observations \(C_{n,i}=N_i g_i(p_i)\), \(N_i\) injective on the independent gap coordinates. At each pin assume the local orthant vector class of G493, including its source conditions, or the scalar case G492/G489. Assume only individual finite punctured pressure of each actual-target hard-normal replacement for all sufficiently large joint stiffnesses (also on the hard-shear slice if considered). The replacement keeps the ACTUAL shear observations unchanged. The global critical set is not assumed simple or isolated.

Let \(W_i=N_i^T N_i>0\),
$$
q_i^*(F)=\arg\max_{q\ge0}(2F^Tq-q^TW_i q),\quad
L_i(F)=\|N_i q_i^*(F)\|^2 .
$$
The solution is equivalently the projection of \(N_i^{\dagger T}F\) onto \(N_i\mathbb R_+^{m_i}\), as in G486a. In finite dimension it has a closed finite active-set evaluation: for every subset I, set \(q_I=W_{II}^{-1}F_I,\ q_{I^c}=0\), retain precisely candidates with \(q_I\ge0,\ (Wq-F)_{I^c}\ge0\) (including I empty); all retained candidates give the same unique q. This enumerates force coordinates only, not contact active sets in the plate. Complementarity gives \(q^T(Wq-F)=0\); the strong square bound
$$
2F^Tq-q^TWq\le L_i(F)-\|N_i(q-q_i^*(F))\|^2
$$
follows by expanding the objective difference and the nonnegative residual.

For normalized soft critical \(u\) at \(s=\lambda(k_n,k_t)\), let \(h\) be its actual-target hard-normal replacement as in G490. The same admissible cutoff comparison gives
$$
Q_s[u]+k_n\|C_nu\|^2
\ge Q_s[h]-k_n^{-1}\sum_iL_i(F_i(h))
+c_Y\|u-h\|_Y^2
+k_n\sum_i\|N_i(g_i(u)(p_i)-k_n^{-1}q_i^*(F_i(h)))\|^2 .
$$
Here the remaining cutoff direction reaches a hard feasible field; the removed test is cone-valued, so its pressure work is nonnegative. This proves the inequality directly, including its strong square remainder. Since \(C_th=C_tu\), apply G478 at s to h and drop the nonnegative square terms. Uniform mass and force bounds of G493 give \(d-s=O(k_n^{-1}+k_t^{-1})\), exactly by the compactness and local-coercive comparison of G490b: along each hardening sequence u converges strongly on a subsequence to a simultaneous hard critical z, and the fixed cutoff interpolation from u to z with shear correction makes h converge strongly to z too. The shear-hard part of h then has G-work tending to one. No global secant gap is needed.

Every global hard critical z is individually finite in all gap components. Indeed an infinite punctured component pressure gives unbounded negative work of fixed compatible nonnegative bump tests in that component with prescribed unit pin value (G422/G433: the cutoff difference has zero pin value, and its nonnegative pressure work diverges as the inner bump shrinks). These tests have zero averaged shear by the local lift. A trial z plus a fixed bump divided by k on the diagonal gives arbitrarily large lower bounds on \(k(d-\lambda(k,k))\), contradicting the preceding inverse bound. The same argument does not prove finiteness of every hard replacement, which remains the stated hypothesis.

By G493 (or G488/G489), replacement forces converge to the hard forces and the force map is continuous on the strongly compact hard critical set \(\mathcal Z\). The upper coefficient follows by dropping the strong square terms and exact shear shorting at s. For the lower coefficient choose any fixed z and use the cone-valued shrinking lifts of \(q_i^*(F_i(z))\), then the shear-lineality variation \(-J_t J_t^*Q_d z/k_t\), as in G486. Take the stiffness limit before shrinking the supports; all fixed-direction quadratic cross terms are \(O((k_n^{-1}+k_t^{-1})^2)\), and finite punctured pressure makes the bump pressure work tend to zero. Subsequence compactness of the ratio of compliances proves uniformity for all relative speeds. Thus
$$
\boxed{d-\lambda(k_n,k_t)=
\max_{z\in\mathcal Z}\left[
\frac{\sum_i L_i(F_i(z))}{k_n}+
\frac{\|J_t^*Q_d z\|^2}{k_t}\right]
+o(k_n^{-1}+k_t^{-1}).}\tag{G495a}
$$
The same z supplies both contributions. This is a full-domain conditional sharp coefficient with no separate uniform mass/nonconcentration hypothesis in the coupled class, including multiple modes and arbitrary relative stiffness speeds. It is not an elementary evaluation of the hard fields or an unconditional finite-pressure theorem.

## 209. Vector reaction selection and the contact atom defect (G496; stage 891)

Under G495, along a convergent critical subsequence \(u\to z\), apply actual-target local minimality to h plus a fixed compatible positive bump divided by \(k_n\) with pin values \(q_i^*(F_i(z))\). The shear observations stay unchanged. Take the stiffness limit before shrinking the bump supports, exactly as in G491. The local upper coefficient tends to \(-\sum_i L_i(F_i(z))\). Combining with the strong square remainder in G495 proves
$$
k_n\|u-h\|_Y^2\to0,\qquad
k_n g_i(u)(p_i)\to q_i^*(F_i(z)),\qquad
k_t C_tu\to-J_t^*Q_d z.\tag{G496a}
$$
Injectivity of N gives the unweighted gap limit. The last equality is the exact G478 shear inverse at the actual target. No comparison of the sizes of \(k_n,k_t\) is needed. In particular the normal spring force in gap coordinates tends to \(W_iq_i^*\), not necessarily the effective hard point force \(F_i\).

The soft positive dual pressures on a fixed interior cutoff, INCLUDING possible atoms, satisfy \(T_u=\mu_u-k_n W_i g_i(u)(p_i)\delta_{p_i}\) by local stationarity and the compatible zero-shear tests. Their masses are uniformly bounded by fixed cutoff work and (G496a). Hence the weak measure limit at each pin is
$$
\boxed{\mu_u\rightharpoonup \mu_z+
[W_i q_i^*(F_i(z))-F_i(z)]\delta_{p_i}.}\tag{G496b}
$$
This is on compact interior tests; \(\mu_z\) denotes punctured hard pressure extended by zero at the pin. The defect is in the positive orthant and complementary to \(q_i^*\). Thus absence of a limiting contact atom is equivalent to \(W_i q_i^*=F_i\) (equivalently \(W_i^{-1}F_i\ge0\)). The conclusion concerns the limit of TOTAL soft pressure, not a claim that each soft pressure is atom-free. Even with finite hard pressures one must not silently identify the hard effective force with the actual spring force in a general vector cone. Algebraic example: \(W=\left(\begin{smallmatrix}2&1\\1&2\end{smallmatrix}\right)\), \(F=(1,0)^T\), \(q^*=(1/2,0)^T\), defect \((0,1/2)^T\). This is an admissible force-coordinate example, not a constructed global plate equilibrium. Scalar positive hard force recovers G491 without a defect.

If \(\theta=(1/k_n)/(1/k_n+1/k_t)\) has a limit, the actual cluster z must maximize \(\theta\sum_i L_i(F_i(z))+(1-\theta)\|J_t^*Q_d z\|^2\), by the upper coefficient evaluated at z and matching lower maximum. This remains necessary only, not sufficient to realize every tied maximizer.

## 210. Scope after G496 (stage 891)

G492 evaluates the sharp exterior constant and extends it to every common elliptic-square metric. G493 gives a sufficient signed spectral-radius condition for uniform vector finite-pressure bounds, nonconcentration and closure; G494 gives a coupled three-sheet realization. G495–G496 transfer the result to the complete normal/shear spectral coefficient and separate force limits, exposing the vector contact atom defect. Remaining: individual finiteness of actual reference replacements, general vector systems outside the strict coupling test (including equal-sheet chains), general anisotropic quartic kernels without a common elliptic-square metric, sharp divergent-pressure rates, varying-count uniformity, design-dependent prestress, actual reference/folded benchmark evaluation, G179–G224 recovery and independent continuum review. No journal theorem is changed. The algebraic checks do not validate continuum regularity or the actual reference branch.


## 211. Sharp converse and upper coefficient of the general saturation law (G497; stage 892)

Retain G401's full compatible energy space V, weakly closed homogeneous cone H, bounded nonnegative B, compact prescribed nonnegative G, bounded finite normal and averaged linear shear observations C, and B+||C.||² coercive on H. The finite positive hard ceiling d is attained. All units are consistently scaled and forms use the no-common-half convention. C can include any fixed positive weights on both channels, or be restricted to a hard slice. No pressure measure, contact regularity, lift or simple mode is required. Set Delta(k)=d-lambda(k), and use the raw monotone modulus F(r) in G401 (not its concave majorant).

For any alpha>0, beta=2alpha/(1+alpha), the following equivalence includes the exact constants:
$$
\boxed{\Delta(k)\sim A k^{-\alpha}\quad\Longleftrightarrow\quad
F(r)\sim a r^\beta,\qquad
a=\frac{(1+\alpha)A}{(\alpha A)^{\alpha/(1+\alpha)}}.}\tag{G497a}
$$
Here A>0, a>0. The forward modulus-to-deficit direction and inverse constant are G402. For the NEW converse use G425a: by concavity of lambda and comparison of secants at (1±epsilon)k, every normalized critical u_k satisfies
$$
r_k^2=\|Cu_k\|^2\sim\alpha A k^{-\alpha-1}
$$
uniformly over the choices of u_k (first take k to infinity, then epsilon to zero). The exact identity F(r_k)=Delta(k)+k r_k² follows from G401b and the critical field itself. For arbitrary small r>0 choose k=(alpha A/r²)^(1/(alpha+1)). Then r_k/r->1. More precisely the critical observations at (1+epsilon)k and (1-epsilon)k bracket r for sufficiently small r. Monotonicity of F and F(r_k)~(1+alpha)A k^-alpha squeeze F(r)/r^beta to the stated a on letting epsilon decrease to zero. This proves the converse for the RAW modulus even when it is not concave. No differentiability of lambda or contact itinerary is assumed.

Without assuming any asymptotic equivalent there is also the exact upper coefficient identity, including zero and infinity:
$$
\boxed{
\limsup_{k\to\infty}k^\alpha\Delta(k)
=(1-\beta/2)(\beta/2)^{\beta/(2-\beta)}
\left[\limsup_{r\downarrow0}F(r)/r^\beta\right]^{2/(2-\beta)}.}\tag{G497b}
$$
For the upper bound use G402's localization r<=sqrt(d/k) and any strict finite upper power bound near zero. For the lower bound choose any positive a strictly below the modulus limsup and a sequence r_j down to zero with F(r_j)>=a r_j^beta. Set k_j=(a beta/2)r_j^(beta-2); evaluation in G401b gives exactly the claimed constant with a. Let a increase to the limsup (or to infinity). The zero and infinite cases follow by the same one-sided arguments. This is a sharp static coefficient criterion for all positive exponents, including faster than inverse saturation; it is not a claim that a positive power or a limit must exist. G406's logarithmic example remains valid.

## 212. General multichannel force sensitivity and anisotropic hardening (G498; stage 893)

Continue G401 with m independent positive stiffness parameters (normal and two linear shear groups, or any fixed grouping), C their stack, joint hard ceiling d, and k_j>0. Let Z(k) be the full set of G-normalized minimizers. Write x_j(u)=||C_j u||² and Delta(k)=d-lambda(k). Local uniform bounds on the minimizers follow from min(1,k_1,...,k_m)>0 and joint coercivity; weak limits of near minimizers at convergent positive k are minimizing fields by compact G, finite observations and lower semicontinuity of B. For every real vector h, for sufficiently small positive epsilon with k+epsilon h positive, comparison of minimizing trials at the two parameter points yields
$$
\lambda'(k;h)=\min_{u\in Z(k)}h\cdot x(u),\qquad
\partial\Delta(k)=\operatorname{conv}\{-x(u):u\in Z(k)\}.\tag{G498a}
$$
The derivative is right directional; the subdifferential is the convex subdifferential on the open positive orthant. Indeed the first formula follows by the same two trial inequalities as G425, now in direction h of either sign. The derivative of the convex Delta is the support of its subdifferential, so separation and compactness of the observation image prove the second equality. The individual -x(u) are subgradients directly from the affine trial bound. This does not assert that every convex mixture is an actual field.

Now let positive a_j and delta be arbitrary scaling exponents. Suppose the following FINITE pointwise limit exists on the entire open positive orthant:
$$
P(b)=\lim_{t\to\infty}t^\delta\Delta(t^{a_1}b_1,\ldots,t^{a_m}b_m).\tag{G498b}
$$
There is no prescribed relation between the hardening speeds; this is a conditional asymptotic profile theorem, not an assumption of power behavior for every cone. P is nonnegative, convex, coordinatewise nonincreasing, continuous on the open orthant and locally uniformly approached. For the latter, finite convex pointwise limits on an open finite-dimensional convex set are locally uniform; alternatively monotonicity in each coordinate brackets the functions on compact boxes by finitely many grid vertices and continuity of the convex limit controls the mesh error. Substitution t'=ct gives the exact weighted homogeneity
$$
P(c^{a_1}b_1,\ldots,c^{a_m}b_m)=c^{-\delta}P(b).
$$
At every differentiability point b, apply the subgradient inequality to b±epsilon e_j for the scaled convex functions and pass to the limit at fixed epsilon, then epsilon down to zero. For EVERY selected actual critical u_t,
$$
\boxed{t^{\delta+a_j}\|C_j u_t\|^2\longrightarrow-\partial_jP(b),\qquad
t^{\delta-a_j}\|k_j C_j u_t\|^2\longrightarrow-b_j^2\partial_jP(b).}\tag{G498c}
$$
The limits are uniform over the critical choices by the same squeeze. These are weighted channel force norms, not vector signs or component directions. At nondifferentiability points the scaled observation vectors are bounded by fixed coordinate secants and every cluster of their negatives lies in partial P(b). This is an inclusion only, not realization of every subgradient. Differentiating weighted homogeneity, or testing the subgradient inequality in the two directions of the smooth weighted scaling curve, yields for any v in partial P(b):
$$
\boxed{\sum_j a_j b_j(-v_j)=\delta P(b).}\tag{G498d}
$$
Thus the weighted sum of scaled actual channel works has this same limit even at a nonsmooth modal switch. For a common scaling a_j=1, this reduces to Euler's relation for a homogeneous deficit coefficient of degree -delta. No shear lift or local pressure condition is needed for these sensitivity statements.

## 213. Inverse multichannel release surface and exposed directions (G499; stage 894)

Let x>=0 denote SQUARED channel observations and define f(x)=max(d-B[u]) on H,G=1 with ||C_j u||²<=x_j, using joint hard fields as feasible zero-observation trials. Compactness and monotonicity are as in G401/G406. Then Delta(k)=sup_x(f(x)-k dot x) for k>=0 (for zero parameters use sup or inf without demanding attainment). The exact smallest closed coordinatewise nondecreasing concave majorant of f is
$$
\widehat f(x)=\inf_{k>0}[\Delta(k)+k\cdot x].\tag{G499a}
$$
Proof: affine majorants with nonnegative slopes follow from separation of the closed convex hull of the downward hypograph on the positive orthant, equivalently Fenchel biconjugacy of the negative function extended by +infinity outside the orthant. Any finite-slope majorant on the unbounded orthant must have nonnegative coefficients since f>=0. Slopes zero in some coordinates can be approximated by adding epsilon to every coordinate: Delta(k+epsilon 1)->Delta(k) by a fixed near-maximizing trial and monotonicity. The formula is valid on boundary points by the same closed-hypograph argument. It characterizes what all stiffness-response data identify, not the entire nonconvex f.

Under G498b, define x_t(q)_j=t^(-delta-a_j) q_j for q_j>0. Then
$$
\boxed{\lim_{t\to\infty}t^\delta\widehat f(x_t(q))
=\inf_{b>0}[P(b)+b\cdot q].}\tag{G499b}
$$
Upper bound: test fixed b. For the lower bound select near-minimizing b_t>0 of t^delta Delta(t^a b_t)+b_t dot q. Its components are bounded because each q_j>0 and Delta>=0, and a fixed b gives a bounded upper trial. Replace each b_{t,j} by max(b_{t,j},epsilon), decreasing the deficit part and increasing the linear part by at most epsilon sum q_j. Now the argument lies in a fixed compact subset of the open orthant; local uniform convergence in G498 gives the lower bound by the right side minus epsilon sum q_j. Let epsilon decrease to zero. No bound on the location of the minimizing b away from zero is assumed. For q with zero components this compactness argument does not establish the limit.

There is additional RAW, rather than concavified, identification. At a differentiability point b of P, set q=-grad P(b). For any actual minimizer at t^a b, its squared observations x(u_t) satisfy t^(delta+a_j)x_j(u_t)->q_j. Moreover exact equality f(x(u_t))=Delta(t^a b)+(t^a b) dot x(u_t) holds, so the scaled raw value tends to P(b)+b dot q. If all q_j>0 this yields the fixed-direction result
$$
\boxed{\lim_{t\to\infty}t^\delta f(x_t(q))=P(b)+b\cdot q.}\tag{G499c}
$$
For the upper bound use the supporting stiffness t^a b. For the lower bound choose a critical field at (ct)^a b with fixed c>1. Each of its observations is eventually below x_t(q) by strict positivity of q and a_j+delta>0; its scaled raw value tends to c^-delta[P(b)+b dot q]. Let c decrease to one. This removes the concavification at exposed positive observation directions, without assuming a convex attainable energy surface. At zero-gradient coordinates only the moving-observation statement was proved. G497 supplies a complete scalar converse; the multichannel surface may still be unrecoverable at nonexposed directions.

## 214. Exact curvature-driven release with zero hard normal reaction (G500; stage 895)

The directional lower estimates G411/G423 and the finite-pressure sufficient result G495 must not be reversed without proof. Here is a counterexample to any unrestricted global coefficient based ONLY on the hard critical reactions, even with one unique hard mode, bounded (indeed zero) hard normal reaction and an exactly eliminable active linear shear spring. This is a finite-dimensional abstract cone, not a physical plate contact solution.

For p>1 let V=R^4 with coordinates (x,y,z,h) and
$$
H=\{z>0,\ x\ge |y|^p/z^{p-1},\ h\in R\}^{\rm closure},\quad
B=x^2+y^2+2z^2+h^2-2zh,\quad G=y^2+z^2,\quad
C_nu=x,\quad C_tu=h.
$$
H is the closed perspective epigraph cone of the convex power |y|^p, times a free shear direction. Its z=0 slice has y=0,x>=0. B is positive definite (B=x²+y²+z²+(h-z)²); G is nonnegative. The simultaneous hard normalized field is uniquely u_*=(0,0,1,0); d=2. Its residual Q_d u_*=(0,0,0,-1), so the normal hard directional coefficient on the hard-shear cone vanishes, with exact hard shear force 1. The shear right inverse is the h-coordinate, contact-lineality and G-null. No contact pressure regularity claim is involved in this example.

Minimize exactly over h=z/(1+k_t), and x=z|y/z|^p (z>0 on G=1). Put r=(y/z)²>=0, K=1+k_n, a_t=k_t/(1+k_t). The complete quotient gives
$$
\boxed{d-\lambda(k_n,k_t)=\frac1{1+k_t}+
\max_{r\ge0}\frac{a_t r-Kr^p}{1+r}.}\tag{G500a}
$$
On the shear-hard slice use a_t=1 and zero first term. For positive k_t the unique maximizing r>0 solves
$$
a_t=K[p r^{p-1}+(p-1)r^p],\qquad
d-\lambda=\frac1{1+k_t}+(p-1)K r^p.\tag{G500b}
$$
The derivative sign follows from strict increase of the bracket from zero to infinity; the identity follows by substitution. For integer p the unique positive root is algebraic; the formula is exact for any real p>1 as a monotone scalar characteristic equation. Since a_t lies in [1/2,1] for k_t>=1, uniformly in this entire range,
$$
r=(a_t/(pK))^{1/(p-1)}(1+O(K^{-1/(p-1)})).
$$
Consequently as both stiffnesses grow independently,
$$
\boxed{d-\lambda(k_n,k_t)=k_t^{-1}
+(p-1)p^{-p/(p-1)} k_n^{-1/(p-1)}
+o(k_t^{-1}+k_n^{-1/(p-1)}).}\tag{G500c}
$$
On the shear-hard slice the normal rate alone is k_n^-1/(p-1). For p=2 the exact leading coefficient is 1/4 despite the ZERO hard normal reaction. For p>2 the rate is slower than inverse; for 1<p<2 it is faster than inverse but never reaches the ceiling at any finite normal stiffness. These facts do not contradict G404 (the cone is nonpolyhedral) or G495 (its special local replacement hypotheses are absent).

Actual spring forces satisfy
$$
k_n x=\frac{k_n r^{p/2}}{\sqrt{1+r}}
\sim p^{-p/[2(p-1)]} k_n^{(p-2)/[2(p-1)]},\qquad
k_t h=\frac{k_t}{(1+k_t)\sqrt{1+r}}\to1
$$
as both grow, with identical normal asymptotics if shear is hard. In particular p=2 gives normal force limit 1/2, and p>2 gives an unbounded actual normal force despite a zero hard normal directional coefficient. The mechanism is quadratic negative work in a tangent direction y that can be approached only through a higher-order positive opening x. It demonstrates why one cannot deduce actual soft force bounds, sharp inverse coefficients or finite attainment just from hard critical stationarity, even when there is no multiplicity or shear ambiguity.

## 215. Second-order geometric criterion for the zero-directional-release branch (G501; stage 896)

Work in the general G401 model, possibly with shear already hard and B including fixed nonnegative springs. Assume additionally B is coercive modulo finite rank on the ambient Hilbert space, as in G476. This gives strong compactness of the hard critical set Z and strong subsequential convergence to Z for normalized improving fields with r=||Cu||->0: weak limits are hard with G=1, B<=d, hence B=d at the limit and the B-energies converge; adding the finite-rank stabilization gives norm convergence. Require the following zero-directional-release condition (not automatic from hard stationarity):
$$
Q_d(z,v)\ge0\quad(z\in Z,\ v\in H).
$$
It holds for G500 on the hard-shear slice, where Q_d z=0. For every normalized feasible field u choose a nearest z in the compact Z; by Q_d[z]=0, expansion gives
$$
d-B[u]=-2Q_d(z,u-z)-Q_d[u-z]
\le \|Q_d\|\operatorname{dist}(u,Z)^2.\tag{G501a}
$$
The first term is nonpositive by the stated condition. More precisely the right side can use the negative part of the secant quadratic rather than its operator norm. This is a static second-order energy estimate; it does not require positivity of Q_d on all secants.

Suppose only for IMPROVING fields (B[u]<d) with sufficiently small r one can prove the metric estimate dist(u,Z)<=L r^gamma, gamma>0. Then F(r)<=||Q_d|| L² r^(2gamma) for sufficiently small r (use the actual observation of each maximizing field). For 0<gamma<1, G402 gives the explicit bound
$$
\boxed{\Delta(k)\le
A(1-\gamma)(A\gamma)^{\gamma/(1-\gamma)}
 k^{-\gamma/(1-\gamma)}\quad\text{for sufficiently large }k,\quad A=\|Q_d\|L^2.}\tag{G501b}
$$
For gamma>=1 G401c gives a finite exact endpoint (F=O(r²) near zero and bounded globally). If A=0 the directional assumption itself implies no improving fields. These conclusions are conditional on the metric estimate; it is not inferred from compactness alone.

Sharpness of the exponent relation: G500 on the hard-shear slice has r_port=x and an improving field with y/z=v, x/z=|v|^p. Its distance to u_* is of order |v| (as v->0), and any nearby normalized field satisfies |y|<=x^(1/p) z^((p-1)/p) and z=sqrt(1-y²), while h=0. Thus on the improving set dist(u,Z)<=L x^(1/p) near x=0, and no higher power holds on this example. The exact law G500c has exponent 1/(p-1)=gamma/(1-gamma). This demonstrates that a second-order geometric mechanism can control the rate even when every first-order hard normal reaction vanishes. For the actual physical plate cone, proving a sharp metric estimate (or a sharper signed secant energy estimate) remains a separate task. No universal metric exponent is asserted.

## 216. Scope after G501 (stage 896)

G497 proves the sharp converse for raw scalar release moduli, and exact upper coefficients without assuming existence of a power asymptote. G498 gives full multichannel directional sensitivity, anisotropic profile force norms and weighted Euler work even at switches. G499 identifies the inverse scaled concave surface and raw exposed positive directions. G500 establishes an exact zero-hard-normal-reaction curvature-release obstruction, with active simple shear, and G501 supplies a static sufficient second-order geometric criterion with sharp abstract exponent. These apply to the full-domain cone formulation with fixed prescribed stress and fixed bounded observations; the example is not a physical plate. No proof of individual finite reference pressure, arbitrary vector pressure contraction, physical metric exponent, sharp divergent reference coefficient, unrestricted count/placement or design-dependent prestress is given. No journal theorem changed. The exact algebraic checks were executed; they do not certify the continuum hypotheses. 


## 217. Sharp scale obstruction to energy-norm contact repair (G502; stage 897)

This result distinguishes metric regularity on all bounded fields from the actual minimizing-field estimates in G417–G419 and G501. Use a physical scalar normal gap on an interior two-sheet disk with no other local contact, a strictly interior pin p, and H² transverse fields. The same local argument applies to an independently compatible scalar gap in a larger network. Lengths and amplitudes below are in fixed dimensionless scales; R is a proof-variation radius, not a change of the actual screw footprint or edge clearance.

For a nonnegative compact H² bump on the unit disk take
$$
\phi(\xi)=(1-|\xi|^2)^3\quad(|\xi|\le1),\qquad \phi=0\quad(|\xi|>1).
$$
The value and first derivative match zero at the boundary. For q>0 and R sufficiently small set g=q phi((x-p)/R). Its pin value is q and the exact Hessian work is
$$
\int |D^2g|_F^2=\frac{q^2}{R^2}\,2\pi\int_0^1
s[(\phi''(s))^2+(\phi'(s)/s)^2]\,ds
=\frac{96\pi}{5}\frac{q^2}{R^2}.\tag{G502a}
$$
For any H² field v on B_(2R)(p), affine cancellation, the H² embedding into continuous functions on the unit disk, and Poincare modulo affine functions give
$$
|v(p)-(v(p+Re_1)+v(p-Re_1))/2|
\le C R\|D^2v\|_{L^2(B_{2R})}.
$$
Indeed after x=p+R y, the left functional kills affine functions and is bounded on H²(B_2); subtract the affine function with mean value and mean gradient of the scaled field and apply Poincare twice. The scaled Hessian norm is R times the original norm. If h is any nonnegative hard gap with h(p)=0, apply this inequality to v=g-h. The center value is q and the two endpoint values are <=0. Hence
$$
\boxed{c q/R\le
\inf_{h\ge0,\ h(p)=0}\|D^2(g-h)\|_{L^2(B_{2R})}
\le \sqrt{96\pi/5}\,q/R.}\tag{G502b}
$$
The upper bound uses h=0. The constants do not depend on q,R; no assumption of radial repair is made. The scaling exponent of this local repair cost is sharp, not the lower numerical constant.

Set q=R. Then g(p)->0, its H² norms stay bounded (its H¹ norm tends to zero), but its distance to the nonnegative pinned gap cone in H² does not tend to zero. Thus **no uniform vanishing metric modulus**, not even a logarithmic one, exists on arbitrary bounded H² feasible gaps. In particular one cannot infer G403a merely from physical positivity and continuity of point evaluation.

For the physical two-sheet realization, add the opposite half-bumps to the two transverse fields on an interior disk. Outside it nothing is changed; both longitudinal free edges remain free. The normal rows at the other distinct pins are unchanged. Under G407's pure membrane shear lift, restore the original averaged linear shear by a correction whose norm tends to zero (the raw H¹ transverse difference tends to zero). A fixed admissible hard base with zero gap on the disk and positive G-work, if available, yields G-normalized examples by positive rescaling: the shrinking bumps are bounded and weakly zero in H² and the geometric form is compact. The bound from below applies to the full compatible energy norm since the gap map to H² is bounded, and to every hard trial irrespective of its shear. The examples have bounded energy; they are NOT proved to lie in the improving sublevel B<d, or to be buckling minimizers. Hence this result does not refute G403a or G501's hypotheses on a restricted improving set, or G419's one-sided minimizing-field repair. It identifies why a uniform strong repair on the entire bounded physical class is the wrong general route.

## 218. Sharp affine-cancelled contact sampling modulus (G503; stage 898)

Use the complete plate contact domain, partitioned into conforming shape-regular triangles of maximum diameter h. Rectangular overlap domains admit such meshes without moving their boundaries. This is a contact-test discretization only: the fields remain in the full H² energy space, not a finite element trial space. Contact at vertices is an outer approximation; no finite vertex list is assumed equivalent to actual contact. For vector gaps take a finite number of fixed contact patches each with compatible continuous H² gap coordinates and a fixed closed convex cone K (in its own compatible finite-dimensional gap space). On a triangle T let I_T g be the affine interpolant of its three vertex values. Then
$$
\boxed{\|g-I_Tg\|_{L^\infty(T)}\le C h_T
\|D^2g\|_{L^2(T)}.}\tag{G503a}
$$
On the reference triangle, point evaluation and the affine interpolation operator are bounded from H² to C^0. Their difference kills every affine function. Subtract an affine approximation and use Poincare modulo affine functions; under the shape-regular affine pullback the Hessian norm on the reference triangle is bounded by C h_T times the physical one (dimension two). This proves (G503a) componentwise, with a fixed finite-dimensional constant for vector gaps. If all sampled values lie in K, I_Tg lies in K by convexity, so dist(g(x),K)<=C h_T||D²g|| on T. In particular for a scalar nonnegative gap,
$$
\boxed{\|(g)_-\|_{L^\infty(\Omega_{\rm contact})}
\le C h\|D^2g\|_{L^2(\Omega_{\rm contact})}.}\tag{G503b}
$$
The usual critical H² point-difference logarithm of G408 is absent because the affine part is reproduced exactly. This bound is sharp in its power on bounded H² fields: on a quasiuniform shape-regular mesh choose an interior triangle with an inscribed disk of radius R comparable to h, and insert the NEGATIVE bump -R phi((x-p)/R) from G502. Every vertex sees zero, the Hessian norm stays fixed, and the maximum negative gap is R. No claim that this example minimizes a sampled buckling quotient is made.

For later uniform coercivity, let H_h consist of the full compatible fields satisfying the finite contact samples, with any already-fixed continuous equality constraints retained. Assume the G401 cone coercivity and ambient elastic coercivity modulo finite rank, namely B+||C.||²+||R_f.||²>=c_0||.||² on the linear space, R_f finite rank; C is the stack of the fixed normal and shear observations. Then B+||C.||² is uniformly coercive on H_h for sufficiently small h. Otherwise take unit u_h with both works tending to zero, pass to a weak cluster limit, and use (G503a) and bounded gap H² norms: at each contact point the gap tends weakly in its finite coordinates and has distance O(h) to K. Thus the limit belongs to H and has zero elastic/port work, hence is zero. The finite-rank R_f converges to zero, contradicting ambient coercivity. No nested mesh sequence is necessary. This proof is for fixed observation maps and fixed patch geometry.

## 219. Exact stiffness-relaxation inequality for contact approximation (G504; stage 899)

Retain G401, G442, G503 and the fixed physical layout. The full elastic/geometric forms are B>=0 and compact prescribed G>=0, the finite positive simultaneous hard ceiling d is attained, and the sample cones are as in G503. Normal work is k||C_nu||², where C_n includes positive square-root base weights; all simple linear averaged tangential groups may have arbitrary independent finite multipliers >=1 or be exactly hard. Denote their vector of multipliers collectively by t. Let lambda(k,t) and lambda_h(k,t) be the true and sampled-contact critical loads, respectively, using exactly the same full domain and normal/shear observations, with infinity meaning an exact kernel constraint. Both use G[u]=1. In addition assume there is a fixed admissible linear-space opening direction v such that every scalar gap of v is >=1 on its contact patch, or for a vector cone K its gap has distance >=1 to the complement in the compatible coordinate space. Also require C_t v=0 for the full stack of tangential groups. This is a uniform opening-direction assumption, not automatic for clamped supports, conflicting contact cycles or arbitrary folded networks. In the parallel frictionless reference with admissible relative constant transverse translation, take that opening translation: its slopes and membrane displacement increments are zero, so averaged linear shear is unchanged. If necessary use a contact-lineality shear lift of G407 to remove its shear observation without changing any gap. No boundary condition is changed to obtain this direction. If the actual supports forbid it the quantitative theorem below does not apply; G442's absolute convergence remains valid.

The sampled normalized minimizers have energy <=d by an actual hard trial, and a uniform energy-space bound from G503 for k>=1 and all t>=1, including infinite groups. Hence there is a fixed C_g such that each sampled field can be repaired to true contact by w=u+epsilon_h v, epsilon_h=C_g h, using (G503a); for vector gaps a ball of radius epsilon_h about epsilon_h g(v) is contained in K and K is closed under addition. The same repair exactly preserves every tangential observation, including all hard tangential constraints. It need not preserve the normal pin equalities; this is the reason we relax only the normal stiffness and subsequently cap it. We have |G[w]-1|+|B[w]-B[u]|<=C epsilon_h uniformly, and G[w]>0 for small h. A direct Young square gives, for 0<theta<=1/2, k'=(1-theta)k,
$$
k'\|a+b\|^2\le k\|a\|^2+
\frac{k(1-\theta)}{\theta}\|b\|^2,\qquad
k\|a\|^2+\frac{k(1-\theta)}{\theta}\|b\|^2-k'\|a+b\|^2
=\frac{k}{\theta}\|\theta a-(1-\theta)b\|^2.
$$
Apply this to a=C_nu, b=epsilon_h C_nv. Test w at the true target lambda(k',t) (equivalently normalize by sqrt(G[w])). Subtract the exact sampled energy and use lambda(k',t)<=d to bound the normalization difference. The tangential spring energies are unchanged even if some t multipliers are arbitrarily large. Thus for every finite k>=1,
$$
\boxed{
0\le e_h(k,t):=\lambda(k,t)-\lambda_h(k,t)
\le \lambda(k,t)-\lambda((1-\theta)k,t)
+C h+C k h^2/\theta .}\tag{G504a}
$$
Constants depend on fixed observation weights, physical geometry and v, not k,t,h. No pressure measure or critical-mode regularity is used. For comparison a direct same-k repair gives e_h<=C(h+h sqrt(k)+kh²) from sqrt(k)||C_nu||<=sqrt(d). This estimate by itself is insufficient as k tends to infinity.

Define d_n(t)=lambda(infinity,t) and the uniform normal-tail modulus
$$
\omega(L)=\sup_{t\in[1,\infty]^m}\{d_n(t)-\lambda(L,t)\},\quad L>0 .
$$
It is finite, nonincreasing, and tends to zero: continuity of the true loads on the compactified tangential parameter orthant for L>=1, including d_n, follows from G442's compactness proof; monotone convergence in L is uniform there by Dini's theorem. This uses fixed layout and joint coercivity, not a rate or a pressure hypothesis. For all finite k>=1, concavity of lambda in k yields the explicit finite-difference estimate
$$
\lambda(k,t)-\lambda((1-\theta)k,t)
\le \frac{2\theta}{1-\theta}\omega((1-\theta)k/2)
\le4\theta\omega(k/4).
$$
Indeed the left derivative at k' is bounded by the secant from k'/2 to k'; that secant is at most 2[d_n(t)-lambda(k'/2,t)]/k'. For k/4<1 the modulus is still well-defined and bounded by d. Hence
$$
\boxed{e_h(k,t)\le C h+
\inf_{0<\theta\le1/2}
[4\theta\omega(k/4)+Ckh^2/\theta].}\tag{G504b}
$$
For k>=L>=1, including k=infinity, monotonicity of the sampled problem and the true ceiling give
$$
\boxed{e_h(k,t)\le e_h(L,t)+\omega(L).}\tag{G504c}
$$
These inequalities supply an error certificate in terms of any proved upper modulus omega, power or non-power, for all normal and tangential stiffnesses. In particular an arbitrary growing cap L(h) with h sqrt(L)->0, for example h^-1, gives uniform convergence from the same-k bound plus omega(L). No minimax interchange or assumed contact pressure is involved.

## 220. Optimized joint hardening/contact resolution law (G505; stage 900)

In G504 suppose a proved uniform normal-only bound is omega(L)<=A L^-alpha for L>=1, alpha>0. In the fixed physical parallel-panel class with G407/G417/G419, alpha=eta/2>0 is already available from minimizing-field energy contraction, including shear-hard limits; it is not claimed sharp. The new contact approximation result is
$$
\boxed{
\sup_{\substack{k\in[1,\infty]\\t\in[1,\infty]^m}}
|\lambda(k,t)-\lambda_h(k,t)|
\le C_* h^{\min(1,\,2\alpha/(1+\alpha))}.}\tag{G505a}
$$
For proof extend A so the bound on omega(k/4) holds for k>=1. Put L_h=(1/(2h))^{2/(1+alpha)} (h<1/2). For 1<=k<=L_h choose theta=h k^{(1+alpha)/2}<=1/2. The two terms in G504b are each at most a constant times h k^{(1-alpha)/2}, hence
$$
\boxed{e_h(k,t)\le C[h+h k^{(1-\alpha)/2}]\qquad(1\le k\le L_h).}\tag{G505b}
$$
If alpha<=1 the largest contribution is at L_h and is O(h^{2alpha/(1+alpha)}); if alpha>1 it is O(h). For k>=L_h use G504c and omega(L_h)<=A (2h)^{2alpha/(1+alpha)}. This proves G505a including exact hard normal and hard shear and arbitrary independent tangential stiffness speeds. A different multiplicative constant in L_h only changes C_*. These estimates exploit concavity and a stiffness-relaxed repair, not a uniform H² repair contradicted by G502.

For the previously proved physical alpha=eta/2 (0<eta<1), this is the explicit exponent
$$
\boxed{\sup_{k,t}e_h(k,t)\le C_* h^{2\eta/(2+\eta)}.}\tag{G505c}
$$
No assumption that the individual hard replacement pressures are finite has entered. The theorem is for the physical sampling patches, fixed finite interior pins, an admissible uniform opening direction and the G419 hypotheses (or a separately proved uniform omega). It supplies a conservative rigorous convergence rate, not a sharp physical asymptotic coefficient, and does not imply uniformity over changing observation maps, shrinking clearances, or arbitrary supports. Constants are analytical estimates, not evaluated reference-specimen numbers.

## 221. Relative accuracy of saturation coefficients and noncommuting contact limits (G506; stage 901)

Let d_h=lambda_h(infinity,infinity) use exactly the same hard normal and shear observations. For any k,t the difference between the physical and sampled deficits obeys
$$
(d-\lambda(k,t))-(d_h-\lambda_h(k,t))
=e_h(\infty,\infty)-e_h(k,t).
$$
Both errors are nonnegative and bounded by G505a. Therefore
$$
\boxed{|(d-\lambda(k,t))-(d_h-\lambda_h(k,t))|
\le C_* h^{\min(1,\,2\alpha/(1+\alpha))}.}\tag{G506a}
$$
The constant does not need a factor two. This also holds for d_n(t) and its sampled counterpart using e_h(infinity,t). For 0<alpha<=1 and a true normal deficit equivalent A_* k^-alpha with A_*>0, a sufficient coupled resolution schedule is
$$
\boxed{h=o(k^{-(1+\alpha)/2}).}\tag{G506b}
$$
Indeed the uniform absolute error divided by k^-alpha tends to zero. For alpha>1 the sufficient schedule from G505a is h=o(k^-alpha). More generally along arbitrary joint stiffness paths with true positive deficit of scale a(k,t), require h^{min(1,2alpha/(1+alpha))}=o(a(k,t)). This preserves a proven sharp joint coefficient with no constraint on relative shear speed beyond that scale. For the physical conservative upper exponent eta/2, the guaranteed absolute error is o(k^-eta/2) when h=o(k^{-(2+eta)/4}); this does not guarantee relative accuracy if the actual deficit is smaller. These are sufficient, not necessary, mesh/count conditions. A quasiuniform 2D contact mesh has O(h^-2) vertices for a fixed patch, so the first sufficient schedule can be implemented with vertex count growing faster than k^{1+alpha}. This is a count of CONTACT TESTS, not actual screws.

For each fixed finite contact mesh the cone is polyhedral, so G404's inverse-power or finite-endpoint dichotomy applies on a common stiffness ray provided its ambient installed coercivity hypothesis holds. If the actual continuum deficit on that ray has exponent in (0,1), then the fixed-mesh scaled deficit k^alpha(d_h-lambda_h(k)) tends to zero for every such mesh, whereas refining contact first at each k and then hardening gives the positive continuum coefficient. This is a conditional noncommutation statement (actual reference exponent is not proved), not a new physical divergent-pressure example. It explains why resolving the absolute eigenvalue at fixed finite stiffness cannot certify the asymptotic power or its coefficient. G442's uniform absolute convergence is compatible with this phenomenon.

## 222. Scope after G506 (stage 901)

G502 proves an actual local plate-gap obstruction to uniform strong energy-norm repair on bounded feasible fields, not on the improving or critical subset. G503 gives an affine-cancelled sharp O(h) contact-sampling modulus and uniform sampled coercivity. G504 establishes exact stiffness-relaxation and cap inequalities for a fixed full-domain model with a uniform shear-invisible opening direction, with arbitrary positive or infinite linear shear stiffnesses. G505 proves an explicit uniform quantitative rate from any previously established normal-tail power bound, including G419's conservative physical exponent; G506 supplies a sufficient relative resolution schedule and conditional noncommuting-limit result. No reference pressure finiteness, actual sharp physical saturation exponent, universal uniform opening direction, count/placement uniformity over moving physical screws, design-dependent prestress, or independent continuum validation is asserted. No journal theorem is changed. Only the exact local algebraic checks are executed, not FE, experiments or the full regression.


## 223. Exact primal-polar residual certificate on every hard slice (G507; stage 902)

Retain the full compatible Hilbert space V, weakly closed convex homogeneous contact cone H, G385/G439's fixed positive reference metric E0=B+R0, so in its Riesz coordinates B=I-R>=0, R>=0 finite rank, G>=0 compact and prescribed. Keep all legitimate relative rigid modes. The fixed finite bounded observation groups C_j include the actual normal gap and two simple averaged linear shear components (base directional weights and eccentricities included). No point evaluation of H¹ membrane displacement or H² slope, and no extra rotational spring. Reference longitudinal edges remain free and connectors strictly interior. Use consistent dimensionless units, no common half.

Allow independently k_j in [1,infinity], and define the set of exactly hard indices H_k={j:k_j=infinity}, the closed subspace X_k=intersection_{j in H_k} ker C_j, and the positive form A=I+sum_{j notin H_k} k_j C_j^*C_j. Its compression A_X to X=X_k satisfies A_X>=I_X. For b in V define the driven support
$$
J_H(b,k)=\max_{w\in H\cap X}\{2\langle b,w\rangle-A[w]\}.
$$
Existence and uniqueness follow from strict coercivity on the weakly closed convex feasible set. It equals the squared support of the A-unit feasible ball by optimizing the nonnegative scale of w. Set H^circ={p:<p,w><=0 for all w in H}; this is the NEGATIVE polar. Take any feasible v in H intersect X and any p in H^circ. Write
$$
l=2\langle b,v\rangle-A[v],\quad
r_X=P_X(b-Av-p),\quad
e=-2\langle p,v\rangle+\langle r_X,A_X^{-1}r_X\rangle.
$$
Then the following inequality holds for EVERY outer cone O containing H and contained in the halfspace <p,w><=0:
$$
\boxed{l\le J_H(b,k)\le J_O(b,k)\le l+e.}\tag{G507a}
$$
In J_O retain the same exact hard equalities X. Proof: for w in O intersect X write z=w-v. Expansion of the quadratic objective gives l+2<p,z>+2<r_X,z>-A_X[z]. Since <p,w><=0, the first term after l is <=-2<p,v>. Completing the remaining square gives (G507a) with the exact residual norm. In fact the difference of l+e and the objective at w equals
$$
\|z-A_X^{-1}r_X\|_{A_X}^2-2\langle p,w\rangle\ge0.
$$
This proves the bound even for inexact equilibrium and nonzero complementarity defect. If v is the exact driven maximizer and k is wholly finite, p=b-Av lies in H^circ with <p,v>=0 by the projection inequality and the tests 0 and 2v. Then e=0; a SINGLE halfspace is exact for this particular forcing and stiffness. No pressure measure or local contact active set is needed.

All residual inverse evaluations are finite-rank corrections to the reference identity. If C_h stacks hard rows, P_X=I-C_h^*(C_h C_h^*)^dagger C_h (empty stack means I). For finite groups let D stack their rows restricted to X and K be their positive block-diagonal multiplier. Then
$$
A_X^{-1}=I_X-D^*(K^{-1}+DD^*)^{-1}D.\tag{G507b}
$$
This Woodbury identity follows by multiplication; K^{-1}+DD^*>0 even for redundant rows. It uses actual hard compression and does not invert a singular port Gram as if full rank. For any p in H^circ the exact SINGLE-halfspace support is also explicit:
$$
J_{\{p\cdot w\le0\}}(b,k)=
\langle b_X,A_X^{-1}b_X\rangle-
\frac{(\langle p_X,A_X^{-1}b_X\rangle_+)^2}
{\langle p_X,A_X^{-1}p_X\rangle},\tag{G507c}
$$
where b_X=P_X b,p_X=P_X p; omit the fraction when p_X=0. This follows from the scalar multiplier for one linear halfspace, or direct orthogonal projection in A_X. For a list of polar tests the minimum of these expressions is an upper bound, not necessarily the support of their intersection. The reference Riesz work and fields must still be obtained from the actual full compatible problem.

## 224. Approximate polar decomposition at arbitrary hard channels (G508; stage 903)

At any node (b0,k0) of the compactified stiffness space, let X0=X_{k0}, A0=I+sum of finite installed works and v0 the exact normalized-by-driving (not G-normalized) maximizer of J_H. Put q=b0-A0v0. Its optimality gives q in (H intersect X0)^circ and <q,v0>=0. The exact cone identity is
$$
(H\cap X_0)^\circ=\overline{H^\circ+X_0^\perp}^{\|\cdot\|}.
\tag{G508a}
$$
Indeed the polar of the sum on the right is H intersect X0, since the polar of a linear subspace is its orthogonal complement; the bipolar theorem for closed convex cones proves the identity. The sum need NOT be closed, even for a finite number of independent hard rows; no finite physical contact pressure or exact multiplier attainment is imposed.

Given any eta>0 choose p in H^circ and finite vectors f_j in the hard node port coordinates such that
$$
q=p+\sum_{j\in H_{k0}} C_j^* f_j+e_0,\qquad \|e_0\|\le\eta.
$$
Every vector in X0^perp has this form by finite rank. Since C_jv0=0 at these rows, 0<=-2<p,v0>=2<e_0,v0><=2 eta ||v0||. At a wholly finite node take p=q and eta=0 with no hard f. Every node satisfies ||v0||_{A0}<=||b0|| by scaling stationarity A0[v0]=<b0,v0>.

Consider a nearby actual stiffness k with no NEW hard group outside H_{k0}. For finite node groups impose |k_j/k0_j-1|<=delta<1. For hard node groups allow arbitrary sufficiently large finite k_j or exact infinity. Then v0 remains feasible in H intersect X_k. Apply G507 with the same p,v0 at (b,k); using the decomposition and C_jv0=0 at the hard node groups yields
$$
\boxed{
e(b,k;v_0,p)\le 2\eta\|v_0\|+
\left[\|b-b_0\|+\eta+
\frac{\delta}{\sqrt{1-\delta}}\|v_0\|_{A_0}+
\left(\sum_{j\in H_{k0}}\frac{\|f_j\|^2}{k_j}\right)^{1/2}\right]^2.}\tag{G508b}
$$
The convention 1/infinity=0 applies, and the sum is zero for no hard node groups. Proof: use the dual A_X norm, bounded by the reference dual norm because A_X>=I_X. For the finite node stiffness change, weighted Cauchy–Schwarz against any z in X_k gives
$$
|\sum_{\rm finite\ node}(k_j-k0_j)\langle C_jv_0,C_jz\rangle|
\le\frac{\delta}{\sqrt{1-\delta}}\|v_0\|_{A_0}\|z\|_{A_X}.
$$
For the hard node forces, the actually hard rows vanish on X_k and the remaining ones satisfy
$$
|\sum_{\rm hard\ node}\langle f_j,C_jz\rangle|
\le(\sum_{\rm hard\ node}\|f_j\|^2/k_j)^{1/2}\|z\|_{A_X}.
$$
This proves the residual norm bound and then (G507a). It is uniform in arbitrary relative hardening speeds within the described neighborhood. It controls the virtual dual certificates, NOT physical critical connector forces. The vectors f_j may become arbitrarily large as eta tends to zero. No uniform bound on their magnitudes is asserted.

## 225. General finite-certificate uniform approximation theorem (G509; stage 904)

This result replaces the uniform physical opening direction of G504–G506 by polar certificates and removes any assumed hardening rate. It does not assert that a given mesh of physical contact samples achieves the same accuracy. Fix the actual finite port maps, H, the reference metric and compact G of G507. Let S be any finite nonnegative target cap. For a load enclosure it may be taken as the energy quotient of ANY known G-positive simultaneous hard admissible field (no exact hard eigenfield is necessary). Put D_s=R+sG and
$$
\mathcal B_S=\{D_S^{1/2}z:\|z\|\le1\}.
$$
This is norm compact because D_S is compact positive. For 0<=s<=S, the corresponding B_s is contained in B_S: both are closed convex ellipsoids and their support functions are sqrt(D_s[v])<=sqrt(D_S[v]). The spectral index is
$$
I_H(s,k)=\sup_{w\in H\cap X_k,\ w\ne0} D_s[w]/A[w]=\max_{b\in\mathcal B_s}J_H(b,k).
$$
Assign index zero to a zero feasible cone. The equality is the nonnegative scaling identity and interchange of two suprema; no min-max exchange.

**Theorem.** For every epsilon>0 there is a finite list of actual feasible driven fields v_i in H and polar tests p_i in H^circ, independent of the subsequent target s and installed stiffness k, such that, defining
$$
O=\{w:\langle p_i,w\rangle\le0\ \text{for every }i\},\quad
I^-(s,k)=\max\left(\{0\}\cup
\left\{\frac{R[v_i]+sG[v_i]}{\|v_i\|^2+\sum_{j:\,k_j<\infty} k_j\|C_j v_i\|^2}:
0\ne v_i\in X_k\right\}\right),
$$
one has
$$
\boxed{I^-(s,k)\le I_H(s,k)\le I_O(s,k)\le I^-(s,k)+\epsilon
\quad(0\le s\le S,\ k\in[1,\infty]^m).}\tag{G509}
$$
Hard-incompatible trials are EXCLUDED, not assigned finite stiffness. This is a finite maximum of explicit affine-over-affine functions in s and the finite stiffnesses on each hard slice. No contact pressure regularity, opening direction, shear lineality lift, spectral gap between selected modes, or rate law is required.

Proof: on the compact set B_S times [1,infinity]^m, with stiffness topology k_j/(1+k_j), take each node (b0,k0) and its exact driven solution v0. For eta small enough, choose p,f by G508. First make the term 2 eta ||v0|| and the eta inside the square small enough, then take a sufficiently small forcing neighborhood, finite relative stiffness neighborhood, and sufficiently high lower stiffness cutoffs at hard node indices, so the right side of G508b is strictly below epsilon. These define an open neighborhood in the compactified parameter set (finite node multipliers stay finite). In a wholly finite node take the exact p=q. Thus each node has a neighborhood with G507a error <epsilon for its field and polar test. A finite subcover exists; keep precisely those fields and tests. For each (b,k) the covering node has v_i in X_k. Since O imposes its polar test, J_O(b,k)<=2<b,v_i>-A[v_i]+epsilon. For b in B_s,
$$
2\langle b,v_i\rangle-A[v_i]\le
2\sqrt{D_s[v_i]}-A[v_i]\le D_s[v_i]/A[v_i]
$$
when v_i nonzero, by the scalar square (and zero otherwise). Taking the forcing supremum proves the upper bound in G509. The lower bounds hold because every retained compatible field is actually feasible and H is contained in O. No assumption of finite pressure of the limiting driven fields is made; approximate polar decompositions at hard nodes are essential.

One may use the exact residual test G507a instead of the conservative neighborhood formula and verify coverage with it. For a finite training region all of whose stiffnesses are finite, exact complementarity gives a purely quadratic error (G508b with eta=0 and no hard-force term). On hard neighborhoods one additionally pays the approximate complementarity and suppressed hard-force terms. This is a finite-certificate EXISTENCE theorem and an a posteriori error formula; it is NOT an explicit universal bound on the list length or a guaranteed effective procedure to construct the exact driven fields and polar approximants without solving contact problems. The compactness subcover may be expensive, and the residual certificate requires valid full-domain polar tests, not merely sampled nonnegativity. The result is stronger in generality than G505's physical opening-direction approximation, but does not replace that result's explicit mesh exponent. It is for FIXED physical observation maps and prescribed prestress; moving-layout nonuniformity in G443 is not removed.

## 226. Uniform relative buckling-load brackets from finite certificates (G510; stage 905)

In addition to G509 assume the G401 joint coercivity B[u]+sum_j ||C_j u||²>=c||u||² on H, c>0, and a G-positive simultaneous hard field giving a finite positive cap S (e.g. its normalized B-work). These conditions guarantee the critical normalized minima exist for all k in [1,infinity]^m, including mixed hard slices, and 0<lambda(k)<=S. All modes and relative rigid degrees of freedom remain in the actual space. Write M=||R||, gamma=c/(c+M)>0 (gamma=1 if M=0). Then for all feasible fields on any hard slice
$$
R[u]/A[u]\le1-\gamma,
$$
because A[u]-R[u]>=c||u||² and R[u]<=M||u||². At the actual lambda(k), I_H(lambda,k)=1: nonnegative target work gives <=1, and the actual G-normalized minimizer gives equality.

Use G509 with 0<epsilon<gamma and the same S. For each retained nonzero compatible v_i with G[v_i]>0 define
$$
U_i(k)=\frac{A[v_i]-R[v_i]}{G[v_i]},\qquad
L_i(k)=\frac{(1-\epsilon)A[v_i]-R[v_i]}{G[v_i]} .
$$
Set U=min(S,min_i U_i) and L=min(S,min_i L_i), omitting incompatible fields and G-null fields (empty minima infinity). A G-null field is safe for the lower test since R/A<=1-gamma. The following explicit relative brackets hold simultaneously for ALL stiffnesses and hard slices:
$$
\boxed{
(1-\epsilon/\gamma)\lambda(k)\le L(k)\le\lambda(k)
\le U(k)\le\frac{\gamma}{\gamma-\epsilon}\lambda(k).}\tag{G510a}
$$
For L<=lambda, at s=L<=S all the retained quotients are <=1-epsilon; G509 proves true stability at L. For U>=lambda use each admissible trial and the cap. At s=(1-epsilon/gamma)lambda, for every feasible w the index quotient is the convex combination of its value at lambda (<=1) and its value at zero (<=1-gamma), hence <=1-epsilon. Every trial satisfies this bound, giving the first inequality. Finally at s=lambda, I^->=1-epsilon>1-gamma, so some retained compatible field has positive G and lambda G/A>=gamma-epsilon. For it,
$$
U_i-\lambda=(A-D_\lambda)[v_i]/G[v_i]
\le \epsilon A[v_i]/G[v_i]\le\epsilon\lambda/(\gamma-\epsilon).
$$
This proves the last bound. In particular the list contains a G-positive hard-compatible trial at every slice. The formulas are explicit finite minima in the stored full-domain works; no further driven solves, load sweep or FE is needed for this evaluation.

For any desired relative tolerance rho>0, choose epsilon<=gamma rho/(1+rho) (and epsilon>0), giving U<= (1+rho)lambda and L>=lambda/(1+rho). If a rigorous lower coercivity constant is unavailable, G509 still gives the target index enclosure I^-<=I_H<=I^-+epsilon: I^-+epsilon<=1 certifies stability and I^->1 certifies instability, but an interval straddling 1 is inconclusive. Neither the exact finite attainment boundary nor a vanishing physical hardening deficit is identified from a fixed nonzero tolerance; choose tolerance small relative to the deficit to recover a previously proved asymptote. This theorem gives a general convergent analytical representation with explicit uniform relative error, not an elementary expression for arbitrary full-domain cone projections.

## 227. Sharp example of nonattainment in the polar sum, with simple shear (G511; stage 906)

The closure in G508a cannot in general be dropped, even with a single hard normal row and a perfectly regular free linear shear direction. Consider the abstract finite-dimensional cone
$$
H=\{(x,y,z,h):x,z\ge0,\ y^2\le xz,\ h\in\mathbb R\}
$$
and C_n=x,C_t=h in the Euclidean reference. H is a closed convex rotated second-order cone times a line (equivalently the 2x2 symmetric matrix with diagonal x,z and off-diagonal y is PSD). This is NOT a plate equilibrium example. Use forcing b=(0,1,1,b_t) with any fixed b_t real, and A=diag(K,1,1,1+k_t), K=1+k_n. At the simultaneous hard slice the maximizer is v0=(0,0,1,0), J_hard=1. The residual at hard normal and shear is q=(0,1,0,b_t) using A0=I. It belongs to the polar of H intersect ker C, but there is no representation q=p+C_n^* f_n+C_t^* f_t with p in H^circ. Such p would have p_y=1,p_z=0, and on x=1,y=sqrt(z),h=0 with z arbitrarily large its work would become positive. However for each M>0,
$$
p_M=(-M,1,-1/(4M),0)\in H^\circ,\qquad
q=p_M+M e_x+b_t e_h+(1/(4M))e_z .
$$
Positivity of Mx+z/(4M)-sqrt(xz) follows by a square. The actual virtual shear variable shortens independently, h=b_t/(1+k_t), adding exactly b_t²/(1+k_t) to J (zero if shear is hard). G507 with v0,p_M, or just its scalar normal part, gives
$$
0\le J_H(b,k)-1-\frac{b_t^2}{1+k_t}
\le\frac1{2M}+\frac{M^2}{K}+\frac1{16M^2}.
$$
Choose M=(K/4)^(1/3). For the reverse bound test the feasible (x,y,z)=(a²,a,1), a=(1/(2K))^(1/3), and the exact eliminated shear variable. This gives normal excess >=2a-Ka^4-a². The leading terms of the upper and lower estimates coincide:
$$
\boxed{J_H(b,k)-1=
\frac{b_t^2}{1+k_t}+\frac{3}{2^{4/3}}K^{-1/3}+O(K^{-2/3}).}\tag{G511}
$$
The error is uniform in the shear multiplier, including exact hard shear. Thus approximate dual forces of diverging size can be indispensable even in a finite-dimensional convex cone, while the primal-polar certificate still gives the exact leading coefficient in this virtual support problem. This example illustrates the need for G508 rather than assuming a bounded hard multiplier; it is NOT a buckling-load asymptote for the physical reference, and the virtual forces must not be confused with normalized critical connector reactions.

## 228. Scope after G511 (stage 906)

G507 provides an exact primal-polar residual square and one-halfspace expression with finite-rank normal/shear inverse and exact hard compression. G508 handles every hard slice by approximate polar decomposition without assuming an attained contact multiplier. G509 constructs a finite set of full-domain feasible fields and polar tests with arbitrary uniform index tolerance over the entire compactified stiffness orthant and load interval, without an opening direction or pressure assumption. G510 converts this into explicit uniform relative load brackets under the existing joint coercivity. G511 shows sharp virtual-support behavior when the polar sum is not closed. The hard-node projection problems, valid polar-test construction, list length and sharp actual reference saturation exponent/coefficients are not evaluated. No general moving-layout/count uniformity, prestress dependence, friction/preload generalization, independent continuum audit, FE, experiment or journal theorem change. The new exact algebraic checks were executed, not a full regression.


## 229. Ordered stiffness cells and quadratic forcing error (G512; stage 907)

Retain G507–G510: the complete mechanically compatible real separable Hilbert energy space V in the positive reference E0, B=I-R>=0, R>=0 finite rank, prescribed compact G>=0, weakly closed convex homogeneous H, and fixed finite bounded normal and simple two-component averaged linear shear port groups C_j. No physical relative rigid mode is removed. All norms and Riesz vectors are in E0 and all work uses consistent dimensionless units and no common half. For k in [1,infinity]^m, use the exact hard slice X_k and A_k from G507. No opening direction, normal/shear lineality lift, finite contact pressure, or active-region hypothesis.

At fixed forcing b0 choose an ordered pair k^-<=k^+ in the extended orthant, with every k^-_j FINITE. Let v^-,v^+ be the unique true driven maximizers J_H(b0,k^-), J_H(b0,k^+). The latter is allowed to contain arbitrary exact hard constraints. Write
$$
g=J_H(b_0,k^-)-J_H(b_0,k^+)\ge0,\qquad
p^-=b_0-A_{k^-}v^-\in H^\circ,\quad \langle p^-,v^-\rangle=0.
$$
For any intermediate k^-<=k<=k^+ and any b, put delta=||b-b0||. Let O be any outer cone of H imposing the single polar test <p^-,w><=0. Then
$$
\boxed{0\le J_H(b,k)-l^+(b,k)
\le J_O(b,k)-l^+(b,k)\le(\sqrt g+\delta)^2,\quad
l^+(b,k)=2\langle b,v^+\rangle-A_k[v^+].}\tag{G512a}
$$
The field v^+ is feasible on every intermediate hard slice, because X_{k^+} is contained in X_k. Its work at k is no greater than at k^+. For proof use the variational inequality for v^- at the lower finite node:
$$
\|v^--v^+\|_{A_{k^-}}^2
\le J_H(b_0,k^-)-(2\langle b_0,v^+\rangle-A_{k^-}[v^+])\le g.
$$
Increasing stiffness or imposing hard constraints can only decrease J_O. G507 with the exact residual p^- gives
$$
J_O(b,k)\le J_O(b,k^-)\le
J_H(b_0,k^-)+2\langle b-b_0,v^-\rangle+\delta^2 .
$$
On the other hand l^+(b,k)>=J_H(b0,k^+)+2<b-b0,v^+>. Subtract and apply Cauchy–Schwarz in E0, since A_{k^-}>=I. This proves the bound. It is a rigorous quadratic forcing-net estimate when the cell gap is small; it does not assume twice differentiable contact responses. It avoids ANY dual multiplier at the hard upper node, even when the polar sum of G508 is not closed. The bound is for a driven support, not a direct formula for the physical pressure.

The same result holds for an INEXACT cell construction: take a finite outer cone O_- containing H, its exact driven maximizer w^- at the finite lower node, and an arbitrary genuinely feasible v^+ in H intersect X_{k^+}. Suppose p^-=b0-A_{k^-}w^- belongs to H^circ (automatic since O_- contains H), with exact complementarity at w^-. Set g=J_{O_-}(b0,k^-)-[2<b0,v^+>-A_{k^+}[v^+]]>=0. The variational inequality on O_- still bounds ||w^--v^+||²<=g. Complete the square directly on the halfspace defined by p^-, without requiring w^- to belong to the final outer cone O. The same upper estimate (G512a) follows. Inexact field feasibility at the upper node must NOT be substituted by sampled feasibility.

## 230. Explicit finite covering number with a hardening-tail cap (G513; stage 908)

For S finite let B_S={D_S^(1/2)z:||z||<=1}, D_S=R+SG. Let M=sqrt(||D_S||), the forcing radius. If M=0 all indices vanish and no nonzero fields are needed. Otherwise for a stiffness cap L>=1 define k^{[L]} by changing every coordinate k_j>=L to exact infinity, leaving all other coordinates unchanged, and define the driven tail modulus
$$
T(L)=\sup_{b\in B_S,\ k\in[1,\infty]^m}
[J_H(b,k)-J_H(b,k^{[L]})].
$$
It is nonnegative, nonincreasing, bounded by M², and tends to zero. Indeed J_H is jointly continuous on B_S times the compactified orthant: uniformly bounded driven maximizers have weak subsequential limits satisfying every limiting hard equality, finite work lower semicontinuity and compact/norm-convergent forcing pairings give the upper limit of the maximized objective; the reverse follows by testing its exact limiting maximizer, whose limiting hard observations vanish even at nearby finite multipliers. For any L_n tending to infinity and k_n tending along a subsequence to k*, both k_n and k_n^{[L_n]} have the SAME compactified limit. Compactness of B_S and continuity yield T(L)->0. This is a driven-support modulus, not automatically a rate for the physical load deficit or a computable cap independent of H.

Fix epsilon>0. Set q=1+epsilon/(8M²)>1. Choose integer n>=1 with L=q^n and T(L)<=epsilon/8 (existence just proved). The finite geometric nodes are 1,q,...,q^n, plus exact infinity. Form every ordered cell with consecutive endpoints in each coordinate, the last interval [L,infinity] included. Its lower vertex has all coordinates finite. At any forcing b0 in B_S its gap g=J_H(b0,k^-)-J_H(b0,k^+) satisfies
$$
g\le M²(1-1/q)+T(L)\le\epsilon/4.
\tag{G513a}
$$
First raise the coordinates not in a last interval to their finite upper endpoint, keeping the others at L. The positive energy form increases by at most factor q, hence J decreases by at most factor 1/q (rescale the maximizing trial by 1/q). Then harden the last-interval coordinates; T(L) also bounds the cost of hardening any SUBSET of eligible coordinates, by monotonicity. This proves the bound with no restriction on relative normal and shear stiffnesses.

Let d_r be the decreasing eigenvalues of D_S in E0, padded with zeros. Choose r>=0 such that d_(r+1)<=epsilon/16. Orthogonal projection P_r onto the first r eigenvectors sends B_S into itself and the tail radius is <=sqrt(epsilon)/4. Cover P_r B_S by a net of radius sqrt(epsilon)/4 with centers in P_r B_S. A maximal separated net and disjoint balls of half the separation in the r-dimensional M-ball give a cardinality at most
$$
N_b\le (1+8M/\sqrt{\epsilon})^r .
$$
For r=0 use the single center zero. Thus every b in B_S has a center b_i within sqrt(epsilon)/2 by the triangle inequality. Use v^+ at every upper vertex for every b_i and the polar p^- at every finite lower vertex for every b_i. G512 and G513a yield error <=epsilon on every cell. Since B_s is contained in B_S, the scale optimization 2<b,v>-A[v]<=D_s[v]/A[v] as in G509 gives its full uniform index enclosure, now with explicit list-size bounds:
$$
\boxed{
N_{\rm fields}\le (1+8M/\sqrt{\epsilon})^r(n+2)^m,\qquad
N_{\rm polar}\le (1+8M/\sqrt{\epsilon})^r(n+1)^m.}\tag{G513b}
$$
The integer cardinalities are bounded by these real expressions; duplicated and zero fields/tests may be discarded. In particular no hard-node polar tests are necessary. This is an explicit bound IN TERMS OF the driven cap and compact spectral tail; neither the smallest cap nor the optimal field count is evaluated by it. A proved T(L)<=A L^-alpha, alpha>0, gives the explicit sufficient n=max(1,ceil(log(max(1,(8A/epsilon)^(1/alpha)))/log(q))). No such power is asserted in the general cone or identified with G419's physical load rate. With an arbitrary non-power modulus one uses its generalized inverse. The bound may be conservative or enormous, not a universal polynomial complexity claim.

There is a direct alternative a posteriori CAP TEST: evaluate the actual gaps at all grid cells for all forcing net centers (or upper bounds for them as in G512's inexact version). Accept when each <=epsilon/4. One can try successively larger n with the same q. If the exact driven supports are accessible, G513a implies this terminates; for certified approximations use strict slack by choosing q=1+epsilon/(16M²), T(L)<epsilon/16 and gap certificates converging to true gaps. No certification at an unknown exact equality is needed. The number in G513b counts the retained final fields and polar tests, not the cost of repeated cap trials or the cost of evaluating them.

## 231. Full-domain driven fields and polar tests by an exact Green series (G514; stage 909)

Provide a constructive convergent representation of the driven problems used above. Keep separable V and fixed H. Choose a countable dense sequence of normalized polar Riesz vectors ell_i in H^circ intersect the unit sphere; omit the list if the polar is zero. Alternatively any explicit countable polar family whose halfspaces intersect to H suffices. In a continuous scalar or vector gap patch, point gap dual tests at a dense set of positions and a dense set of finite-dimensional dual directions supply such a family when those gap evaluations are bounded on V (e.g. H² transverse normal gaps); for L² contact use a dense family of nonnegative L² pullbacks as in G387. Do NOT evaluate unregularized H¹ membrane points or H² slopes. For arbitrary abstract H, access to valid polar tests is a data requirement, not an effective enumeration deduced solely from separability.

Set H_N={w:<ell_i,w><=0, i<=N}. Fix b,k, compress exactly to X=X_k, and let A_X be the positive compressed reference operator with finite installed normal/shear rows. Let L_N:X->R^N be the list of ell_i pairings, d=L_N A_X^-1 b_X and T=L_N A_X^-1 L_N^*. The Green vectors and entries use the positive full-domain reference inverse and the finite-rank Woodbury/hard projection in G507b; G391–G397 give the earlier physical Green representations and enclosures. The driven solution on H_N intersect X is
$$
\boxed{
v_N=A_X^{-1}(b_X-L_N^*\mu),\qquad
\mu\ge0,\quad T\mu-d\ge0,\quad \mu^T(T\mu-d)=0 .}\tag{G514a}
$$
Existence follows from finite-halfspace constrained projection: the residual is a nonnegative combination of the active projected normals. To see this, feasible perturbations at v_N have nonpositive work against the active normals (the finitely many strict inactive inequalities allow a sufficiently small step). The residual belongs to the polar of those perturbations, the closed finitely generated cone of active normals, by finite-dimensional separation on their span. The component orthogonal to their span is zero by testing both signs. This argument permits redundant or zero projected rows. Conversely the displayed conditions prove optimality by complementarity and coercivity.

Enumerate the active multiplier supports I. Solve T_II mu_I=d_I, mu_Ic=0, and check nonnegativity and Tmu-d>=0. Singular blocks can be treated by the pseudoinverse plus kernel feasibility; alternatively a nonnegative combination can always be reduced to linearly independent nonzero projected active generators by eliminating linear dependencies without changing the represented vector (change sign of a dependency to have a positive coefficient and subtract until a coefficient first vanishes). Then the selected Gram block is positive definite. The empty support is allowed. Thus finitely many explicit matrix inversions and inequality checks give the unique v_N, even when multipliers are nonunique. The exact objective value is
$$
\boxed{J_N=\langle b_X,A_X^{-1}b_X\rangle-\mu^T d
=A_X[v_N].}\tag{G514b}
$$
This follows by complementarity, Tmu dot mu=d dot mu, and scaling stationarity. For an entirely finite stiffness node X=V, p_N=L_N^*mu is a TRUE polar vector of H because each ell_i is polar, even if v_N violates true continuum contact. These p_N can be used directly in the inexact G512. At hard nodes the projected polar vector alone need not lie in H^circ; our method never needs a hard-node polar test.

As N increases, J_N decreases and remains >=J_H(b,k). For M'>N, v_M' is feasible in H_N, and strong concavity plus the first variation at v_N gives
$$
\|v_{M'}-v_N\|_{A_X}^2\le J_N-J_{M'} .
$$
Hence v_N is Cauchy in the full energy norm. Its limit satisfies every polar halfspace and the fixed exact hard equalities, so it is the unique true driven maximizer and J_N decreases to J_H. In particular the following are analytical convergent series:
$$
\boxed{
v=v_1+\sum_{N\ge1}(v_{N+1}-v_N),\quad
\sum_{N\ge1}\|v_{N+1}-v_N\|_{A_X}^2\le J_1-J_H.}\tag{G514c}
$$
The first series converges in energy norm by the Cauchy estimate, not necessarily absolutely. At finite nodes the exact polar p=b-Av is the limit of the valid p_N. All normal and shear coupling is retained through the Green Gram, no displacement discretization or fixed contact active set. This is a closed convergent matrix/series construction, NOT an elementary finite expression for arbitrary continuum contact, and no a priori effective convergence rate of this series follows for arbitrary H. A finite v_N is generally not a valid lower-bound field; only the limit, or a separately certified feasible field, can be used for the lower side. When a genuine feasible trial w is known, J_N-[2<b,w>-A[w]] is a computable nonnegative bound on the support error and on ||v_N-w||_A², and G512 can exploit it.

## 232. One-parameter cap-free cardinality by exact support levels (G515; stage 910)

On a common stiffness ray, or for one independent variable group with every other group fixed (possibly hard), absorb fixed finite works into A_base>=I and fixed hard equalities into V and H. Then let k>=1 multiply the remaining bounded port work; this covers a common positive weighted normal/shear ray with C stacking the weighted groups. For each forcing center b_i define j(k)=J_H(b_i,k), continuous nonincreasing on [1,infinity], with 0<=j(infinity)<=j(1)<=M². For a prescribed positive cell-gap tolerance g0 choose
$$
n_i=\max(1,\lceil (j(1)-j(\infty))/g_0\rceil).
$$
If n_i=1 take endpoints 1,infinity. Otherwise choose interior finite endpoints at the exact support levels j(1)-l(j(1)-j(infinity))/n_i, l=1,...,n_i-1, in increasing stiffness order. They exist by continuity and monotonicity; choose any such point, since the levels are distinct. Each cell has gap <=g0, including the final interval ending at infinity. G512 applied on the compressed fixed-hard space gives an enclosure for the entire ray. In particular with g0=epsilon/4 and the forcing net of G513,
$$
\boxed{
N_{\rm fields},N_{\rm polar}\le
(1+8M/\sqrt{\epsilon})^r\max(1,\lceil4M^2/\epsilon\rceil).}\tag{G515}
$$
Keep one upper field and one lower polar per cell; one may retain additional endpoint fields if desired but they are not needed. If there are fixed hard rows, use the polar within that fixed compressed space, not as an ambient polar for other hard slices. This bound is independent of how slowly the ray saturates, unlike a geometric mesh cap. The endpoints can be characterized by scalar monotone root equations (or brackets with strict slack); these roots and fields still require the true driven values, for example the convergent G514 series. No bound on largest finite stiffness, evaluation cost or simultaneous independent m-dimensional grid count follows. This result does not assume a saturation power.

## 233. Finite-certified implementation and the exact limit of the load envelope (G516; stage 911)

Use the exact or inexact G512 cells, the forcing net and either G513 or G515. On the full compactified orthant use the G513 product cells. At each finite lower node, one may obtain p^- from any finite polar-list projection G514. At the upper node take a truly feasible hard-compatible field v^+; it need not be a driven maximizer. Certify the gap by
$$
g_{\rm cert}=J_{N}(b_i,k^-)-[2\langle b_i,v^+\rangle-A_{k^+}[v^+]].
$$
If every cell has g_cert<=epsilon/4, the forcing radius sqrt(epsilon)/2 and G512 give G509's enclosure with tolerance epsilon. This is a finite a posteriori test using positive Green inverses and finite work values, conditional on actually valid lower fields and certified arithmetic. G394/G397's Gram enclosures may be used to upper-bound the finite driven support; no assertion that an arbitrary approximate multiplier or field passes its required sign test. For instance a rigorous upper bound for J_N follows from ANY nonnegative multiplier by evaluating <b_X-L_N^*mu,A_X^-1(b_X-L_N^*mu)>; it does not need an exact active-set decision. This follows by completing the square on the feasible cone. A certified upper replacing J_N in g_cert is safe.

There is a conditional finite termination statement: if one has access, on each fixed hard slice, to truly feasible fields with driven objectives converging to the maximum (e.g. a dense feasible list with arbitrary positive scaling, or exact G514 limits), and converging upper Green evaluations, then a finite cell search with strict slack in G513 terminates by dovetailing the refinement of both sides at each finite grid and increasing caps. Indeed a sufficiently large cap gives all true gaps <epsilon/4 with margin, and at that finite grid each upper and lower objective converges. A sequential algorithm that waits forever for a failing smaller cap is not justified; dovetail or test exact gaps. In the absence of a feasible-field oracle with certified errors, G514 provides strong convergence but not a general finite stopping rule for lower-field feasibility. This distinction prevents treating a finite outer approximation as exact contact.

Under G510's joint cone coercivity and finite positive hard cap S, let epsilon_l decrease to zero below gamma=c/(c+||R||). For each level form its explicit finite lower/upper loads L_l,U_l of G510 from the upper-node fields. Then simultaneously for every normal/shear stiffness vector including exact hard channels,
$$
\boxed{
\lambda(k)=\sup_l L_l(k)=\inf_l U_l(k),
\quad (1-\epsilon_l/\gamma)\lambda(k)\le L_l(k)\le\lambda(k)
\le U_l(k)\le\frac{\gamma}{\gamma-\epsilon_l}\lambda(k).
}\tag{G516}
$$
Use prefix max/min if nested enclosures are desired. The upper load is the minimum of finitely many affine stiffness functions on each fixed hard slice (and S); the lower formula is the corresponding reference-adjusted affine envelope. This is a full-domain convergent analytical representation with explicit finite error and conditional size bounds. It is not a new claim that the exact general unilateral eigenvalue is an elementary finite formula. Arbitrarily unequal normal/shear stiffnesses are included, including exact hard limits. The representation applies with no uniform opening direction, pressure regularity or preselected mode. The fixed-layout hypothesis and prescribed prestress remain essential here; variable layout, actual sharp saturation coefficient and reference numerical/physical evaluation remain separate.

## 234. Scope after G516 (stage 911)

G512 gives a quadratic forcing perturbation bound on an ordered stiffness cell, with only finite-node true polar tests and exact hard-compatible upper trials. G513 gives an explicit list bound using the compact spectral tail and a driven-support stiffness cap, plus a gap-based cap test. G514 gives exact finite Gram active-set problems and norm-convergent series of full-domain fields; the finite outer fields are not automatically feasible. G515 removes the cap from the retained count bound for a single stiffness parameter by level selection. G516 provides certified cell checks, conditional finite termination with valid lower-field access, and the convergent load envelope. No universal computable cap or contact-series rate, minimum count, unrestricted moving-layout uniformity, physical reference pressure finiteness, actual sharp physical saturation exponent or design-dependent prestress is established. No independent continuum audit, FE, experiment or journal theorem change. Exact algebraic checks executed locally, not the full regression.


## 235. Exact driven inverse-saturation coefficient and multiplier selection (G517; stage 912)

Retain G507–G516's complete compatible Hilbert space in the positive E0 reference, weakly closed convex homogeneous H, B=I-R>=0, finite-rank R and compact prescribed G>=0, fixed bounded finite normal and simple averaged two-component linear shear groups. All work uses the no-common-half convention in fixed consistent units. The original free longitudinal edges, strictly interior pins and actual relative rigid modes remain unchanged. No pressure measure, active contact region, spectral gap or shear lift is required in G517–G519.

Choose a nonempty subset of groups to harden. Absorb all other exactly hard rows in a fixed closed subspace X, work on H'=H intersect X, and set A0=I_X plus the other finite nonnegative spring works. Let C be the stacked selected rows compressed to X; positive fixed relative weights can be included in C. For arbitrary b (compressed when paired with X) define the strongly concave driven support and its hard limit:
$$
J(k)=\max_{u\in H'}(2\langle b,u\rangle-A_0[u]-k\|Cu\|^2),\qquad
J_\infty=\max_{u\in H'\cap\ker C}(2\langle b,u\rangle-A_0[u]).
$$
Both have unique maximizing fields, by A0>=I and weak closure. Write v_infty for the hard one, and
$$
\Phi(f)=\max_{u\in H'}(2\langle b-C^*f,u\rangle-A_0[u]),\qquad
a(f)=\Phi(f)-J_\infty\ge0.
$$
The function Phi is finite convex continuous on the finite-dimensional force space (in fact differentiable by the unique strongly concave maximizer); inf a=0 by the hard convergence argument of G439 in the A0 metric. Completing the penalty square, with equality at the actual driven force f_k=k C v_k, gives
$$
\boxed{\Delta_J(k):=J(k)-J_\infty
=\min_f[a(f)+k^{-1}\|f\|^2].}\tag{G517a}
$$
The minimizer is unique. This is G439's force formula applied to the selected groups on an arbitrary fixed mixed slice, with the baseline metric explicitly retained.

Let F_infty={f:a(f)=0}; its empty-set minimum norm is infinity. It is the closed convex set of exact hard multipliers: equivalently b-A0 v_infty-C^*f is in the negative polar of H' within X, with zero work on v_infty. Indeed the hard field gives objective J_infty for every f; equality of the sup is equivalent to its first-order optimality for the driven objective defining Phi. This does not require representing the polar as an attained ambient contact-pressure plus hard-force decomposition.

Multiplying G517a by k proves that k Delta_J(k) is nondecreasing. Test any f in F_infty to bound it above by ||f||². Conversely if the nondecreasing limit is finite, the minimizers f_k stay bounded and a(f_k)->0; every cluster belongs to F_infty and the lower bound is its minimum squared norm. If F_infty is empty the limit must be infinite. Hence
$$
\boxed{\lim_{k\to\infty} k\Delta_J(k)=
\inf_{f\in F_\infty}\|f\|^2\quad\text{(including infinity)}.}\tag{G517b}
$$
If F_infty is nonempty its unique minimum-norm member f_* is the strong limit of f_k: all clusters lie in F_infty with norm<=||f_*||, so must equal f_*. If F_infty is empty, ||f_k||->infinity (a bounded subsequence would yield attainment, since a(f_k)<=Delta_J(k)->0). If the minimum norm is zero, f=0 gives Delta_J identically zero. More generally any zero deficit at a finite k implies a(0)=0. Consequently a nonzero driven deficit cannot be o(k^-1). These exact coefficient and attainment statements concern unique virtual driven fields, not the physical G-normalized buckling eigenfields, whose faster rates are possible by G500.

## 236. Sharp reciprocal force-radius law for the driven support (G518; stage 913)

In G517 define E_b(R)=min_{||f||<=R} a(f) for R>=0, a finite nonincreasing convex function, tending to zero. Convexity follows by taking convex combinations of minimizing forces in the two balls. It is continuous including R=0 by continuity of a and compactness of finite-dimensional balls. Put e_b(x)=E_b(sqrt(x)); this is convex since E_b is convex nonincreasing and sqrt is concave, and closed on x>=0. Then
$$
\boxed{
\Delta_J(k)=\min_{R\ge0}[E_b(R)+R^2/k],\qquad
E_b(R)=\sup_{k>0}[\Delta_J(k)-R^2/k].
}\tag{G518a}
$$
The first is G517a grouped by force radius. For the second, the closed convex epigraph of e_b has supporting affine minorants of nonpositive slope, by monotonicity and its boundedness on the unbounded positive axis. The slope -tau<0 has intercept inf_x(e_b(x)+tau x)=Delta_J(1/tau). A zero slope is included by the limit tau down to zero (the intercept tends to inf e_b=0). At x=0 the same formula follows by closed convex biconjugacy or tau tending to infinity, because e_b is continuous there. This proves equality including endpoint R=0.

For p>0, alpha=p/(p+2), and positive finite coefficients, this yields the sharp equivalence
$$
\boxed{E_b(R)\sim a_0 R^{-p}\ \Longleftrightarrow\
\Delta_J(k)\sim A k^{-\alpha},\quad
A=a_0(1+p/2)(p a_0/2)^{-p/(p+2)}.}\tag{G518b}
$$
For the forward direction use two-sided power bounds at large R and optimize R=(p a_0 k/2)^(1/(p+2)); minimizing radii tend to infinity since a has no finite zero in this branch, and Delta_J->0. For the converse use the second G518a. The boundedness Delta_J(k)<=||b||² implies a positive supremum at large R only for k>=R²/||b||². Thus the two-sided power bounds on Delta_J apply to all contributing k, and maximize a k^-alpha-R²/k at k=(R²/(alpha a))^(1/(1-alpha)). Squeezing coefficients gives
$$
\boxed{p=\frac{2\alpha}{1-\alpha},\qquad
a_0=(1-\alpha)A(\alpha A)^{\alpha/(1-\alpha)}.}\tag{G518c}
$$
This inverse coefficient is for a squared-support defect a(f), not G440's target-stability force threshold. At a finite hard multiplier E_b becomes identically zero beyond its minimum norm; G517 handles that branch. Non-power moduli are allowed by G518a.

For tau=1/k>0, Delta_J(1/tau) is concave in tau as an infimum of affine functions. Its derivative equals ||f_k||²: comparison using the unique minimizers at neighboring positive tau and local boundedness/coercivity gives their convergence and squeezes the secant. Consequently a positive power equivalent in G518b implies ||f_k||²~alpha A k^(1-alpha) by concave secants at (1±epsilon)tau, followed by epsilon down to zero. This is the actual driven virtual spring force, not the physical critical force.

## 237. Exact uniform driven cap criterion over all independent hard slices (G519; stage 914)

Use G513's compact forcing ellipsoid B_S and M=sqrt(||D_S||), with the trivial M=0 case omitted. A context c consists of b in B_S, a nonempty subset I of the m groups being hardened, and arbitrary values in [1,infinity] of the other groups, with A0,X,C constructed as in G517. For L>=1, the driven tail T(L) of G513 is EXACTLY
$$
\boxed{T(L)=\sup_c \Delta_{J,c}(L).}\tag{G519a}
$$
To prove the upper bound, in a G513 trial harden the subset I of finite groups with k_j>=L; decrease their current multipliers to L before the comparison (monotonicity), leaving every other group unchanged. For the reverse, fix any context with selected groups at L; G513 hardens at least these groups, and possibly more, which can only increase the gap. The case of no eligible finite group has zero gap. Extend the right side to L>0 for use in transforms below; on L>=1 it equals the original T. It is bounded by M² throughout and tends to zero at infinity by G513.

Define F_c as G517's hard multiplier set in each compressed working space, and
$$
Q_*=\sup_c\inf_{f\in F_c}\|f\|^2 .
$$
Then
$$
\boxed{\lim_{L\to\infty} L T(L)=Q_*,\qquad
T(L)=O(L^{-1})\ \Longleftrightarrow\ Q_*<\infty.}\tag{G519b}
$$
Indeed every L Delta_c(L) is nondecreasing, so its supremum is nondecreasing and the supremum over L commutes with the supremum over c. Apply G517b to each fixed context. This includes missing multipliers and arbitrarily large but individually finite multipliers. If 0<Q_*<infinity then T(L)~Q_*/L; if Q_*=0 then T vanishes identically. This is the sharp uniform cap coefficient, not just an estimate with a chosen pressure bound. A proved finite Q_* gives a sufficient cap L>=max(1,8Q_*/epsilon) in G513 since T(L)<=Q_*/L at every L.

More generally let E_*(R)=sup_c E_c(R) be the worst minimum residual in a force ball. The second G518a gives the exact transform
$$
\boxed{E_*(R)=\sup_{L>0}[T(L)-R^2/L].}\tag{G519c}
$$
Here two suprema commute; by contrast only T(L)<=inf_R[E_*(R)+R²/L] is claimed for the reverse direction, since one cannot interchange a supremum over contexts with a force minimization. For 0<alpha<1 and p=2alpha/(1-alpha) the sharp upper-coefficient identity is
$$
\boxed{
\limsup_{R\to\infty}R^p E_*(R)
=(1-\alpha)\alpha^{\alpha/(1-\alpha)}
\left[\limsup_{L\to\infty}L^\alpha T(L)\right]^{1/(1-\alpha)}.
}\tag{G519d}
$$
It includes zero and infinity. The upper bound follows by T<=M² (localizing a positive transform contribution to L>=R²/M²) and an arbitrary strict upper power bound at large L. For the lower bound choose a>0 strictly below the limsup and L_i->infinity with T(L_i)>=a L_i^-alpha; set R_i²=alpha a L_i^(1-alpha). Test L_i in G519c to obtain (1-alpha)a L_i^-alpha; multiply by R_i^p and let a increase to the limsup. Zero/infinity follow by the same one-sided arguments. In particular a uniform T=O(L^-alpha) is equivalent to E_*=O(R^-p). A positive exact power equivalent for T implies the exact equivalent for E_* by two-sided power maximization as in G518. A power equivalent for E_* alone is not claimed to imply an equivalent for T; G519d gives its exact limsup coefficient without a minimax interchange. These are uniform cap criteria for arbitrary coupled normal and shear groups; they do not assert an actual pressure exponent for plates.

## 238. Sharp driven shear shorting and cap separation (G520; stage 915)

Now retain a separate sufficient mechanical hypothesis, not used above: the stacked simple linear shear map C_t has a bounded right inverse J_t on its range Z_t with image in the contact lineality H intersect (-H) and in the kernels of every other fixed port group, in particular C_n. For independent partial shear hardening, require a lift of the selected shear rows preserving the other shear rows; this follows by restricting a full product-range right inverse if available. With redundant rows one may instead treat the whole shear range and compress its positive stiffness matrix to Z_t. No G-null requirement is needed for this driven problem. This is the physical pure-membrane lift when available; it must be checked with actual supports and footprints.

Fix arbitrary other multipliers, including exact hard constraints, and b in B_S. Let A0=I_X plus their finite spring energies; the lift is invisible to all these ports. Write any feasible field uniquely as u=h+J_t p with h in H intersect X intersect ker C_t, p=C_tu. Lineality proves this bijection without changing contact. Put l0(h)=2<b,h>-A0[h], R(h)=J_t^*(b-h), M_t=J_t^*J_t. For any positive definite shear stiffness K on Z_t, exact maximization in p gives
$$
\boxed{
p_*=(K+M_t)^{-1}R(h),\qquad
J_{\rm soft}=\max_h[l_0(h)+R(h)^T(K+M_t)^{-1}R(h)].
}\tag{G520a}
$$
No approximation of the normal field is made, and all normal/shear coupling through the actual compatible full field is retained.

Let h0 be the unique hard-shear driven field, R0=R(h0). Then the following sharper relative bounds hold for EVERY positive K:
$$
\boxed{
R_0^T(K+M_t)^{-1}R_0\le J_{\rm soft}-J_{\rm hard}
\le R_0^T K^{-1}R_0 .
}\tag{G520b}
$$
Lower bound: test h0 in G520a. Upper bound: use strong concavity and the hard variational inequality to get l0(h0+d)-l0(h0)<=-A0[d]<=-||d||². Keep the p variable before maximization; the remaining work is bounded by
$$
2 R_0^T p-p^T K p-\|d+J_t p\|^2
\le R_0^T K^{-1}R_0 .
$$
This proves the upper bound without a small parameter or an eigenmode gap. Since A0[h0]=<b,h0> and A0>=I, ||b-h0||²<=||b||², hence ||R0||<=M||J_t||. With k_min the least eigenvalue of K,
$$
\boxed{
\frac{R_0^T K^{-1}R_0}{1+\|J_t\|^2/k_{\min}}
\le J_{\rm soft}-J_{\rm hard}\le R_0^T K^{-1}R_0 .
}\tag{G520c}
$$
In particular for K=k_t I the exact leading coefficient is ||R0||², the absolute error is <=M²||J_t||^4/k_t² and the relative error is uniformly O(k_t^-1), independently of normal stiffness, including hard normal and arbitrary b. If R0=0 the deficit is exactly zero at every positive K. The actual driven shear force f_t=Kp equals J_t^*(b-u) by two-sided lineality stationarity; strong concavity at the soft optimizer gives ||u-h0||²<=J_soft-J_hard, so f_t->R0 uniformly as k_min->infinity. For scalar hardening G517 identifies R0 as the minimum-norm hard multiplier (in the chosen range). No extra rotational, frictional or nonlinear screw law is introduced.

For the uniform cap with one normal and one shear group define T_n(L) as the supremum of the normal-only gaps at k_n=L and k_n=infinity, with arbitrary fixed shear k_t>=1 or infinity and b in B_S. Under the lift hypothesis
$$
\boxed{T_n(L)\le T(L)\le T_n(L)+M^2\|J_t\|^2/L.}\tag{G520d}
$$
Use G519a and harden normal first, then shear; the normal comparison is bounded by T_n and the shear comparison by G520b. With several independent normal groups define T_n with all nonempty subsets thereof; several shear groups obey the same bound if the full product-range lift permits independent partial lifts of norm at most ||J_t||. This separates the cap problem into the unresolved normal contact regularity and an explicit inverse shear correction, at fixed layout. It is a theorem about driven supports; a physical buckling-load shear coefficient still follows its own G478/G495 hypotheses.

## 239. No universal cap-free multi-parameter field count (G521; stage 916)

G515's cap-independent retained count for one stiffness parameter cannot in general be extended to several independently varying groups using ONLY the forcing radius, effective spectral rank, number of groups and tolerance. The following exact counterexample gives a lower bound on ANY true feasible-field list (not merely ordered rectangles). It is an abstract closed convex cone, not a physical plate equilibrium or a claim of a shear-dependent frictionless gap.

Use V=R^5 with coordinates (x1,x2,y,z,h), B=I, R=0, G[u]=y²+z²/4. For a>2 let
$$
H_a=\{x_1,x_2\ge0,\ y^2\le a^2 x_1x_2,\ z,h\in\mathbb R\}.
$$
This is closed convex: it is the inverse image of the 2-by-2 PSD cone with offdiagonal y/a, times two free directions. Choose normal groups C1=x1,C2=x2 and a simple shear group Ct=h. The latter has a unit contact-lineality right inverse and is retained (the optimizing shear field in this example is zero). One may omit h to get the abstract two-group obstruction. All ports have norm one, joint coercivity constant at least one, simultaneous hard load d=4, and S=4 gives D_S=4G with M=2 and rank r=2, independent of a. For fixed finite k1,k2 and arbitrary shear, put K_i=1+k_i. At given y, the exact minimum port-plus-reference work in x1,x2 is
$$
\min_{x_1x_2\ge y^2/a^2}(K_1x_1^2+K_2x_2^2)
=2\sqrt{K_1 K_2}\,y^2/a^2.
$$
This is AM-GM with equality at x1x2=y²/a² and K1 x1²=K2 x2². Hence
$$
\boxed{
\lambda(k_1,k_2,k_t)=\min(1+2\sqrt{K_1K_2}/a^2,4),\qquad
I_H(1,k)=\max((1+2\sqrt{K_1K_2}/a^2)^{-1},1/4).
}\tag{G521a}
$$
The quotient splits by y,z and the nonnegative h work; each pure branch is feasible. On the exact transition K1 K2=a^4/4, for 2<=K1<=a^4/8, both finite multipliers are >=1 and I_H(1,k)=1/2, lambda=2. Fix any shear multiplier >=1. Suppose a finite true feasible trial list approximates I_H from below to absolute epsilon in (0,1/4) uniformly along this transition. A trial covering any point must have y nonzero, since with y=0 its quotient is <=1/4. Its squared normal ratios A=x1²/y², B=x2²/y² obey AB>=a^-4. Write q=1/2-epsilon and T_eps=q^-1-1>1. The trial's quotient >=q requires
$$
K_1 A+K_2 B\le T_\epsilon,
$$
since the omitted z contribution on the energy side has coefficient q-1/4>0 and the shear work is nonnegative. With K2=a^4/(4K1), the product of the two terms is >=1/4. Therefore
$$
l_\epsilon\le K_1 A\le u_\epsilon,\qquad
l_\epsilon=\frac{T_\epsilon-\sqrt{T_\epsilon^2-1}}2,\quad
u_\epsilon=\frac{T_\epsilon+\sqrt{T_\epsilon^2-1}}2 .
$$
This follows by t+1/(4t)<=T_eps. Each FIXED trial can thus cover at most log(u_eps/l_eps) length in the coordinate log K1, regardless of its other components and normalization. Covering the entire interval from log 2 to log(a^4/8) requires
$$
\boxed{
N_{\rm fields}\ge
\left\lceil\frac{\log(a^4/16)}
{\log(u_\epsilon/l_\epsilon)}\right\rceil .
}\tag{G521b}
$$
For any fixed epsilon this diverges as a->infinity while M,r,m,c and all port norms remain fixed. The conclusion also applies to any G509/G516 lower-index list and in particular any ordered-cell method based on such trials. It does not prohibit cap-independent counts involving additional quantitative cone geometry or a specific physical class, nor does it establish a lower bound on arbitrary alternative nonlinear representations (G521a itself is elementary). The shear-lift variant with two independent normal groups shows that even a perfectly regular simple shear law does not remove the multi-parameter obstruction. The example is not a varying physical screw layout or a claim that the actual two-sheet reference has this cone.

## 240. Scope after G521 (stage 916)

G517 identifies the exact driven inverse coefficient and hard force attainment/selection; G518 gives the exact force-radius transforms and sharp reciprocal power law; G519 identifies the uniform cap as the supremum of mixed-slice gaps and proves exact uniform inverse and limsup coefficients without an invalid minimax interchange. G520 gives exact relative shear shorting and cap separation under a checked contact-lineality lift. G521 proves the absence of a universal multi-parameter true-field cardinality bound based only on tolerance, compact spectral rank/radius, group count and port norms, even with a free linear shear channel. These are fixed-layout abstract driven-support results with an explicit counterexample, not proof of actual normal pressure finiteness or a sharp physical load exponent. The physical reference cap, contact-series feasible recovery, geometry-dependent multi-parameter counts, moving physical screws and design-dependent prestress remain separate. Exact symbolic checks executed locally; no full regression, FE, experiments, independent continuum audit or journal theorem change.


## 241. Physical driven-field energy contraction under lower-order forcing (G522; stage 917)

Use G417's fixed parallel local panel-network class, not an assumed contact region or a modal ansatz. Each distinct interior normal site has a fixed disjoint disk in every participating panel, with a constant local gap graph of inequalities w_i-w_j>=0. All normal rows at a site are repaired together; take one common normal multiplier with fixed positive base weights. The same argument applies to a subset only if the compatible affine repair can preserve every other installed observation, including redundant hard rows; this is not automatic. Supports admit the local variations of G417. Both longitudinal edges of the reference pair remain free; all physical normal pins strictly interior. Uniform positive bounded measurable local coupled membrane/bending constitutive laws are allowed. Retain the G407 contact-lineality, normal-invisible bounded shear lift for the entire simple averaged linear shear map, with fixed L² footprint kernels in membrane displacement and transverse slopes. The correction restores ALL shear observations exactly, so their independent finite or infinite stiffnesses are immaterial to the comparison. No G-null lift is needed for the driven estimates here.

Choose a positive reference E0=B+R0 with R0 a finite-rank nonnegative lower-order form controlling ker B. For example when the elastic kernel is finite-dimensional and B has its stated gap off that kernel, take squared L² moments against an L²-orthonormal basis of ker B on the full collection of fields. This form is positive on the kernel and bounded by the squared product L² norm; the usual finite-rank coercivity contradiction proves E0 equivalent to the energy norm. Keep all mechanically legitimate relative rigid fields. R is the Riesz operator of R0 in E0, so B=I-R; the correction is subtracted exactly in the stability index. Define the lower-order norm
$$
\|u\|_{\rm lo}^2=\sum_i(\|v_i\|_{L^2}^2+\|w_i\|_{H^1}^2).
$$
For prescribed bounded nonnegative transverse-gradient geometric work G, 0<=s<=S and b in B_S={D_S^(1/2)z:||z||<=1}, D_S=R+SG, we have
$$
|\langle b,\zeta\rangle_{E0}|\le \sqrt{R_0[\zeta]+S G[\zeta]}
\le C_S\|\zeta\|_{\rm lo}.
\tag{G522a}
$$
This explains why a lower-order reference correction matters for this particular physical cap estimate. It is not a requirement of the abstract spectral theorem. More generally the proof works for any forcing family with the last inequality and a common bounded E0 norm.

Let u be the unique driven maximizer at b, finite normal k>=1, and arbitrary fixed shear multipliers (also exact hard). In the hard-normal case take all pins exact and r_p=0. Scaling stationarity gives A[u]=<b,u>, hence ||u||_{E0}<=||b||<=M, where M=sqrt(||D_S||). Let E_p(R) denote the actual sum of elastic strain energies on the local disk; r_p is the norm of the weighted normal observations at p. The proof of G417 is local: its affine center error depends only on r_p, not on remote observations. Use the same fixed double-log cutoff parameter J and core radius theta of G417. The lower-order bound BEFORE restoring shear is C_J(R sqrt(E_p(R))+r_p), by the first inequality in G417d (do not replace sqrt(E_p(R)) by a constant). The shear lift has norm bounded by the same quantity and preserves all normal rows. On r_p<=R<=R0_disk the repaired fields are uniformly bounded in energy. Thus the additional elastic change from the lift, the difference of R0 works, and the linear forcing work are each at most a fixed constant times R sqrt(E_p(R))+r_p. For R0 this follows by polarizing the bounded lower-order quadratic form; for the forcing use G522a. By G417c, the full repaired field h satisfies
$$
E_0[h]-E_0[u]+2\langle b,u-h\rangle
\le -E_p(\theta R)+C J^{-2} E_p(R)
+C_J(r_p^2/R^2+R\sqrt{E_p(R)}+r_p).
$$
All other normal rows and all shear observations remain unchanged. Since u maximizes the full driven objective, the left side minus k r_p² is nonnegative (omit that term at a hard pin, where r_p=0). Choose J once sufficiently large, then use Young's inequality on R sqrt(E_p(R)) and r_p<=(R²+r_p²/R²)/2. In particular one can arrange q=1/2 by choosing the Young coefficient <=1/4 and C/J²<=1/4. This proves
$$
\boxed{E_p(\theta R)+k r_p^2
\le q E_p(R)+C(R^2+r_p^2/R^2),\quad r_p\le R\le R0_{\rm disk}.}\tag{G522b}
$$
The exact hard-normal convention is zero for the penalty term. Constants depend on the fixed geometry/materials/lift/forcing cap and chosen cutoff, not on k or any shear stiffness. Discard the penalty to iterate on R_j=theta^j R0_disk as in G418. For every fixed 0<eta<min(2,log(q)/log(theta)), sum the geometric series (q<theta^eta) and use monotonicity of E_p between adjacent radii. The result is
$$
\boxed{E_p(R)\le C(R^\eta+r_p^2/R^2),\qquad r_p\le R\le R0_{\rm disk}.}\tag{G522c}
$$
No quantitative numerical value or sharpness of eta is asserted. In particular the improved R² forcing remainder does not imply that eta is close to 2, because theta can be extremely small. These estimates exploit actual driven minimization; G502 excludes a uniform strong H² metric repair on all bounded fields. The local construction does not cover a pin on an edge or seam, arbitrary inclined gaps, or a graph changing inside the disk.

## 242. Positive-power physical normal driven cap and sharp scalar optimization (G523; stage 918)

Retain G522 with one common normal group. Put r=||C_n u|| for the actual driven soft optimizer. Since A[u]=<b,u><=M², r<=M/sqrt(k). If r=0 the optimizer is already hard and its deficit is zero. Otherwise repair all the finitely many disjoint disks with the same radius R comparable to r^{2/(2+eta)}, in fixed dimensionless scales; for sufficiently large k this obeys r<=R<=R0_disk. Use G522c at each disk with r_p<=r, G417c and the refined lower-order bound in G522; combine all local repairs and restore the original stacked shear observation with a single lift. The full h is actually feasible and hard in normal, with identical shear work. Because the number of disks is fixed, the lower-order errors sum to at most C(R sqrt(sum E_p(R))+r), absorbable into C(R²+sum E_p(R)+r²/R²). Hence
$$
E_0[h]-E_0[u]+2\langle b,u-h\rangle\le C(R^\eta+r^2/R^2)
\le A r^\beta,\qquad \beta=\frac{2\eta}{2+\eta}.
$$
Testing h in the hard-normal driven objective and subtracting the soft objective gives
$$
\boxed{0\le J(b,k,k_t)-J(b,\infty,k_t)\le A r^\beta-k r^2.}\tag{G523a}
$$
Uniformity in b in B_S and in independently finite or hard shear multipliers follows from G522. Optimize the right side over r>=0; its maximizer is r_*=(A beta/(2k))^(1/(2-beta)) and its value is A(1-beta/2)(A beta/2)^(beta/(2-beta)) k^(-beta/(2-beta)). Therefore
$$
\boxed{T_n(L)\le A_n L^{-\eta/2},\qquad
A_n=A(1-\beta/2)(A\beta/2)^{\eta/2}.}\tag{G523b}
$$
Increase A_n for the bounded range of L>=1 if necessary. This is a proved conservative positive-power bound on the PHYSICAL DRIVEN cap of G520d, not merely a restatement of G419's physical load bound. No finite pressure, exact hard multiplier, or fixed active contact region is assumed. From G523a,
$$
\boxed{\|C_nu\|\le(A/k)^{(2+\eta)/4},\qquad
\|kC_nu\|\le A^{(2+\eta)/4}k^{(2-\eta)/4}.}\tag{G523c}
$$
These are virtual driven normal observations and forces. At fixed normal hard sites G522c also gives the point differentiability and vanishing-gap upper order of G420 by its scaled affine Poincare argument. Neither a sharp exponent nor individual finite contact pressure follows. In particular all constants need actual geometry and support verification; there is no bound uniform in moving count or shrinking clearance.

## 243. Explicit joint cap and force-radius bound, with linear shear (G524; stage 919)

Under G522–G523, assume the selected shear groups admit the G520 lift invisible to any other installed groups. For one stacked shear group this is exactly the stated lift; for independent components require the full product-range lift or the corresponding partial lift property of G520. Combining G520d with G523 yields
$$
\boxed{T(L)\le A_n L^{-\alpha}+A_t/L\le (A_n+A_t)L^{-\alpha},\quad
\alpha=\eta/2\in(0,1),\quad A_t=M^2\|J_t\|^2.}\tag{G524a}
$$
All relative normal/shear stiffness speeds are permitted. In the G513 grid, put A_*=A_n+A_t, q_g=1+epsilon/(8M²), and choose
$$
n=\max\left(1,\left\lceil\frac{\log(\max(1,(8A_*/\epsilon)^{1/\alpha}))}{\log q_g}\right\rceil\right).
$$
Then L=q_g^n is sufficient and the retained field count is at most (1+8M/sqrt(epsilon))^r_eff (n+2)^m, with r_eff from the compact tail of D_S as in G513. For a fixed physical model this gives an explicit sufficient cap and count in terms of proved constants, rather than an unknown cap function. No minimum count or small computational cost is claimed. A finite effective bound still needs certified numerical bounds on the cutoff/material/Korn/lift constants and the spectral tail; G390 supplies an applicable geometric tail when its hypotheses hold.

Extend the mixed-slice T to L>0 by G519a, increasing A_* if necessary since T<=M² for L<1. By the exact G519c transform and maximizing A_* L^-alpha-R²/L,
$$
\boxed{E_*(R)\le (1-\alpha)A_*(\alpha A_*)^{\alpha/(1-\alpha)}
R^{-2\alpha/(1-\alpha)}.}\tag{G524b}
$$
The exponent equals 2 eta/(2-eta). This is an upper bound on the worst minimum dual defect over the physical driven contexts, not a sharp asymptotic equivalent or a finite pressure result. If the constants are known, G524a also bounds the actual spectral index excess at the hard load, but the sharp coefficient of the load cannot simply be identified with that excess. The following theorem makes the exact missing conversion explicit without requiring a unique critical mode.

## 244. General moving-forcing conversion from driven support to physical buckling deficit (G525; stage 920)

Return to the abstract G507/G510 model, not the local hypotheses of G522. Use arbitrary fixed bounded finite normal and simple averaged shear ports, H weakly closed convex homogeneous, B=I-R>=0, compact positive R,G (finite-rank R suffices), joint coercivity B[u]+sum_j||C_j u||²>=c||u||² on H, and finite positive simultaneous hard load d. All critical fields exist by the earlier assumptions. Let k=(k_j) tend to the all-hard corner with min_j k_j->infinity (some groups may already be hard). Write delta_k=d-lambda(k), T_k=sup_{b in B_d}(J_H(b,k)-J_H(b,infinity)); T_k->0 by G513. Denote J_H(b,k) by J_k(b) and J_H(b,infinity) by J_inf(b). A convenient factorization of the entire numerator, avoiding differentiation of a possibly singular operator square root, is
$$
b_s(z)=R^{1/2}z_1+\sqrt{s}\,G^{1/2}z_2,\qquad
z=(z_1,z_2)\in\mathcal Z=\{(z_1,z_2):\|z_1\|^2+\|z_2\|^2\le1\}.
$$
The image of this weakly compact ball is exactly B_s: both closed convex sets have support sqrt(R[v]+sG[v]). Compactness of R,G makes b_s and its s derivative norm-continuous for weak z on a positive compact s interval. The index is I_k(s)=max_Z J_k(b_s(z)). The unique driven maximizer v_k(b) is 1-Lipschitz in b in E0 by adding the two strong monotonicity projection inequalities (the fixed installed A>=I and hard slice stay unchanged). Also J_k is differentiable in b with derivative 2v_k(b): comparison of objectives at b and b+e sandwiches the increment between 2<b increment,v_k(b)> and 2<b increment,v_k(b+e)>. The Lipschitz property gives a uniform O(||e||²) remainder. For every b in B_d,
$$
\|v_k(b)-v_\infty(b)\|^2\le J_k(b)-J_\infty(b)\le T_k,
$$
since the hard optimizer is feasible in the soft problem and its spring work is zero. Define
$$
g(z)=\frac{1}{\sqrt d}\langle G^{1/2}z_2,v_\infty(b_d(z))\rangle,\quad
j_\infty(z)=J_\infty(b_d(z)).
$$
Taylor expansion of b_s and the preceding uniform objective estimate yield, uniformly over z and 0<=a<=d/2,
$$
\boxed{J_k(b_{d-a}(z))=J_k(b_d(z))-a g(z)
+O(a\sqrt{T_k}+a^2).}\tag{G525a}
$$
Constants are fixed-model constants, not dependent on relative hardening speeds. No differentiability of the contact active set is used.

Let Z_*={z:j_inf(z)=1}. It is nonempty compact in the weak topology, because the hard index at d is one. For z in Z_*, put v=v_inf(b_d(z)). Since A_inf=I on the hard slice, scaling gives ||v||²=<b_d,v>=J_inf=1. Hard stability gives D_d[v]<=1. Cauchy–Schwarz in the product factor space shows equality throughout, so z=(R^(1/2)v,sqrt(d)G^(1/2)v) and D_d[v]=1. Therefore v is a hard critical field in reference-unit normalization, and
$$
\boxed{g(z)=G[v]\ge c/d>0\quad(z\in Z_*).}\tag{G525b}
$$
Conversely every reference-unit simultaneous hard critical field yields this active z. By compactness and continuity choose a fixed sigma>0 sufficiently small that g>=c/(2d) on Z_sigma={z:j_inf(z)>=1-sigma}. At s=lambda(k), for large k, all maximizing z are in Z_sigma: outside it J_k(b_s)<=J_inf(b_s)+T_k, and J_inf(b_s) differs uniformly from j_inf by O(delta_k); alternatively use G525a and bounded g. Since I_k(lambda)=1, define
$$
P_k=\max_{z\in Z_\sigma}\frac{(J_k(b_d(z))-1)_+}{g(z)}.
$$
The expansion G525a gives
$$
\boxed{|\delta_k-P_k|\le C(\delta_k\sqrt{T_k}+\delta_k^2).}\tag{G525c}
$$
For the upper estimate on P_k, every z has J_k(b_lambda)<=1; apply the expansion and divide by g>=c/(2d). For the lower estimate use a maximizing z at lambda (in Z_sigma); replacing the numerator by its positive part cannot decrease it. If delta_k=0 both are zero, since I_k(d)=1; otherwise P_k/delta_k->1. Thus G525c is a relative first-order conversion even if no power equivalent exists, retaining near-active directions and their different geometric works. G440a also ensures delta_k=O(T_k) (or use G525c and P_k<=2d T_k/c). The exact nonlinear minimization has not been evaluated; P_k uses driven support at the single fixed target d, rather than an unknown shifted target. This distinction is essential for general nonunique hard modes.

## 245. Sharp profile transfer and inverse coefficient with competing hard modes (G526; stage 921)

In G525 suppose a positive scale a_k->0 is given along any path to the all-hard corner, and a finite continuous profile P on B_d satisfies
$$
\sup_{b\in B_d}\left|\frac{J_k(b)-J_\infty(b)}{a_k}-P(b)\right|\longrightarrow0.
\tag{G526a}
$$
The profile is necessarily nonnegative. This is a conditional sharp-profile hypothesis, not implied solely by a uniform upper power bound. Then T_k=O(a_k), delta_k=O(a_k), and G525c gives the exact coefficient
$$
\boxed{\lim\frac{d-\lambda(k)}{a_k}
=\max_{z\in Z_*}\frac{P(b_d(z))}{G[v_\infty(b_d(z))]}
=\max_{\substack{v\in H\cap\ker C,\ \|v\|=1\\B[v]=dG[v]}}
\frac{P(D_d v)}{G[v]}.}\tag{G526b}
$$
Proof: on Z_* the numerator in P_k equals the driven defect. These active trials give the lower bound on P_k/a_k. For an upper bound if P_k>0 select a maximizing z_k in Z_sigma. Its hard value is >=1-O(a_k), so weak cluster points belong to Z_*; the compact forcing map and continuity of P and g show the limsup of the ratio is no greater than the active maximum (the negative hard deficit can only reduce it). If P_k=0 along a subsequence the upper bound is immediate. Then G525c transfers the limit. A zero maximum proves o(a_k), not a positive equivalent. For comparison the index excess at d has coefficient max_{Z_*}P(b_d(z)), generally a different optimization. No simple eigenvalue or mode continuation is assumed.

For the common weighted stiffness ray k_j=k b_j with fixed b_j>0 (weights absorbed in C), G517 gives the pointwise coefficient Q(b)=inf_{f in F_infty(b)}||f||². If Q is finite and continuous on B_d, then k[J_k(b)-J_inf(b)] increases pointwise to Q; each function of b is continuous, and compactness plus Dini gives the uniform convergence G526a with a_k=1/k. Consequently the physical load coefficient is max_{hard v} Q(D_d v)/G[v]. Merely finite pointwise multipliers, or even a uniform bound without continuity, are not enough for this Dini step. Without uniform profile G525c remains valid. This is an exact bridge between the driven force coefficient and the physical normalized buckling law under an explicit sufficient hypothesis; it does not identify arbitrary virtual connector forces with physical critical reactions.

## 246. Exact competing-mode example and the necessity of geometric normalization (G527; stage 922)

Consider a bilateral abstract compatible space R^4 with two independent coordinate pairs (z_i,h_i), H=V, normal port C=(h_1,h_2), and an optional independent free linear shear coordinate h_t with B contribution h_t² and C_t=h_t (no geometric work); the shear optimum is zero. Set physical elastic matrices on the two pairs
$$
B_i=\begin{pmatrix}2&-c_i\\-c_i&a_i\end{pmatrix},\quad G_i=\operatorname{diag}(1,0),\quad
(c_1,a_1)=(1,2),\quad(c_2,a_2)=(2,3).
$$
Both B_i are positive definite. Choose the permissible nonnegative reference corrections R0_i=diag(r_i,0), r_1=0,r_2=10 (the positive reference need not be minimal); E0=B+R0. The hard critical load is d=2 on a two-dimensional hard subspace. Exact elimination of h_i for the physical quotient gives
$$
\lambda(k)=\min_i\left(2-\frac{c_i^2}{k+a_i}\right),\qquad
\lim_{k\to\infty}k(2-\lambda(k))=4 .
$$
The spectral index at d=2 instead has exact block values (positive rank-one numerator)
$$
I_i(2,k)=1+\frac{c_i^2}{(2+r_i)(k+a_i)-c_i^2}.
$$
Thus the leading index-excess coefficients are 1/2 and 1/3, respectively; for sufficiently large k the first block maximizes the index at d, but the second determines the lowest physical load. On each reference-unit pure hard field G[v_i]=1/(2+r_i), and G526b divides those coefficients by G[v_i], giving 1 and 4. On mixed hard fields the numerator and geometric denominator are corresponding nonnegative weighted sums, so their ratio is bounded by the maximum 4 and attains it at block 2. This verifies the sharp distinction between a fixed-target spectral index selector and the actual physical load selector. It is an abstract exactly solvable example, not a thin-walled benchmark; adding the free linear shear channel leaves all conclusions unchanged. No claim that the reference correction changes the physical load.

## 247. Scope after G527 (stage 922)

G522–G524 establish a conservative positive-power driven cap for the G417 fixed compatible parallel local contact class, with a lower-order reference correction and a checked normal-invisible linear shear lift. They supply a cap, a conditional explicit numerical list-size estimate in terms of proved constants, and a uniform dual-defect upper order. G525 gives a general moving-forcing, near-active ratio conversion with relative first-order error without assuming a unique mode or a power law. G526 identifies the sharp physical load coefficient from a uniform driven profile (in particular a continuous finite hard multiplier coefficient); G527 shows why geometric normalization changes mode selection. Actual sharp normal driven profile, individual pressure finiteness and numerical values of all physical constants are not proved. The general folded/inclined contact problem, moving layouts/count and design-dependent prestress remain separate. No independent continuum audit, FE, experiments, full regression or journal theorem change. Exact algebraic checks executed locally.


## 248. Exact critical-forcing sandwich without uniform profile convergence (G528; stage 923)

Retain the abstract fixed-layout G401/G525 model: full compatible real Hilbert space V, E0=B+R0 coercive, B=I-R>=0 in E0 Riesz coordinates, R,G compact nonnegative, G prescribed, closed convex homogeneous H, finite bounded weighted normal and simple averaged two-component linear shear observations C_j. Joint cone coercivity holds with c>0 and simultaneous hard ceiling d is finite positive. All works use the no-common-half convention. Allow independent k_j>=1 or infinity with exact hard compression; put tau_j=1/k_j (zero for infinity). No pressure, lift or modal simplicity assumption is used in this section.

For ANY normalized actual critical field u_k, G[u_k]=1, put s=lambda(k), a=A_k[u_k]=s+R[u_k]>0, b=D_s u_k/sqrt(a), v=u_k/sqrt(a). Hard rows in A_k are interpreted on the corresponding subspace. Since D_s[u_k]=a, b belongs to B_s: take z=D_s^(1/2)u_k/sqrt(a) in its unit ball. Stability implies J_k(b)<=1 and testing v gives 1. By strict concavity v is the unique driven maximizer. This is exact, not a choice of a continuation of the critical mode.

Let h=Pi_(H intersect ker C)b in E0 and j=J_inf(b)=||h||². Its scaling stationarity is <b,h>=j. Since b in B_s, j²<=D_s[h]. Since h is hard, D_d[h]<=||h||²=j. Consequently whenever G[h]>0,
$$
\boxed{(d-s)G[h]\le j(1-j),\quad
0\le d-s\le\frac{j(1-j)}{G[h]}.}\tag{G528a}
$$
For any attained simultaneous hard driven multiplier f=(f_j), defined by b-h-sum C_j^*f_j in H^circ with zero work on h, completing the spring squares gives J_k(b)-J_inf(b)<=sum tau_j||f_j||² (hard groups give zero on their constrained trials). Thus
$$
\boxed{d-\lambda(k)\le \frac{j}{G[h]}\sum_j\tau_j\|f_j\|^2.}\tag{G528b}
$$
This is a certificate based ONLY on the hard projection of actual critical forcing, not on all b in B_d.

For the converse lower estimate take ANY reference-unit simultaneous hard critical v_* with D_d[v_*]=1, b_*=D_d v_* in B_d, and w the driven soft maximizer at b_* (including mixed hard rows). Its J=J_k(b_*)=A_k[w]=<b_*,w>>=1. By Cauchy Schwarz D_d[w]>=J², while stability at s gives D_d[w]-A_k[w]<=(d-s)G[w]. Hence, for G[w]>0,
$$
\boxed{d-\lambda(k)\ge \frac{J(J-1)}{G[w]}.}\tag{G528c}
$$
As all stiffnesses harden, G401 compactness yields a strongly convergent subsequence of every actual normalized critical sequence: weak limits have G=1 and B>=d; B[u_k]<=s<=d, compact R and convergence of B give convergence of reference norms, hence strong convergence and vanishing spring work. Along it u_k->z, G[z]=1, B[z]=d. Thus a->||z||², b->D_d v_* with v_*=z/||z||, h->v_* by nonexpansiveness, j->1 and G[h]->1/||z||²>0. In (G528c), w->v_* by strong concavity and hard convergence (G525). This proves that the geometric prefactors are asymptotically exact along critical subsequences. No uniform continuity of the hard multiplier profile on the entire forcing ellipsoid is needed to use these sandwiches. In particular an unattained hard multiplier at any active b_* forces k(d-lambda(k)) to diverge on the common positive weighted ray by G517b and G528c. This is not the claim that arbitrary inactive forcing multipliers must be bounded for an inverse physical law.

## 249. Exact local pressure to hard-multiplier identification (G529; stage 924)

Now add explicit mechanical local compatibility hypotheses. At finitely many distinct strictly interior sites p_i, let g_i be independent continuous H² normal gap coordinates in a local orthant, with all components hard pinned to zero and C_(n,i)=N_i g_i(p_i), N_i injective on the gap coordinates. Scalar gaps and redundant weighted copies of a scalar pin are included. In disjoint interior disks assume the bounded local lift of arbitrary compactly supported H² gap increments exists, changes no other affected gap inequalities except by the stated gap increment, preserves supports and other normal sites, and can be corrected to have zero averaged shear by a fixed bounded normal-invisible contact-lineality right inverse J_t. This is the compatible parallel scalar pair or the independent compatible orthant patch of G486/G493; it is not automatic at folds or inclined/sloping gaps. The full shear range is Z_t=ran C_t; compress redundant coordinates to that range. The pure membrane lift when available is one realization. Keep both free longitudinal edges of the reference pair. No unaveraged H¹ displacement or H² slope point observation is used.

Fix b and a hard-normal driven solution h, with other spring works absorbed in A0 and any fixed hard shear equalities in X. The residual on the working cone H'=H intersect X is T=A0 h-b, with T(h)=0 and T(w)>=0 for every hard-normal feasible w. Let L_i phi be the compatible local gap lift with zero shear. Define T_i(phi)=<T,L_i phi>. Away from p_i, T_i is a positive vector Radon measure mu_i on the punctured disk, with each component supported on the corresponding zero gap: nonnegative variations with zero pin value give positivity; variations of either sign supported where that gap is positive give zero. If every component has finite punctured mass on an inner cutoff disk, then
$$
T_i(\phi)=\int\phi^T\,d\mu_i-F_i^T\phi(p_i)
\tag{G529a}
$$
there. Indeed the finite measure is a bounded H² dual by the 2D embedding; the difference distribution is supported at the point. Such a distribution is a finite sum of delta derivatives, and membership in H^-2 in dimension two excludes all positive-order derivatives (localize and use the divergent high-frequency integral of |xi|^(2l)/(1+|xi|²)^2 for degree l>=1). Thus only a point value remains. Equivalently F_i=int chi dmu_i-T_i(chi) componentwise for a fixed cutoff equal to one near the point. Under G485's scalar principal/source hypotheses F_i>=0 for a scalar gap; the vector signs need not be positive.

The EXACT normal multiplier set in the working space is
$$
\boxed{\mathcal F_n(b)=\prod_i\{f_i:N_i^T f_i\ge F_i\}.}\tag{G529b}
$$
In particular it is nonempty iff all local punctured pressures are finite, under the stated local lift and cutoff compatibility. Necessity: if a hard multiplier exists, the residual T_i+(N_i^Tf_i)^T delta_p is positive on every nonnegative local test by the ambient polar condition; hence a positive measure on the whole disk, locally finite. Its punctured part is mu_i and its atom is N_i^Tf_i-F_i>=0. For sufficiency take any w in H' and subtract sum_i L_i(chi_i g_i(w)) using disjoint nonnegative cutoffs equal to one near their pins and supported in the disks of (G529a). The repaired field is actually hard-normal feasible: each affected gap becomes (1-chi_i)g_i(w), all other inequalities unchanged, all fixed hard shear preserved. Thus T(w)>=sum_i T_i(chi_i g_i(w))>=-sum_i F_i^T g_i(w)(p_i). Since these values are nonnegative, (G529b) gives T(w)+sum_i f_i^T C_(n,i)w>=0. Orthogonality on h follows from its hard observations and T(h)=0. This proves exact sufficiency globally without assuming any attained ambient pressure measure outside the disks.

For simultaneous hard normal and shear with A0=I, first work on X=ker C_t. The shear multiplier on Z_t is uniquely f_t=J_t^*(b-h), as follows by testing both signs of the contact-lineality lift. Conversely any w in H can be reduced to w-J_t C_t w in H intersect X, so every product normal multiplier of (G529b), together with this f_t, gives a valid ambient hard multiplier. Redundant shear force components orthogonal to Z_t may be omitted. For a soft shear baseline A0=I+C_t^*K_t C_t the same normal-only formula holds on H; the actual virtual shear force K_t C_t h=J_t^*(b-h) for scalar group stiffness (or with K_t compressed to Z_t). Neither argument uses G[J_t p]=0.

Let W_i=N_i^T N_i>0 and define q_i>=0 by the unique quadratic maximum of 2F_i^T q-q^T W_i q. The active-set expression of G495 applies. Its conditions W_i q_i-F_i>=0 and q_i^T(W_i q_i-F_i)=0 prove that f_i^*=N_i q_i is the unique minimum-norm element of (G529b): for every feasible f, <f_i^*,f-f_i^*>=q_i^T(N_i^Tf-W_iq_i)>=0. Thus
$$
\boxed{\min_{f_i:N_i^Tf_i\ge F_i}\|f_i\|^2
=\|N_i q_i\|^2=2F_i^T q_i-q_i^T W_i q_i.}\tag{G529c}
$$
The coefficient is explicitly finite-dimensional, including redundant rows. For one scalar with base weight a_i>0 and F_i>=0 it is F_i²/a_i. The local F_i scales linearly with positive scaling of the residual. For scalar group multipliers with common normal and common shear stiffness, the same minimum-norm hard multiplier simultaneously minimizes the two group squared norms, because the product normal constraints and fixed shear value separate. This is an exact equivalence between finite local pressure and virtual multiplier attainment, not proof of individual finiteness.

## 250. Sharp full-plane radial kernel and improved coupled pressure criterion (G530; stage 925)

Improve G492b, retaining E(X)=M |X|² log|X| and the source hypotheses of G493. The full-plane isotropic radial defect J(e,Y) has the EXACT range
$$
\boxed{-\xi_*\le J(e,Y)\le \xi_*,\quad
\xi_*\tanh\xi_*=1,\quad \xi_*>0.}\tag{G530a}
$$
Proof: a=|Y|²,b=|e-Y|², |e|=1. Swapping a,b reverses J; reduce to b>=a>0 and write t=sqrt(b/a)>=1. Then
J=log t+a[t²-1-(1+t²)log t].
The coefficient of a is nonpositive since tanh(log t)<=log t. The triangle inequality gives a>=1/(1+t)² with equality when Y is on the segment from 0 to e, at distance 1/(1+t) from 0. Thus for each t the maximum is (t-1)/(t+1)+2t log t/(t+1)². With x=(log t)/2 this is H(x)=tanh x+x sech² x. Its derivative is 2 sech² x(1-x tanh x), and x tanh x increases strictly from 0 to infinity. At the unique critical x=xi_*, H(x)=x. Endpoint values t=1 and t=infinity are 0 and 1, and Y=0,e give the continuous limits ±1. The maximum and minimum are attained; no restriction to radial fields is made. The exterior sharp constant theta_*=e/2-1 of G492 is unchanged.

Consequently replace the signed off-diagonal coefficients in G493 by
$$
\boxed{\gamma^*_{jl}=\begin{cases}\xi_*-1,&M_{jl}\ge0,\\
1+\xi_*,&M_{jl}<0.\end{cases}}\tag{G530b}
$$
Use the strict weighted row test (1-theta_*) M_jj w_j>sum_(l!=j) gamma^*_(jl)|M_jl|w_l. The G493 proof remains valid with one explicit modification: to obtain (MF)_j>0 at a maximum mass ratio, bound only NEGATIVE off-diagonal entries from below (positive contributions can be dropped), because gamma^* for positive entries is now less than one. The strict row test implies M_jj w_j>sum_(M_jl<0)|M_jl|w_l, as gamma^* negative exceeds one. The same argument yields (Mv)_j>0 for the maximal concentration ratio in G493. The nearest-contact identity then uses the sharp exterior diagonal factor and G530b on all cross terms. All uniform mass, nonconcentration and strong-limit closure conclusions of G493 follow under this weaker sufficient test. It is still conditional on individual finite punctured pressures and the G487b source estimates. The equivalence to a nonnegative matrix spectral radius less than one is unchanged.

For the three-sheet successive-gap stack of G494 with equal outer rigidity D_o and middle D_m, the improved exact sufficient threshold is
$$
\boxed{D_m/D_o>\frac{1+\xi_*}{2-\mathrm e/2}-1
\simeq 2.4323905038.}\tag{G530c}
$$
The former sufficient threshold 3/(2-e/2)-1 was about 3.6812163. The new number is exact for this improved row test, not a necessary threshold of the physical finite-pressure branch. It also holds under a common elliptic-square metric after the same fixed linear coordinate change. No new uniformity in moving layouts or constitutive degeneracy follows.

## 251. Sharp physical coefficient from actual critical hard projections only (G531; stage 926)

Use G528–G529, and at each fixed site either the scalar G488/G489 contraction class or the vector G493 with the improved G530 test. Assume the constant-principal and lower-order local source conditions of those results, including the strong-precompact-source little-o radial defect of G487b along convergent actual critical forcing sequences and their hard projections. For instance in the uncoupled isotropic scalar pair with G transverse-gradient work and the G522 lower-order reference moments, b_k=D_s u_k/sqrt(a_k) corresponds to a lower-order variational forcing R0(u_k,.)+sG(u_k,.) divided by sqrt(a_k); its L² source data are strongly precompact when u_k converges strongly. The fixed footprint shear correction contributes lower-order data; its force is bounded and converges by J_t stationarity. For general mixed principal operators check G484/G487b separately. No source precompactness is asserted for the whole arbitrary ellipsoid B_d.

Take one common normal multiplier k_n and one common stacked shear multiplier k_t, with arbitrary relative speeds to infinity, permitting exact hard slices. For every sufficiently hard actual critical normalized field form b_k and its simultaneous hard driven projection h_k exactly as in G528. The ONLY new pressure finiteness hypothesis in this theorem is individual finite punctured mass of these h_k on the fixed local cutoff disks (for all such actual critical choices); no finiteness of all driven forcings or local affine hard replacements of G495 is imposed. This is a different conditional route and does not establish that the hypothesis is true for the reference plates.

For a convergent actual critical subsequence with limit z, let v_*=z/||z||. Then h_k->v_* and b_k->D_d v_* strongly by G528. G488/G493/G530 imply uniform pressure mass bounds and F_i(h_k,b_k)->F_i(v_*,D_d v_*); the limit is itself finite. The shear multiplier converges to J_t^*(D_d v_*-v_*). By G529 the minimum squared force norms of these projections are therefore bounded, and continuous along these convergent sequences. Compactness/contradiction gives a uniform bound on all such actual projections, so G528b gives delta=d-lambda=O(tau_n+tau_t). On the diagonal all hard critical fields v must have finite pressure: otherwise G529 implies no exact hard multiplier at b=D_d v and G517b/G528c contradict the diagonal inverse bound. All hard critical fields form a strongly compact reference-unit set, and the same source hypotheses give pressure/force continuity there by G488/G493/G530.

Use G-normalized hard z in Z={z in H intersect ker C:G[z]=1,B[z]=d}. Define Q_d=B-dG, F_i(z) from the residual Q_d z (the negative of D_d z-z), with the positive pressure minus point-force sign of G529a, and
$$
L_n(z)=\sum_i\|N_i q_i^*(F_i(z))\|^2,\qquad
L_t(z)=\|J_t^*Q_d z\|^2 .
$$
Positive scaling of residuals multiplies both coefficients by the squared scale; in particular G[v_*]^-1 converts them to their G-normalized values. From G528b along each actual critical subsequence,
delta<=tau_n L_n(z)+tau_t L_t(z)+o(tau_n+tau_t).
For the reverse bound use any fixed reference-unit hard v with b_*=D_d v, J_inf=1. Take nonnegative compatible local bump lifts of q_i^*(F_i(v)) with pin values fixed and shrinking supports, corrected to have zero shear, and add the lineality direction J_t f_t with f_t=J_t^*(b_*-v). The driven trial is v+tau_n times the sum of the bump lifts +tau_t J_t f_t; it is feasible, including when one compliance is zero. Its gain is
tau_n [sum_i (2F_i^T q_i-||N_i q_i||²)-2 sum_i int bump_i^T dmu_i]+tau_t||f_t||²-O((tau_n+tau_t)^2).
Here the quadratic remainder is for FIXED supports and follows by completing the original reference and spring quadratic; all shear and other pin observations are exactly preserved by the lifts. First take the stiffness limit, then shrink the supports so the finite atomless punctured pressure contribution tends to zero. G528c transfers this bound to the actual load with the correct G normalization. Along any subsequence of compliance ratios converging in [0,1], maximize over the strongly compact Z, and compare with the upper bound at the actual cluster. Thus
$$
\boxed{d-\lambda(k_n,k_t)=
\max_{z\in Z}\{\tau_n L_n(z)+\tau_t L_t(z)\}
+o(\tau_n+\tau_t).}\tag{G531}
$$
This reproduces the sharp physical coefficient of G495 by a genuinely different sufficient hypothesis: finite pressures of actual-critical-forcing hard projections, rather than finite pressures of all actual-target local affine replacements or uniform continuity of all driven profiles (G526). It covers multiple modes and arbitrary relative hardening speeds. It also gives the same necessary leading-order mode selection as G491: every actual cluster maximizes the weighted sum at its limiting compliance ratio; tied modes need not all occur. No equality of the two different finiteness hypotheses is asserted. The hard projections are global strongly convex driven contact problems with the Green construction of G514, not elementary evaluations.

## 252. Separate physical reaction convergence via normal-hard mixed projections (G532; stage 927)

Retain G531 and additionally require individual finite punctured pressure for the unique NORMAL-HARD driven projections h_(n,k) at the SAME actual forcing b_k and actual shear multiplier k_t (including exact hard shear), whenever k_n is finite. This is only needed for the separate normal reaction limit, not for G531. Use the same source hypotheses for these mixed projections. Along a convergent actual sequence as in G531, strong convergence of these projections to v_* follows from hardening convergence and strong concavity (G513/G525), since b_k->D_d v_*; the shear lift gives uniformly bounded virtual shear force J_t^*(b_k-h_(n,k)) for finite shear and the same hard multiplier on Z_t when hard. Thus their finite normal multiplier minimum f_(n,k)^* from G529 converges to f_n^*(D_d v_*) by G488/G493/G530 and continuity of the finite strictly convex quadratic projection of G529c. For the latter, coercivity of W_i bounds q_i and comparison of the two variational inequalities gives Lipschitz dependence on F_i.

The actual driven field v_k=u_k/sqrt(a_k) has normal virtual force f_(n,k)=k_n C_n v_k. Apply G517a with the current shear work included in A0, using the hard-normal minimum multiplier as a trial. It gives ||f_(n,k)||<=||f_(n,k)^*||, uniformly even if k_t hardens much faster or much slower. Any cluster of these finite-dimensional forces belongs to the simultaneous hard normal multiplier set in the fixed shear-hard working space: for every w in H intersect ker C_t, pass to the limit in the soft polar inequality
<b_k-v_k-C_n^*f_(n,k),w><=0.
The finite shear residual vanishes on such tests, and the inequality also holds when shear is already hard by compressed optimality. Orthogonality at v_* follows from <D_d v_*-v_*,v_*>=0 and the hard observations. By the upper norm bound and uniqueness of the minimum-norm hard normal force, every cluster equals f_n^*(D_d v_*). The physical G-normalized force is sqrt(a_k) times the virtual one. Therefore
$$
\boxed{k_n C_(n,i) u_k\longrightarrow N_i q_i^*(F_i(z)),
\qquad k_t C_t u_k\longrightarrow-J_t^*Q_d z.}\tag{G532}
$$
Each limit is along a critical subsequence u_k->z for the corresponding finite stiffness. The shear limit follows directly from two-sided lift stationarity at the actual driven solution (and is the same hard reaction when shear is exactly hard); it does not require the additional mixed-normal finiteness assumption. No division of a joint asymptotic error by the smaller compliance is made. For scalar base weight a_i, the unweighted normal spring reaction k_n a_i g_i(u_k)(p_i) tends to F_i(z), using F_i>=0. The normal force law is a new projection-based conditional proof, not a proof that the physical reference has finite pressure. The vector pressure may still have atom defects as in G496; no unconditional absence of soft pressure concentration is inferred.

## 253. Scope after G532 (stage 927)

G528 gives exact upper/lower critical-forcing inequalities without uniform driven-profile convergence. G529 identifies exact hard multiplier sets from finite compatible local pressure, including their necessity and minimum-norm finite matrix solution. G530 obtains the sharp whole-plane radial defect and weakens the sufficient coupled finite-pressure contraction threshold. G531 derives the physical sharp coefficient using only individual finite pressure of actual-critical-forcing simultaneous hard projections, with G487b source hypotheses and compatible local/shear lifts; G532 uses additional normal-hard mixed projections to identify both physical reaction limits independently of relative speeds. No unconditional individual pressure finiteness or sharp divergent physical coefficient, actual reference numerical evaluation, moving-layout/count theorem, design-dependent prestress, unrestricted folded contact, independent continuum audit, FE, experiment or journal change. Local symbolic checks and the numerical root of xi tanh xi=1 were executed, not a full regression.


## 254. Scale-resolved lower bound for a driven hard pressure (G533; stage 928)

Retain the general G517 driven formulation on the working cone H'=H intersect X, where X contains fixed hard equalities, A0=I_X plus fixed finite port work, and the variable normal group C_n has multiplier k>=1. All norms and Riesz pairings use E0=B+R0 as in G522; the reference correction is not an installed spring. Fixed prescribed G, full mechanically compatible fields, fixed layout, and simple averaged linear two-component shear are retained. In the physical statements below assume the G475/G529 disjoint interior disks with independent continuous H² gap coordinates, all observed at the site by N_i g_i(p_i) with injective N_i, and true compatible compact gap lifts preserving all other contact constraints, with bounded shear correction preserving every fixed shear observation (including hard shear). Local cones may be orthants or the fixed full-dimensional pointed cones of G475 with compatible lifts. Both longitudinal edges of the reference pair stay free. No edge or slope point observation is used.

Let h be the unique normal-hard driven maximizer at b, T=A0 h-b its residual, and mu_i its positive dual punctured pressure on disk i. Let T_i denote the residual on shear-corrected compact gap lifts. Complementarity and the compensated representation of G421/G475 are assumed or obtained by their weighted moment proof; in G522's physical class that moment follows from its local hard energy decay and the annular test of G420. For the more general cone, test an interior cone vector to bound the total variation by a fixed multiple of the positive pairing, as in G475. Choose a fixed nonnegative smooth cutoff chi_i equal to one on B_R0 and supported inside the compatible disk. Let e_i be a fixed interior vector of the local cone, so e_i dot dmu_i controls total variation from below. Put
$$
M_i(R)=\int_{R<|x-p_i|<R_0} e_i^T\,d\mu_i,\quad
\psi_R(x)=(1-|x-p_i|^2/R^2)_+^2.
$$
Use the lifted gap increment v_R corresponding to e_i psi_R. Its gap is nonnegative; it lies in H', is invisible to all fixed ports, changes no other normal site, and C_n v_R has squared norm a_i=||N_i e_i||²>0. By scaling and the bounded compatible lift A0[v_R]=||v_R||²<=b_i/R² for a fixed b_i>0. (If additional fixed finite works are present, require invisibility or include a uniform bound on them in b_i.) The compensation identity implies
$$
F_R=-T(v_R)=\int (\chi_i-\psi_R)e_i^T d\mu_i-T_i(\chi_i e_i)
\ge M_i(R)-T_i(\chi_i e_i).
$$
All integrals here are compensated, not separate infinite masses. Testing h+t v_R in the driven soft objective and maximizing the exact scalar quadratic over t>=0 yields
$$
\boxed{
J_k(b)-J_\infty(b)\ge
\frac{(F_R)_+^2}{A_0[v_R]+k a_i}
\ge \frac{(M_i(R)-T_i(\chi_i e_i))_+^2}{b_i/R^2+k a_i}.}\tag{G533a}
$$
No normalization denominator is needed for the driven problem. The optimizing amplitude for the first bound is (F_R)_+/(A0[v_R]+ka_i). The bound also holds for arbitrary finite or hard fixed shear stiffnesses because their work is preserved. The signs use T=A0 h-b. In particular at k=R^-2,
$$
\boxed{M_i(R)\le |T_i(\chi_i e_i)|+
\sqrt{(b_i+a_i)R^{-2}(J_{R^{-2}}(b)-J_\infty(b))}.}\tag{G533b}
$$
These are scale-by-scale bounds, valid without a homogeneous tangent or a power law. They are uniform on bounded forcing families with fixed lift and uniformly bounded cutoff residuals. For h hard-normal with arbitrary fixed shear, T_i cutoff work is bounded uniformly by ||h||+||b|| because the cutoff lift has zero shear; scaling stationarity gives ||h||<=||b||. With other exactly hard groups the pairings are taken on X. No proof of individual finite punctured mass is needed.

For a scalar isotropic gap with relative rigidity D_r and weighted displacement split of G426, e_i=1, A0[v_R]=D_r(64 pi/3)/R²+O(1) under the lower-order reference and lift assumptions (no membrane-bending principal cross terms in this coefficient calculation). If M_i(R)~c_mu R^-sigma, 0<sigma<1, the compensated layer integral of G433 gives F_R~c_mu I_sigma R^-sigma with I_sigma=8/[(2-sigma)(4-sigma)]. Setting R=l/sqrt(k) and optimizing l gives the same explicit coefficient as G433b, now for J_k-J_inf rather than the physical Rayleigh quotient:
$$
\liminf k^{1-\sigma}(J_k-J_\infty)\ge
(c_\mu I_\sigma)^2\sigma^\sigma(1-\sigma)^{1-\sigma}
a_i^{\sigma-1}(64\pi D_r/3)^{-\sigma}.
$$
This scalar coefficient is a lower bound from a particular radial trial, not the sharp contact-cell coefficient. G533a itself is valid for the compatible vector class without isotropy.

## 255. Global driven upper bound from the hard pressure alone (G534; stage 929)

Use G533's fixed compatible disks, cutoff lifts and hard driven maximizer h. For an arbitrary feasible soft field w in H', let r=||C_n w||, H0=||w-h|| in E0. Define W(R)>=1 to bound the cutoff residual coefficients, the pressure masses on R/2<|x-p_i| inside the fixed cutoffs, and the weighted inner moments
int_(s<R/2) (s/R)^gamma d|mu_i| for some fixed 0<gamma<1, summed over the finite sites. Let M(R) bound the absolute hard pointed gap amplitudes on B_R(p_i). This notation M(R) is distinct from the tail M_i(R) in G533. Require the compensated representations (G421/G475); no finite total pressure is assumed. Then
$$
\boxed{-T(w-h)\le C W(R)(r+R H_0+M(R)).}\tag{G534a}
$$
Proof: T(h)=0 by scaling; subtract from w the lifted cutoff gaps chi_i g_i(w). The remainder is truly hard-normal feasible with the same fixed hard constraints, so T(w)>=sum_i T_i(chi_i g_i(w)). The outer part of each compensated integral is bounded below by -C r W(R) by cone positivity. On B_(R/2), complementarity removes the hard gap itself. Write v=g_i(w-h). Scaled H² affine Poincare and the H²-to-C^gamma embedding on the fixed unit disk give
|v(x)-v(p_i)-A(x-p_i)|<=C R H0 (|x-p_i|/R)^gamma
with A the mean gradient on B_R (adjust the affine intercept at p_i). For each unit dual cone direction e and spatial unit direction d, feasibility of g_i(w) at p_i±R d/2 gives |e^T A d|<=C(r/R+M(R)/R+H0), because the hard gap is bounded by M(R) and the pin of w is controlled by r. Thus the negative compensated inner pairing with the unit dual pressure density is bounded by C(r+R H0+M(R))(s/R)^gamma. Integrate and add the bounded point coefficients. This is G475's affine estimate applied to a GLOBAL hard driven projection, not a local affine replacement. No estimate on the sign of the displacement difference itself is assumed.

The soft driven gain relative to h is exactly
$$
J(w;k)-J_\infty(b)=-2T(w-h)-A_0[w-h]-k r^2 .
$$
Use A0>=I, G534a, and complete the two negative squares. Maximizing over the soft fields proves the general modulus bound
$$
\boxed{
0\le J_k(b)-J_\infty(b)
\le C_1[(k^{-1}+R^2)W(R)^2+M(R)W(R)].}\tag{G534b}
$$
The same proof retaining half of each square bounds the actual driven ||w_k-h||²+k||C_n w_k||² by twice an enlarged right side. All constants are uniform for fixed mechanical data and uniform source/pressure/gap bounds, independent of the fixed shear stiffnesses because the lifts preserve them and A0>=I. This bound requires only the corresponding hard driven projection, not pressure regularity of the soft fields or local replacements, nor a second-order global secant gap.

In the constant-principal physical source class of G479 (or G484d's mixed principal reduction with the corresponding degree -3/-4 L² source estimates), assume bounded hard fields, uniformly bounded lower-order L² sources and cutoff coefficients. If for 0<sigma<1 all punctured pressure tails are O(R^-sigma), the G479 convolution estimate gives full transverse Hessian growth O(R^(1-sigma)), and the affine dyadic argument gives pointed gap growth O(R^(2-sigma)). For the mixed symbol the same Hessian kernel estimate applies to its smooth even positive quartic-effective inverse angular symbol; the lower-order transverse multiplier estimates and homogeneous remainder bounds must be checked as in G484/G487. Choose gamma in (sigma,1), sum dyadic annuli to obtain W(R)=O(R^-sigma). Substituting R=k^-1/2 for sufficiently large k, we obtain
$$
\boxed{
J_k-J_\infty=O(k^{-(1-\sigma)}),\quad
||w_k-h||=O(k^{-(1-\sigma)/2}),\quad
||C_n w_k||=O(k^{-(2-\sigma)/2}).}\tag{G534c}
$$
The result is an upper order, not an asymptotic equivalent. No assertion at sigma=0 from this convolution argument is made; the finite-mass endpoint uses G529/G517. The hard-normal projection is on the entire compatible domain, even though pressure estimates are local.

## 256. Necessary and sufficient physical driven cap rate (G535; stage 930)

Use G533-G534 on the mixed normal-hard driven family with b in B_S and fixed shear multipliers arbitrarily in [1,infinity], including exact hard shear. Require fixed local geometry and lifts and the constant-principal/source conditions in G534 with UNIFORM bounded lower-order sources. For the scalar uncoupled isotropic physical pair with lower-order reference as in G522, this source boundedness follows from the forcing inequality G522a by representing b via the product square-root factorization of G525: R0 is a finite sum of L² moments and G is bounded transverse-gradient work, so the forcing on transverse tests has bounded L² and divergence-L² data; finite shear residual is bounded by J_t^*(b-h) and hard shear by the same lineality multiplier. In more general mixed systems verify the source hypotheses separately. All hard pressure cutoff coefficients are uniformly bounded because of the shear-corrected tests. Use the compensated representation either from G522/G420 or the tail condition in G475; the converse lower test requires that representation also when the tail bound has not yet been established.

Let T_n(L) be G520's supremum over this family of the normal-only driven gaps. For any 0<alpha<1,
$$
\boxed{
T_n(L)=O(L^{-\alpha})
\ \Longleftrightarrow\
\sup_{b,k_t,i}\int_{R<|x-p_i|<R_0}d|\mu_i(b,k_t)|
=O(R^{-(1-\alpha)}).}\tag{G535a}
$$
Necessity follows from G533b and positivity against interior cone vectors. Sufficiency follows from G534c with sigma=1-alpha. This is a two-sided equivalence of UNIFORM upper orders, not an assertion of equality of asymptotic coefficients. If at least one fixed hard projection has a lower tail of order R^{-(1-alpha)} at all small scales, G533a makes T_n(L)=Theta(L^-alpha). Conversely a lower bound on T_n alone does not assert that one fixed field realizes that tail. For the inverse endpoint alpha=1, G533b implies uniform bounded total punctured mass on the inner disks by monotone convergence. Conversely uniform finite mass and bounded cutoff residuals give uniformly bounded normal minimum-norm multipliers by G529 (orthant case; for a general cone choose an interior dual vector sufficiently large to dominate each effective point coefficient, then solve N_i^T f_i for it). Completing the spring squares gives T_n(L)=O(1/L). If one projection has infinite pressure, G517/G529 imply L T_n(L)->infinity. In the orthant case the exact inverse coefficient of T_n is the supremum over b,k_t of the sum in G529c, by monotonicity of L Delta_J and G517. This is finite iff the uniform total mass is finite, not merely iff every member individually has finite mass without uniformity.

With the full compatible shear lift (and product-range property if independently hardening shear subgroups), G520d yields T_n<=T<=T_n+M_S²||J_t||²/L, where M_S=sqrt(||R+SG||). Thus the same upper-order equivalence holds for the total driven cap T for 0<alpha<=1. By G519d, for 0<alpha<1 it is also equivalent to E_*(F)=O(F^{-2alpha/(1-alpha)}). In terms of the physical pressure exponent sigma=1-alpha, the latter exponent is 2(1-sigma)/sigma. This closes an order-level equivalence between local pressure tails, the full-domain driven support and the finite-force dual approximation, without requiring homogeneous contact tips. It does not evaluate sigma or prove a sharp asymptotic for the reference. The exact inverse endpoint coefficient of the TOTAL cap still uses all mixed contexts in G519b, not just normal pressure.

## 257. Direct physical load bound via actual critical-forcing pressure tails (G536; stage 931)

Use the general G528 critical-forcing construction with actual G-normalized u_k, b_k and h_k its SIMULTANEOUS hard projection. Assume the physical compatible disks/lifts of G533-G534 and a normal-invisible contact-lineality shear right inverse J_t, including actual supports. Let T=h_k-b_k. For any feasible w (including any already-hard groups), reduce its shear to zero by w'=w-J_t C_t w. Then w' is in H with unchanged normal gaps and T(w-h_k)=T(w'-h_k)-f_t^T C_t w, where f_t=J_t^*(b_k-h_k) is bounded by M_d||J_t|| using the hard projection residual norm (M_d=sqrt(||D_d||)). In G534a the gap increments are unchanged by the shear correction, so the local affine Poincare estimate uses H0=||w-h_k|| itself, not the energy of w'. The outer hard remainder is shear-free. Therefore
$$
-T(w-h_k)\le C W_k(R)(r+R||w-h_k||+M_k(R))+f_t^T C_t w.
$$
Expand the exact driven objective around h_k, complete the squares in reference norm, normal and shear work (omit terms for hard groups), and use G528a:
$$
\boxed{
d-\lambda(k_n,k_t)\le
\frac{j_k}{G[h_k]}
\left(C_1[(k_n^{-1}+R^2)W_k(R)^2+M_k(R)W_k(R)]
+\frac{||f_t||^2}{k_t}\right).}\tag{G536a}
$$
Here j_k=||h_k||² and the prefactor is uniformly bounded near the all-hard corner by the critical compactness in G528. This estimate needs only the actual-critical-forcing simultaneous hard projections (not all b in B_d, and not local replacements). If normal is already hard, the normal term can be omitted: use the exact normal-hard shear shorting G520b. Uniform physical source bounds and a common pressure tail O(R^-sigma), 0<sigma<1, on these projections give, by G479/G534,
$$
\boxed{d-\lambda(k_n,k_t)=O(k_n^{-(1-\sigma)}+k_t^{-1}).}\tag{G536b}
$$
There is no requirement of pressure finiteness, unique eigenmode, global secant positivity, homogeneous tangent, or fixed ratio of normal/shear stiffness. It is conditional on the actual projection tail and compatible source/lift hypotheses. If at least one global hard G-normalized critical field has a lower tail c R^-sigma at every small radius, G481 supplies a matching lower normal order for all shear stiffnesses. If at least one hard critical field has nonzero J_t^*Q_d z, the fixed shear-lineality trial in G411/G478 gives a positive inverse shear lower order for all normal stiffnesses. The two fields need not be identical for ORDER bounds, since max>=half the sum. Consequently under these two nonzero lower mechanisms and the projection upper hypothesis
$$
\boxed{d-\lambda(k_n,k_t)=\Theta(k_n^{-(1-\sigma)}+k_t^{-1}).}\tag{G536c}
$$
This differs from G482 in the upper pressure family: simultaneous global driven projections at actual critical forcing, not local affine hard replacements. No equivalence of these hypotheses is claimed. No additive sharp coefficient or mode-selection rule follows from these order bounds.

Conversely if d-lambda(k_n,infinity)=O(k_n^-alpha) for 0<alpha<=1, the pressure tails at ALL simultaneous hard reference-unit critical fields obey the uniform O(1+R^{alpha-1}) bound. To see this use the driven lower test G533a with b=D_d v, J_inf=1, fixed hard shear; its J_k is >=1. By G528c, J_k-1<=(d-lambda) G[w]/J_k, and the driven norm of w is uniformly bounded by M_d, so G[w] uniformly bounded. G533b applies uniformly because the compact hard critical set has bounded reference norm and cutoff residuals. At alpha=1 every hard critical pressure is finite. This converse is a necessary condition on hard CRITICAL fields, not automatically sufficient for the upper bound on actual projections in G536b. The inverse and divergent regimes remain distinct; the G430 local singular example does not show that the global reference realizes either regime.

## 258. Scope after G536 (stage 931)

G533 supplies an explicit scale-resolved driven lower pressure test and its converse tail estimate. G534 provides a global hard-projection upper modulus and field/observation error without local replacement or secant-gap hypotheses. G535 establishes necessary and sufficient uniform driven power bounds in the compatible constant-principal/source class, including the finite-mass inverse endpoint and the dual-radius exponent, with exact shear separation. G536 gives the analogous conditional actual-load upper and matching order using only actual critical-forcing simultaneous projections, plus uniform necessary tail bounds on every hard critical field. No actual physical exponent or sharp divergent coefficient, global tip existence/classification beyond G434, reference numerical constants, individual finite pressure, moving-layout uniformity, inclined/folded local compatibility or design-dependent prestress is settled. Fixed free-edge interior-pin geometry and simple averaged shear unchanged. Small symbolic checks executed, not a continuum solve, full regression, FE, experiment or independent proof audit. Journal manuscript unchanged.


## 259. Truncated-pressure polar certificates with a norm-controlled defect (G537; stage 932)

Retain the general G517 driven setting, with E0 positive, A0>=I on a working subspace X, H'=H intersect X, fixed prescribed G and finite bounded normal and averaged linear shear ports. For the physical statements use G529/G533's independent compatible H² orthant gaps g_i at fixed distinct interior sites, all pinned in the hard-normal problem, C_(n,i)=N_i g_i(p_i), injective N_i, true compatible compact cutoff lifts L_i preserving all other hard and fixed soft observations, including fixed finite or hard shear. Both longitudinal edges of the reference remain free. Let h be the exact hard-normal driven maximizer at b, T=A0 h-b; T(h)=0 and T(w)>=0 on the hard cone. Assume the G421/G475 compensated local pressure identity and complementarity, allowing infinite punctured mass. No constant-principal symbol or pressure-to-gap growth estimate is needed in G537–G539.

Choose fixed cutoffs chi_i in [0,1], equal to one in B_R0 at their sites, with disjoint compatible supports. Write t_i for the vector of T_i(chi_i times coordinate vectors). For 0<R<R0 set (with outer region including the radius R)
$$
F_i(R)=\int_{|x-p_i|\ge R}\chi_i(x)\,d\mu_i(x)-t_i,\qquad
e_R(w)=\sum_i\int_{0<|x-p_i|<R}[g_i(w)(x)-g_i(w)(p_i)]^T\,d\mu_i(x).
$$
The finite vector F_i(R) does not assert an attained hard force. The compensated functional e_R is bounded on V and e_R(h)=0 by complementarity and zero hard pin values. For w in H', subtract the lifted gaps chi_i g_i(w). The remainder is actually hard feasible, so T(w)>=sum T_i(chi_i g_i(w)). Splitting the compensated integral at R gives
$$
T(w)\ge e_R(w)-\sum_i F_i(R)^T g_i(w)(p_i),
$$
because the remaining outer pressure work is nonnegative. Hence for ANY finite forces f_i satisfying N_i^T f_i>=F_i(R),
$$
\boxed{p_R=-(T-e_R+\sum_i C_{n,i}^* f_i)\in (H')^\circ,\qquad
\langle p_R,h\rangle=0.}\tag{G537a}
$$
Here e_R and T denote Riesz functionals when used as vectors, and the polar is in X. This constructs a true global polar even for infinite pressure, without representing any other contact residual as a global measure. The minimum-norm f_i is N_i q_i, where q_i>=0 maximizes 2F_i(R)^T q-q^T W_i q, W_i=N_i^T N_i, by G529c; the finite active-set inverses of G495 apply for signed F_i(R) as well.

For any soft trial w, r=C_n w, expand its exact objective relative to h and use G537a. Completing squares in A0 and the port space gives
$$
\boxed{\begin{aligned}
J(w;k)-J_\infty(b)&\le
k^{-1}\|f\|^2+\|e_R\|_{A_0^{-1}}^2\\
&\quad-k\|C_nw-f/k\|^2
-\|w-h+A_0^{-1}e_R\|_{A_0}^2 .
\end{aligned}}\tag{G537b}
$$
All inverse pairings are in X, with ||e_R||_(A0^-1)<=||e_R||_(E0 dual). The identity retains the polar slack as a nonpositive term, so it is valid even if f is not optimal. In particular the dual force-radius defect of G518 at radius ||f|| is at most ||e_R||_(A0^-1)^2, by using the same inequality with the penalty absent and shifted forcing b-C_n^*f. This controls the dual approximation directly, not by inferring a pressure exponent from a fitted field.

In two dimensions the logarithmic point continuity estimate of G408, applied on the fixed interior disks with bounded gap restriction, gives the explicit bound
$$
\boxed{\|e_R\|_{E0^*}\le
C\sum_i\int_{0<s<R}s\sqrt{1+\log(R_0/s)}\,d|\mu_i|,\quad s=|x-p_i|.}\tag{G537c}
$$
Use a smaller fixed R0 if needed and absorb fixed length scales in C. The weighted moments used in G421 ensure finiteness and convergence to zero. There is no use of a point slope or an H¹ point displacement. The logarithm is important: replacing the point continuity estimate by a uniform Lipschitz bound for all H² tests would not be justified.

For simultaneous hard normal and shear, use A0=I and the G529 shear lineality lift J_t preserving the local pointed gaps, hence e_R(J_t q)=0. On the full H the same polar formula includes +C_t^* f_t inside the negative sign, with f_t=J_t^*(b-h); this follows by reducing w to w-J_t C_t w and applying the hard-shear polar test there. For arbitrary positive k_n,k_t (or already hard groups, tau=0), the upper support deficit is therefore
$$
\boxed{J_{k_n,k_t}(b)-J_{\infty,\infty}(b)
\le \tau_n\sum_i\|f_i(R)\|^2+\tau_t\|f_t\|^2+\|e_R\|^2,\qquad \tau_j=1/k_j.}\tag{G537d}
$$
If normal already hard, the normal terms and e_R can be omitted using G520. When both groups finite, the square remainders for both forces and the full field are retained exactly as in G537b. This is a direct general non-power upper certificate derived from the hard pressure, independent of G534's hard-gap growth term. Constants concern fixed layout and compatible lifts, not shrinking clearance.

## 260. Finite matrix lower certificate on the same pressure truncation (G538; stage 933)

Use G537's actual hard driven projection. For each site choose the compact nonnegative bump psi_i=(1-|x-p_i|²/R_i²)_+² with 0<R_i<R0. Let L_R q be the sum of the compatible zero-shear lifts of psi_i q_i, q_i>=0 componentwise; disjoint supports and compatibility give an admissible one-sided increment. Its normal observation is Nq with N block diagonal in N_i. The Gram matrix H_R=L_R^* A0 L_R is positive semidefinite and ||H_R||<=C/(min R_i)² by rescaling the H² bump and bounded lifts; the true Gram includes all global correction work. G421 compensation gives -T(L_R q)>=sum F_i(R_i)^T q_i because chi_i-psi_i>=0 and the additional inner contribution is nonnegative. Hence
$$
\boxed{J_k-J_\infty\ge
\max_{q\ge0}\left(2 F_R^T q-q^T(H_R+k W)q\right),\quad W=N^TN>0.}\tag{G538a}
$$
Every q is an actual feasible displacement increment; the quadratic is not a relaxed contact model. Its finite maximizer is unique and obtained by the same active-set inverses as G529c, now with H_R+kW. For simultaneous soft normal and shear use A0=I, add the increment J_t p for unrestricted p in the shear range Z_t, and define H_(R,t) as the Gram of (L_R,J_t) in E0. The lower certificate becomes
$$
\boxed{\max_{q\ge0,\ p\in Z_t}
\{2F_R^Tq+2f_t^Tp-(q,p)^T[H_{R,t}+\operatorname{diag}(k_n W,k_t I)](q,p)\}.}\tag{G538b}
$$
For an already-hard group set its increment to zero. For finite positive multipliers the block matrix is positive definite; eliminate p by the ordinary Schur complement and enumerate the active q coordinates. All cross work is retained. G537d and G538b are explicit upper/lower certificates using the SAME hard projection, pressure tails and finite normal/shear matrices; their values need not coincide. They are not a closed elementary evaluation of h or of its pressure. The different directions of the inequalities require both actual feasible compact gap lifts and the positive polar test.

## 261. Sharp logarithmic pressure law and reaction selection (G539; stage 934)

Consider first a fixed normal-hard driven projection h with fixed background shear (including hard), as in G537. Assume for some p>0 that the vector weighted punctured masses have actual limits
$$
\frac{\int_{|x-p_i|\ge R}\chi_i\,d\mu_i}{(\log(1/R))^p}\longrightarrow c_i\ge0,\qquad R\downarrow0 .
\tag{G539a}
$$
All logarithms use fixed dimensionless scales. This is a conditional pressure asymptotic, not an asserted occurrence for plates. In particular these limits bound the tails by O((log(1/R))^p) at every site, including c_i=0. Put ell_k=(log k/2)^p, W_i=N_i^TN_i, q_i^*=argmax_(q>=0)(2c_i^T q-q^TW_iq), f_i^*=N_i q_i^*, L(c)=sum||f_i^*||². The optimum depends continuously on c: add the two strongly monotone quadratic variational inequalities to obtain ||q(c)-q(c')||<=||c-c'||/lambda_min(W_i). Positive scaling multiplies q and f by that scale.

The exact coefficient is
$$
\boxed{J_k-J_\infty=\frac{\ell_k^2}{k} L(c)+o(\ell_k^2/k).}\tag{G539b}
$$
Proof: take R_-=k^-1/2 (log k)^-2 in G537 and R_+=k^-1/2 log k in G538 (for sufficiently large k both radii are inside the fixed disks). Both log(1/R_±)/(log k/2)->1, hence F_i(R_±)/ell_k->c_i. In G537 the minimum-norm finite force obeys f_i(R_-)/ell_k->f_i^*. The dyadic shells 2^-j R<s<=2^(-j+1)R in G537c give
$$
\|e_R\|\le C R(1+\log(1/R))^{p+1/2},
$$
by summing a geometrically decaying factor times (1+j)^(p+1/2). The bound follows from outer tail bounds at the inner shell radii, not from a finite total pressure assumption. Consequently ||e_(R_-)||²=o(ell_k²/k). G537b gives the upper coefficient. In G538a test q_i=ell_k q_i^*/k at radius R_+. Its normal gain is (ell_k²/k)[2c_i^Tq_i^*-||N_iq_i^*||²+o(1)], while its Gram work is O(ell_k²/(k(log k)²))=o(ell_k²/k). This proves the lower coefficient. The choice of two logarithmically separated radii avoids the uncontrolled affine logarithm in a single-scale H² bound. The formula holds also for L(c)=0 as a little-o result, not a positive equivalent.

Retaining G537b's squares and using the matching lower coefficient now yields
$$
\boxed{\frac{k C_n w_k}{\ell_k}\to (f_i^*)_i,\qquad
\|w_k-h\|_{A_0}=o(\ell_k/\sqrt{k}).}\tag{G539c}
$$
Indeed the upper certificate minus the exact gain is o(ell_k²/k), and ||A0^-1 e_(R_-)||_A0=o(ell_k/sqrt(k)). This is vector reaction selection, not just the norm obtained by differentiating the value. For scalar gaps of weight a_i, the physical unweighted virtual spring force divided by ell_k tends to c_i (since c_i>=0), and L(c)=sum c_i²/a_i. In particular a pressure growing like log(1/R) produces a (log k)^2/k deficit with coefficient sum c_i²/(4a_i), not an O(1/k) law. If any c_i is nonzero the coefficient is positive by injectivity and the positive orthant; the force grows logarithmically instead of as a positive power. These results apply to a fixed hard projection and to families with uniform tail bounds and uniform convergence in G539a at the two chosen radii.

More generally the proof works for a positive divergent common modulus ell(R) if ell(R_±)/ell(k^-1/2)->1, F_i(R_±)/ell(R_±)->c_i and the integral in G537c at R_- is o(ell(k^-1/2)/sqrt(k)); the lower radius must also satisfy kR_+²->infinity. We do not assert these conditions for arbitrary slowly varying functions. For genuinely power-divergent masses the separated radii change the leading coefficient; G539 cannot be used to claim a sharp power contact-cell constant.

For fixed simultaneous hard h with a normal-invisible shear lineality lift, G537d and G538b give the exact joint driven law, with arbitrary relative hardening:
$$
\boxed{J_{k_n,k_t}-J_{\infty,\infty}
=\tau_n\ell_{k_n}^2 L(c)+\tau_t\|J_t^*(b-h)\|^2+
o(\tau_n\ell_{k_n}^2+\tau_t).}\tag{G539d}
$$
To prove the lower bound combine the above normal trial with p=tau_t f_t. The normal increment has reference norm O(ell_k/(sqrt(k) log k)); the shear increment has norm O(tau_t). Their combined quadratic work is o(tau_n ell_k²+tau_t), by the squared triangle inequality. The normal lift is shear-free and the shear lift normal-invisible, so the spring works are exact and separate. If a group is exactly hard omit its increment and coefficient (define tau_n ell²=0 at infinity). The upper bound has precisely the same two coefficients. This does not assert that maximization over different hard critical fields distributes over the two terms.

## 262. Sharp conditional physical logarithmic branch without global uniform driven profiles (G540; stage 935)

Retain G528's general critical-forcing identities, joint cone coercivity and finite positive hard ceiling d, and G537's compatible physical cutoff and shear lineality lifts. Prescribed G, fixed layout and the complete reference energy space remain. Let Z be the strongly compact set of G-normalized simultaneous hard critical fields z (B[z]=d, G[z]=1). Define c_i(z) by G539a for the residual Q_d z, Q_d=B-dG, at the local compatible shear-corrected gap tests. Assume these limits exist with a common p>0, and c_i(z) are continuous on Z (zero components permitted). Let L_n(z)=sum||N_i q_i^*(c_i(z))||² and L_t(z)=||J_t^*Q_d z||².

For the physical upper bound impose only the following actual-projection hypothesis, not a profile on all virtual forcings: for every actual critical sequence u_k->z strongly as all groups harden, the simultaneous hard driven projections h_k at the G528 forcing b_k have compensated pressures uniformly bounded by C(1+log(1/R))^p at all small radii, with uniformly bounded cutoff residuals, and their truncated F_i(R_-(k_n))/ell_(k_n)->c_i(z)/||z|| when k_n finite. The factor ||z|| is the E0 reference norm of the G-normalized z, since b_k->D_d z/||z|| and h_k->z/||z||. The constants may be obtained separately along each convergent sequence; no global constant is required for the subsequence proof. When normal is already hard only the shear bound is required. These are scale-resolved convergence assumptions on actual projection pressures; strong convergence in energy alone is NOT claimed to give them.

Put s_n=k_n^-1 (log k_n/2)^(2p) for finite k_n tending to infinity and s_n=0 for hard normal; s_t=1/k_t. The exact conditional global law is
$$
\boxed{d-\lambda(k_n,k_t)=\max_{z\in Z}[s_n L_n(z)+s_t L_t(z)]+o(s_n+s_t).}\tag{G540a}
$$
For the upper bound, along any actual critical convergent subsequence apply G537d at R_-(k_n) with the projection pressure assumption, then G528a. Its prefactor j_k/G[h_k]->||z||²; shear force J_t^*(b_k-h_k)->-J_t^*Q_d z/||z||. The resulting upper bound is s_n L_n(z)+s_t L_t(z)+o(s_n+s_t). For the lower bound fix any z in Z, v=z/||z|| and b_*=D_d v. Its hard driven residual is Q_d z/||z|| and the coefficients scale by 1/||z||². Apply G539d at this fixed b_* and G528c, whose geometric factor tends to ||z||². Along any subsequence with s_n/(s_n+s_t)->theta, maximize the lower coefficient over compact Z; the actual critical upper bound proves equality with that maximum, and compactness/contradiction proves the full arbitrary-relative-speed assertion. If both groups already hard the deficit is zero. Every actual strong critical cluster along such a ratio subsequence must maximize theta L_n+(1-theta)L_t; no claim that all tied maximizers are attained.

For one scalar gap per site and c_i(z)>=0 the normal coefficient is sum c_i(z)²/a_i. If both mechanisms have positive maxima, their competition is on the scale k_t asymptotic in order to k_n/(log k_n/2)^(2p), with actual coefficients and mode competition governing the constant. In contrast to the finite-pressure inverse and power-divergent branches, this conditional law supplies a precise non-power coefficient and retains exact simple linear shear. No proof of logarithmic pressure occurrence or of the actual-projection scale hypothesis in the free-edge reference is given. It is not a classification of every possible singularity.

## 263. Scope after G540 (stage 935)

G537 constructs global true truncated-pressure polar certificates even for infinite punctured mass, controls the dual residual directly in H² dual, and retains exact normal and shear force squares. G538 gives a compatible finite quadratic lower certificate from the same pressure data. G539 proves sharp logarithmic driven asymptotics and vector reaction selection, including joint independent linear shear. G540 transfers the logarithmic coefficient to actual physical load and competing modes under stated scale-resolved projection pressure hypotheses, without a uniform profile on the full forcing ellipsoid. The actual reference pressure regime, power-divergent sharp cell coefficient, pressure profile convergence, local homogeneous blow-up existence, moving layout/count and general folded/inclined compatibility remain open; no claim that logarithmic divergence occurs in this reference. Fixed prescribed stress, free longitudinal edges and strictly interior pins retained. Small exact algebra checks executed; no independent continuum audit, FE, experiment, full regression or journal manuscript change.


## 264. Exact radial obstacle-cell optimum and strict nonradial improvement (G541; stage 936)

Use the normalization of G430–G431, with unit relative bending and unit point penalty. The full obstacle is g_*(r,theta)=4 r^(3/2) sin³(theta/2), T_*(V)=6 int_0^infty (V(s,0)-V(0)) s^-3/2 ds. Compact H² increments are understood as zero extensions of H²_0 on sufficiently large disks. The radial subclass V(r) is feasible exactly when V>=0 (the obstacle vanishes on the positive ray). This restriction is used ONLY to derive a rigorous lower certificate, not to model the actual full contact.

For radial functions write x=r/L and
$$
F(x)=\frac1{16}-x^{3/2}+\frac{15}{16}x²-\frac38 x²\log x,\quad
A=\frac{16}{3\pi},\quad L=\sqrt{48\pi}.
$$
Set V_rad(r)=A L^(3/2) F(r/L) for r<=L and zero outside. F(0)=1/16 by continuity. Direct differentiation gives F(1)=F'(1)=Delta_rad F(1)=0, with Delta_rad=d²/dx²+x^-1 d/dx. Also
$$
F'(x)=\frac32\sqrt x[-1+\sqrt x(1-\tfrac12\log x)]\le0 \quad(0<x\le1)
$$
since t(1-log t)<=1 for 0<t<=1. Thus V_rad>=0, its Hessian singularities r^-1/2 and log r are square integrable, and its zero extension is H². In the open positive disk away from zero its radial biharmonic is -3/pi r^-5/2, exactly the negative radialized punctured residual of T_* (area factor 2pi r). At the free circle Delta V_rad is continuous and its inside outward derivative is -(3A/8)L^-3/2, so the distributional jump gives a positive circle measure. At the origin the term C r² log r, C=-3A/(8 sqrt L), gives the atom 8pi C; the r^(3/2) term cancels the COMPENSATED radialized T_* including at the origin. To check the latter assertion directly, integrate twice on r>epsilon for A r^(3/2): its Laplacian is (9A/4)r^-1/2, and the inner boundary term tends to -(9pi A/4)epsilon^-1/2 phi(0) with error O(sqrt epsilon) for a smooth radial test phi. This cancels the divergent integral of (9pi A/8) s^-3/2 phi(0) exactly; 9pi A/8=6. Localizing this identity near zero proves there is no extra atom from truncation at L. The pin value q=A L^(3/2)/16 satisfies q+8pi C=0. Therefore the radial residual
$$
T_*+\Delta² V_{\rm rad}+q\delta_0
$$
on radial tests is a positive measure supported on the contact set of V_rad, consisting of the positive circle term and the exterior radialized positive T_* density. It has zero work on V_rad. The variational inequality for minimizing 2T_*+||Delta V||²+V(0)² over nonnegative radial H² increments follows, and strict convexity on compactly supported increments proves its unique radial minimizer. No choice of free circle was assumed necessary for all radial optimizers; the constructed field satisfies sufficient global optimality conditions.

By direct integration or the dilation stationarity in G542 below, the radial value is exactly
$$
\boxed{\mathcal C_{\rm rad}=2q²=\frac{128}{\sqrt{3\pi}}=41.6940810157\ldots.}\tag{G541a}
$$
This improves the G431c lower constant (1024/49)sqrt(3/pi). In fact C_infty>C_rad strictly: choose a nonnegative smooth nonzero test supported in an open ball strictly inside 0<r<L away from the positive ray and origin. There V_rad>0, hence either small sign of the test is feasible for the full obstacle. Its T_* and point work are zero while its bending pairing with V_rad is the integral of -3/pi r^-5/2 times the test, strictly negative. Adding a sufficiently small positive multiple strictly improves the full objective. Thus radial symmetry cannot give the full constant. The G431 upper bound remains valid; no elementary evaluation of the unrestricted cell is claimed.

## 265. Whole-plane finite-Hessian completion, attainment and dilation identity (G542; stage 937)

For c>=0 let h_c=c g_* and define the enlarged feasible cell class by V in H²_loc(R²), D²V in L²(R²), h_c+V>=0 everywhere, and, if c>0, int_1^infty V(s,0)s^-3/2 ds finite. On the positive ray V>=0. Define T_c(V)=6c int_0^infty (V(s,0)-V(0))s^-3/2 ds for c>0, and zero for c=0. The near part is finite by local H² embedding with any exponent gamma in (1/2,1). Infinite positive far work can equivalently be allowed with objective -infinity. We prove this completion has exactly the compact-support cell value c² C_infty (zero if c=0).

Here are details of the critical affine cutoff at infinity. On overlapping dyadic annuli of radii 2^j, j>=1, take gradient means a_j and value means m_j on each annulus, and e_j the Hessian L² norm on the union with its two neighboring annuli. Scaled Poincare first on the gradient and then on the field yields
$$
|a_{j+1}-a_j|\le C e_j,\qquad
|m_{j+1}-m_j|\le C 2^j (|a_j|+e_j),
$$
and the corresponding within-annulus L² estimates. These follow by applying Poincare on the connected larger annulus, comparing both means to its mean (and for the value difference subtracting its affine approximation). Since sum e_j²<infinity by bounded overlap, summing the first inequality and splitting the sum at any fixed index gives |a_j|=o(sqrt j): the finite prefix divided by sqrt j vanishes and the tail is bounded by its arbitrarily small l² norm times sqrt j. Summing the second inequality and dividing by 2^j yields |m_j|/2^j=o(sqrt j) by geometric convolution. Scaled Poincare then gives on each annulus A_j
$$
\int_{A_j}(|\nabla V|²/r²+|V|²/r^4)=o(j).
$$
This estimate includes actual affine parts; no unproved vanishing gradient at infinity is used. Take smooth radial cutoffs chi_N=1 on r<=2^N, zero on r>=2^(2N), 0<=chi_N<=1, transitioning as a smooth function of log_2 r/N; their first and second derivatives are bounded by C/(Nr) and C/(Nr²). The product rule, the preceding annular estimate, and summing j=N,...,2N show
$$
\boxed{\|D²(\chi_N V)-D²V\|_2\longrightarrow0.}\tag{G542a}
$$
Indeed the Hessian tail tends to zero and the squared derivative errors are bounded by C/N² times sum o(j)=o(1). The pin value is unchanged. Contact is preserved because h_c+chi_N V=(1-chi_N)h_c+chi_N(h_c+V). The weighted ray work converges by dominated convergence on the far ray, with the near term unchanged. Thus compact feasible cutoffs approximate every finite-value extended field in all three objective terms. Moreover the isotropic integrated bending norm equals ||Delta V||²=||D²V||² on this completion, by G542a and the compact-support Fourier identity. Scaling amplitude by c>0 gives the exact value c² C_infty. For c=0 the objective is nonpositive with zero attained at V=0.

The extended unit cell supremum is attained. For compact maximizing sequences with nonnegative objective, G431's bound -T_*(V)<=24 sqrt(c_0 q H), q=V(0)>=0, H=||Delta V||, bounds q and H by Young's inequality; it extends to the completion by G542a. On each fixed disk the affine Poincare estimate and point continuity bound the affine-intercept error and the remainder in H² and uniformly in position. The remaining slope is bounded by testing h_1+V>=0 at two opposite points in each coordinate direction of the disk, using bounded q and h_1 there. Thus the sequence is bounded in H² on every disk. Diagonal weak compactness and local uniform convergence yield a feasible V with finite global Hessian by weak lower semicontinuity. The near part of T_* converges uniformly in the sequence on shrinking intervals by the local H² C^gamma bound for gamma>1/2; on each fixed punctured interval it converges by uniform convergence. On the far ray the integrand V(s,0) is nonnegative, while the subtracted q has integrable tail O(q/sqrt L). Fatou therefore gives lower semicontinuity of T_*, allowing +infinity; the nonnegative bounded-below objective excludes infinite positive work of the limit. The limsup of the objective is at most its value. Hence the maximum in the completion equals C_infty. Strict concavity of the objective in (D²V,V(0)) on a convex feasible class implies all maximizers have the same Hessian and pin value, but does not identify all possible affine parts.

For any extended maximizing unit-cell field, dilation V_l(x)=l^(3/2)V(x/l) stays feasible by the homogeneity of h_1. Its objective is l[-2T_*(V)-||Delta V||²]-l³ q². Since l=1 maximizes it over l>0,
$$
\boxed{-2T_*(V)-||\Delta V||²=3q²,\qquad
\mathcal C_\infty=2q².}\tag{G542b}
$$
This holds also for the radial optimum by radial dilation. Equivalently the sharp finite value A_*=sup_{V feasible,V(0)=1}[-2T_*(V)-||Delta V||²] satisfies C_infty=2(A_*/3)^(3/2): scaling q by l=q^(2/3) makes the fixed-pin supremum q^(2/3) A_*, and optimizing over q>=0 proves the formula (q=0 yields no gain by contact stationarity). These are exact identities, not an elementary evaluation of A_* or C_infty.

## 266. Matching sharp driven power-cell upper bound by finite-Hessian recovery (G543; stage 938)

Use G528's fixed-layout prescribed-prestress driven model with one common normal stiffness k, hard shear first, E0=B+R0 coercive and R0>=0 lower order. Work on H intersect ker C_t. Assume finitely many fixed disjoint interior disks with one scalar compatible gap at each, C_(n,i)=sqrt(a_i) g_i(p_i), a_i>0. In each disk two locally parallel uncoupled isotropic KL sheets with positive constant rigidities D_1,D_2, relative rigidity D_i=(D_1^-1+D_2^-1)^-1, equal Poisson ratio within the pair, positive membrane work and fixed compatible weighted transverse gap lift (weights D_i/D_1 and -D_i/D_2). Equal Poisson ratio ensures the exact pointwise positive mean/gap bending split; more general principal systems need a separate energy liminf proof. Outside the disks arbitrary compatible global geometry is allowed, with nonnegative elastic and reference work. Local increments are allowed with compact support and bounded pure membrane shear correction, normal-invisible and preserving every contact inequality. Shear observations are the fixed two-component L² footprint averages. They vanish on the corrected increments; correction norm is bounded by the gap gradient/L² norms. Reference moments and G are lower order as in G522, with local residual equation D_i Delta²g=mu+div b_i+f_i on punctured disks, bounded L² data, and compensated pressure G421. Both reference longitudinal edges remain free. These are local mechanical compatibility/source conditions, not a prescribed global contact shape.

Consider a sequence of hard driven solutions h_k at bounded forcings b_k (a fixed b is allowed); let w_k be the exact driven soft-normal, hard-shear optimizer at the SAME b_k. For R_i=sqrt(D_i/(a_i k)), assume on every fixed scaled disk
$$
R_i^{-3/2}g_i(h_k)(p_i+R_i\,\cdot)\rightharpoonup c_i g_*(\mathcal O_i\,\cdot)
\quad\text{in }H²_{\rm loc},\qquad c_i\ge0,
\tag{G543a}
$$
where O_i is a fixed rotation (zero amplitudes permitted). Require uniform hard pressure tails O(r^-1/2), uniformly bounded cutoff residual coefficients and the stated lower-order source bounds at all small radii for this sequence. These assumptions are on ACTUAL hard projections, not assumed shapes of soft fields. For fixed h, a full all-scale weak H² blow-up of degree 3/2 with bounded lower-order data implies the upper tail by the annular test of G475 (use the weighted gap residual and its local Hessian growth); for varying h_k at the selected scales alone that implication is not asserted. The uniform tail gives uniform hard gap growth O(r^3/2) by G479. In particular G534c gives
$$
||w_k-h_k||_{E0}=O(k^{-1/4}),\qquad
||C_n w_k||=O(k^{-3/4}).
$$
Put V_(i,k)(y)=R_i^-3/2 g_i(w_k-h_k)(p_i+R_i y). Its Hessian L² norm on the expanding disk is bounded by the reference error estimate, and its pin value q_(i,k) is bounded and nonnegative. On every fixed scaled disk, affine Poincare and positivity of the actual soft gaps at opposite points bound the affine slope of V_(i,k), as in G542 using bounded hard scaled gap. Hence extract a diagonal subsequence V_(i,k) weakly H²_loc and locally uniformly converging to V_i with finite global Hessian, c_i g_*(O_i y)+V_i>=0 and q_i=V_i(0)>=0. This is compactness of actual soft differences, not a soft homogeneous ansatz.

For precision define the positive rescaled pressure measure nu_(i,k) by nu_(i,k)(E)=R_i^(1/2) mu_(i,k)(p_i+R_i E)/D_i on each scaled disk. The punctured local equation, G543a and bounded lower sources imply vague convergence off zero to 6c_i s^-3/2 ds on the rotated positive ray (zero for c_i=0). Indeed test a fixed compact punctured smooth function in the rescaled equation; the divergence-L² work is multiplied by R_i^1/2 and the L² work by R_i^3/2, both vanishing. Weak H² convergence gives the limit Laplacian pairing of G430. Positivity and a cutoff equal to one on each compact annulus give bounded annular masses and extend distribution convergence to vague convergence. Uniform tail at physical radius r gives nu_(i,k) outer mass <=C L^-1/2 beyond scaled radius L inside the fixed cutoffs, and inner weighted moment <=C epsilon^(gamma-1/2) on scaled radius epsilon by dyadic summation for gamma>1/2.

The exact driven gain is -2T_k(w_k-h_k)-E0[w_k-h_k]-k||C_n w_k||², with T_k=h_k-b_k on the shear-hard space. Cut off the SOFT gaps as in G534: the remainder is genuinely hard feasible, so T_k(w_k-h_k)>=sum_i T_(i,k)(chi_i g_i(w_k)). In the compensated formula remove the hard gap contribution by pressure complementarity, using g_i(h_k)(p_i)=0. Divide the i-th term by D_i R_i. Its fixed cutoff point coefficient is O(R_i^1/2) because q_(i,k) is bounded. On any fixed scaled annulus the integral converges to int (V_i-q_i) dnu_i by local uniform convergence and vague measure convergence (choose radii with zero limit boundary mass). The part near zero has absolute value <=C epsilon^(gamma-1/2) by the uniform local C^gamma bounds. For the far part use positivity of the ACTUAL soft gap on pressure support (there the hard gap is zero), so its contribution is bounded below by -C q_(i,k) L^-1/2. First pass to the subsequence limit on annuli, then let epsilon down to zero and L up to infinity. This gives
$$
\liminf\frac{T_{i,k}(\chi_i g_i(w_k))}{D_i R_i}\ge T_{c_i}(V_i)
$$
with rotated ray, interpreted as zero for c_i=0 and possibly +infinity otherwise. Bounded gains and the other terms' lower bounds exclude +infinity at any site; thus the V_i are finite-value completed cells of G542.

For the elastic term use the pointwise positive gap/mean bending decomposition on each fixed scaled disk (equal Poisson ratio), dropping mean, membrane, outside and nonnegative reference energies. Weak lower semicontinuity of the positive isotropic bending tensor gives at least D_i R_i times the corresponding limit integral on each scaled disk. Increase the scaled disk to the plane, using its finite Hessian and G542a to equate the integrated isotropic bending work to ||Delta V_i||². The spring term is exactly sum_i D_i R_i q_(i,k)². Thus, along the selected subsequence,
$$
\limsup \sqrt{k}(J_{k,\infty}(b_k)-J_{\infty,\infty}(b_k))
\le \sum_i D_i^{3/2}a_i^{-1/2}
[-2T_{c_i}(V_i)-||\Delta V_i||²-q_i²]
\le \mathcal C_\infty\sum_i c_i² D_i^{3/2}a_i^{-1/2}.
$$
The last inequality uses the proved completion equality G542, not an assumed compact recovery of an unknown infinite-domain minimizer. All extraction steps can be made on a limsup subsequence, giving the asserted upper bound.

For the matching lower bound take any compact feasible test V_i in each limit cell and add epsilon times a nonnegative compact cutoff equal to one on its support. By local uniform convergence in G543a this ensures actual contact after insertion at scale R_i; outside the support the addition is nonnegative. Use the weighted gap split and exact pure membrane shear correction. Its correction norm and the gradient norms are O(R_i^3/2) for fixed tests, so quadratic correction/reference work is o(R_i), and bounded lower-order residual work is o(R_i) (linear residual bounded by the lower-order norms). Constant-principal bending pairing converges by G543a; normal spring work is exact. Sum disjoint increments, take k to infinity first, epsilon to zero second, then the supremum over compact tests. This is the driven counterpart of G436 and gives the reverse bound with precisely the same coefficient. Therefore
$$
\boxed{J_{k,\infty}(b_k)-J_{\infty,\infty}(b_k)
=k^{-1/2}\mathcal C_\infty\sum_i c_i²D_i^{3/2}a_i^{-1/2}+o(k^{-1/2}).}\tag{G543b}
$$
All constants and limits are for fixed layout and the specified sequence. No convergence of the soft active sets, global modal simplicity, finite pressure, or global secant gap is assumed. At a zero-amplitude site the upper contribution is zero; other sites need not share amplitude or orientation. This establishes sharp transfer from a GIVEN actual hard blow-up and uniform tail, not existence/homogeneity of that blow-up. No unconditional reference exponent or numerical value of C_infty is claimed.

## 267. Joint sharp power law with independent shear and competing critical modes (G544; stage 939)

First note the abstract exact shear separation at a moving forcing b_k, independently of the local cell. Retain G520's bounded normal-invisible contact-lineality shear right inverse J_t on the actual shear range. At fixed normal k_n (even hard) let v_n be the driven optimizer with hard shear; by G520's exact elimination and square bounds,
$$
J_{k_n,k_t}(b_k)-J_{k_n,\infty}(b_k)
=k_t^{-1}||J_t^*(b_k-v_n)||²+O(k_t^{-2})
$$
uniformly for bounded b_k and all normal stiffnesses. Here J_t^* is the reference adjoint; normal work is invisible to the lift. As b_k->b_* and k_n->infinity, v_n->h_* (the simultaneous hard projection at b_*) strongly by G513/G525 and nonexpansiveness. Thus the shear term has sharp coefficient ||J_t^*(b_*-h_*)||² with o(1/k_t), regardless of whether shear hardens faster or slower than normal. This avoids rescaling soft transverse fields whose energy error is dominated by shear. Combining with G543b proves a joint driven expansion with error o(k_n^-1/2+k_t^-1) at the SAME moving forcing; hard groups are omitted.

Now use G528 critical-forcing sandwiches and the G543 mechanical class. Let Z be the strongly compact set of simultaneous hard G-normalized critical fields z. Require each z to have a full weak H²_loc scalar 3/2 blow-up at each interior site with amplitude c_i(z)>=0 (zero allowed), and uniform source/tail hypotheses for each fixed z. Suppose the coefficients c_i(z)² are continuous on Z. For every actual critical sequence u_k->z strongly, require its simultaneous hard driven projections h_k at the actual forcing b_k=D_s u_k/sqrt(s+R[u_k]) of G528 to obey G543a and the uniform tail/source hypotheses, with amplitudes c_i(z)/||z||_E0 at the normal spring scales R_i (rotations may differ from those of z; C_infty rotation-invariant). This scale-resolved assumption is additional and not deduced from strong global convergence. When normal already hard only the shear argument is needed.

Define the G-normalized physical coefficients
$$
L_n(z)=\mathcal C_\infty\sum_i c_i(z)^2 D_i^{3/2}a_i^{-1/2},\qquad
L_t(z)=||J_t^*Q_d z||²,\quad Q_d=B-dG .
$$
Along each actual critical subsequence G543b and the exact shear separation give the driven defect at b_k, divided by ||z||_E0² in these physical coefficients. The G528a geometric factor tends to ||z||_E0², giving the physical upper bound at that cluster. For any fixed z in Z use the same driven expansion at b_*=D_d z/||z|| and G528c, whose geometric factor tends to ||z||², to get the matching physical lower bound. Along any subsequence of relative scales k_n^-1/2/(k_n^-1/2+k_t^-1) tending to theta, maximize the lower coefficient over compact Z. Comparing with the actual cluster upper bound gives
$$
\boxed{d-\lambda(k_n,k_t)=
\max_{z\in Z}\left[\frac{L_n(z)}{\sqrt{k_n}}+\frac{L_t(z)}{k_t}\right]
+o(k_n^{-1/2}+k_t^{-1}).}\tag{G544}
$$
This is the matching conditional power-branch law for actual physical buckling, with no relative hardening restriction and with all competing hard modes retained. Any actual critical cluster maximizes theta L_n+(1-theta)L_t; not all tied maximizers need occur. The separate maxima must not be added. If some site has c_i(z)>0 and some hard critical field has nonzero shear coefficient, the competition scale is k_t of order sqrt(k_n), with the actual coefficients selecting the mode. Neither the existence of the specified hard blow-ups nor their amplitude/profile continuity for actual projections has been proved for the free-edge reference. The result closes the cell upper/recovery step in this stated mechanical and convergence class, not the general pressure classification.

## 268. Scope after G544 (stage 939)

G541 solves the radial subcell exactly and proves strict improvement is possible in the full nonradial space. G542 proves equality with the finite-Hessian whole-plane completion by contact-preserving logarithmic cutoffs, attainment there and the exact pin/dilation identities. G543 proves matching sharp driven power-cell upper/lower transfer from actual hard scalar 3/2 blow-ups with uniform pressure/source bounds and compatible isotropic local mechanics. G544 adds exact independent simple averaged shear and the actual physical competing-mode coefficient via the critical-forcing sandwiches, conditional on the explicit scale-resolved projection hypotheses. The full C_infty remains variational (not an elementary number); the actual reference blow-up existence, amplitude, uniform tail and projection-profile convergence remain open. General mixed anisotropic vector cell upper bounds, arbitrary folded local contact, moving layouts, design-dependent prestress and physical validation are not settled. Fixed prescribed G, free longitudinal edges and strictly interior normal pins retained. Symbolic checks of the radial equation, interface/point work and exact coefficient executed locally; no independent continuum audit, FE, full regression, experiment or journal change.
