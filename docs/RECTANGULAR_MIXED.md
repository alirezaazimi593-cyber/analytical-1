# Rectangular observation maps and mixed-order footprint channels

## 1. Rectangular carrier theorem with an interior unique continuous design

In MULTIROW replace each invertible square carrier T_j by an R by p_j matrix of full column rank (p_j<=R). Retain affine force balance, coercive positive complement and the separated diagonal principal tail |m|^s R_m -> Gamma>0, s>1. At every carrier l require R_l strictly positive on ker T_l^*, as well as the original positivity at noncarriers on the allowed force subspace. This extra condition permits a minorant on redundant zero-demand reactions; it is automatic if the corresponding positive complement observes all row-force directions orthogonal to the negative modes. Assume the continuous minimum is attained at a unique vector b*>0 and that near-optimal discrete row budgets stay bounded away from zero, or equivalently for this proof that every continuous minimizer in the closed nonnegative budget class is this unique interior vector. All row channels are scalar here.

For positive b write M_j(b)=diag(1/b)+R_j. The continuous constraint is exactly
$$
 T_j^*M_j(b)^{-1}T_j\succeq D_j
$$
or, equivalently, for each demand e,
$$
 \min_{z:T_j^*z=e} z^*M_j(b)z\le e^*D_j^{-1}e.
$$
At a zero budget use the original variational stability inequality, not 1/0. Translation averaging still establishes global optimality of a uniform measure on each prescribed row.

**Theorem.** The sharp coefficient and count split of MULTIROW are unchanged, with b* now the optimum of these rectangular constraints.

For the lower bound demand e at j and zero at other carriers in the exact dual (1) of MULTIROW. Unlike the square proof, z=phat(j) is a variable satisfying T_j^*z=e; the other carrier forces belong to ker T_l^* rather than vanishing. The strengthened restricted positivity makes the same truncated moment minorant valid there, since each forbidden-force subspace has a positive minimum Rayleigh value when nonzero. The Hardy inequality rowwise now yields the necessary condition
$$
 \min_{T_j^*z=e} z^*[\operatorname{diag}(1/b+\delta^-)+R_j]z
 \le e^*D_j^{-1}e .
$$
Thus b'_r=(1/b_r+delta^-_r)^-1 is continuously feasible, even when the minimizing z changes with e. The cost difference sum(b-b') has exactly the lower expansion of MULTIROW. Near-optimal budgets converge to b*: stability of uniform measures passes to a limit by the primal linear inequalities, and bounded cost plus uniqueness gives convergence. This argument also applies to b' because its cost lies between K_infty and the near-optimal discrete cost; in particular no row budget tends to zero. No row count stays bounded.

For the upper construction take independently shifted equal grids and choose for each joint carrier demand the continuous minimizing forces z_j at b*. The moment constraints hold on the grid when counts exceed twice the maximum carrier magnitude. The alias bound adds diag(delta^+) to each M_j, independently of the z_j. Choose 1/b_r=1/b*_r-delta^+_r. The same continuous forces certify stability via the exact dual; no inverse of rectangular T_j is needed. Minimize the resulting sum c_r/alpha_r^s, c_r=2 zeta(s) gamma_r b_r*², to obtain the asserted formula.

For nonunique continuous optima or vanishing rows this theorem does not determine the active design or count: a boundary-sensitive value-function argument is needed. It also does not apply if R_l has a zero direction in the redundant force space. In the primal formulation the continuous problem is convex in budgets (intersection of linear energy inequalities), despite the inverse expression. Strict convexity in 1/b from the square case cannot simply be imported.

## 2. Principal symbols of a fixed circular footprint: different exponents

Use the idealized distributed disk observation of STAGES_45_46 on independent full-plane isotropic facets in the common physical frame. Radius a>0 is fixed, both observation and source use the same uniform disk, and q is the longitudinal wave number. This is a principal full-plane result, not a finite strip with truncated disks or a vanishing footprint limit. Let Q=|q|, sgn=sign(q), A0=sum alpha_i, B0=sum(beta_i-alpha_i+e_i²/D_i), Bn=sum 1/D_i, Be=sum e_i/D_i. Here alpha=1/mu, beta=1/(lambda+2mu). With the derivative i q convention and relative tangent observation u-e grad w, the leading matrix for (g_x,g_y,g_n) is
$$
 \frac{2}{\pi^2 a^3}
 \begin{pmatrix}
 (4A_0/3+16B_0/15) Q^{-4}&0&-i\,{\rm sgn}\,16B_e Q^{-5}/15\\
 0&(4A_0/3+4B_0/15)Q^{-4}&0\\
 i\,{\rm sgn}\,16B_e Q^{-5}/15&0&16 B_n Q^{-6}/15
 \end{pmatrix},
$$
with remainder o(1) in the congruence-scaled matrix (multiply the tangent coordinates by Q² and the normal coordinate by Q³ on both sides).

**Derivation.** Disk smoothing multiplies the inverse full-plane symbol by F_a(r)^2, where F_a=2J_1(ar)/(ar). Its large-r expansion is 4[1+cos(2ar-3pi/2)]/(pi a³r³)+O((ar)^-4). In the transverse inverse Fourier integral put eta=Qv, r=Q sqrt(1+v²). The oscillating term tends to zero by the Riemann–Lebesgue lemma after changing variable to sqrt(1+v²) on each half-line (the singularity at one is integrable). The constant term integrates the membrane symbol alpha I/r²+(beta-alpha) xi xi^T/r^4 and the bending symbol, including the slope factors. Odd v terms vanish. The three needed integrals over R are int(1+v²)^-5/2=4/3, int(1+v²)^-7/2=16/15, and int v²(1+v²)^-7/2=4/15. The mixed entry follows from -i e q multiplying the normal inverse. Positivity of the scaled limiting matrix follows by integrating the positive membrane and bending works; membrane work is strictly positive in nonzero tangent directions and normal bending is strictly positive. Bounded prescribed axial stress changes lower terms, since the scaled bending perturbation is O(Q^-2).

Thus for a fixed disk the principal orders are Q^-4,Q^-4,Q^-6, rather than the unregularized Q^-1,Q^-1,Q^-3. For symmetric opposite offsets on identical full-plane sheets Be=0 and the mixed block cancels exactly, not just asymptotically. At q=2pi m/L the periodic Fourier normalization adds 1/L and the corresponding powers of L/(2pi). A separate finite-strip proof is needed if the observation disks approach boundaries, are not entirely interior, or have different transfer kernels. This asymptotic describes fixed a as m->infty; the small a/h formulas in STAGES_45_46 concern different limits.

## 3. A rigorous mixed-power one-row budget result for block-separated tails

In THREE_EXTENSIONS let H be the fixed screw shape and work in whitened force coordinates. Suppose the complementary matrices at large |m| have a block diagonal principal part diag(Gamma_l |m|^-s_l) with Gamma_l>0, s_l>1, in the sense that after scaling both sides by diag(|m|^(s_l/2)) the limit is diag(Gamma_l). Assume square carrier matrices as in that theorem, positive restricted low modes and full-rank positive A_j. The shifted truncated moment minorant can then be imposed for each block simultaneously in Loewner order: at high modes use scaled norm convergence, at finitely many low modes make all the truncation lengths small. Applying the matrix Hardy inequality to every block yields lower compliance corrections delta_l^- Gamma_l with N^s_l delta_l^- ->2(1-eta)zeta(s_l). Uniform grids yield the corresponding upper matrix bound with 1+eta. Thus with a0=min_j lambda_min(S_j), smin=min_l s_l and V_min the principal matrix consisting of just the slowest blocks in whitened coordinates,
$$
 \lim N^{s_{\min}}(B_N-a_0^{-1})
 = 2\zeta(s_{\min})a_0^{-2}
 \max_{j:\lambda_{\min}(S_j)=a_0}
 \lambda_{\max}(P_j V_{\min} P_j|_{\operatorname{ran}P_j}).
$$
This follows from Loewner comparison with the two deterministic perturbation matrices, the fixed spectral-gap eigenvalue expansion in THREE_EXTENSIONS and eta->0. If the coefficient is zero the formula only says o(N^-smin). When all relevant active eigenspaces are annihilated by every slower block and the exact row/whitened matrices preserve the block decomposition, the leading exponent is the first active block's s_l, by applying the individual block theorem and maximizing their required budgets. Without exact separation, subleading cross terms and polarization shifts require additional analysis; a zero slow coefficient alone is not proof of the next power.

For the fixed symmetric disk case with block-preserving spring shape and carrier matrices satisfying the theorem, a tangent-active polarization gives a quartic law, while a purely normal active block with strict margin for the tangent block gives a sextic law. This is not a general assertion about every physical screw or assembly. For Be!=0 the scaled principal matrix is not block diagonal and a diagonal sharp minorant may lose the cross-channel Schur contribution. The genuinely coupled mixed-order sharp arbitrary-layout coefficient remains open; the explicit matrix symbol above supplies its input. Point tangential channels with s<=1 remain outside the bounded-observation theory.
