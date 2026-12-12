# Sharp joint refinement of contact and connector counts

## 1. Model and scope

Use [U1–U17](ALL_TARGET_DISCRETENESS.md), with the whole permitted strip, $0<e<o/2$, two full periodic $H^2$ sheets modulo common gauges, $D=D_r=D_s/2$, prescribed uniform stress, initially touching frictionless overlap and zero preload. Write $C$ for the relative gap map and
$$
 Q_\mu=B-\sigma G+S_\mu,\qquad S_\mu[w]=\int (Cw)^2\,d\mu .
$$
The polarized forms have no half factor. A sampled design requires $Q_\mu[w]\ge0$ whenever $Cw\ge0$ at its chosen sites. Sites may be anywhere on the closed overlap. They are constraints, have zero stiffness and are independent of the positive springs in the permitted strip. Both counts are upper bounds. There is no displacement truncation.

Here are sufficient hypotheses for the result, stated also to allow its use beyond an onset argument.

1. At the fixed strictly attainable target the continuous optimum is uniform longitudinally on distinct interior levels $y_j$ with masses $b_j>0$ and $K=\sum b_j$. There are finitely many levels. A critical field $u$ has gap $g$, with $\langle g^2\rangle_x\le M$ on the permitted strip and equality on the levels, $M>0$. Its translates $u_\theta$ are parameterized by physical translation $\theta$ uniform on the circle.
2. $Q_*=Q_{\mu_*}$ is coercive on the kernel $E$ of a translation-equivariant projection onto one real sine/cosine pair of nonzero frequency with nonzero projection of $u$. Thus every field outside $E$ can be positively rescaled to $u_\theta+v$, $v\in E$. No relative affine freedom is removed.
3. The entire zero set of $g$ consists of closed contact intervals on the two physical edges. The gap is $C^1$ with strictly positive inward derivative near those intervals. In the normalization
$$
 Q_*(u,v)=\sum_i\int p_i(x)\,Cv(x,y_i^{\rm edge})\,dx
$$
each edge has finitely many separated intervals of positive length. Pressure is nonnegative, supported there and at each tip has the form $A z^{-1/2}+O(z^{-1/2+\eta})$ at inward longitudinal distance $z$, with $A,\eta>0$, and is locally square integrable away from the tips. Set $B_i=\sum_{\rm tips\ on\ edge\ i} A^2$.

In particular take a sufficiently small fixed positive increment under the manuscript's strict two-row onset screens, with the odd screen of [A1](ALL_LOAD_PLACEMENT.md) or its strict local version at the target. The optimal extreme rows have $b_1=b_2=K/2$. Use the even free carrier pair. The odd estimate in §1 of A1 is strictly positive on its carrier after minimizing over the complement. Retaining a sufficiently small fraction of the complementary free energy leaves the strict estimate intact by continuity. The remaining even noncarrier modes are controlled by the free spectral gap. The two distinct spring levels control the relative affine kernel, since a normalized vanishing-energy sequence would then converge to an affine gap vanishing at both levels. This proves coercivity on $E$. [Confinement](CONTACT_AFFINE.md), [global selection](FIVE_STEPS.md) and [P18–P19](CONTACT_PATCH.md) give hypothesis 3. The inward slope follows from the strict limiting slope and uniform first derivative convergence. All count limits below come **after** fixing the load and clearance.

## 2. Cost and allocation

Define
$$
 A_F=\frac1{D_s}\left(\frac{2}{(1-\nu)(3+\nu)}+\frac14\right),
 \quad H_e=\frac{2\zeta(3) A_F}{(2\pi)^3},\qquad H_I=\frac{\zeta(3)}{16\pi^3},
$$
$$
 C_N=\frac{H_I L^2}{D}\left(\sum_j\sqrt{b_j}\right)^4,
 \qquad C_Z=\frac{H_e L^3}{M}\left(\sum_i B_i^{1/4}\right)^4 .
$$
Both are stiffnesses. Indeed $p$ is force per length, $B_i$ is force squared per length, $A_F$ is inverse bending rigidity and $M$ is displacement squared. Changing the scale of $u$ cancels in $B_i/M$. Then
$$
 \boxed{K_m^{\rm check}-K\sim C_Z\frac{\log m}{m^3}.}\tag{U18}
$$
With a separate spring count, along every joint path $N,m\to\infty$,
$$
 \boxed{K_{N,m}^{\rm check}-K=
 C_N N^{-3}+ C_Z m^{-3}\log m+
 o(N^{-3}+m^{-3}\log m).}\tag{U19}
$$
Uniform longitudinal grids on each edge and each row attain this order with the sharp constants. For asymptotic equality, whenever the relevant term has positive limiting share, the corresponding counts in arbitrarily small fixed disjoint neighborhoods must have fractions
$$
 \alpha_i=\frac{B_i^{1/4}}{\sum_l B_l^{1/4}},
 \qquad \beta_j=\frac{\sqrt{b_j}}{\sum_l\sqrt{b_l}} .\tag{U20}
$$
This describes transverse concentration. It makes no uniqueness assertion about microscopic grids.

## 3. Lower bound for arbitrary checks

It suffices to treat feasible sequences with excess $\delta\to0$. Full contact feasibility follows by cone inclusion. Hence U6 gives weak convergence of spring measures to $\mu_*$. Also $\mathbb E_\theta Q_\mu[u_\theta]\le M\delta$ by exposure. Fix disjoint small collars of both edges avoiding the entire permitted strip. For each edge take the $n_i$ checks in its collar, project to their longitudinal coordinates and use the circle construction preceding U7. With Fourier coefficients normalized by $1/L$ it gives a real $P$ with
$$
 \widehat P_0=0,\quad P(x_l)=1,\quad
 \|P\|_\infty\le8,\quad {\rm Lip}(P)\le C n_i,\quad
 \sum |k|^3|\widehat P_k|^2\le n_i^3/(2\zeta(3)).
$$
Take $P=0$ for an empty collar. Write $R=1-P$. On this edge use the sum $T$ of the singular tip terms with fixed smooth disjoint cutoffs, further cut off to zero up to $L/m$ and fully on from $2L/m$ by smooth scaling. Direct integration gives
$$
 \int T^2\sim\int Tp_i\sim B_i\log m,\quad
 \|T\|_\infty=O(\sqrt m),\quad {\rm Lip}(T)=O(m^{3/2}),
 \quad \|T'\|_2=O(m),\quad \|T''\|_2=O(m^2).
$$
Thus $\sum |k|^3|\widehat T_k|^2=O(m^3)$ by Cauchy–Schwarz. Use gap trace $f_\theta=R T_\theta-m^{-6}$ on this edge, with fixed units for the small safety constant.

Lift it to a field $V_{i,\theta}$ by splitting the trace between sheets with opposite signs in proportion to their two summands in $A_F$. At inward distance $y$ on the terminating sheet and absolute distance $y$ on the continuing sheet use respectively, with $r=2\pi|k|y/L$,
$$
 (1+(1-\nu)r/2)e^{-r},\qquad (1+r)e^{-r}.
$$
Multiply by a fixed smooth collar cutoff equal to one near zero on both sheets. For the uncut profiles the first satisfies the free moment condition and the second has continuous first derivative across the line. Substitution in the bending integral gives the respective coefficients $(1-\nu)(3+\nu)D_s/2$ and $4D_s$ times the cubed physical frequency. The parallel trace split minimizes their sum at fixed difference, giving $1/A_F$. Cutting off adds at most $C\|f_\theta\|_2^2$ to this upper bound since differentiated tails decay exponentially and the mean has bounded cutoff cost. Dropping the nonpositive stress term,
$$
 Q_\mu[V_{i,\theta}]\le
 \frac L{A_F}\sum |2\pi k/L|^3|\widehat f_{\theta,k}|^2+C\|f_\theta\|_2^2.
$$
The phase average of the integer-frequency sum is $\sum_{k,l}|k+l|^3|\widehat R_k|^2|\widehat T_l|^2$. Use $|k+l|^3\le(1+\epsilon)|k|^3+C_\epsilon |l|^3$, then Parseval and finally $\epsilon\downarrow0$. Along $n_i/m\to a_i$ this proves
$$
 \limsup\frac{\mathbb E Q_\mu[V_{i,\theta}]}{m^3\log m}
 \le\frac{a_i^3 B_i}{H_e L^3},\qquad
 \frac{\mathbb E Q_\mu(u_\theta,V_{i,\theta})}{\log m}\to B_i .\tag{U21}
$$
The linear assertion uses the pressure identity, absence of springs in the collar and $\langle R\rangle=1$.

For fixed $t_i\ge0$ use $u_\theta-m^{-3}\sum_i t_i V_{i,\theta}$. At projected checks the edge trace of the lift equals $-m^{-6}$. Its normal change near the edge is bounded by $C m^{3/2} y(1+|\log(y/L)|)$. Indeed the two multipliers are convex combinations of the Poisson multiplier and $(1+r)e^{-r}$, whose line kernels are $y/(\pi(x^2+y^2))$ and $2y^3/(\pi(x^2+y^2)^2)$. Periodization and integration against the Lipschitz difference give this bound. For $y\le Lm^{-10}$ the safety constant dominates. At greater distances the scaled change is $o(y)$ uniformly near the edge. There the inward slope controls the change near zeros, while away from zeros a positive minimum dominates the $O(m^{-5/2})$ scaled amplitude. Hence even checks arbitrarily close to an edge are respected.

For the joint lower bound add the disjoint spring-band perturbations of [U7, §4](ALL_TARGET_DISCRETENESS.md) on their own scale $N^{-3}$, with parameters $s_j\ge0$. They preserve the full cone outside the edge collars. All cross work between the two corrections vanishes by support. Write $X=N^{-3}$ (zero for unrestricted springs), $Y=m^{-3}\log m$ and take subsequences with $X/(X+Y)\to\lambda$. Let $c_j$ be the limiting spring count fractions at the levels in the weak limit of counts divided by $N$. Expanding the sampled inequality, averaging and shrinking the spring bands after the count limit gives
$$
 \liminf\frac{\delta}{X+Y}\ge
 \lambda\sum_j\left(2s_j b_j-\frac{D c_j^3 s_j^2}{H_I L^2}\right)
 +\frac{1-\lambda}{M}\sum_i B_i\left(2t_i-\frac{a_i^3 t_i^2}{H_e L^3}\right).
$$
Here the linear spring estimate in §4 needs only weak convergence, obtained from $\delta=o(1)$ even if $\delta/X$ diverges. Maximize each scalar quadratic before minimizing over fractions. The identity
$\inf_{\sum r_l\le1}\sum d_l/r_l^3=(\sum d_l^{1/4})^4$
for positive $d_l$ follows by Hölder with equality only at proportional fourth roots. A missing fraction gives infinite cost for a term of positive share. This proves the lower bounds and U20, since the collars may be arbitrarily small.

## 4. Positive approximation of translated pressure

Place $n$ equally spaced checks on one edge, $h=L/n$. For each translate construct a positive measure $\omega$ on the checks **inside** the translated contact intervals. Assign pressure between successive nodes by the two linear interpolation weights, except within $12h$ of each tip. There pool the mass, find its centroid and split that mass between the nodes bracketing the centroid to preserve the first moment. Its inward distance is $(4+o(1))h$ since $\int_0^r z^{1/2}dz/\int_0^r z^{-1/2}dz=r/3$. Thus all selected nodes are in contact for large $n$, uniformly in phase. Unwrap the circle near each tip. For checked $u_\theta+v$ we have $\omega(Cv)\ge0$ exactly.

For an interval $J$ of length $O(h)$ subtract from a trace $w$ an affine function with derivative the average of $w'$ and matching one endpoint. The sup error is at most $C h |w'|_{H^{1/2}(J)}$ by Cauchy–Schwarz and the double-integral seminorm bound on mean deviations. Consequently the centroid modification costs $O(h^{3/2})$ in $H^{-3/2}$ since each group has mass $O(\sqrt h)$ and the difference annihilates affine functions. Ordinary linear assignment minus integration, denoted by $D_h$, satisfies
$$
 \|D_h f\|_{H^{-3/2}}\le C h^{3/2}\|f\|_2 .
$$
Indeed bound the mass variation per cell by $\sqrt h\|f\|_{2,\rm cell}$ and sum by Cauchy–Schwarz. For a tip segment of length $h$ the same error is $O(h^{3/2})$ directly from its mass and the affine estimate.

Keep only the smooth singular models cut off below $h\log^2 n$ and fully on above twice that distance. The discarded part beyond the first $h$ has squared $L^2$ norm $O(1+\log\log n)$, including the square-integrable remainder. The retained model has squared norm $\sim B_i\log n$ and derivative norm $O(1/(h\log^2 n))$. Project onto $|k|\le n/\log n$ to get $f$ with $L^2$ projection error $O(1/\log n)$. Hence
$$
 \omega-p_{i,\theta}\,dx=D_h f+o(h^{3/2}\sqrt{\log n})
 \quad\text{in }H^{-3/2},
$$
uniformly in translation. All errors here are bounded in the dual energy norm on $E$ by trace continuity and coercivity.

For each input frequency $k$ the normalized Fourier coefficients of $D_h f$ at $k+ln$ are
$$
 \widehat f_k\left[e^{-2\pi i ln x_0/L}
 {\rm sinc}^2(\pi k/n)-{\bf1}_{l=0}\right],
 \qquad {\rm sinc}(z)=\sin(z)/z ,
$$
with value one at zero for sinc and grid origin $x_0$. This follows by integrating the triangular hat against the input exponential and summing roots of unity. The bands are disjoint. The $l=0$ squared dual norm is bounded by $C h^4\sum |k||\widehat f_k|^2=o(h^3\log n)$. The other bands have squared dual norm
$$
 (1+o(1)) L A_F\sum_k|\widehat f_k|^2
 \sum_{l\ne0}|2\pi(k+ln)/L|^{-3}
 \sim H_e h^3 B_i\log n .\tag{U22}
$$
The estimate uses $k/n=o(1)$ uniformly and summable domination by $C|l|^{-3}$. Here a normalized Fourier coefficient of a measure includes $1/L$, explaining the factor $L$.

## 5. Combining the residuals

For clarity, the high-frequency inverse trace matrix used in U22 and [U9](ALL_TARGET_DISCRETENESS.md) in physical frequency $\xi$ is
$$
 |\xi|^{-3}\big[\operatorname{diag}(A_F,A_F,1/(4D),\ldots,1/(4D))+o(1)\big]
$$
for the two edges followed by the spring rows, with loads per unit length. To see this, rescale transverse distance by $|\xi|$. The bending norm divided by $|\xi|^3$ controls the rescaled $H^2$ norm uniformly. Stress changes that form by relative $O(|\xi|^{-2})$, row work by $O(|\xi|^{-3})$ by unit interval trace bounds. For the pure bending inverse use the profiles of §3 divided by their individual stiffnesses, using the continuing profile on both sheets at a row. Their cutoffs in fixed separated collars leave exponentially small residuals in the rescaled dual norm by integration by parts. This proves the matrix estimate by coercivity, including vanishing cross entries. The carrier projection affects only a fixed frequency. Even coincident longitudinal aliases from different grids therefore contribute additively to leading order.

Use U20 with integer rounding, uniform spring grids of original masses, and write $T$ for their spring form minus $S_{\mu_*}$. For unrestricted springs put $T=0$. By U9 and the squared-gap trace estimate there,
$$
 T[u_\theta]=o(X),\qquad
 \|T(u_\theta,\cdot)\|_{(E,Q_*)'}^2=M C_N X+o(X)
$$
for the discrete case. Specifically the leading row contribution is $M H_I L^2 b_j^2/(D N_j^3)$ for $N_j$ nodes. The estimates use high frequencies only at leading order, since the fixed low-frequency gap aliases are $O(N_j^{-3})$ by the modal trace bound. They apply to this complement as well. Form convergence $\|T\|=o(1)$ follows from compact $H^2$ embedding into continuous functions. By U22, the matrix estimate and Cauchy–Schwarz for the discarded errors,
$$
 \left\|T(u_\theta,\cdot)+\sum_i (p_{i,\theta}\,dx-\omega_i)C_i\right\|_{(E,Q_*)'}^2
 =M(C_N X+C_Z Y)+o(X+Y),\tag{U23}
$$
where $C_i$ restricts the gap to edge $i$. All remainders are uniform in phase.

Increase every spring mass proportionally by total $\Delta=C_N X+C_Z Y+\epsilon(X+Y)$ for fixed $\epsilon>0$. The added work on $u_\theta$ is $M\Delta+o(X+Y)$, its linear functional is $O(X+Y)$ and the complementary quadratic is bounded below by $(1-o(1))Q_*[v]$. In the linear term subtracting the nonnegative $\sum\omega_i(C_i v)$ gives a lower bound. Completing the square with U23 leaves at least $M\epsilon(X+Y)+o(X+Y)$ on every normalized checked field. Fields in $E$ alone are already stable. Letting $\epsilon$ decrease proves U18–U19.

## 6. Consequences and evaluation

The full-contact spring coefficient survives exactly when $m/[N(\log N)^{1/3}]\to\infty$. At a finite positive limiting ratio $c$, $N^3(K_{N,m}^{\rm check}-K)\to C_N+C_Z/c^3$. These statements follow by monotonicity of $\log m/m^3$ for large counts and comparison with each fixed $c$. Bounded check counts are excluded by U15. If a single equal-cost count $T=N+m$ is imposed, the least excess is asymptotic to $C_Z\log T/T^3$ by U18 and the choice $N=\lfloor T/(\log T)^{1/4}\rfloor$. Equality at this order requires and suffices that $N=o(T)$ and $N\gg T/(\log T)^{1/3}$, where $\gg$ here means a diverging ratio. No subleading optimizer is inferred.

For the symmetric onset branch P19 gives
$$
 C_Z\sim\frac{32H_e L^3 M_p^2}{\pi^2 M W}.
$$
In the normalization of [Five steps](FIVE_STEPS.md), $M_p\sim m_1 d$, $M$ has a positive finite limit and $d=\sigma-\sigma_0$. For any reference stiffness $K_0>0$ the width formula gives
$\lim_{d\downarrow0}d\log(C_Z/K_0)=a_0/(\kappa m_1)$.
The expansion is not uniform across a shrinking patch.

An alternative evaluation needs no tip localization. For a smooth nonnegative unit-integral mollifier supported in $[-h,h]$ by dilation, periodized on the circle,
$$
 B_i=\lim_{h\downarrow0}\frac{\|p_i*\eta_h\|_2^2}{\log(L/h)} .
$$
Within $2h$ of a tip the convolved singular model is $O(h^{-1/2})$. Beyond $2h$ its difference from the model is $O(hz^{-3/2})$ near the tip, of bounded squared integral. The convolved remainder is bounded in $L^2$. This proves the limit by Cauchy–Schwarz. Each mollified value is $Q_*(u,V)$ for a smooth lift of the translated reflected mollifier on that edge, zero on the other. At fixed $h$ these lifts have uniformly bounded norms, so strong energy approximations of the normalized continuous field may be taken first. Such approximations at the exact design follow by minimizing on the fixed carrier slice over smooth dense trials, correcting the uniform gap error by constant opening and restoring the carrier by Fourier projection before the repair. The projection here is the free carrier projection, which kills constant openings. Coercivity and the minimizing variational inequality give strong convergence from convergence of values.

This is a closed coefficient in continuous pressure data with a convergent evaluation, not an elementary solution of the obstacle problem. U15–U17 still apply without these patch and stability assumptions. Interior contact, vanishing slope, moving clearance and the unrestricted all-target sampling exponent require separate analysis.

## 7. Simultaneous onset and refinement

We now let the load move. This section concerns the symmetric two-row onset branch under manuscript (3)–(5) and the hypotheses of §1 above, with fixed geometry and positive fixed clearance. Use the fixed free projection normalization of [Five steps](FIVE_STEPS.md). There is one patch per edge, of common width $W$ and mass $P=M_p$. Put
$$
 d=\sigma-\sigma_0,\quad h=L/m,\quad r=W/h,\quad
 \mathcal F(r)=
 \begin{cases}
 1+\log(1/r),&0<r\le1,\\
 (1+\log r)/r,&r\ge1 .
 \end{cases}
$$
Here $h$ is a count scale. The actual pitch for equal division between two edges is approximately $2h$. Recall $P\sim m_1d$, $K\sim 2Ld/\mathfrak b$, $M\to\mathfrak b/2$ and $d\log(L/W)\to A=a_0/(\kappa m_1)>0$. In estimates with implicit constants use fixed reference units for length, stress and stiffness.

**Joint order theorem.** Uniformly along $d\downarrow0$, $m\to\infty$ and, when restricted, $N\to\infty$, define
$$
 X=C_N(d)N^{-3},\qquad Y=\frac{A_F P^2}{M} h^2\mathcal F(r)
$$
with $X=0$ for unrestricted stiffness. Then
$$
 \boxed{K_{N,m}^{\rm check}-K\asymp X+Y.}\tag{U24}
$$
The constants in this comparison are independent of all three limit variables. More precisely the lower bound is $(1-o(1))X+cY$ and the upper bound is $(1+o(1))X+CY$ for some positive constants. For $r\to\infty$ there is the sharper equivalent
$$
 \boxed{K_{N,m}^{\rm check}-K=
 X+C_Z(d)m^{-3}\log r+o(X+Y).}\tag{U25}
$$
All coefficients are those of §2 at the current load. In particular the logarithm counts pitches **within a patch**. The coefficient of $Y$ in the transition region is not asserted to be sharp.

### 7.1. Uniform estimates for the base solution

The pressure density in the scaled variable $s=(x-x_c)/W$ is $P$ times an arcsine probability density multiplied by $R$ from P18. Its angular factor converges to one in a fixed positive Hölder norm. In unit patch coordinates the two tip models with fixed smooth cutoffs therefore leave a uniformly bounded $L^2$ remainder after normalization to unit mass. On the physical line this remainder has norm $O(P/\sqrt W)$.

For distance $z$ just outside either endpoint, with $0<z<z_0$ fixed sufficiently small, the **edge gap** satisfies
$$
 0\le g\le C P z^2(1+\log(1+z/W)),\qquad
 g\ge cP z^2\log(z/W)\quad(z\ge C_0 W).\tag{U26}
$$
To prove this, the logarithmic convolution is continuous through the tips for each load by P18 (use the integrable inverse square root envelope). Subtract the zero curvature at the tip from the curvature outside. The singular part of the difference is
$$
 \kappa P\int_0^1 \log(1+z/(Ws))\,d\lambda(s)
$$
where $\lambda$ is the normalized pressure in distance from that tip divided by $W$. By P18 the measure differs from the unit arcsine law by a multiplicative $1+o(1)$ uniformly. The integrand is positive, so this relative estimate holds even for arbitrarily small $z/W$. Under the arcsine law the integral is $\operatorname{arcosh}(1+2z/W)$. Indeed its derivative in $t=z/W$ is $1/\sqrt{t(1+t)}$ by substituting $s=\sin^2\theta$ and then $\tan\theta$, and the integral vanishes at zero. The regular curvature difference is $O(z)$ by the uniform outer field and kernel bounds of P18 on a fixed neighborhood. This gives the stronger closed profile
$$
 \begin{aligned}
 g(z)&=\kappa P W^2\,\mathcal J(z/W)(1+o(1))+O(z^3),\\
 \mathcal J(t)&=\int_0^t(t-s)\operatorname{arcosh}(1+2s)\,ds\\
 &=\frac{(2x^2+1)\operatorname{arcosh}x-3x\sqrt{x^2-1}}{16},
 \qquad x=1+2t .
 \end{aligned}\tag{U26a}
$$
Here $g(z)$ denotes the edge gap measured outwards from the tip in the longitudinal direction. The two initial values vanish, and differentiating twice verifies the primitive. The relative $o(1)$ on the first term is uniform for $0<z<z_0$. In particular
$$
 \mathcal J(t)\sim (8/15)t^{5/2}\ (t\downarrow0),\qquad
 \mathcal J(t)\sim \tfrac12 t^2\log t\ (t\to\infty).
$$
For $z\le W$ the ratio of the cubic error to the main term is $O(\sqrt{zW}/P)$. For $W\le z\le\sqrt{LW}$ it is $O(\sqrt{LW}/P)$. For larger $z$ it is $O(z)$ since $P\log(\sqrt{L/W})$ stays bounded below. Thus the main term alone is equivalent in every joint limit $z,d\downarrow0$, and choosing $z_0$ small proves U26. Away from the two base zeros there is a uniform positive margin. The inward slope bound is uniform near the zeros by the first derivative convergence in [Contact affine](CONTACT_AFFINE.md). The gap on the permitted strip is bounded below by a positive constant since $\Delta_0>\Delta_\epsilon$.

On $E$ from §1 separate the low longitudinal harmonics $0,\pm1$ from the others. The low-block inverse is $O(1/d)$ in energy coordinates. Indeed the free noncarrier and nonaffine complement has a uniform gap. On the remaining affine and odd carrier space the form divided by $d$ has positive limiting matrix by the two distinct rows, $\Sigma_\epsilon^2>\mathfrak b$ and orthogonality of the harmonics. Coupling to the gapped space is $O(d)$ and costs $O(d^2)$ on elimination. Higher blocks are uniformly coercive. These bounds use full plate norms modulo common gauges.

### 7.2. Spring errors and transverse mass at moving load

Here $X\asymp d^2 N^{-3}$. On the equal row grids with counts $N/2+O(1)$ the spring error $T$ satisfies uniformly in phase
$$
 T[u_\theta]=o(X),\quad
 \|T(u_\theta,\cdot)\|_{(E,Q_*)'}^2=(1+o(1))M X,\quad
 |T[v]|\le o(1)Q_*[v]\quad(v\in E).\tag{U27}
$$
For detail, at the rows the gap coefficients of index $|k|\ge2$ are $O(d(1+|k|)^{-5})$. For large $k$ the source from the edges is $O(d)$ times an exponentially decreasing transfer by fixed separation. The two row sources equal $-\Lambda$ times the corresponding gap coefficients, multiplied in the displacement equation by a matrix of norm $O(|k|^{-3})$. Absorb this term. Finitely many remaining noncarrier harmonics obey the bound by the gap. Thus the squared gap has the same high tail for $|k|\ge3$ by convolution. This gives direct work $O(d^2N^{-5})$ and low-block linear residual $O(d^2 N^{-5})$ before the inverse. For the other blocks use U9 with its uniform rescaled matrix. Explicitly, for row count $n$ the folded coefficients at $k=ln+j$, $|j|\le n/2$ with a half-open convention, $l\ne0$, equal the original coefficient at $j$ up to a phase and $O(d n^{-5})$ from the other aliases. The central band error has only this latter bound. Dominated summation with weights $O(n^{-3}|l|^{-3})$ gives U27 by Parseval. Finally $T=o(d)$ in form norm by compact trace convergence, proving the relative quadratic estimate.

For the lower bound one cannot infer concentration after division by $d$ from unscaled weak convergence. Suppose the excess is $O(X+Y)=o(d)$, where the last estimate follows from $d\log(L/W)=O(1)$ and $h\to0$. Take any weak limit of the transverse marginal of $\mu/d$. Its mass is $2L/\mathfrak b$. The free trial $\Delta_0+F(y)\cos(qx)$ averaged over translates forces support on the two extreme permitted levels since its exposure has strict maxima only there. The masses are equal. To see this, perturb the free gap to
$$
 \Delta_0+t(2y/o-1)\Sigma_0+
 (F(y)+t\Sigma(y))\cos(qx),\qquad
 \Sigma(y)=\phi(y+a-o)+\phi(y-a).
$$
Here $t$ is a small signed amplitude, $a=b/2$. Both endpoint amplitude constraints hold with equality and strict monotonicity of $F$ persists for small $t$ with derivative exceeding the absolute affine slope. Thus the entire cone is respected. The geometric energy is $L(1+t^2)$. The limiting averaged inequality is tight at zero, so its derivative vanishes. The two exposure derivatives are opposites of magnitude $2\rho\Delta_0\Sigma_0-\Delta_\epsilon\Sigma_\epsilon>0$. Indeed the positive cosh representation (4) makes $F$ a positive sum of sinh functions measured from mid-overlap, so $\Delta_\epsilon\le\rho\Delta_0$ and $\Sigma_\epsilon\le\Sigma_0$. This proves the mass assertion.

Apply the spring-band argument of §3 with amplitudes $d N^{-3}s_j$ instead of $N^{-3}s_j$. The linear work divided by $d$ converges on shrinking bands to $M(0)L/\mathfrak b$ per row by the preceding marginal limit, the zero longitudinal mean and uniform convergence of the phase exposure. The Hessian errors in U7 are uniform by bounded base energy. Optimization therefore supplies $(1-o(1))MX$ in the averaged form inequality, independently of the check perturbations below. Equivalently this argument can be taken on every subsequence with $X/(X+Y)$ bounded away from zero. If the share tends to zero, omit the spring perturbation and absorb $X$ into an arbitrarily small fraction of the positive check bound.

### 7.3. Checks when a patch occupies at most a bounded number of pitches

First let $r\to0$. A fixed positive fraction of translations keep both patch centers at longitudinal distance at least $h/8$ from every check projection, since the excluded length is at most $2m(h/4)=L/2$. On those translations U26, the slope margin and compactness away from zeros allow subtraction of a constant relative opening
$$
 b=cP h^2\log(h/W)
$$
with small fixed $c>0$. This has no free work. Its linear pairing with $u_\theta$ is at least $c' db$ by the positive permitted gap and the mass of $\mu$. The quadratic cost is $O(db^2)$ and $b=O(h^2)$. On other phases make no such change. This gives a gain at least a constant times $MY$ in the averaged inequality. The cross work with the spring perturbation is $O(d^2 N^{-3} b)=o(X)$ since only springs pair with a constant opening.

For $r$ in any compact subinterval of $(0,\infty)$ use the same set of translations. On one edge subtract a smooth nonnegative bump centered on the patch midpoint of longitudinal and transverse radii at most $h/16$, with unit plateau on half those radii, realized on the terminating sheet. No check sees it. The pressure pairing is at least $cP$ by the scaled density and its bending cost at most $C h^{-2}$ by two-dimensional scaling. Amplitude $c' P h^2$ for small $c'$ gives gain at least $c''P^2h^2$. Its support avoids all springs and their band corrections.

For the upper bound divide checks equally between the physical edges. Use ordinary barycentric pressure assignment of §4, allowing nodes outside the interval. This time
$$
 \omega(C_i v)\ge-\omega(g_\theta),\qquad
 \omega(g_\theta)\le C P^2 h^2(1+\log(1+C h/W))
$$
by U26. The error functional on $H^{3/2}$ has norm at most $CPh$ by the cell affine estimate applied to total mass. On harmonics $0,\pm1$ it is $O(Ph^2)$ by ordinary interpolation. Its squared dual energy is therefore at most $C(P^2h^2+P^2h^4/d)$. The second term is $o(MY)$ uniformly for bounded $r$. In fact if $h\le\sqrt{LW}$ then $h^2/d\to0$, otherwise $d\log(h/W)$ is bounded below. This proves the required order for the check cost, including twice the nonzero slack in the polarized expansion.

To keep the coefficient of $X$, the two high-frequency residuals have cross work $o(X+Y)$. For any fixed frequency cutoff the check residual below it has squared inverse norm $O_{\rm cutoff}(P^2 h^4/d)=o(MY)$, and U27 has negligible bounded-frequency part. Above the cutoff use the separated inverse matrix in §5, uniformly for small $d$, then send the cutoff to infinity. Its diagonal coefficients are uniformly positive after scaling by $|\xi|^3$, so Cauchy–Schwarz bounds the cross work by a vanishing factor times the product of the two norms. This argument requires no nonresonance of the counts.

### 7.4. Many pitches per shrinking patch

Now $r\to\infty$. We give the changes to §§3–5 needed for uniformity. In the lower bound use the two tip models on each edge with outer cutoffs on the scale $W$, inner cutoffs on scale $h$. Uniformly,
$$
 \int T^2\sim\int Tp_i\sim B_i\log r,\qquad
 B_i\asymp P^2/W,\qquad
 \|T^{(j)}\|_2\le C\sqrt{B_i}\, h^{-j}\quad(j=1,2).
$$
These follow by scaling, with the remainder estimated by Cauchy–Schwarz as in §7.1. In particular $\sum |k|^3|\widehat T_k|^2=O(B_i m^3)$ in fixed units, smaller by a logarithm than the leading bound. Replace the safety constant in §3 by $m^{-6}P/\sqrt{Wh}$ in fixed units. The trace amplitude is $O(P/\sqrt{Wh})$ and its Lipschitz bound is $O(mP/\sqrt{Wh})$. The same Poisson argument works below $Lm^{-10}$. Above that distance the scaled normal change divided by distance is $O(m^{-2}P\log m/\sqrt{Wh})=o(1)$ since $W\ge h$. The scaled amplitude is also $o(1)$ and the safety term paired with pressure costs $o(B_i\log r)$ before scaling. Thus U21 holds with linear normalization $B_i\log r$ and quadratic normalization $m^3B_i\log r$, with right sides $1$ and $a_i^3/(H_e L^3)$ respectively. The same optimization gives the check term of U25, including the factor from two edges.

For the upper bound on each grid write $h_i=L/n_i$, $r_i=W/h_i$. Use the centroid repair of §4, whose centroid ratio tends uniformly to $1/3$ by P18. The modified mass is $O(\sqrt{B_i h_i})$, giving squared error $O(B_i h_i^3)$ in $H^{-3/2}$. Retain the singular models from distance $h_i\log^2 r_i$, with a smooth cutoff over one more such length. The first pitch costs $O(B_i h_i^3)$ in squared error by the same mass estimate. Beyond it the discarded part has squared $L^2$ norm $O(B_i(1+\log\log r_i))$. The retained function has squared norm asymptotic to $B_i\log r_i$ and derivative norm $O(\sqrt{B_i}/(h_i\log^2 r_i))$. Thus projection to $|k|\le n_i/\log r_i$ costs $O(\sqrt{B_i}/\log r_i)$ in $L^2$. Apply the alias calculation U22 on the uniformly coercive high blocks. The true difference on the low blocks, **before** splitting into estimates, has size $O(Ph_i^2)$ because both endpoint groups and each ordinary cell preserve first moments. Its squared inverse cost relative to $B_i h_i^3\log r_i$ is
$$
 O\big(W h_i/(d\log r_i)\big)=o(1).
$$
The same estimate holds for any fixed set of modes. This avoids multiplying the high-frequency remainder by a diverging low-mode inverse. With $n_i=m/2+O(1)$ we have $\log r_i\sim\log r$. The separated inverse matrix therefore gives U23 with $X+C_Z(d)m^{-3}\log r$ as the stiffness excess. There is no contact slack.

In all upper constructions increase the spring budget proportionally by $\Delta=O(X+Y)=o(d)$ with the coefficient from the preceding squared dual and slack bounds plus an arbitrarily small fixed multiple of $X+Y$. Its direct work is $(M+o(1))\Delta$, its linear functional costs $O(\Delta^2/d)=o(X+Y)$ in squared inverse norm and its quadratic is positive. Complete the square as in §5 with U27. The three alternatives for subsequential limits of $r$ in $[0,\infty]$ establish U24 and U25. In particular if uniform comparison failed, an offending sequence would have a subsequence in one of the three cases.

### 7.5. Count thresholds

Because $C_N(d)/d^2$ and $P^2/(Md^2)$ have positive finite limits, U24 gives a necessary and sufficient condition for retaining the continuous-contact leading spring coefficient along moving loads,
$$
 \boxed{\frac{N^3}{m^2}\mathcal F(mW/L)\longrightarrow0.}\tag{U28}
$$
For necessity use the additive lower estimate of U24, and for sufficiency use its upper estimate. For instance, when $d\log m\to\tau<A$, the excess for unrestricted springs is of order $d/m^2$ and U28 reduces to $m\sqrt d/N^{3/2}\to\infty$ in fixed stress units. When $d\log m\to\tau>A$ finite, the ratio of the true check excess to the fixed-load expression $C_Z(d)m^{-3}\log m$ tends to $1-A/\tau$. At equality $\tau=A$, subexponential factors matter. In particular along $m\sim L/W$ the check excess is of order $d^2/m^2$, whereas substituting into U18 would overestimate it by an unbounded factor of order $1/d$.

For a test using only the explicit strip coefficients, [Five steps](FIVE_STEPS.md) gives
$$
 W_{\rm as}=4L\exp\!\left[-\frac{A}{d}-\frac{\beta}{\kappa}
 -\frac{a_1}{\kappa m_1}+\frac{a_0m_2}{\kappa m_1^2}\right].
$$
One may replace $W$ by $W_{\rm as}$ in U24–U28 wherever it occurs in the **count scales** and in the leading equivalent $C_Z\sim32H_e L^3 m_1^2d^2/(\pi^2 M W)$. Indeed $W/W_{\rm as}\to1$ and the absolute logarithmic derivative of $\mathcal F$ is at most one on either side. The local physical gap estimate U26 still refers to actual endpoints. The sharp prefactor at bounded $mW/L$ is derived separately in §§7.6–7.7 and the linked proofs. The reference area test remains open outside the intervals of [F13](FINITE_LOAD_PLACEMENT.md).

### 7.6. Subsequent coefficient and coverage results

[U29–U39](FINITE_PITCH_CONTACT.md) now give the coefficient for every strictly positive finite limiting ratio, an elementary optimum up to $8\exp(-7/2)$ and a further vanishing-ratio equivalent at the exponential threshold. [U40–U42](ALL_TARGET_DISCRETENESS.md) characterize all-target convergence under A1 using the translated reaction support.

### 7.7. Subsequent sharp continuations

[U43–U48, U51–U52](FINITE_PITCH_CONTACT.md) give the remaining sparse constant and combine all ratios under this section's hypotheses. [U49–U50](ALL_TARGET_DISCRETENESS.md) supply a general A1 reaction formula and the separated square-integrable line theorem, including irregular zero sets. These conclusions have different orders of limits.


### 7.8. Odd-count second-order contact continuation

X17–X21 in [FINITE_COUNT_CLOSURE](FINITE_COUNT_CLOSURE.md) give an exact quadratic continuous bias coefficient for regular edge intervals and an iterated closed onset limit for the reference small-load branch, using the exponential width and whole-zero-set characterization. For nondegenerate interior quadratic curves a different augmented normal-trace form is needed. This is a spring-count parity law with the full contact cone, not a new finite-pitch check-count optimizer. The reference area test remains open above F22.
