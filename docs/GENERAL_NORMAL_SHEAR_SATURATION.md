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
