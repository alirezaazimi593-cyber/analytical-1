# Sharp cost of discretizing several interacting, prescribed connector rows

## Physical question and result

Consider a fixed target load above the first free load of two identical, longitudinally periodic plates. A single row of scalar opening springs cannot raise that first load. Two separated interior rows can, and discretizing them costs additional stiffness. For the symmetric pair, with continuous optimum line stiffness $\Lambda$ on each row, we obtain
$$
 K_N-K_\infty={16L^4\Lambda^2 H_I\over D_rN^3}+o(N^{-3}),
 \qquad H_I={\zeta(3)\over16\pi^3},\quad D_r=D_s/2 .
$$
Here $N$ is the total count. The infimum includes arbitrary longitudinal locations and positive stiffnesses on the two prescribed rows, including staggered arrays, clusters and arbitrarily soft screws. The target, transverse positions, clearance, width and material are fixed before taking this limit. The precise target interval and its nonemptiness are proved below. The result is bilateral and uses scalar opening with fixed prestress.

## 1. Zero-energy motions and observability at onset

Let $U_0$ consist of common null fields of the nonnegative forms $B,G$. Separate common invisible gauges. Write a remaining field as $u+a$, with $a\in U_0$ and $Z=C|_{U_0}$ in a basis of the finite-dimensional nullspace. At port trace $c=Cu$ the bilateral minimum over $a$ is
$$
 \min_a\|K^{1/2}(c+Za)\|^2=c^*K_{\rm eff}c,\quad
 K_{\rm eff}=K^{1/2}(I-P)K^{1/2}
 =K-KZ(Z^*KZ)^\dagger Z^*K ,
$$
where $P$ is the orthogonal projection onto $\operatorname{ran}(K^{1/2}Z)$. This follows from orthogonal least squares, also for singular $K$. One minimizer is $-(Z^*KZ)^\dagger Z^*Kc$. The discarded norm is nonnegative, so fixing all relative affine amplitudes to zero can overestimate stability. In dual coordinates $p$, stationarity in $a$ is exactly $Z^*p=0$. For the periodic two-plate opening, the independent affine traces on distinct rows are the values of $a_0+a_1 y$. Continuous observations use the same projection in the weighted trace space.

For a free eigenspace $E$ above the gauges with evaluation matrix $S=C|_E$, the surviving onset dimension allowing affine readjustment is
$$
 \dim E-\operatorname{rank}[(I-P)K^{1/2}S].
$$
Indeed equality of the penalized and free Rayleigh minima requires both the positive free spectral excess and the spring energy to vanish. Positivity and a compact spectrum after treating gauges give the converse and strict uplift when the kernel is trivial. This counts independent non-affine modal amplitudes; each may have several physically equivalent affine representatives.

For one row at $y_0$, choose amplitudes $(\phi_2(y_0),\phi_1(y_0))$ of the two independent fundamental modes. They have identically zero relative row trace. If both traces vanish, either amplitude suffices. Adding a nonnegative spring form and testing this free mode give $\sigma_{\rm cr}=\sigma_0$ at every budget, including the rigid limit. For two symmetric rows the transverse amplitude matrix has rows $(\phi_l,-\phi_h),(\phi_h,-\phi_l)$. The determinant is $\phi_h^2-\phi_l^2$, nonzero for the distinct positive traces of the first even mode.

**Exact station test.** On each of these two rows the two phase coefficients of the gap are independently specifiable, because the transverse matrix is invertible for both phases. The two affine row offsets are also independent. After eliminating the offset, the observed phase rank on row $r$ is the rank of the weighted centered vectors $(\cos qx_i,\sin qx_i)$. This follows by orthogonally projecting off the constant column. Three distinct phases at positive stiffness on a circle span its plane affinely; with at most two phases this centered rank is at most one. Thus three distinct phases **on each row** are necessary and sufficient for strict first-load uplift in this particular fundamental double-plate model. This test concerns any strictly positive uplift. A specified finite target imposes a further compliance constraint.

## 2. Matrix theorem

Use $\theta=2\pi x/L$, and complex Fourier coefficients with synthesis $e^{im\theta}$. Combine conjugate modes for real fields. There are $R$ prescribed distinct scalar rows. After separating affine fields and justified gauges, assume a translation-invariant target form with finitely many negative Fourier carriers $j\in J$, all nonzero. At each carrier the negative coefficient space has dimension $R$, energy $-a_j^*D_j a_j$, $D_j>0$, and row amplitudes $T_j a_j$, with **invertible** $T_j$. The positive complement is coercive and its row compliance is the convolution kernel $\sum_m R_m e^{im(\theta-\varphi)}$, $R_m\succeq0$. These are the complementary compliance blocks, with the negative modes and zero-energy affines removed. Let $Z_0$ map affine coefficients to constant row traces. Assume

1. $R_m$ is strictly positive for $m\notin J$, on all row forces for $m\ne0$ and on $\ker Z_0^*$ at $m=0$.
2. In operator norm, for $m\to\pm\infty$,
   $|m|^s R_m\to\Gamma=\operatorname{diag}(\gamma_r)>0$, $s>1$. Finite-frequency coupling can be arbitrary.
3. $A_j=T_jD_j^{-1}T_j^*-R_j$ is positive definite for all $j$.

Write $b_r$ for total stiffness on row $r$. The continuous optimum $b^*$ is the unique positive vector solving
$$
 K_\infty=\min\left\{\sum_r b_r:\ \operatorname{diag}(1/b_r)\preceq A_j\quad(j\in J)\right\}.
$$
In compliances $x_r=1/b_r$ the feasible inequalities are affine, the objective $\sum1/x_r$ is strictly convex, the $x_r$ are bounded above and approaching zero costs infinity. Strict feasibility follows from assumption 3. Translation averaging of a feasible measure preserves its cost and stability because the original energy inequality is linear in the stiffness measure, including when affine fields are retained. The resulting uniform row measures decouple by harmonic. The carrier constraints above follow by eliminating the positive complement, or by the dual calculation below. All other harmonics are nonnegative. This finite convex problem defines the continuous input in the nonsymmetric case; the symmetric plate example has an explicit solution.

**Theorem.** Put $c_r=2\zeta(s)\gamma_r(b_r^*)^2$. Then
$$
 \lim_{N\to\infty} N^s(K_N-K_\infty)
 =\left(\sum_r c_r^{1/(s+1)}\right)^{s+1},\qquad
 {N_r\over N}\longrightarrow {c_r^{1/(s+1)}\over\sum_i c_i^{1/(s+1)}}
$$
for asymptotically optimal designs with excess above the infimum $o(N^{-s})$. The theorem also gives the leading cost $\sum_r c_r N_r^{-s}$ for prescribed positive limiting count fractions.

### Dual test retaining all complementary fields

At discrete sites write $p_{ri}$ for a complex connector force and $\widehat p_r(m)=\sum_i p_{ri}e^{-im\theta_{ri}}$. For every set of carrier demands $e_j$, feasibility is equivalent to the existence of forces satisfying
$$
 T_j^*\widehat p(j)=e_j,\quad Z_0^*\widehat p(0)=0,\quad
 \sum_{ri}{|p_{ri}|^2\over k_{ri}}+\sum_m\widehat p(m)^*R_m\widehat p(m)
 \le \sum_j e_j^*D_j^{-1}e_j . \tag{1}
$$
To see this, eliminate the positive complement by completing squares. The effective port penalty on trace $u$ is the supremum of $2\Re p^*u-p^*Mp$ on $Z^*p=0$, with $M=\operatorname{diag}(1/k)+R_{\rm sites}>0$. The quadratic Legendre transform of the resulting carrier penalty is the minimum of $p^*Mp$ under the moment constraints in (1), infinite off its range. Order reverses under conjugation. This proves (1) including its surjectivity requirement. No low-mode inverse on an affine nullspace enters.

### Lower bound uniform in the longitudinal layouts

Excite one carrier with $e_j=T_j^*z$ and all other demands zero. Invertibility forces $\widehat p(j)=z$ and the remaining carrier moments to vanish. The spring work is at least $\sum_r|z_r|^2/b_r$ by weighted Cauchy–Schwarz. Fix $0<\epsilon<1$. For $\ell\ne0$ use
$$
 m_T(n)={1\over\Gamma(s)}\int_0^T u^{s-1}e^{-nu}\,du .
$$
For a single sufficiently small $T>0$, $R_{j+\ell}\succeq(1-\epsilon)\Gamma m_T(|\ell|)$ on all allowed moment vectors outside the other carriers. At high frequency this follows by the two-sided principal symbol (taking a smaller asymptotic tolerance to absorb the fixed shift); at the remaining finite frequencies use strict positivity on the stated subspaces and $m_T(n)\to0$ as $T\downarrow0$. Zero forbidden moments cost nothing.

Demodulate the forces on row $r$ by $e^{-ij\theta_{ri}}$. Their total is $z_r$. For $0<t<1$, the scalar Hardy bound applied separately to each sign gives
$$
 \sum_{n\ge1}t^n|\widehat p_r(j\pm n)|^2
 \ge |z_r|^2 t^{N_r}/(1-t^{N_r}).
$$
For completeness, the generating function including the constant lies in the span of disk kernels at the $N_r$ points of radius $\sqrt t$. The projection of the constant function $1$ on their span has squared norm $1-t^{N_r}$ (orthogonal complement is the corresponding finite Blaschke product times $H^2$). Evaluation at zero and Cauchy–Schwarz bound the squared norm from below by $|z_r|^2/(1-t^{N_r})$. Subtract the constant term. Conjugated sites give the other sign for complex weights. Merged sites reduce the actual count, strengthening the bound.

Integrating with $t=e^{-u}$, (1) therefore requires
$$
 \operatorname{diag}(1/b_r+\delta_r^-)\preceq A_j,\qquad
 \delta_r^-={2(1-\epsilon)\gamma_r\over\Gamma(s)}
 \int_0^T {u^{s-1}\over e^{N_ru}-1}\,du .
$$
The estimate holds for every $z$, every carrier and every layout. For $N_r\to\infty$, $N_r^s\delta_r^-\to(1-\epsilon)2\gamma_r\zeta(s)$ by monotone integration. Importantly the low-frequency matrices can be strongly coupled; only their coercivity, subject to the affine force constraints, was used.

### Matching construction and passage to the optimum

Place $N_r$ equal springs on an independently translated uniform grid in each row. For a joint demand write $z_j=T_j^{-*}e_j$. Choose $p_{ri}=N_r^{-1}\sum_j z_{jr}e^{ij\theta_{ri}}$. Once the counts exceed twice the largest absolute carrier index, these forces have the required carrier moments and zero constant moment. The complementary energy at the carriers is exact. The other nonzero moments are aliases $m=j+\ell N_r$, $\ell\ne0$, tending uniformly to high frequency as $\min N_r\to\infty$. Different rows can alias to the same harmonic. The matrix inequality $R_m\preceq(1+\epsilon)|m|^{-s}\Gamma$ bounds their *joint* work, independent of the relative phases. Distinct carriers do not alias on the same row. Summing the convergent power tails gives an admissible upper compliance correction $\delta_r^+=(1+o(1))2\gamma_r\zeta(s)N_r^{-s}$, uniformly over the finite carrier set, by taking the high-frequency tolerance to zero. The spring work is exactly $\sum_{jr}|z_{jr}|^2/b_r$. Choosing $1/b_r=1/b_r^*-\delta_r^+$ thus proves feasibility and gives the upper cost to leading order for any positive prescribed count fractions.

For the converse, it suffices to consider near-minimizers of cost $K_\infty+O(N^{-s})$ by the upper construction. The diagonal constraints bound all $b_r$ away from zero and their sum bounds them above. The corrected budgets $b'_r=(1/b_r+\delta^-_r)^{-1}$ are feasible for the continuous problem. Thus
$$
 \sum b_r-K_\infty\ge\sum(b_r-b'_r)
 =\sum_r {b_r^2\delta_r^-\over1+b_r\delta_r^-}.
$$
No row count can remain bounded, since its correction would remain positive. Each $N_r$ is then at least a fixed fraction of $N$ by the displayed bound. Uniqueness and compactness imply $b'_r,b_r\to b_r^*$. On each converging subsequence of count fractions $\alpha_r$, multiplication by $N^s$ and then $\epsilon\downarrow0$ gives $\sum c_r/\alpha_r^s$ as a lower bound. Its unique minimum under $\sum\alpha_r\le1$ follows from differentiation or Hölder; integer rounding of the grid allocations attains the same limit. This completes the proof.

## 3. Application to the two free plates

Take distinct symmetric rows strictly inside the overlap, fixed positive clearance, and the even fundamental transverse shape with distinct positive values as in [Contact patch](CONTACT_PATCH.md). Use a target $\sigma_0+d$ below all other free spectral levels, with $d>0$. Complex carriers are $j=\pm1$, each with two independent plate amplitudes. In a $G$-orthonormal basis $D_j=dI$ and $T_j$ is the transverse matrix of section 1 with the appropriate common normalization. At zero frequency the two relative affine coordinates span both row offsets, so the admissible total row forces are exactly zero on each row. In the positive complement after removal of these affine fields the strip coercivity follows from the free spectral gap and the affine-free bending inequality.

For noncarrier, nonzero $m$ the two row traces are independently attainable by smooth transverse fields supported near each row on one plate. Positivity of the inverse energy on these fields gives $R_m>0$. At the carriers the positive-complement resolvent stays bounded as $d\downarrow0$, while $T_jD_j^{-1}T_j^*$ diverges positively in every row direction. Thus $A_j>0$ for some open target interval above onset. More generally this result applies throughout the same carrier regime where $A_j>0$. For fixed distinct interior rows the Green kernel gives exponentially decaying off-diagonal high-frequency terms and $\gamma_r=L^2/(32\pi^3D_r)$ on the diagonal. Indeed the interior symbol of each sheet is $1/(4D_s|k|^3)$ and the periodic synthesis divides by $L$; distant boundaries and the other row remain a fixed transverse distance away. Removing finitely many negative carriers does not affect this tail. [Green kernel](GREEN_FUNCTION.md)

Reflection and reality give identical diagonal entries of $A_j$ and the same smaller eigenvalue for $j=\pm1$. Exchange symmetry and uniqueness force $b_1^*=b_2^*=1/\lambda_{\min}(A_1)=L\Lambda$. If the diagonal is $a$ and the cross entry $c$, then $\lambda_{\min}=a-|c|$. All finite-frequency cross work is thus included in $\Lambda$. Substitution gives the coefficient in the opening formula and $N_1/N,N_2/N\to1/2$. The proof permits each row's longitudinal grid origin to be chosen independently. It does not certify an exact optimum at finite $N$.

### Direct evaluation without separating the pole and the positive complement

At a fixed target strictly between free levels, the **full** indefinite row compliance at the fundamental is $R_1-T_1D_1^{-1}T_1^*=-A_1$. Let $H(y,z)$ be the one-sheet free-strip Green function at $q=2\pi/L$ and that target, in coordinates measured inward from the free edge adjacent to the overlap. Set $u=\epsilon$, $v=o-\epsilon$. The two local row coordinate lists are $(u,v)$ and $(v,u)$. Opposite physical contact forces add in relative displacement, so the diagonal of the full row compliance is $[H(u,u)+H(v,v)]/L$ and its cross entry is $2H(u,v)/L$. The factor $1/L$ corresponds to Fourier synthesis of a point force and total row budgets. Thus the explicit line stiffness in both sharp theorems is
$$
 \Lambda=\frac{1}{-H(u,u)-H(v,v)-2|H(u,v)|}.
$$
The denominator must be positive, as required by $A_1>0$. The [two-by-two strip transfer formula](STRIP_RESOLVENT.md) supplies each entry. This evaluates the leading coefficient for a specified physical target using finite matrix exponentials and $\zeta(3)$ without a stiffness optimization or pressure reconstruction.

## Limits of the coefficient

At coincident rows the trace matrix loses rank and the first load returns to $\sigma_0$. If row separation shrinks proportionally to pitch, the off-diagonal symbol at alias frequencies need not tend to zero relative to its diagonal. For the unloaded infinite plate the ratio is $(1+|k|\delta)e^{-|k|\delta}$ at separation $\delta$. This gives a direct obstruction to a uniform extension of the fixed-row coefficient. When individual screws can move transversely, the proof no longer has fixed row moments and its lower bound does not apply. For the symmetric bilateral two-strip onset regime, the [free-placement proof](FREE_PLACEMENT.md) supplies the missing estimate via an exact critical witness. Active unilateral contact changes the dual admissible forces. Neither extension follows by substituting stiffnesses in the formula above.

## Further extensions

The [rectangular carrier proof](RECTANGULAR_MIXED.md) permits p_j<=R under positivity on redundant zero-demand forces and an interior unique continuous design. For active surface contact at fixed positive clearance near onset, the [separate band proof](CONTACT_DISCRETENESS.md) now yields the same form of cubic coefficient with the unilateral optimal continuous Lambda. The contact proof does not follow from the bilateral force identity alone.

**Coupled continuation.** RECTANGULAR_MIXED §§4–9 replaces the scalar principal tail by coupled mixed-order row blocks and the scalar allocation by a dual-weighted minimax law. The rectangular extension uses a fixed continuous-force defect rather than inversion of a rectangular observation map.
