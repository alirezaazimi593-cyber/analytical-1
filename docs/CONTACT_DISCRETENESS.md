# Sharp discreteness with active surface contact at fixed target

## Scope and result

Use the identical, co-located periodic Kirchhoff–Love strips of CONTACT_AFFINE.md and FIVE_STEPS.md, with prescribed prestress, scalar bilateral opening springs and frictionless initially touching unilateral surface constraint. Relative affine opening and tilt are retained. Let the allowed spring strip be the closed interval [epsilon,o-epsilon] with strictly positive fixed clearance and distinct endpoints. Assume the isolated simple even fundamental transverse shape and the two strict onset inequalities in FIVE_STEPS.md. All constants below can depend on the geometry, clearance and the fixed positive load increment d. No limit uniform in d or clearance is asserted.

For sufficiently small d>0 the critical load of two uniform symmetric rows is sigma0+d for a unique small positive line stiffness Lambda. Then the infimum over arbitrary nonnegative finite stiffness measures is K*=2L Lambda, and over all placements of at most N scalar springs, with positive weights and no minimum separation,
$$
 K_N=K_*+\frac{16L^4\Lambda^2H_I}{D_rN^3}+o(N^{-3}),\qquad
 H_I=\frac{\zeta(3)}{16\pi^3},\quad D_r=D_s/2.
$$
Every leading-order optimal sequence has asymptotically half its sites assigned to each nearer extreme permitted row. No uniqueness at finite N or for the continuous longitudinal measure is claimed. This is a proof for fixed positive clearance and the near-onset surface model, not for edge screws, changing prestress or mixed vector channels.

## 1. Continuous optimum and the contact-free bands

The global minimizers for two uniform rows exist, converge in C^1 modulo phase and normalization to g0=Delta0+F(y)cos(qx), and have exact sheet/half-period symmetry, by CONTACT_AFFINE and FIVE_STEPS. Their row norm is bounded away from zero. The first load as a function of Lambda is continuous (concavity, finite in the positive interval) and strictly increasing there: for Lambda2>Lambda1, test the Lambda2 minimizer at Lambda1, obtaining an increase at least (Lambda2-Lambda1)T[u2]/G[u2], uniformly positive per unit stiffness near onset. Its range contains an onset interval by the positive first derivative. Fix d in that interval.

Let u be any such critical field, g its gap, and u_tau its translation by phase tau. Use normalized phase theta=2pi x/L, average in tau with d tau/(2pi), and set psi(y)=average_theta g(theta,y)^2. At either extreme permitted row psi=psi*>0 by the symmetry. In C^1, psi tends to Delta0^2+F^2/2 under the reference normalization. The limiting derivative is strictly negative near the left endpoint and strictly positive near the right; there is a strict value gap on the compact middle interval. These properties persist, giving
$$
 \psi_*- \psi(y)\ge c\,\ell(y),\quad
 \ell(y)=\min(y-\epsilon,o-\epsilon-y)
$$
for some c>0. Testing all u_tau on any feasible measure yields K psi* >= K* psi*, hence global continuous optimality and support only on those two rows for any continuous optimum.

Also Delta0>|Delta_epsilon|, so the base gap on both rows is strictly positive for every theta. By uniform convergence choose two disjoint fixed transverse bands about the rows, strictly inside both plates and the overlap, on which g_tau>=eta>0 for every phase. Choose the bands narrower if needed to make the unconnected target form Q=B-(sigma0+d)G coercive on the space V of pairs of H^2 fields supported in the bands (zero displacement and normal slope on their transverse boundaries). This follows by transverse Poincare on each field's longitudinal derivative, absorbing prestress in the positive bending form. V contains arbitrary smooth row traces, independently on the two rows at every harmonic. Its norm is Q[v]^(1/2). On V there is no contact pressure; stationarity reads Q(u_tau,v)=-<p*_tau,Cv>, with p*_tau the row force measure b g_tau dtheta/(2pi) on each row, b=L Lambda. The gap is positive on the bands so a sufficiently small V ball about u_tau consists of admissible fields.

The row compliance R^V_m in this norm is diagonal positive for all m, including zero. Its high-frequency limit is |m|^3 R^V_m -> gamma I, gamma=L^2/(32pi^3 D_r). Indeed the band problem has the same constant-coefficient plate equation, now with clamped transverse endpoints a fixed positive distance from each row. The unloaded scaled infinite-line fundamental solution is (1+|k||y-z|)exp(-|k||y-z|)/(4D_s|k|^3). Scaling and a Neumann series in the O(k^-2) prestress term give the same principal diagonal; the boundary corrections decay exponentially (a polynomial factor times exp(-c|k|distance) suffices), by the decaying homogeneous solutions at the two endpoints. The relative trace adds the two sheets and periodic synthesis divides by L. This argument uses the same separated-boundary principal symbol as MULTIROW, but no inverse on a contact cone. The two bands have disjoint supports.

## 2. Sharp lower bound for arbitrary locations

Let a feasible N-site design have weights k_i, stations X_i=(theta_i,y_i), and excess Delta=sum k_i-K*. Write C_N for evaluation on its sites and g_i(tau)=g_tau(X_i). We only need sequences Delta=O(N^-3) by the upper construction below. Define
$$
 D_\tau=\sum_i k_i |g_i(\tau)|^2-K_*\psi_* \quad\hbox{with the second term replaced by }S_*[u_\tau].
$$
Here S_*[u_tau]=K*psi* exactly, since the rows are uniform. Each D_tau>=0 by feasibility and
$$
 \overline{D_\tau}=\psi_*\Delta-\sum_i k_i(\psi_*-\psi(y_i)).
$$
The D_tau are uniformly Lipschitz (bounded total stiffness and fixed C^1 gap), so their nonnegative average tending to zero implies sup D_tau ->0.

For v in V the designed target energy at u_tau+v is exactly
$$
 D_\tau+2\ell_\tau(v)+A_N[v],\qquad
 \ell_\tau(v)=\sum k_i g_i(\tau)Cv(X_i)-\langle p^*_\tau,Cv\rangle,
 \quad A_N=Q|_V+S_N|_V.
$$
A_N is uniformly coercive and bounded in V by the H^2 point trace and bounded total stiffness. Because a fixed small V ball is feasible about every u_tau, testing in the negative Riesz direction of ell_tau shows sup ||ell_tau|| ->0: if it were >=c>0, a fixed sufficiently small step gives a fixed negative reduction contradicting sup D_tau->0. Hence the unconstrained minimizer v_tau=-A_N^-1 ell_tau lies in the feasible ball, uniformly in tau for large N. Define p_i(tau)=k_i(g_i(tau)+Cv_tau(X_i)). Its equilibrium on V is Q v_tau=C^*(p*_tau-p_tau). Completing the square gives the exact averaged inequality
$$
 \psi_*\Delta\ge
 \sum k_i(\psi_*-\psi(y_i))
 +\overline{\sum |p_i-k_i g_i|^2/k_i}
 +\overline{\|p_\tau-p^*_\tau\|_{R^V}^2}. \tag{1}
$$
Here the last norm means the dual norm of the observation load in V, including arbitrary sites. Thus the pressure has been removed from the lower-bound test without altering contact feasibility. No assumption of longitudinal periodicity of the competing springs was used.

Move the forces, not the design, to the nearer extreme permitted row. From (1), sum k_i ell_i=O(Delta). For alpha in (1/2,1), H^2 -> C^{0,alpha} and Cauchy–Schwarz in the weighted site sum give
$$
 \left(\overline{\|\widetilde p_\tau-p_\tau\|_{R^V}^2}\right)^{1/2}
 \le C\left(\sum k_i\ell_i^\alpha+
 (\overline{\sum|p_i-k_i g_i|^2/k_i})^{1/2}
 (\sum k_i\ell_i^{2\alpha})^{1/2}\right)
 =O(\Delta^\alpha+\Delta).
$$
Use bounded total stiffness, concavity of x^alpha and bounded ell_i to obtain the last equality. This is o(N^-3/2). Squaring after the triangle inequality in L^2_tau(V') yields
$$
 \overline{\|\widetilde p_\tau-p^*_\tau\|_{R^V}^2}
 \le\psi_*\Delta+o(N^{-3}). \tag{2}
$$

For each phase harmonic j take the coefficient of e^{-ij tau} in the moved forces; denote its longitudinal moments on row r by P_{rj}(m). Parseval applied to (2) gives a sum of nonnegative energies over j,m. The reference force coefficient at j has only spatial harmonic m=j, with moment b ghat_r(j), where ghat_r denotes the Fourier coefficients of the unshifted row gap. Positivity of R^V_j implies P_{rj}(j)->b ghat_r(j) for every fixed j. Drop the nonnegative residual at m=j. For every other m use the truncated positive moment minorant of MULTIROW, now valid at *all* finite frequencies since R^V_m>0. For each fixed finite set |j|<=J and tolerance eta'>0 one common T>0 suffices:
$$
 R^V_{j+\ell}\succeq(1-\eta')\gamma m_T(|\ell|)I,\quad
 m_T(n)=\Gamma(3)^{-1}\int_0^T u^2e^{-nu}du,\quad\ell\ne0.
$$
The Hardy bound applied to the demodulated complex forces on the N_r assigned sites gives
$$
 \psi_*\Delta+o(N^{-3})\ge
 \sum_{r,|j|\le J}|P_{rj}(j)|^2
 \frac{2(1-\eta')\gamma}{\Gamma(3)}
 \int_0^T\frac{u^2}{e^{N_ru}-1}du .
$$
The mean gap is positive on either row, so j=0 alone forces N_r to grow proportionally to N. Pass to a subsequence with fractions alpha_r, multiply by N^3, let eta'->0 and then J->infty. Parseval gives sum_j|ghat_r(j)|^2=psi* on both rows. Cancelling psi* establishes
$$
 \liminf N^3\Delta\ge 2\zeta(3)\gamma b^2
 (\alpha_1^{-3}+\alpha_2^{-3})\ge 16\,2\zeta(3)\gamma b^2.
$$
Since gamma=L^2/(32pi^3 D_r) and b=L Lambda, the last expression is the claimed coefficient. Strict convexity gives the half-count conclusion if a matching upper design exists.

## 3. Matching upper bound: full complementary field, not just a trial mode

Use the continuous optimal target form Q_*=Q+S_*. Split the full field as Ea+w, where E is the free negative eigenspace at the target (the two fundamental carriers) and w contains the affine freedoms and positive free complement. On w, H=Q_*|_F is coercive: Q controls the non-affine complement by its gap, and the two positive uniform rows control the relative affine coordinates. Common gauges were removed. For each a the constrained minimization in w over the surface cone has a unique minimizer u_a=Ea+w_a; denote Phi(a)=Q_*[u_a]>=0. A large constant opening makes it feasible. On the unit sphere in E, u_a is bounded and strongly continuous: use a constant opening O(|a-a'|) to transfer feasibility in either direction, get convergence of minimum energies, and use strict convexity/coercivity on F for strong convergence. The phase-normalized set Phi=0 is compact and consists of global critical fields (a nonzero forces G>0). All these fields have a strictly positive gap on sufficiently narrow common bands about both spring rows, since all converge to the same base orbit near onset.

Choose a compact neighborhood U of this critical set on the unit sphere so u_a has positive gap in these bands for all a in U. The constrained equilibrium on F has a positive pressure measure supported on its zero gap: a constant opening gives Slater and bounds its mass by the bounded row work, as in CONTACT_AFFINE. The negative-mode projection merely supplies finitely many low harmonics. For a in U the pressure is therefore a fixed transverse distance away from both rows. At high harmonics the free strip inverse has exponentially small transfer to the rows from this pressure, with uniform constants (scaled decaying roots and fixed clearance); row springs are treated by the matrix (I+R_m diag(b))^-1 on the two row traces. This inverse is uniformly bounded for large |m| because R_m=O(|m|^-3). Thus the row Fourier coefficients of every u_a, a in U, have a uniform exponential tail. The pressure can still be nonsmooth at the physical free edge. Only interior row regularity is used.

Take uniform grids with counts n_r proportional to N, and initially row budgets b. Let delta S_N=S_N-S_* and l_{a,N}=delta S_N(u_a,.). The grid trapezoidal error on the square of each interior row trace is exponentially small uniformly on U. The residual force on row r has Fourier coefficient at m equal to b times the sum of ghat_r(j) over j congruent to m modulo n_r, with j=m omitted (grid origins insert harmless unit phases). The row compliance for H is translation invariant. For high m it has |m|^3 R^H_m -> gamma I: the free complement differs only in finitely many harmonics, and adding bounded uniform line springs changes the high-frequency inverse by O(|m|^-6). The low-frequency blocks including affines are bounded by coercivity.

It follows uniformly on U that
$$
 \|l_{a,N}\|_{H^{-1}}^2
 =\sum_r b^2 2\zeta(3)\gamma n_r^{-3}\psi_r(a)+o(N^{-3}),\qquad
 \psi_r(a)=\sum_j|\widehat g_{a,r}(j)|^2.
 \tag{3}
$$
For detail, restrict first to |j|<=M in the trace Fourier sum. When n_r>2M no two retained j alias on the same row; all aliases m=j+l n_r, l!=0 tend to high frequency. Matrix principal convergence bounds the joint energy even for coincident aliases between rows. Summing |j+l n_r|^-3 gives 2 zeta(3) n_r^-3(1+o(1)). For the omitted trace, split |j|<=n_r/2 and its complement. In the first range the same weighted alias norm is <=C n_r^-3 sum |ghat(j)|^2, since distinct residues and |j+l n_r|>=n_r|l|/2. In the second range, use bounded low blocks and summability of (1+|m|)^-3, with the sum of all omitted |ghat(j)| exponentially small in n_r; this bounds the energy by C exp(-c n_r). The triangle inequality in the compliance norm then permits M->infty uniformly. This proves (3) rather than assuming a quadrature rate at an active contact point.

Increase row budgets to b_r=b+b^2 2 zeta(3) gamma n_r^-3+eta_N N^-3, with eta_N->0 positive chosen to dominate the uniform little-o terms. These increments add the leading work in (3) plus a strictly positive margin on U, since sum psi_r(a) is uniformly bounded away from zero there. The residual produced by the increment is O(N^-3) in H-dual, so changes its squared norm by o(N^-3). Also the grid forms converge in operator norm on H^2 by the uniform C^{0,alpha} estimate on bounded fields, hence H_N=Q_N|_F is coercive and H_N^-1=H^-1+o(1) in the corresponding operator norms.

For any admissible field u_a+v with v in F the variational inequality gives Q_*(u_a,v)>=0, so
$$
 Q_N[u_a+v]\ge\Phi(a)+\delta S_N[u_a]
 +2\delta S_N(u_a,v)+H_N[v]
 \ge\Phi(a)+\delta S_N[u_a]
 -\|\delta S_N(u_a,\cdot)\|_{H_N^{-1}}^2 .
$$
On U the right side is nonnegative by (3) and the correction. On the compact complement of a smaller neighborhood of the critical set, Phi has a positive minimum; uniform boundedness of u_a and operator convergence suffice there. The a=0 case follows directly by coercivity; homogeneity extends the argument to every a. This proves global surface-cone feasibility of the corrected grids. Choosing n_r=N/2+O(1) proves the matching upper bound and finishes the theorem.

## 4. Consequences and boundaries

At fixed epsilon and d in the proven onset regime, the coefficient ratio of unilateral to bilateral design is the square of the ratio of the two continuous line stiffnesses. Taking d->0 *after* N->infty yields (Delta_epsilon^2/(2Delta0^2+Delta_epsilon^2))^2. The 1/9 value is the subsequent clearance-to-zero limit, not an assertion for zero-clearance discrete contact. No quantitative onset radius for the contact problem is given. If the rows intersect the active set, V no longer gives an admissible ball, and pressure-induced nonsmooth traces can invalidate (3). This obstruction is the reason positive clearance and fixed near-onset target matter.

The proof uses the full fields via constrained minimizers and their coercive complement, not just the leading sinusoid. It is an analytical asymptotic theorem; finite-count error estimates and independent mechanical validation remain separate work.
