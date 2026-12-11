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


## 4. Sharp genuinely coupled mixed-order theorem for one row

The block-diagonal restriction of §3 is unnecessary for a common-station screw with a fixed positive port shape. The essential extra ingredient is the spring-work **defect**, not a matrix-valued Mellin minorant (which need not be positive for coupled exponents).

Use the square-carrier, affine-balance and positive-complement hypotheses of THREE_EXTENSIONS and MULTIROW. In physical force coordinates suppose
$$
 R_m=D_m(\Gamma_{\operatorname{sgn}m}+o(1))D_m,\qquad
 D_m=\operatorname{diag}(|m|^{-s_\ell/2}I_\ell),\quad s_\ell>1,
 \quad \Gamma_\pm\succ0 . \tag{4.1}
$$
The groups are fixed physical port subspaces; the two positive Hermitian principal matrices may be fully coupled and unequal. A real mechanical kernel has \(\Gamma_-=\overline{\Gamma_+}\). All inputs are in fixed conjugate port units. Let \(H\succ0\) be the purchased shape, \(S_j=H^{1/2}(T_jD_j^{-1}T_j^*-R_j)H^{1/2}\), where the carrier energy matrix \(D_j\) in this expression is the one in MULTIROW, not the scaling matrix \(D_m\) in (4.1). Let \(a=\min_j\lambda_{\min}(S_j)>0\), \(P_j\) project onto its eigenspace at \(a\) (zero for inactive carriers), and \(E_\ell\) project onto physical group \(\ell\). The continuous optimum is \(B_*=1/a\). Define
$$
 s_*=\min\{s_\ell:\ E_\ell H^{1/2}P_j\ne0\text{ for some }j\},
 \quad E_*=\sum_{s_\ell=s_*}E_\ell,
$$
$$
 V_*=\zeta(s_*)H^{1/2}E_*(\Gamma_++\Gamma_-)E_*H^{1/2},\qquad
 c_*=\max_j\lambda_{\max}(P_j V_*P_j|_{\operatorname{ran}P_j}).
$$
Ignore zero-dimensional eigenspaces in the maximum. Then \(c_*>0\), and the infimum over all placements of at most N common stations and arbitrary positive weights satisfies
$$
 \boxed{\lim_{N\to\infty}N^{s_*}(B_N-B_*)=a^{-2}c_* .} \tag{4.2}
$$
This identifies the first nonzero exponent, even if slower groups exist in the full port space but not in the critical force space. Neither block invariance of S_j nor block preservation by H is assumed. All symbols and target are fixed before N grows. The proof is bilateral, on a prescribed row, with bounded observations; it does not assume every physical screw has this fixed shape.

### 4.1 A force-defect sampling lemma

We give a version usable with several rows. Let R_m be PSD complementary blocks on the allowed force subspaces at each frequency. At noncarrier frequencies assume strictly positive on the allowed subspace (at zero, the affine-balanced one); other carrier moments are zero. At high frequency assume
$$
 R_m=(\mathcal D_m)(\operatorname{diag}_r\Gamma_{r,\operatorname{sgn}m}+o(1))\mathcal D_m
$$
in physical coordinates, with \(\mathcal D_m\) block diagonal in the row and group scalings. All \(\Gamma_{r,\pm}\) are positive definite; within a row the groups may be coupled. The high-frequency order relation is therefore \( (1-\eta)Q_m\preceq R_m\preceq(1+\eta)Q_m\) for all sufficiently large \(|m|\), where \(Q_m=\operatorname{diag}_r D_{rm}\Gamma_{r,\operatorname{sgn}m}D_{rm}\). In whitened force coordinates both sides are congruenced by \(H_r^{1/2}\) on each row; below we denote the whitened symbols by R and Q. The series of their operator norms converge because every exponent exceeds one.

Fix a carrier j and a prescribed whitened carrier force z=(z_r). At station \(\theta_{ri}\) let \(p_{ri}\) denote its whitened force, \(k_{ri}>0\) its purchased stiffness, \(b_r=\sum_i k_{ri}\) its row budget. Assume \(\widehat p(j)=z\) and the other carrier and affine balances as above. Define
$$
 \mu_r(n)=\sum_i(k_{ri}/b_r)e^{-in\theta_{ri}},\quad
 e_{ri}=p_{ri}-(k_{ri}/b_r)e^{ij\theta_{ri}}z_r,\quad
 E=\sum_{ri}\|e_{ri}\|^2/k_{ri},
$$
$$
 F=\sum_{m\ne j}\widehat p(m)^*R_m\widehat p(m).
$$
The spring work is exactly \(\sum_r\|z_r\|^2/b_r+E\), since the error has zero carrier total. Also \(\widehat p_r(m)=z_r\mu_r(m-j)+\widehat e_r(m)\), with \(\|\widehat e_r(m)\|^2\le b_r E_r\) by Cauchy–Schwarz. Suppose the total budget is bounded above, uniformly in the designs.

For each r with \(z_r\ne0\), let \(s_r(z)\) be the smallest group exponent having a nonzero component of \(H_r^{1/2}z_r\). If \(E_{r,s}\) projects onto that exponent group, put
$$
 \gamma_{r,\pm}(z)=
 (E_{r,s}H_r^{1/2}z_r)^*\Gamma_{r,\pm}(E_{r,s}H_r^{1/2}z_r)>0.
$$
Only the matching principal subblock is used in this scalar quadratic form. For any \(\eta>0\), there exists \(T>0\), independent of positions, weights and counts, such that
$$
 (1+\eta)(E+F)\ \ge\
 (1-\eta)\sum_{r:z_r\ne0}\sum_{\pm}
 \frac{\gamma_{r,\pm}(z)}{\Gamma(s_r(z))}
 \int_0^T\frac{u^{s_r(z)-1}}{e^{N_ru}-1}\,du . \tag{4.3}
$$
Here the gamma function in the denominator is not the principal matrix. Constants may depend on the fixed carrier and force, the tail and the upper budget. Zero rows with z_r=0 are omitted.

**Proof.** Put \(v_r(m)=z_r\mu_r(m-j)\). First choose a large frequency cutoff M. At high frequencies, the quadratic inequality for \(v=p-e\), and the above relative order, give
$$
 \sum_{|m|>M}v(m)^*Q_mv(m)
 \le (1+\delta)^2 F+
 C_\delta \,B_{\max} E\sum_{|m|>M}\|Q_m\|.
$$
Take \(\delta\) small, then M large; the coefficient of E can be made arbitrarily small. For each of the finitely many rows with nonzero z_r, \(z_r^*Q_{r,j+n}z_r\sim\gamma_{r,\pm}(z)|n|^{-s_r(z)}\) on the two signs, irrespective of the mixed entries. Increase M so the scalar lower estimates hold with a prescribed small relative loss. The truncated Mellin kernel \(m_{T,s}(n)=\Gamma(s)^{-1}\int_0^T u^{s-1}e^{-nu}du\) is bounded above by \(n^{-s}\), so the sum of the corresponding weighted scalar moments at high frequencies is bounded by this quadratic energy.

For the finite set \(|m|\le M,m\ne j\), positivity on the allowed force space bounds \(\|\widehat p(m)\|^2\le C_m\widehat p(m)^*R_m\widehat p(m)\); at another carrier the force is zero. The same estimate for \(v=p-e\) therefore bounds \(\sum_r\|v_r(m)\|^2\) by \(C(E+F)\). Shrink T so the sum of all finitely many coefficients \(m_{T,s}(|m-j|)\gamma_{r,\pm}/\|z_r\|^2\) is small enough to absorb this cost. This procedure proves that the total weighted moment sum over \(n\ne0\) is at most \((1+\eta)(E+F)\) after choosing tolerances, with the coefficient \(1-\eta\) on the scalar minorant. It is important not to discard the low-frequency modes without this argument. Apply the separate one-sided Hardy inequalities of STAGES_29_44 to the common-station probability measure \(\mu_r\), with \(\mu_r(0)=1\), and integrate from 0 to T. This proves (4.3). In particular the right side per sign is asymptotic to \(\gamma_{r,\pm}\zeta(s_r)N_r^{-s_r}\) as \(N_r\to\infty\), by the change of variable \(N_ru=v\). No Loewner positivity of a matrix Mellin density has been assumed.

The argument also works when other carrier moments are merely restricted to a subspace on which the corresponding R_m is strictly positive. It then bounds the defect for that particular prescribed force, not an arbitrary rectangular continuous minimizer without further analysis.

### 4.2 Lower and upper proof of (4.2)

For one row, choose a unit active force \(z\in\operatorname{ran}P_j\). The exact dual of MULTIROW, congruenced in force units, gives a set of forces with
$$
 E+F\le z^*S_jz-1/B=a-1/B .
$$
Any feasible budget is at least \(1/a\) by translation averaging. We may restrict the lower bound to bounded budgets (the grids below yield such a sequence). Choose z achieving \(c_*\), for which \(s(z)=s_*\). Equation (4.3) proves the count lower bound with coefficient \(c_*\), letting \(\eta\downarrow0\). If the number of distinct stations stays bounded, the integral gives a strictly positive gap, so it cannot be asymptotically optimal. Counts at most N only strengthen the estimate.

For N equally spaced nodes of equal stiffness and N larger than twice the maximum carrier magnitude (and sufficiently large to avoid zero aliases), demodulated constant forces give the exact grid criterion
$$
 B^{-1}I\preceq S_j-\mathcal A_{j,N},\qquad
 \mathcal A_{j,N}=H^{1/2}\sum_{l\ne0}R_{j+lN}H^{1/2}.
$$
Sufficiency follows from the dual; necessity from cyclic translation averaging of forces, or uniqueness of the minimizing quadratic work at fixed demands and averaging by the grid symmetry within each character. The affine balance holds since no nonzero carrier has residue zero. The sum converges in norm. Dominated convergence using (4.1) gives
$$
 \|\mathcal A_{j,N}\|=O(N^{-s_{\min}}),\quad
 P_j\mathcal A_{j,N}P_j=N^{-s_*}P_j V_*P_j+o(N^{-s_*}),
$$
where \(s_{\min}\) is the smallest exponent in the full port space. The second statement uses the exact vanishing of all slower physical components on the active subspaces. On positive and negative aliases the leading mixed sign-odd entries cancel if they are conjugate purely imaginary; no such cancellation is required in the proof.

A plain \(O(\|\mathcal A\|^2)\) eigenvalue estimate is insufficient when active exponents are large. Instead use positivity:
$$
 \|\mathcal A P\|^2\le\|\mathcal A\|\|P\mathcal A P\|
 =O(N^{-s_{\min}-s_*}).
$$
Eliminate the complementary eigenspace of S_j with its fixed positive gap above a, or use the Rayleigh quotient and complete the square. The shift of its lowest active eigenvalue is \(-\lambda_{\max}(P_j\mathcal A P_j)+O(\|\mathcal A P_j\|^2)\), with constants depending on the fixed gap. Thus the grid has reciprocal budget \(a-c_*N^{-s_*}+o(N^{-s_*})\); inactive carriers retain their margin. Taking its reciprocal and matching the lower bound proves (4.2). If N is allowed to include coincident sites, combine their weights; this never weakens the bound for at most N.

**Mechanical consequence.** A fast normal critical polarization remains sextic even when the full matrix has quartic tangent tails, a nonzero quintic mixed block, and non-block-diagonal finite-frequency matrices. The mixed terms do not enter the leading pure-fast coefficient via their high-frequency Schur complement. Such a Schur coefficient would permit independent high-frequency force changes without paying their spring-work defect, which is not the purchased-shape design problem. A nonzero slow component of any active force instead selects the slowest such power. The critical force is \(H^{1/2}z\), not the raw displacement eigenvector nor a single eigenvector of the principal compliance.

## 5. Several prescribed vector rows: sharp dual-weighted allocation

Use the separated-row scaled principal assumption of §4.1, with any number R of prescribed rows, arbitrary fixed \(H_r\succ0\), and square invertible **joint** carrier matrices in the concatenated port space. Retain the positive complement and affine balance assumptions. Whiten all forces with the block diagonal \(H^{1/2}\). Put
$$
 S_j=H^{1/2}(T_jD_j^{-1}T_j^*-R_j)H^{1/2},\quad
 X(x)=\operatorname{diag}_r x_r I_r,\quad x_r=1/b_r .
$$
Assume \(S_j\succ0\) for every j. The continuous problem is exactly
$$
 K_*=\min_{x>0}\{\sum_r x_r^{-1}:S_j-X(x)\succeq0\ \forall j\}. \tag{5.1}
$$
As in MULTIROW it is strictly convex, coercive on its bounded feasible domain, and strictly feasible (choose all x small). Hence it has a unique interior optimum \(x^*\). Let \(P_j\) project onto \(\ker(S_j-X(x^*))\). Let \(\mathcal Y\) consist of all Hermitian PSD matrices \(Y_j=P_jY_jP_j\) satisfying the row stationarity equations
$$
 \sum_j\operatorname{tr} (Y_j)_{rr}=(b_r^*)^2 . \tag{5.2}
$$
These are the KKT multipliers of (5.1): differentiate \(\sum1/x_r+\sum\operatorname{tr}Y_j(X-S_j)\) and use complementarity. Slater gives existence, and the fixed total trace in (5.2) gives compactness. Real physical conjugate sectors can equivalently use conjugate multipliers.

Let \(s_*\) be the smallest physical group exponent present in any \(H^{1/2}P_j\), over all rows. For row r put
$$
 V_r=\zeta(s_*) H_r^{1/2}E_{r,*}(\Gamma_{r,+}+\Gamma_{r,-})E_{r,*}H_r^{1/2},
$$
zero if that row has no such exponent. For a vector of positive count fractions \(\alpha_r\), \(\sum\alpha_r=1\), define
$$
 \mathcal C(\alpha)=
 \max_{Y\in\mathcal Y}\sum_r
 \frac{\sum_j\operatorname{tr}((Y_j)_{rr}V_r)}{\alpha_r^{s_*}} . \tag{5.3}
$$
Then the exact coefficient for fixed limiting fractions is \(\mathcal C(\alpha)\). For the unconstrained total count, the exact scaled excess is
$$
 \boxed{\lim_{N\to\infty}N^{s_*}(K_N-K_*)=
 \inf_{\alpha_r>0,\ \sum\alpha_r=1}\mathcal C(\alpha).} \tag{5.4}
$$
An infimum equal to zero proves only \(o(N^{-s_*})\). In contrast to the one-row result, a slow direction in an active kernel may have zero weight in *all* optimal multipliers, so this formula need not identify the first nonzero power. For a positive value it is the sharp leading power. Fixed positive fractions avoid ambiguity about zero count rows. No global free transverse placement is claimed.

**Lower bound.** A feasible discrete design has continuously feasible row budgets by translation averaging. Along a near-optimal sequence their inverse budgets converge to \(x^*\) by strict convexity and compactness on bounded-cost sets. For each fixed \(Y\in\mathcal Y\), decompose each Y_j into a finite sum of rank-one terms \(zz^*\) with z in its active kernel. The exact dual gives, for each such force z,
$$
 E_z+F_z\le z^*(X(x^*)-X(x))z .
$$
Sum these inequalities and use (5.2) and convexity of \(f(x)=\sum1/x_r\):
$$
 K-K_*\ge \sum_r (b_r^*)^2(x_r^*-x_r)
 \ge \sum_z(E_z+F_z).
$$
Apply (4.3) to each z. For each row the contributions of exponent \(s_*\) sum to the numerator of (5.3), by the rank-one decomposition; faster nonnegative contributions can be discarded. At a positive limiting fraction multiply by \(N^{s_*}\) and pass to the limit. At zero fraction a positive numerator gives an infinite scaled cost (also if the count remains bounded). A zero numerator contributes zero to this lower estimate. The argument holds separately for every fixed Y, so taking its maximum requires no uniform choice of T in Y. A subsequence of count fractions exists; if their sum is below one, unused stations can be assigned to increase fractions, which only reduces the bound. The boundary extension at zeros uses the conventions \(c/0=\infty\) for c>0 and \(0/0=0\). If no Y puts positive weight on a zero row, mixing the boundary fraction with a strictly positive fraction approximates its objective uniformly in Y, by compactness and the exact zero numerators. Thus the lower bound is at least the infimum in (5.4).

**Upper bound.** Fix positive fractions and use independently shifted equal grids with \(N_r/N\to\alpha_r\). For arbitrary joint demands choose carrier forces as in MULTIROW. Different carriers have disjoint residues on each row for large N. At high aliases the actual full R_m is bounded above by \((1+\eta_N)\operatorname{diag}_r Q_{rm}\) with \(\eta_N\to0\), so it suffices to subtract from each S_j the block diagonal PSD alias matrix \(A_{j,N}\) obtained by summing these row principal majorants over nonzero aliases. At the carrier moments the original R_j is used exactly. Affine balance is automatic. Then
$$
 \|A_{j,N}\|=O(N^{-s_{\min}}),\quad
 P_j A_{j,N}P_j=N^{-s_*}P_j W(\alpha)P_j+o(N^{-s_*}),
 \quad W(\alpha)=\operatorname{diag}_r(\alpha_r^{-s_*}V_r).
$$
Use budgets \(x=x^*-N^{-s_*}h\) for a fixed real vector h. The sufficient compressed tangent conditions are
$$
 P_j\big(X(h)-W(\alpha)\big)P_j\succ0
 \quad\text{on every nonzero active kernel}.
$$
Indeed inactive complementary blocks keep a positive gap, and the cross-Schur correction is \(o(N^{-s_*})\): the alias part obeys the positive-matrix estimate of §4.2 and \(X(h)\) is fixed. Consequently \(S_j-X(x)-A_{j,N}\succeq0\) for large N. The cost is \(K_*+N^{-s_*}\sum_r(b_r^*)^2h_r+o(N^{-s_*})\). The finite tangent SDP with non-strict inequalities has Slater (large positive h), is bounded below by (5.2), and its dual is exactly the maximum in (5.3). An arbitrarily near-optimal h can be made strict by adding a small common positive constant. This proves the upper bound without requiring the tangent optimizer to exist. Then infimize over positive fractions. Each fixed fraction construction is sufficient for the limsup; no uniform remainder as fractions vanish is asserted.

### 5.1 Explicit cases and mechanical interpretation

If the principal blocks at one common exponent are \(\Gamma_{r,+}=\Gamma_{r,-}=\gamma_r H_r^{-1}\), then \(V_r=2\zeta(s_*)\gamma_r I_r\). The maximum in (5.3) is independent of Y by (5.2); the fourth-root allocation for s=3 and its general 1/(s+1) counterpart are recovered. More generally, if the optimal multiplier is unique, set \(c_r=\sum_j\operatorname{tr}((Y_j)_{rr}V_r)\). For \(c_r>0\) the exact allocation is proportional to \(c_r^{1/(s_*+1)}\), with value \((\sum_r c_r^{1/(s_*+1)})^{s_*+1}\); zero coefficients receive zero limiting fraction. This last statement concerns the infimum at the leading scale only, and does not say the corresponding rows can be removed.

In fact the infimum in (5.4) also has a closed finite-dimensional dual expression without uniqueness:
$$
 \boxed{\max_{Y\in\mathcal Y}
 \left(\sum_r \left[\sum_j\operatorname{tr}((Y_j)_{rr}V_r)\right]^{1/(s_*+1)}\right)^{s_*+1}.} \tag{5.5}
$$
To justify minimax, restrict \(\alpha_r\ge\epsilon\), where the objective is continuous convex in \(\alpha\) and affine in Y on compact convex sets, and use finite-dimensional convex minimax (or the epigraph supporting-hyperplane theorem). As \(\epsilon\downarrow0\), the constrained minima for fixed Y converge uniformly to the explicit unconstrained expression: mix its optimal nonnegative allocation with the uniform vector with weight \(R\epsilon\); its cost grows by at most \((1-R\epsilon)^{-s_*}\). The values are bounded uniformly on compact \(\mathcal Y\). Thus one can pass the maximum through this limit, proving (5.5). At a positive interior saddle point the count fractions are the above powers of the saddle multiplier's row coefficients. If there are multiple active spectral mechanisms, the worst multiplier is chosen jointly with the allocation; optimizing each mechanism separately and adding its cost is generally wrong.

## 6. Finite interior strip with fixed disk footprints

Here is a transfer of the full-plane principal symbol of §2 to a specific finite-domain setting. Consider homogeneous isotropic parallel periodic facets with uncoupled linear membrane and Kirchhoff–Love bending elastic work before adding connectors; fixed axial prestress enters the bending symbol at lower order. Use free longitudinal edges or fixed homogeneous clamped edges, and assume all uniform disk observations have a fixed radius a>0 and their entire closed disks are separated from those edges by a positive distance. The longitudinal period exceeds 2a. Distinct prescribed rows have fixed distinct transverse centers. This is the distributed averaging model, not actual holes or exclusion of overlapping footprints.

For a fixed large |q| the interior strip Green block is the full-plane partial Fourier Green block plus a homogeneous boundary correction. For membrane the partial Fourier homogeneous solutions are polynomials of degree at most one in Qy times exp(±Qy), obtained from the repeated roots of the constant-coefficient isotropic Lamé system; for bending they are the two decay roots and their confluent divided difference, as in GREEN_FUNCTION. In derivative-scaled boundary coordinates the limiting half-line boundary systems are invertible: a decaying homogeneous field satisfying zero free traction/moment/shear or zero clamped data has zero elastic work by integration by parts, hence is zero. The opposite boundary blocks tend exponentially to zero, with at most polynomial factors in Q, so the scaled full boundary system has a uniformly bounded inverse for large Q. A lower-order fixed prestress perturbation changes its coefficients continuously by O(Q^-2). The residual produced by a full-plane source separated from either boundary, and its propagated correction at a separated observation, are therefore bounded by C Q^p exp(-cQ delta) for some fixed p,c>0 and positive separation delta, including the finitely many derivatives in the eccentric observations. Disk integration preserves this bound since the entire disks are interior. Negative-mode projection affects only the finite carrier set. Thus the principal congruence-scaled limit on each row is exactly the matrix in §2 times the Fourier normalization 1/L and the appropriate powers of L/(2pi).

For distinct transverse centers with difference d, the full-plane cross-row integral has the additional factor exp(iQvd) after setting transverse frequency eta=Qv. In the disk multiplier squared the nonoscillating part tends to zero for d!=0 by the Riemann–Lebesgue lemma on an integrable amplitude. The oscillating part has phases \(vd\pm2a\sqrt{1+v^2}\). On any compact interval their derivatives vanish at at most one point unless d=0 and a=0 (excluded). Delete arbitrarily small neighborhoods of these points and the far tails; on the remaining intervals change variables in the phase and apply the same lemma. The deleted integrals are uniformly small by integrability. This includes |d|=2a, where a stationary limit may occur only at infinity. Therefore the scaled cross-row blocks tend to zero even if idealized footprint supports overlap. Together with the boundary estimate, this verifies the separated-row scaled symbol hypothesis of §5 for this interior strip model. For facets shared between rows, sum their contributions in common physical coordinates; for facets not shared there is no cross-row block. Nonparallel folds, corner states with prestress coupling, edge-truncated footprints and varying radii require their own proof. Low-mode rank and positivity, full joint carrier rank and continuous stability still must be checked for the actual structure.

For the physical disk symbol, write \(G_t,G_n\) for the tangent and normal principal diagonal blocks of §2 in the periodic |m| normalization. Its longitudinal-normal principal off-diagonal is in general nonzero and purely imaginary sign-odd. Equations (4.2) and (5.3) use \(2\zeta(4)G_t\) on the physical tangent component of the active forces if present, or \(2\zeta(6)G_n\) on a purely normal active space. The zeta constants are \(\zeta(4)=\pi^4/90\), \(\zeta(6)=\pi^6/945\). The finite-frequency coupling can change which physical group is active; no assertion that tangential and normal modes themselves decouple is made. At fixed footprint and N->infty, overlapping longitudinal disks are allowed mathematically. A physical minimum spacing caps N for fixed a, so these exponents cannot directly describe that different admissible design class.

## 7. Scope of the completion

Sections 4–6 close the genuinely coupled principal-tail problem for common-station prescribed vector rows under the stated square-carrier and coercivity conditions, including arbitrary longitudinal nodes and positive weights. They remove the artificial principal block-separation condition *within* a row. They do not close free transverse vector placement, independent port orientations per station, the non-square mixed-power problem, unilateral vector contact, or joint vanishing footprint/count limits. The multirow formula may have zero sensitivity at its first candidate scale, and then a further asymptotic analysis is needed. These are analytical statements for ideal linear elastic port observations; a physical validation or a novelty claim relative to all published work is not supplied.
