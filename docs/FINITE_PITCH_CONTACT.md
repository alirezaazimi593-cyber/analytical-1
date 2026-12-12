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

## 6. Interpretation

U29–U31 determine the coefficient for every strictly positive finite limiting ratio by converging bounds. U37 is elementary on a nonempty interval and U39 handles one further simultaneous limit. For $J$ comparable to $\log m$ or larger the affine cutoff in §5.2 no longer has negligible cost. U24 still gives the order there. The present results do not determine arbitrary-load contact topology, the reference C17 signs, or sharp constants for arbitrary multi-component mechanisms.
