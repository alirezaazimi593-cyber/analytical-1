# Recovered intermediate developments: boundary-layer cells and sharp sampling (stages 29–30, 39–44)

## Provenance and status

Reconstructed on 2026-12-11 from the retained detailed analytical record of the current research conversation, not a verbatim transcript or an independent proof audit. Stage numbers follow that record. The original full messages were not recovered. The separate supplied stage-28 text is already represented in STAGES_24_28.md. This document fills the mathematical gap between that record and the later fixed-target discreteness work in THEORY.md. No new numerical solver, interval proof, FEM or experimental validation was run for this archival addition.

**Different limits:** here the target approaches the fully compatible ceiling with increasing count and stiffness; the fixed-target N^-3 budget increment in stage 51 is a different asymptotic problem. A sharp periodic-cell result is not automatically a sharp global structural result. Throughout, connectors are strictly interior; a row at depth zero denotes a limiting design. A fixed forbidden strip can invalidate these asymptotics.

## Stage 29 — two-dimensional local cell

At an overlap end let h denote longitudinal pitch; X=x/h, Z=z/h, with overlap Z>=0. Normalize opening by |b| h²/D_r, where b is the compatible edge moment reaction, D_r=D/2 for identical plates. For a connector with stiffness k_j set rho_j=k_j h²/D_r; rho=sum rho_j=lambda h³/D_r, lambda being line stiffness. The two dimensionless domains are T_1 x R and T_1 x R_+. Here T_1 is the circle of period one. Put

$$
\mathcal B_\nu[W]=\int(W_{XX}^2+W_{ZZ}^2+2\nu W_{XX}W_{ZZ}+2(1-\nu)W_{XZ}^2),
$$
$$
\mathcal A[U]=\inf_{W_1-W_2=U}2(\mathcal B_\nu[W_1]+\mathcal B_\nu[W_2]).
$$

Use the homogeneous bending energy spaces, with common affine gauges handled and relative affine modes retained. U is nonnegative on the overlap. For sign epsilon=+1 or -1 define the cell work compliance

$$
C_\epsilon(P,\rho_j)=\sup_{U\ge0}
\{2\epsilon\int_{\mathbb T_1}U_Z(X,0)dX-\mathcal A[U]-\sum_j\rho_j U(P_j)^2\}.
$$

Physical deficit per cell is b² h² C_epsilon/D_r, and per unit seam length b² h C_epsilon/D_r. This is an exact variational formulation, not an elementary evaluation of the active set.

### Nonzero Fourier modes

For q=2pi|m|, m nonzero, normalized line and free-half-plane kernels:

$$
G_\infty(Z,T)=\frac{(1+q|Z-T|)e^{-q|Z-T|}}{4q^3},
$$
$$
G^F=G_\infty+\frac{e^{-q(Z+T)}}{4q^3}
[c_0+c_1q(Z+T)+2c_1q^2ZT],
$$
$$
c_0=\frac{\nu^2+2\nu+5}{(1-\nu)(3+\nu)},\qquad c_1=\frac{1-\nu}{3+\nu}.
$$

The free moment and shear operators at Z=0 are partial_Z²-nu q² and partial_Z³-(2-nu)q² partial_Z. Relative kernel R_m=(G_infty+G^F)/2. Set z_minus=exp(-2pi|Z-T|+2pi i(X-Y)), z_plus=exp(-2pi(Z+T)+2pi i(X-Y)). Its nonzero-mode sum is

$$
R(P,Q)=\frac{1}{32\pi^3}\Re[
2\mathrm{Li}_3(z_-)+4\pi|Z-T|\mathrm{Li}_2(z_-)
+c_0\mathrm{Li}_3(z_+)+2\pi c_1(Z+T)\mathrm{Li}_2(z_+)
+8\pi^2 c_1ZT\mathrm{Li}_1(z_+)].
$$

The diagonal at the free edge is maximal (for the physical Poisson ratio considered); H_F=(2+c_0)zeta(3)/(32pi³), H_I=2zeta(3)/(32pi³). At nu=.3, H_F=.005407196045807253, H_I=.0024230112251822995. Interpret zero-times-log at coincident edge points by its limit.

### Zero mode and contact dual

Write U_0=A+BZ+int_0^Z (Z-T)c(T)dT, with energy int c². A dual representation uses signed measure mu=sum p_j delta_Pj - Lambda, Lambda>=0, satisfying int dmu=0, int Z dmu=epsilon. Define J_mu(T)=int(Z-T)_+ dmu. Then the reported dual is

$$
C_\epsilon=\inf_{p_j,\Lambda\ge0}
[\sum_j p_j^2/\rho_j+\int_0^\infty J_\mu^2dT+\iint R\,d\mu d\mu].
$$

Here p_j are unrestricted real numbers; only the contact multiplier Lambda is nonnegative. The equalities enforce relative affine equilibrium. Exactness was argued using dense finite contact sets; attainment by a finite measure on the unbounded half-plane and the limiting duality require review.

### Robust two-point design

Let C_2(rho) be the infimum of max(C_+,C_-) over two positive distinct depths and positive split of total rho. Define a=(12/rho)^(1/3), M=a²/6. The complementary cubic profiles U_-=M(1-Z/a)_+³ and U_+=M-U_- are nonnegative. Their squared values sum to at most M², and each bending energy is 12M²/a³. Averaging the two variational tests gives a/2 as a lower bound. Continuous equal-stiffness lines at depths 0,a attain that scalar zero-mode value. A point-design dual trial with equal stiffness and depths d,d+a, d->0+, gives

$$
a/2\le C_2(\rho)\le\tfrac12(12/\rho+6H_F)^{1/3}.
$$

A connector-invisible trigonometric trial gave C_2(infty)>=1/(25 sqrt(2) pi)≈.00900316, while the upper bound tends to .15946956. These are bounds, not the sharp rigid coefficient.

## Stage 30 — flexible cell asymptotics and allocation

Reported sharp two-point expansion, subject to audit of the optimizing-layout lower bound:

$$
C_2(\rho)=a/2+\overline H/a^2+O(a^{-5}),\quad
\overline H=(H_F+H_I)/2=.003915103635.
$$

The constructed positive offset is d=a^-6. The edge stiffness fraction is .5+(H_F-H_I)rho/8+o(rho). Thus

$$
C_2(\rho)=A\rho^{-1/3}+B\rho^{2/3}+O(\rho^{5/3}),
\quad A=12^{1/3}/2,\ B=\overline H/12^{2/3}.
$$

A≈1.144714243, B≈.000746945815. Physical per-length work:

$$
\frac{b^2h}{D_r}C_2=
\frac{Ab^2}{D_r^{2/3}\lambda^{1/3}}
+\frac{Bb^2\lambda^{2/3}h^3}{D_r^{5/3}}
+O(b^2\lambda^{5/3}h^6/D_r^{8/3}).
$$

For cell density N r_e(x) and line stiffness K q_e(x), impose 2 sum_e int r_e=1 and sum_e int q_e=1 (two connectors per cell). Set tau=K/N³ in fixed physical units; a dimensionless version requires a reference stiffness. Put S=sum int |b_e|^(3/2)/sqrt(D_r,e), J=sum int |b_e|^(3/4)/sqrt(D_r,e). The successive optimization of the two terms yields

$$
q_e^*=\frac{|b_e|^{3/2}}{S\sqrt{D_{r,e}}},\qquad
r_e^*=\frac{|b_e|^{3/4}}{2J\sqrt{D_{r,e}}},
$$
$$
F_2(\tau)=AS^{4/3}\tau^{-1/3}
+8BJ^4 S^{-2/3}\tau^{2/3}+o(\tau^{2/3}).
$$

For a phase-free harmonic pair the phase average makes b_rms=|bhat|/sqrt(2); uniform longitudinal allocation minimizes the phase-averaged bound, and the robust periodic construction matches through second order under the local model. The four-angle normalized amplitudes reported were 1.445527947 and 1.548167592 (four seams of each type), S=83.372395584, J=61.574340357. Historical conditional estimate:

$$
\sigma_{\rm opt}\approx92.9946875-416.927102015K^{-1/3}
-4500.871739302 K^{2/3}/N^3\quad(\mathrm{MPa}).
$$

Left-type stiffness and count fractions .474298641 and .487140821. These are reported evaluations, not newly verified structural bounds. Do not confuse the normalized moments here with raw reaction amplitudes 21.619731 and 23.154839 in the prior four-angle normalization.

## Stage 39 — route from periodic cells to the finite member

For h=L/n, take J connectors per cell with k_j=kappa_j/h²; hence N=Jn and K is of order h^-3. On each isolated seam use the cell with actual D_i, signed moment b and nonnegative gap. At least two different transverse depths are needed to control the affine gap. Introduce auxiliary free/clamped boundaries at rescaled transverse distance R; the claimed limits agree as R->infty by compactness and cutoff. An auxiliary grid of O(h^-1/2) fixed-stiffness interior connections (mesh O(h^1/4)) was proposed to enforce bulk compatibility in the limit at negligible leading cost.

The proof plan uses local sampling estimates

$$
\|g_z\|_{L^2(\Gamma)}^2\le Ch(B+S),\qquad
\|g\|_{L^2(\Gamma)}^2\le Ch^3(B+S).
$$

For the optimally relaxed complement, B+S=O(h) and G[v]=o(h), using normalized weak limits and stationarity along compatible complementary fields. Unfold cells, average against slowly varying reaction weights, use convexity and periodicity, and recover with h²[b_+W^++b_-W^-] and cutoffs. Under separated edges, compact G, a compatible spectral gap, bounded moment/shear residuals and no incompatible volume term, the proposed limit is

$$
F_h(a)/h\longrightarrow\sum_e\int_0^L C_e(b_e(x;a))dx.
$$

Uniformity in a finite-dimensional critical space gives deficit h times the maximum of this functional plus o(h). For harmonic pair b_e=beta_e cos(qx+phase+theta_e) the phase average gives (L/2)sum beta_e²(C_++C_-)/2, for each cell normalized to unit moment. The proof still needs the uniform sampling, cutoff, bulk coercivity and sign/phase arguments written in full. Arbitrary-layout homogenization was not established by this periodic construction.

## Stage 40 — global lower tests for count and stiffness

Write T_-(tau), T_+(tau) for liminf/limsup of N(sigma_A-sigma_opt(N,tau N³)). Use a nonnegative complementary cubic trial on each seam with amplitude M and widths a_e, modulated by positive and negative parts of the harmonic. Phase-averaged spring energy is bounded by KM²/4; leading bending cost is 6 D_r,e L M²/a_e³ and moment work 3 L beta_e M/a_e. Optimize a_e=sqrt(6D_r,e M/beta_e) and M=(2S_beta/(sqrt(6)K))^(2/3), where S_beta=sum L beta_e^(3/2)/sqrt(D_r,e). This gives

$$
T_-(\tau)\ge C_K\tau^{-1/3},\qquad C_K=12^{1/3}S_\beta^{4/3}/4.
$$

A periodic construction gives the same leading term plus O(tau^(2/3)). A different trial in connector-free projected gaps uses f(X)=X²(1-X)² and psi_±(Z)=(1-Z²)²(1±Z/2) on compact supports. It gave T_-(tau)>=c_gap(sum L beta_e/sqrt(2D_r,e))², c_gap≈.0013870731. The constants are historical; the stage-28 count bound is not the sharp rigid-count coefficient.

Additional invisible interior perturbations near Z=a_e use psi=(1-Z²)² and gaps of width ell<=a_e/2. The reported energy gain is (49/3840) D_r,e M² ell⁴/a_e⁶. With m(tau)=(2S_beta/(sqrt(6)tau))^(2/3), alpha_e=sqrt(6D_r,e m/beta_e), J_beta=sum L beta_e^(3/4)/sqrt(D_r,e), the resulting candidate lower bound is

$$
T_-(\tau)\ge C_K\tau^{-1/3}
+\frac{49J_\beta^4}{829440m(\tau)(1+2L\sum_e\alpha_e^{-1})^3}.
$$

The second term is of order tau^(2/3) at tau->0. It establishes a route to a positive correction, not a certified sharp coefficient; check cutoff and phase averages.

## Stage 41 — sharp circular quadrature (self-contained mathematical core)

For real weights p_j summing to one on n distinct circle nodes, muhat_m=sum p_j exp(-im theta_j). For s>1,

$$
\sum_{m\ne0}\frac{|\widehat\mu_m|^2}{|m|^s}\ge \frac{2\zeta(s)}{n^s}.
$$

Proof: for 0<r<1, let a_j=sqrt(r) exp(-i theta_j), B the finite Blaschke product with these zeros, and F(z)=sum p_j/(1-conj(a_j)z). F is in the Hardy model space K_B and F(0)=1. Its evaluation kernel at zero has squared norm 1-|B(0)|²=1-r^n. Consequently ||F||²>=1/(1-r^n), i.e. sum_{m>=1}r^m |muhat_m|²>=r^n/(1-r^n). Integrate against (-log r)^(s-1) dr/[r Gamma(s)], interchange nonnegative sums and integrate r^m to obtain the bound. Equally spaced equal weights attain it. For positive weights, equality implies the first n-1 moments vanish (from equality of the generating function for all r); the n-by-n weighted Fourier Vandermonde is unitary, forcing equal weights and equally spaced nodes. This is a proof of the circle theorem, not of all spatial mechanical localization steps or novelty in quadrature literature.

The same pointwise inequality integrates against positive moment weights a_m=int r^m d omega(r) whenever convergent, giving minimum 2 sum_{l>=1} a_{nl}. For same-depth relative strip kernel the recorded exact quadrature minimum is H_nu(nZ)/n³, where

$$
H_\nu(Z)=[2\zeta(3)+c_0\mathrm{Li}_3(e^{-4\pi Z})
+4\pi c_1Z\mathrm{Li}_2(e^{-4\pi Z})
+8\pi^2c_1 Z^2\mathrm{Li}_1(e^{-4\pi Z})]/(32\pi^3).
$$

**Moment-sequence proof (completed 2026-12-11).** For fixed Z≥0 the positive-frequency coefficients are proportional to
\[
2m^{-3}+e^{-4\pi m Z}(c_0m^{-3}+4\pi c_1 Z m^{-2}+8\pi^2 c_1 Z^2m^{-1}).
\]
For physical -1<nu<1/2, c_0,c_1>0. Each term \(e^{-a m}/m^p\), p>0, is a positive moment sequence, since
\[
e^{-am}/m^p=\Gamma(p)^{-1}\int_a^\infty(u-a)^{p-1}e^{-mu}du.
\]
Use t=e^-u to insert this in the Hardy inequality. Consequently the stated same-depth quadrature minimum is EXACT for all fixed Z≥0 and n, with equal weights on equispaced nodes; the formula includes the edge limit and interior limit. This closes the positive-moment gap for this particular kernel, not the variable-depth edge kernel or the global structural localization. The fixed-target periodic scalar-row theorem with a general positive power-tail complement is now proved separately in THEORY.md, section 8.

For fixed counts n_F,n_I in two rows separated by a, the flexible-cell expansion for the sign-average objective was reported as

$$
\overline C=a/2+\frac{H_F/n_F^3+H_I/n_I^3}{2a^2}+O(a^{-5}).
$$

The lower construction subtracts the weighted nonzero-mode Green field divided by a, cutting off where the base cubic is positive; upper dual uses row forces p_j/a and an opposing uniform contact line. Each row has half the total stiffness. Continuous optimal counts satisfy n_F/n=H_F^(1/4)/(H_F^(1/4)+H_I^(1/4))=.5500022777 at nu=.3, with 5.6697645% reduction of the second coefficient relative to equal counts. Integer counts require comparison of floor and ceil and at least one node in each row.

## Stage 42 — concentration and interior microproblem

For a near-minimizer with mean sign cost <=a/2+O(a^-2), define y_j=(1-Z_j/a)_+³ and p_j=rho_j/rho. The two cubic tests yield

$$
\overline C\ge a/2+(a/3)u+(a/18)d_0^2,\quad
u=\sum p_j y_j(1-y_j),\ d_0=2\sum p_j y_j-1.
$$

Thus u=O(a^-3), d_0=O(a^-3/2); the edge population F={y_j>=1/2} has total weight .5+O(a^-3/2), sum_F p_j Z_j=O(a^-2), and sum_I p_j(a-Z_j)_+³=O(1). Upper-depth tails require additional tests. The centered interior microproblem (delta_j offsets from the limiting interior row, sum q_j delta_j=0, sum q_j=1, q_j>=0) is

$$
J_I=\sum_{ij}q_iq_j K(X_i-X_j,\delta_i-\delta_j)
+\frac1{12}\sum_{ij}q_iq_j|\delta_i-\delta_j|^3
-\frac16\sum_jq_j\delta_j^3,
$$
$$
K(x,z)=\frac{\Re[\mathrm{Li}_3(e^{-2\pi|z|+2\pi ix})
+2\pi |z|\mathrm{Li}_2(e^{-2\pi|z|+2\pi ix})]}{16\pi^3}.
$$

The polynomial part is nonnegative: it equals J_0+J_pre with
J_0=int_R [sum q_j(delta_j-s)_+-(-s)_+]² ds
=(sum_ij q_iq_j|delta_i-delta_j|³-2sum_jq_j|delta_j|³)/12 and
J_pre=(1/3)sum q_j(-delta_j)_+³. This follows by integrating the piecewise linear functions and using the centered condition. The identification of this microproblem as the full second-order variational limit remains subject to concentration/compactness and matching recovery proof.

## Stage 43 — exact microproblem solution and replication

The interior oscillatory kernel admits a positive projection representation:

$$
K(x,z)=\int_\mathbb R \frac{2}{\pi(1+t^2)^2}K_1(x+tz)dt,\quad
K_1(x)=\frac1{32\pi^3}\sum_{m\ne0}\frac{e^{2\pi imx}}{|m|^3}.
$$

Indeed the density integrates to one and its characteristic function is (1+|u|)exp(-|u|), obtained by differentiating the transform of (1+t²)^-1 with respect to its scale. For every t apply the circle theorem to projected nodes X_j+t delta_j. Integrating gives J_I>=H_I/n³. The polynomial part is nonnegative, and equal weights on one equally spaced row delta_j=0 attain the bound. Equality for positive weights forces J_pre=0 and the centered condition then gives all delta_j=0; circular equality then gives the uniform row. This proof solves the stated finite microproblem, not the global plate-design limit by itself.

Conditional fixed-J cell coefficient:

$$
B_J=\frac1{2\,12^{2/3}}\min_{1\le j<J}
[H_F/j^3+H_I/(J-j)^3],\qquad
C_J^*(\rho)=A\rho^{-1/3}+B_J\rho^{2/3}+o(\rho^{2/3}).
$$

Here C_J^* denotes the optimized sign-average cell objective; robust max may require a separate balancing argument. J³ B_J -> B_inf=(H_F^(1/4)+H_I^(1/4))^4/(2*12^(2/3))≈.005636765972091. Replication of a unit-period design k times puts nodes at ((X+l)/k,Z/k), with k² times each spring stiffness. Count kJ, total rho becomes k³rho; fields k^-2 W(kX,kZ) give cost divided by k. Translation averaging and convexity give the reverse inequality for the replicated design. This yields T_cell(theta)=inf_{j>=2} j C_j^*(theta j³) along replication; a full limit over all J needs an argument accommodating nonmultiples (padding/near-period rescaling and monotonicity). Do not interchange the J->infty and theta->0 limits from fixed-J expansions alone.

## Stage 44 — uniform-count witness and global candidate coefficient

Rescale period to ell=J, point density <=1, stiffness per length theta, a=(12/theta)^(1/3). The reported uniform construction avoids deteriorating constants as n grows. For n nodes x_j on the circle of length ell and density lambda=n/ell, r_s=exp(-pi s/ell), take the Blaschke product B_s with zeros r_s exp(2pi i x_j/ell). Define

$$
g_s(z)=\overline{B_s(0)}(B_s(0)-B_s(z))/(1-|B_s(0)|^2).
$$

Then g_s(0)=0, g_s at nodes D(s,lambda)=1/(exp(2pi s lambda)-1), Hardy norm squared D, sup <=1/(exp(pi s lambda)-1). The real witness f_s(x)=2Re g_s(r_s exp(2pi ix/ell)) is constant at nodes. For interior points use projected nodes x_j+t z_j and integrate f_s(x+tz) against 2/[pi(1+t²)²] dt, then integrate s²/8 over s in [s0,s1]. Node value is L_I(lambda)=(1/4)int_{s0}^{s1}s²/(exp(2pi s lambda)-1)ds; full integral equals H_I/lambda³. Claimed energy bound per length <=L_I follows from the model-space norm and Green representation. At the edge multiply by H_F/H_I and use the edge harmonic extension. Uniform boundedness is ensured for truncated s and densities bounded below; pad low-density populations, then send a->infty, s0->0, s1->infty, padding fraction->0. Cutoffs on scale a were claimed to cost o(1) in the rescaled bending energy. Perturb the two cubic profiles by -W_F/a and -W_I/a where they stay positive. This is the proposed uniform liminf proof and requires explicit estimates for cutoffs, small-weight outliers and transfer to finite strip.

The reported sharp cell expansion is

$$
T_{\rm cell}(\theta)=A\theta^{-1/3}+B_\infty\theta^{2/3}
+o(\theta^{2/3}).
$$

For separated structural seams and phase averaging, the proposed *sequential* global result is

$$
N\Delta=C_K\tau^{-1/3}+C_D^*\tau^{2/3}+o(\tau^{2/3}),
$$
$$
C_D^*=\frac{[\sum_{e,r}L H_{e,r}^{1/4}\beta_e^{3/4}/\sqrt{D_{r,e}}]^4}{24m_0},
\qquad m_0=(2S_\beta/\sqrt6)^{2/3}.
$$

The limit here is first N->infty at fixed tau=K/N³ and then tau->0, or matching liminf/limsup in that order, not a joint expansion. Count fractions proportional to H_{e,r}^(1/4) beta_e^(3/4)/sqrt(D_r,e), stiffness per seam proportional to beta_e^(3/2)/sqrt(D_r,e) with equal row stiffness. The four-angle second coefficient reported after count optimization was 4245.68290974 instead of 4500.871739302 (ratio .943302354668). Retain as conditional historical evaluation. Existence of the full transition function at every tau, the exact rigid-count coefficient, uniform simultaneous limits, global robust-versus-average equivalence, and full structural localization are still open in this archive.

## What is ready for reuse?

The circle inequality and the interior microproblem have short direct proofs above. The local Green kernel, cell formulation, scaling and trial bounds provide reproducible analytical inputs. The structural sharp asymptotic laws should remain conditional until the uniform localization and contact recovery estimates are verified independently. See [audit](AUDIT.md), [stage 28](STAGES_24_28.md), [full-field theory](STAGES_31_38.md) and [vector regularization](STAGES_45_46.md).

## Stage 43 continuation: full cell thermodynamic limit and rigorous bounds

Use the at-most-J station convention in the periodic local cell, with positive total stiffness rho and allowed nonnegative gap. Write C_J(rho) for either the optimized sign-average objective or the optimized maximum of the two sign compliances, consistently throughout. Both are nonincreasing in rho and J, since increasing any stiffness lowers each supremum. The existing replication identity for a given design is exact for each sign: rescale fields by k^-2, repeat the original cell k times, and average translations of a maximizing field to show the reverse inequality (concavity of the maximized functional and convexity of the admissible cone). Hence
$$
 C_{kj}(k^3\rho)\le C_j(\rho)/k .
$$
For theta>0 define T(theta)=inf_{j>=2} j C_j(theta j³). The exact full limit (not just a subsequence) is
$$
 \lim_{J\to\infty} J C_J(\theta J^3)=T(\theta).
$$
Indeed the lower bound by the infimum is immediate. For any fixed j>=2 take k=floor(J/j). Replicate a j-design k times and use the available budget theta J³>=theta(kj)³. Monotonicity in budget and the at-most-J convention give J C_J(theta J³)<= (J/k) C_j(theta j³). Pass to the limsup and then infimize over j. This resolves the nonmultiple-count issue without exchanging the small-theta and large-J limits. It is an exact variational characterization, not an elementary evaluation of T or the finite-member transition.

A universal local count lower bound can be proved without assumptions on row layout or transverse depths. Project the sites on the longitudinal circle and let ell_i be the lengths of the intervals between successive distinct projections. Use the half-plane facet alone, with nonnegative relative gap W, choosing the sign of its physical displacement to agree with the gap. In each projected empty interval use
$$
 W=a_i\ell_i^2 f(X)\psi_c(Z),\quad f=X^2(1-X)^2,\quad
 \psi_c=(1-Z)^2(1+cZ),\quad X,Z\in[0,1],
$$
zero outside. Here X is rescaled longitudinal coordinate and Z is rescaled depth; c=1 gives derivative -1 at zero, c=3 gives +1. These are nonnegative C^1 extensions on the interior cuts, with no condition on the actual free edge Z=0. All spring values vanish. The local energy A is bounded above by twice the bending integral of this single facet (definition in stage 29). Direct integration gives B_1=2(71-10nu)/525 and B_3=2(129+10nu)/525 for the unit profile. Since int f=1/30, maximize 2 a_i ell_i²/30-2 a_i² ell_i² B_c at a_i=1/(60B_c). The resulting compliance is at least ell_i²/(1800B_c). Sum disjoint intervals and use sum ell_i²>=1/J. Thus for the sign-average version
$$
 T(\theta)\ge c_{\rm av}:=\frac{1}{3600}(B_1^{-1}+B_3^{-1})>0,
$$
and for the robust maximum the lower bound is max(1/(1800B_1),1/(1800B_3)). For nu=.3 these constants are .001624702911467 and .002144607843137 respectively (not sharp). The constant formulas were independently integrated symbolically. If there is just one distinct projected site take the single interval wrapping around the circle; the same extension applies.

The complementary cubic tests in stage 29 also give C_J(rho)>=(12/rho)^(1/3)/2 for *any* J, not just two, since their summed spring work bound uses only total rho. The equal-weight two-point upper bound and replication therefore give, for either objective,
$$
 \max\{A\theta^{-1/3},c_{\rm obj}\}\le T(\theta)
 \le (3/(2\theta)+6H_F)^{1/3},\quad A=12^{1/3}/2 .
$$
Here the upper bound uses the historical stage-29 dual trial; its validity requires weak dual admissibility only, not attainment of the measure dual. It follows that T(theta)~A theta^-1/3 as theta->0, and the second correction is nonnegative and O(theta^2/3). As theta->infty the nonincreasing function has a positive finite limit between the stated bounds. This does not identify its exact rigid coefficient or the sharp second coefficient B_inf, nor does it transfer the cell function to finite folded members; the uniform localization proof of stages 39–44 is still needed.
