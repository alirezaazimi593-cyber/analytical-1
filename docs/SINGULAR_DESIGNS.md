# Singular design limits: nonunique budgets, unused rows, and competing modes

## 1. Rectangular vector rows with nonunique or boundary continuous optima

Use the prescribed-row setting of RECTANGULAR_MIXED §§4,8, with its fixed shapes, scaled positive separated principal symbols, full column rank rectangular carriers and low-frequency restricted force-space positivity. No unique or strictly positive optimal budget is required here. Retain strict continuous feasibility at some finite positive budget for all carrier constraints. Let s=min of all physical exponents in the system (a fixed universal scale); define V_r using that s as in §5 of RECTANGULAR_MIXED, zero if absent. The target and all data are fixed.

Use the purchased budget b>=0 and K(b)=diag_r b_r I_r in whitened port coordinates. Define
$$
 U_j(b)=K(b)^{1/2}(I+K(b)^{1/2}R_jK(b)^{1/2})^{-1}K(b)^{1/2}
 =(I+K(b)R_j)^{-1}K(b).
$$
This is well-defined at zero budgets, continuous and analytic locally even across a boundary point (the inverse exists there and remains invertible in an open neighborhood). The original primal continuous stability constraints are
$$
 F_j(b)=T_j^*U_j(b)T_j-D_j\succeq0.
$$
At positive b this is precisely the previous inverse-compliance formula. For zero rows the dual allows zero forces only there; the same formula follows by deleting such rows or continuity in the primal minimum. Affine force balance remains at the zero harmonic; no negative carrier has j=0. Matrix concavity in b follows from minimizing the affine-in-b positive-complement energy, as in §8. Therefore the nonempty continuous optimal set O at cost K_* is a compact convex set; all its members have bounded cost. We make no assumption that the eigenvalue kernels have constant dimension across O.

For each b^0 in O put
$$
 Z_j=U_j(b^0)T_j,\quad G_j=T_j-R_j Z_j,\quad Z_j=K(b^0)G_j,\quad
 P_j=\operatorname{proj}\ker F_j(b^0).
$$
The derivative \(\partial_{b_r}F_j=G_{jr}^*G_{jr}\) holds also at b_r=0, by differentiating \(U=(I+KR)^{-1}K\): \(dU=(I+KR)^{-1}(dK)(I+RK)^{-1}\). Define the compact multiplier set
$$
 \mathcal Y(b^0)=\left\{Y_j\succeq0,\ Y_j=P_jY_jP_j:
 \sum_j\operatorname{tr}(Y_jG_{jr}^*G_{jr})=
 1\ (b_r^0>0),\
 \sum_j\operatorname{tr}(Y_jG_{jr}^*G_{jr})\le1\ (b_r^0=0)\right\}.
$$
Existence is finite convex Slater duality including b>=0. The matrices G_j=(I+R_jK)^-1 T_j are injective, so summing the row inequalities bounds the total trace of Y. Let
$$
 c_r(b^0,Y)=\sum_j\operatorname{tr}(Y_j Z_{jr}^*V_r Z_{jr}),\quad
 C(b^0)=\max_{Y\in\mathcal Y(b^0)}
 \left(\sum_r c_r(b^0,Y)^{1/(s+1)}\right)^{s+1}.
$$
Then the sharp law at the universal slow scale is
$$
 \boxed{\lim_{N\to\infty}N^s(K_N-K_*)=\inf_{b^0\in O}C(b^0).} \tag{1}
$$
The infimum is attained: if the right side is positive or zero, a subsequence of near-optimal discrete budgets tends to an optimal b^0, and the lower proof below gives C(b^0) no greater than that right side. A zero coefficient is only an o(N^-s) result. No claim of a uniform next exponent across O is made.

**Lower bound.** Continuous averaging implies any feasible discrete row budget is continuously feasible. The upper grids below provide cost K_*+O(N^-s), so take a near-optimal subsequence b_N->b^0 in O and limiting count fractions. For a fixed active amplitude a, the identity of §8 holds verbatim at boundary budgets with z_*=Z_ja, g_*=G_ja, z_*r=b_r^0 g_*r, since \(T_j^*z_*=D_ja\) and \(g_*+R_jz_*=T_ja\). In particular it does not use 1/b_r^0. For a row without installed nodes the sums of spring work and force defect there are zero; its force is zero. For each fixed Y decompose into finitely many active a a^*. Sum (8.3); the right side is at most K_N-K_* because the row weights are 1 on positive b^0 and <=1 on its zero rows (where b_N-b^0>=0). The force-defect lemma on rows with b_r^0>0 bounds the corresponding scalar moments. To see why dropping a vanishing-budget row is legitimate, first bound the full high-frequency v=p-error by the full separated principal PSD work plus the total defect, then drop nonnegative row work in that principal matrix. At low frequencies use the full restricted force estimate; only coefficients of retained rows need minorants. This avoids dividing by a vanishing b_N. The limiting contribution on any omitted row is zero since Z_*r=0. On retained rows the scalar coefficients converge by b_N->b^0. The same finite-demand lower bound and zero-fraction argument as §8 then give liminf>=C(b^0), hence >=inf_O C.

**Upper bound.** Fix b^0 and positive limiting count fractions. Use grid majorant A_{j,N} as in §5 and replace R_j by R_j+A_{j,N} in U_j. At b^0 the alias loss is PSD and equals
$$
 Z_j^*A^{1/2}(I+A^{1/2}U_j(b^0)A^{1/2})^{-1}A^{1/2}Z_j.
$$
This resolvent identity follows from the inverse of I+KR and remains valid at zero K by continuity. The loss is N^-s Z_j^*W(alpha) Z_j+o(N^-s) in norm, since s is the universal minimum. Perturb budgets by b=b^0+N^-s h with h_r>=0 at b_r^0=0. The tangent problem is to minimize sum h_r subject to
$$
 P_j\left(\sum h_rG_{jr}^*G_{jr}-Z_j^*W(\alpha)Z_j\right)P_j\succeq0 .
$$
It has a strict feasible direction with positive entries on zero rows: choose h a large multiple of bbar-b^0, where bbar>0 is a strictly feasible continuous budget. Matrix concavity implies \(P_j dF_j(b^0)[bbar-b^0]P_j\succeq P_j F_j(bbar)P_j\succ0\). Its dual is precisely max_Y sum c_r/alpha_r^s, with the <=1 condition on zero rows from h_r>=0. Any nearly optimal h may be made strict by adding a small multiple of this direction. The complementary finite spectral blocks of F_j(b^0) have positive gaps for this fixed b^0, and Schur errors are O(N^-2s), so the full grid constraints hold. If a corrected budget remains zero simply omit that row's grid. The fixed positive fractions bound the cost, and infimizing fractions with the minimax proof of §5.1, then b^0, proves the limsup. This proof does not interchange limits uniformly across changing active ranks.

## 2. A sharp next exponent from curvature when first-order sensitivity vanishes

There is no universal rule that the next exponent is the next physical symbol power. Here is a realizable abstract periodic target pencil counterexample, with a complete global coefficient. It is not a numerical physical steel section.

Use two prescribed rows; row 1 has a fast and a slow channel, row 2 a fast channel. Work in whitened coordinates H=I and order ports (fast1, fast2, slow1). At two carrier pairs ±1,±2 take
$$
 S_1=\begin{pmatrix}2&-1&0\\-1&2&0\\0&0&3\end{pmatrix},
 \quad S_2=\operatorname{diag}(3,3,1),\quad
 X=\operatorname{diag}(x_1,x_2,x_1).
$$
Take positive diagonal complementary blocks with exact tails gamma_f |m|^-t for both fast channels and gamma_s |m|^-s for the slow channel at all sufficiently high frequencies; choose every noncarrier low block SPD. Assume t>2s>2, and no affine modes in this synthetic example. One can realize the data as a Hilbert energy space with an independent positive unit-energy coordinate vector at each harmonic and observation R_m^{1/2}, whose sum of squared operator norms is finite. At the negative carriers add independent amplitudes with T_j=I and energy D_j=(S_j+R_j)^-1. Conjugate sectors give a real system. Thus these are admissible data of the abstract theorem.

The continuous optimum is x_1=x_2=1, K_*=2: S_1 imposes (2-x_1)(2-x_2)>=1 and positive diagonals, implying x_1+x_2<=2 by AM-GM. Then 1/x_1+1/x_2>=2 with equality only at (1,1). S_2 additionally imposes x_1<=1. The active kernel of S_1-X is the equal fast vector; that of S_2-X is the slow row1 direction. Stationarity in x_2 fixes the weight on the fast kernel, which already supplies the entire x_1 stationarity, hence the slow kernel has multiplier zero. The first-scale N^-s coefficient in the previous theorem vanishes.

For any discrete feasible design apply the slow-force one-carrier dual and force-defect sampling to the active slow direction of S_2. This gives
$$
 \delta=1-x_1\ge (c_s-o(1))N_1^{-s},\quad c_s=2\zeta(s)\gamma_s.
$$
The other continuous inequality implies \(x_2\le 2-1/(1+\delta)\). Therefore
$$
 K_N\ge \frac1{1-\delta}+\frac{1+\delta}{1+2\delta}
 =2+\frac{3\delta^2}{(1-\delta)(1+2\delta)} .
$$
For a near-optimal sequence delta->0, and N_1<=N, so liminf N^{2s}(K_N-2)>=3 c_s².

For the upper construction choose N_2=floor(N^rho) with 2s/t<rho<1 and N_1=N-N_2. Uniform grids have slow row1 alias \(\delta_s=c_s N_1^{-s}(1+o(1))\) at carrier 2. Fast aliases on both rows and both carriers are o(N^-2s). Choose x_1=1-delta_s, x_2=2-1/(1+delta_s), then decrease both by a common positive o(N^-2s) that dominates all fast aliases (the slack of other carrier blocks is bounded away from zero). The slow row1 alias at carrier 1 is O(N^-s) and fits its strict margin there. At carrier 2 the slow constraint is satisfied exactly before the decrease. Diagonal alias majorants certify all joint demands. The added cost of the common decrease is o(N^-2s). This proves
$$
 \boxed{\lim N^{2s}(K_N-2)=3[2\zeta(s)\gamma_s]^2,\qquad N_1/N\to1}
$$
for leading optimal sequences (the lower bound is strict if the fraction is bounded below one). Here the exponent 2s comes from curvature of the feasible continuous boundary, not a port exponent. This explicitly resolves one nontrivial zero-sensitivity class and demonstrates why no universal next-power selection from port exponents alone is valid. For general geometry higher-order tangent problems or active-rank changes are still needed.

## 3. Uniform closing spectral gaps: matrix law instead of a single polarization

Use the one-row square-carrier setting of RECTANGULAR_MIXED §§4,9 with a fixed finite set of carriers and uniform bounds on S_j,H and inverses, on a=min lambda_min S_j>0, on the restricted low-frequency complementary force coercivity, and uniform scaled principal convergence and positivity. The parameter may vary with N and there is **no required gap within or between the finite carrier matrices**. Assume the sign-sum principal matrix is block diagonal in exponent groups:
$$
 \Gamma_++\Gamma_-=2\operatorname{diag}_l G_l .
$$
This includes the imaginary sign-odd disk mixed block. Let
$$
 A_N=2H^{1/2}\operatorname{diag}_l(\zeta(s_l)N^{-s_l}G_l)H^{1/2},
 \quad \lambda_N(t)=\min_j\lambda_{\min}(S_j-t A_N).
$$
The same uniform proof as §9 of RECTANGULAR_MIXED, applied to *every* unit carrier force z (not just the active ones), bounds the force defect by the principal paired scalar moments of that force. It uses no active spectral gap. For every small fixed eta>0 and all sufficiently large N uniformly in the parameters, any feasible budget B obeys \(S_j-B^{-1}I\succeq(1-\eta)A_N\) for each carrier. On the grid the actual alias block lies between (1-eta)A_N and (1+eta)A_N by uniform scaled relative convergence, sign pairing and the finite carrier shift. For N large the lambda values are positive since a is bounded below. Thus the exact arbitrary-layout optimum has the matrix squeeze
$$
 \boxed{\lambda_N(1-\eta)^{-1}\le B_N\le\lambda_N(1+\eta)^{-1}.} \tag{2}
$$
It implies \(B_N=\lambda_N(1)^{-1}+o(N^{-s_{\min}})\) uniformly, by the Lipschitz bound for least eigenvalues and \(\|A_N\|=O(N^{-s_{\min}})\). Equation (2), not a scalar active-eigenvector perturbation, is the stronger finite-tolerance result. It remains meaningful when eigenvalues coincide. It does not in general give a relative remainder at a smaller scale if a slow inactive direction approaches the exact stability threshold; one cannot divide the additive error by an arbitrarily small predicted loss.

Suppose a finite cluster of carrier eigenvectors has excess over a of order N^-smin, with all other eigenvalues separated by a fixed gap. Along a convergent cluster sequence, identify each cluster via an orthonormal basis P_{j,N}; assume
$$
 N^{s_{\min}}P_{j,N}^*(S_j-aI)P_{j,N}\to D_j^c,\qquad
 N^{s_{\min}}P_{j,N}^*A_NP_{j,N}\to V_j^c .
$$
At least one cluster has a zero excess eigenvalue. Eliminating the separated complement has O(N^-2smin) error, uniformly, because the cross block norm is O(N^-smin). If a->a_0, (2) proves
$$
 \boxed{\lim N^{s_{\min}}(B_N-a^{-1})
 =a_0^{-2}\max_j\lambda_{\max}(V_j^c-D_j^c).}
$$
This is a sharp critical-cluster law, allowing changing mode identity and mixed polarization. For a two-dimensional real symmetric cluster the larger eigenvalue is
$$
 \tfrac12\left(M_{11}+M_{22}+\sqrt{(M_{11}-M_{22})^2+4|M_{12}|^2}\right),
 \quad M=V^c-D^c .
$$
No single-mode approximation is needed. The finite-cluster hypothesis may include all carrier directions, in which case there is no Schur elimination. The assumptions still exclude closing gaps in the *positive elastic complement*, which would invalidate the uniform force-space bounds; that is a different singular problem.

## 4. Scope

Sections 1–3 establish the boundary/nonunique budget law at the universal principal scale, an explicit sharp curvature-induced next exponent, and a uniform carrier-cluster matrix law. They do not solve every higher-order degenerate multirow design or every closing complementary gap. The abstract curvature example is independent of the physical four-angle benchmark.

## Higher-order continuation

HIGHER_ORDER_DESIGN proves that under the paired-sign symbol and other stated hypotheses, a finite effective matrix design determines the first nonzero leading term even when the first-scale sensitivity of this file vanishes. Its §6 gives a fractional 4s/3 mechanism distinct from the curvature 2s example here. Its §8 extends comparison to finite soft modes retained explicitly rather than inverted as part of the positive complement. No all-order free-transverse equivalence or unconditional joint threshold law is implied.
