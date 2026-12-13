# The finite-pitch coefficient for shrinking edge contact

This continues [U24–U28](SHARP_CONTACT_SAMPLING.md) under exactly the symmetric onset hypotheses of its §7. Use fixed positive clearance, prescribed stress, the full two sheets and the two free physical edges. Critical projections, relative affine motions and the normalization of pressure are as there. Sites checking the gap may be anywhere on the closed overlap. Springs remain strictly inside. The results below are analytical derivations subject to independent review.

## 1. Statement and a scalar formula

Write $h=L/m$, $d=\sigma-\sigma_0$, $P$ for the pressure mass of **one** patch, $\kappa=A_F/\pi$, and $M$ for the critical exposure. Let $d\downarrow0$, $m\to\infty$, $W/h\to r\in(0,\infty)$. If the spring count is restricted also let $N\to\infty$. Put
$$
 Z=\kappa P^2 h^2,\qquad X=C_N(d)N^{-3}
$$
with $X=0$ for unrestricted springs. $Z$ is form work and $Z/M$ is stiffness. The sharp sum in this limit is
$$
 \boxed{K_{N,m}^{\rm check}-K=X+\frac{Z}{M}\mathcal C(r)
                +o(X+Z/M).}\tag{U29}
$$
Here is a closed-limit formula for the dimensionless number $\mathcal C$. It involves finite scalar optimization with an elementary kernel. No optimal lattice is assumed.

Take two nonempty finite lists repeated on a line with common period $T>0$. These lists describe check projections after translating the two patch centers to the **same** origin. Their combined density is $\lambda=(n_1+n_2)/T$. For each list $S$ and center $t$ put
$$
 \begin{aligned}
 k_r(x)&=\tfrac12 x^2(\log(4|x|/r)-3/2),\qquad k_r(0)=0,\\
 D_r(S,t)&=\frac{r^2}{16}+
 \inf_{\substack{\omega_j\ge0,\ \sum\omega_j=1\\
 x_j\in S,\ \sum\omega_j x_j=t}}
 \sum_{j,l}\omega_j\omega_l k_r(x_j-x_l),\\
 b&=\sup_{0\le t\le T}\{D_r(S_1,t)+D_r(S_2,t)\}.
 \end{aligned}\tag{U30}
$$
Here $D_r(S,t)$ is a function of two arguments, unrelated to the relative plate rigidity. Only finite rules are needed. Use both lists at the same phase, including their relative shift in the site coordinates. Define
$$
 \boxed{\mathcal C(r)=\inf\left\{\sum_j a_j b_j:
 a_j\ge0,\ \sum a_j=1,\ \sum a_j\lambda_j\le1\right\}.}\tag{U31}
$$
Take finite mixtures of patterns. At most two terms suffice by minimizing a linear function on the finite simplex cut by one half-space. The average here is over portions of the physical length. Replacing it by a single best uniform lattice would require another theorem. The proof below explains why a variable longitudinal spring purchase can realize the averaging even though the displacement phase is adversarial.

## 2. Local work and cancellation

In coordinates divided by $h$ about one center take the unit arcsine law $\gamma$ on $[-r/2,r/2]$. Write $G(x)=0$ there and $G(x)=r^2\mathcal J((|x|-r/2)/r)$ outside, with $\mathcal J$ from U26a. P18 and U26a give weak convergence of normalized reactions and locally uniform convergence of the gap divided by $\kappa P h^2$ to $G$, including across the endpoints. Longitudinal translations move both centers by the same amount. Use exact center offsets at each load.

For a smooth compactly supported two-sheet variation $v$ on the limiting half-plane and plane write $f$ for its signed difference on the contact line and $B_0$ for the sum of the two pure bending forms with their actual rigidities. Subtract the physical field $\kappa P h^2 v$ at scale $h$. Its gain divided by $Z$ is
$$
 2\int f\,d\gamma-\kappa B_0[v],\qquad
 f(x)\le G(x)\quad(x\in S-t).\tag{U32}
$$
Indeed bending scales by $h^{-2}$, the stress correction is relatively $O(h^2)$ on each fixed test, and the linear term is the reaction. For actual off-edge checks in a fixed collar the projected inequality is sufficient for strict tests. The change of the correction with inward distance has slope $O(Ph)$, dominated by the uniform positive inward slope of the base gap. Outside the test support the base gap is feasible. A non-strict compact test can be made strict on its support by subtracting an arbitrarily small smooth plateau in the trace and tapering it outside, where the limiting gap is positive. This convention will also be used for convergence of constraints.

The supremum of U32 is U30 whenever the closed set of allowed rule sites brackets zero strictly in centered coordinates. Here and below a finite subset of a closed set may be used for a rule. We give details since the two moment conditions and the sign of the constant matter.

For a compact signed line load $\nu$ with zero mass and first moment the squared dual norm for $\kappa B_0$ is
$$
 \frac{1}{2\pi}\int_{\mathbb R}\frac{\pi|\widehat\nu(\xi)|^2}{|\xi|^3}\,d\xi
 =\iint k_r(x-y)\,d\nu(x)d\nu(y),\qquad
 \widehat\nu(\xi)=\int e^{-i\xi x}d\nu(x).\tag{U33}
$$
The two decaying lifts of §3 of U18–U23 minimize the Fourier energy and give $A_F/\kappa=\pi$. Truncating frequencies away from zero and infinity, then cutting off the lifts at large radii, attains the dual supremum by smooth approximation in $H^2$ (extend across the free boundary before smoothing). For the integral identity regularize the positive-frequency cosine integral by $e^{-\epsilon\xi}$, subtract its constant and fix the quadratic by prescribing curvature zero at distance one. Its second derivative is $\int_0^\infty e^{-\epsilon\xi}(\cos\xi-\cos(x\xi))\,d\xi/\xi=\tfrac12\log((x^2+\epsilon^2)/(1+\epsilon^2))$. Integrating twice and passing to the limit gives $k_r$ up to a quadratic and constant, which cancel. Compact support and moment cancellation justify the limit. Missing mass or first moment gives infinite dual norm by the same truncated-frequency test.

The second derivative of $k_r*\gamma$ is the logarithmic potential plus $\log(4/r)$, zero inside and $\operatorname{arcosh}(2|x|/r)$ outside by P18 and U26a. Evenness and evaluation at zero give
$$
 k_r*\gamma=G-r^2/16 .
$$
Indeed the angular average of $\cos^2\theta\log(2|\cos\theta|)$ is $1/4$ by the first cosine moment of the logarithm. For a rule $\omega$ of mass one and mean zero the dual upper bound on U32 is therefore
$$
 \|\gamma-\omega\|_*^2+2\int G\,d\omega
 =r^2/16+\iint k_r(x-y)\,d\omega(x)d\omega(y).\tag{U34}
$$
The nonnegative slack term is essential even if the grid contains no point in contact.

For equality first impose constraints only on a compact portion containing sites on either side of zero. The value as a function of a continuous additive relaxation of $G$ there is concave, monotone and finite locally by a two-site rule and a smooth strictly feasible negative trace. It is continuous there by the bounds on a ball. A supporting functional at zero (separate the open strict hypograph) is a positive measure, written $2\omega$. Testing arbitrary variations with relaxation $f-G$ shows that the unconstrained dual supremum is at most the primal value. U33 forces both moments. This proves equality, with a minimizing measure. Approximate that measure on the compact set by finite rules preserving mass and mean on each small interval, using the two extreme support points of each piece. Continuity of the kernel gives convergence.

Exhaust an unbounded closed set by compact portions. For this step one must also justify that compact primal tests see the full value. Take nearly maximizing smooth tests for the truncated constraints with nonnegative gain. A fixed bracketing rule bounds their bending norms uniformly by completing the square, and their trace values at the two anchors are bounded above and below by the same rule with strictly positive weights. Subtract the affine interpolant at those anchors from evaluation at $x$. U33 gives for the residual a norm at most $C(1+|x|)\sqrt{1+\log(2+|x|)}$ by the three-point kernel formula (the two far kernel terms with opposite affine weights combine by the mean value theorem). Thus the traces lie below $G(x)$ outside a common radius because $G(x)$ grows as $x^2\log |x|/2$. Truncated tests are then globally feasible. This proves equality and finite-radius reduction. For periodic sets one may always take anchors at distances between $T$ and $2T$ on either side, so a common radius works over all phases. On a finite site set the energy is strictly convex on the moment plane by U33. Enumerating active subsets and solving the bordered quadratic systems gives a piecewise quadratic in $t$ with linear feasibility and multiplier tests. Include singleton rules at their sites. Thus the supremum in U30 is a finite endpoint and stationary-point calculation once the sites in range are included.

## 3. From arbitrary physical checks to periodic patterns

Here are details of the passage to long intervals. They also specify convergent lower bounds independent of any assumed cell size. In U32 take pairs of compact tests, one per edge, add their gains and require both projection constraints. Use an increasing finite library of smooth test pairs, including zero, dense in the compact smooth tests in $C^2$ on each fixed support box with a slightly larger box allowed. For instance multiply rational polynomials by plateau cutoffs on integer boxes. Include negative plateau repairs and positive bumps of increasing radius, or approximate them strictly. Let $R_j$ bound all support radii at stage $j$, increasing to infinity. The stage value at a center is the largest gain of an admissible pair. In taking lower limits only use tests with a strict margin $1/j$ on the box for that individual pair, including the full limiting patch in the box. Always allow zero with gain zero. The radius for a given test stays fixed. Gains may be clipped above at a fixed $B>0$.

We record the localization argument precisely.

* For each $B,\epsilon>0$ and sufficiently large $j$, a stage value $s<B$ implies the existence of two finite bracketing rules with total U34 cost at most $s+\epsilon$, using only sites within $R_j$ of that center. Otherwise pass to a countersequence with $s$ converging and both translated closed sets converging locally by compactness (take the one-point compactification and include infinity). All strictly feasible compact test pairs on the limit pass eventually. Thus the sum of full primal values is at most $\lim s$. The limit must have sites strictly on both sides on each edge. To ensure this last fact we use the bound $s<B$ **throughout the block of centers**, and apply the assertion only at distance at least $R_j$ from its ends. Indeed an empty interval of sufficiently large fixed radius about any center admits a compact positive bump there covering the whole patch, of height proportional to radius squared and energy proportional to height squared divided by radius squared. It beats $B$ for a large enough radius. Hence there are uniformly nearby bracketing sites, including in the limit. By §2 choose near-minimizing finite rules there. Mix in an arbitrarily small positive portion of a strict bracketing pair. Approximate these sites by actual sites and adjust the two anchor weights to restore both moments. This contradicts failure. In this argument $s$ can always be taken as the **supremum** of stage values on the block. If that supremum tends to $B$, the same argument uses the unclipped strictly feasible tests, since each actual supremum was below $B$.
* Conversely, for fixed periodic lists finite bracketing rules with arbitrarily small excess over $b$ can be chosen with uniformly bounded support over all phases. Use §2, add positive anchors as above, move the center slightly by adjusting their weights, and take a finite cover. This also gives upper semicontinuity under small changes of coordinates, period and $r$.
* A free seam of length $O(R_j)$ in a period can be filled at cost at most $\epsilon$ in U30 with $O_\epsilon(R_j+1)$ extra sites. On both lines use a fine grid covering the seam enlarged by $r+2$ on both sides. Distribute each arcsine mass to its two neighboring nodes with barycentric weights. The moments are exact, and uniform continuity of $k_r$ on a compact interval makes U34 tend uniformly to zero. These seam points can only improve the costs elsewhere.

In particular periodizing any block of length $T_j\gg R_j$ with supremum $s<B$ and filling its two end strips gives a periodic pattern of cost at most $s+\epsilon$ and density at most the original block density plus $O_\epsilon((R_j+1)/T_j)$. Blocks with clipped supremum $B$ may instead be replaced by a fixed pattern of density $1/2$ and finite cost $b_0<B$, choosing $B$ above that cost. Their fraction is at most the average clipped supremum divided by $B$.

For clarity let $F_r(l)$ denote U31 with density bound $l>0$. It is nonincreasing, convex by mixing and finite for every positive $l$ by the two uniform lists. Thus it is continuous at one. It is strictly positive there. For example a list pair of density at most two has on at least one line a gap of length at least one. Center a small positive smooth bump in that gap with support meeting the interior of the centered arcsine interval. Optimizing its amplitude gives a fixed positive gain. At least half the mixture by length has density at most two.

### Physical lower bound

It suffices by U24 to consider $X=O(Z/M)$ and excess $O(Z/M)$. If $X/(Z/M)\to\infty$ U24 already gives U29. Apply the spring-band tests from §7.2 of U24, with fixed bands and bounded fixed optimization parameters. Write $A(\theta)$ for the actual competing form on the translated trial with these corrections but before the edge tests. It is nonnegative since the spring perturbations preserve the continuous cone. The averaged gain from springs after optimizing and shrinking bands is at least $(1-o(1))MX$ as in U27 and the argument following it. In particular for fixed tests $\int A\,d\theta/L=O(Z)$, and
$$
 \sup_{|\theta-\theta'|\le T h}|A(\theta)-A(\theta')|=o(Z)
 \quad\text{for each fixed }T.\tag{U35}
$$
Here is why a pointwise assertion follows. Before spring corrections the only varying term is the work difference on the permitted strip. Its phase derivatives through order seven are uniformly $O(d)$ by the separated edge transfers and absorption at the rows in §7.2 of U24. At arbitrary permitted heights use the same bounded strip transfer from the exponentially small row harmonics and the fixed edge separation. The spring corrections change the form by $O(d^2N^{-3})$ with first phase derivative of the same order. For the linear term use stationarity in the spring bands and the bounded U7 interpolant. For the quadratic use its $O(N^3)$ squared Hessian bound and the uniformly smooth longitudinal dependence of the base field there in local $H^2$. For the uncorrected nonnegative form the mean is $O(Z)$. Truncate its phase Fourier series at $h^{-2/5}$ in fixed units. Seven derivatives give a tail $O(d h^{12/5})=o(Z)$ since $d\asymp1/|\log h|$. Each retained coefficient is bounded by the mean, so the variation is $O(T h^{1/5}Z)$. This proves U35.

Project checks in the two disjoint edge collars onto the longitudinal circle, shift by the respective exact patch offsets and divide distances by $h$. The resulting circle has length $m$ and combined density at most one. Partition into blocks of fixed length $T_j$ and discard the last fraction of a block. For fixed $j,B,T_j$, U32 and its strict margins bound $A/Z$ below by each clipped stage value up to $o(1)$ uniformly, since the physical edge tests are disjoint from the spring bands and from one another. By U35 each block average therefore dominates the **supremum** on that block up to $o(1)$. Boundary sites can be assigned once by a half-open convention, evaluating only tests supported inside the block. Equivalently use all sites on the original circle for evaluating the stage and retain only the core rules in periodization.

Let $a$ be a subsequential limit of the normalized mean of $A$. The periodization above gives mixtures with cost at most $a+\epsilon+o(1)$ and density at most $1+O_\epsilon((R_j+1)/T_j)+a/(2B)+o(1)$. First take the physical limit at fixed stage, then enlarge the blocks and the library, let $B$ increase and $\epsilon$ decrease. Continuity of $F_r$ yields $a\ge\mathcal C(r)$. Optimizing the separate spring tests proves the lower bound of U29.

### A convergent interpretation of U31

One may enumerate rational periods, rational sites and rational two-pattern mixtures of density strictly below one. Their running minima converge from above by the anchor argument and continuity of $F_r$ from the left. For finite truncations use rules on finitely many copies containing anchors and enlarge the truncation. Each restricted calculation is an upper bound.

For lower bounds at fixed $B>b_0$ take blocks of length $T_j$ with $R_j/T_j\to0$. Minimize the average clipped stage supremum over mixtures of arbitrary blocks with average combined density at most one. Use tests only in the core at distance $R_j$ from the ends, periodizing later with end strips of width $2R_j$. This is a lower bound by cutting periodic lists at uniformly random origins, which preserves expected count and only reduces the supremum. Counts can be capped for a finite relaxation by assigning zero cost and the cutoff count to all larger counts. The fraction thus excused is bounded by $T_j$ divided by the cutoff, taken to infinity relative to $T_j$. The same periodization proof, replacing excused blocks by the fixed pattern, proves convergence as $j$ and then $B$ increase. Finite stage tests can use polynomial pieces with smoothness $C^2$ and compact support by spline approximation. To obtain finite algebraic lower relaxations replace $G$ on each test box by a uniform polynomial minorant with error below $1/j$, require the strict margin, and round gains down with error below $1/j$. Uniform polynomial bounds follow for instance from Bernstein approximation with the explicit derivative bound of U26a. The arcsine integrals of piecewise polynomials use elementary primitives. The feasibility tests over block coordinates and all core centers are then quantified polynomial inequalities. Only finitely many rounded costs occur. This specifies ordered converging bounds, with no asserted practical complexity.

## 4. Attaining a mixture with admissible springs

A mixture requires redistributing a small part of the bought stiffness along the period. The following nonvanishing fact is useful for the two identical staggered sheets. Let $a_n(d)$ be the longitudinal Fourier coefficient of the squared critical gap on the row $y=e$, with origin at the near patch center. For every sufficiently large **fixed** integer $n$,
$$
 \lim_{d\downarrow0} a_n(d)/d\ne0 .\tag{U36}
$$
To verify this, let $b_n$ be the limit of the gap coefficient divided by $d$ for $n\ge2$. The pressure divided by $d$ tends to two point loads of strength $m_1$ at opposite phases. The limiting spring sources at these harmonics vanish since the base gap has only modes $0,\pm1$. Thus $b_n$ is $m_1/L$ times the sum of the near transfer and $(-1)^n$ times the far transfer at $\sigma_0$. With $q=2\pi/L$,
$$
 b_n=C e^{-nqe}n^{-2}\left(1+C_1/n+O(n^{-2})\right),\qquad C>0 .
$$
For detail put $k=nq$, $p=\sqrt{\sigma_0 t_{\rm sheet}/D_s}>0$ where $t_{\rm sheet}$ is thickness, $a_\pm=\sqrt{k^2\pm pk}$. The continuing sheet contributes
$$
 \frac{e^{-a_- e}/a_- - e^{-a_+ e}/a_+}{2D_s(a_+^2-a_-^2)}.
$$
On the terminating sheet the transfer divided by its edge value is
$$
 \frac{((1-\nu)k^2+pk)e^{-a_-e}-((1-\nu)k^2-pk)e^{-a_+e}}{2pk}
$$
by the zero moment condition. The edge value is $2k^{-3}/[D_s(1-\nu)(3+\nu)]+O(k^{-5})$. Expanding the roots gives positive leading terms proportional to $\sinh(pe/2)$ in both transfers and a regular expansion in $1/k$ after the leading factor. Reflections have strictly longer paths and the far edge is at distance $o-e>e$, so polynomial prefactors in the reflected terms do not affect either coefficient. These estimates also follow by imposing the two end conditions on the decaying bases, whose scaled end matrices have bounded inverses in the divided-difference basis at coalescence.

The base row gap is $\Delta_0-\Delta_e\cos(qx)$. By the uniform separated harmonic bounds the limit in U36 is $2\Delta_0 b_n-\Delta_e(b_{n-1}+b_{n+1})$ for $n\ge3$. After division by $2b_n$ this is
$$
 \Delta_0-\Delta_e\cosh(qe)-2\Delta_e\sinh(qe)/n+O(n^{-2}).
$$
Even if the constant cancels the next coefficient is strictly negative. This proves U36 without a sign assumption on the first few harmonics.

Choose a finite mixture approaching U31 with a little density to spare, possible by continuity at one. Divide the physical phase circle into portions of the specified fractions and repeat the division $k_0$ times, with $k_0$ above the threshold in U36. In the scaled center coordinates lay the corresponding periodic lists in each portion, using exact offset translations back to the two edges. Fill fixed-width scaled seams by finer grids as in §3, covering the finite radii of the selected rules. The additional count is bounded independently of $m$ and fits in the spare density. Every center now has two rules of total cost at most its portion price plus $\epsilon$, with seam costs made smaller than either price.

Majorize the resulting piecewise constant price on the physical circle by a real trigonometric polynomial $H(\theta)$ of period $L/k_0$ whose mean exceeds the mixture price by at most $O(\epsilon)$. Enlarge the higher portions slightly with continuous ramps, then approximate uniformly and add a small constant. The degree is fixed before the load limit. On the first row add a signed density $w(x)dx/L$ of mean zero such that
$$
 \frac1L\int w(x)g(x-\theta,e)^2\,dx=Z(H(\theta)-\langle H\rangle).
$$
This is finite Fourier division by U36, with conjugation according to the shift convention. Hence $\|w\|_\infty=O_H(Z/d)=o(d)$ and the total density remains positive. Its residual squared inverse cost is $O_H(Z^2/d^3)=o(Z)$ by the low-block gap, since $h$ is exponentially small in $1/d$. Its quadratic perturbation is relatively $o(1)$. For restricted springs apply this modulation on the same row grid as U27. The fixed polynomial has exact discrete mean and the exponentially decreasing Fourier tail of the row gap gives direct alias error $o(Z)$. A bounded total variation estimate gives the same residual bound. No extra springs are needed.

For each phase multiply the chosen rules by $P$, move to physical coordinates and use them in the linear inequality as in U22. We give the normalization of the limit explicitly. In local coordinates the difference $\eta$ between the normalized physical pressure and the rule has zero mass. Choose the origin at the pressure centroid or adjust the rule weights at the two positive anchors by $o(1)$ to match the actual first moment. The latter is possible uniformly by P18 and the finite-cover construction. Then $|\widehat\eta(s)|\le C\min(s^2,1)$. For physical frequencies $\xi_n=2\pi n/L$ the high inverse diagonal contributes
$$
 \frac{P^2 A_F}{L}\sum_{n\ne0}|\xi_n|^{-3}|\widehat\eta(h\xi_n)|^2.
$$
Dividing by $Z$ gives the Riemann integral U33 by the mesh $2\pi h/L$. The tails are bounded by the integrable envelopes $C|s|$ at zero and $C|s|^{-3}$ at infinity. Compact support in scaled coordinates gives uniform equicontinuity on intermediate intervals. The true bounded harmonics cost $O(P^2h^4/d)=o(Z)$ and the off-diagonal and spring cross terms are negligible by the separated inverse argument in §7.3 of U24. Twice the check slack divided by $Z$ tends uniformly to twice the $G$ integral by U26a. Thus U34 bounds the squared residual plus twice the slack by $Z(H(\theta)+O(\epsilon))+o(Z)$ in addition to $MX+o(MX)$ for the springs.

Finally increase the budget proportionally by $X+(Z/M)(\langle H\rangle+C\epsilon)$ plus $\epsilon X$, with $C$ large enough for the approximations. The modulation supplies the missing phase-dependent work exactly to leading order. The increase has negligible squared residual by §7.4 of U24. Completing the square on the carrier complement proves feasibility uniformly in phase. Taking near-optimal mixtures and sending $\epsilon$ to zero proves U29.

## 5. Further consequences and scope

For the symmetric uniform lists of pitch two staggered by one, use the two nearest bracketing nodes on each line. With $u$ the distance to the left node on a given line, U34 becomes
$$
 r^2/16+u(2-u)(\log(8/r)-3/2).
$$
The sum of the two products is $1+2v-2v^2$ for $0\le v\le1$. Hence with $c=\log(8/r)-3/2$,
$$
 0<\mathcal C(r)\le r^2/8+\max(c,3c/2).
$$

### 5.1. An elementary optimum for sparse finite ratios

In fact for $c\ge2$ the staggered lists above are optimal among **all** patterns and mixtures:
$$
 \boxed{\mathcal C(r)=\frac{r^2}{8}+\frac32\left(\log\frac8r-\frac32\right),
 \qquad 0<r\le8e^{-7/2}.}\tag{U37}
$$
The staggering refers to projected centers after shifting the two edges by their actual contact offsets.

First consider a gap of length $l=a+b$ in one list with the center at zero between $-a$ and $b$. If $c_l=\log(4l/r)-3/2\ge1/\mathrm e$, the exact single-list cost is $r^2/16+c_l ab$. For a centered random site $U$ drawn from any rule, put $z(U)$ equal to its outward distance from its nearer gap endpoint on its own side. Then
$$
 \mathbb E U^2-ab=\mathbb E[(U+a)(U-b)]\ge l\mathbb E z .
$$
In the independent-pair formula for the energy the $c_l$ part is $c_l\mathbb E U^2$. Only same-side pairs at distance $s<l$ give negative logarithmic remainder. Since $s^2\log(l/s)\le ls/\mathrm e$ and $s\le z(U)+z(U')$ on that side, this loss is at most $l\mathbb E z/\mathrm e$. The bracketing rule attains equality in the claimed minimum.

Partition the period by the union of both lists. For a union interval of length $y$ write $2x$ for the length of its enclosing gap on the edge under consideration. Thus $0<y\le2x$. Average over the **midpoints** of union intervals with weights $y/T$. This is bounded above by the worst common phase. If $x\ge1/2$, then $c_l=c+\log x\ge2-\log 2>1/\mathrm e$. The midpoint value of the parabola $ab$ exceeds its average over that subinterval by $y^2/12$. Hence on each such whole edge gap the midpoint contributions sum, with length weights, exactly as if each subinterval had cost
$$
 \frac{r^2}{16}+\frac{(8x^2+y^2)(c+\log x)}{12}.
$$
For shorter edge gaps use the lower bound zero. Both prescriptions dominate
$$
 \frac{r^2}{16}+\frac{9c+(16c+9)(1-1/x)+2c(1-1/y)}{12}.\tag{U38}
$$
For $x<1/2$ this is negative since $y<1$ and $r\le8e^{-7/2}$. Otherwise use $\log x\ge1-1/x$. Subtract the tangent on the right after multiplication by twelve. The $c$ terms leave $c[8D(x)+D(y)]$, where $D(z)=z^2-3+2/z=(z-1)^2(1+2/z)$. The remaining lower bound is $(8x^2+y^2-9)(1-1/x)$. Its $8(x^2-1)$ part is nonnegative and the other part is at least $-2[(x-1)^2+(y-1)^2]$ because $(y+1)/x\le4$. This proves U38.

Summed over the two edges the length average of $1/x$ is $2\lambda$, and that of $1/y$ is twice the union density, at most $2\lambda$. Thus after mixing with mean density at most one the two tangent corrections have nonnegative sum. This gives U37. Equality requires $x=y=1$ almost everywhere in each positive-weight attaining periodic pattern, hence pitch two per list and alternating sites in the aligned coordinates. This conclusion concerns exact periodic minimizers of the cell formula.

### 5.2. Crossing to a vanishing pitch ratio at the exponential threshold

Suppose $r_d=W/h\to0$, $J=\log(h/W)\to\infty$ and $J=o(\log m)$. In this joint limit
$$
 \boxed{ K_{N,m}^{\rm check}-K=X+\frac{3ZJ}{2M}+o(X+ZJ/M). }\tag{U39}
$$
Taking a small fixed ratio in U37 alone would not justify this exchange. We supply the uniform argument.

On every bounded scaled interval the gap divided by $\kappa P h^2 J$ converges uniformly to $x^2/2$ by U26a and the normalized pressure tends to unit mass at zero. The cubic error is negligible since $h/(PJ)\to0$. For the upper bound use staggered pitch two (round both counts down to $\lfloor m/2\rfloor$, and rescale the period accordingly). Assign the normalized pressure barycentrically to the grid. Bounded scaled support and the two moments give squared residual $O(Z)+O(P^2 h^4/d)=o(ZJ)$ by §4. Twice the slack in units $ZJ$ tends uniformly to the sum of the two bracketing products, since the piecewise linear interpolant of $x^2$ on these grids has uniformly bounded slope near zero. The maximum is $3/2$. The spring proof of U27 applies unchanged.

For the converse take $X=O(ZJ/M)$ by U24. U35 holds with $ZJ$ replacing $Z$ since $d\asymp1/|\log h|$. In scaled coordinates cap the distance to the nearest projected check on each side at a fixed $R$. Call the two distances $a,b$ on one line. A site exactly at the center may be counted on both sides. The affine function
$$
 f(x)=\tfrac12[ab+(b-a)x]-\epsilon
$$
lies strictly below $x^2/2$ on the projected sites, since $(x+a)(x-b)\ge0$ there. Realize this trace by subtracting a field of amplitude $\kappa P h^2 J$ on the terminating sheet alone. Keep the profile affine in scaled coordinates out to a fixed radius $R_0\gg R+1$, then multiply by a radial cutoff decreasing smoothly from one to zero as a function of $\log(|X|/R_0)/\log(h^{-1/2}/R_0)$ in fixed length units, where $X$ is the scaled planar coordinate. The squared Hessian integral in scaled coordinates is $O_R(1/\log(1/h))$ by integrating $C_R/(|X|\log(1/h))^2$ over the annulus. Thus its relative quadratic cost in units $ZJ$ is $O_R(J/\log(1/h))=o(1)$. Its physical slope is $O_R(PhJ)=o(1)$. Outside the fixed scaled interval the lower bound U26 dominates the affine growth for sufficiently large $R_0$, and inward slope controls projected checks. The gain is at least $ab-2\epsilon-o(1)$ in those units, uniformly for capped distances. The two collars and spring bands remain disjoint.

To remove the cap partition the scaled circle into long blocks and fill each line with extra artificial sites of spacing at most $R$, including both block ends. This only decreases the products compared with capped distances. On each block the maximum of the sum of the uncapped products for the augmented sets is at least their length-weighted midpoint average. With combined count per unit length $\lambda$ counting intervals on both lines, Jensen's inequality gives
$$
 \frac{1}{6T}\sum_{\rm both\ lines} l^3+
 \frac{1}{6T}\sum_{\rm union} y^3
 \ \ge\ \frac{4}{3\lambda^2}+\frac{1}{6\lambda^2}.
$$
Indeed the two total lengths are $2T$ and $T$, and the union has at most as many intervals as the two lists together. Apply U35 on each fixed block to use this maximum, then Jensen across blocks. Their mean density is at most $1+2/R+O(1/T)$, up to a vanishing end fraction. Let the physical limit precede $T\to\infty$, $R\to\infty$ and $\epsilon\downarrow0$. This proves U39, including the spring term by the same independent band argument.

## 6. Scope of U29–U39

U29–U31 determine the coefficient for every strictly positive finite limiting ratio by converging bounds. U37 is elementary on a nonempty interval and U39 handles one further simultaneous limit. For $J$ comparable to $\log m$ or larger the affine cutoff in §5.2 no longer has negligible cost. Sections 7–10 below account for the cost of those slopes, extend the elementary interval and join the three asymptotic regimes. For fixed targets see [U49–U50](ALL_TARGET_DISCRETENESS.md).

## 7. The sharp coefficient on the entire unresolved sparse side

Retain the hypotheses of §1 and the normalization $G[u_0]=L$ of [Five steps](FIVE_STEPS.md). Put $J=\log(h/W)$ and suppose **only** $W/h\to0$, $m\to\infty$, $d\downarrow0$ (also $N\to\infty$ when restricted). Define
$$
 \rho=\frac{\log m}{J},\qquad
 \gamma=\frac{\Sigma_0^2}{\Sigma_\epsilon^2-\mathfrak b}>1,\qquad
 \delta=\gamma(1+\rho),\qquad
 H=\rho+2\delta,\qquad
 B_s=\frac32-\frac{1}{2H}.
$$
Here $\Sigma_0,\Sigma_\epsilon$ are the sums of the two free shape values at an overlap endpoint and at the near row. The strict odd screen and convex shape give the inequality for $\gamma$. Then
$$
 \boxed{K_{N,m}^{\rm check}-K
 = X+\frac{ZJ}{M} B_s+o(X+ZJ/M).}\tag{U43}
$$
In particular the $3/2$ coefficient in U39 is recovered for $\rho\to\infty$. At $d\log m\to t<A$ the limiting value is
$$
 B_s\to\frac32-\frac{A-t}{2(t+2\gamma A)} .
$$
There is a finite correction even at $t=0$. The same aligned staggering as U37 attains the result. The optimizing pressure replacement in the proof generally **does not** preserve the first moment of either patch separately.

It suffices by U39 and subsequences to take $\rho$ bounded. Thus $dJ\asymp1$, $F=\kappa PJ\asymp1$ and $ZJ=PFh^2\asymp d h^2$. Use U26a about the patch centers to obtain $g_\theta/(F h^2)\to x^2/2$ locally uniformly at offset $hx$ along either edge. For $|x|\ge R$ and $h|x|$ small, U26 bounds the same ratio below by $c x^2$ for any sufficiently large fixed $R$. Reflection in the longitudinal phase origin preserves the fixed-carrier minimization, which is strictly convex off that carrier. Hence the contacts are centered at the cosine extrema by uniqueness, confinement and the one-patch hypothesis. The second center is a half-period away. Use aligned offsets in everything below.

### 7.1. Two slope compliances

Allow two probability rules of bounded scaled support and means $b_i$ relative to those centers. Write $\eta_i$ for the centered physical pressure minus its rule, in **probability** units. The errors on the two sheets are applied to the gap. The squared inverse work on the carrier complement $E$ of [U18](SHARP_CONTACT_SAMPLING.md), divided by $ZJ$, is
$$
 \rho(b_1^2+b_2^2)+\delta(b_1-b_2)^2+o(1).\tag{U44}
$$
For the high modes the inverse symbol is $A_F|\xi_n|^{-3}(1+o(1))$ with the separated off-diagonal negligible as in §4. Up to $|n|\le m$ the Fourier difference is $i h\xi_n b_i+O(h^2\xi_n^2)$ in centered coordinates. The two signs and $1/L$ yield $(A_F/\pi)P^2h^2 b_i^2\log m$, with $O(P^2h^2)$ Taylor and tail errors. A relative symbol error tending to zero costs $o(P^2 h^2\log m)$ by splitting at a fixed cutoff. These statements are uniform on bounded support. The pressure mean is zero by symmetry.

The only low coordinate with a first-order pairing and inverse of order $1/d$ is the odd free sine with gap $\Sigma(y)\sin(q(x-\theta))$ and geometric work $L$. The two slopes are $q\Sigma_0$ and $-q\Sigma_0$. Its installed work is
$$
 Ld\,c_o+o(d),\qquad c_o=\Sigma_\epsilon^2/\mathfrak b-1>0.
$$
Here $x$ inside the sine is the physical axial coordinate. The uniform rows decouple sine and cosine and the longitudinal mean. Eliminating the uniformly gapped complement at this harmonic costs $O(d^2)$ in the work and $O(dPh)$ in the linear pairing. The cosine pairings are $O(Ph^2)$ and the mean vanishes. Thus the odd sine contributes $P^2h^2 q^2\Sigma_0^2(b_1-b_2)^2/(Ld c_o)$ at leading order. Indeed
$$
 \frac{q^2\Sigma_0^2}{\kappa Ld c_o J}
 =\gamma(1+\rho)+o(1)
$$
by $a_0=q^2\Delta_0$, $m_1=L\Delta_0/\mathfrak b$ and $d(J+\log m)\to A=a_0/(\kappa m_1)$. This proves U44 including the normalization of the low-mode correction. Omitting that sine or discarding its sign at the second edge changes the optimum.

### 7.2. Upper bound

Use staggered grids of scaled pitch two and offset one, rounding the counts as in U39. For a common center $t\in[0,1]$ between successive union sites, the bracketing pairs are $[0,2]$ and $[-1,1]$. Assign probabilities so their relative means are $b_1=-v$, $b_2=v$, where $w=1/(2H)$ and $v=\min(t,1-t,w)$. The clipping keeps both means in the indicated pairs and $0<w<1/4$. Reflect or exchange the labels on the next interval. Rounding changes the scaled lengths and chosen means by a factor $1+o(1)$.

Twice the slack divided by $ZJ$ is the sum of the centered second moments up to $o(1)$. On the two bracketing pairs it is
$$
 1+2t-2t^2-2v+o(1).
$$
U44 adds $2Hv^2+o(1)$. On $0\le t\le w$ the total leading expression is $1+2(H-1)t^2$, increasing up to $w$. On $w\le t\le1-w$ it is $B_s-2(t-1/2)^2$. The remaining part follows by reflection, giving supremum $B_s+o(1)$. The check residual has norm $O(\sqrt{ZJ})$. Its low sector pairs negligibly with the U27 spring residual by the low-mode estimate there, and the high-sector cross work is $o(MX+ZJ)$ by the separated inverse argument of U24. Proportional strengthening and completion of the square as in U24 §7.4 prove the upper bound. No longitudinal modulation is required.

### 7.3. Phase control for arbitrary purchased measures

By U24 it remains to treat $MX=O(ZJ)$ and feasible designs of excess $O(dh^2)$. Let $u_\theta$ be the translated actual continuous critical field at fixed carrier amplitude. Write $Q_\mu$ for the competing form, and $v_\theta$ for the unit odd sine just used. The mass concentration in U24 §7.2 gives equal limiting transverse masses for $\mu/d$ at the two rows. We shall use, uniformly in phase,
$$
 \begin{aligned}
 Q_\mu[v_\theta]&=Ld c_o+o(d),\\
 Q_\mu(u_\theta,l)&=P(l_1+l_2)+o(d)\quad\text{for bounded relative affine gaps }l,\\
 C(\theta)&=Q_\mu(u_\theta,v_\theta),\qquad
 \sup_\theta |C'(\theta)|=o(d).
 \end{aligned}\tag{U45}
$$
Here $l_i$ are the gap values at the physical cuts $0,o$.

For details, $A_0(\theta)=Q_\mu[u_\theta]\ge0$ has mean $O(dh^2)$ by exposure. It is a phase-independent constant plus the spring term. Its phase derivatives up to order seven are $O(d)$ by U35. Hence $A_0/d\to0$ uniformly. On any weak limiting measure of $\mu/d$ denote the two row measures by $\lambda_1,\lambda_2$. With the near base gap $\Delta_0-\Delta_\epsilon\cos$ and the far one $\Delta_0+\Delta_\epsilon\cos$, the first Fourier coefficient of $\lambda_2-\lambda_1$ and the second of $\lambda_1+\lambda_2$ vanish by this constant-work identity. The latter proves the sine-square assertion. To check the other moments, use the signed odd cosine variation with gap
$$
 (2y/o-1)\Sigma_0+\Sigma(y)\cos(q(x-\theta)).
$$
At the free limit it preserves both endpoint zeros and full nonnegativity for all sufficiently small signed amplitudes as in U24. Its free cross work is zero. The limiting purchased cross work divided by $d$ must be zero, since the limiting free trial is tight and the signed trials are feasible at every phase. In this statement one tests the **free** perturbed trials directly, whose whole free quadratic work is $-Ld(1+t^2)$. The coefficient of the first harmonic in the cross term is $(\Delta_0\Sigma_\epsilon+\rho_e\Delta_\epsilon\Sigma_0)(\lambda_1+\lambda_2)^{\wedge}_1$, with $\rho_e=1-2e/o$, and the second is proportional to $(\lambda_2-\lambda_1)^{\wedge}_2$. Both prefactors are nonzero. Consequently both first and second moments vanish separately on each row. Affine pairing now follows from $P\sim Ld\Delta_0/\mathfrak b$. Odd sine pairing divided by $d$ tends to zero with its derivative by the same moments, free orthogonality and the smooth separated row convergence in U35. This proves U45 without assuming a uniform longitudinal purchase.

In fact $A_0$ varies by $o(dh^2)$ across any fixed number of pitches. Truncate the phase series at $h^{-2/5}$ in fixed units as in U35. The tail is $O(dh^{12/5})$ and variation of retained terms is $O(dh^2 h^{1/5})$ on such a block. The same holds for $A$ after the independent spring-band tests, whose first phase derivative is $O(d^2N^{-3})$ for the change. Its mean is at most $M(K_{\rm trial}-K)-(1-o(1))MX$ in the limiting optimization of those tests. During localization keep their coefficients fixed as in U35. Their gap amplitude is $O(dN^{-3})$ and their supports avoid both edge collars. Their cross work with the odd sine of amplitude $O(h)$ is $O(h d^2N^{-3})$ by the free eigenrelation and bounded spring mass. The affine cross work is smaller.

### 7.4. Sharp primal slopes and a midpoint inequality

Take a fixed long block in aligned scaled coordinates. Subdivide both projected lists further by artificial nodes, including both ends, to keep gaps bounded by a fixed $R$. For a uniform auxiliary coordinate $z$ in this block let $m_i(z)$ be the midpoint of its enclosing gap of length $l_i(z)$ on line $i$. Evaluate the actual trial at center $t=(m_1+m_2)/2$ and put $s_i=m_i-t$, so $s_2=-s_1$. At every projected check in that gap system, in coordinates $x$ relative to $t$,
$$
 c_i+s_i x\le x^2/2-\epsilon,\qquad
 2c_i=l_i^2/4-s_i^2-2\epsilon.
$$
Indeed $|x-s_i|\ge l_i/2$. For use at block ends keep projected checks from the neighboring blocks too. An outside point is no closer to the midpoint than the artificial end. We subtract this affine trace at physical amplitude $Fh^2$. The intercept is a single relative affine gap across the two sheets interpolating $Fh^2 c_i$ at the two ends. Its quadratic cost is $O(dh^4)$ by its zero free energy, and U45 gives the correct intercept work even if $d\ll h^2$.

Realize the slope vector $s=(s_1,-s_1)$ by two parts. Use local slopes $s^{\rm loc}=(\rho/H)s$ and odd slopes $s^{\rm odd}=(2\delta/H)s$. For the first, at each edge use the trace $F h\,s_i^{\rm loc} p_m(x_{\rm phys})$ with physical distance to that center and
$$
 p_m(x)=\frac1{q H_m}\sum_{n=1}^m\frac{\sin(n q x)}{n^2},
 \qquad H_m=\sum_{n=1}^m1/n .
$$
Use the two exact collar lifts of U18 §3. Then $p_m(hx)/h\to x$ uniformly on bounded sets by the sine Taylor bound and $H_m\sim\log m$. The trace Lipschitz bound is one, its normal lift derivatives are uniformly bounded by absolute summation, and its squared work is at most $1/(\kappa H_m)+O(H_m^{-2})$ by the two Fourier signs in that lift. For the second use $F h\,s_1^{\rm odd}v_\theta/(q\Sigma_0)$. Its edge values vanish at the centers and its slopes have the required signs. These tests pass every actual check for small $h$: use the strict margin on bounded scaled intervals, quadratic growth outside, and the inward derivative bound for projected checks in the fixed collars. The perturbation has physical gradient $O_R(h)$ there. Elsewhere use the positive base margin. At the affine intercept the normal variation is $O_R(h^2)$.

The local linear pressure work is zero by oddness and the collar supports, via stationarity with the actual continuous reaction. The free cross work of the local lift with the odd sine is $O_R(dh^2/H_m)$ by its free eigenrelation. All remaining quadratic cross terms are negligible because the local lifts avoid purchases and the affine gap has zero free cross term. By U45 the total slope cost divided by $ZJ$ is bounded above by
$$
 \frac{|s^{\rm loc}|^2}{\rho}+
 \frac{|s^{\rm odd}|^2}{2\delta}+o(1)
 =\frac{|s|^2}{H}+o(1).
$$
The first expression uses the actual positive $\rho$, so its first term tends to zero if $\rho\to0$. The possible **linear** odd work of uncontrolled sign is a constant times $h\,s_1 C(\theta)$ with bounded multiplier independent of $z$. Its block average is $o(dh^2)$ because each midpoint error $m_i-z$ integrates to zero on every whole gap and $C$ varies by $o(dh)$ on the block by U45. This cancellation is why one averages the paired midpoint tests before estimating that term.

Consequently the block mean of $A/(ZJ)$ is bounded below, up to $4\epsilon+o(1)$, by the uniform $z$ average of
$$
 (l_1^2+l_2^2)/4-\frac{\alpha}{2}(m_1-m_2)^2,\qquad
 \alpha=1+1/H<3/2 .
$$
Use the phase flatness of §7.3 to replace the value at the selected $t$ by that block mean. With block length $T$ and union gap lengths $y$, the mean of $(m_i-z)^2$ is $\sum_{\text{gaps on line }i}l^3/(12T)$ on each line. The mean of $((m_1+m_2)/2-z)^2$ is at least $\sum y^3/(12T)$ by centering separately on every union gap. The parallelogram identity thus gives a lower bound
$$
 \frac{3-\alpha}{12T}\sum_{\rm both}l^3+
 \frac{\alpha}{6T}\sum_{\rm union}y^3
 \ \ge\ \frac{2-\alpha/2}{\lambda^2}
 =\frac{B_s}{\lambda^2}, \tag{U46}
$$
where $\lambda$ is the combined interval count divided by $T$. The last step uses total lengths $2T,T$ and Jensen. Average over blocks (choose equal lengths tending to any fixed large $T$), use convexity in $\lambda$, and bound the mean density by $1+2/R+O(1/T)$. First take the physical limit at fixed $R,T,\epsilon$, then let both lengths increase and $\epsilon$ decrease. Together with the independent spring gains this proves U43. In particular a bound on the cost of a compact affine cutoff alone would miss a finite part of the sparse coefficient.


## 8. A larger elementary interval

The elementary formula in U37 extends to the following interval.
$$
 \boxed{\mathcal C(r)=r^2/8+\tfrac32(\log(8/r)-3/2),
 \qquad 0<r\le8\exp(-13/6).}\tag{U47}
$$
The equality pattern among attaining periodic mixtures is unchanged. Write $c=\log(8/r)-3/2\ge2/3$.

Here is a sharper bracketing lemma. On a gap of length $l$, the two ends minimize the single-line energy for every center inside if $c_l\ge W_0(1/\mathrm e)$, where $W_0$ is the positive real Lambert function. Translate and scale the endpoints to $0,1$ with right weight $u$. After division by $l^2/2$, subtract from the potential at $-w$, $w>0$, the affine extension of its two endpoint values. The difference is
$$
 c_l w(1+w)+(1-u)w^2\log w+u(1+w)^2\log(1+w).
$$
For $w<1$ the worst negative contribution divided by $w(1+w)$ is $-w\log w/(1+w)$, maximized at $\log w=-1-w$. The other side follows by reflection. The affine minorant proves optimality by expanding around the two-site rule and using U33 on the difference. Conversely for a smaller $c_l$ an added site at the maximizing offset and sufficiently small **positive** $u$ gives strict improvement by a small mass transfer at fixed mean. This is a sharp universal threshold for this local lemma. Individual periodic patterns may admit a weaker condition.

Repeat U38 with $x\ge7/10$. Here $c+\log x\ge 2/3+\log(7/10)>3/10>W_0(1/\mathrm e)$. The strict inequalities follow from the first four terms of $\exp(11/30)$ and the first five of $\exp(13/10)$ respectively. In the tangent comparison use
$$
 (8x^2+y^2-9)(1-1/x)
 \ge 8(x-1)^2-4|x-1||y-1|
$$
since $y\le2x$ and $(y+1)/x<4$. Together with $c[8D(x)+D(y)]$ this is positive except at $x=y=1$ by $c(8c+8)>4$. For $x<7/10$ the right side of U38 times twelve is at most
$$
 48e^{-3-2c}+9c-(16c+9)3/7+4c/7 .
$$
This particular upper estimate grows for large $c$, so it must be used only while $c$ is small. For $2/3\le c\le1$ it is strictly negative by $48e^{-13/3}<1$ and $(19-27)/7<-1$. For $c\ge1$ use the lemma already for $x\ge1/2$ since $1-\log2>3/10$, and the original negative tangent for $x<1/2$, bounded above after multiplying by twelve by $48e^{-5}-7c-9$. The same square estimate works for $x\ge1/2$ with $(y+1)/x\le4$. The length averages in U38 finish U47. The bracketing rule on the staggered grids attains the bound.

## 9. An explicit series for all positive finite ratios

This removes continuous minimizations, implicit cell radii and unspecified refinement schedules from the evaluation of U31. The cost of the resulting finite sums can be very large. The formula concerns the limiting coefficient. A rate for the physical remainder in U29 would require further estimates.

Write $a=r\exp(3/2)/4$, $k(x)=x^2\log(|x|/a)/2$, $D=a^2\exp(3)/4$. Then $k(x)\ge x^2-D$ by minimizing $k(x)-x^2$. The nonnegative function $k_+=\max(k,0)$ is convex. A fallback pattern uses both lines of pitch four, density $1/2$, with price at most $B_0=1+r^2/8+|k(4)|$ by the bracketing rule. Thus $\mathcal C\le B_0$.

### 9.1. A uniform finite radius

For patterns of price $\le B$ let
$$
 g=\sqrt{2(B+D)},\quad b=2+g,\quad
 U=8(B+D)+k_+(2\max(b,4a)),\quad
 R=2+b+2(U+D)+2\sqrt{B+D}.
$$
Every gap on either line has length $\le g$. Indeed for a rule at its midpoint, with centered random coordinate $X$, the energy is at least $2\mathbb E X^2-D$. There are anchors in $[-b,-2]$ and $[2,b]$ for every center. A minimizing rule at that center can be chosen inside $[-R,R]$.

To verify the last assertion start with a finite minimizing rule from §2. Its potential $V(z)=\mathbb E k(z-X)$ has an affine minorant on the allowed sites touching every charged site, of intercept $v=\mathbb E k(X-X')$ at zero. For the bound it suffices to impose this on the finite support plus the anchors. This follows by first variation and the elementary dual of the linear minimum with fixed mass and mean. One has $-D\le v\le B$ and $V(z)\ge z^2-D$. Also $\mathbb E k_+(X)\le\mathbb E k_+(X-X')\le B+D$ by Jensen with an independent copy. For $|z|\le b$ and $|X|\ge\max(b,4a)$ one has $k_+(z-X)\le8k_+(X)$ by doubling. The remaining range is covered by the constant in $U$. Hence the slope of the affine minorant has magnitude at most $U+D$. It cannot touch $V$ for $|z|>R$. This bound applies to a singleton optimum as well.

### 9.2. The finite expression

Take $0<\epsilon\le1/2$ and use the following parameters.
$$
 B=4 B_0^2/\epsilon,\qquad
 T=\left\lceil 8RB_0/\epsilon\right\rceil+1,\qquad
 C=T+R+2b+10,\qquad
 H=10(1+C)^3(1+a+a^{-1})^2 .
$$
Here $R,b$ use this $B$. Both $|k|$ and $|k'|$ on $[-2C,2C]$ are at most $H$. For small arguments use $u|\log u|\le1/\mathrm e$ on $[0,1]$ with $u=|x|/a$, and for large ones $\log u\le u$. Put $n=\lceil100H/\epsilon\rceil$ and $h_0=1/n$.

* Enumerate all pairs of nonempty subsets of the $nT$ mesh points in $[0,T)$, repeated with period $T$. On each line and at each mesh center use only mesh sites at relative distance $\le R+2$ with anchors on both sides at distances between one and $b+1$. Discard the pattern if either anchor is absent anywhere on this center mesh. The anchors are required to exist, but need not carry mass.
* Form the list of all bracketing two-site rules with their exact barycentric weights and any centered singleton. Let $d_0$ be the list length at this line and center. Take all convex combinations with coefficients nonnegative integer multiples of $1/\lceil100 H d_0/\epsilon\rceil$ summing to one. Minimize U30 over this finite list. Use the two-line sum and the maximum over mesh centers, **adding** $8H/n$ to the resulting pattern price.
* Include the fallback pattern at price $B_0$. Take the minimum over feasible individual prices and all pairs of prices interpolated linearly to density one when the two densities straddle one. Denote this finite expression by $V(\epsilon)$. A minimum or maximum of two numbers uses $(u+v\mp |u-v|)/2$.

Then
$$
 \boxed{0\le V(\epsilon)-\mathcal C(r)\le 4\epsilon,\qquad
 \mathcal C(r)=V(2^{-1})+
 \sum_{j=1}^{\infty}\left[V(2^{-j-1})-V(2^{-j})\right].}\tag{U48}
$$
The series converges absolutely, with error at most $4\,2^{-j}$ when stopped at $V(2^{-j})$. Integer selection, comparisons, arithmetic, square roots and elementary exponentials and logarithms suffice at each stage. There is no assertion that this series reduces to a single elementary function for every $r$.

**Proof of the enclosure.** At an off-mesh center take the nearest mesh center, and mix the selected rule with at most $1/n$ of an anchor on the required side to shift the mean exactly. Pair distances are unchanged by re-centering. The resulting change of energy is at most $4H/n$ per line by the total variation bound for the product of two probability measures. This proves the lower inequality for $V$.

Conversely take a finite mixture within $\epsilon/4$ of U31, of total price below $2B_0$. Replace patterns more expensive than $B$ by the fallback. This reduces the price and raises mean density by at most $B_0/B$. For each remaining original pattern choose a uniformly translated interval of length $T$. Copy all sites in the interval enlarged by $R$ on both sides, round to nearest mesh, then reduce modulo $T$ and merge duplicates on each line. The expected combined density before merging is $(1+2R/T)$ times the original density by translation averaging. Every mesh center still sees the two anchors and the rounded optimal rule because of the copied margins. The rule energy changes by at most $2H/n$ per line under rounding. Repair its shifted mean with at most $1/n$ of a rounded anchor at cost at most $4H/n$. The resulting finite probability vector of prescribed mean is a convex combination of the enumerated singleton and bracketing rules. The extreme points of two independent moment constraints have at most two positive entries. Round its mixture fractions by rounding down and distributing the deficit in mesh units. The sum of absolute coefficient errors is at most $2d_0/\lceil100 H d_0/\epsilon\rceil$. The energy changes by at most $4\epsilon/100$. Including the added margin the two-line price increases by less than $\epsilon$. All site differences used above are inside the definition of $H$.

Only finitely many rounded patterns can occur. Their induced mixture with the fallback has mean density at most $1+B_0/B+2R/T$. If the excess is $z>0$, mix in fraction $z/(1/2+z)$ of the fallback at price increase at most $2B_0 z\le\epsilon$. Minimization among one or two patterns can only reduce the price. This proves the stated conservative $4\epsilon$ estimate. The uniform geometric error proves absolute convergence by the triangle inequality.


## 10. A single formula along arbitrary count paths

U48 makes $\mathcal C$ continuous on $0<r<\infty$. On any compact subinterval choose common upper bounds for $B_0,D,g,b,U,R$ and then common mesh parameters, taking $H$ large enough for all $a,a^{-1}$ there. The finite expressions are now continuous functions of $r$ on a fixed finite list, with uniform error. Furthermore
$$
 \boxed{\mathcal C(r)\sim\frac{8\zeta(3)}{\pi^4}\frac{\log r}{r}
 \quad(r\to\infty).}\tag{U51}
$$
Indeed given any sequence $r_j\to\infty$, first hold $r_j$ fixed in U29 for unrestricted springs. Choose $d_j$ sufficiently small and $m_j$ the nearest integer to $Lr_j/W(d_j)$ so that the actual ratio is within $1/j$ of $r_j$, $d_j<1/j$, and the scaled price $M(K_{m_j}^{\rm check}-K)/Z$ differs from $\mathcal C(r_j)$ by at most $\log(r_j)/(jr_j)$ for large $j$. This is possible by U29 at each fixed $j$. Now U25 applies along this sequence. Use $C_Z\sim32H_eL^3P^2/(\pi^2 M W)$ and $32H_e/(\pi^2\kappa)=8\zeta(3)/\pi^4$. This diagonal proof uses no uniform remainder in the finite-ratio theorem.

For $r=mW/L$ set $J_+=\max(0,\log(1/r))$ and
$$
 \mathcal B(r,m)=\mathcal C(r)-
 \frac{J_+^2}{2[(1+2\gamma)\log m+2\gamma J_+]} .
$$
For $m>1$ and **any** simultaneous path in the symmetric onset regime,
$$
 \boxed{K_{N,m}^{\rm check}-K
 = X+\frac ZM\mathcal B(r,m)+
 o\left(X+\frac ZM\mathcal F(r)\right).}\tag{U52}
$$
Use U47 and U43 at zero, continuity and U29 at each finite positive limit, and U51 and U25 at infinity. Every sequence has a subsequence in one of these three regimes. The leading check factor is comparable to $\mathcal F$ along those subsequences, so U52 is a relative equivalent for the total excess. The physical parameters and strict symmetric onset hypotheses are fixed before taking these limits. Neither U51 nor U52 determines the microscopic optimizer for every finite $r$.

## 11. An elementary formula through unit pitch ratio

It is possible to go beyond U47 even though its single-gap bracketing lemma can fail at some of the shorter gaps. A small union interval near an endpoint is precisely where this failure could matter. The strict margin in the tangent comparison at such intervals absorbs the resulting loss. The sharper conclusion is
$$
 \boxed{\mathcal C(r)=\frac{r^2}{8}+\frac32\left(\log(8/r)-\frac32\right)
 \quad\text{for }0<r\le8\exp(-19/10).}\tag{U53}
$$
In particular this covers $r=1$. The uniqueness assertion for attaining periodic mixtures in U37 holds throughout this range.

**Step 1. A cutoff for very short gaps.** It suffices to treat $2/5\le c=\log(8/r)-3/2\le2/3$. Use the length-weighted midpoint proof of U38, with $l=2x$ the enclosing single-line gap and $y\le2x$ the union interval. Use the following rational constants (all terminating decimals in this proof are exact).

| Range of $c$ | $x_0$ | $g$ |
|---|---:|---:|
| $[2/5,4/9]$ | $0.75$ | $0.112$ |
| $[4/9,2/3]$ | $0.73$ | $0.128$ |

For $x<x_0$ the tangent in U38 is strictly negative. Indeed its value times twelve is at most
$$
 48e^{-3-2c}+9c+(16c+9)(1-1/x_0)+2c(1-1/(2x_0)).
$$
This is convex in $c$ and negative at both endpoints in each row of the table. Hence nonnegativity of the exact energy suffices there. For $x\ge x_0$ put $a=c+\log x$, so $a\ge g$. For all exponential comparisons here one can use the first 13 terms of the exponential at the positive argument as a lower bound, as in [the rational checks](../verification/analytical_validation/contact_extension_checks.py).

**Step 2. Loss from using the two bracketing sites.** At the midpoint of a union interval write $u$ for the barycentric weight at the right end of the enclosing gap. Both $u$ and $1-u$ are at least $y/(4x)$. In the potential comparison of §8, an exterior site at relative offset $w>0$ beyond the left end has normalized deficit bounded above by
$$
 w(1+w)\left[P(w)-a-(1+P(w))u\right]_+,
 \qquad P(w)=\frac{-w\log w}{1+w}
$$
for $w<1$, and zero otherwise. Use $\log(1+w)\ge w/(1+w)$ in the formula of §8. Reflect for the other end. A positive deficit requires $w<(1-g)/(1+g)$ since $-w\log w\le1-w$. Hence the following pairs $(p,b)$ bound $P(w)$ and $w(1+w)$ respectively whenever the deficit is positive.
$$
 (0.28,0.75)\quad(0<w\le1/2),\qquad
 (0.24,1.5)\quad(1/2<w<1).
$$
Indeed $W_0(1/\mathrm e)<0.28$, and $P$ decreases from $1/2$ onward, with $P(1/2)=(\log 2)/3<0.24$.

By U33 the quadratic work on the difference of rules is nonnegative. The affine part of the potential cancels by the two moments. The potential deficit, multiplied by twice the scale $l^2/2$, therefore bounds the possible energy decrease for **any** competing probability rule, even one using many exterior sites. Thus twelve times the energy loss is bounded by the maximum of
$$
 E_{p,b}=48 b x^2\left[p-a-(1+p)y/(4x)\right]_+
$$
over the two listed pairs. This estimate is pointwise at the actual midpoint, before averaging.

**Step 3. Absorption by the tangent margin.** The bracketing midpoint costs, averaged over a whole enclosing gap with weights $y$, give the expression above U38. After this replacement, the margin over the tangent times twelve at each union interval is at least
$$
 S=c[8D(x)+D(y)]+(8x^2+y^2-9)(1-1/x),\qquad D(v)=v^2-3+2/v.
$$
This is strictly positive except at $x=y=1$ by §8, since $c(8c+8)>4$ also at $c=2/5$. If $E_{p,b}>0$ then $x<\exp(0.28-0.4)<0.9$. Put $z=p-c-\log x$. We have
$$
 y<\frac{4xz}{1+p}\le\frac{4x_0(p-g)}{1+p},
 \qquad y E_{p,b}\le\frac{48b x^3 z^2}{1+p}
 \le\frac{48b x_0^3(p-g)^2}{1+p}.
$$
The first bound on $y E_{p,b}$ maximizes the quadratic in $y$. Both $xz$ and $x^3z^2$ decrease where $0<z\le0.28$. The table gives $y<0.40$, $yE_{p,b}<0.335$ for the first pair and $y<0.31$, $yE_{p,b}<0.402$ for the second. Since $x,y<1$, the term $(y^2-1)(1-1/x)$ is nonnegative, so
$$
 y S\ge 8(c+1)(1-x)^2y+c(2-3y)
 \ge 0.08y+0.4(2-3y).
$$
This exceeds the respective upper bounds in both cases. Thus every possible loss is absorbed with strict slack. Summation over whole enclosing gaps is legitimate because the losses were bounded individually and the midpoint replacement preserves their weighted bracketing **sum**. U38's density argument now proves the lower bound. At pitch two one has $a=c>W_0(1/\mathrm e)$, so the staggered pattern attains it by the original two-site rule. Strictness away from $x=y=1$ gives the stated equality condition. No loss estimate here identifies a transition to another optimizer at the endpoint of U53.

## 12. Exact price of staggering beyond the bracketing regime

The continuation of U53 to all $r$ is false. We can show this while solving the unrestricted pressure problem on the aligned, staggered pitch-two lists over a larger interval. Write
$$
 b=\log 2,\qquad a=\log(r/8)+3/2,\qquad r_*=8e^{-3/2}
$$
and let $\mathcal C_{\rm st}$ be the worst-phase price of these particular lists, allowing all admissible nonnegative weights. Then
$$
 \boxed{\mathcal C(r)\le\mathcal C_{\rm st}(r)=\frac{r^2}{8}+
 \begin{cases}
 -3a/2,&a\le0,\\
 -a-a^2/b,&0\le a\le b/2,\\
 -2a^2/b-(b-a)/2,&b/2\le a\le b .
 \end{cases}}\tag{U54}
$$
For $a\ge b$ the upper bound $\mathcal C_{\rm st}(r)\le r^2/8-3a+b$ suffices. In particular
$$
 \boxed{\mathcal C(r)<r^2/8-3a/2\quad
 \text{for every }r>\sqrt2\,r_* .}\tag{U55}
$$
Thus there is a finite upper bound on the range of the elementary expression itself, even allowing nonperiodic physical purchases and mixtures. Equality for a prescribed pattern alone need not give the global minimum.

**Pressure at fixed center.** On a single list take the nearest site as zero and use site indices in units of pitch two. Reflect so the center $t$ lies in $[0,1/2]$. On indices $-1,0,1$ assign weights
$$
 ((w-t)/2,\ 1-w,\ (w+t)/2),\qquad w=\max(t,a/(2b))\quad(a\le b).
$$
They are feasible and the nonconstant part of the price is
$$
 F(t)=4\{ -a w+b w^2-(b-a)t^2\}.
$$
This is the minimum even over all other grid sites. To see this, divide the kernel by two, obtaining $K(n)=n^2(\log|n|-a)$ for nonzero integer $n$ and $K(0)=0$. Write $V$ for the potential of the three weights. When $w=t$, the chord through $V(0),V(1)$ is $\ell(j)=-at-a(1-2t)j$. For $a\le0$ the comparison follows directly from the exterior formula in §8 since all exterior offsets are at least one. For $0\le a\le b$ and $w=t$ one has $V(-1)-\ell(-1)=4bt-2a\ge0$. When $w=a/(2b)>t$, the potential on all three charged sites agrees with $\ell(j)=-aw-2(b-a)tj$.

In both cases for $0\le a\le b$ the line has intercept $-aw$ and nonpositive slope of magnitude at most $b-a$, since $a\le2bt$ in the two-site case. For $|j|\ge2$ the central weight contributes at least $(1-w)j^2(b-a)$ to the potential. The only possibly negative interactions are at distance one and cost at most $aw$ in total. As $1-w\ge1/2$, $V(j)\ge\ell(j)$ everywhere. Expansion with U33 proves global optimality at the given center, including single-site ties.

**Worst phase.** The two nearest distances in pitch units are $t$ and $1/2-t$. By symmetry take $0\le t\le1/4$. For $a\le0$ both rules bracket and the maximum is at $1/4$. For $0<a\le b$ the three-site expression for $t\le a/(2b)$ reduces to $-a^2/b-4(b-a)t^2$, and the two-site expression elsewhere is $-4at(1-t)$. When just the nearer rule has three sites the sum equals
$$
 -a-a^2/b+4(2a-b)t^2.
$$
When both bracket, the sum decreases to the midpoint of the two distances. When both use the three-site expression, it increases to that midpoint. Thus the worst phase occurs at $0$ for $0<a<b/2$, at $1/4$ for $b/2<a<b$, and all phases tie at $b/2$ and $b$. This proves U54. For $a\ge b$ simply choose $w=1/2$ on both lists, maximizing the resulting sum at zero. Subtracting the U53 continuation for $b/2<a\le b$ leaves $-2(a-b/2)^2/b$, and for $a\ge b$ the upper difference is $b-3a/2<0$. This proves U55. The unrestricted optimizer above the certified interval of U53 still requires a comparison with other patterns.

## 13. A larger global interval using the first moment twice

This extension uses exact rational inequalities on closed boxes in addition to the analytical argument. In particular it requires no calculation of optimal patterns at selected values of $r$. The conclusion is
$$
 \boxed{\mathcal C(r)=r^2/8+\tfrac32(\log(8/r)-3/2)
 \quad(0<r\le 8\exp(-17/10)).}\tag{U56}
$$
The equality condition of U37 on attaining periodic mixtures still holds. We give the details of the finite inequality certificate to specify exactly the computer-assisted portion of this proof.

Take $1/5\le c=\log(8/r)-3/2\le2/5$. Use $2x,y$ from U38 and the nearer-end distance $u$ in units of the enclosing gap at a union midpoint. Thus $0<u\le1/2$ and $y\le4xu$. Put $a=c+\log x$. For $x<3/4$ the tangent is negative, by the convex endpoint comparison of §11 with cutoff $3/4$. Otherwise $a>-.09$. As in §11 let $P(w)=-w\log w/(1+w)$, now defined on the entire positive axis.

**A one-sided affine bound.** Reflect the enclosing gap to $[0,1]$ with mean $u$. In the normalized potential of §8 let the deficit be the chord minus the potential, with no positive part taken. At $-w$ the deficit is at most
$$
 w(1+w)((1-u)P(w)-a-u).
$$
At $1+w$ interchange $u$ and $1-u$. A positive deficit anywhere requires $a+1.28u<.28$, since $P<.28$. Thus $x<1.11$, $u<.31$ and $y<.92$. For the last inequality use
$4x(.28-c-\log x)/1.28$, decreasing for $x\ge.75$, and $\log(.75)>-.29$. For $w\ge1.25$ one has $P(w)\le-(w-1)/(1+w)\le-1/9$. Put
$$
 L(t)=\max_{0\le w\le1.25} w[P(w)-t]_+,\qquad
 \alpha=(1-u)L((a+u)/(1-u))
$$
using the continuous value at zero. The deficit at **every** allowed site $j$ is at most $\alpha(1-j)$. On the left this is the definition. At the endpoints it follows by nonnegativity of $\alpha$. On the right the deficit is at most $-w(1+w)(a+1-1.28u)$, with the last factor greater than $.51$. Meanwhile $\alpha\le1/(2\mathrm e)+1.25\cdot.09<.30$, since $wP(w)\le1/(2\mathrm e)$ for $0\le w\le1$ and is nonpositive beyond. This proves the affine bound on the right as well.

Integrating the affine bound now contributes $\alpha(1-u)$ by the prescribed mean. U33 drops the nonnegative quadratic remainder. Independently, the energy loss cannot exceed the original nonnegative bracketing price. Consequently twelve times the loss is bounded by the smaller of
$$
 E=48x^2(1-u)^2 L((a+u)/(1-u)),\qquad
 B=48e^{-3-2c}+48x^2 a u(1-u).
$$
The second bound uses the **actual midpoint** cost before redistributing the bracketing sum. This distinction matters when the midpoint is close to an endpoint.

**The remaining scalar inequality.** After the weighted sum replacement of U38 the margin times twelve equals
$$
 S=8\{c(1+2/x)+1+1/x\}(x-1)^2
 +c D(y)+(y^2-1)(1-1/x)
 +(8x^2+y^2)(\log x-1+1/x).
$$
Without any loss it suffices that $S>0$ away from $(1,1)$. The only adverse cross terms occur with $x<1<y$ or $y<1<x$. In the first case $(y+1)/x\le 10/3$ and $D(y)\ge2(y-1)^2$. In the second the corresponding bounds are $2$ and $3(y-1)^2$. Each quadratic is strictly positive definite since $8(1+c)\,2c>25/9$ for $c\ge1/5$.

For positive loss one has $S>\min(E,B)$ by the [rational enclosure](../verification/analytical_validation/pitch_margin_certificate.py). For reproducibility, these are its finite inequalities and termination rule.

1. Start with $[.2,.4]\times[.75,1.11]\times[0,.31]$ for $(c,x,u)$. Denote a box by $[c,C]\times[x,X]\times[u,U]$. Discard it when $a_-+1.28u\ge.28$, where $a_-=c+\log_{\rm low} x$.
2. Set $Y=\min(.92,4XU)$, $\delta=\operatorname{dist}(1,[x,X])$, and $v$ the projection of one onto that interval. Bound $S$ below by the first term with lower $c$, denominators $X$ and square $\delta^2$, plus $cD(Y)$, plus $(1-Y^2)(1/X-1)$ if $X\le1$ or $1/X-1$ otherwise, plus $8x^2(\log_{\rm low}v-1+1/v)_+$. This uses the minimum at one of $\log v-1+1/v$ and the decrease of $D$ up to one.
3. Bound $B$ above by $48/\exp_{\rm low}(3+2c)+48X^2(C+\log_{\rm high}X)_+U(1-U)$. For $E$ use $48X^2(1-u)^2$ times an upper bound on $L$ at $(a_-+u)/(1-u)$ rounded down to $1/1000$. This argument increases in each true variable on the box. For $L$ take the maximum of $w_{\rm right}(P_{\rm upper}-t)_+$ on $[0,.285]$ and the successive intervals of length $.005$ through $1.25$. Use $.28$ on the first and the left endpoint upper bound thereafter, by monotonicity.
4. Accept when the lower margin exceeds either upper bound. Otherwise bisect the longest side, breaking ties in coordinate order. The script completes with **2150 accepted or discarded boxes**, none reaching the unresolved-depth guard. It uses 18 positive exponential terms and six terms of $2\operatorname{atanh}((x-1)/(x+1))$ with a geometric tail for logarithms, rounding outwards.

This proves strict absorption on every interval that can lose energy. The weighted sum over complete enclosing gaps and the tangent density argument of U38 prove the lower bound. For the upper bound the pitch-two rule is optimal on that grid by U54 since $c>0$. The elementary answer therefore holds beyond the range where the universal local bracketing lemma applies even at pitch two.

## 14. When a mixture strictly improves staggering

The weight optimizer on a fixed staggered grid can be beaten by varying the local pitch, even without changing the shape of the pattern. This gives a separate obstruction to a uniform-grid theory. Put $r_*=8e^{-3/2}$, $b=\log2$, $t=r/r_*$ and define on $\sqrt2\le v\le2$
$$
 f(z)=-2z^2/b-(b-z)/2,\qquad F(v)=v^{-2}f(\log v).
$$
At combined density $\lambda$ the staggered price equals $\lambda^{-2}\mathcal C_{\rm st}(r\lambda)$ by scaling all lengths in U30. For $v=t\lambda$ in this interval it is $r^2/8+t^2F(v)$. There is a unique $v_*\in(\sqrt2,2)$ satisfying
$$
 (v_*-\sqrt2)F'(v_*)=F(v_*)-F(\sqrt2).
$$
Let $L_*$ be the line through these two graph points. For $\sqrt2<t<v_*$ one has
$$
 \boxed{\mathcal C(r)\le r^2/8+t^2 L_*(t)<\mathcal C_{\rm st}(r).}\tag{U57}
$$
This improves U55 by excluding even the **optimized** single staggered grid on that interval. The best mixture restricted to $\sqrt2\le t\lambda\le2$ has the indicated line price up to $v_*$ and the single-grid price thereafter through $2$.

Indeed $v^4 F''(v)=6f-5f'+f''$ is strictly increasing in $\log v$ on the interval. Its derivative there is $3+(20-24\log v)/b$. The endpoint values $7.5-4.5b-4/b$ and $17.5-12b-4/b$ have opposite signs. Thus the tangent equation's left minus right first decreases from zero and then increases, reaching $(2-\sqrt2)(4b-3.5)/8+b/8>0$ at two. These signs follow already from $.693<b<.694$ and $1.414<\sqrt2<1.415$. The secant slope from $\sqrt2$ is uniquely minimized at $v_*$. The line followed by the convex remainder is the greatest convex minorant, since every convex minorant lies below its endpoint chord. It is decreasing because $v^3 F'=f'-2f$ is a convex quadratic in $\log v$ negative at both ends. Thus the best allowed mean uses density one. The two densities $\sqrt2/t,v_*/t$ have length fractions $(v_*-t)/(v_*-\sqrt2)$ and its complement. U31 permits precisely this mixing. No conclusion about global optimality among all shapes follows from this restricted convexification.

## 15. Finite closed evaluation of any specified pair of periodic lists

At arbitrary $r>0$ the support radius in §9.1 also removes the continuous optimization over phase and pressure for **each** prescribed periodic pattern. Take $B=1+r^2/8+2\max_l|k_r(l)|$ over the finitely many successive single-line gap lengths in the two lists. Two-site rules give a price below $B$. Use the resulting $R$ from §9.1 and keep every site in $[-R,T+R]$ on each line for phases $t\in[0,T]$. Merge coincident sites on each line. This fixed, finite list contains an optimizer at every phase.

For every subset of distinct sites $x_i$ of size at least two form $K_{ij}=k_r(x_i-x_j)$ and $A$ with rows $1,x_i$. Solve
$$
 \begin{pmatrix} K&-A^T\\ A&0\end{pmatrix}
 \binom{\omega(t)}{\ell(t)}=\binom{0}{(1,t)^T}.\tag{U58}
$$
This inverse exists by strict positivity of U33 on $\ker A$ and full row rank. Its entries are finite real expressions in the site coordinates and logarithms. Keep the closed phase interval determined by $\omega\ge0$ and $K_{j,\cdot}\omega\ge (1,x_j)\ell$ for every omitted site in the finite list, using the corresponding rectangular interaction row. These conditions are necessary by first variation and sufficient by U33. The value there is $r^2/16+\ell_1(t)+t\ell_2(t)$, a quadratic since the solution is affine. Include singleton rules at their own phase only if a supporting affine minorant exists through the charged site, by intersecting the finitely many scalar slope inequalities. A minimizing rule always has such a minorant by linear programming on its first variation.

Intersect the two lines' intervals. On each nonempty intersection evaluate the sum at its endpoints and any interior stationary point, keeping the largest value. The finite maximum gives the exact worst phase and cost for any specified periodic pattern, including ratios beyond U54. It can replace the weight and phase meshes in U48 by using exact pattern prices with the same enumeration of rounded site sets and fallback. Each new finite minimum still lies between U31 and the old upper bound. This removes two discretizations from the coefficient series. The outer search over patterns is still a limit.


## 16. A further elementary interval by retaining the full exterior logarithm (U59)

The elementary formula of U56 holds on the larger range
$$
 \boxed{\mathcal C(r)=r^2/8+\tfrac32(\log(8/r)-3/2),
 \qquad 0<r\le8\exp(-169/100).}\tag{U59}
$$
The equality condition of U37 for attaining periodic mixtures continues to hold. This proof uses U33, U38, U54 and the same density mixing as U56; its new finite rational verification covers the entire added parameter interval, not sampled values of r.

Use the notation of §13 with $19/100\le c\le1/5$, $2x$ the enclosing gap, $y$ the union interval and $0<u\le1/2$ the nearer-end midpoint distance relative to the enclosing gap; $y\le4xu$, $a=c+\log x$. The tangent is negative for $x<3/4$: after multiplication by twelve its upper bound at that cutoff is $48e^{-3-2c}+9c-(16c+9)/3+2c/3$, convex in c and strictly negative at the two endpoints by the rational check below. The no-loss margin $S$ in U56 is strictly positive away from $x=y=1$ for $x\ge3/4$: the same two positive definite comparisons in §13 apply, since $16c(1+c)>25/9$ on the new interval (and $8(1+c)3c>1$ for the other cross term).

Write $P(w)=-w\log w/(1+w)$ as before, and now keep
$$
 R_1(w)=\frac{1+w}{w}\log(1+w),\qquad R_1(0)=1 .
$$
It is increasing for $w>0$ by $w>\log(1+w)$. In the normalized interval [0,1], the potential of the bracketing masses $1-u,u$ uses kernel $k(s)=s^2(\log|s|+a)$. Subtract the potential at $-w$ from the affine chord through its endpoint values. Direct expansion gives the **exact** deficit divided by $1+w$:
$$
 w\{(1-u)P(w)-a-u R_1(w)\}.
$$
At the other end exchange $u$ and $1-u$. In particular the old §13 upper comparison still applies, since $R_1\ge1$. A positive loss requires $a+1.28u<.28$, with $P\le.28$ globally. The following slightly enlarged box bounds follow: $x<1.13$, $a>-.13$, $u<.321$, $y<.962$. For example $\log(.75)>-.29$ and $\log(1.13)>.12$; use $c\ge.16$ as a weaker bound in the decreasing function $4x(.28-c-\log x)/1.28$ at $x=.75$ for the y bound. For $w\ge1.3$, $P(w)\le-(w-1)/(1+w)<-.13$; since $R_1\ge1$ no positive left deficit is possible there. Set
$$
 L_1(t,v)=\max_{0\le w\le1.3}w[P(w)-t-v(R_1(w)-1)]_+,\quad
 \alpha=(1-u)L_1((a+u)/(1-u),u/(1-u)).
$$
This bounds the deficit on the left by $\alpha(1-j)$ at site coordinate $j=-w$. At the endpoints the same affine bound holds. On the right the old comparison bounds the deficit by $-w(1+w)(a+1-1.28u)$. Its last factor exceeds $.354$, while $\alpha\le1/(2{\rm e})+1.3\cdot.13<.354$ (use $wP(w)\le1/(2{\rm e})$ for $w\le1$, and nonpositivity otherwise). Thus the affine bound holds on all permitted sites on both sides. Integrate using the first moment u, and apply U33. As in §13, the actual bracketing price is also an independent upper bound on the loss, since the exact price is nonnegative. Twelve times the loss is consequently bounded by the smaller of
$$
 E_1=48x^2(1-u)^2 L_1((a+u)/(1-u),u/(1-u)),
 \quad B=48e^{-3-2c}+48x^2 a u(1-u).
$$
In the lower margin $S$ of §13 retain one additional nonnegative term when $x\le1$. For $y\le Y\le1$ the combination of all y-dependent terms is
$$
 (c+\log x)y^2+2c/y-3c-(1-1/x),
$$
decreasing in y since $c+\log x\le c$. Thus use the full expression at $Y=\min(.962,4XU)$ on every box whose x upper endpoint is $X\le1$. The interval lower bound for S is the one in §13, plus $Y^2(\log v_x-1+1/v_x)_+$ with the lower logarithm bound, where $v_x$ is the projection of one onto the x interval. When $X>1$ retain the original lower bound.

The [extension certificate](../verification/analytical_validation/pitch_margin_extension.py) starts at the closed box $[.19,.20]\times[.75,1.13]\times[0,.321]$. It discards boxes with no possible positive deficit, or accepts boxes whose directed lower S exceeds the upper B or upper E_1. To bound L_1 use 260 consecutive w intervals of width .005, upper P from the right endpoint through .275, upper .28 on the turning interval, upper P from the left endpoint from .28 onward. Monotonicity follows by differentiating P: the sign changes at $\log w+1+w=0$, between .275 and .28, with both bounds verified. The lower R_1 is its lower logarithm formula at the left endpoint, or one at zero. The two arguments of L_1 increase in the relevant variables, and rounding them down to multiples of 1/1000 preserves the upper bound (L_1 is nonincreasing in both since R_1>=1). For each w box multiply the upper positive bracket by its right endpoint. The original rational Taylor log/exp bounds are used. Bisect the longest side in c,x,u in that order for ties. All 1244 terminal boxes are accepted or discarded; no unresolved depth guard is reached. [Raw output](../verification/analytical_validation/pitch_margin_extension_results.txt). Attempts at lower endpoints .16, .18 and .185 did not certify the complete box inequality with the tested bounds and depth guard. They are not counterexamples to the theorem, and no stronger interval is claimed.

Consequently the positive-loss margin is strictly positive across the new interval. Sum over complete enclosing gaps exactly as in U38 and U56; the pointwise exterior loss is absorbed before the density averaging. For the matching upper bound use the staggered lists of U54 since $c>0$. Together with U56 this proves U59. It does not locate the actual final validity endpoint or classify optimal patterns beyond it; U55 and U57 still apply.

## 17. A Gaussian test for the discarded quadratic work

Retaining part of the positive quadratic term improves U59 to
$$
 \boxed{\mathcal C(r)=r^2/8+\tfrac32(\log(8/r)-3/2),
 \qquad 0<r\le8\exp(-8/5).}\tag{U60}
$$
Equality on attaining periodic mixtures has the same spacing and staggering condition as U37. The new ingredient is an explicit test in the dual norm U33. No external planar minorant is needed here.

Use the notation of §§13 and 16, with $1/10\le c\le2/5$. The tangent is negative for $x<3/4$ by the same convex endpoint test, now checked at $1/10$ and $2/5$. On $x\ge3/4$ the no-loss margin $S$ is strictly positive except at $x=y=1$. For $x<1<y$ retain the larger coefficient $8(2+3c)$ of $(x-1)^2$ available in §13. Its product with $2c$ exceeds $25/9$. For $y<1<x$ the product $8(1+c)3c$ exceeds one. These are the two strict quadratic tests with the same cross bounds as before.

In a gap scaled to $[0,1]$, write $\omega_0=(1-u)\delta_0+u\delta_1$ and $\eta=\omega-\omega_0$ for any competitor on the exterior with the same moments. Let $d(j)$ be the chord minus the potential of the bracketing rule for the kernel $s^2(\log|s|+a)$, $a=c+\log x$, as in §16. The actual decrease in U30 divided by $(2x)^2$ is
$$
 \int d\,d\omega-\|\eta\|_*^2 ,
$$
where the norm uses U33 in unit-gap coordinates. Indeed the factor one half in the kernel cancels the two in the linear variation, and rescaling the quadratic logarithm changes the kernel by a quadratic whose integral against $\eta\otimes\eta$ is zero.

Put $F(j)=1-\exp[-j(j-1)]$, which vanishes at both anchors and is nonnegative on both exterior rays. The Fourier transform of its nonconstant part has modulus $\sqrt\pi\exp(1/4-\xi^2/4)$. Thus
$$
 |\eta(F)|^2\le \|\eta\|_*^2\frac{1}{2\pi^2}
 \int_{\mathbb R}|\xi|^3\pi e^{1/2-\xi^2/2}\,d\xi
 =\frac{2\sqrt{\mathrm e}}{\pi}\|\eta\|_*^2
 <\frac{11}{10}\|\eta\|_*^2
$$
for nonzero $\eta$ (the weak inequality suffices). For $q\ge0$ complete the square with multiplier $(1-u)q$. An upper bound on the normalized decrease is
$$
 \int[d-(1-u)q F]\,d\omega+\tfrac{11}{40}(1-u)^2 q^2 .\tag{U61}
$$
This bound is simultaneous for every rule, including those with many sites outside the gap.

A positive deficit still requires $a+1.28u<.28$, hence $x<1.21$, $a>-.19$ and $u<.37$. Define
$$
 t=(a+u)/(1-u),\qquad
 C(v)=\frac{1+v/2+v^2/6}{1+v+v^2/2+v^3/6},\quad
 L_q(t)=\max_{0\le w\le1.5}w[P(w)-t-qC(w(1+w))]_+ .
$$
Since $1-e^{-v}\ge v C(v)$ for $v\ge0$ by the exponential Taylor lower bound, the left-ray integrand of U61 at $j=-w$ is at most $(1-u)(1+w)L_q(t)$. Above $1.5$ the original deficit is nonpositive by $P(w)\le-(w-1)/(1+w)$ and $t\ge a$. On the right ray the original deficit is at most $-w(1+w)(a+1-1.28u)$, where the last factor exceeds $.336$. The certificate bounds $L_0(-.19)<.33$. Thus the same affine majorant $(1-u)(1-j)L_q(t)$ works also for $j=1+w$. Integration uses the prescribed mean. Twelve times the actual loss is therefore bounded by
$$
 E_q=48x^2(1-u)^2\left(L_q(t)+11q^2/40\right).\tag{U62}
$$
The previous $B$ bound in §13 remains valid.

**Closed-box certificate.** The final block of [pitch_margin_certificate.py](../verification/analytical_validation/pitch_margin_certificate.py) proves $S>\min(B,\min_q E_q)$ on every box with possible loss. It uses zero and $q=(6+4i)/100$ for $0\le i\le9$. Different boxes may choose different tests. The starting box is $[.10,.40]\times[.75,1.21]\times[0,.37]$. The upper grid for $P$ in §13 now extends through $1.5$. Use $C$ at each right endpoint since its derivative is negative there and throughout $v\ge0$ by direct differentiation. Round $t$ down as before. With $Y=4XU$ use $D(\min(1,Y))$ and bound the cross term below by the minimum of $1/X-1,(1-Y^2)(1/x-1),(1-Y^2)(1/X-1)$, covering both sides of one. All other lower bounds on $S$ are unchanged. The exact rational recursion completes with 379 terminal boxes. The U38 midpoint sum gives the lower bound, and U54 attains it. The result does not extrapolate a staggered optimum beyond the certified interval.

## 18. Testing the pressure imbalance at the nearer anchor

We can extend U60 further. With all its physical hypotheses,
$$
 \boxed{\mathcal C(r)=r^2/8+\tfrac32(\log(8/r)-3/2),
 \quad 0<r\le8\exp(-79/50).}\tag{U63}
$$
The attaining periodic mixtures still have alternating sites in aligned coordinates. The new argument uses an asymmetric test whose affine part has no cost in U33. One must control its **negative** values beyond the farther anchor.

Use $2/25\le c\le2/5$ and the unit-gap notation in §17. The short-gap tangent test at $x=3/4$ remains strictly negative at both ends of this $c$ interval and hence throughout it by convexity. When no pressure improvement occurs the same quadratic tests give a strict margin off $(1,1)$ because $16c(2+3c)>25/9$ and $24c(1+c)>1$. Otherwise $a+1.28u<.28$, where $a=c+\log x$. Consequently $x<1.24$, $a>-.21$ and $u<.4$. For $w\ge1.7$ the bound $P(w)\le-(w-1)/(1+w)$ already prevents positive deficit on the left ray.

Let $b=1-e^{-1}$ and use
$$
 F(j)=1-bj-e^{-j^2},\qquad F(0)=F(1)=0 .
$$
For the difference of rules $\eta$ both affine moments vanish. The non-affine Fourier modulus is $\sqrt\pi e^{-\xi^2/4}$, hence $|\eta(F)|^2\le(2/\pi)\|\eta\|_*^2$ in U33. Subtract $(1-u)qF$ from the potential deficit as in U61, now paying at most $(4/25)(1-u)^2q^2$ in normalized cost since $1/(2\pi)<4/25$.

Write $t=(a+u)/(1-u)$ and $C$ as in U62's construction. On the left,
$$
 F(-w)\ge w[b+w C(w^2)],\qquad
 L_q^-(t)=\max_{0\le w\le1.7}
 w\left[P(w)-t-q\frac{b+w C(w^2)}{1+w}\right]_+ .
$$
This uses $1-e^{-v}\ge vC(v)$ and $C$ decreasing. The modified deficit is at most $(1-u)(1+w)L_q^-(t)$. On the other ray $F(1+w)\ge-bw$. The original deficit is at most $-w(1+w)(a+1-1.28u)$. The **sufficient** test
$$
 L_q^-(t)+.633q\le a+1-1.28u
$$
therefore makes the same affine majorant $(1-u)(1-j)L_q^-(t)$ valid for the right ray as well. This uses $.632<b<.633$ and $1-u\le1$. Integrating gives the upper bound on twelve times the improvement
$$
 48x^2(1-u)^2\left[L_q^-(t)+4q^2/25\right].\tag{U64}
$$
Only admissible $q$ are used. The argument also permits bypassing U64 when the nonnegative-price bound $B$ of §13 already suffices.

The [rational verifier](../verification/analytical_validation/pitch_margin_certificate.py) uses $q=0,.02,\ldots,.60$. Its last recursion starts at $[.08,.40]\times[.75,1.24]\times[0,.4]$. For the right-ray condition the right side is rounded down to a hundredth. On $w$ boxes of width $.005$ bound $P$ above at the right endpoint through $.275$, by $.28$ through $.285$, and at the left endpoint afterwards. These monotonicities follow from the sign of $-1-w-\log w$. Bound the fraction multiplying $q$ below by using $.632$ and the lower $w$ in the numerator, and the upper $w$ in $C(w^2)$ and in the denominator. The bound on $t$ and the margin lower bound are the same as for U60. If no $q$ is certified admissible, subdivide. All 540 terminal boxes are resolved with strict absorption or no loss. The midpoint summation, density constraint and matching upper grid from U38 and U54 now prove U63. The certificate does not imply failure for any larger particular ratio.

## 19. Retaining the other anchor's logarithm

With the hypotheses and equality interpretation of U63, the explicit interval increases to
$$
 \boxed{\mathcal C(r)=r^2/8+\tfrac32(\log(8/r)-3/2),
 \qquad 0<r\le8\exp(-39/25).}\tag{U65}
$$
We prove the required extension on $.06\le c\le.4$. Keep §§13 and 18 notation. The same convex endpoint test handles $x<.75$. For $y<1<x$ use $24c(1+c)>1$. For $x<1<y$ put $z=1/x$. Since $y\le2x$,
$D(y)=(1+2/y)(y-1)^2\ge(1+z)(y-1)^2$.
The adverse cross coefficient is at most $2+z$. Also $z-1-\log z\ge(z-1)^2/(2z)$ by integration. Thus the last term of $S$ supplies at least $3(x-1)^2$ on $1\le z\le4/3$. The two diagonal coefficients have product at least
$$
 c(1+z)[8(1+z+c(1+2z))+3]>(1+z/2)^2 .
$$
Indeed after division by $(1+z)^2$ the left side is at least $.06[8(1+.09)+9/7]$ and the right side at most $9/16$. This handles every no-loss case off $(1,1)$.

For a possible loss, $x<1.26$, $a>-.23$, $u<.41$ by §13, and the left ray needs only $0\le w\le1.7$. Use
$$
 h=2/5,\qquad b=1-(1+h)e^{-1},\qquad F(j)=1-bj-(1+hj)e^{-j^2}.
$$
Both anchors vanish. The squared Fourier modulus of the non-affine part gains a factor $1+h^2\xi^2/4$ over §18. The ratio of the fifth and third absolute moments of $e^{-\xi^2/2}$ is four by integration by parts. Thus the quadratic charge in U64 becomes at most $.1856q^2$. The right ray still satisfies $F(1+w)\ge-bw$ by differentiation, with $.484<b<.486$.

On the left the exact deficit divided by $w(1+w)$ is
$$
 (1-u)P(w)-a-u(1+1/w)\log(1+w).
$$
Since $\log(1+w)\ge2w/(2+w)$, the last factor multiplying $-u$ is at least $1+w/(2+w)$. Also
$F(-w)\ge w[b+wC(w^2)+h(1-w^2)_+]$ by §18. Consequently replace the left envelope in U64 by
$$
 L=\max_{0\le w\le1.7} w\left[P(w)-t-
 \frac{u}{1-u}\frac{w}{2+w}
 -q\frac{b+wC(w^2)+h(1-w^2)_+}{1+w}\right]_+ .
$$
The sufficient right-ray check is $L+.486q\le a+1-1.28u$. This gives the same affine majorant and the loss bound $48x^2(1-u)^2(L+.1856q^2)$.

In the [U65 certificate](../verification/analytical_validation/pitch_margin_certificate.py), retain the mesh and outward rounding of §18. Use the lower $w$ in the new rational numerator, upper $w$ in both denominators and the positive part, and round $u/(1-u)$ down to thousandths. The integer table rounds the difference $P-q\,\mathrm{factor}$ up and the extra discount down on scale $10^{10}$. All 918 terminal boxes pass by strict absorption or absence of loss. U38 and U54 give the lower and matching upper bounds with the same equality condition. The certificate gives a sufficient endpoint only.

## 20. A three-atom dual test with exact logarithmic energy

Under the hypotheses of U65 the same staggered pattern attains
$$
 \boxed{\mathcal C(r)=r^2/8+\tfrac32[\log(8/r)-3/2],
 \qquad 0<r\le8e^{-31/20}.}\tag{U66}
$$
Use §§13, 17–19 with $.05\le c\le.4$. The short-gap tangent still passes at both ends of this interval. For the no-loss case $y<1<x$ use $24c(1+c)>1$. When $x<1<y$ retain the full $y^2$ term of §13. Writing $z=1/x$, the bound $z-1-\log z\ge(z-1)^2/(2z)$ gives the diagonal coefficient
$$
 A=8[1+z+c(1+2z)]+4/z+zy^2/2
$$
on $(x-1)^2$. The other coefficient is $c(1+2/y)$ and the adverse cross coefficient is $z(1+y)$. The rational check in the [certificate](../verification/analytical_validation/pitch_margin_certificate.py) proves $4Ac(1+2/y)>z^2(1+y)^2$ at $c=.05$ throughout $1\le z\le4/3,\ 1\le y\le2,\ zy\le2$. It uses widths $1/300$ and $1/200$ respectively, bounding each positive term separately by its smaller endpoint value and the right side from above. This suffices by monotonicity in $c$. For possible loss, $x<1.26,\ a>-.24,\ u<.41$ and the left cutoff $1.7$ still suffices.

**A test in the same energy space as the rule.** Put $K(s)=s^2\log|s|$ with $K(0)=0$. For $A_0=.28$ use
$$
 \nu=\delta_{-A_0}-(1+A_0)\delta_0+A_0\delta_1,
 \qquad \phi=K*\nu,\qquad F(j)=\phi(j)-K(A_0)-dj,
 \quad d=K(1+A_0)-K(A_0).
$$
Both moments vanish and $F(0)=F(1)=0$. Since U33 has kernel $K/2$ modulo quadratics, its polarization against $\eta$ from §17 gives exactly
$$
 2\langle\eta,\nu\rangle_*=\int F\,d\omega,\qquad
 D_\nu=\|\nu\|_*^2=-(1+A_0)K(A_0)+A_0K(1+A_0).
$$
Thus nonnegativity of $\|\eta-(1-u)q\nu\|_*^2$ allows subtraction of $(1-u)qF$ from the deficit at a charge $(1-u)^2q^2D_\nu$. This construction also works for other anchor distances with the corresponding ray estimates.

On the right $\phi(1+w)$ is nondecreasing since $K'$ is convex on the nonnegative axis and $1+w$ is the weighted average of $1+w+A_0$ and $w$ with weights $1,A_0$ normalized by $1+A_0$. Hence $F(1+w)\ge-dw$. On the left,
$$
 F(-w)=K(w-A_0)-(1+A_0)K(w)+A_0K(1+w)
       -(1+w)K(A_0)+wK(1+A_0).
$$
For $0\le w\le A_0$ this is nonnegative by monotonic decrease of $K$ on $[0,A_0]$ and $K(w)\le0$. Beyond $A_0$ the derivative of $\phi(-w)$ with respect to $w$ is nonnegative by convexity of $K'$ applied at $w-A_0,w+1$ with weighted average $w$. Since $d>0$, nonnegativity persists.

Use the U65 envelope with the final subtracted term in the brackets replaced by $q F(-w)/(w(1+w))$ for $w>0$, taking the product with the exterior $w$ to be zero at zero. Denote this envelope by $L$. With $L+dq\le a+1-1.28u$ the same affine majorization gives a loss bound
$$
 48x^2(1-u)^2(L+D_\nu q^2).
$$
To verify it use the U65 grid. On each $w$ interval use the displayed identity to bound $F(-w)$ below, clamping the result at zero. For $K(w-A_0)$ take the absolute-distance interval. On the positive axis $K$ decreases through $.60$, increases from $.61$, and is everywhere at least $-1/(2e)>-.184$. Its maximum on a closed positive interval is at an endpoint. These bounds also justify the rounding directions in the charge and right-ray test. All 371 terminal boxes pass by no loss or strict absorption. U38 and U54 now give U66 and the previous equality condition. The last certified ratio need not be the transition point.
