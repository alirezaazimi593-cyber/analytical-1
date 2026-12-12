# When does an area distribution form?

This note supplies a local field criterion, a criterion from the input data by finite linear programs, and a stability result for the [area coefficient](SHARP_AREA_DISCRETENESS.md). All hypotheses are those of [U1–U6](ALL_TARGET_DISCRETENESS.md) for the whole transverse interval, at fixed $0<e<o/2$ and $\sigma_0<\sigma<I(e)$. Use $D=D_r$, $P=[e,o-e]$, and the unique optimal measure $d\mu_*=dx\,d\beta/L$ with $\beta=\sum b_i\delta_{y_i}+f\,dy$. The endpoint derivatives in the open-interval argument below are not physical free-edge conditions.

## 1. A residual computed from the critical fields

Take any supporting mixture of normalized critical fields as in U4, including translations and signed reflection. Write $[\,\cdot\,]$ for the mixture and longitudinal average, $g=Cu$, $\psi=[g^2]$, $M=\max_P\psi>0$ and $E=\{\psi=M\}\cap P$. In the interior of $P$ define
$$
 R=\frac{DL}{2M}
 \left[6g_{yy}^2+8g_y g_{yyy}+4g_x g_{xyy}
                 -2g_{xx}^2+\frac{\sigma t}{D}g_x^2\right]. \tag{A15}
$$
Products here mean longitudinal pairings by the absolutely convergent Fourier sums of [T3–T7](CONTACT_TRACE_REGULARITY.md), using the continuous representative of the **combined** expression below. No general pointwise third derivative is required. In distributions,
$$
 \frac{DL}{2M}\psi''''=R\,dy-d\beta,\qquad f=R\,1_E\ \text{a.e. in }P. \tag{A16}
$$
In fact critical fields need no projection forcing. In $2[g g_{yyyy}]$ use the gap equation T1. The contact term vanishes, the spring term is $-2M\,d\beta/(DL)$ and integration by parts in $x$ gives the last three terms of A15. The other two terms are from the fourth product derivative. The density assertion is T7 and its level-set argument.

**Extra regularity.** $R$ belongs locally to $W^{1,p}$ for every finite $p\ge1$ in the open interval. In particular it is locally Hölder of every exponent less than one. To differentiate A15, the only fourth transverse derivative appears paired with $g_y$. Its contact measure is zero because $g_y=0$ at interior zeros by T2. The other measure term is a multiple of $[g_y g]\,d\beta=\psi'\,d\beta/2$, zero because every interior support level is a maximum. All remaining products have total derivative order at most five with at most three transverse derivatives on either factor after inserting T1. At frequency $j$ the sup bound for a derivative of total order $a$ is $C(1+|j|)^{a-3}$ and its $L^p_y$ bound is $C_p(1+|j|)^{a-3-1/p}$ by interpolation of T3. Applying one of each gives the summable majorant $C_p(1+|j|)^{-1-1/p}$. The measure terms above can be passed through the series because the first derivative series converges absolutely and uniformly. This proves the assertion. At $p=\infty$ this summation need not converge.

## 2. An exact two-level test

For each connected component $J$ of $\{R>0\}\cap\mathrm{int}\,P$ form $E_J=E\cap J$. It is empty, a singleton, or an interval relatively closed in $J$. On the interior of a nondegenerate interval,
$$
 \boxed{d\beta=R(y)\,dy,\qquad d\mu_*=\frac{R(y)}L\,dx\,dy .} \tag{A17}
$$
There are no rows in that open interval. Indeed, if two maximizing levels in $J$ enclosed any gap $(a,b)$ in $E$, the function $h=\psi-M$ would be strictly negative there with $h=h'=0$ at both ends. No stiffness lies in the gap. Equation A16 gives
$$
 0<\int_a^b (h'')^2dy
 =\frac{2M}{DL}\int_a^b h R\,dy<0 ,
$$
a contradiction. The integration is inside the gap with one-sided traces, so atoms at its endpoints cause no term. On the resulting plateau $\psi''''=0$ and A17 follows. Conversely if $\int f>0$, A16 and continuity of $R$ give a positive-measure set of maxima in the countable union of these components. At least one contains two distinct maxima. This gives the equivalent tests
$$
 \boxed{\int f>0
 \quad\Longleftrightarrow\quad
 \exists\,a<b\text{ in }\mathrm{int}\,P:
 \ \psi(a)=\psi(b)=M,\quad \min_{[a,b]}R>0.} \tag{A18}
$$
One may replace the two maxima by two distinct support levels in the same positive component. Equivalently there are two separated open subintervals carrying positive masses whose closed convex hull lies in $\{R>0\}\cap\mathrm{int}\,P$. These statements hold for **every** supporting mixture; existence for one suffices. A single maximizing point, a zero second derivative, or a plateau with $R=0$ is not this criterion. At $R<0$ the absolutely continuous part vanishes. The test recovers all of $f$ up to null sets by filling the spans of $E_J$ with $R$.

In weak form the plateau and endpoint reactions also give, for an interior point $y_0$,
$$
 b(y_0)=\frac{DL}{2M}\big(\psi'''(y_0-)-\psi'''(y_0+)\big).
$$
Thus a row can coexist with a plateau at its **boundary**. A jump is unnecessary in the interior of a positive interval.

## 3. Persistence as the prescribed load or clearance changes

Keep the sheet material and geometry fixed and vary $(e,\sigma)$ inside the strict attainable open set. Extend all transverse densities by zero to $[0,o]$. Then
$$
 \boxed{ f_{e_j,\sigma_j}\to f_{e,\sigma}\quad\text{in }L^1(0,o)
 \quad\text{if }(e_j,\sigma_j)\to(e,\sigma). } \tag{A19}
$$
The region of parameter space with a positive area component is open. The associated coefficient $L(\int f^{2/3})^3/D$ is continuous, also at its zero set.

Here are details of the compactness at possible mode ties. By U14's compactness argument $\beta_j\rightharpoonup\beta$, supporting mixtures have subsequential limits supported on normalized critical fields, and their exposures converge uniformly to a supporting exposure. Their maxima are bounded below away from zero. Indeed a zero-work limit would contradict the rigid mean-gap trial of U §2. The T1–T3 constants are uniform on a fixed compact interior band containing all the permitted intervals for large $j$: energies, pressure masses and total budgets are bounded. Hence the residuals are bounded uniformly by T6 and equicontinuous on compact subsets of the limiting open permitted interval by §1. Every subsequence admits a further subsequence on which they converge locally uniformly. Equation A16 identifies the limit distribution with the residual of the limiting supporting mixture.

Let $U$ be the union of interiors of the nondegenerate $E_J$ for that limiting mixture. It carries all of $f\,dy$. On any closed interval strictly inside one of these positive plateaus choose two smaller mass-bearing open neighborhoods to its left and right still inside that plateau. Weak convergence gives positive mass in each for large $j$, and local uniform positivity of $R_j$ holds across both. A18 then gives a plateau covering the chosen closed interval, with $f_j=R_j$ there. Thus $f_j\to f$ locally uniformly there, for the indicated representatives. This implies convergence in $L^1(U)$ by uniform boundedness. For the complement, any weak limit of $f_j\,dy$ is bounded by $\beta$ and has bounded density, hence is bounded by $f\,dy$ by the decomposition of $\beta$. The preceding lower mass convergence on $U$ now leaves zero mass on its complement in the limit. This proves A19 for the full sequence by subsequences. Finally $\int|f_j^{2/3}-f^{2/3}|\le o^{1/3}\|f_j-f\|_1^{2/3}$, where $o$ denotes the overlap width.

A necessary condition at a boundary parameter with no positive-area component follows. Take nearby positive intervals and closed subintervals where $R_j>0$ and $\psi_j=M_j$. If their lengths stay bounded below, the limiting exposure has a plateau and the limiting residual must be zero on its open interior by A16. If they shrink to an interior point, the limiting supporting exposure obeys $\psi=M$, $\psi'=\psi''=0$ there, and $R\ge0$. For the second derivative use the uniform bound on $\psi_j'''$ from T6 and compactness. A possible collapse into a permitted endpoint requires the one-sided version for exposure derivatives; no interior residual sign is inferred across a moving endpoint. These are screens for transition searches, not sufficient bifurcation conditions by themselves.

## 4. A criterion from the model inputs alone

It is possible to bypass identification of the contact set and all row positions. Take the finite LP measures $\beta_n$ of [U §9](ALL_TARGET_DISCRETENESS.md), computed from the whole plate cone. Let $p=2/3$, $\eta_h(s)=(1-|s|/h)_+/h$, and extend measures by zero on the real line. Then
$$
 \boxed{\mathcal B=\lim_{h\downarrow0}\lim_{n\to\infty}
 \int_{\mathbb R}(\eta_h*\beta_n)^p\,dy
 =\int_0^o f^p\,dy .} \tag{A20}
$$
At fixed $h$ weak convergence gives uniform convolution convergence on a common compact set. For the density part use the $L^1$ approximate identity. Each atom contributes at most $2h^{1-p} b_i^p/(1+p)$ to the difference by subadditivity. Their sum tends to zero since U1 gives $\sum_i\sqrt{b_i}<\infty$ and $b_i\le K$. For each finite rule the convolution is piecewise linear with known knots. On a segment of length $d$ with nonnegative endpoint values $u,v$ the integral is
$$
 d\frac{v^{p+1}-u^{p+1}}{(p+1)(v-u)}
$$
if $u\ne v$, or $d u^p$ otherwise. Thus A20 reduces to finite linear inequalities and explicit powers in an ordered limit. Positivity of $\mathcal B$ is necessary and sufficient for area formation. A finite mesh can broaden a row into an apparent patch, so positivity at a single smoothing scale is inconclusive. This is a closed-limit criterion rather than an elementary threshold in the material parameters.

For a fixed $e$ the first onset of positive area, if present, is the infimum of **rational** targets in $(\sigma_0,I(e))$ with $\mathcal B>0$, by A19. Use the upper ceiling as the empty-set convention and keep the existence flag separately. No monotonicity in stress is assumed. The criterion does not by itself assert a nonempty area regime for every geometry or give numerical onset stresses.

## 5. Exact atoms and an exclusion region near the rigid ceiling

This result strengthens the concentration conclusion of [FZ1–FZ10](FIXED_CLEARANCE_CEILING.md). Use the unrestricted Signorini optimum at a **fixed** $e>0$, $K=K(e,\sigma)$, let $\sigma\uparrow I(e)$ and set
$$
 \Delta=I(e)-\sigma,\quad
 \ell=(2LD/K)^{1/3},\quad a=6^{1/3},\quad c=a/2,\quad S=S(e).
$$
For every fixed $R>0$, eventually both extreme rows carry atoms and
$$
 \boxed{\begin{gathered}
 \beta(\{e\})=\beta(\{o-e\})\sim K/2,\\
 \operatorname{supp}\beta\ \cap\
 \{y:0<\operatorname{dist}(y,\partial P)\le R\ell\}=\varnothing .
 \end{gathered}}\tag{A21}
$$
This excludes area, additional rows and drifting substitutes for the endpoint atoms throughout those collars. It allows a smaller amount of stiffness farther inside. Weak concentration alone would allow the whole budget on rows at distance $o(\ell)$ from the cuts.

**Exposure profile.** For every symmetric U4 supporting mixture, uniformly over the choice of mixture,
$$
 \ell^{-4}\psi(e+\ell r)\longrightarrow
 \frac{S}{2LD}\left(\frac{(a-r)_+^3}{6a}\right)^2
 \quad\text{in } C^1([0,R]).\tag{A22}
$$
The right endpoint uses inward distance as well. In particular $M\sim S\ell^4/(2LD a^2)$ and $\ell\psi'(e)/M\to-6/a$.

To prove this, compare with the extreme uniform pair of the **same mass**. For $G[u]=1$ define its nonnegative excess
$$
 t(u)=B[u]+\frac{D}{\ell^3}\sum_i\|g_u(i)\|_{L^2(dx)}^2-F_R(K).
$$
The index runs over both cuts. For a supporting mixture, the average work of the uniform pair is at most $KM$, the installed average work. Therefore
$$
 0\le\mathbb E t\le \sigma-F_R(K)=o(\ell)
$$
by FZ1–FZ2. This estimate only holds on average. Individual critical fields need not minimize the two-row problem.

Consider first any sequence with $t=o(\ell)$. By FZ §§3–7, after taking a subsequence we have a rigid limit, $E_0=O(\ell)$ in FZ10's notation and weak layer limits for both cuts on every fixed interval. The same bounds on larger intervals follow by integrating the normal curvature from the cut. Every inequality in the lower bound of FZ §7 must be an equality in the limit since the scaled energy relative to $I$ tends to $-cS$. Hence $D\sum_i\|m_i\|_2^2=S$. On $[0,a]$ FZ9 forces the limiting profiles to equal $H_{m_i}$. Indeed equality fixes curvature and initial value, and the far value where $m_i>0$. Where $m_i=0$ a nonnegative affine rise might at first appear possible. It is excluded by the **outer** energy as follows.

After subtracting the fixed weak bulk limit of $w/\sqrt\ell$ in FZ §7, equality leaves zero elastic energy divided by $\ell$ outside the two inner layers. This follows by first retaining the two inner integrals and the nonnegative remainder separately. The fixed bulk limit has vanishing energy on every shrinking layer. In particular the scaled outer gap difference between $u$ and its rigid comparison $v$ has second normal derivative tending strongly to zero in $L^2(dx\,dr)$ on every fixed outer layer. The comparison gap is clamped at the cut and its scaled curvature tends strongly to $m_i$ by FZ4. Thus if the inner limiting slope is $p(x)$ and the value is $h(x)$, the outer weak limit is
$$
 h(x)-r p(x)+r^2 m_i(x)/2\ \ge0 .
$$
On $\{m_i=0\}$ we have $h=0$, so $p\le0$ there, while the inner limit gives $p\ge0$. This fixes the missing affine direction. Beyond $a$ equality leaves zero limiting curvature and the value and slope at $a$ are both zero.

Moreover, the scaled curvature converges **strongly** in $L^2$ on each fixed inner interval, and the initial values converge strongly in $L^2_x$. Indeed equality of the summed lower bounds forces equality of each squared norm limit, including the positive definite full Hessian metric on the inner layers and the cut penalty. Weak convergence plus equality of norms gives the assertions. To see strong convergence of the slopes use the two-sided nonnegativity on a short scaled interval of length $d$. With cut value $h_j$ and slope $p_j$,
$$
 |p_j(x)|\le h_j(x)/d+\sqrt{d/3}\,\|\partial_r^2 H_j(x,\cdot)\|_{L^2(-d,d)}.
$$
Here $H_j$ is the two-sided scaled gap, with positive coordinate inward. On $\{m_i=0\}$ both terms tend to zero in $L^2_x$ at fixed $d$. On $\{m_i>0\}$, the far value $H_j(a)$ tends weakly to zero and is nonnegative, hence tends to zero in $L^1$ there. Its squares are uniformly integrable by the displayed slope bound, strong convergence of values and two-sided curvatures, and integration to $a$. Thus it tends to zero in $L^2$ there. Taylor's integral formula from zero to $a$ now proves strong convergence of slopes. The two profiles converge in $L^2_x H^2_r$ and their reflection-averaged squared exposures converge in $C^1$ by the one-dimensional embedding. The resulting limit depends only on $S$, so this applies to every sequence with $t/\ell\to0$.

**Passing to mixtures.** On the installed critical fields one has $E_0\le C(\ell+t)$ for the row comparison. Otherwise along a violating sequence the row penalty is bounded by $t+F_R(K)$ and $B[u]\le\sigma$. Two distinct cut values and bending control the norm, the comparison minimization bounds $B[v]$, and hence $E_0\le C(1+t)$. A violation therefore requires $t\to0$. Row compactness gives a rigid limiting minimizer. If $E_0/(\ell+t)\to\infty$, divide FZ3 and FZ10 by $E_0$ as in the absorption argument in FZ §7. The left side is $(F_R-I+t)/E_0=o(1)$, whereas the lower limit is strictly positive. This contradiction proves the bound. The scaled inner curvature and value squares are consequently bounded by $C_R(1+t/\ell)$, using $C v=0$ on the band. The slope bound follows by the same two-sided argument with FZ6 for the outer comparison when $t\to0$. For $t$ bounded below, the unscaled total bending bound suffices. Equivalently these bounds follow by contradiction on the two types of subsequences. Hence the scaled squared exposure has $C^1$ norm bounded by $C_R(1+t/\ell)$. Choose a threshold $\eta\downarrow0$ so slowly that $\mathbb E t/(\ell\eta)\to0$. Above it, $t/\ell>\eta$ contributes $o(1)$ by this bound. Below it the sequence argument applies uniformly to the reflected pair. This proves A22.

The limiting profile has strictly negative initial derivative and is strictly below its initial height on every compact subset of $(0,\infty)$. Thus no maximum is possible at $0<r\le R$ eventually. The FZ §8 concentration theorem and reflection force the two endpoint atoms and their masses, proving A21 and the assertion about $M$.

## 6. Load and clearance sensitivities at the ceiling

For fixed directional increments $(\alpha,\tau)$ in clearance and stress let $K'(\alpha,\tau)$ denote the right directional derivative of U14 at the current design. The direction is held fixed as the stress approaches the ceiling. Then
$$
 \boxed{\lim_{\sigma\uparrow I(e)}
 \frac{\Delta}{3K}K'(\alpha,\tau)=\tau+\alpha S(e).}\tag{A23}
$$
Indeed $\Delta\sim cS\ell$, $K=2LD/\ell^3$, $a^3=6$ and A22 give $\Delta/(3KM)\to1$ and $-b_\partial\psi'(e)\to S$. Insert these uniform estimates into U14 before taking the limit. This proves the directional result even at ties. No differentiation of an asymptotic equivalence or exchange of a clearance limit with a stress limit is needed.

For the two manuscript examples $(o,e)=(20,5),(40,10)$ mm, the existing strict exposure bounds in §§8.4–8.5 already exclude area **throughout** $0<\sigma-\sigma_0\le10^{-6}$ MPa. A21 separately excludes all off-cut support within each fixed multiple of $\ell$ near the ceiling for both examples. If a positive band persists along a sequence approaching the ceiling, its nearest distance from the cuts divided by $\ell$ must diverge and its mass is $o(K)$. These are restrictions on a possible interior band. Neither implies its existence or absence over the remaining loads.
