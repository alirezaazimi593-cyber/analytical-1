# First loss of optimality occurs strictly below the edge ceiling

For the periodic, identically compressed Kirchhoff–Love sheets of manuscript §2, let $d_c(\epsilon)$ denote $d_{\rm end}(\epsilon)$ of (E12), the infimum of target increments where the extreme pair costs strictly more than unrestricted placement. Use the invisible-ceiling increment if the set is empty. Use both sheet fields on their full widths, retain relative affine opening, and normalize $G[u]=1$. Assume $0<o<b$, $0<\nu<1/2$ and $\sigma_0<\sigma_E<\sigma_C$, with the attainability and compactness hypotheses of [the clearance theorem](SINGULAR_CLEARANCE_LAW.md). Here $K_R^\star$ optimizes positive stiffness measures on the two extreme lines and $K_P$ on the entire permitted strip, with unrestricted connector count. In particular $K_P(\sigma_E,\epsilon)\to K_P(\sigma_E,0)<\infty$ by (S8). A single uniformly affordable competitor reaching $\sigma_E$ suffices in place of (S8).

## 1. A feasible opening variation

Let $u_E$ minimize $B$ at $G=1$ with nonnegative gap $g_E$ and zero gap at both overlap boundaries. Attainment follows by the two endpoint conditions controlling the relative affine part, second-order Poincaré on each sheet modulo affine motion, weak lower semicontinuity and compactness in $H^1$. Let $P_0$ be longitudinal averaging on each whole sheet. Set
$$
 \bar u=P_0u_E,\qquad \bar g(y)=L^{-1}\int_0^L g_E(x,y)\,dx,\qquad
 c=\max_{0\le y\le o}\bar g(y),\qquad b_0=B[\bar u].
 \tag{T1}
$$
The strict inequality $\sigma_E<\sigma_C$ implies that $g_E$ is nonzero. Its continuity and nonnegativity give $c>0$. Since $\bar g(0)=\bar g(o)=0$, this mean gap has nonzero second derivative in $L^2$. In particular $b_0=L D_s\sum_i\int_{I_i}|(P_0w_{E,i})''|^2>0$. The longitudinally uniform elastic coefficients give $B(u_E,\bar u)=b_0$. The prescribed purely axial geometric form annihilates every $x$-independent field.

Choose the rigid relative translation $r$ with $Cr=1$, and put $u_\alpha=u_E+\alpha(c r-\bar u)$ for $\alpha\ge0$. Its gap is $g_E+\alpha(c-\bar g)\ge0$ everywhere. Thus $G[u_\alpha]=1$, and direct polarization gives
$$
 B[u_\alpha]=\sigma_E-2\alpha b_0+\alpha^2 b_0,\qquad
 Cu_\alpha(x,0)=Cu_\alpha(x,o)=\alpha c .
 \tag{T2}
$$
Physically, relaxing part of the mean transverse bending saves energy to first order. A compensating rigid opening preserves nonpenetration, and the induced boundary spring work starts at second order. Positivity of the mean gap is essential to this construction.

## 2. Strict separation of the first transition

Every measure of total stiffness $M$ on the two boundary lines stores exactly $M c^2\alpha^2$ on (T2). Minimizing this trial energy over $\alpha$ gives
$$
 \alpha_M=\frac{b_0}{b_0+M c^2},\qquad
 \Delta(M)=\frac{b_0^2}{b_0+M c^2},\qquad
 F_0(M/(2L))\le\sigma_E-\Delta(M).
 \tag{T3}
$$
All three expressions are independent of the scale of the original mode once $G=1$ is imposed. In particular $0<\Delta(M)\le \sigma_E-\sigma_0$. At the auxiliary zero-clearance design, the budget necessary to reach $\sigma_E-\delta$ is at least $(b_0^2/\delta-b_0)_+/c^2$ for $0<\delta<\sigma_E-\sigma_0$. No separation from the next free eigenvalue is needed.

Write $M_E=K_P(\sigma_E,0)$. Choose any $M>M_E$. For sufficiently small positive clearance a strip design of budget strictly less than $M$ attains $\sigma_E$. For the two extreme rows the same fixed trial $u_{\alpha_M}$ has spring work at most $M(\alpha_M c+o(1))^2$ uniformly over all distributions of this budget: its continuous gap converges uniformly to its constant boundary values along both approaching rows. Thus the extreme pair of budget $M$ fails at every fixed $\tau\in(\sigma_E-\Delta(M),\sigma_E]$ for sufficiently small clearance. The unrestricted competitor already reaches $\tau$. Monotonicity in purchased stiffness gives a strict budget advantage. Take the infimum over these fixed targets, then let $M\downarrow M_E$. This proves
$$
 \boxed{\limsup_{\epsilon\downarrow0}d_c(\epsilon)
 \ \le\ \sigma_E-\sigma_0-\frac{b_0^2}{b_0+M_Ec^2}
 \ <\ \sigma_E-\sigma_0.} \tag{T4}
$$
The same trial proves strict loss over the fixed interval $(\sigma_E-\Delta(M_E),\sigma_E)$ at zero clearance. At any fixed target strictly below $\sigma_E$, (S5) and (S8) give convergence of both inverse budgets (use strict increase of $F_0$ below its ceiling, by the minimizing-field argument of (S2)). Hence $\limsup d_c(\epsilon)\le d_c(0)$, with $d_c(0)$ the first strict loss for the auxiliary boundary problem. Continuity of budget values by itself does not give the opposite inequality for the first zero of their difference. Equation (T4) disproves the proposed matching lower bound even if the first-transition location has no limit. At $\sigma_E$ itself, (T3) and fixed-budget continuity give divergent extreme-row cost; (S3) gives $\epsilon^2K_R^\star(\sigma_E,\epsilon)\to0$.

## 3. Finite-clearance and geometry-only bounds

For uniform extreme rows of total mass $M$, let
$$
 J=\sqrt{\frac{2o\,\sigma_E}{3L D_s(1-\nu^2)}}.
$$
For a transverse function with both endpoint values zero, the Dirichlet inverse of $-\partial_{yy}$ has squared kernel norm at $y$ equal to $y^2(o-y)^2/(3o)$. This follows by integrating the squared linear pieces $s(o-y)/o$ and $y(o-s)/o$ on the two sides of $y$. Apply Cauchy–Schwarz slice by slice and integrate in $x$. The completed plate energy gives $\int_\Omega |g_{E,yy}|^2\le 2\sigma_E/[D_s(1-\nu^2)]$. Therefore $L^{-1/2}\|g_E(\cdot,y)\|_2\le J\min(y,o-y)$. As $0\le Cu_\alpha\le g_E+\alpha c$, optimizing the resulting quadratic gives the finite-clearance bound
$$
 F_\epsilon(M/(2L))
 \le \sigma_E+M J^2\epsilon^2
 -\frac{(b_0-M cJ\epsilon)_+^2}{b_0+M c^2}. \tag{T5}
$$
The uniformly distributed equal rows maximize the first stress among all two-line distributions of mass $M$: translate, reflect with sheet interchange and compatible sign change preserving the gap, then average. Feasibility at a given target is linear in the design measure. Thus (T5) is also an upper bound for this best restricted stress. The notation $M$ denotes total stiffness (N/mm), $\Delta$ a stress (MPa), and $\epsilon$ a transverse length (mm).

A strict margin can even be obtained without computing $u_E$ or the optimal measure. Choose $U,\sigma_+$ with $\sigma_E\le U<\sigma_+<\sigma_C$. Let $k_A>0$ be a full-area stiffness density **bilaterally** stable at $\sigma_+$, for example (E8). Its mass is $M_A=k_A Lo$, so $M_E\le M_A$. Define $C_s=o^3/(24LD_s)$. Then
$$
 \boxed{\limsup_{\epsilon\downarrow0} d_c(\epsilon)
 \le\sigma_E-\sigma_0-
 \frac{\sigma_+-U}{2 M_A C_s(1+M_A C_s)} .} \tag{T6}
$$
Indeed the one-dimensional kernel norm squared is bounded by $o^3/48$. Since $\|\bar g''\|_2^2\le2b_0/(L D_s)$, it gives $c^2\le C_s b_0$. To bound $b_0$ from below use longitudinal Fourier orthogonality with $q=2\pi/L$. The zero harmonic has $G=0$. For $|m|\ge2$ the free elastic quotient is at least $(D_s/t)(1-\nu^2)(mq)^2>\sigma_+$: the constant-transverse compatible trial gives $\sigma_C\le D_s q^2/t$. Bilateral area stability applies separately to the real fundamental harmonic $P_{\pm1}u_E$. Consequently $B[u_E]-\sigma_+G[u_E]+k_A\int_\Omega|P_{\pm1}g_E|^2\ge0$. Nonnegativity of the full gap gives a useful bound on its fundamental: with $g_1(y)=L^{-1}\int g_E(x,y)e^{-iqx}\,dx$, one has $|g_1(y)|\le\bar g(y)\le c$. Parseval now gives
$$
 \sigma_+-U\le k_A\int_\Omega |P_{\pm1}g_E|^2
 =2k_A L\int_0^o |g_1(y)|^2\,dy
 \le2M_A c^2\le 2M_A C_s b_0 .
$$
Insert this into $\Delta(M_E)=b_0/(1+M_E c^2/b_0)$ to obtain (T6). $M_A C_s$ is dimensionless. For the reported overlaps of 20 and 40 mm, respectively, admissible pairs $(U,\sigma_+)$ in MPa are $(1.514995,1.514997)$ and $(1.510060,1.510062)$ by the previously enclosed moment-release trials and compatible roots (S10). Thus both geometries admit a positive bound involving only the stated inputs and (E8), even without an evaluated $\sigma_E$ or a computed transition stress.

The separation also gives a sufficient **positive** clearance interval. Denote the subtracted stress in (T6) by $D_*$, put $J_U^2=2oU/[3L D_s(1-\nu^2)]$, and use $M=M_A$ in (T3). One has $M(\alpha_Mc)^2\le\Delta(M)$ and $\Delta(M)\ge D_*$. Hence on the fixed trial $\alpha_M$ the extra work on the approaching rows is at most $2\sqrt{M\Delta(M)}J_U\epsilon+M J_U^2\epsilon^2$. It is at most $\Delta(M)/2$ when
$$
 \epsilon\le(\sqrt{3/2}-1)\frac{\sqrt{D_*/M_A}}{J_U}.
$$
Impose also $\epsilon\le\min(o/4,\theta/(2k_A C_B),r_*/(2k_A C_G))$, using the explicit $C_B,C_G$ following (E8), $\theta=(\sigma_+-U)/(2\sigma_+)$ and $r_*=(\sigma_+-U)/2$. The trimmed area then reaches $U$ with mass strictly less than $M_A$, whereas the extreme pair of mass $M_A$ has first stress at most $\sigma_E-D_*/2$. Every target in $(\sigma_E-D_*/2,\sigma_E]$ exhibits strict loss throughout this clearance interval.

For reproduction, the following directed evaluation uses the previously certified stress brackets without a new eigenvalue or contact solve. Run with assertions enabled from verification/analytical_validation and the existing mpmath dependency. With the conservative area density (E8), the guaranteed separations exceed $10^{-119}$ MPa and $2\times10^{-121}$ MPa respectively. These very small numbers quantify the conservatism of this fully explicit bound. They do not estimate the actual separation.

~~~python
from edge_clearance_transition import D, L, area_upper, rat
from mpmath import iv

for overlap, trial, target, compatible_lower in [
    ('20', '1.514995', '1.514997', '1.514999285718673950'),
    ('40', '1.510060', '1.510062', '1.510064687761057987'),
]:
    o, U, s, lower = map(rat, (overlap, trial, target, compatible_lower))
    M = L * o * area_upper(o, lower, s)
    H = M * o**3 / (24 * L * D)
    margin = (s - U) / (2 * H * (1 + H))
    assert margin > rat('1e-119' if overlap == '20' else '2e-121')
    print(overlap, iv.nstr(margin, 12))
~~~

## 4. Implications

A rigid-edge ceiling tests stability of fields with exactly zero edge gap. Finite stiffness competes with inward placement well before that rigid limit is attained. Equation (T4) locates a strict interval of loss, without selecting a pressure branch or assuming that optimal layouts change only once. Neither its width nor (T6) is asserted sharp. Finding the actual first transition for a specified clearance requires the global budget comparison. The strict-loss proof permits a competitor with a continuous distribution; a sufficiently stiff interior pair is also uniformly affordable if its invisible ceiling exceeds $\sigma_E$, by (E11). The result does not require a third row.
