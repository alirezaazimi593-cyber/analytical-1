# Analytical theory and principal derivations

## 1. Energy and full-field solution
Work on a real or complex Hilbert energy space with rigid common gauges removed, B coercive on the appropriate quotient, G nonnegative/compact relative to B for discrete buckling spectra, bounded observation C, and K positive semidefinite. Hold the pre-buckling stress distribution fixed unless rederived. The generalized buckling pencil is
$$ (B+C^*KC)u=\sigma Gu. $$
For a plate, $D=Et^3/[12(1-\nu^2)]$, $B=D\int(w_{xx}^2+w_{yy}^2+2\nu w_{xx}w_{yy}+2(1-\nu)w_{xy}^2)$, $G=t\int w_x^2$. For periodic x, q_m=2πm/L and
$$ L_qW=D(\partial_y^2-q^2)^2W-\sigma tq^2W. $$
Free unloaded edges: $W''-\nu q^2W=0,\ W'''-(2-\nu)q^2W'=0$.
Homogeneous roots $r_\pm^2=q^2\pm|q|\sqrt{\sigma t/D}$; use analytic continuation or repeated-root basis when needed. State transition $Y(y)=e^{yA}Y(0)$ plus point-force jumps. Green function reconstructs all fields, not an assumed edge shape.

## 2. Visibility and ceilings
$T=B^{-1}G$ in the energy metric. Invisible invariant space
$$ \mathcal H_{\rm dark}=\bigcap_{n\ge0}\ker(CT^n). $$
An unconnected eigenvector with Cu=0 retains its eigenvalue under all positive K. For an eigenspace E_j, invisible multiplicity = dim(E_j)-rank(C|E_j). Do not equate every kinematic null vector with a spectral dark mode.
For fixed K and positions, min–max gives $\sigma_{\rm cr}\le\sigma_{R,N}\le\sigma_A$ where the admissible spaces are nested: full compatibility implies discrete compatibility. At fixed finite N and isolated constrained mode, the stiff-penalty correction may scale as 1/K. A finite forbidden strip can prevent convergence to the full compatibility ceiling even as N,K→∞.

## 3. Exact inverse target (bilateral)
Let $Q_0=B-\sigma_\star G$, with finite negative space E, positive coercive F, no target pole; relative affine kernels must be treated separately. Normalize E by G and put $D_\star=\operatorname{diag}(\sigma_\star-\sigma_i^0)$, $R_F=C_F Q_F^{-1} C_F^*$. Elimination of F gives
$$ S_E=-D_\star+C_E^*(K^{-1}+R_F)^{-1}C_E. $$
Thus stability is equivalent to $D_\star^{-1/2}C_E^*(K^{-1}+R_F)^{-1}C_E D_\star^{-1/2}\succeq I$. For semidefinite K use its square-root form or a limit. This is a sufficient but not necessary condition on a unilateral cone.

For invertible Q0 and finite observation space let $R=CQ_0^{-1}C^*$. When $n_-(R)=n_-(Q_0)=p$, the unrestricted PSD matrix trace-budget optimum is $K^\star=R_-^\dagger$, budget $\sum_{i=1}^p\rho_i^{-1}$ for negative eigenvalues $-\rho_i$. The proof is given below and uses a fixed observation metric; heterogeneous channels have different units and require a dimensionally meaningful weight. Independent screws impose diagonal/block constraints; the unrestricted optimum is not a direct screw design.

## 4. Measure-valued design and witness
Let $\mu=\sum_j k_j\delta_{P_j}$ or a nonnegative finite measure. Minimize $K=\mu(\mathcal P)$ subject to
$$ Q_0[u]+\int |C_Pu|^2\,d\mu(P)\ge0 $$
for all u in the relevant space or cone. A sufficient global certificate uses critical admissible fields u_l and positive weights absorbed into their normalization, $\Psi(P)=\sum_l|C_Pu_l|^2\le1$, with $\Psi=1$ on the support of a feasible candidate $\mu^\star$. Then every feasible K obeys $K\ge\int\Psi d\mu\ge-\sum_lQ_0[u_l]=K^\star$. Averaging translations is allowed by periodicity/convexity. Necessity, strong duality, existence and uniqueness require separate proofs. The mere maximum of a first-mode displacement is not sufficient.

Exact 1D periodic model with stiffness D_s and deficit d: for N nodes, admissible if $L\sqrt{d/D_s}/(2N)<\pi/2$,
$$ K_N^\star=2N\sqrt{D_sd}\tan[(L/2N)\sqrt{d/D_s}]. $$
Cell elimination with common endpoints gives -2D_sω tan(ωl_j/2); Jensen convexity yields equal spacing; equal stiffness attains bound. Expansion:
$$ K_N^\star=dL+d^2L^3/(12D_sN^2)+d^3L^5/(120D_s^2N^4)+O(N^{-6}). $$
Check the cell Dirichlet threshold before applying.

## 5. Discreteness, asymptotic constants and order of limits
For an interior single plate $\widehat G(k)=\int_{\mathbb R}[D(k^2+\xi^2)^2]^{-1}d\xi/(2\pi)=1/(4D|k|^3)$ at leading order. Free half-plane edge coefficient $2/[D(1-\nu)(3+\nu)|k|^3]$. Relative rigidity for identical plates $D_r=D/2$.
$$ H_I=\zeta(3)/(16\pi^3),\quad H_F=H_I[1/2+4/((1-\nu)(3+\nu))]. $$
For fixed interior rows, periodic alias compliance $R_{\rm alias}\sim H_Ih^3/D_r$. For the limit one free edge and one interior observation use H_F, subject to the clearance/h ordering.

For a probability measure on at most n nodes on the circle, the reported sharp periodic bound for s>1 is
$$ \sum_{m\ne0}|\widehat\mu(m)|^2/|m|^s\ge2\zeta(s)/n^s. $$
Hardy/Blaschke witness: for each t>0 choose real mean-zero f_t with f_t(x_j)=1 and weighted squared Fourier norm (exp(nt)-1)/2; Cauchy–Schwarz then integration with t^(s-1)/Γ(s) yields the bound. Equispaced equal weights attain it. The construction and uniform spatial localization must be fully checked before asserting a global plate theorem.

For fixed target and m separated optimal continuous rows with stiffness Λ_r, candidate sharp law
$$ K_N^\star=K_\infty^\star+A^\star/N^3+o(N^{-3}),\quad A^\star=L^4[\sum_r(\Lambda_r^2 H_r/D_{r,r})^{1/4}]^4. $$
Derive row allocation by minimizing $\sum c_r/\alpha_r^3$ with Σα=1; $\alpha_r\propto c_r^{1/4}$. Two equal rows yield $16 L^4\Lambda^2H_r/D_r$. Periodic upper constructions do not alone prove arbitrary-layout optimality. Need uniform localization for clustered points/vanishing weights, strict support certificate, cutoff energy, low modes, separation and contact feasibility. The two-row coefficient is conditional for contact and global arbitrary designs.

Near compatibility, prior results report deficit $C_K K^{-1/3}+C_D K^{2/3}N^{-3}$ in a separated flexible regime and $N^{-1}+K^{-1/3}$ in a joint scale bound, with crossover K/K_ref~N^3. Nonzero moment reaction and access to boundary layers are required; not uniform across all regimes. Reported allocation $K_e\propto|\beta_e|^{3/2}/\sqrt{D_{r,e}}$, $N_e\propto|\beta_e|^{3/4}/\sqrt{D_{r,e}}$ under specific cell assumptions. Do not generalize without recovering definitions and units.

## 6. Capacity and vector transfer
Normal point observations on H2 plate are continuous; membrane H1 point values in 2D and point slopes of H2 are not. Logarithmic cutoff with value 1 at radius ε and 0 at R costs $2\pi/\log(R/\epsilon)\to0$. Finite footprint is required for those critical channels. Matrix local compliance $R_a=H\log(\ell_0/a)+R_{\rm finite}+o(1)$; effective stiffness $(K^{-1}+R_{\rm local})^{-1}$.
For periodic vector observations the principal blocks may scale as |q|^-1, |q|^-2, |q|^-3 (tangent, mixed, normal). Alias renormalization
$$ \Lambda_{\rm eff}=(\Lambda^{-1}+R_{\rm alias})^{-1},\qquad
\Lambda_h=\Lambda_c^{1/2}(I-\Lambda_c^{1/2}R_{\rm alias}\Lambda_c^{1/2})^{-1}\Lambda_c^{1/2}. $$
Require the middle matrix positive definite. Reported N^-1 tangential/slope and N^-3 pure normal costs are for a suitable regularized periodic regime, not point membrane constraints. Finite footprint may produce N^-2 bias in normal channels. Proposed generic exponent $\gamma=(2p-2r-d_\Omega+d_\Gamma)/d_\Gamma$ is only a scaling hypothesis; point evaluation needs $p-r>d_\Omega/2$, critical cases require log/footprint treatment. A disk intersecting an edge is not an interior disk.

## 7. Topology and modal competition
For identical components and common edge observation, $Q=I_m\otimes Q_0+L_{\rm graph}\otimes S_0$ diagonalizes by graph eigenvectors. General components instead require $\operatorname{diag}(Q_i)+\sum_e C_e^*K_e C_e$. Generic planar rigid ring of m bodies with independent pin constraints: m-3 relative mechanisms, or $3m-\operatorname{rank}(C_{\rm rigid})-3$. Not a proof of exact dark elastic modes.
Mechanism projection decomposition $I=P_G+P_T+P_D+P_L$ has additive geometric fractions only for G-orthogonal projections. Connector cancellation index $S[u]/\sum_\alpha S[P_\alpha u]$ is defined if denominator positive; cross terms can reduce or amplify observation. GBT describes deformation; this program seeks to quantify control of deformation. Do not claim equivalence or comparable maturity.

## Proof of the unrestricted matrix budget and scope of the modal theorem

Identify the self-adjoint invertible target form $Q_0$ with its energy-space operator. Let the negative eigenpairs of $R=CQ_0^{-1}C^*$ be $Re_i=-\rho_i e_i$, with $\rho_i>0$ and orthonormal $e_i$, and assume their number equals the finite negative index of $Q_0$. Put $v_i=Q_0^{-1}C^*e_i$. Then $Q_0(v_i,v_j)=-\rho_i\delta_{ij}$ and $Cv_i=-\rho_i e_i$. Testing any feasible stiffness on $v_i$ yields $e_i^*Ke_i\ge1/\rho_i$. Positivity of $K$ therefore gives $\operatorname{tr}K\ge\sum_i1/\rho_i$.

On the $Q_0$-orthogonal complement of the span of the $v_i$, $Q_0\ge0$ by exhaustion of the negative index; there $e_i^*Cu=0$. Hence $K_*=\sum_i e_i e_i^*/\rho_i$ cancels the negative block exactly, introduces no cross term and attains the trace bound. This proof fixes the meaning of $R_-$ as the positive magnitude of the negative part. A cost across unlike physical channels requires prior nondimensionalization or a prescribed metric. Positivity on the entire space is sufficient on a contact cone. For a *single* homogeneous gap inequality the cone and its negative cover the space, so positivity there can even be equivalent; for several coupled contact inequalities necessity in general fails.

The [uniform pair theorem](TWO_MECHANISMS.md) addresses a complementary direct problem, giving both ordered loads and their finite-stiffness error when the rigid load separation may vanish.

## Intermediate derivations and proof dependencies

For the detailed reconstruction of stages 29–46, use [STAGES_29_44.md](STAGES_29_44.md) for the near-compatible cell and sharp circular quadrature/interior microproblem, [STAGES_31_38.md](STAGES_31_38.md) for the observation Gramian and exact unilateral cluster deficit reduction, and [STAGES_45_46.md](STAGES_45_46.md) for full-plane vector symbols and finite-footprint alias formulas. Their analytical status and limit order are explicit. In particular the near-ceiling two-term law and fixed-target discreteness coefficient are distinct. Do not equate a local cell or periodic exact result with a global structural optimum without the uniform localization theorem.
