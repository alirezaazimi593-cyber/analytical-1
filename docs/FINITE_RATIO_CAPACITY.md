# Fixed-clearance count and stiffness at finite ratio

This continues [FZ1–FZ10](FIXED_CLEARANCE_CEILING.md) and [FC1–FC3](FIXED_CLEARANCE_COUNT.md). The count needed to reach a stress and the count needed to recover the continuous budget are distinct. Here we resolve the intervening limit by a universal scalar function. Its general evaluation is a nested limit of finite matrix operations. The [dense expansion](DENSE_CEILING_CORRECTION.md) gives an explicit zeta coefficient without a cell optimization.

## 1. Normalization and statement

Keep the [manuscript §2](../manuscripts/optimal-connector-placement.md) assumptions: fixed $0<e<o/2$, identical periodic Kirchhoff–Love sheets, $0<\nu<1/2$, no initial pressure, full nonnegative gap, fixed prestress, no membrane transfer. Retain the relative affine modes, remove common gauges, use $G=1$ and no half factors. Write $D=D_r$, $I=I(e)$ and $S=-I'_+(e)>0$ from FZ8. Let $F_N(K)$ denote the supremum of the first stress with at most $N$ positive point springs of total stiffness at most $K$, including arbitrary clusters. $K=\infty$ allows rigid zero constraints. Define
$$
 d=\frac{2L}{N},\qquad w_N=\frac{K d^3}{2LD},\qquad
 \lambda_N=\frac{I-\sigma_\star}{S d},\qquad c=(3/4)^{1/3}.
$$
The nominal spacing $d$ uses the total count even for unequal rows. $w_N,\lambda_N$ are dimensionless. Use subscript $P$ for all transverse sites in the permitted strip, $R$ for the two extreme rows alone. In formulas without a subscript choose the same class throughout.

**Theorem.** There are geometry-independent functions $C_P(w)\le C_R(w)$ such that for $N\to\infty$ and $w_N\to w\in(0,\infty]$,
$$
 \boxed{\frac{I-F_N(K)}{Sd}\ \longrightarrow\ C(w).} \tag{M1}
$$
They are continuous and strictly decreasing on $(0,\infty)$, with limit $C_\infty=C(\infty)>0$. At every finite $w$ one has $C(w)>c w^{-1/3}$. With $H_I=\zeta(3)/(16\pi^3)$,
$$
 \frac{539}{130784}\le C_\infty\le cH_I^{1/3},\qquad
 C(w)\le c(w^{-1}+H_I)^{1/3}. \tag{M2}
$$
The two classes need not be assumed identical. No best finite pattern is postulated. The same constants apply to any geometry satisfying FZ1 with this local plate energy. All statements below refer to the two-sheet model.

For $\Delta=I-\sigma_\star\downarrow0$ and least count $N_f$ admitting a finite budget,
$$
 \boxed{\lim_{\Delta\downarrow0}\frac{\Delta N_f}{2LS}=C_\infty,\qquad
 \lim_{\lambda_N\to\lambda}\frac{d^3 K_N^\star}{2LD}
 =\begin{cases} C^{-1}(\lambda),&\lambda>C_\infty,\\
 +\infty,&0<\lambda\le C_\infty .
 \end{cases}} \tag{M3}
$$
Here the inverse budget limit also has $N\to\infty$. Below $C_\infty$ even rigid arrays eventually fail. At equality bounded scaled budgets fail; the sign of the finite-count rigid error there is unresolved. Equations M1–M3 are leading equivalents. Section 7 defines the constants by finite operations and ordered limits.

## 2. The local periodic problem

Use dimensionless coordinates $X=x/d$, $Y=$ signed distance from the nearest cut divided by $d$, positive into the permitted strip. The outer opening of a rigid field at unit curvature is $Q(Y)=Y_-^2/2$. A pattern $\mathcal A$ has period $T>0$, finitely many points $(X_i,Y_i)$, $Y_i\ge0$ (zero for class R), and positive weights $b_i$. They correspond to physical stiffness $Db_i/d^2$. Write $\langle\cdot\rangle_T$ for longitudinal mean. For a real correction $v$ on the whole periodic cylinder, impose
$$
 v\in H^2_{\rm loc},\quad \int|D^2v|^2<\infty,\quad Q+v\ge0 .
$$
Define
$$
 J(\mathcal A)=\sup_v
 \left\{-2\langle v_Y(\cdot,0)\rangle_T
 -\frac1T\int|D^2v|^2-\frac1T\sum_i b_i v(X_i,Y_i)^2\right\}. \tag{M4}
$$
Rigid sites impose $v(X_i,Y_i)=0$ with no quadratic term there. At these sites $Q=0$. Only the **mean line trace** of a slope occurs. The full crossing energy is used on both sides of the cut. In particular it would be incorrect to clamp the correction or discard its exterior curvature at $Y=0$.

Let $C(w)$ be the infimum of $J$ over patterns with $\#\mathcal A/T\le1$ and $\sum b_i/T\le w$. At $w=\infty$ use all rigid sites. Coordinates run over the entire allowed half-cylinder in P. The infimum is unchanged by repeating a pattern: averaging the test over repeats preserves the obstacle and increases the concave objective, and periodic tests can be repeated. Under dilation by $a>0$ multiply both coordinates and $T$ by $a$, the correction by $a^2$ and the weights by $a^{-2}$. Count density, weight density and $J$ are multiplied by $a^{-1},a^{-3},a$, respectively. With count density bound $\gamma>0$ and weight density bound $w$, the infimum is therefore $\gamma^{-1}C(w/\gamma^3)$.

For clarity we establish several facts used in passing between the cell and the plates.

* **A site controls the affine ambiguity.** On a fixed periodic rectangle containing a site with an open neighborhood, a bound on the Hessian and the sampled absolute value controls the local $H^2$ norm up to a fixed constant for $Q+v\ge0$. Subtract the affine approximation by second-order Poincaré and use $H^2\hookrightarrow C^0$ on the rectangle. The intercept at the site is bounded; testing opposite points a fixed distance from it bounds each affine slope because $v\ge-Q$. Use a larger periodic lift for a seam site. On a row of auxiliary sites at $Y=0$ with spacings bounded above and below and weights bounded below, sum this estimate on overlapping rectangles. For fixed $R$ it gives
$$
 \|v\|_{H^2(|Y|\le R)}^2\le C_R(T+\mathcal B),\qquad
 \mathcal B=\int|D^2v|^2+\sum b_i v_i^2 .
$$
Here and below rigid constraints are enforced separately. The constants in this row estimate are independent of the total period. Thus tests with objective at least $-1$ have $\mathcal B\le C T$ by the line trace and Cauchy–Schwarz. For any fixed nonempty pattern the same bounds hold with pattern-dependent constants, including when the first site is off the cut. Empty patterns have infinite release by a broad nonnegative sloping trial.
* **Truncation.** With these bounds one can multiply $v$ by a cutoff in $Y$, equal to one near zero and zero beyond a fixed height, losing arbitrarily little in M4. This operation preserves the obstacle since it interpolates with $Q$, and reduces the spring term. On $R<|Y|<2R$ the additional Hessian terms have squared norm bounded by
$$
 C\int_{R<|Y|<2R}\big(R^{-2}|\nabla v|^2+R^{-4}|v|^2\big).
$$
Summing over all dyadic $R\ge1$ gives $O(T)$: on each half-line use the weighted inequalities $\int_1^\infty |f|^2 y^{-2j}\le C_j(|f(1)|^2+\int_1^\infty |f'|^2 y^{2-2j})$ for $j=1,2$, by integration by parts first to a finite endpoint. Apply $j=1$ to the first derivatives and $j=2$ to the value. Among $M$ annuli choose one with the above integral and Hessian energy at most $CT/M$. The loss per unit length is $O(1/M)$, uniformly for the auxiliary rows. For a single finite-energy field, sending the cutoff to infinity gives convergence of Hessians in $L^2$. This also proves that $\int[(1-\nu)|D^2v|^2+\nu(\Delta v)^2]=\int|D^2v|^2$ by the compactly supported periodic determinant identity. This cancellation explains the absence of an extra Poisson parameter in M4.
* **Seams.** After the height cutoff, on a long period with auxiliary sites the local $H^2$ norm squared up to the retained height is $O_M(T)$. One can set $v$ to zero near any fixed number of longitudinal cuts at $o(1)$ loss per length. Multiply by a cutoff between zero and one varying on intervals of width $\sqrt T$ with first two derivatives $O(T^{-1/2}),O(T^{-1})$. The principal Hessian term can only decrease in norm. The product terms have norm $o(\sqrt T)$ and the removed linear work is $o(T)$ by the line trace. This does not presume local uniformity of the energy.

For a fixed nonempty pattern the supremum is finite and attained by local compactness, weak lower semicontinuity and exhaustion. It varies continuously under motion of sites and weights at fixed finite positive weights, including collisions: on fixed rectangles the upper estimate follows by extracting maximizers with uniform bounds using one persisting site, and the lower by compactly supported tests. Uniform increase of the weights to infinity gives the rigid value by the same compactness and vanishing sampled values.

Dilation and monotonicity give, for $0<w_1<w_2$,
$$
 C(w_2)\le C(w_1)\le (w_2/w_1)^{1/3}C(w_2).
$$
A single cut grid gives finiteness. The rigid infimum is the limit at infinity by taking any fixed near-optimal rigid pattern and increasing its finite weights. The positivity and strictness used later are proved in §6.

## 3. Repetition of one finite pattern gives the lower stress bound

For a fixed pattern with at least one site on $Y=0$ of positive weight (or rigid), repeat an integral number of periods on each cut. Use a spacing scale $d'$ with $d'/d\to1$ such that $L/(T d')$ is integral, and use physical stiffness $D b_i/(d')^2$. Count and budget limits are respected for all large $N$ if the two densities are strictly below their allowances. For any near-optimal pattern, both strict inequalities and a cut site can be arranged at arbitrarily small cost: dilate slightly, repeat sufficiently many copies, then add a single positive cut spring per enlarged period. Adding a spring decreases the release. If the limiting scaled budget is infinite one can first use a fixed large finite budget. For this proof write $d$ for $d'$.

We show that the resulting stress has deficit at most $d S J(\mathcal A)+o(d)$. Use FZ3 with the same projection $v_{\rm pr}$, normalized nearly minimizing fields $u$, and $w_{\rm pr}=u-v_{\rm pr}$. The repeated cut sites control relative affine displacements. Indeed the sampled row trace with mesh $Td$ has norm at most $C d^{3/2}$ times the square root of spring work, or zero under rigidity. By the $H^{3/2}$ sampling estimate of [FC §1](FIXED_CLEARANCE_COUNT.md) applied to $Cw_{\rm pr}$,
$$
 \sum_{\rm cuts}\|Cu(\cdot,\mathrm{cut})\|_2
 \le C_\mathcal A d^{3/2}\sqrt{E},\qquad E=B[w_{\rm pr}]+\text{spring work}.
$$
Apply the same estimate to $u$ first for initial compactness. The limit is a rigid minimizer by the strip-invisible upper trial at stress $I$, the rigid comparison and convergence of $B$. Here the trial is any field with zero gap on the permitted strip. The outer localization FZ10 uses only this trace bound and the plate energies, with $d$ replacing $\ell$. The absorption proof there gives $E=O(d)$: if $E/d\to\infty$, the normalized weak limit of $w_{\rm pr}/\sqrt E$ has clamped gap at the cuts; FZ3 and FZ10 give the same strictly positive contradiction. At scale $\sqrt d$ the residual bulk term $R[w_0]$ is nonnegative as in FZ10.

Here are details of the local passage, including the outer half of each period. In each period starting at $x_j$ use the correction
$$
 V_j(X,Y)=d^{-2}(Cw_{\rm pr})(x_j+dX,\mathrm{cut}\pm dY),
 \qquad 0<X<T ,
$$
with sign into the central strip. Regard it as a function of macroscopic $x$ constant for $x$ in that period. Use the measure $dx\,dX\,dY/T$. For any fixed height the $L^2_x H^2_{X,Y}$ norms are bounded. The Hessian bound follows from $E=O(d)$; the cut value bound and the slope estimate of FZ10, followed by transverse integration, control the values and normal derivatives. The tangential first derivative follows by local interpolation on the fixed rectangle. Pass weakly on increasing heights. Opposite $X$ traces of the limit agree for value and first derivatives: their piecewise constant macroscopic representatives differ by a shift of $Td$ since adjacent physical traces match. Test against smooth periodic functions of $x$ and shift the test. Denote the periodic weak limit by $V(x,X,Y)$.

The rescaled gap of the comparison field tends strongly in local $L^2$ to $m(x)Q(Y)$ by FZ4 and the clamped traces. The piecewise evaluation of $m(x_j+dX)$ converges strongly to $m(x)$ by smooth approximation. Thus $mQ+V\ge0$ on the full cell. At samples $Y_i\ge0$ the comparison gap vanishes exactly, and point evaluation is a bounded linear functional on the fixed two-dimensional $H^2$ rectangle. This gives weak lower semicontinuity for the spring work and exact rigid zeros. Similarly the linear cut work converges by the slope trace and strong convergence of the macroscopic curvature in the pairing. With the positive bulk remainder set aside, the layer contribution to the shifted quotient divided by $d$ is bounded below by the sum over both cuts of
$$
 D\int_0^L\left[
 2m\langle V_Y(\cdot,0)\rangle_T+
 T^{-1}\int|D^2_{X,Y} V|^2+
 T^{-1}\sum_i b_i V(X_i,Y_i)^2\right]dx .
$$
For the elastic part first use the full positive Poisson density on finite rectangles after splitting off the weak bulk limit (its energy on shrinking layers vanishes). Exhaust both half-cylinders and then use the determinant identity of §2. The work normalization follows from $D b_i d^{-2}(d^2 V_i)^2/d=Dd b_i V_i^2$. At $m>0$ divide the cell field by $m$, and at $m=0$ use nonnegativity of the quadratic terms. The bound is at least $-D J(\mathcal A)\sum_{\rm cuts}\int m^2\ge-SJ(\mathcal A)$. This proves the asserted lower stress bound. Optimizing by approximation gives $\limsup (I-F_N)/(Sd)\le C(w)$.

## 4. Every competing layout admits a matching release

Set $T_0=L/d=N/2$. Assign each point to its nearer cut (break midpoint ties arbitrarily), retaining its actual $Y_i\ge0$. Lay the two rescaled circles end to end on a torus of length $2T_0=N$ and put $b_i=k_i d^2/D$. For a rigid comparison take all sites rigid. No density bound is required on either half. Add an auxiliary cut grid with spacing between $B$ and $2B$ for a large fixed $B$ and unit weights, rigid in the rigid case. The augmented counts and masses per unit length are at most $1+1/B$ and $w_N+1/B$ respectively. By dilation, the augmented release is at least
$$
 (1+1/B)^{-1}
 C\!\left((w_N+1/B)/(1+1/B)^3\right)
$$
with $C_\infty$ in the rigid case. For $w_N\to\infty$ one may replace all springs by rigid ones for this upper stress comparison.

Take tests within $o(1)$ of the augmented release. Truncate them in height and at the seams by §2. For fixed $B$ and any tolerance the retained height is fixed independently of $N$. The corrections $V_i$ on the two length-$T_0$ halves are individually periodic, vanish near their seams and have total squared $H^2$ norm $O_{B,\mathrm{tol}}(N)$. Removing the auxiliary spring terms only increases the release. The average over the two halves of the resulting M4 objectives is at least the preceding bound minus the tolerance and $o(1)$. The subscripts $i$ now denote the **two cuts**. All real sites outside the retained height see zero correction.

To turn these tests into full fields, take a normalized rigid minimizer maximizing FZ8 and smooth nonnegative approximations $b_i^0(x)$ to its two curvature traces $m_i(x)$ in $L^2$. Use all longitudinal translates and the signed sheet-exchange reflection of this base and its approximations, with the cell tests held fixed. Write $g_*$ for the actual translated rigid gap. Replace it in each neighborhood by
$$
 (1-\chi(Y))g_*+d^2 b_i^0(x)\,[\,\chi(Y)Q(Y)+V_i(x/d,Y)\,] , \tag{M5}
$$
where $\chi=1$ on the entire support of $V_i$, $0\le\chi\le1$ and $\chi$ cuts off smoothly at a larger fixed height. The product with $V_i$ uses the origin of the corresponding half. This is nonnegative, exact at rigid zeros and conforming by opposite half-displacements. It avoids assuming any pointwise lower bound on the true rigid gap. Outside the neighborhoods retain the original fields.

For precision the substitution $g_*\mapsto d^2 b_i^0 Q$ inside the cutoff has squared Hessian cost bounded by
$$
 C_{\chi}d\big(\|b_i^0-m_i\|_2^2+o(1)\big).
$$
Indeed FZ4 controls the second normal derivative and integration from the clamped cut controls the lower normal derivatives with factors $d,d^2$. The true mixed and tangential second derivatives are $o(\sqrt d)$ in layer norm by FZ §4.1, and the first tangential derivative gains another factor $d$ by integration. Derivatives of a fixed smooth approximant in the tangential direction contribute $o(\sqrt d)$. These estimates are uniform over the translations. The correction $d^2 b_i^0 V_i$ has squared Hessian norm $O(d)$ for fixed approximants; terms differentiating $b_i^0$ vanish in the scaled energy. When taking the approximation limit one uses **averaged** energies: translation replaces $(b_i^0)^2$ by its mean, so the averaged leading bound uses only $\|b_i^0\|_2^2$. Cauchy–Schwarz on both translations and space therefore makes the substitution error negligible, including cross terms. The base gap Hessian itself has layer norm $O(\sqrt d)$. Geometric perturbations are $o(d)$ in the shifted numerator by integration by parts in $x$ and the $O(d^{5/2})$ displacement norm. The averaged geometric denominator tends to one.

In the elastic cross term use the determinant identity for compactly supported relative changes, and replace the rigid outer curvature by $m_i$ by FZ4. Integrating $V_{i,YY}$ on the exterior $Y<0$ gives $V_{i,Y}(X,0)$ with a positive sign. For the square term the integral of the cell Hessian determinant vanishes. At sites the new opening is exactly $d^2 b_i^0 V_i$ since $Q=0$ and the rigid gap is zero. After translation and reflection the multipliers in the squared and bilinear terms tend respectively to the same $\sum_i\int m_i^2/(2L)=S/(2LD)$, as $b_i^0\to m_i$. The measured squared cell values per length are bounded by §2 even for clustered sites. Thus the averaged shifted quotient divided by $d$ is bounded above by **minus $S$ times the average of the two half objectives**, up to the errors just described. The first stress is at most the ratio of the averaged numerator and denominator. Send $N\to\infty$, then the approximation error to zero, then the height tolerance to zero, and finally $B\to\infty$. Continuity gives $\liminf (I-F_N)/(Sd)\ge C(w)$, proving M1. The construction allows unequal numbers and stiffnesses on the two sides.

## 5. Explicit comparisons

A uniform continuous trial at unit outer curvature with length scale $w^{-1/3}$ gives $C(w)\ge c w^{-1/3}$: take the central profile of FZ9 scaled in length and amplitude by $w^{-1/3},w^{-2/3}$, extending the correction affinely for $Y<0$ with its cut value and negative derivative. It is admissible there and largest on the allowed side at the cut. The strict inequality for finite $w$ also follows from FC3 applied at $N(2LD/K)^{1/3}/L\to2w^{-1/3}$ and M1.

For a lower bound even at infinite weights, take the successive positive longitudinal gaps $l_j$ between **distinct projections** in a pattern. Put $f(x)=x^2(1-x)^2$ on $[0,1]$ and $g(y)=(1-y)(1-y^2)^2$ on $[-1,1]$, both extended by zero. On a gap starting at $X_j$ use
$$
 v=\tau l_j^2 t_0 f((X-X_j)/l_j)g(Y/(t_0 l_j)).
$$
These nonnegative clamped bumps add without cross terms and vanish at every site. Their individual unnormalized objectives are
$$
 l_j^2(2\tau/30-\tau^2 B_0),\qquad
 B_0=\frac{4096}{5775}t_0^3+\frac{4096}{33075}t_0+
 \frac{256}{3675t_0}.
$$
The coefficients are the three separated products of derivative-square integrals. Taking $t_0=3/8$ and optimizing $\tau$ gives $539/130784$ times $l_j^2$. Since $\sum l_j^2\ge T^2/\#\mathcal A\ge T$, this proves the lower bound in M2. The positive minimizer of $B_0$ can also be used by solving a quadratic in $t_0^2$.

For the upper comparison use one site per unit period on the cut, weight $w$. For a nonzero frequency $k=2\pi j$, the minimum integrated squared Hessian for prescribed cut value $v_j(0)$ is $4|k|^3|v_j(0)|^2$. The extension is $(1+|kY|)e^{-|kY|}v_j(0)$ by solving the two decaying biharmonic equations with common derivative (the free minimizing derivative is zero). Thus the zero-mean contribution to the sampled value has compliance
$$
 \sum_{j\ne0}\frac1{4|2\pi j|^3}=H_I .
$$
Minimizing the sum of this quadratic bound and the spring work at fixed mean cut value yields effective stiffness $(w^{-1}+H_I)^{-1}$. The mean opening in $Y\ge0$ is nonnegative. Dropping its exterior Hessian and applying FZ9 to the mean gives the upper bound in M2, also for rigid sites. Microscopic positivity of the unconstrained Fourier extension is not required for this comparison.

## 6. Strict decrease and inversion

Choose a smooth nonnegative compactly supported $\psi$ with $\psi'(0)=-1$ and let $Z_R(Y)=R\psi(Y/R)$. Its squared Hessian energy per length is $B_\psi/R$. For $0<w_1<w_2<\infty$ take patterns approaching $C(w_1)$, then multiply all weights by $\theta=w_2/w_1$. At the maximizing field for the increased weights the energy $\mathcal B/T$ is bounded uniformly in the sequence: varying the field towards zero is feasible and gives $\mathcal B/T\le-\langle v_Y(0)\rangle_T$, so $\mathcal B/T\le J$. The derivative along addition of $Z_R$ at this maximum gives
$$
 1\le \sqrt{J B_\psi/R}
 +\left(T^{-1}\sum_i\theta b_i v_i^2\right)^{1/2}
  \sqrt{w_2}\,R\|\psi\|_\infty .
$$
Choose $R$ fixed large enough that the first term is at most $1/2$. Hence the sampled work has a strictly positive lower bound independent of the pattern. Evaluating the original objective at this field improves it by at least $(1-\theta^{-1})/(4w_2 R^2\|\psi\|_\infty^2)$. Taking infima along the original sequence proves strict decrease.

Now $C(0+)=+\infty$ by the continuous trial. For $\lambda>C_\infty$ bracket the inverse root by two fixed positive budgets, apply M1 and monotonicity, and close the brackets. At $\lambda\le C_\infty$ each finite scaled budget gives a strictly excessive deficit. Strictly below $C_\infty$ the rigid limit already excludes the target. For the count limit round $2LS\lambda/\Delta$ on either side of $C_\infty$, and use the strict rigid obstruction below and a fixed sufficiently large finite scaled budget above. This proves M3. No attainment of a minimizing pattern in the definition of $C$ is needed.

## 7. Closed-limit evaluation by finite matrices

The following removes the infinite-dimensional optimization from the evaluation rule. It is an ordered limit, not an elementary expression or a certified finite-size error estimate.

1. For each finite $w>0$ enumerate periods, positions and positive weights with rational data, strictly inside the count and weight inequalities. Use rational phase fractions in $[0,1)$ and permit exact $Y=0$. This is sufficient by dilation to create slack and continuity of finite-pattern work from §2. No rational approximation to a rigid constraint is needed: take the outer limit $w\uparrow\infty$ for $C_\infty$.
2. For pattern $j$, clamp the **correction** at $Y=\pm R$ and extend by zero, with integer $R$ larger than all heights. Let $R\to\infty$ from above this minimum. The optimal releases increase to M4 by truncation. At fixed $R$ impose $v\ge-Q$ only at the first $m$ points of a nested dense list in the compact rectangle. The maxima decrease to the exact clamped release. Indeed the clamped energy controls $H^2$, the linear load bounds maximizing norms uniformly, and compactness in continuous displacement enforces the whole obstacle in the limit.
3. At fixed list take the Hilbert product $T^{-1}\int D^2u:D^2v$. Use functionals $l_0=-\langle v_Y(\cdot,0)\rangle_T$, the site evaluations and the list evaluations. Their finite Gram matrix $G$ is the convergent limit of
$$
 G_k=E_k A_k^{-1}E_k^T,\qquad
 (A_k)_{ij}=T^{-1}\int D^2\phi_i:D^2\phi_j,\qquad
 (E_k)_{ij}=l_i(\phi_j).
$$
Here take real periodic sines and cosines including the constant times $(R^2-Y^2)^2Y^p$ in an exhausting nested order. Products integrate in closed form by Fourier orthogonality and polynomial integration. Density follows by Fourier truncation and polynomial approximation of the transverse second derivatives, subtracting their two moment errors before integration to restore both clamps. Orthogonal projection of the Riesz representatives gives the asserted matrix limit. Use the limiting matrix before the list limit.
4. Choose any finite real factor $G=UU^T$ with independent columns, deleting zero eigenvalues. If $U_s,U_a$ are the site and list rows and $u_0$ the first row, set $M=I+U_s^T\operatorname{diag}(b_i/T)U_s$, $z_0=M^{-1}u_0^T$. Components orthogonal to the functional span only cost energy. The finite maximum is
$$
 u_0 z_0-\min_J\ (z_J-z_0)^T M(z_J-z_0),\qquad
 z_J=z_0-M^{-1}U_J^T(U_J M^{-1}U_J^T)^{-1}(U_J z_0+Q_J).
$$
Enumerate all independent subsets $J$ of list rows, including the empty subset with $z_J=z_0$, retaining candidates with $U_a z_J\ge-Q_a$. The vector $Q_a$ contains the obstacle values $Q(Y)$ at the tests. This finite minimum is exact by projecting onto the affine hull of the active face and extracting an independent defining subset. The zero vector is feasible.
5. Take the list limit, the height limit, then decreasing minima over the first $j$ patterns as $j\to\infty$. The result is $C(w)$. The continuous strictly decreasing scalar equation in M3 is therefore specified by finite algebra, convergent Gram matrices, ordered limits and a single inverse. The construction proves neither equality of P and R at finite ratio nor a global single-grid selection theorem.

## 8. Exact arithmetic checks

This standard-library calculation evaluates the polynomial trial and the single-frequency Hessian normalization. It does not test convergence of the nested limits or the plate comparison by simulation.

~~~python
from fractions import Fraction as F
def derivative(a):
    return [i*x for i,x in enumerate(a)][1:]
def prod(a,b):
    c=[0]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b): c[i+j]+=x*y
    return c
def integral(a,left=0):
    return sum(F(x*(1-left**(i+1)),i+1) for i,x in enumerate(a))
def norms(a,left=0):
    v=[]
    for _ in range(3):
        v.append(integral(prod(a,a),left))
        a=derivative(a)
    return v
f=[0,0,1,-2,1]
g=prod([1,-1],[1,0,-2,0,1])
u=norms(f)
v=norms(g,-1)
b3,b1,bm=u[2]*v[0],2*u[1]*v[1],u[0]*v[2]
t=F(3,8)
B=b3*t**3+b1*t+bm/t
print(b3,b1,bm,B,integral(f)**2/B)
assert integral(f)==F(1,30) and derivative(g)[0]==-1
assert F(3,4)*8==6
# For the two-sided Fourier continuation (1+t) exp(-t)
assert 2*sum(F(x,2**(j+1))*(1,1,2)[j] for j,x in enumerate([2,0,4]))==4
assert B==F(32696,121275)
assert integral(f)**2/B == F(539,130784)
assert 600*64*64//6==409600
assert 2*(40**2+2*24**2+16**2)==6016
assert 24*32**3>6016*4**3
assert 2*(14**2+2*6**2+4**2)<600
# t=s+H*t/(t+B*H) gives the quadratic in Z1.
# Verify the cleared identity by coefficients in t (ascending).
def add(*terms):
    return [sum(v[i] for v in terms if i<len(v)) for i in range(max(map(len,terms)))]
for B in (1,409600):
    for s,H in ((F(1,7),F(1,9)),(F(2,3),F(1,87))):
        assert add(prod([-s,1],[B*H,1]),[0,-H])==[-s*B*H,(B-1)*H-s,1]
# Relative inverse expansion: (1-x) sum_{j=0}^m x^j.
for m in range(13):
    assert prod([1,-1],[1]*(m+1))==[1]+[0]*m+[-1]
print("Exact checks passed.")
~~~

## Equality-limit paths and finite counts

[FINITE_COUNT_CLOSURE.md §§4–6](FINITE_COUNT_CLOSURE.md) gives exact finite physical count stress/budget limits and explicit spatial rounding errors. A diagonal argument from M1–M3 yields both feasible and rigid-infeasible paths at limiting lambda=C_Y(infinity). A prescribed exact equality schedule, universal cell optimizer, and comparison of C_P with C_R remain unresolved.

## Separated-gap lower bound

[M5](SEPARATED_CROSSOVER.md) improves the rigid lower bound of M2 to $A(k_*)=0.0243949037461562\ldots$ (with exact rational lower bound $343/14130$), and gives $C_Y(w)\ge c w^{-1/3}+A(k)[(1-e^{-ka w^{-1/3}})/(ka w^{-1/3})]^2$ for every $k>0$, both pattern classes, $a=6^{1/3}$. Take the maximum with the dense-end bounds where appropriate. It does not determine equality of the two capacity functions or their exact rigid constants.
