# Contact at an active row and structure of the optimal stiffness

Technical companion to [U1–U7](ALL_TARGET_DISCRETENESS.md). All estimates are at one fixed geometry and stress. Constants need not be uniform at a vanishing clearance or at a moving ceiling. The compact permitted band $P$ lies strictly inside the overlap. There is no assumed separation between contact and the springs.

## 1. Fields and source bounds

Use the notation of U1 and the critical fields of U4. We also need the fields minimizing the continuous form at a prescribed finite free projection (U §6). The free projection includes the entire nonpositive spectrum of $Q$ on the affine-free space. This is finite by compactness, and consists of finitely many longitudinal frequencies with smooth transverse coefficients. In the following statements the prescribed projections range over a bounded set and the fields have uniformly bounded $H^2$ norms, as proved in U §6.

In an open neighborhood of $P$ within the overlap the gap satisfies, in distributions,
$$
 D\Delta^2 g+\frac{\sigma t}{2}g_{xx}
 =p-\frac{dx}{L}\,g(x,y)\,d\beta(y)+F(x,y)\,dx\,dy . \tag{T1}
$$
Here $\Delta$ denotes the Laplacian, $D=D_s/2$, $p$ is a positive measure supported on $g=0$ with uniformly bounded mass, and $F$ is a uniformly bounded combination of fixed smooth low modes (zero for unconstrained critical fields). Indeed the first variation is nonnegative on the feasible cone at a critical field and is nonnegative towards feasible fields at fixed projection for the other minimizers. At fixed projection the relative constant is free, so a strictly positive gap is feasible. Separation for the convex minimization on this affine space gives a positive functional on continuous gaps supported on the zero set. Equivalently the value of the constrained first variation on projection-free increments is represented by that functional: a strictly feasible increment excludes an abnormal multiplier. With the common half in the first variation removed, testing unit relative opening gives $p(1)=\int g\,d\mu_*$, uniformly bounded. The remaining functional annihilates the projection-free subspace and is a bounded combination of the projection coordinates (test their fixed lifts). For a critical field use the same argument for the supporting linear functional on the whole cone. Taking opposite half-variations yields T1 with the stated factors. Only interior variations are used below.

## 2. Interior second derivative bound

Uniformly on any smaller closed interior band,
$$
 \|g\|_{C^{1,1}}\le C . \tag{T2}
$$
Here are details specific to this two-dimensional problem. Use nested interior disks, restrict the right side of the biharmonic equation to a larger disk and convolve with $\Phi(z)=|z|^2\log|z|/(8\pi)$ in local length units. The remainder is biharmonic on a smaller disk and has bounded interior derivatives by the interior mean estimates (or convolution with a smooth radial reproducing kernel with unit mass and zero second moment, using the biharmonic circular mean formula). Its local $L^2$ norm is bounded by that of the field and the potentials. The $L^2$ forcing, including $g_{xx}$, has bounded Hessian potential by local square integrability of $\log|z|$. The spring source also has bounded Hessian potential since the absolute logarithm integrates uniformly along a horizontal line and $\beta$ has finite mass.

It remains to bound the potential of the positive contact measure. At a contact point $z_0$ the circular mean increment of $g$ over radius $r$ is nonnegative. For $|z-z_0|>2r$ the circular mean increment of $\Phi(\cdot-z)$ divided by $r^2$ equals $(\log|z-z_0|+1)/(8\pi)$, by the biharmonic mean formula. For $|z-z_0|\le2r$ it is $\log r/(8\pi)+O(1)$ uniformly by scaling (the mean increment of squared distance is $r^2$). The other potentials cost only $O(1)$ after division. Thus the positive integral of $\log_+(1/\max(r,|z-z_0|))$ against $p$ is uniformly bounded, and monotone convergence removes $r$. At any nearby point $x$ compare to a nearest contact point $z_0$ in the larger band: for every local contact source $z$, $|z-z_0|\le2|z-x|$. Sources outside a fixed neighborhood have bounded kernels. A finite covering with nested disks gives the same bound throughout the inner band. The distributional Hessian of $\Phi$ is bounded in magnitude by $C(1+|\log|z||)$ locally, with no atom. Hence the total Hessian is bounded and T2 follows. In particular $g$ and its gradient vanish together at interior contact points.

## 3. Uniform mode estimates

Let $g_j(y)=L^{-1}\int g(x,y)e^{-2\pi ijx/L}dx$. On a closed band slightly larger than $P$, for $0\le a\le3$,
$$
 |g_j^{(a)}(y)|\le C(1+|j|)^{a-3},\qquad
 \int |g_j^{(a)}(y)|\,dy\le C(1+|j|)^{a-4}. \tag{T3}
$$
Use one-sided representatives where needed. Moreover the total variation norm of the measure $g_j^{(4)}$ is bounded independently of $j$. To verify the high modes put $k=2\pi |j|/L$ and $\tau=\sigma t/(2D)$. The line kernel for the ODE after division by $D$ has multiplier $[(\xi^2+k^2)^2-\tau k^2]^{-1}$. It is the divided difference of $e^{-\sqrt a |y|}/(2\sqrt a)$ at $a=k^2\pm\sqrt\tau\,k$, with the decreasing order taken for positivity. Equivalently average its negative $a$-derivative over that interval. The latter is $(1+\sqrt a |y|)e^{-\sqrt a|y|}/(4a^{3/2})$. Consequently for $a_0\le3$ transverse derivatives and $b\le4$ frequency derivatives the bound is
$$
 C k^{a_0-3-b}\exp(-c k |y|) . \tag{T4}
$$
This follows by differentiating under the average parameterized by $k^2+\theta\sqrt\tau\,k$, $-1\le\theta\le1$, and absorbing polynomial factors into the exponential. Third derivatives have bounded one-sided values. Localize with a smooth transverse cutoff equal to one on a larger band. Commutator terms where the cutoff varies are exponentially small by separation, integrating derivatives onto the kernel if necessary. The pressure mode and the spring mode have bounded measure norms. Taking the sup and then integrating the exponential gives T3. The equation itself gives the fourth derivative bound using T3 for $a=0,2$. Finitely many low modes follow by the ODE with bounded measure forcing and the energy bound. No free-edge regularity at a physical endpoint is used.

## 4. Why the squared trace is smoother than the trace

Uniformly on the permitted band,
$$
 \left|\widehat{g^2}_n(y)\right|\le C(1+|n|)^{-5}. \tag{T5}
$$
For positive large $n$ write the convolution of $g_j$ and $g_{n-j}$. With a smooth even cutoff $\chi(j/n)$ equal to one on $|j|\le n/4$ and supported on $|j|<n/3$, retain twice the low-high sum. The remaining high-high part is $O(n^{-5})$ by T3 and summation. In the high mode of the low-high sum the spring forcing has total variation $O(n^{-3})$ by T3, hence contributes $O(n^{-6})$ after summing the low coefficients. Low forcing is absent there. For the pressure part put $r=y-y'$ and write $K_n(r)$ for the mode kernel including the constant $1/D$. Use the smooth compactly supported multiplier in $\theta=j/n$ given by $\chi(\theta)n^3 K_{n(1-\theta)}(r)$. It and its first four derivatives are bounded by $C e^{-c n|r|}$ for some smaller $c>0$, by T4. For this last multiplier the periodic convolution kernel is bounded by $C n (1+n\,{\rm dist}(x,L\mathbb Z))^{-4}e^{-c n|r|}$ in the coordinate normalized to period $L$, by four finite differences of its coefficients and the direct sum bound. Its zeroth, first and second absolute spatial moments are bounded by $C n^{-j}e^{-c n|r|}$ for $j=0,1,2$.

After factoring $e^{-2\pi i n x'/L}$ the low-frequency sum against a contact source $(x',y')$ is $n^{-3}$ times that convolution applied to $g(\cdot,y)$ at $x'$. By T2 and contact, $|g(x,y)|\le C({\rm dist}(x-x',L\mathbb Z)^2+|y-y'|^2)$ for nearby sources. For separated sources use the exponential bound. The three moment estimates make the absolute contribution at most $C n^{-5}$ uniformly per unit pressure mass. This proves T5, with negative indices by conjugacy. In particular arbitrary-phase trapezoidal quadrature of a squared gap on any row has error $O(n^{-5})$. Decay of the gap itself at this rate is not required.

## 5. Fourth derivative of the exposure

Put $\psi_u=L^{-1}\int g^2 dx$. In the open band containing $P$,
$$
 \psi_u^{(4)}=F_u(y)\,dy-\frac{2}{DL}\psi_u\,d\beta,\qquad
 \|F_u\|_{BV}\le C . \tag{T6}
$$
The factor $1/L$ in the last term is from the line density of $\mu_*$. Indeed differentiate $g_j\bar g_j$ four times and sum. Terms involving $g_j^{(4)}$ are paired with $g_j$; by T1 the pressure part vanishes since $g p=0$, the spring part gives the term displayed, and the smooth finite projection forcing contributes a bounded-variation density. The remaining terms have total differential order at most four, counting longitudinal factors $|j|$ as derivatives. For order four the sup bounds in T3 give a summable $O((1+|j|)^{-2})$ product. For its first transverse derivative place one factor in the integrated bound of T3 and the other in the sup bound. The same summable power results. When a third derivative is differentiated, pair the bounded fourth-derivative measure with the first derivative of size $O((1+|j|)^{-2})$. These absolute estimates justify the distributional product rule by finite sums and passage to the limit. They give T6 and uniform bounds through the continuous second derivative, with a bounded-variation representative of the third.

Average over the critical mixture U4. In the interval case $\psi\le M$ on $P$ and $E=\{\psi=M\}$ contains the support. Therefore in its interior
$$
 \psi^{(4)}=F(y)\,dy-\frac{2M}{DL}\,d\beta,\qquad F\in BV . \tag{T7}
$$
The identity also holds across the two cuts in the slightly larger open band since the spring measure is supported in $E$.

## 6. No singular continuous budget, and square-root summability

Write $h=\psi-M$. On $E$ inside $P$ one has $h=h'=0$. If a point is approached by other points of $E$ on a given side then $h''=0$ there and the corresponding one-sided trace of $h'''$ is zero. This follows successively from the second- and third-order one-sided Taylor formulas, using $h'''\in BV$. Except for the countably many endpoints of complementary intervals and the two cuts, both traces thus vanish on $E$. The singular continuous part of $D h'''$ is zero. For an elementary verification, subtract the restrictions of $h'''$ to each complementary open interval extended by zero. They sum to $h'''$ almost everywhere since it vanishes a.e. on $E$. The sum of the absolute boundary traces is finite by the interval estimate below plus finitely many exceptional ends. Thus distributional differentiation gives only ordinary densities in the gaps and atoms at endpoints. T7 now shows that the diffuse part of $\beta$ has density $(DL/(2M))F\,1_E$, bounded and nonnegative a.e.

For the interval estimate take a complementary interval $(a,b)$ with both ends interior to $P$ and in $E$. On it $h''''=F$ and $h=h'=0$ at each end. For $l=b-a$ integration against the two cubic Hermite value functions gives
$$
 -h'''(a+)=\int_a^b (1-3s^2+2s^3)F(y)\,dy,\qquad
 h'''(b-)=\int_a^b (3s^2-2s^3)F(y)\,dy,\qquad s=(y-a)/l .
$$
Both weights are nonnegative. The full absolute traces are bounded by $l\|F\|_\infty$. More sharply, $F$ cannot be strictly positive a.e. throughout a gap: integrating $h F$ gives $\int (h'')^2>0$ whereas $h<0$. Hence the positive part of $F$ there is bounded by the variation on that open interval. Each positive contribution to $h'''(b-)$ or $-h'''(a+)$ is bounded by $l\,\operatorname{Var}_{(a,b)}F$. There are at most two end gaps not of this form. At an interior atom T7 gives $2M b_i/(DL)=h'''(y_i-)-h'''(y_i+)$. For each side either the trace is zero by accumulation or the adjacent gap estimate applies, except at the finitely many exceptional endpoints. Summing square roots uses
$$
 \sum_{\rm gaps}\sqrt{l\,\operatorname{Var}_{(a,b)}F}
 \le |P|^{1/2}\operatorname{Var}_P(F)^{1/2}.
$$
This proves U1. The density assertion does not assume that a level set contains an open interval. For a prescribed finite set U1 holds directly and this interval argument is unnecessary.

## 7. A positive diffuse part contains an actual interval

In fact a density in U1 cannot be confined to a closed set of empty interior. Choose the regulated representative of $F$. At almost every point of $E$ with positive density in T7, $F$ is continuous and positive, and the point is a two-sided accumulation point of $E$. In a neighborhood of such a point $F$ is bounded below by a positive constant. Choose two points of $E$ in that neighborhood strictly on opposite sides. Any open gap between them would contradict the sign test $\int h F=\int(h'')^2>0$. The entire intervening interval therefore lies in $E$. On its interior T7 gives exactly $d\beta=(DL/(2M))F\,dy$, with no atoms and density bounded below. Up to a set of zero diffuse measure the positive-density part is covered by such intervals. Conversely, an exposure plateau alone need not carry stiffness if the residual density vanishes.

## 8. Continuation

[Formation and persistence](AREA_FORMATION.md) computes the normalized residual explicitly, proves its interior continuity and characterizes the active spans of each positive component. [Input certificates](AREA_CERTIFICATES.md) gives two-sided estimates for the structural input. [Sharp area coefficient](SHARP_AREA_DISCRETENESS.md) uses T5–T6 for the work error on arbitrary translated periodic grids in positive bands.

## Integrated alias continuation

[T8](SEPARATED_CROSSOVER.md) retains the transverse exponential localization in T3–T5 to obtain an O(h^6) squared-trace longitudinal alias error after summing equally spaced transverse levels with step h=L/m. Uniform compact-strict-range constants are used in the separated-profile crossover X10; no improved pointwise trace bound is asserted.
