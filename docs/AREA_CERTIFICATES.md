# Two-sided certificates for the area input and a positive-area test

Use [A15–A20](AREA_FORMATION.md), [T1–T7](CONTACT_TRACE_REGULARITY.md) and [U1–U6](ALL_TARGET_DISCRETENESS.md). This supplement converts the structural factor in D6 into converging two-sided bounds. It is an analytical construction; no large finite programs have been run. It also gives a finite sufficient certificate for positive area which eventually succeeds whenever the true area mass is nonzero. Equality to zero is a limit decision in general.

Work at a fixed strict target $\sigma=\sigma_\star$ with positive interior clearance $e$. Normalize by $G=1$, and use fixed consistent units throughout. Constants are deliberately conservative. We first specify the bounds in terms of known majorants, then derive a way to obtain all of them without knowing the optimum.

## 1. Smoothing bias with an atomic contribution

Let $p=2/3$, $J_0=\int f^p$, $\eta_h(s)=(1-|s|/h)_+/h$, $J_h=\int(\eta_h*\beta)^p$ on the line. Suppose $K_-\le K\le K_+$ with $K_->0$ and for a supporting mixture use
$$
 \|R\|_{\infty,P}\le U,\qquad |D R|(\mathrm{int}\,P)\le V .
$$
The norms use the interior representative. With $w=o-2e$ and $f$ extended by zero,
$$
 |Df|(\mathbb R)\le V_f:=3V+6U,\qquad
 \sum_i\sqrt{b_i}\le A_*:=2\sqrt{w V}+2\sqrt{K_+}. \tag{C13}
$$
Indeed in each gap bounded by two interior maxima the clamped identity in A18 forces a negative value of $R$ somewhere. An endpoint's positive part is bounded by the variation on that gap. For the variation estimate replace $R$ by its positive part and delete the complementary gaps, since $f=R1_E$ almost everywhere. The two new jumps per inner gap cost at most twice its variation. The two end gaps and the extension to the line cost at most $6U$. Use finite deletions then lower semicontinuity. The jump formula in A17 and the cubic Hermite bounds of T §6 give at most $2\sum_{\rm gaps}\sqrt{l\,\operatorname{Var} R}$ for the regular endpoint contributions. There are at most four exceptional atoms (two cuts and the other ends of the two possible end gaps). Cauchy–Schwarz gives C13.

By concavity, translation of BV functions and subadditivity,
$$
 \boxed{0\le J_h-J_0\le
 (w+2h)^{1-p}(hV_f/3)^p+
 \frac{2 h^{1-p}}{1+p} K_+^{p-1/2} A_*=:E(h).} \tag{C14}
$$
The first absolute moment of the tent is $h/3$. The density part uses $\int |f-\eta_h*f|\le hV_f/3$ and $|a^p-b^p|\le|a-b|^p$. Atoms contribute at most the sum of their separate integrals. In particular a positive smoothed value alone cannot identify area support.

## 2. Outer bounds at each fixed smoothing width

Use the polynomial trial list of U §9 and a transverse grid of covering radius $r_n\downarrow0$. For the first $n$ trials choose $r_n$ so that $\max_{j\le n}r_n\|p_j'\|_\infty\to0$, where $p_j$ is their transverse exposure. Let $U_n\downarrow K$ be certified upper mass bounds as in §4. On this grid take the polytope of nonnegative measures of mass at most $U_n$ satisfying
$$
 \int p_j\,d\gamma\ge -Q[u_j]-K_+ r_n\|p_j'\|_\infty,\qquad j\le n .
$$
It contains nearest-grid transport of the true $\beta$. Every sequence in these polytopes converges weakly to $\beta$ by compactness, feasibility of limits on the dense tests, and uniqueness. Use linear programming to bound $\eta_h*\gamma$ at a finite mesh of $[e-h,o-e+h]$. On each length-$s$ subinterval extend a sampled lower and upper bound to the full subinterval by subtracting and adding $K_+(r_n+s)/h^2$, respectively, clipping negative lower bounds to zero. This accounts for moving the true measure to the grid and for the slope of the tent. Use $U_n\le K_+$ throughout. Summing the interval bounds to power $p$ times their lengths yields $J_h^-\le J_h\le J_h^+$. At each fixed $h$ these enclosures converge by the uniform Lipschitz bound and weak convergence as the LP and sampling meshes refine. Consequently
$$
 \boxed{(J_h^--E(h))_+\le J_0\le J_h^+.} \tag{C15}
$$
A strict positive lower bound certifies an actual open area band by A18. Send $h\downarrow0$ after refining or refine at each successive width until the LP gap is below a prescribed decreasing tolerance. Running intersections and P7 then give two-sided convergent bounds on D6. These do not certify a finite-$N$ asymptotic remainder.

## 3. Explicit majorants for C13

For the unrestricted optimal measure take any feasible design at a strictly higher stress $\sigma+\delta$ of mass $\bar K$. Then $M\ge M_-=\delta/\bar K$ by testing that design against the critical mixture. Such a design exists at every fixed strict target; §4 also constructs one. The pressure mass for a critical field equals the spring pairing against unit opening and is at most $\sqrt{K_+\sigma}$ by Cauchy–Schwarz. The total variation of the spring source is bounded by the same number.

The following recipe bounds U and V by convergent power sums. It uses only critical fields (the extra projection term of T1 is absent). Put
$$
 q=2\pi/L,\qquad H=\sqrt{2\sigma/(D_s(1-\nu)L)},\qquad
 \tau=\sigma t/(2D),\qquad P_0=2\sqrt{K_+\sigma}/(DL).
$$
For $k=|j|q>0$ the $L^2(0,o)$ norms of $g_j'', k g_j', k^2g_j$ are each bounded by $H$ by the bending form. In fact the squared norms of each sequence sum to at most $H^2$. Take a transverse cutoff $\chi$ supported in $[e/4,o-e/4]$, one on $[e/2,o-e/2]$, $0\le\chi\le1$, with derivative bounds $C_i$ through order four. A polynomial rise on a unit interval obtained by integrating $s^4(1-s)^4$ and dividing by its integral, rescaled to length $e/4$, gives explicit such constants (sum absolute derivative coefficients after scaling).

For the elastic equation $(\partial_y^2-k^2)^2(\chi g_j)$ put the prestress on the source side. The right hand side is a measure plus the first derivative of an integrable function, with respective norm bounds
$$
 B_0=P_0+\tau\sqrt o H+
 \sqrt o H(4 C_2+4C_3/q+C_4/q^2),\qquad
 B_1=8 C_1\sqrt o H .
$$
Indeed the differentiated part of the commutator is $(4\chi'g_j''-4k^2\chi'g_j)'$, and the rest is $2\chi''g_j''+4\chi'''g_j'+\chi''''g_j+2k^2\chi''g_j$. The differentiated source is separated from $P$ by at least $e/2$. The kernel $(1+k|y|)e^{-k|y|}/(4k^3)$ and its first four ordinary derivatives off zero have bounds $4 k^{a-3}e^{-k|y|/2}$ for order $a$; order four is used only across the separation. Thus with $C=4(B_0+8 B_1/e)$ we may use
$$
 S_a(j)=C k^{a-3},\qquad T_a(j)=8 C k^{a-4}\quad(0\le a\le3),\qquad
 T_4(j)=P_0+2k^2 T_2(j)+(k^4+\tau k^2)T_0(j).
$$
These are sup and integrated bounds on $P$, with $T_4$ a measure bound. For the separated part retain $e^{-k|y|/4}$ and use $k e^{-ke/8}\le8/e$. This proves both estimates without any unresolved resolvent constants.

For $j=0$ the mean gap has $\|g_0''\|_2\le H$ and $|D^4g_0|((0,o))\le P_0$. Put $\varphi=6y(o-y)/o^3$. The weighted mean of $g_0'''$ against $\varphi$ is bounded by $H\|\varphi'\|_2$ by integration by parts, so take $S_3(0)=H\|\varphi'\|_2+P_0$, $S_2(0)=H/\sqrt o+oS_3(0)$. At some allowed point $0\le g_0\le\sqrt{\sigma/K_-}$ by averaged spring work. Taylor expansion to either edge with remainder bounded by $H o^{3/2}/\sqrt3$ and nonnegativity give
$$
 S_1(0)=\frac{\sqrt{\sigma/K_-}+H o^{3/2}/\sqrt3}{e}+\sqrt o H,\qquad
 S_0(0)=\sqrt{\sigma/K_-}+o S_1(0).
$$
Take $T_a(0)=oS_a(0)$ for $a\le3$ and $T_4(0)=P_0$.

For each signed index $j$ sum the five tuples $(c,a,b,m)$
$$
 (6,2,2,0),\ (8,1,3,0),\ (4,0,2,2),\
 (2,0,0,4),\ (2\tau,0,0,2).
$$
For $U$ sum $c k^m S_a(j)S_b(j)$; for $V$ sum $c k^m(T_{a+1}(j) S_b(j)+S_a(j)T_{b+1}(j))$. Use $0^0=1$ and multiply both totals by $DL/(2M_-)$. These are exactly absolute bounds for A15 and its BV derivative before cancellation. All nonzero-mode sums have powers at most $-2$ and can be evaluated by zeta values or integral tails. No unknown contact set enters these majorants.

## 4. Building upper and lower budget certificates without a branch assumption

A trial with $Q<0$ gives a lower bound $-Q/\max_P p_j>0$ on $K$, for instance search the U §9 trial list. Such trials exist since $\sigma>\sigma_0$ and the list is dense. We give a complementary strict-feasibility test for upper bounds. It is included so that C15 does not require knowing $K$ first.

Test a candidate of finitely many uniform rows of total mass $K_c$ at stress $s>0$. If infeasible there is a field with $G=1$, $B+S_c\le s$ and nonnegative gap. Keep harmonics $|j|\le m$, then interpolate each transverse coefficient by conforming cubic Hermite polynomials on a mesh of maximum length $h$ containing all cuts, sheet ends and row levels. Denote the resulting full field by $v$. On each sheet the discarded transverse remainder $r$ in the retained modes is clamped at the mesh nodes and $r_{yy}$ is orthogonal to all linear functions on each element. Use $d_0=D_s(1-\nu)$, $k_m=mq$, $k_+=(m+1)q$, $r_0=\sqrt{s/d_0}$, and
$$
 E_1=r_0(k_+^{-1}+k_m h^2),\quad
 E_2=r_0 k_m^2 h^2,\quad E_3=r_0 k_m h,\qquad
 b_0=\frac{D_s}{\sqrt{d_0}}(E_2+2E_3).
$$
The difference of the two geometric square roots is at most $\sqrt t E_1$. This uses $\|r\|_2\le h^2\|r_{yy}\|_2$, $\|r_y\|_2\le h\|r_{yy}\|_2$ and the Fourier tail. The two-sheet $xx,xy$ norms of $r$ are bounded by $E_2,E_3$. In the bending cross term with $v$, the $yy$ term vanishes, and both mixed Poisson integrals equal $\int v_{xy}r_{xy}$ by the clamped remainder and periodicity. Thus $|B(v,r)|\le b_0\sqrt{B[v]}$. Orthogonality in $x$ and positivity give $\sqrt{B[v]}\le\sqrt{s}+2b_0$. At each row the interpolant has the exact retained trace, so longitudinally uniform row work cannot increase. In particular
$$
 B[v]+S_c[v]\le s+2b_0(\sqrt s+2b_0).
$$

A uniform gap tolerance is
$$
 E_g=H_s\left[
 \left(\frac{2}{3o q^4 m^3}\right)^{1/2}
 +\left(\frac{2o}{q^2m}\right)^{1/2}
 +\sqrt{2m+1}\,h^{3/2}\right],
 \qquad H_s=\sqrt{2s/(d_0 L)} .
$$
Indeed the high-mode sup follows from $\|g_j\|_\infty\le o^{-1/2}\|g_j\|_2+\sqrt o\|g'_j\|_2$, Cauchy–Schwarz, the squared mode bounds in §3 and integral tails. The retained error follows by integration twice from the clamped nodes and summation. On the common overlap use the same transverse mesh for the two sheets.

Search the finite polynomial space for **any** $v$ satisfying the preceding work bound, $|\sqrt{G[v]}-1|\le\sqrt t E_1$ and $Cv\ge-E_g$ on the closed overlap, with common gauges fixed. If this set is empty, the candidate is certified feasible. These are finite real polynomial inequalities after representing harmonics on the unit circle and splitting transverse elements. Integrals use polynomial moments and harmonic orthogonality. One may enclose nonrational constants outwards and enumerate refinements; for bounded rational physical inputs with $\pi$ in the harmonic factors, strict exclusions can be detected by outward approximations on bounded boxes. For a direct coefficient box, the energy controls both fields modulo affine parts, the row observation controls the relative value at one interior level, and the relaxed cone controls the remaining tilt as in U §2. Bounds follow from the same one-dimensional estimates in §3, or add the corresponding necessary bounds on the affine coefficients of the projected field. No unproved pointwise slope evaluation on a two-dimensional energy field is used.

For a strictly feasible candidate (its first stress exceeds $s$), the finite relaxed set is eventually empty as $m\to\infty$ and $k_m h\to0$. Otherwise bounded bending, positive mass at an interior row, the relaxed cone and the gauge give a weakly convergent subsequence with strong geometric norm and uniform traces. Its limit contradicts strict feasibility. This argument also allows tightening coefficient enclosures with the mesh: at any fixed empty level the closed conditions have a strict separation on a compact coefficient box. A box can be chosen explicitly for this search by using the $L^2$-orthogonal common gauge on the overlap mean. Bound the two sheet zero modes minus their affine Taylor data at $y=0$ by double integration of the curvature bound, and their derivative errors by single integration. The two mean-gauge equations give the sum of the affine data by a nonsingular two-by-two moment matrix. The relative data are bounded by the row's zero-mode bound $\sqrt{(s+2b_0(\sqrt s+2b_0))/k_i}$ for total row mass $k_i>0$, the relaxed endpoint inequalities and the Taylor errors. The nonzero coefficients have bounded $L^2$ norms by the $xx$ bound divided by $q^2$. The inverse finite polynomial mass matrix bounds every retained coefficient. Enlarge all resulting bounds outwards.

Dovetail these exclusion tests over positive mass candidates with rational transverse fractions of $P$ and rational row weights. To find $M_-$ also search $s=\sigma+\delta$ for rational $\delta>0$ below the available margin. Uniform extreme rows can be made strictly feasible above $\sigma$ since $\sigma<I(e)$. At stress $\sigma$ the running minimum of certified candidate masses converges down to $K$: mix the true optimizer with a strictly feasible design in arbitrarily small proportion and approximate its transverse measure by rational finite rows. Strictness survives sufficiently close approximation by the compactness argument of U14. Thus an initial $K_+$ and the sequence $U_n$ used in §2 exist. The searches are an analytical termination argument, not a recommendation to run high-dimensional real elimination as a practical solver.

Combining C13–C15 with P7 gives a test in the model inputs alone: the diffuse regime is equivalent to existence of a finite stage with positive certified lower bound in C15. Failure at one stage proves nothing. The converse zero-area classification is given by the convergent upper bounds tending to zero. No general finite-time decision of exact equality is presumed.

## 5. Quantitative stability of the diffuse part

In the original unilateral model keep clearance fixed and let load vary in a compact strict subinterval. Constants below use fixed units. For two stresses $\sigma_1\le\sigma_2$ let $\delta=K_2-K_1$. The second design is feasible at the first stress. Then
$$
 \boxed{\|f_2-f_1\|_1\le C\delta^{1/10},\qquad
 |J_{0,2}-J_{0,1}|\le C'\delta^{1/15}.}\tag{C16}
$$
The exponents are sufficient bounds. No optimality of those exponents is asserted. Local Lipschitz continuity of $K$ in stress follows from convexity and finiteness, giving the same exponents in stress. A19 allowed changes in clearance but gave no modulus.

Here are details including the effect of infinitely many rows. Apply U6 to transverse tests on the real line multiplied by a fixed smooth interior cutoff equal to one on $P$. This gives $\|\beta_2-\beta_1\|_{H^{-2}(\mathbb R)}\le C\sqrt\delta$ for $0\le\delta\le1$. Constants can be uniform by compactness, the U §2 affine bound, the higher strict target bound on $M$ and the common cutoff. Use a nonnegative smooth unit-mass mollifier supported on $[-h,h]$, $0<h\le1$. The $L^2$ norm of the convolved difference is at most $C h^{-2}\sqrt\delta$ by testing against $L^2$ functions and putting up to two derivatives on the kernel. The $L^1$ norm has the same bound by bounded support.

Use common C13 bounds on the interval. Discard the $h$-neighborhoods of the atoms of either measure having mass greater than $h$ in the chosen units. Their total length is at most $4 A_*\sqrt h$, so the true densities there cost at most $8U A_*\sqrt h$ in $L^1$. Outside, the discarded atoms have no convolution and the smaller atoms have total mass at most $2 A_*\sqrt h$. The two density smoothing errors together are at most $2hV_f$. Choosing $h=\delta^{1/5}$ proves the first estimate. Apply the power inequality of A19 for the second. Larger differences follow by boundedness. In particular at a zero-area load the emerging inverse-square coefficient is $O(|\sigma-\sigma_1|^{1/5})$ on that compact interval.

## 6. One scalar for existence anywhere in the load interval

One can enclose a **global** area statistic without an assumed trial set of stresses, a guessed transition or an interchange of smoothing and maximization. For any reference stiffness $k_0>0$ define
$$
 \boxed{\mathcal I_e=\sup_{\sigma_0<\sigma<I(e)}
 \frac{k_0\,J_0(\sigma)^3}{w(k_0+K(e,\sigma))^3},\qquad w=o-2e .}\tag{C17}
$$
Use $k_0=1$ N/mm, for example, with $w=10$ and $20$ mm in the two manuscript cases. The statistic is dimensionless. There is an actual positive band at **some** strict load iff $\mathcal I_e>0$. The supremum is attained in the open interval if positive. Indeed Hölder gives $J_0^3\le w K^2$. The envelope $x^2/(1+x)^3$ for $x=K/k_0$ tends to zero at both ends, with maximum $4/27$. Near the free load $K\to0$ by convex interpolation with a fixed strict design and near the rigid load $K\to\infty$ by FZ2. Use A19 inside.

The following finite enclosures converge from **both** sides.

1. For $0<\eta<1/2$ choose strict rational stresses $s_-<s_+$ with certified $K(s_-)<\eta k_0$ and $K(s_+)>k_0/\eta$, including a strictly feasible design above $s_+$. Search by §4 and finite U §9 lower dual bounds. Strict inequalities and continuity ensure success. The omitted tails contribute at most $\eta$ by the envelope and monotonicity.
2. Use a common positive lower mass bound at $s_-$, an upper one at $s_+$ and the higher strict design for the entire compact interval. In §3 use $s_+$ for upper stress bounds and a positive lower bound on the higher-target gap. This supplies common C13–C14 constants. At fixed smoothing width $h$, subdivide stress into intervals $[l,r]$. In the LP outer set of §2 use stress $l$ in the trial demands and a certified upper mass at $r$. Add a certified lower mass at $l$. Grid transport preserves mass. Every transported optimum for the interval is included. Use the resulting C15 bounds and monotone denominator bounds to enclose C17 on each interval.
3. Refine stress, the trial list, transverse grid and tent sampling mesh, with endpoint mass enclosures refined to vanishing tolerance by §4 and U §9. At fixed $h$ the tent bounds converge **uniformly** over these intervals. Otherwise choose bad intervals shrinking to a limiting stress. Any associated LP measures have a weakly convergent subsequence. Fixed trial inequalities pass to the limit and the limiting cost equals the continuous optimal budget by continuity. U1 uniqueness fixes the limit. The true measures for those intervals have the same weak limit, so all tent convolutions converge uniformly, contradicting a persistent gap. This compactness argument also covers changing maximizing stress and moving atoms.
4. Choose $h$ small enough that the common C14 bias in the normalized statistic is below the desired tolerance, then refine at fixed $h$ until the remaining interval widths meet the tolerance. This is possible by step 3 and boundedness of the cube on the relevant range. Take the maximum of lower bounds, and for the upper bound also include the tail bound. Decrease $\eta$ and the requested tolerance to zero and intersect successive enclosures.

Thus for each specified geometry C17 has a convergent real-number specification by finite inequalities and explicit scalar operations. A positive result has a finite witness. Zero may require the whole limit. The construction neither evaluates a positive witness nor proves the exact zero of C17 for the two examples. A21 gives an independent local exclusion near their rigid ceilings.

## 7. Removing row contamination with three samples

There is a faster two-sided test for the **original unilateral model**. It uses the lengths of the adjacent gaps behind C13. Keep the tent of §1, $m_h=\eta_h*\beta$ and use the zero extension of the density. Define
$$
 d_h(y)=\min\{U,m_h(y-3h),m_h(y),m_h(y+3h)\}.
$$
Then
$$
 \boxed{\|d_h-f\|_{L^1(\mathbb R)}\le h C_*,\quad
 C_*=8V_f+12V+8U,\qquad
 \left|\int d_h^{2/3}-J_0\right|
 \le(w+2h)^{1/3}(h C_*)^{2/3}.}\tag{C18}
$$
In particular the bias on the structural integral is now of order $h^{2/3}$ even with positive rows. Unlike C14 it is two-sided.

**Proof.** Each shifted average of $f$ differs from $f(y)$ by at most $|Df|([y-4h,y+4h])$ for almost every $y$. This controls the downward error since atoms are positive and $f\le U$. Exclude the $h$-neighborhoods of the at most four exceptional atoms of C13. They cost at most $8hU$ by clipping. If the unshifted window meets any atom at an endpoint of a clamped open gap of length at least $6h$, move the window center by $3h$ towards that gap. The entire shifted window lies strictly inside the gap, so the minimum is zero. If no such atom is present, all atoms contributing to the unshifted sample are nonexceptional and have only shorter adjacent gaps, or zero one-sided traces at accumulation. By [the two Hermite weights in §6](CONTACT_TRACE_REGULARITY.md) and the normalization of A16, the total mass of all such atoms is at most
$2\sum_{l<6h}l\,\operatorname{Var}_{\rm gap}R\le12h V$.
No enumeration of the actual gaps is needed. Their convolved mass costs at most this much in $L^1$. Integrate the common variation error by Fubini to get $8hV_f$. Finally the central window bounds the support to length $w+2h$ and the power inequality yields C18.

Apply the LP bounds in §2 at all three shifted arguments (using zero outside the extended support). Take the clipped minimum of lower bounds and separately of upper bounds, integrate their powers and subtract or add the C18 bias. The monotonicity of minimum justifies this even though the three LP extremizers can differ. Fixed-width convergence follows from §2. Intersect with C15. In C17 one can use the same replacement inside each stress interval, with the same endpoint tails. This is an explicit improvement of the bias, not a numerical sign determination.

## 8. A joint modulus for moving clearance and load

For parameters in a compact rectangle strictly inside the attainable region and with fixed sheet geometry, set $r=|e_2-e_1|+|\sigma_2-\sigma_1|$ in fixed normalized units. Use common bounds in C13 and C18, and extend by zero to a common interval. Then
$$
 \boxed{\|f_2-f_1\|_1\le C r^{1/6},\qquad
 |J_{0,2}-J_{0,1}|\le C' r^{1/9}.}\tag{C19}
$$
At fixed clearance one can replace $r$ by the absolute budget difference. At any zero-density point the area coefficient in D6 is consequently $O(r^{1/3})$.

To prove it, first compare both designs to the optimum at the coordinatewise smaller clearance and smaller stress. Both are feasible competitors there. The excesses are $O(r)$ since the right derivatives U14 are uniformly bounded by compactness, bounded budgets, bounded first derivatives of the exposure and a positive lower bound on $M$. A continuous scalar function on an interval with upper right derivative bounded by $C$ has increments at most $C$ times the interval length: subtract a slightly steeper line, whose minimum cannot occur before the right endpoint, then let the extra slope vanish. Apply on each coordinate, using monotonicity for the other sign. At fixed clearance the excess is the budget difference itself.

U6 with a common cutoff gives $\|\beta_2-\beta_1\|_{H^{-2}(\mathbb R)}\le C\sqrt r$ by the triangle inequality. The constants in the product argument are uniform on the rectangle by U14 and T1–T3 on a common interior band. The Fourier multiplier of the tent in angular frequency is $\operatorname{sinc}^2(h\xi/2)$, so for $0<h\le1$ the convolved difference has $L^2$ norm at most $C h^{-2}\sqrt r$. The difference of clipped minima is bounded by the sum of the three translated absolute differences. Bounded support and C18 now give
$$
 \|f_2-f_1\|_1\le 2h C_*+C h^{-2}\sqrt r .
$$
Choose $h=r^{1/6}$ for small positive $r$ and use the power inequality. This improves C16 and includes varying clearance. Constants are local and need not stay bounded on approach to a rigid ceiling.

## 9. Stronger joint estimate for both A1 reference geometries

On compact strict parameter rectangles where [A1 and A29](ALL_LOAD_PLACEMENT.md) hold, let $\rho=|\sigma_2-\sigma_1|+|e_2-e_1|$ in fixed units. With the same zero extensions,
$$
 \boxed{
 \|\beta_2-\beta_1\|_{H^{-2}(\mathbb R)}\le C\rho,\qquad
 \|f_2-f_1\|_1\le C\rho^{1/3},\qquad
 |J_{0,2}-J_{0,1}|\le C\rho^{2/9}.}\tag{C20}
$$
In particular $C_2=O(\rho^{2/3})$ near a zero-area design. These are local upper rates, not sharp transition exponents. C19 remains the bound without the spectral screen.

Here is the additional step beyond C19. Pull each measure back to the fixed interval in A29, denoting it by $\widehat\beta_\theta$. Use its normalized even field $u_\theta$ in the same coordinates. Fix one smooth cutoff equal to one on the base permitted interval and compact in the overlap. For $p\in H^2(\mathbb R)$ vary the relative opening by the product of the cutoff, $p$ and $g_\theta$, using opposite half displacements. Denote this linear map of $u_\theta$ by $V_p u_\theta$. Both signs are admissible at small amplitude. It is bounded on the full product space with norm at most $C\|p\|_{H^2}$ by the two-dimensional $H^2$ product estimate. No normalization of this variation is needed. The actual installed quadratic form is nonnegative on the whole cone and zero at $u_\theta$. Thus
$$
 M_\theta\int p\,d\widehat\beta_\theta=
 -Q_\theta(u_\theta,V_pu_\theta).
$$
The right side is Lipschitz by A29's strong field estimate. $M_\theta$ is positive and locally Lipschitz. This proves the first bound on the base interval. Pushing back costs $O(\rho)\|p\|_{H^2}$ by bounded mass, the uniform derivative bound for $p$, and bounded pullback norms. Local constants can be made uniform on compact rectangles by finite covering. In the last estimate of §8 replace $\sqrt r$ by $\rho$ and choose $h=\rho^{1/3}$. C18 and the power inequality give C20. For fixed clearance alone the same improved first estimate follows by using the quadratic supporting-line remainder of A29 in the two-sign argument of U6.

### 9.1. Another high-load tail for C17

For any certified empty collar of width $h\le w/2$ except for endpoint rows, put $C_{\rm sh}=2C_b^{2/3}/(1-2^{-5/3})$ from [A26](AREA_FORMATION.md). The C17 integrand is bounded by
$$
 \frac{k_0}{w(k_0+K)^3}
 \min\{w K^2,\ C_{\rm sh}^3(DL)^2 h^{-5}\}.
$$
More generally split at $h$ and add $(2h)^{1/3}m_h^{2/3}$ to the bound $C_{\rm sh}(DL)^{2/3}h^{-5/3}$ for $J_0$, where $m_h$ bounds the **off-cut** mass in the two collars. With no collar information one may instead insert $K$ for $m_h$. A21 gives the little-oh improvement A27 at the ceiling, without supplying a numerical stress at which a specified collar first becomes empty. These formulas preserve the distinction between a rate and an effective interval certificate.

### 9.2. A smaller stress range for the whole-load statistic

At fixed $k_0$ in C17 the entire contribution from $0<\sigma-\sigma_0\le d_*$ is exactly zero for $d_*=0.01635$ MPa at $(o,e)=(20,5)$ mm and $d_*=0.01065$ MPa at $(40,10)$ mm by [F13](FINITE_LOAD_PLACEMENT.md). Start the compact stress enclosure at $\sigma_0+d_*$, using the lower free-stress bracket and rounding the start down if needed. No low-budget tail allowance is then needed for these examples. Retain the high-load bound of §9.1. This is an exclusion, not a determination of the sign of the supremum over the remaining loads.

### 9.3. Remaining stress strip and a lower budget threshold

Use [F14–F17](FINITE_LOAD_PLACEMENT.md) in place of the earlier pair of bounds in §9.2. At every possible positive-area load the increment $d=\sigma-\sigma_0$ and total purchase $K$ must satisfy
$$
 \boxed{
 \begin{array}{ll}
 0.019639<d<0.021055,\quad K>6035 & (20,5),\\
 0.013909<d<0.016048,\quad K>769 & (40,10).
 \end{array}}\tag{C21}
$$
The units are MPa and N/mm. These are necessary conditions, including a strict upper stress bound even though the exact ceiling is unknown. Indeed at $d>d_*$ the A9 bound is strictly larger than
$$
 \frac{2L}{\beta}\left(d_*+
 \frac{d_*^2(1-d_U/\Gamma)}{d_U-d_*}\right)
$$
using $d_I<d_U<\Gamma$. The [certificate](../verification/analytical_validation/stable_slope_certificate.py) verifies the rounded-down integer bounds. The constant $\beta$ here is the free-trial scalar of F4.

For $k_0=1$ N/mm the **whole-load** statistic C17 is bounded by $6035^2/6036^3$ and $769^2/770^3$, respectively. Use $J_0^3\le wK^2$ and the decrease of $x^2/(1+x)^3$ for $x>2$. These are bounds for the stated normalization, with no probabilistic interpretation. With any reference $k_0$ the low-budget part below C21 is exactly zero.

Under A1 the same statistic has a second expression by [A35–A37](AREA_FORMATION.md). In the restricted strip of **strictly attainable** loads insert
$$
 J_0^3=\frac{DL}{c_5}\left(\int_P
       \left(\lim_{h\downarrow0}\frac{K_h(y)-K}{h^5}\right)^{1/3}
       dy\right)^3 .
$$
Exceptional points may be omitted as in A37. The order of limits is local width, integration, then supremum over strict loads. C21 eliminates most of the load interval before this test. Neither the upper bound nor the fifth-order identity proves that the remaining supremum is positive or zero.

### 9.4. Improved remaining stress and budget strip

By F18 of [FINITE_COUNT_CLOSURE.md](FINITE_COUNT_CLOSURE.md), replace the necessary conditions C21 by $0.019662<d<0.021055$, $K>12284$ for $(20,5)$ and $0.013938<d<0.016048$, $K>1563$ for $(40,10)$ (MPa and N/mm). The previous ceiling brackets are unchanged. These budget floors use the full A9 prefactor, rather than the conservative half used in C21. For $k_0=1$ the whole-load upper bounds are consequently $12284^2/12285^3$ and $1563^2/1564^3$. No sign of the remaining supremum is decided.

### 9.5. Direct segment-average improvement

F19 of [FINITE_LOAD_PLACEMENT](FINITE_LOAD_PLACEMENT.md) extends the necessary stress strips of C21 to $0.019720<d<d_I<0.021055$ and $0.014020<d<d_I<0.016048$ MPa. With the same full A9 expression as C21/F18 the new [directed certificate](../verification/analytical_validation/segment_joint_certificate.py) gives necessary budget floors $K>12855$ and $K>1635$ N/mm, respectively. For k_0=1 the whole-load statistic C17 is bounded above by $12855^2/12856^3$ and $1635^2/1636^3$. These are upper bounds only. F20–F21 supply a contact-grid relaxation and budget-root error on the strict symmetric branch, which can be combined with the F14 exposure and derivative bounds. No sign outside the certified intervals or complete C17 evaluation is claimed.


### 9.6. Positivity and exact joint maximization screen

By F22 of [FINITE_LOAD_PLACEMENT](FINITE_LOAD_PLACEMENT.md), the necessary strips for a positive reference C17 are now
$$
 0.019770<d<d_I<0.021055,\qquad K>13389,
 \quad (o,e)=(20,5),
$$
$$
 0.014090<d<d_I<0.016048,\qquad K>1702,
 \quad (o,e)=(40,10).
$$
Here stress is MPa and stiffness N/mm. For $k_0=1$ the full-load C17 bounds become $13389^2/13390^3$ and $1702^2/1703^3$. The ceilings themselves are inherited enclosures, not exact values; these restrictions and upper bounds do not decide the signs in the remaining attainable strips.

### 9.7. Amplitude-dependent denominator

[F23](FINITE_LOAD_PLACEMENT.md) sharpens the necessary restrictions to
$$
 \boxed{\begin{array}{lll}
 (20,5):&0.019790<d<d_I<0.021055,&K>13615,\\
 (40,10):&0.014120<d<d_I<0.016048,&K>1733 .
 \end{array}}\tag{C22}
$$
Use MPa for increments and N/mm for stiffness. The floors come from the increasing A9 bound using $2L/\beta$ at $L=1000$ mm. At reference stiffness one N/mm, the C17 upper bounds are now $13615^2/13616^3$ and $1733^2/1734^3$ by the decreasing envelope of §6. The upper stress enclosures imply row-only coverage greater than 93.99% and 87.98% respectively. No numerical value of the actual ceiling or sign in the remaining strips is inferred.

### 9.8. Clipping each harmonic branch

[F24](FINITE_LOAD_PLACEMENT.md) extends C22 with the same units and conventions. The necessary conditions for a positive area band are now
$$
 \boxed{\begin{array}{lll}
 (20,5):&0.019810<d<d_I<0.021055,&K>13847,\\
 (40,10):&0.014138<d<d_I<0.016048,&K>1751 .
 \end{array}}\tag{C23}
$$
With $k_0=1$ N/mm, the whole-load upper bounds in C17 become $13847^2/13848^3$ and $1751^2/1752^3$. The fractions of the attainable interval certified to be row-only exceed 94.08% and 88.09% by dividing the certified increments by the strict upper ceiling increments. This calculation concerns load interval lengths. It is not a probability of occurrence or a proof of the sign in the complementary intervals.

### 9.9. Projected chord bound

By [F30–F31](FINITE_LOAD_PLACEMENT.md) a positive band requires
$$
 \boxed{\begin{array}{lll}
 (20,5):&0.019945<d<d_I<0.021055,&K>15637,\\
 (40,10):&0.014330<d<d_I<0.016048,&K>1973 .
 \end{array}}\tag{C24}
$$
Use MPa and N/mm. This follows from strict row optimality through the indicated thresholds and monotonicity of the A9 lower bound. For C17 with $k_0=1$ N/mm replace the two bounds by $15637^2/15638^3$ and $1973^2/1974^3$. Continuous extreme-row coverage exceeds 94.72% and 89.29% of the respective load ranges by division by the strict upper ceilings for the increments. No transition is inferred.

### 9.10. Joint projection of the worst segment and the rigid field

By [F36](FINITE_LOAD_PLACEMENT.md) and the increasing A9 bound, positive area requires
$$
 \boxed{\begin{array}{lll}
 (20,5):&0.020055<d<d_I<0.021055,&K>17452,\\
 (40,10):&0.014470<d<d_I<0.016048,&K>2169 .
 \end{array}}\tag{C25}
$$
Here $d$ is in MPa and $K$ in N/mm. For C17 at $k_0=1$ N/mm the bounds become $17452^2/17453^3$ and $2169^2/2170^3$. Dividing the proven increments by the strict upper increments gives continuous extreme-pair coverage above 95.25% and 90.16% respectively. These are sufficient coverage fractions and leave the terminal signs open.

### 9.11. A two-harmonic upper ceiling

Using [F42 and F36](FINITE_LOAD_PLACEMENT.md), positive area requires
$$
 \boxed{\begin{array}{lll}
 (20,5):&0.020055<d<d_I<0.021014,&K>18163,\\
 (40,10):&0.014470<d<d_I<0.015981,&K>2256 .
 \end{array}}\tag{C26}
$$
The increments are in MPa and stiffnesses in N/mm. These follow from A9 with the same $2L/\mathfrak b$ normalization as C25, substituting the smaller upper increments. In C17 at $k_0=1$ N/mm use $18163^2/18164^3$ and $2256^2/2257^3$. The continuous extreme-pair guarantees cover more than 95.43% and 90.54% by division. The guaranteed lower endpoints are unchanged. The trial supplies no sign of the area residual in the terminal intervals.
