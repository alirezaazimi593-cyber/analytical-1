# Sharp critical capacity of point connectors with unilateral plate contact

This continues [C1–C12](LOGARITHMIC_COUNT_CAPACITY.md) and [S1–S7](SINGULAR_CLEARANCE_LAW.md). We determine the missing coefficient by pairing a positive boundary average in the lower bound with a common displacement of both sheets in the upper bound. A decomposition by logarithmic length scales extends the upper bound to arbitrary competing arrays.

## 1. Statement and conventions

Use the [manuscript](../manuscripts/optimal-connector-placement.md) §2 with fixed geometry $0<o<b$, period $L$, prescribed stress, identical sheets $D_s=Et^3/[12(1-\nu^2)]$, $0<\nu<1/2$, no initial pressure, scalar opening and no factor $1/2$ in either quadratic form. Fields are periodic $H^2$ on each entire sheet, modulo common affine motions only. The gap $g=w_1-w_2$ is nonnegative throughout the closed overlap. We optimize **only on the two extreme rows** at $\epsilon,o-\epsilon$, always interior before passage to the limit. The transverse positions are fixed by the clearance. Longitudinal coordinates, row counts and nonnegative individual stiffnesses are free.

Use $G=1$, $q=2\pi/L$ and the clamped-gap screen
$$
 (1-\nu^2)q^2+2(1-\nu)(\pi/o)^2>q^2 .
$$
On the cone with zero gap on both physical edges write $p=(g_y(x,0),-g_y(x,o))\ge0$, $T_s=\|p\|_{L^2(dx)}^2$ summed over edges and $F_s(k)=\min(B+kT_s)$. As in S2, $F_s(0)=\sigma_E$, $F_s(\infty)=\sigma_C$ (full compatibility). For $\sigma_E<\sigma<\sigma_C$, $\kappa_\star$ is the unique positive root $F_s(\kappa_\star)=\sigma$. No odd-sector or simple-orbit hypothesis is needed.

Let $n=\lfloor N/2\rfloor$, $h=L/n$, $H_0=\log(h/\epsilon)$, $n\to\infty$, $\epsilon\downarrow0$, and $H_0/n\to\rho\in(0,\infty)$. Write $F^{opt}_{N,\epsilon}(K)$ for the supremum of the first stress over at most $N$ sites of total stiffness at most $K$, and $\Sigma_N$ for the rigid version. Set
$$
 z=1+\nu,\qquad
 A=\frac14+\frac{6}{12-z^2},\qquad
 r=\frac{L\rho A}{\pi D_s},\qquad
 k_{\rm eff}=(\kappa^{-1}+r)^{-1}. \tag{H1}
$$
Here $\epsilon^2 K/(2L)\to\kappa\in(0,\infty]$. Rigidity means exact zero at the samples and uses $\kappa^{-1}=0$. In mm and N, $K$ is in N/mm, $D_s$ in N mm, $\kappa$ in N, $r$ in inverse N. If using $D_r=D_s/2$, the multiplier of $L\rho/D_r$ in $r$ is $A/(2\pi)$.

**Theorem.** Uniform grids with $n$ sites on each row, equal stiffness $K/(2n)$ and arbitrary row phases attain the limiting optimal stress:
$$
 \boxed{\lim F^{grid}_{N,\epsilon}(K)=
 \lim F^{opt}_{N,\epsilon}(K)=F_s(k_{\rm eff}),\qquad
 \lim\Sigma_N=F_s(1/r).} \tag{H2}
$$
For scaled stiffness tending to zero only an upper bound by $\sigma_E$ is asserted here, since the unscaled row stiffness need not diverge. The critical count and budget consequences are in §6. The scalar map in H1 is elementary. The macroscopic unilateral spectrum $F_s$ remains the full plate problem.

## 2. A positive observation that gives the sharp grid lower bound

Use inward coordinate $y$ at either edge in this section. On the periodic line let $P_\epsilon$ have Fourier multiplier $e^{-|k|\epsilon}$. Its kernel is $(1-a^2)/(L(1-2a\cos(qx)+a^2))$ with $a=e^{-q\epsilon}$, positive with unit integral. For $0\le\alpha\le1$, form the continuous observation
$$
 D^\alpha_\epsilon g=
 \frac{g(\cdot,\epsilon)-(1-\alpha)g(\cdot,0)
                  -\alpha P_\epsilon g(\cdot,0)}{\epsilon}
 \ \le\ \frac{g(\cdot,\epsilon)}{\epsilon}. \tag{H3}
$$
The inequality holds at every actual sample, including rigid ones. In continuum $L^2$ the first divided difference converges to $p$ on the bounded minimizing sequences of C8. The added term vanishes: $(I-P_\epsilon)/\epsilon$ maps $H^1$ to $L^2$ with norm at most one, and the fixed-edge traces converge strongly in $H^1$ to zero by compactness of the $H^{3/2}$ trace and dense sampling. Thus the continuum limit is unchanged.

In a transverse mode with rescaled step $s=|k|\epsilon\to0$, H3 in scaled coordinates tends to $S+\alpha V$ on each sheet, where $V,S$ are its value and inward derivative at zero. Indeed the derivative error is $O(\sqrt{s})$ in energy dual norm and $(1-e^{-s})/s\to1$. The half-line and whole-line value/slope matrices from C6 are respectively
$$
 M=\begin{pmatrix}2&z\\z&2\end{pmatrix},\qquad 4I .
$$
The gap signs cancel in the self-compliance. With $d=4-z^2$, the dimensionless limiting compliance is
$$
 D(\alpha)=(\alpha,1)(M^{-1}+I/4)(\alpha,1)^T
 =\left(\frac14+\frac2d\right)(1+\alpha^2)-\frac{2z\alpha}{d}.
$$
Its minimizer and minimum are
$$
 \alpha_*=\frac{4z}{12-z^2}\in(0,1),\qquad D(\alpha_*)=A . \tag{H4}
$$
In particular $3/4<A<A_f$ in the notation of C5. The sign of the added value term matters. A negative averaging weight would not justify H3.

For precision, the two-edge transverse compliance matrix at $\alpha_*$ obeys
$$
 D_s |k| R_k^\alpha=A I+o(1)
 \quad (|k|\to\infty,\ |k|\epsilon\to0),\qquad
 D_s|k|\|R_k^\alpha\|\le C\min(1,(|k|\epsilon)^{-2})
$$
for large $|k|$. This follows by the separated-neighborhood argument of C6 applied to the value and derivative together. For $s\ge1$ the three value coefficients are bounded by $2/s$ in rescaled coordinates. Hence the two signs of the aliases $m=j+\ell n$, $\ell\ne0$, give $rI+o(1)$ for each fixed residue $j$ by C7, also with different grid phases. In particular the leading harmonic sum is $L\log(h/\epsilon)/(\pi n)$.

Here are the limiting steps. Scaled sampled openings, weighted by $h$, have weak densities $a_0\ge0$ with squared norm bounded by the lower limit of the sampled squared norms, as in C8. For rigid arrays $a_0=0$. For any fixed vector trigonometric test $v$, the defect between its sampled and continuum H3 pairings has squared modulus at most
$$
 (r+o(1))\|v\|_2^2 B_{\rm alias}[u_n].
$$
This uses disjoint residues and $B=L\sum B_m$ with Fourier coefficients normalized by $1/L$. Extract the pairing limits on the trigonometric basis. The bound extends the sampled limit to an $L^2$ density $d_0$. Apply H3 to nonnegative tests and use positive Fejér approximation to get $d_0\le a_0$. Keep finitely many low modes separate from the aliases, use weak lower semicontinuity there, then exhaust the low modes and take the dual supremum in $v$. The limiting lower energy is at least
$$
 B[u]+\|d_0-p\|_2^2/r+\kappa\|a_0\|_2^2
 \ \ge\ B[u]+k_{\rm eff}\|p\|_2^2 .
$$
The pointwise minimization uses $p\ge0$, $a_0\ge0$, $d_0\le a_0$. Infinite scaled stiffness forces $a_0=0$. The compactness and normalization are those of J1, since bounded $B$ and bounded scaled samples still control both relative affine coefficients. This proves the required grid lower bound without any point trace of a general plate slope.

## 3. Matching angular field without changing the gap

Work first near one projected site. Call the sheet crossing the edge I and the sheet ending there F. Multiply both local displacements by the same sign so that $g=I-F$ and use inward $y$. Resolve the half-disk by $0\le\theta\le\pi$, $y=s\sin\theta$, with $s$ the polar radius. Put
$$
 \phi(\theta)=(1-2\theta/\pi)\cos\theta+(2/\pi)\sin\theta .
$$
Then $\phi(0)=\phi(\pi)=1$, both endpoint derivatives vanish, and $\phi''+\phi=(4/\pi)\sin\theta$. Extend $s\phi$ evenly across $y=0$ on I. The traces and first derivatives match. Inside the overlap add the **same** angular field on both sheets, so that no sign constraint is changed.

For a unit logarithmic slope change the bulk profiles, up to affine terms, are
$$
 I:\ a y\log s+c\,s\phi,\qquad
 F:\ -b_1 y\log s+c\,s\phi,\qquad a+b_1=1.
$$
The radial logarithm can use any reference length. The orthonormal polar Hessian of $s\phi$ has only the angular diagonal $(4/\pi)\sin\theta/s$. For $y\log s$ its two diagonal entries are $\sin\theta/s$, its off-diagonal $\cos\theta/s$. In the density $(1-\nu)|D^2w|^2+\nu(\Delta w)^2$, the mixed term on I cancels by parity. On F its angular integral is $-4zb_1 c$. The angular square contributes $16c^2/\pi$ on I and $8c^2/\pi$ on F. Thus the coefficient per unit log length divided by $D_s$ is
$$
 E=4\pi a^2+2\pi b_1^2-4zb_1c+24c^2/\pi .
$$
First choose $c=\pi zb_1/12$. This leaves $4\pi a^2+\pi(2-z^2/6)b_1^2$. Consequently
$$
 a=\frac1{4A},\qquad b_1=1-a,\qquad
 \min E=\frac\pi A . \tag{H5}
$$
This independently matches the dual coefficient. The role of the common term is to relax the bending energy while the opening still follows a nonnegative radial cutoff.

More explicitly, in an annulus $t<s<T$ of log width $W=\log(T/t)$ let $\chi$ decrease from one to zero as in C9, constant in the core and outside. In the bulk its log derivative is $-1/(W+O(1))$. Use $\eta=-\partial_{\log s}\chi$, zero at both ends with smooth transitions of unit log width and derivatives through order two bounded by $C/W$. For a fixed smooth edge-zero trial with slope $p_i$ at the center use
$$
 \delta I=-a\chi g+c p_i\eta s\phi,\qquad
 \delta F= b_1\chi g+c p_i\eta s\phi . \tag{H6}
$$
Extend $g$ smoothly onto the wing for I (one common smooth extension at that edge). Signs are restored after the local construction. For the linear part $g=p_i y$, H5 gives energy $D_s p_i^2(\pi/(AW)+O(W^{-2}))$, since the transition annuli have bounded log length. The Taylor remainder has bounded second derivatives after multiplication by $\chi$, using $O(s^2),O(s),O(1)$ for its first three Taylor bounds. Inside the core its Hessian is bounded as well. The relative correction is exactly $-\chi g$. The construction is valid for both edges, including reflections.

## 4. Uniform treatment of arbitrarily clustered sites

We give the details because independent disjoint disks about every site would impose a spacing hypothesis. Fix any layout with $M\le N$ sites including multiplicities. Work separately on each projected edge circle. Choose
$$
 R=h/16,\qquad H=\log(R/(4\epsilon)),\qquad
 m=\lfloor H^{2/3}\rfloor,\qquad W=H/m .
$$
Use $m$ consecutive blocks $[t,T]$ partitioning $[4\epsilon,R]$ in log radius, $T/t=e^W$. Thus $H\sim\rho n$, $W\to\infty$, $\log N=o(W)$, $N/m^2\to0$. The two edge neighborhoods are disjoint and the crossing sheet contains the full disks eventually.

In one block group successive projected points across cyclic gaps $\le4T$. There is a separating gap on each nonempty edge since $4TN<L$ eventually. Call a gap in a group **intermediate** when $t/(10N)<\mathrm{gap}\le4T$. Groups without intermediate gaps have diameter at most $t/10$ along the group arc. For each such group choose one of its sites as center and use H6. All the corresponding connectors lie in the core. The remaining groups are split at their intermediate gaps into pieces of diameter at most $t/10$. A group containing $j\ge1$ intermediate gaps has $j+1\le2j$ pieces.

For each remaining group use **one** smooth cutoff of the union of the $3t/2$ neighborhoods of its projected sites, mollified at radius $t/4$ as in C1. Use the same radial split $-a\chi g,b_1\chi g$ with no angular term. The cutoff is one at distance $\le t$ from the set and zero beyond $2t$; it has derivative bounds $C/t,C/t^2$. Its support has area at most $C t^2$ times the number of pieces. Since $|g|\le C_u t$ there, the energy is at most $C_u$ times the number of pieces. This estimate is uniform in multiplicities. A fixed positive cyclic gap can be intermediate in at most $1+ (W+\log(40N))/W$ blocks, rounded up, by the geometric spacing of the lower radii. A zero gap never qualifies. The total number of these pieces over all blocks is therefore $O(N)$.

In each block the group supports are disjoint. Across blocks, all derivative supports of the cutoffs and all angular corrections lie where the distance to the complete projected set on that edge is between $0.9t$ and $T$. For H6 this uses the group diameter bound and separation from other groups. For union cutoffs it follows from the mollification radii. Consequently at most two adjacent blocks have active derivatives at a point. Core terms of the form $\chi D^2g$ need separate treatment below.

Sum all block corrections with weight $\lambda/m$ each, $0\le\lambda\le1$. At any overlap point the new gap is $(1-\lambda m^{-1}\sum\chi)g$, with the sum at most $m$ and exactly $m$ at each sample. Thus the cone is preserved and the work at every site is multiplied by $(1-\lambda)^2$, including for unequal stiffnesses. At $\lambda=1$ all rigid constraints hold exactly.

Here is the squared-energy bookkeeping for this sum.

* The terms of the union corrections involving derivatives of cutoffs have combined energy $O_u(N/m^2)=o(1)$ by bounded overlap and the piece count. All terms with undifferentiated cutoffs times bounded second derivatives, including core remainders, are bounded after averaging and supported on area $O(NR^2)=o(1)$. The differentiated Taylor remainders in H6 are also bounded after averaging on this set.
* For the leading linear and angular parts of H6, delete strips of fixed log width, say two, at both block endpoints when computing the bulk sum. The deleted parts have combined energy $O_u(mN/(m^2 W^2))=o(1)$ by bounded overlap. The remaining derivative supports are disjoint even across blocks by the distance bounds. Thus no factor from overlap multiplies the leading coefficient.
* There are at most $N$ chosen centers per block. Their squared slope sum is bounded by the sum over **all** projected sites with multiplicity. The $O(W^{-2})$ errors in H6 sum to $o(1)$ after the weights. All negligible cross terms vanish by Cauchy–Schwarz. The perturbations have bounded gradients after averaging and support of vanishing area, hence vanish in $H^1$. The base-field bending cross term vanishes by the same support estimate and bounded correction energy.

Writing $p_i$ for the inward slope of the smooth trial at site projection $i$, we obtain, uniformly in the layout,
$$
 G[\widetilde u]=1+o(1),\qquad
 B[\widetilde u]\le B[u]+
 \frac{\pi D_s\lambda^2}{A H}\sum_{i=1}^M p_i^2+o(1). \tag{H7}
$$
Indeed $m/(m^2 W)=1/H$. All trial constants can be taken uniform under longitudinal translations and sheet reflection. This argument spends at most one local capacity per site per block even when most projected points are much closer than $h$.

## 5. From a local comparison to the optimal layout

Translate the fixed trial uniformly over the period and average with its reflected sheet exchange (reverse the displacement signs on exchange to preserve the gap). Construct H7 for each trial on the **fixed** layout. At each site the mean $p_i^2$ is $T_s[u]/(2L)$, and the mean of $g(x_i,y_i)^2/\epsilon^2$ is $T_s[u]/(2L)+o(1)$ by smooth Taylor expansion. The lowest quotient is bounded by the ratio of averaged numerator and denominator. For finite limiting $\kappa$, $N/(2LH)\to1/(L\rho)$, so
$$
 \limsup F^{opt}_{N,\epsilon}(K)
 \le B[u]+\big[\lambda^2/r+\kappa(1-\lambda)^2\big] T_s[u] .
$$
For infinite scaled stiffness or rigid layouts take $\lambda=1$, with exactly zero sample work. Otherwise minimize at $\lambda=\kappa r/(1+\kappa r)$. Approximate the minimizer at $k_{\rm eff}$ by the smooth admissible edge-zero trials of J4, normalizing $G$ and using continuity of slope traces. Send the approximation error to zero **after** the count limit. This proves H2 together with §2. At zero scaled budget the unmodified edge trial gives the asserted upper bound. The proof optimizes over deterministic layouts; averaging tests against each competitor does not require a randomized design.

## 6. Inversion, feasibility and loss from clustering

Let $K^\star_{R,N}$ be the minimum budget infimum, infinite if infeasible, and let $N_{\min}$ require a finite budget. Define
$$
 \rho_c=\frac{\pi D_s}{L A\kappa_\star}.
$$
For a fixed intermediate stress the strict increase in S2 below $\sigma_C$ and H2 yield
$$
 \boxed{\lim\frac{\epsilon^2 K^\star_{R,N}}{2L}=
 \begin{cases}
 \kappa_\star/(1-\rho/\rho_c),&0<\rho<\rho_c,\\
 +\infty,&\rho\ge\rho_c .
 \end{cases}} \tag{H8}
$$
Below the threshold, test fixed scaled budgets just below and above the root. The latter are eventually feasible by the grid lower bound, the former excluded uniformly by the optimized upper bound. At equality every bounded scaled budget has limiting optimal stress strictly below target, while the rigid limit equals the target. Eventual finite feasibility **at equality** is not decided by the leading law. Strictly above it even rigid layouts eventually fail. With J2 and C3 this also makes $\log_+(h/\epsilon)/n\to0$ necessary and sufficient for recovery of the continuous scaled cost along joint paths with $n\to\infty$, by subsequence extraction.

For $n$ rounded from $\log(L/\epsilon)/\rho$ the actual log ratio tends to $\rho$. Bracket $\rho_c$ on either side and use monotonicity in the allowed count to get
$$
 \boxed{\lim_{\epsilon\downarrow0}
 \frac{N_{\min}(\epsilon,\sigma)}{\log(L/\epsilon)}
 =\frac{2}{\rho_c}=\frac{2L A\kappa_\star}{\pi D_s}.} \tag{H9}
$$
With an imposed scaled budget $\kappa>\kappa_\star$, the same count argument gives $2/[\rho_c(1-\kappa_\star/\kappa)]$ instead. For $\kappa\le\kappa_\star$ no bounded count-to-log ratio can suffice in the limit. These are leading equivalents only. Solving $H_0/n=\rho_c$ gives $W_0(\rho_c L/\epsilon)/\rho_c$ for the nominal per-row scale, without any implied second-order accuracy or integer rounding rule.

There is also a necessary spacing condition. Let $J_n$ count same-row cyclic gaps (including zeros) of length at most $h e^{-\delta n}$ for fixed $0<\delta<\rho$. In every block with $t\ge10N h e^{-\delta n}$ each such gap joins two members of the same group. There are $(\delta/\rho+o(1))m$ such blocks. The number of H6 centers in each is at most $M-J_n$ since the short gaps form disjoint chains. In the averaged bound of §5 use the actual center count in each block. If $M/N\to\mu$ and $J_n/N\to j$ on a subsequence, the coefficient of $\lambda^2/r$ becomes at most $\mu-j\delta/\rho$. Thus a positive fraction of exponentially close gaps or a positive fraction of unused sites strictly lowers the optimal limiting stress whenever $F_s(k_{\rm eff})<\sigma_C$ and $\kappa>0$, by testing the same optimal $\lambda$ and a minimizer with $T_s>0$. This is a necessary condition, not uniqueness of the grid.

## 7. Checks and limits

The two signs of the Fourier modes supply $1/\pi$, the two rows supply $2L$, and the shared angular field enters three half-disks. Both bounds give the same $A$. As $\rho\downarrow0$ the compliance vanishes; as $\rho\to\infty$ even the rigid coefficient tends to zero. For $0<\nu<1/2$ the averaging weight is strictly inside the positive interval. The following exact rational checks of H4–H5 use polynomial identities after clearing denominators.

~~~python
from fractions import Fraction as F
# Both sides are rational functions. After clearing denominators
# the degrees of the residuals below are < 12.
for j in range(1,14):
    z = 1 + F(j,28)
    d = 4-z*z
    A = F(1,4)+6/(12-z*z)
    alpha = 4*z/(12-z*z)
    assert 0<alpha<1
    D = F(1,4)+2/d
    assert D*alpha == z/d
    assert D*(1+alpha**2)-2*z*alpha/d == A
    a = 1/(4*A)
    b = 1-a
    c = z*b/12  # angular coefficient divided by pi
    E = 4*a*a+2*b*b+24*c*c-4*z*b*c
    assert 48*c == 4*z*b
    assert 8*a == 4*b-4*z*c
    assert E*A == 1
    assert F(3,4)<A<D
    assert c == alpha/(8*A)
print('Exact polynomial checks passed')
~~~

No finite-count tolerance, exterior placement transition, fixed-positive-clearance near-ceiling exponent or numerical evaluation of $F_s$ follows from H1–H9. The [compatible-ceiling expansion](ROTATIONAL_CEILING.md) evaluates the leading macroscopic factor as the target subsequently approaches $\sigma_C$.

## Equality-limit paths

[FINITE_COUNT_CLOSURE.md §6](FINITE_COUNT_CLOSURE.md) constructs two diagonal paths with the same limiting critical ratio rho_c, one finite-feasible and one rigid-infeasible, using strict H2/H8 comparisons. Thus no path-independent finite feasibility conclusion at limiting equality is possible; an exact prescribed equality schedule is still undecided. An unrounded constant-plus-o(1) expansion for the integer count over all continuous clearances is impossible; no log-log coefficient is claimed.
