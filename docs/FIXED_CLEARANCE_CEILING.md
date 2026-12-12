# Fixed-clearance ceiling: sharp cubic inverse law and shape derivative

Continuation of [F10](FINITE_LOAD_PLACEMENT.md) and [A9–A10](ALL_LOAD_PLACEMENT.md). This is a different limit from [R4](ROTATIONAL_CEILING.md). We keep both outer clearances and the central strip width strictly positive while stiffness increases. The proof uses a unilateral boundary layer on the **inside** of the permitted strip and a moving-cut derivative on its **outside**.

## 1. Result

Use [manuscript §2](../manuscripts/optimal-connector-placement.md) exactly: period $L$, identical periodic Kirchhoff–Love sheets on $[o-b,o]$ and $[0,b]$, $0<o<b$, $0<\nu<1/2$, fixed uniform compression, thickness $t$, $D=D_r=D_s/2$, $q=2\pi/L$. The fields are full periodic $H^2$ pairs modulo common affine displacements only. The gap $g=w_1-w_2$ is nonnegative on the whole overlap, initially touching without pressure. Retain the relative affine modes. Use $B,G$ without the common half, $G=1$. Set $e=\epsilon\in(0,o/2)$, $P=[e,o-e]$. Write $I(e)$ for the least stress with $g=0$ throughout $P$, $\sigma_C$ for full compatibility and $\sigma_0$ for free buckling. Let $F_R(K)$ use two uniform rows of density $\Lambda=K/(2L)$ each, and $F_P(K)$ be the supremum over all positive measures of mass at most $K$ anywhere in the permitted strip. Translation and reflection averaging make $F_R$ optimal among two-row measures. No simple-orbit, odd-sector, initial spectral isolation or assumed contact-set hypothesis is used below.

Define
$$
 S(e)=-I'_+(e),\qquad
 \ell=(D/\Lambda)^{1/3},\qquad
 a=6^{1/3},\qquad c=a/2=(3/4)^{1/3}.
$$
Then $\sigma_0<I(e)<\sigma_C$, the right derivative exists and $0<S(e)<\infty$. The leading laws are
$$
 \boxed{I(e)-F_Y(K)=c\,S(e)\ell+o(\ell),\qquad Y=R,P.} \tag{FZ1}
$$
Consequently at $\Delta=I(e)-\sigma_\star\downarrow0$,
$$
 \boxed{K_R^\star\sim K_P^\star=K_\infty^\star
 \ \sim\ \frac{3 L D}{2}\frac{S(e)^3}{\Delta^3}.} \tag{FZ2}
$$
Here the equality identifies the two names for the unrestricted continuous budget. Equivalently $F_Y(K)=I(e+c\ell)+o(\ell)$. A finite spring density costs the same leading stress as moving the rigid cuts inward by $c\ell$. In mm and N, $D$ is N mm, $\Lambda$ is N/mm², $\ell$ is mm, $S$ is stress/mm and FZ2 is N/mm. An exact volume formula for $S$ and an analytical closed-limit evaluation are given below. The ceiling itself generally involves an obstacle problem.

## 2. Strict ceilings and compactness

In a region of overlap, holding the mean displacement fixed gives the gap coefficients $D$ and $t/2$ for bending and geometric work. On a strip clamped in the transverse direction the Poisson determinant integrates to zero, by periodicity and the clamped traces. Thus the gap bending is
$$
 D\int(g_{yy}^2+2g_{xy}^2+g_{xx}^2)
 \ \ge\ D q^2\int g_x^2 ,
$$
strict for nonzero clamped gap. The common transverse constant cosine gives $\sigma_C\le D_s q^2/t$ and a smooth wing perturbation with nonzero slope at an outer free edge makes this strict by the nonzero cosine moment. Zero gap on the two interior rows and nonnegativity force zero transverse slope there by one-dimensional slices. Erasing the central gap, keeping the mean fixed, is admissible and strictly improves the target form for nonzero central gap at stresses up to $\sigma_C$. Thus the two rigid invisible ceilings coincide and every ceiling minimizer has central gap zero. This argument removes the need for a width screen here.

On the space with two zero traces, $B$ controls the full squared $H^2$ norm modulo common gauges by second-order Poincaré and the two distinct affine observations. With soft rows add the two squared trace norms. Compactness in $H^1$ and in continuous displacement gives existence and convergence of normalized row minimizers as $\Lambda\to\infty$ to the compact set $\mathcal E$ of normalized ceiling minimizers. In fact convergence along subsequences is strong in $H^2$ by convergence of $B$ and the affine controls. This applies also to approximate minimizers with vanishing error. Feasibility at a stress strictly below $I$ follows by compactness.

Here is a useful exclusion. There is no compatible nonzero first-harmonic pair satisfying the independent free-sheet equations at a common stress in
$$
 (1-\nu^2)D_s q^2/t<\sigma<D_s q^2/t .
$$
Indeed the two transverse solutions agree on the overlap and continue as one analytic solution on the union. Its moment $W''-\nu q^2 W$ has four distinct zeros at $o-b,0,o,b$. The four characteristic exponents are the distinct real numbers $\pm\sqrt{q^2\pm q\sqrt{\sigma t/D_s}}$. A nontrivial linear combination of their exponentials has at most three distinct zeros by repeated division by one exponential, differentiation and Rolle's theorem. Identically zero moment is impossible since $\nu q^2$ is not a squared exponent in this interval. The lower endpoint is excluded by the completed square and $0<\nu$ (equality would require a constant transverse field with zero completed curvature). Higher longitudinal harmonics are above the upper endpoint by $4(1-\nu^2)>1$. Zero harmonics of free or compatible minimizers have only affine displacement, with common gauges removed.

If $I=\sigma_0$, the free minimizing gap has zero mean since the relative affine part vanishes on $P$. Nonnegativity forces compatibility, contradicting the exclusion. If $I=\sigma_C$, a compatible minimizer $u_C$ also minimizes the rigid problem. For every admissible rigid field $v$, $(B-\sigma_C G)(u_C,v)\ge0$. Translating $v$ by half a period reverses that pairing, so it vanishes. In particular take arbitrary smooth variations of either sheet vanishing near $P$, adding a smooth nonnegative opening supported away from $P$ to dominate any negative gap, then subtract that lift by linearity. Thus each sheet satisfies its own free boundary conditions and field equation off $P$, including across the physical overlap edges. Inside the overlap the compatible equation already gives the individual constant-coefficient ODE. The same exclusion proves strict separation.

## 3. A convex comparison field

Write $Q=B-I G$. Given any normalized pair $u$ of bounded energy and controlled relative affine part, let $v$ minimize
$$
 J_u(w)=B[w]-2 I G(u,w)
$$
on the closed convex cone of nonpenetrating pairs with gap zero on $P$. Coercivity there gives existence, uniqueness modulo the gauge, and continuous dependence in $H^2$ on the input in $H^1$ (subtract the two variational inequalities). Write $\mathcal L(w)=B(v,w)-I G(u,w)$. Scaling and addition give $\mathcal L(v)=0$ and $\mathcal L(w)\ge0$ on that cone. For $u$ itself in $\mathcal E$, $v=u$ by the first variation of the rigid quotient. With $w=u-v$ the exact identity is
$$
 Q[u]=Q[v]+2\mathcal L(w)+B[w]+I G[w]. \tag{FZ3}
$$
In particular $Q[v]\ge0$. The **positive** geometric remainder is important when the negative free subspace has several carriers. If $u_j\to u_*\in\mathcal E$ strongly in $H^2$, the comparison fields converge strongly to $u_*$. We establish the cut regularity needed for these fields rather than postulating smooth contact pressure.

## 4. The curvature trace at a rigid cut

At each cut use coordinate $s$ directed from the cut into the outer clearance ($0<s<e$). In this section $g$ is the gap of $v$, $z=g_{ss}$, and $f=-I(t/2)(Cu)_{xx}$ where $Cu$ denotes the input gap. For localized gap variations the linear work is
$$
 \int [D(z\,\eta_{ss}+2g_{xs}\eta_{xs}+g_{xx}\eta_{xx})-f\eta] .
$$
This uses opposite half-variations of the sheets and integration of the determinant term for compactly supported changes, also for changes clamped at the cut. $f$ is bounded in $L^2$. The following trace is a **strong averaged trace**, not a point evaluation of a general plate derivative. For each comparison field there is $m\ge0$ in $L^2(dx)$ with
$$
 \lim_{d\downarrow0}\frac1d\int_0^d\|z(s)-m\|_2^2\,ds=0 . \tag{FZ4}
$$
If the inputs converge strongly in $H^2$, the same limit holds along any $d_j\downarrow0$ with $z_j$ and the limiting $m$. Below, norms at a given $s$ are on the periodic line.

### 4.1. Uniform estimates

Translation of the input translates its projection $v$. The Lipschitz estimate of §3 for difference quotients gives $\partial_x v$ bounded in $H^2$ for bounded inputs in $H^2$. In particular $g_{xs},g_{xx}$ have zero traces at the cut and squared norms integrated over $0<s<d$ of order $O(d^2)$ by transverse Poincaré. Nonnegative test openings supported in the outer strip imply in distributions
$$
 z_{ss}\ge F,\qquad F=-2g_{xxss}-g_{xxxx}+f/D,
 \qquad \|F\|_{L^2_s H^{-1}_x}\le C . \tag{FZ5}
$$
Extend the clamped gap by zero towards the center. Near the cut replace it by $g(x,s-d\zeta(s))$ with $\zeta$ smooth, nonnegative, one near zero and zero away from the cut. This preserves admissibility for small $d>0$. By change of variables the bending cost changes by $O(d)$: the first derivative of the map is $1+O(d)$, the second $O(d)$, and the omitted extension is zero. The linear work changes by $O(d)$ using the $L^2$ displacement difference and $f$. The quadratic expansion of $J_u$ at its minimizer bounds $B$ of the difference by this increase. The shifted field has zero gap for $0<s<d$. Hence
$$
 \int_0^d\|z(s)\|_2^2\,ds\le C d . \tag{FZ6}
$$
All constants in these estimates are uniform on bounded input sets.

### 4.2. Weak trace and strong convergence for one field

For each smooth nonnegative test $\psi(x)$ the function
$$
 \left\langle z(s)-\int_0^s(s-r)F(r)\,dr,\psi\right\rangle
$$
is convex in $s$. Its right limit at zero is finite by FZ6 and the $O(s^{3/2})$ bound on the integrated forcing in $H^{-1}$. Taking differences of positive tests and using FZ6 on averages gives an $L^2$ trace $m$. Since $g(s)=\int_0^s(s-r)z(r)\,dr\ge0$, testing $2g(s)/s^2$ gives $m\ge0$.

Here are details excluding concentration of curvature at this trace. Let $d$ decrease in fixed length units and smooth in $x$ with a positive unit mollifier of width $\omega=d^{3/4}$ (equivalently nondimensionalize lengths first). On $0<s<d$ the squared error for $z$ in the averaged norm is at most $C\omega^2/d=o(1)$ by the tangential estimate. Use
$$
 Z=z_\omega-\left(\int_0^s(s-r)F(r)\,dr\right)_\omega .
$$
This function is convex in $s$ at each $x$, with initial value $m_\omega$. Up to $2T$, $T=d^{3/4}$, the subtracted term has $L^2_x$ norm at most $C T^{3/2}/\omega=o(1)$, by the mollifier bound from $H^{-1}$ to $L^2$. Pick $\tau\in[T,2T]$ with $\|Z(\tau)\|_2\le C$ by FZ6. Convex interpolation yields $Z(s)\le m_\omega+(s/\tau)(Z(\tau)-m_\omega)$ for $0<s<d$.

For the negative part take $b_0=d^{7/8}$, so $d\ll b_0\ll T$. Positivity of the smoothed gap gives
$$
 \int_0^{b_0}(b_0-r)Z(r)\,dr\ge-E,\qquad \|E\|_2=o(b_0^2)
$$
with $E\ge0$. The piece $0<r<s$ has absolute integral bounded in $L^2_x$ by $C b_0 d$ by FZ6. On $s<r<b_0$ use the upper chord joining $Z(s)$ and $Z(\tau)$. The coefficient of $Z(s)$ in the weighted integral is at least $b_0^2/4$ eventually and that of $Z(\tau)$ is $O(b_0^3/T)$. It follows that $\sup_{0<s<d}\|Z(s)_-\|_2=o(1)$. These estimates are uniform for the bounded families above. In particular the averaged norm of $z$ has limsup at most $\|m\|_2$, since $m_\omega\ge0$ and convolution contracts $L^2$. Weak convergence of the averages now gives FZ4.

### 4.3. Flux identity and varying inputs

Let $\phi$ be a smooth cutoff equal to one near zero, supported before the physical edge. Define
$$
 \mathcal J(\phi)=
 D\int\!\left[
 \phi'(3z^2+2g_{xs}^2-g_{xx}^2)+2\phi'' z g_s\right]
 -2\int f\phi g_s .
$$
For $\phi$ supported away from zero this is zero by stationarity under the two-sided reparametrization $s\mapsto s+\tau\phi(s)$ of the gap. Differentiation follows by changing variables in the quadratic terms; the linear term uses strong $L^2$ differentiability. For a cutoff equal to one near zero first multiply it by a smooth rise $\chi(s/d)$ from zero to one on $[d,2d]$. By FZ4 the extra curvature terms converge to $D\|m\|_2^2\int(3\chi'+2r\chi'')\,dr=D\|m\|_2^2$, using $g_s(s)=\int_0^s z$. The other terms on that layer vanish by §4.1. Thus
$$
 \boxed{D\|m\|_2^2=-\mathcal J(\phi).} \tag{FZ7}
$$
The right side is continuous for strongly converging inputs and comparison fields. In particular $\|m_j\|_2\to\|m\|_2$.

For clarity, the averaged $z_j$ on $[0,d_j]$ cannot have a weak limit below $m$. For each nonnegative smooth test use the scalar convex functions in §4.2. For $0<s<r$ their values at $s$ are bounded below by extrapolating the chord through $r,2r$ back to $s$. Pass to the limit first at fixed $r$ (along a subsequence use almost-everywhere convergence at $r,2r$ from strong convergence), then let $r\downarrow0$. This gives the claimed distributional lower bound. The uniform upper and negative-part estimates in §4.2 give limsup of the averaged squared norms at most $\lim\|m_j\|_2^2=\|m\|_2^2$. Since $m\ge0$, any weak limit dominating it with no larger norm equals $m$. This proves the varying-input assertion of FZ4, also with any fixed multiple of $d_j$.

## 5. Identification and strict sign of the shape factor

For $u\in\mathcal E$ take $v=u$ and let $m_i$ be the two outer traces. Then
$$
 S(e)=\max_{u\in\mathcal E}D\sum_i\|m_i\|_2^2
     =\max_{u\in\mathcal E}\left[-\sum_i\mathcal J_i(\phi_i)\right]. \tag{FZ8}
$$
Indeed the gap reparametrization of §4.3, with the cutoff extended as one across the cut and then tapered inside the central strip, maps the rigid cone at $e$ bijectively onto that at $e+\tau$ for sufficiently small $\tau$. The new cut is at $s=-\tau$. The mean is unchanged and modifications vanish near the physical edges. Differentiation of the transported quotient at $G=1$ gives $\sum_i\mathcal J_i$ with the self-input $f$. Equivalently the geometric part contributes $+I(t/2)\int\phi' g_x^2$ after integration by parts. The expansion has uniform quadratic remainder on bounded normalized rigid fields by changing variables in the gap energies. Testing a minimizing field gives one inequality for the right derivative. Pulling back minimizers from $e+\tau$ gives the other: boundedness and convergence of the quotients imply strong subsequential convergence to $\mathcal E$ by §2. Thus the right derivative takes the smallest derivative among active fields, as stated. The left derivative takes the largest. No differentiation of an active contact set is required. If the normalized minimizers form a single translation/reflection orbit, both derivatives agree since the sum of the squared traces is invariant. This covers the single-orbit situation of [A1](ALL_LOAD_PLACEMENT.md).

At least one $m_i$ is nonzero for each minimizing field. For one outer strip let $\bar g$ be the longitudinal average. Every nonnegative one-dimensional opening $\eta(s)$ clamped at the cut is a feasible additive direction on that strip. Use opposite half-displacements and continue the crossing sheet affinely onto its wing, at zero additional work. Hence $\int_0^e\bar g''\eta''\ge0$. Choosing arbitrary nonnegative $\eta''$ gives $\bar g''\ge0$. Choosing equal positive and negative masses of $\eta''$ on successively ordered subintervals gives a nondecreasing nonnegative $\eta$ and proves $\bar g''$ is nonincreasing a.e. by interval averaging. Its averaged cut limit is the mean of $m_i$. If both traces vanish, both outer mean gaps vanish, and nonpenetration forces compatibility. This contradicts §2. Compactness and FZ7 therefore give finite strictly positive shape factors even at multiple minimizers.

## 6. Elementary unilateral cell

Orient the central coordinate $r$ from a cut **into** $P$. At width scale $\ell$ and amplitude scale $\ell^2$, let $H\ge0$ describe the opening on $0\le r\le a$ in scaled units. With $m\ge0$ the outer curvature, the cell inequality is
$$
 \int_0^a H''{}^2\,dr+H(0)^2+2m H'(0)
 \ \ge\ -c\,m^2,\qquad
 H_m(r)=\frac{m}{6a}(a-r)_+^3 . \tag{FZ9}
$$
Indeed $H_m''(0)=m$, $H_m'''=-m/a$, $H_m(0)=m/a$ because $a^3=6$, $H_m'(0)=-cm$ and $H_m''(a)=0$. Subtracting the value at $H_m$ leaves
$$
 \int_0^a |H''-H_m''|^2+|H(0)-H_m(0)|^2+2m H(a)/a\ge0.
$$
The displayed minimizer extends by zero in $H^2$ beyond $a$ and its maximum is at the cut. At $m=0$ the finite-cell equality also admits $H(r)=p r$ for $p\ge0$. [A22](AREA_FORMATION.md) uses the outer nonpenetration condition to rule out this degeneracy in the limiting two-sided field. In particular the lower bound needs only a finite interval with a nonnegative far end. It imposes no artificial far-end clamp.

## 7. Lower stress bound for the uniform rows

Take normalized row minimizers $u$ or approximate minimizers with $Q[u]+\Lambda\sum_i\|g_u(i)\|^2\le o(\ell)$, where $i$ denotes the two cuts. Along a subsequence $u\to u_*\in\mathcal E$ strongly, and $v,w,\mathcal L$ are as in §3. Write $g_u=Cu$, $m_i$ for the limiting outer traces, $p_i=\partial_s g_u(i)$ and
$$
 E_0=B[w]+\Lambda\sum_i\|g_u(i)\|_2^2 .
$$
The trace observations of $w$ equal those of $u$. Thus $\|w\|_{H^2}\le C\sqrt{E_0}$ and $\|g_u(i)\|_2\le C\ell^{3/2}\sqrt{E_0}$. The following expansion is a lower bound, using no signed pressure extension across a cut:
$$
 \mathcal L(w)\ge
 -D\sum_i\langle m_i,p_i\rangle-I G_P^{gap}[w]
 +o\big(\sqrt{\ell}\sqrt{E_0+\ell}\big),
 \qquad G_P^{gap}[w]=(t/2)\int_P |(Cw)_x|^2 . \tag{FZ10}
$$
To prove this, remove the entire gap of $u$ in $P$ and a fraction $\chi(s/\ell)$ on each outer side, where $0\le\chi\le1$ equals one near zero and zero past one. This leaves a feasible rigid field. Since $\mathcal L(v)=0$, the work on the removed relative field bounds $\mathcal L(w)$ from below. In the central part the elastic contribution is zero, and the input forcing gives precisely $-I G_P^{gap}[w]$. In the outer strips the removed gap is $\eta=\chi g_u$. The Poisson determinant is integrated by parts over the **whole** removed field across the cuts, so the localized form of §4 applies without leftover interface terms.

Here are the estimates for that localization. The squared Hessian norm of $g_u$ in either cut neighborhood of radius $\ell$ is $O(E_0+\ell)$ by FZ6 and the tangential bounds. The two inequalities $g_u(\pm\ell)\ge0$ in signed local coordinate and Taylor's integral formula imply
$$
 \|p_i\|_2\le C\sqrt\ell\sqrt{E_0+\ell}.
$$
Indeed each sign controls one part of $p_i$ by the cut value divided by $\ell$ plus the $L^2$ curvature remainder. On the outer layer the $L^2$ norms of $g_u,\partial_s g_u$ are then at most $C(\ell^2,\ell)\sqrt{E_0+\ell}$ respectively. Periodic interpolation $\|g_{u,x}\|^2\le\|g_u\|\|g_{u,xx}\|$ gives the same first-derivative bound. Thus $\|\eta\|_{H^2}\le C\sqrt{E_0+\ell}$. In the outer work replace $z$ by $m_i$ using FZ4. The tangential terms cost $O(\ell\sqrt{E_0+\ell})$ by §4.1 and the forcing term is smaller still. Integrating $\eta_{ss}$ gives $-p_i$, proving FZ10.

For use in FZ3 put
$$
 R[w]=B[w]+I G[w]-2 I G_P^{gap}[w].
$$
On fields whose gap vanishes on the two cuts and has zero slope there, $R$ controls $B$ from below by a positive fraction: on $P$ use the clamped inequality of §2 and $I<D_s q^2/t$, and all remaining parts have nonnegative geometric sign. We explain why it is legitimate to use this fact on normalized weak limits. If $E_0/\ell\to\infty$ on a subsequence, divide $w$ by $\sqrt{E_0}$. Its cut values and cut slopes tend to zero by the preceding estimates and the clamping of $v$. A weak limit $w_0$ is clamped in the gap; geometric terms converge strongly. Consequently
$$
 \liminf (R[w]+\Lambda\sum_i\|g_u(i)\|^2)/E_0
 =1-B[w_0]+R[w_0]>0
$$
on that subsequence, since $B[w_0]\le1$. This contradicts FZ3, FZ10 and the near-minimal upper bound since $Q[v]\ge0$. Therefore $E_0=O(\ell)$.

Now take $w/\sqrt\ell\rightharpoonup w_0$. Again its limiting gap is clamped at both cuts, hence $R[w_0]\ge0$. In $P$ define $H_i(x,r)=g_u(x,i+\mathrm{inward}\,\ell r)/\ell^2$, where inward means into $P$. On $0<r<a$ the functions are bounded in $L^2_x H^2_r$ by the cut and curvature estimates. Their weak limits $H_i^0$ are nonnegative, with weak convergence of endpoint traces. In the shrinking strips retain the full transverse square $D\int|(H_i^0)''|^2$, as follows. Separate the weak bulk limit using the quadratic splitting of $B[w/\sqrt\ell]$ and compactness of $G$. In each layer the rescaled gap $xx$ derivative in physical units, $g_{u,xx}(x,i\pm\ell r)=\ell^2\partial_{xx}H_i$, is bounded in $L^2$ and tends weakly to zero by distributional testing. The fixed bulk field contributes vanishing layer energy after splitting. Thus weak lower semicontinuity of the full positive Hessian form retains the $ss$ square with coefficient $D$, without a loss of $1-\nu^2$. The mean part can be discarded there. Combining FZ3 and FZ10 gives
$$
 \liminf\frac{Q[u]+\Lambda\sum_i\|g_u(i)\|_2^2}{\ell}
 \ge R[w_0]+D\sum_i\int_{\mathbb T_L}
 \left[\int_0^a|(H_i^0)''|^2\,dr+H_i^0(0)^2+
 2m_i(H_i^0)'(0)\right]dx
 \ge -c\,S(e).
$$
Here $p_i=-\ell H_i'(0)$ and $\Lambda=D/\ell^3$. This proves the lower half of FZ1.

## 8. Recovery against all transverse placements

Choose $u_*\in\mathcal E$ maximizing FZ8. Approximate its traces $m_i$ in $L^2$ by smooth nonnegative $b_i$ (positive periodic convolution suffices). In $P$ add the disjoint gap profiles $\ell^2 H_{b_i}(r)$ of FZ9 using the inward scaled coordinate. On the outer sides add the nonnegative openings
$$
 \chi(s/d)\,[\,\ell^2 b_i/a+\ell c b_i s\,]
$$
for fixed small $d>0$. Match value and first derivative, use opposite half-displacements on the two sheets, and leave all wings unchanged. For fixed $b_i,d$ the exterior quadratic correction is $O(\ell^2)$ and the interior quadratic correction is $D\ell\sum_i\int|H_{b_i}''|^2+o(\ell)$. The central linear work vanishes. The exterior bilinear work divided by $\ell$ tends, as $\ell\to0$ then $d\downarrow0$, to $-Dc\sum_i\langle m_i,b_i\rangle$: apply FZ4 to the second derivative of $s\chi(s/d)$, of integral $-1$ and norm $O(d^{-1/2})$. The other derivative and forcing terms vanish. The geometric denominator tends to one.

Translate this trial uniformly in $x$ and average with transverse reflection and signed sheet exchange. For every $y\in P$ the averaged gap square is at most $\ell^4\sum_i\|b_i/a\|_2^2/(2L)$ because the central profiles are disjoint, monotone and largest at the cuts. Thus **any** measure of mass $K$ contributes at most $D\ell\sum_i\|b_i/a\|_2^2$ to the averaged numerator. Use the ratio of averaged work to averaged geometric norm as an upper bound on the first stress. Let $\ell\downarrow0$, then $d\downarrow0$, then $b_i\to m_i$. FZ9 gives the matching $-cS(e)$, proving FZ1. Bracketing with fixed factors above and below the proposed budget proves FZ2 by monotonicity, without a differentiability assumption on the soft eigenvalue.

There is a support consequence. For every fixed $\eta>0$, asymptotically optimal designs must spend a fraction $1-o(1)$ of their budget within distance $\eta\ell$ of the two cuts. Otherwise a positive fraction of the averaged spring work in this same trial is reduced by the factor $(1-\eta/a)_+^6<1$, giving strict leading loss since FZ8 is positive. For the exact unrestricted optimum, [A21–A23](AREA_FORMATION.md) strengthen concentration to actual endpoint atoms and an empty adjacent collar. Possible support farther inside still prevents inferring exact two-row optimality at finite load.

## 9. When the exponent changes: prescribed distributed stiffness

The cubic exponent concerns freely purchased stiffness, allowing line concentration. For comparison keep the same plates, cone, cuts and prestress, but prescribe a transverse distribution and vary only its intensity. Let $w(y)\ge0$ be integrable on $P$, $W=\int_P w\,dy$, and assume on both sides
$$
 w(y)=d(y)^\alpha(1+o(1)),\qquad
 d(y)=\operatorname{dist}(y,\partial P),\qquad \alpha>-1 .
$$
Take work $\lambda\int_{\mathbb T_L\times P} w(y) g^2\,dx\,dy$ and $K=L W\lambda$. If the transverse marginal is prescribed, longitudinal averaging already makes this uniform-in-$x$ choice optimal. With $p=4+\alpha$ and $\ell_w=(D/\lambda)^{1/p}$ the answer is
$$
 \boxed{I-F_w(K)\sim c_\alpha S(e)\ell_w,\qquad
 K_w^\star\sim L W D\left(\frac{c_\alpha S(e)}{\Delta}\right)^{4+\alpha}.} \tag{FZ11}
$$
The normalization of $w$ fixes units. A common multiplier in the weight can always be absorbed in $\lambda$. The endpoint powers must agree for this statement. It includes integrable unbounded densities and densities vanishing at the cuts. The case of an atom is FZ9, not a substitution of $\alpha=-1$ in the density.

### Exact scalar coefficient

For $A>0$ define $U_A$ backwards from $r=A$ by
$$
 U_A(r)=\frac{(A-r)^3}{6}
 -\int_r^A\frac{(s-r)^3}{6}s^\alpha U_A(s)\,ds .
$$
The iterated Volterra series converges absolutely and uniformly, also for derivatives through order three by differentiating the integral, since $s^\alpha$ is integrable and the ordered iterates have factorial bounds. Thus $U_A''''=-r^\alpha U_A$ with terminal value, slope and curvature zero and third derivative $-1$. Select the first positive root
$$
 U_A'''(0)=0,\qquad c_\alpha=-U_A'(0)/U_A''(0).
$$
To justify the root, put $Y(t)=A^{-3}U_A(A(1-t))$. Its first three data at $t=0$ vanish and $Y'''(0)=1$. It solves $Y''''=-\beta(1-t)^\alpha Y$ with $\beta=A^{4+\alpha}$. For small $\beta$, $Y'''>0$ on $[0,1]$. This cannot hold for arbitrarily large $\beta$: while it holds, $0\le Y\le t^3/6$ and $Y'''\ge1/2$ up to $t_0=c_*\beta^{-1/4}$ with a sufficiently small fixed $c_*$. Thus $Y\ge t_0^3/12$ from $t_0$ onward. Integrating the equation to $1/2$ then forces $Y'''(1/2)<0$ for large $\beta$. At first loss of strict positivity, continuity in $\beta$ gives $Y'''\ge0$ and $Y>0$ for $t>0$. Hence $Y'''$ is strictly decreasing and first touches zero at $1$. This also gives $U_A''(0)>0$ and $c_\alpha>0$.

Set $H=mU_A/U_A''(0)$ on $[0,A]$, zero beyond. It is nonnegative and in $H^2$. It has $H''(0)=m$ and $H'''(0)=0$. Completing squares using the equation and integrating by parts shows that
$$
 \int_0^A (V''{}^2+r^\alpha V^2)\,dr+2mV'(0)\ \ge\ -c_\alpha m^2
 \quad (V\ge0).
$$
Indeed the remainder is the squared energy of $V-H$ plus $-2H'''(A^-)V(A)\ge0$. The bound also holds on any larger interval by dropping its nonnegative tail.

For **uniform areal stiffness**, $\alpha=0$, $W=o-2e$ and the backward solution is $U_A=(\cosh z\sin z-\sinh z\cos z)/\sqrt2$ with $z=(A-r)/\sqrt2$. Then $U_A'''=-\cosh z\cos z$, giving
$$
 \boxed{A=\pi/\sqrt2,\qquad c_0=\sqrt2\tanh(\pi/2),\qquad
 K_{\rm area}^\star\sim L(o-2e)D
 \left[\frac{\sqrt2\tanh(\pi/2)\,S(e)}{\Delta}\right]^4.} \tag{FZ12}
$$

### Transfer to the full fields

The proof of §§7–8 has the following explicit replacements. The weight is positive on neighborhoods inside both cuts, so bounded work as $\lambda\to\infty$ and compactness give both zero traces and the same rigid minimizers. Affine control follows from the weighted norm on these neighborhoods. Use $E_0=B[w_{\rm diff}]+\lambda\int w g_u^2$ with $w_{\rm diff}=u-v$ and replace $\ell$ by $\ell_w$. On the inner segment $[0,\ell_w]$, the rescaled one-dimensional bound
$$
 |V(0)|^2+|V'(0)|^2\le C\left(\int_0^1|V''|^2+\int_{1/2}^1|V|^2\right)
$$
follows by subtracting the affine Taylor polynomial. Since the comparison gap vanishes there, integration in $x$ yields cut norms at most $C\ell_w^{3/2}\sqrt{E_0}$ and $C\ell_w^{1/2}\sqrt{E_0}$ respectively. This gives FZ10 and the same absorption argument. The rescaled layer work divided by $D\ell_w$ has weight $r^\alpha(1+o(1))$ on $[0,A]$. The embedding $H^2(0,A)\to L^2(r^\alpha dr)$ is bounded, so weak lower semicontinuity applies also for negative $\alpha$. Use the preceding cell inequality in place of FZ9. In recovery match the value $H(0)$ and slope $-H'(0)$ by the same nonnegative outer lift. The central integral converges to the weighted cell work, without transverse averaging. This proves FZ11. In particular the freedom to concentrate the stiffness changes the exponent by one relative to a uniform area distribution.

## 10. Analytical evaluation and scope

FZ7–FZ8 use only bulk energies of rigid solutions. There is also a closed-limit construction using finite matrices and scalar eigenvalues, with no contact pressure or choice of active orbit supplied. Here are details for computing $I$ before taking the right difference quotient.

Use the mean on the entire overlap and a separate gap on each outer clearance, zero on $P$. Approximate the mean by periodic trigonometric polynomials in $x$ with polynomial transverse coefficients. Approximate each outer gap by $s^2$ times a transverse Bernstein expansion with coefficients that are nonnegative linear combinations of translates of the periodic Fejér kernel at equally spaced nodes. On the wings continue the two displacement traces by their affine Taylor data plus squared distance times arbitrary Fourier-polynomials. All joins are conforming. Use nested spans for free terms and the positive hull of the first finitely many gap generators (both edges, all degrees and meshes in an exhausting enumeration).

Density follows first by Fejér convolution in $x$, preserving contact. For finitely many frequencies one may smooth transversely while preserving the clamped zero and positivity: extend by zero past the cut, translate a small distance away from the cut, and convolve with a smaller positive kernel. At the physical edge use instead a one-sided backward kernel, equivalently take the translated convolution everywhere so only interior arguments are needed. This converges in $H^2$ on the outer strip. The smooth gap vanishes near the cut; divide by $s^2$ and approximate the smooth nonnegative quotient by transverse Bernstein sums with its sampled coefficient functions. The sums converge through order two by the finite-difference formula for Bernstein derivatives. Approximate the coefficient functions in $C^2$ by positive Fejér convolution and then positive equally spaced quadrature at fixed kernel degree. For the mean and wings use smooth polynomial approximation after the longitudinal truncation; the finite-mode wing traces can be repaired by affine corrections tending to zero. More explicitly, for a fixed finite-mode smooth gap the Bernstein coefficients have the same frequency bound, and the Fejér convolution quadrature can be taken exact by making the mesh larger than twice the largest combined degree. Thus no uncontrolled high-frequency wing data are introduced. Approximate any remaining clamped wing remainder by integrating polynomial approximants of its second derivative twice. Common affine gauges are removed throughout.

Each finite cone is polyhedral plus a free subspace. Integrate $B,G$ exactly on the generating fields, quotient linear dependencies, enumerate faces and retain the least finite generalized eigenvalue on a face span having an eigenvector in that face with $G>0$. This is exact at that level by stationarity in the relative interior of the minimizing face and positivity of $B$ on the rigid quotient. Denote the decreasing upper values by $I_j(e)$, starting with a nonzero geometric trial. Density gives
$$
 I(e)=\lim_{j\to\infty} I_j(e),\qquad
 S(e)=\lim_{h\downarrow0}\lim_{j\to\infty}
 \frac{I_j(e)-I_j(e+h)}{h}.
$$
Take the inner limit first. Differences of two upper bounds are not certified one-sided bounds on the derivative. These formulas are analytical limits, not elementary eigenvalues for an unknown two-dimensional contact set. FZ1–FZ2 and FZ12 have elementary prefactors once the rigid shape derivative is supplied. [Finite-count implications](FIXED_CLEARANCE_COUNT.md) give the additional condition needed to recover FZ2 with point springs. No interchange with the vanishing-clearance limit, numerical onset range, field calibration or experimental result is asserted.
