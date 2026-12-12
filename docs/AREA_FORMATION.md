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
