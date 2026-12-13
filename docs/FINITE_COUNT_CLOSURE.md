# Finite-count enclosure, uniform mixed-order estimates and equal-strength arithmetic

Continuation of [U1–U14](ALL_TARGET_DISCRETENESS.md), [D1–D8](SHARP_AREA_DISCRETENESS.md), [F14–F17](FINITE_LOAD_PLACEMENT.md) and [H8–H9](SHARP_CRITICAL_CAPACITY.md) at 3c0130e41243c534131eaab6a5997b2ee87a8944. The reference is the scalar opening-only periodic two-sheet Kirchhoff–Love lap, full unilateral cone, prescribed uniform compression, no initial pressure, fixed positive clearance e, free longitudinal edges. Both full fields are retained modulo common affine motions only. No half factor in the forms. Write D=D_r=D_s/2, q=2pi/L, P=[e,o-e], and use the original units. Norms and implicit constants below use fixed length and stiffness units.

Results in this continuation: a strict improvement of the two reference row-only intervals; uniform (not sharp equivalent) mixed-support count bounds on compact strict target sets; a sharp order characterization and rational-proportion leading coefficient for equal strengths on fixed finite levels; an exact two-sided closed-limit evaluation of finite-count maximum stress plus a Fourier-series spatial rounding error bound; and a proof that leading-order critical equalities do not decide pathwise finite feasibility. The unresolved area signs, exact first transition, general sharp uniform crossover, universal finite-ratio cell optimizer, and finite-pitch optimizer are not asserted solved.

## 1. Improving the strict exposure certificate (F18)

Use F14–F17, including the same isolation, all-design odd screen and the verified convexity of P(v) on [0,H], P(H)<P(0), H=w/(2b), w=o-2e. Here P(v) is the stable slope compliance at the upper target sigma_U, not the permitted interval. Write ell_v(W)=(W'(c-bv)+W'(c+bv))/2 in physical transverse coordinates, with the center c as in F16. The stable projection excludes the positive free transverse shape phi. For 0<=s<v<=H, choose W' zero in [c-bs,c+bs], one outside [c-bv,c+bv], and linear on the two intervening intervals. Set the additive constant of W to make its phi-weighted integral zero. Positivity of phi makes |W|<=b; W is nondecreasing, 0<=W'<=1, and int |W''|²=2/[b(v-s)]. Also int W W''>=0 because the rising ramp on the right integrates larger values of W than the falling ramp on the left. All ramps are inside the physical sheet. The single-sheet stable target norm of F16 is consequently at most
$$
 D_s\{2/[b(v-s)]+2(1-\nu)q^2 b+q^4 b^3\}.
$$
The target stress term is nonpositive and has been dropped. The difference of the two functionals on W is one. The dual variational bound therefore gives
$$
 \|\ell_v-\ell_s\|_*^2\ge
 \frac{b|v-s|}{D_s(2+c_0|v-s|)},\qquad
 c_0=2(1-\nu)(qb)^2+(qb)^4 .
$$
There is no unregularized point slope in two dimensions: these are one-dimensional, fundamental-harmonic observations.

A segment issuing from a cut averages ell_(H|t|) with t uniform on [-1,z], -1<z<=1 (reflect for the other cut). In the Hilbert dual use the exact variance identity
$$
 \|\mathbb E\ell\|_*^2=\mathbb E P(H|t|)
                 -\tfrac12\mathbb E\|\ell-\ell'\|_*^2
$$
for independent copies. The convexity of P bounds the first term by the secant. For z<=0, E|t|>=1/2. For z>=0, E|t|>=sqrt(2)-1, as in F16, and
$$
 \mathbb E\big||t|-|t'|\big|
 =\frac{1/3+z-z^2+z^3}{(1+z)^2}\ge1/4 .
$$
The last inequality after multiplying by 12(1+z)^2 is 1+3z(2-5z+4z²)>=0. This gives a strictly improved F15 constant
$$
 \boxed{A_{\rm new}^2=w^2\max\left\{
 \tfrac12(P(0)+P(H)),\
 (2-\sqrt2)P(0)+(\sqrt2-1)P(H)
 -\frac{bH}{8D_s(2+c_0H)}
 \right\}.}\tag{F18}
$$
Keep B=w(m(0)+m''(0)H²/8) and C_f from F15. All inequalities preserve the correct order of the pole subtraction in F16; the variance term uses the stable dual at sigma_U, not the indefinite full inverse. Form ordering still bounds the smaller stress norms by this fixed upper-stress estimate. F15 with A_new is strictly sufficient on an entire increment interval, including possible contact at the soft rows.

The new standalone [directed script](../verification/analytical_validation/segment_variance_certificate.py) evaluates F16 at 0,H with 65-digit outward intervals, using the inherited free-root bracket, 38-term transfer sum and norm remainder 2*3^39/39!. It relies on the previously certified convexity and F17 trial upper/lower ceiling bounds; it does not rerun their rational scripts. Its actual output is [recorded](../verification/analytical_validation/segment_variance_certificate_results.txt).

| (o,e) mm | new strict row increment d_* (MPa) | inherited lower/upper d_I (MPa) | lower margin times 10^25, rounded down |
|---|---:|---:|---:|
|20,5|0.019662|0.020833 / 0.021055|76928632132680|
|40,10|0.013938|0.015688 / 0.016048|25601108018134088|

Thus the reference signs can only remain nonzero above these new endpoints. A9 with its full factor 2L/beta gives, conservatively, K>12284 N/mm and K>1563 N/mm respectively whenever an interior exposure tie/excess could occur above the new endpoint; the integer floors follow from the printed lower endpoints. C21 previously used a weaker factor L/beta. The lower bound uses the upper d_U, lower complementary gap and d_*, not an estimate of the actual first transition. The earlier lower ceiling bounds prove both new endpoints are strictly attainable. No claim that an interior maximum or area actually occurs in the remaining interval.

## 2. Uniform mixed-order count bounds on compact strict ranges

Let J be a compact set of targets in (sigma0,I(e)), e fixed. In addition to U1–U11 and T1–T7 assume the continuous optimal measures on J are not single-level measures, with normalized transverse variance bounded below by a positive constant. By U14 weak continuity this condition is automatic on a compact J having no single-level optimum. It is not inferred globally for the reference geometries. This condition can be replaced by a uniform complement coercivity estimate of the kind used in U8, with all constructed work differences annihilating its kernel. Write
$$
 m_A=\int_P f\,dy,\quad A_b=\sum_i\sqrt{b_i},\quad
 F_A=\|f\|_\infty/L,\quad \delta_N=K_N^\star-K .
$$
At m_A=0 expressions involving m_A^3/F_A mean zero. There are positive finite constants independent of sigma in J and sufficiently large N such that
$$
 \boxed{c\left(N^{-3}+\frac{m_A^3}{F_A N^2}\right)
 \le\delta_N
 \le C\left(N^{-3}+\frac{m_A^2}{N^2}\right).}\tag{X1}
$$
The constants absorb fixed dimensional scales; this is a two-sided order result, not a leading equivalent or sharp coefficient. In particular on a family with F_A<=C_0 m_A (a nonconcentration condition in fixed units), the two orders match uniformly:
$$
 \delta_N\asymp N^{-3}+m_A^2 N^{-2}. \tag{X2}
$$
Thus the balance in such a family is m_A of order N^{-1/2}; a shrinking or concentrating band need not obey that balance.

**Uniform inputs.** U14 bounds the masses on J above and below. U4's normalized critical fields have bounded H² by cone coercivity uniformly at these masses and fixed positive clearance. Their spring work has a positive lower bound by the same compactness and mean-gap variation proof of U4: a sequence tending to zero work would have a critical limit at a strict target with zero work. Hence M is uniformly bounded away from zero. For the fixed-projection family in U8 choose the free projection space once, including all free modes with eigenvalues <=max J. On its affine-free complement the gap to the next free eigenvalue is uniform. The variance condition controls the relative affine coordinates by spring work, uniformly over J, even on the linear space. Consequently H in U8 has a uniform coercivity constant; the fixed-projection minimizing fields and their multipliers in T1 have uniformly bounded norms. Compactness, feasibility by a constant lift, and coercivity prove continuity of the minimized values and compactness of the minimizing family in the parameters, just as U8 does at one target. The positive work near zero minimized values and the positive margin away from that neighborhood can therefore be chosen uniformly. The proofs of T2–T6 use only these bounds, the fixed interior band and bounded stress; their constants are uniform here. T7 gives a uniform bound on A_b: divide the gap trace estimates by M, sum sqrt(length times variation) and add the finitely many endpoint/exceptional terms using bounded K and trace norms. It also bounds F_A uniformly. U6 follows with uniform constants by its product estimate and U4. These arguments do not apply as e vanishes or sigma approaches either endpoint of the attainable interval.

**Upper bound.** Choose m=floor(eta sqrt(N)) with eta>0 a sufficiently small fixed constant in fixed units. For a uniform B_*>0 with A_b<=B_*, set
$$
 b_0=m_A/m+B_*^2/m^2 .
$$
Keep atoms larger than b_0. Their number is at most B_*/sqrt(b_0)<=m. The residual mass M_0 is at most m_A+B_*sqrt(b_0)<=C(m_A+1/m), and M_0/b_0<=C m. Use the U10 moment partition with length O(1/m), mass <=2b_0 per interval, and at most five nodes per interval. Assign m longitudinal sites to each residual node. Assign the other reserved counts to the kept rows proportionally to sqrt(b_i), rounded down. Each nonempty kept count is at least c N sqrt(b_i)/B_* >= c N/m, eventually; the count fits by choosing eta small enough. The kept U11 squared residual is O(N^-3); its direct diagonal error is bounded by
$$
 C N^{-5}\sum_{\rm kept}b_i^{-3/2}
 \le C N^{-5}b_0^{-2}B_*=O(N^{-3}).
$$
Use U10–U11 for the residual nodes. Their squared norm bounds are C m^-3 b_0 M_0 (since sum p_j²<=2b_0 M_0), and their absolute diagonal errors are bounded by C(m^-4 b_0+m^-3 b_0 M_0+m^-5 M_0). All these are at most C(N^-3+m_A² N^-2), using m_A/m^5 <=(m_A²/m^4+1/m^6)/2. The triangle inequality for squared norms only changes the constant. U8 and its uniform strengthening argument give the desired upper bound. Form convergence required there also follows from the vanishing (H²)' norm and the H² product estimate, not a growing set of separated rows. This proof includes arbitrarily many accumulating atoms and contact at an observed level.

**First lower bound.** On a near-optimal competitor of at most N sites and bounded mass apply U7 once to all sites and use a fixed smooth transverse cutoff equal to one on P and supported strictly inside the overlap. The resulting q_N has zero longitudinal mean at each level, is one at all sites, has |q_N|<=8 and H² norm squared <=C(N³+1). The sign-preserving test u-s V_u(q_N) on the U4 mixture has linear spring pairing
$$
 \mathbb E Q_\mu(u,V_u(q_N))
 =\int\psi\,d\mu\ge MK,
$$
because the optimal spring pairing vanishes by longitudinal mean, and U5 gives the inequality. Its quadratic work is bounded above by C N³ for N>=1 from the H² product bound, bounded fields/masses and the trace theorem. Test s=MK/(C N³) with C large enough, so the obstacle is preserved. U5 gives M delta_N>= (MK)²/(C N³), after infimizing; uniform positive K,M prove the first lower order. Competitors with large excess already satisfy a weaker uniform lower bound.

**Area lower bound.** For m_A>0 use a union of disks around the at most N point sites of radius h, mollified as in C1 of LOGARITHMIC_COUNT_CAPACITY; let chi=1 on the sites, zero at distance >=2h, 0<=chi<=1 with derivatives O(h^-j), j=1,2. Multiply 1-chi by the same transverse cutoff. Then its integral against the competitor is zero. Its integral against mu_* is >=m_A-4pi F_A N h², since the atom contribution is nonnegative and the missing area lies in that union. Choose h²=m_A/(8pi F_A N) for sufficiently large N, so h is within the fixed geometric margins uniformly (m_A/F_A<=Lw). The H² norm of the test is <=C(1+sqrt(N)/h), by the derivative bounds and the union area estimate, valid even for clustered sites. U6 on bounded excess now yields sqrt(delta_N)>=c m_A h/sqrt(N); squaring proves the second lower order in X1. Combining the two bounds by max>=half their sum proves X1. This step does not claim a uniform sharp planar cubature constant as the band disappears.

## 3. Equal spring strengths: arithmetic obstruction and sharp special case

Fix a strict target and a *finite prescribed set of transverse levels*, with continuous optimizer charging all of them at masses b_i>0, i=1,...,r. Take the set to contain two distinct levels so relative affine coordinates are controlled. Set p_i=b_i/K, and define the count-lattice distance in Euclidean norm
$$
 d_n=\min_{\substack{n_i\in\mathbb Z_{\ge0}\\\sum_i n_i=n}}
                 \|(n_i/n)_i-p\| .
$$
This section assumes a simple translated critical orbit and a coercive complementary space as in A1 of ALL_LOAD_PLACEMENT with two or more charged levels. More explicitly the only carrier is the even fundamental sine/cosine pair, all its normalized phases have critical minimizers, and Q_mu* is positive definite with a coercive gap on the carrier complement, including the odd sector and relative affine motions. For A1 the odd lower estimate holds on the linear space, and the two distinct levels exclude the zero tilt. This is precisely what permits use of U8 with that two-dimensional projection; it is not a claim for arbitrary multiplicity.

Write K^{eq}_{n,=}(sigma) for equal individual stiffness with exactly n installations, and K^{eq}_N for at most N. No positive minimum spacing is imposed. There exist c,C>0, depending on the fixed target and levels, such that for large n,
$$
 \boxed{c(n^{-3}+d_n^2)
 \le K^{eq}_{n,=}-K
 \le C(n^{-3}+d_n^2).}\tag{X3}
$$
Consequently
$$
 \boxed{K^{eq}_N-K\asymp\min_{1\le n\le N}(n^{-3}+d_n^2).}\tag{X4}
$$
For the lower bound U6 with smooth transverse tests equal to the indicator of each allowed level gives |K^{eq}_{n,=} n_i/n-b_i|<=C sqrt(delta) for small delta. Subtract the mass excess to deduce ||(n_i/n)-p||<=C sqrt(delta). The sharp U2 lower bound for at most n variable strengths supplies c n^-3. For bounded n strict positive excess follows by compactness and uniqueness U1 (a finite measure of points cannot be longitudinally uniform with positive mass). Large excess is harmless. These arguments justify taking the minimum in X4, even if a few small counts are infeasible.

For the upper bound use the nearest count vector (elementary rounding gives d_n<=sqrt(r)/n, with all counts eventually positive), and equal grids on each level with total masses K n_i/n. At each normalized phase u_a of the critical orbit the longitudinally averaged mass perturbation has zero direct work, because psi_u(y_i)=M at every charged level and the mass changes sum to zero. Its linear dual norm is O(d_n) by the bounded evaluations. The grid error on those masses has direct work O(n^-5) and dual norm O(n^-3/2) by U9–U11, uniformly in phase, as all n_i are proportional to n. Apply U8 on the carrier complement; completing the square costs O(d_n²+n^-3). Proportional strengthening pays this work because the orbit has positive work KM. This preserves the common spring strength exactly. Both comparisons are on the original full cone.

In particular for rational p_i, choose n divisible by a common denominator, with N-n bounded, so d_n=0. More generally if available counts n<=N satisfy n/N->1 and d_n=o(N^-3/2), then a sharp coefficient is
$$
 \boxed{\lim N^3(K^{eq}_N-K)
 =\frac{H_I L^2}{D}K^3\sum_{i=1}^r b_i^{-1}.}\tag{X5}
$$
For the upper bound U9 with masses K n_i/n=b_i+o(n^-3/2) gives the squared dual norm at every normalized critical phase M (H_I L²/D) sum b_i²/n_i³+o(n^-3). The mass-rounding dual error is o(n^-3/2), so its cross term is o(n^-3), and its direct error is identically zero. Increase the total mass proportionally by the coefficient in X5 plus an arbitrarily small positive multiple of n^-3. U8 proves feasibility; the added direct work is M times this excess. The lower bound of U2 §4 with equal weights forces count fractions n_i/n->p_i by U6 and gives the coefficient sum b_i²/p_i³=K³ sum b_i^-1 (if n/N<1 the lower bound is only larger). This supplies matching recovery for unequal rational row masses on this fixed-level simple-orbit class, beyond the equal-row case of D8.

For exactly n installations at any count with n d_n bounded below, X3 instead gives order n^-2. If any p_i is not an integer (here 0<p_i<1), dist(n p_i,Z) cannot tend to zero along all consecutive n: otherwise the differences of successive nearest integers tend to p_i, impossible. There are infinitely many such counts. Thus no unconditional inverse-cube equivalent for the equal-strength, exactly-n problem is valid, even with the fixed finite row class. With at most N, X4 specifies the arithmetic relaxation; X5 does not assert its condition for every irrational vector. If transverse locations can move, mass imbalance can be traded against relocation and the fixed-level lower bound in X3 need not apply. Neither the general equal-strength area recovery nor a minimum-spacing problem is settled by this result.

## 4. Explicit full-field spatial rounding bound at finite count

This estimate is independent of the simple orbit assumption. Define F(mu)=inf_(cone,G=1)(B+S_mu), and F_N(K) as the maximum over at most N sites with total cost K>0, allowing coincident sites (weights then merge). A compatible constant transverse cosine gives the upper stress s_bar=D_s q²/t; it is also valid for checked-contact and rigid designs. The normalization G=1 is used throughout. The energy of minimizing fields is at most s_bar. For one sheet let W_j be its longitudinal Fourier coefficient, k=|j|q, and E_j=int(|W_j''|²+2k²|W_j'|²+k^4|W_j|²) for j!=0, E_0=int|W_0''|². Use length l_j=min(b,1/k) and
$$
 a_j=l_j^{-1/2}/k^2+\sqrt{l_j}/(\sqrt2 k),\quad
 b_j=l_j^{-1/2}/(\sqrt2 k)+\sqrt{l_j}.
$$
These follow from the average-plus-derivative bound for any interval of length l_j containing the observation point: |W_j|<=a_j sqrt(E_j), |W_j'|<=b_j sqrt(E_j). For two points with both periodic longitudinal distance and transverse distance <=h, the difference is bounded by min(2a_j,(k a_j+b_j)h)sqrt(E_j). For the mean remove W_0(0)+yW_0'(0), giving bounds b^{3/2}/sqrt(3) and sqrt(b)h times sqrt(E_0). Parseval and B>=D_s(1-nu) sum ||D²w_i||² give the full gap g=l(y)+v(x,y) with relative affine l and
$$
 R=\sqrt{\frac{2s_{\rm bar}}{L D_s(1-\nu)}
           \left(b^3/3+\sum_{j\ne0}a_j^2\right)},\quad
 V(h)=\sqrt{\frac{2s_{\rm bar}}{L D_s(1-\nu)}
           \left(bh^2+\sum_{j\ne0}\min(2a_j,(k a_j+b_j)h)^2\right)}.
$$
Then ||v||_infty<=R and |v(z)-v(z')|<=V(h). The factor two comes from the two sheets by Cauchy–Schwarz. The series converge absolutely with explicit polynomial tails (for k b>=1, a_j=(1+1/sqrt2)k^-3/2 and b_j=(1+1/sqrt2)k^-1/2). Also V(h)=O(h sqrt(1+|log h|)) in fixed units, by splitting at k=1/h. The estimates use Fourier sums of values, not point evaluation of a slope.

For any positive measure of mass K in the permitted strip, a minimizing field has some observed point with g<=sqrt(s_bar/K). The cone implies l(0)+R,l(o)+R>=0; their affine interpolation at the observed point is at most sqrt(s_bar/K)+2R, and each interpolation weight is >=e/o. Therefore
$$
 0\le g\le U_K=(o/e)(\sqrt{s_{\rm bar}/K}+2R),\qquad
 |g(z)-g(z')|\le V_K(h)=V(h)+(h/e)(\sqrt{s_{\rm bar}/K}+2R).
$$
These same estimates also prove compactness of normalized minimizing sequences; use s_bar+o(1) if necessary, then the limit has energy <=s_bar. They are valid for both arbitrary nonuniform measures and finite measures, regardless of clustering. In particular F(mu) is attained. If nu is obtained by moving mass K by distance at most h (coordinatewise), testing the minimizers for each measure in the other form gives
$$
 \boxed{|F(\mu)-F(\nu)|\le {\cal E}_K(h)=2KU_K V_K(h).}\tag{X6}
$$
The identical two-sided argument for a change of weights at equal mass gives U_K²||mu-nu||_TV, where TV is the sum of absolute weights for discrete differences. More generally for unequal positive masses use the larger U at the smaller mass. The bounds establish continuity of F_N(K) on K>0 and attainment by compactness of the site/weight tuple; extra mass can always be added without reducing first stress. They do not require monotonicity in clearance.

Round arbitrary sites to a prescribed rectangular grid with n_x periodic nodes and n_y transverse nodes including the cuts. Set h=max(L/(2n_x),(o-2e)/(2(n_y-1))) for n_y>=2. The best grid-restricted design at mass K and at most N points loses at most E_K(h) relative to F_N(K), by rounding the sites of a maximizing design, merging coincidences. If n_x n_y<=N the same inequality relative to the continuous optimum holds by rounding the whole measure. The constants and series are explicit and tails can be bounded by integral comparisons to inverse powers. Consequently, for any higher strict stress tau with finite continuous budget K(tau),
$$
 {\cal E}_{K(\tau)}(h)\le\tau-\sigma,\quad n_xn_y\le N
 \quad\Longrightarrow\quad K_N(\sigma)\le K(\tau). \tag{X7}
$$
On compact strict target ranges choose a slightly larger strict range for tau, bound K above/below there and use convexity of K to bound its Lipschitz constant by a secant to a still higher strict target. With n_x,n_y of order sqrt(N) this yields a fully specified error test and a coarse O(N^-1/2 sqrt(log N)) upper budget error on every such compact range without the variance assumption of X1. The order is deliberately weaker than U2/D1, but X6–X7 give an absolute finite-N guarantee once the continuous input budgets are bounded. It is not a sharp remainder after subtracting the U2/D1 leading term.

For equal strengths round the grid masses to integer multiples of K/N, keeping exactly N copies and with total variation error <= K n_x n_y/N by floor and largest remainders. Then the stress loss is at most E_K(h)+U_K²K n_x n_y/N. If copies must be distinct, move the repeated points arbitrarily small distances in the permitted set; X6 preserves every strict margin and gives the same bound on the supremum. Positive minimum distance is a different constraint. Choosing n_x,n_y of order N^(1/3) gives a coarse uniform O(N^-1/3 sqrt(log N)) budget recovery at strict targets by the higher-target method. Thus equal-strength designs converge to the free continuous optimum even for area support, but this bound does not evaluate their sharp leading coefficient.

## 5. Exact finite-count closed-limit optimization and threshold logic

The finite-count question can also be answered by an exact convergent representation with independent upper and lower stress bounds at every fixed finite N,K>0. It includes arbitrary longitudinal and transverse positions, nonuniform positive weights and all plate fields.

For the upper sequence enumerate a dense set of cone-admissible rational Fourier-polynomial trials u_j with G>0, as in U12, and include the compatible constant cosine as a first trial (its G can be kept exact without normalization). For a tuple z_i,k_i with at most N entries (zero weights allowed), sum k_i=K, define
$$
 U_m=\max_{\text{tuples}}\min_{1\le j\le m}
          \frac{B[u_j]+\sum_i k_i g_j(z_i)^2}{G[u_j]}.
$$
These are finite real polynomial optimization problems in the y coordinates, weights, and longitudinal cosine/sine pairs with circle equalities. Energies are analytical Fourier-polynomial integrals; input coefficients may be treated as exact real parameters. For rational/algebraic coefficients the semialgebraic feasibility tests use real quantifier elimination, not a local optimizer. U_m decreases to F_N(K) by compactness of tuples: along maximizers take a subsequence, pass every fixed test, then use density and continuity of the work. The same reasoning yields
$$
 \boxed{K_N(\sigma)=\lim_{m\to\infty}\min_{\text{tuples}}
 \{\textstyle\sum_i k_i:
       \sum_i k_i g_j(z_i)^2\ge \sigma G[u_j]-B[u_j],
        \ j\le m\}.}\tag{X8}
$$
The minima are nondecreasing, with empty infimum infinity; if they are bounded, extract a compact sequence at bounded mass and pass to every trial. This proves the extended-real identity also at a threshold, without requiring strict feasibility at that count. For equal strengths enumerate counts n<=N and set k_i=K/n. For exact distinct positions without a minimum separation the infimum in this representation is over the closure; a strict feasible margin permits perturbations, but equality at a limiting coalescence must be handled separately.

For lower stress bounds enumerate a countable dense set of site/weight tuples at mass K (rational coordinate and proportion grids in fixed units, including the permitted endpoints). For a fixed tuple retain the full plate energy space but relax contact to nested finite point sets dense in the whole closed overlap, including one point at each physical boundary from the first stage. Denote the checked first stress by F_m^check. For a minimizing sequence B and sampled spring work are bounded by the compatible trial; subtract affine fields, use the two boundary checks to bound the relative affine line from below at both ends and the observed work at some interior site to bound it from above. This is the same affine estimate as X6, with absolute value at the interior sample. Then weak H² and strong H¹, uniform gap convergence give a fully nonnegative normalized limit. Thus F_m^check increases to the actual stress of the tuple. No point slope is sampled. Each finite contact test has an exact finite Green-matrix reduction:
- Choose the free spectral carrier containing all free modes at or below s_bar, plus relative affine modes. This finite subspace is orthogonal for Q_s to its stable complement F, uniformly coercive in the affine-free bending norm for 0<=s<=s_bar.
- At prescribed s form the stable Green Gram matrix of the finitely many connector and contact evaluations in Q_s|F. Orthogonal projection onto the span of their Riesz representers preserves all those values, reduces the stable energy, and leaves Q_s cross work with the carrier zero.
- The resulting stability test is nonnegativity of a finite quadratic form on a polyhedral cone: variables are the carrier coordinates and Riesz coefficients, the finite contact inequalities are linear, and the purchased work is an explicit positive quadratic. Singular Gram matrices cause no problem because spanning coefficients need not be unique. Nonnegativity is a finite real algebraic test, including equality directions. Green entries use the analytical transverse transfers and convergent Fourier tails of the stable inverse, plus the explicit mean block. They are not FE stiffness matrices. Exact real-coefficient formula does not guarantee that floating interval tests terminate at every equality.

Take L_m=max of the checked stresses at stage m for the first m dense tuples. This increases to F_N(K), since continuity X6 (including weight variations) gives density for the true optimum, and each fixed tuple has convergence. Together,
$$
 \boxed{L_m\uparrow F_N(K),\qquad U_m\downarrow F_N(K).}\tag{X9}
$$
One can combine spatial rounding error X6 with the checked lower tests on a finite grid. Every strict stress comparison is eventually certified in X9 with exact coefficient evaluations; the equality case need not terminate. The finite-dimensional reductions and estimates are derived here; the growing sequences have not been executed for the reference branch.

There is a useful finite-count ceiling identity. For a fixed rigid site tuple, putting a positive common weight tending to infinity on each site increases its stress to its rigid constrained stress by the same compactness argument (sample values tend to zero). Taking the supremum over tuples and over weights in either order gives Sigma_N=sup_{K>0}F_N(K). Thus sigma<Sigma_N implies finite feasibility, sigma>Sigma_N implies impossibility, and equality requires X8 or a separate endpoint theorem. No attainment of the supremum over rigid tuples is presumed. The elastic F_N has a compact maximization at fixed finite positive budget, but this does not establish continuity of the rigid value at colliding sites.

## 6. Two critical equalities are intrinsically path dependent

The leading equality in H8 is insufficient to determine eventual finite feasibility; one can strengthen that observation to a rigorous negative conclusion about any path-independent equality classification. Fix sigma_E<sigma<sigma_C and choose positive ratios rho_j^-<rho_c<rho_j^+ converging to rho_c. For each fixed ratio use eps=h exp(-n rho_j^±), n->infinity. H2/H8 guarantee finite feasibility eventually on the minus branch, and failure even of rigid arrays eventually on the plus branch. Choose an increasing integer n_j sufficiently large for both strict comparisons (and eps tending to zero). Both resulting sequences have the same limiting ratio rho_c, but one has finite feasibility at every chosen stage and the other does not. On the feasible branch the scaled cost still diverges by H8. This proof uses an iterated diagonal choice, not an unproved uniform error. It does not answer a specified exact equality schedule rho_n=rho_c.

Exactly the same diagonal argument using M1–M3 at fixed positive clearance works for lambda_N=Delta/(S d)->C_Y(infinity). For any fixed lambda>C_Y(infinity) a finite scaled purchase works eventually (choose w with C_Y(w)<lambda). For lambda<C_Y(infinity) even rigid layouts fail eventually. Approach the constant from the two strict sides and choose large counts for each. The two equality-limit paths give opposite finite-feasibility outcomes, while M3 still forces divergence of scaled budgets along the feasible one. This does not evaluate either C_Y(infinity), classify the cell optimizer or decide a schedule with lambda_N identically equal to that constant.

A further point about subleading expansions: H9 has positive leading coefficient. An expansion N_min=a_1 log(L/eps)+a_2 log log(L/eps)+a_3+o(1) with a fixed real a_3 for *all* real eps tending to zero is impossible, even if the log-log coefficient exists: the right side without its remainder is continuous, eventually strictly increasing without bound as log(L/eps) increases, and equals half-integers along a sequence; N_min is integer. One must formulate a rounded law, a bounded oscillatory term, or subsequential/asymptotic envelope statements. H9 alone does not supply the log-log coefficient or an O(1) remainder. These observations rule out two unjustified universal refinements rather than pretending to determine the finer threshold.

## 7. Closure ledger for the overlapping-plate manuscript

| Previous open question | New result and remaining limitation |
|---|---|
| Reference area sign, first loss and full support sequence | F18 enlarges the strict two-row intervals, not a sign determination in the residual intervals. Both C17 and exact first transition remain open. |
| Uniform row/area crossover | X1–X2 provide uniform order under stated compactness/nonconcentration conditions; sharp mixed coefficient and shrinking-band concentration remain open. |
| Finite-ratio near-ceiling C_P,C_R | Exact X8–X9 for the finite physical problem; equality-limit feasibility is path dependent. The universal cell optimizer and exact constants remain open. |
| Logarithmic count threshold | Equality-limit paths can have opposite feasibility, and unrounded constant-plus-o(1) expansions cannot hold globally. A prescribed exact-equality schedule and subleading threshold remain open. |
| Contact-check finite-pitch | U48,U56–U58 already give closed convergent coefficients and partial elementary intervals; no new optimizer or threshold obtained here. X9 treats prescribed finite contact tests, not the optimized check cost. |
| Identical spring strengths | X3–X5 solve the fixed finite-level simple-orbit arithmetic order and sharp commensurate recovery; X6–X7 give general convergence. Free relocation and sharp area recovery remain open. |
| Finite counts and engineering error | X6–X9 give absolute spatial/weight error and two-sided convergent exact stress, extended-real budget limits. Sharp remainder after subtraction of a leading term and computed full-reference certificates still open. |
| Independent validation | Directed F18 arithmetic executed. Inherited proofs, external Gaussian theorem, full contact branches, full FE, physical validation and literature priority not independently verified here. |

No project-wide completion or proof of all previous conjectures is claimed. All new analytical arguments retain the full cone and use the previously stated hypotheses of their cited results. They require independent review before being treated as publication-grade guarantees.

## Follow-up: finite-pitch certificate

U59 in [FINITE_PITCH_CONTACT.md](FINITE_PITCH_CONTACT.md) extends the elementary global formula to r<=8 exp(-1.69) using the exact exterior logarithmic deficit. The 1244-box rational check was executed; smaller c endpoint attempts did not certify the full inequality. The actual transition and optimizer beyond this range remain open. This updates the finite-pitch row of the closure ledger.

## Sharp separated crossover continuation

[X10](SEPARATED_CROSSOVER.md) upgrades X1–X2 to a sharp algebraic allocation law at sqrt(N) m_A -> lambda for a finite fixed row list, separated uniformly converging nonconcentrating normalized diffuse profiles, a simple translated critical orbit and a uniformly coercive complement. It does not cover moving attachment, concentrating bands or fixed-mixed subleading terms. The T8 integrated alias and separated high-frequency inverse localization are used to avoid an uncontrolled leading error.


## 8. Equal strengths at free locations: the finite-row arithmetic law (X11–X13)

This continuation removes the fixed-location restriction in X3–X5 when the continuous optimum has finitely many distinct positive row masses and no diffuse part. Keep the full original allowed interval, fixed strict target and clearance, and the simple translated critical orbit/coercive complementary form of §3. Assume only that the unique global continuous optimum is $\beta=\sum_{i=1}^r b_i\delta_{y_i}$, $0<b_i$, $r\ge2$, on a finite set of distinct levels. No strict curvature, exposure gap away from those levels, or separation of contact from the springs is required for the order result. Let $K=\sum b_i$, $p_i=b_i/K$, and use exactly the lattice distance $d_n$ of §3. The variables of the competing discrete problem are completely free within the permitted strip (including every longitudinal position). For exactly $n$ identical-strength installations and for at most $N$, respectively, one has
$$
 \boxed{
 K^{=,\mathrm{free}}_{n,=}-K\asymp n^{-3}+d_n^2,\qquad
 K^{=,\mathrm{free}}_N-K\asymp
 \min_{1\le n\le N}(n^{-3}+d_n^2).
 }\tag{X11}
$$
Constants depend on the fixed target, distinct levels and model. Count every installation; the upper constructions need no repeated sites. Consequently X5's sharp coefficient, whenever its count-approximation hypothesis holds, also holds in the unrestricted free-position problem.

**Why motion cannot eliminate mass arithmetic.** Partition the transverse interval into $r$ measurable basins $I_i$, each containing a disjoint relative neighborhood of $y_i$. Choose smooth transverse cutoffs $\varphi_i$, equal to the indicator of $I_i$ on smaller neighborhoods of **all** charged levels. Choose another nonnegative smooth cutoff $\chi$, zero at every charged level and equal to one outside those smaller neighborhoods, such that $|1_{I_i}-\varphi_i|\le\chi$ on the permitted interval (the cutoffs can transition outside the smaller neighborhoods). Use a smooth extension supported in the physical overlap if needed. U6 applied to $\varphi_i,\chi$, for any feasible competitor of bounded small excess $\delta$, gives
$$
 |\int\varphi_i d\mu-b_i|\le C\sqrt\delta,\qquad
 \int\chi d\mu\le C\sqrt\delta .
$$
Here the functions are independent of x and we identify the transverse marginal of the discrete measure in the integrals. It follows that $|\mu(\mathbb T_L\times I_i)-b_i|\le C\sqrt\delta$, regardless of how sites move inside or between the basins, including any accumulation near a row or uncharged exposure maximum. With identical weights $\mu(\mathbb T_L\times I_i)=(K+\delta)n_i/n$ for integer counts summing to $n$. Subtract the total excess, divide by $K$ and use the definition of $d_n$. Thus $d_n^2\le C\delta$. U2 supplies the independent $c n^{-3}$ lower bound for *all* layouts. For bounded n the strict positive excess follows as in X3 by compactness/uniqueness. The upper bound uses the fixed-level construction of X3 at the actual globally optimal row levels, now an admissible competitor for the free-location problem. This proves both assertions of X11. The sharper upper bound in X5 applies with those same grids, and D8 already gives the sharp lower coefficient with arbitrary free locations. Hence the former caveat about possible elimination of the arithmetic obstruction by transverse relocation in X3 does not apply to a fixed finite pure-row optimum. This does not cover a moving count-dependent row list or a diffuse component, which can absorb rounding mass.

**Actual reference consequence.** In either certified F18 two-row interval, $p=(1/2,1/2)$ by reflection and uniqueness. Under A1 the odd sector and the relative tilt are strictly controlled by the two distinct rows, so the simple-orbit/coercive-complement assumptions are valid. Exactly $n$ identical springs obey
$$
 \boxed{\begin{aligned}
 n\ {\rm even}:&\quad n^3(K^{=,\mathrm{free}}_{n,=}-K)\longrightarrow
       4H_I L^2K^2/D,\\
 n\ {\rm odd}:&\quad K^{=,\mathrm{free}}_{n,=}-K\asymp n^{-2},\\
 &\lim_{N\to\infty}N^3(K_N^{=,\mathrm{free}}-K)=4H_I L^2K^2/D .
 \end{aligned}}\tag{X12}
$$
Indeed for odd n the squared Euclidean distance to the two-count lattice is $1/(2n^2)$; for even n it is zero. With at most N omit one installation when N is odd. All limits fix the strict target first. This is a genuine change of the cost exponent without a change of the optimal continuous support or of the allowed physical locations. It does not claim the sharp odd-count prefactor. More generally for rational p let q be the smallest common positive denominator of its components. If q does not divide n, the distance is at least $1/(qn)$, so the exactly-n order is inverse square; if q divides n, X5 gives the sharp inverse-cube coefficient (on this subsequence). With at most N a suitable multiple of q is available within q of N.

**Noncommensurate counts.** The following statements distinguish two different possibilities even with fixed finite pure-row support:
1. If $q_0 p_i=A_i+B_i\theta$ for integers $A_i,B_i$, $q_0>0$, irrational $\theta$, $\sum A_i=q_0,\sum B_i=0$, then along a subsequence the inverse-cube coefficient is attained for the at-most-N free problem. For each convergent a/q of theta choose $N=n=q_0q$, $n_i=q A_i+B_i a$. These are eventually positive integers of sum n, and $d_n=O(q^{-2})=o(n^{-3/2})$ by the elementary convergent error $|\theta-a/q|<q^{-2}$. This gives the sharp liminf by the upper proof of X5 and D8.
2. If theta has bounded partial quotients, the full limit in X5 holds for this rank-one family. In fact it suffices to have convergent denominators $q(N)$ with $\sqrt N\ll q(N)\ll N$. For bounded partial quotients choose the first denominator at least $N^{3/4}$; it is $O(N^{3/4})$. In the block of q consecutive integers m ending at $\lfloor N/q_0\rfloor$, the residues of m theta are within $q|\theta-a/q|$ of an equally spaced translated q-grid: use the common starting phase and the rational increments for the remaining q-1 terms. One therefore finds $\|m\theta\|_{\mathbb R/\mathbb Z}\le3/(2q)$. Let $n=q_0m$ and $n_i=m A_i+B_i\,\operatorname{round}(m\theta)$. This gives $n/N\to1$ and $d_n=O(1/(Nq))=o(N^{-3/2})$, as required.
3. In contrast, suppose any component $p_i$ is irrational and has convergent denominators $q_j$ with $q_{j+1}/q_j^2$ unbounded (take a subsequence tending to infinity). Then
$$
 \boxed{\limsup_{N\to\infty}N^3(K_N^{=,\mathrm{free}}-K)=+\infty.}\tag{X13}
$$
For proof put $\varepsilon_j=|p_i-a_j/q_j|$ and $N_j=\lfloor1/(2q_j\varepsilon_j)\rfloor$. For every integer $1\le n\le N_j$, the rational residue $n a_j/q_j$ has distance either zero or at least $1/q_j$ from any integer; its displacement $n\varepsilon_j\le1/(2q_j)$. Thus $\|n p_i\|_{\mathbb R/\mathbb Z}\ge n\varepsilon_j$ for either error sign, so $d_n\ge\varepsilon_j$ for *all* these counts. X11 implies $N_j^3(K_{N_j}^{=,\mathrm{free}}-K)\ge c N_j^3\varepsilon_j^2\sim c N_j/(4q_j^2)$. Since $|\varepsilon_j|<1/(q_j q_{j+1})$, $N_j\ge q_{j+1}/2-1$ and this tends to infinity on the chosen subsequence. This proof does not require the other components to have the same approximants. In a rank-one family satisfying item 1 and this condition on a component, the sharp finite liminf and infinite limsup coexist. These are implications for such mass ratios, not a claim that the particular irrational ratios occur for the original symmetric two-row benchmarks.

For completeness the elementary continued-fraction facts used above follow from the recurrence $q_{j+1}=a_{j+1}q_j+q_{j-1}$ (with positive integer partial quotient $a_{j+1}$) and the determinant identity of successive convergents, giving coprime numerator/denominator and $|\theta-a_j/q_j|<1/(q_j q_{j+1})$. With bounded partial quotients consecutive denominators have bounded ratio. No external number-theoretic asymptotic is required. Arbitrary higher-rank irrational vectors still have the exact order characterization X11, not an unconditional universal inverse-cube coefficient.

**Optional explicit bracket at odd count for the two reference rows.** At a fixed F18 strict-exposure target take the normalized even critical orbit $u$ with $G=1$, $g=Cu$, $\psi=M$ on both rows. Let $H$ be the installed form on the coercive complement as in X3, and define
$$
 \ell_u(v)=\langle g Cv\rangle_{e}-\langle g Cv\rangle_{o-e}.
$$
Its squared $H^{-1}$ norm is independent of phase by longitudinal invariance. Choose a smooth real transverse function q equal to +1 in a neighborhood of the left cut, -1 near the right cut, odd about the midpoint and compactly supported in the physical overlap. Use the multiplicative variation $V_u(q)$ of U6, which is in the odd complementary sector. Set $E_q=Q_{\mu_*}[V_u(q)]>0$. Then
$$
 \frac{M K^2}{E_q}\le
 \liminf_{\substack{n\to\infty\\ n\ {\rm odd}}}
 n^2(K^{=,\mathrm{free}}_{n,=}-K)
 \le \limsup_{\substack{n\to\infty\\ n\ {\rm odd}}}
 n^2(K^{=,\mathrm{free}}_{n,=}-K)
 \le\frac{K^2}{4M}\|\ell_u\|_{H^{-1}}^2 .
$$
For the lower bound X11 permits restriction to bounded n² excess. By strict exposure U5 bounds the mass outside the two chosen cut neighborhoods by $C\delta=O(n^{-2})$. Each site has weight $(K+\delta)/n$, so eventually none is outside. Since q is constant in the neighborhoods and $\int(M-\psi)d\mu\le M\delta$, the orbit-averaged pairing of the competitor with $V_u(q)$ differs from $M(K+\delta)(n_1-n_2)/n$ by $O(\delta)$. The corresponding continuous first variation vanishes by both feasible signs. The integer difference is odd and nonzero. Weak measure convergence gives convergence of the averaged quadratic term to $E_q$ (translation invariance makes the limiting energy independent of phase). Apply the two-sign multiplicative variation with scalar amplitude of order $1/n$, or optimize the scalar using that the pairing is O(1/n) by U6. Divide the resulting inequality by M to obtain the lower bound. Positivity of $E_q$ follows from the odd gap and the nonzero variation on the charged rows. For the upper bound place $(n-1)/2,(n+1)/2$ grid sites on the two cuts with identical strengths $K/n$. The direct continuous mass error at the critical orbit is zero and the leading dual error is $(K/(2n))\ell_u$ up to sign. The row grid error has norm $O(n^{-3/2})$ and direct work $O(n^{-5})$ by U9. U8 and proportional strengthening give the upper bound. Both coefficients are consistent since $\ell_u(V_u(q))=2M$ and the inverse-norm Cauchy inequality gives $\|\ell_u\|^2\ge4M^2/E_q$. These are analytical bracket expressions, not a claim of a matching coefficient; contact may restrict the sharp response.

The [small arithmetic check](../verification/analytical_validation/equal_count_arithmetic_checks.py) verifies parity, the rational-approximant separation inequality on small exact rational examples and the rank-one count identity. [Output](../verification/analytical_validation/equal_count_arithmetic_checks_results.txt). It does not solve a new contact field or evaluate the odd prefactor. X11–X13 do not determine the pure-row support outside the previously certified reference range.


## 9. Separating bias from discretization at exactly odd count (X14–X16)

Fix a strict target, positive clearance, A1, and the unique globally optimal symmetric extreme pair of total mass K. Assume strict exposure off the cuts and strictly negative inward exposure slopes, as follows from strict F15/F18/F19. Retain the full plate cone, arbitrary permitted locations, exactly n equal individual spring strengths, no positive minimum spacing. Let K_b(theta) denote the least total continuous purchase with the two uniform extreme rows carrying fractions (1+theta)/2,(1-theta)/2, |theta|<1. Let theta_n=0 for even n and theta_n=1/n for odd n. Then
$$
 \boxed{K^{=,\mathrm{free}}_{n,=}
 =K_b(\theta_n)+\frac{4H_I L^2K^2}{D_r n^3}+o(n^{-3}),
 \qquad H_I=\frac{\zeta(3)}{16\pi^3}.}\tag{X14}
$$
Every feasible design within O(n^-3) of K_b(theta_n) eventually has nearest balanced integer counts, differing by one for odd n, and every site is at inward transverse distance O(n^-2) from its assigned cut. This is the sharp residual after subtracting the *actual continuous bias price*; it is not an assertion that its quadratic coefficient at zero exists.

### 9.1. Continuous bias price and its sensitivity

The two positive row masses have the same invisible ceiling, so K_b is finite. Reflection gives evenness and K_b(0)=K. Componentwise domination gives K<=K_b(theta)<=K/(1-|theta|) and local Lipschitz continuity by comparing the positive ratio vectors in both directions. At its optimal mass the first stress is the target by compactness and continuity, and normalized critical fields have positive installed work by U §2. A1 at the symmetric optimum gives coercivity on the full complement of the even free fundamental sine/cosine carrier pair (including the odd sector and the relative affine coordinates). This coercivity persists uniformly near (K,0) by the bounded row traces. Use this carrier in U8, whose proof only needs coercivity on its complement. The fixed-carrier minimum is strictly convex, all nonzero carrier phases equivalent by longitudinal invariance of the biased uniform rows. A zero-carrier nonzero field cannot be critical. Thus biased critical fields form a single translated orbit; no odd component or contact constraint is removed from the solution.

At the symmetric optimum the pure imbalance has zero direct work on the critical orbit and complementary dual norm O(|theta|). Complete the square as in U8, then pay O(theta²) by proportional strengthening. Thus K_b(theta)-K=O(theta²). For two nearby parameters sum the two strong convexity inequalities at the two fixed-carrier minimizers; form changes are O(|theta'-theta|+|K_b(theta')-K_b(theta)|), as in A29. Their H² difference is O(|theta'-theta|) by domination Lipschitz continuity. After normalizing G=1 the same holds, since the prescribed carrier is nonzero. The Hilbert-valued one-dimensional trace bounds for g and g_y in L²_x yield local Lipschitz dependence of psi_theta=<g_theta²> in C¹(P). In particular both inward slopes remain strictly negative on fixed disjoint cut collars. Write M_theta=(1+theta)psi_theta(e)/2+(1-theta)psi_theta(o-e)/2>0. The zero minima at two nearby parameters, tested at each other's fixed-carrier fields, squeeze the first-order difference of the mass and bias (the field differences are O(|theta'-theta|)); dividing by the positive mass derivative yields the exact envelope
$$
 \boxed{K_b'(\theta)=
 \frac{K_b(\theta)}{2M_\theta}
 [\psi_\theta(o-e)-\psi_\theta(e)].}\tag{X15}
$$
Normalization cancels. In particular K_b is locally C^{1,1}, even, and K_b'(0)=0. These facts alone do not imply existence of the quadratic coefficient.

For a quantitative strict comparison take 0<=theta<theta' near zero. Testing the reflected critical field at its own biased price shows psi_theta(e)<=psi_theta(o-e) (at zero equality). Choose a smooth q supported in the overlap equal to +1 and -1 near the two respective cuts. Let V=V_{u_theta}(q) be the U6 multiplicative gap variation. Both signs of small amplitude preserve the cone, hence Q(u_theta,V)=0 at its own price. At the same total mass K_b(theta) and new bias theta' the direct work change is (theta'-theta)K_b(theta)(psi_theta(e)-psi_theta(o-e))/2<=0, whereas the linear pairing change on V is (theta'-theta)K_b(theta)(psi_theta(e)+psi_theta(o-e))/2>=c_1(theta'-theta). All quadratic work of V is bounded above uniformly. The feasible trial u_theta-c_2(theta'-theta)V, with a sufficiently small fixed c_2>0, has energy at most -c_3(theta'-theta)². Its work per unit total purchase is uniformly bounded. Raising mass to a feasible design proves
$$
 \boxed{K_b(\theta')-K_b(\theta)\ge c_4(\theta'-\theta)^2.}\tag{X16}
$$
The argument also proves the lower derivative order: compare theta and -theta at the identical critical mass, now with the opposite sign of V. The direct energy is K_b(theta)theta[psi_theta(o-e)-psi_theta(e)], which must pay the negative optimized quadratic gain at least c theta². Thus psi_theta(o-e)-psi_theta(e)>=c theta for theta>0, and X15 and C^{1,1} give c theta<=K_b'(theta)<=C theta. This still does not settle the limit of K_b'(theta)/theta.

### 9.2. Upper recovery and necessary nearest integer counts

Choose the nearest integer counts n_i, summing to n. On each cut place its uniform grid with common individual stiffness K_b(theta_n)/n. The exact continuous mass on row i is b_(i,n)=K_b(theta_n)n_i/n. The high-frequency U9 estimate is uniform along the vanishing bias: the complement gap is uniform, levels remain fixed/separated, stress and mass bounded, and critical fields converge strongly in H² with uniform T1–T3 bounds. For the latter estimates the pressure mass is bounded by the mean-opening test, and the same local kernel proof applies to the two unequal weights. These are the compactness and separated inverse inputs of U9. Thus direct error is O(n^-5) by T5 and the leading squared dual error is
$$
 (H_I L^2/D_r)\sum_{i=1}^2 b_{i,n}^2\,\psi_{\theta_n}(y_i)/n_i^3+o(n^{-3}).
$$
Divide by M_theta_n->M to pay the correction using U8. As n_i/n->1/2 the scaled coefficient is 4H_I L² K²/D_r. A common increase by this mass plus any fixed positive multiple of n^-3 proves the upper bound of X14, preserving equal individual strengths. At fixed carrier phase the same work ratio is obtained, because the G normalization cancels.

For any near-optimal layout the upper bound gives O(n^-2) excess over K. Symmetric U5 excludes sites outside the two fixed collars eventually: the total mass there is O(n^-2) by strict exposure on the compact remainder, but each site has mass at least K/n. U6 and smooth cutoffs constant near the respective cuts then give the actual signed count imbalance |theta|=O(n^-1). Evaluate the biased critical field u_theta against this competitor and average over phase. Its exposure decreases inward on each collar, so replacing each observation by its assigned cut only increases averaged work. If the competitor has mass K', its averaged target form is at most (K'-K_b(theta))M_theta. Nonnegativity gives K'>=K_b(theta). If |theta|>=theta_n+2/n, X16 and reflection give a price excess above K_b(theta_n) of at least 4c_4/n². This contradicts the O(n^-3) upper gap for every sequence within that accuracy of the biased base. Thus nearest integer counts are necessary, not just their limiting fractions.

### 9.3. Sharp residual lower bound with free relocation

By reflection assume the actual nearest bias theta=theta_n. Write delta_b=K'-K_b(theta_n)=O(n^-3). The averaged biased critical test gives the exact identity/inequality
$$
 0\le \mathbb E Q_\mu[u_\theta]=M_\theta\delta_b-
 \sum_i\int_{\mathrm{collar}\ i}
 [\psi_\theta(y_i)-\psi_\theta(y)]\,d\mu .
$$
The bracket is bounded below by a fixed positive multiple of inward distance, by the strict cut slopes and C¹ convergence. Each site has strength at least K/n, so every inward displacement is O(n delta_b)=O(n^-2).

Use U7 independently at the sites of each collar and multiply its zero-longitudinal-mean interpolant by a smooth transverse cutoff supported in a disjoint fixed tube about that cut and equal to one near it. Eventually all selected sites lie there. Apply the multiplicative trial u_theta-n^-3 sum_i s_i V_{u_theta}(q_i), with fixed nonnegative s_i, to every translated phase. This preserves the cone since the interpolants are uniformly bounded. The continuous first variation vanishes. The averaged linear pairing on each collar tends to M K/2 (before multiplying by n^-3): the interpolant is one at every site of that collar and zero at the other sites, and psi_theta->psi_0 uniformly. The quadratic bound of U §4 is uniform by T2 and T3; cross works vanish by disjoint supports. Its leading term is D_r int psi_theta |D²q_i|², at most D_r(M+o_tube(1))n_i³/(H_I L²)+o(n³). The small tube error allows the portion outside P; shrink tubes after the count limit. The remaining products and cutoff terms have the O_tube(n^{5/2}+1) bound from U §4. Dividing by M, passing to the limit and shrinking the tubes gives
$$
 \liminf n^3\delta_b\ge
 \sum_{i=1}^2 \left(2s_i K/2-\frac{D_r s_i^2}{8H_I L^2}\right).
$$
Independent scalar maximizations give 4H_I L² K²/D_r, proving X14 by the upper bound. The same argument uses approximate infimizers if a minimum is not attained. Repeated sites can be counted separately in the lower test, and upper grids are distinct.

### 9.4. Exact closed-limit evaluation of the bias and remaining problem

At fixed small theta and trial mass k near K use the even free pair as carrier but retain its full complement, including odd modes. At fixed carrier phase write the target form c+2l(v)+H[v], with H the installed coercive complementary form. Shift by H^-1 l to give c-||l||_(H^-1)^2+||w||_H². With finite contact constraints on w, use the Green Gram matrix of the relative gap evaluations, including the unequal uniform row works in H. Projection onto their Riesz span reduces the norm with no change of constraints. A5's finite convex quadratic dual applies without free-affine balance since both relative affine coordinates are controlled in H. The coefficients are analytical projected transfer inverses and convergent Fourier sums including the zero-mode affine block. The finite minima increase to the true minimum by coercivity and dense contact tests, and repaired checked minimizers give upper trials using uniform trace continuity and a vanishing constant opening. The zero of that minimum in total mass is locally unique by positive installed work, and gives K_b(theta). X15 also gives its exact integral sensitivity. No contact topology or plate FE approximation is assumed. The growing Green programs and the quadratic bias limit at zero have not been evaluated. X14 is a sharp residual with exact closed-limit subtraction; it is not a two-term power expansion with an evaluated odd leading coefficient. All limits fix the target first. General mixed equal-strength recovery, a moving near-ceiling bias and the remaining reference C17 sign are outside this result.


## 10. Exact quadratic bias coefficient: radial directions and curvature of contact (X17–X20)

Retain the fixed strict target, symmetric optimal extreme pair, strict cut exposure/slopes and full coercive complement of X14. Let E be that complement of the even free carrier pair, H the restriction to E of the installed symmetric form A=Q+K S_0, with no half factors. Fix the critical phase and normalize u by G[u]=1. For any two fields define
$$
 S_0(w,v)=\tfrac12\{\langle Cw\,Cv\rangle_e+
                         \langle Cw\,Cv\rangle_{o-e}\},\quad
 S_1(w,v)=\tfrac12\{\langle Cw\,Cv\rangle_e-
                         \langle Cw\,Cv\rangle_{o-e}\}.
$$
Thus the biased form is Q+k(S_0+theta S_1); at u, S_0[u]=M>0 and S_1[u]=0. Write ell(v)=2S_1(u,v), the difference functional of §8. Use the fixed carrier phase normalization throughout the bias expansion, so all changes of u lie in E. The relative affine coordinates remain in E. A smooth gap-zero field with any prescribed even-carrier projection exists in the reference: the two equal sheet cosines constant across the width have nonzero projection onto the positive even free shape, and their sine translates give the second coordinate. This permits removal of an unwanted projection from a gap-preserving lift below.

### 10.1. General bounds and the exact critical-cone criterion

Let Z={Cu=0} on the full closed overlap and define the closed critical cone
$$
 {\cal C}=\{v\in E:Cv\ge0\text{ on }Z,\ A(u,v)=0\}.
$$
The first condition is exactly the tangent cone to the fixed-carrier feasible set: necessity follows by continuity of the evaluation maps; for sufficiency add an arbitrarily small constant relative opening to v. Its gap becomes positive near Z by compactness, so u plus sufficiently small positive multiple of the modified direction is feasible on the whole overlap. Let R_0 be the radial zero-work directions, namely v in E with A(u,v)=0 and u+s v feasible for some s>0. Their norm closure C_rad is a closed convex cone contained in C. In all cases the sharp bounds are
$$
 \boxed{
 \frac{\|P_{{\cal C}_{\rm rad}}^H(-K H^{-1}\ell/2)\|_H^2}{M}
 \le\liminf_{\theta\downarrow0}\frac{K_b(\theta)-K}{\theta^2}
 \le\limsup_{\theta\downarrow0}\frac{K_b(\theta)-K}{\theta^2}
 \le\frac{\|P_{\cal C}^H(-K H^{-1}\ell/2)\|_H^2}{M}.}\tag{X17}
$$
P denotes projection in the indicated Hilbert norm and H^{-1}ell its Riesz representative in E. In particular if C_rad=C, or just if the upper projected vector belongs to C_rad, the quadratic coefficient exists and is the common value. This is a critical-cone projection, not the unconstrained complementary inverse.

**Proof.** By X15 and strong convexity at fixed carrier, at the exact critical price K_b(theta) the biased critical field has form u+theta v_theta, with v_theta bounded in E. Indeed its fixed-carrier H² difference is O(theta), and the price difference delta=K_b(theta)-K is O(theta²). Expansion of the polarized quadratic form, uniformly on bounded v, gives
$$
 \theta^{-2}Q_{K_b(\theta),\theta}[u+\theta v]
 =2 A(u,v)/\theta+H[v]+K\ell(v)+M\delta/\theta^2+O(\theta).
$$
For v=v_theta the left side is zero, A(u,v_theta)>=0 since A is nonnegative on the cone and A[u]=0, and the other terms are bounded. Hence A(u,v_theta)=O(theta). A weak limit is in C by uniform gap convergence and the normal identity. Weak lower semicontinuity of H and continuity of ell give the upper bound in X17 along any subsequence realizing the limsup. For every v in R_0, the left side for u+theta v is nonnegative by feasibility at the biased price, and the first term vanishes; this gives the lower bound after taking the supremum over R_0 and its closure. Completing the square and the projection identity onto a closed convex cone (the residual is orthogonal to the projected vector by variation along its ray) give the two norms in X17. Evenness of K_b extends a one-sided quadratic limit to both signs. Positivity is also guaranteed by X16; the simple multiplicative odd direction of §8 gives the positive lower bound there. This proof does not assert that C is polyhedric for the H² obstacle.

The normal A(u,v) has a positive measure representation on Z. For the full energy space the inequality A(u,v)>=0 holds for every nonnegative-gap direction v by cone addition; for Cv=0 both signs show equality. Test a unit relative opening r and use v+||Cv||_infty r and -v+||Cv||_infty r to bound |A(u,v)| by A(u,r)||Cv||_infty. Thus the functional on the gap range extends to continuous functions with the same norm and value on the constant one, so the extension is positive. Riesz representation yields a finite positive p with A(u,v)=int Cv dp; A[u]=0 and g>=0 imply support in Z. Equivalently use the already proved contact normal identity of CONTACT_AFFINE. No point slope of a two-dimensional H² field is an observation.

### 10.2. Exact coefficient when contact is confined to regular edge intervals (X18)

Suppose the *whole* zero set Z consists of finitely many closed intervals on the two physical overlap edges. Merge touching intervals. Require support p=Z, not merely containment, and a uniform positive inward derivative bound near these intervals (it suffices that g(x,y_edge+r)>=g(x,y_edge)+c r locally for c>0 in inward coordinates). These are exactly the near-onset type of contact in SHARP_CONTACT_SAMPLING §1 with P18 positivity. Pressure can be unbounded or singular at a tip. Then the critical cone is the linear subspace
$$
 E_Z=\{v\in E:Cv=0\text{ on every contact interval}\}.
$$
Indeed Cv>=0 on Z and zero positive-measure normal work imply Cv=0 on its support by continuity. Moreover the radial closure equals E_Z. Here is the density argument, including contact tips.

On each physical edge, the relative trace of v is in H^(3/2) of the longitudinal circle, and is zero on the closed intervals of Z on that edge. Functions in this trace space supported in the complement of those intervals can be approximated in H^(3/2) by smooth functions whose supports have positive distance from the intervals. For a proof partition with smooth cutoffs into the finitely many closed gaps between intervals, using a periodic seam in an interval; each piece, extended by zero, already belongs to H^(3/2)(R) since the original trace was zero on the intervening open intervals. Compress its support strictly into the gap by a small affine dilation about its midpoint. Translations and dilations tend strongly to identity in H^(3/2) by Fourier approximation. Then mollify at smaller distance. The case of a whole contact edge has trace identically zero, and an empty contact edge has no restriction. This avoids an unjustified assertion about pointwise derivatives at a contact tip.

Approximate the two full sheet fields by smooth fields in H², then correct their two gap traces to the smooth approximating traces just constructed. The correction tends to zero in H² by a bounded trace lift. For example in a fixed disjoint collar of each edge lift an x harmonic of gap trace f_k by the profile exp(-k_phys² r²) with fixed smooth transverse cutoff, using opposite half changes on the two sheets and including a fixed lift for the mean. The squared H² norm is bounded by C sum (1+|k_phys|)^3 |f_k|² by scaling; the continuation across a line on the continuing sheet is smooth. This proves the required right inverse including the actual free edges. Correct any carrier mismatch by a smooth compatible gap-zero field. We obtain smooth fields in E tending to v whose gap traces vanish on neighborhoods of all contact intervals. For each such fixed field the inward gap change has magnitude at most C_v r where its edge trace vanishes. Near the contact intervals the original gap has lower bound c r and is nonnegative on the edge. Hence u+s v remains feasible there for sufficiently small positive s. On the compact remainder of the overlap the original gap has a positive minimum, and again sufficiently small s works. The pressure pairing vanishes exactly. These fields are in R_0, proving the equality of radial and critical cones.

Consequently in this case there is the exact coefficient and leading odd-count law
$$
 \boxed{
 C_{\rm odd}:=\lim_{\theta\to0}\frac{K_b(\theta)-K}{\theta^2}
 =\frac{K^2}{4M}\|P_{E_Z}^H H^{-1}\ell\|_H^2>0,\qquad
 \lim_{\substack{n\to\infty\\n\ {\rm odd}}}
 n^2(K^{=,\rm free}_{n,=}-K)=C_{\rm odd}.}\tag{X18}
$$
The second equality follows from X14. The inverse-cube residual of X14 still requires subtracting the full K_b(1/n); X18 alone gives no O(theta³) remainder in the bias.

**Closed Green representation.** At nested dense contact points z_j of Z let c_j(v)=Cv(z_j), let R_j=H^{-1}c_j and R=H^{-1}ell. Set (G_m)_{ij}=c_i(R_j), (b_m)_i=c_i(R). Then
$$
 \|P_{E_Z}^H R\|_H^2
 =\lim_{m\to\infty}\{\|R\|_H^2-b_m^T G_m^\dagger b_m\}.
$$
The finite expression is the exact projection norm with the first m trace equalities (use the Moore-Penrose inverse if dependent); these closed subspaces decrease to E_Z, so projections converge strongly by the Hilbert projection theorem, or directly by weak compactness and convergence of norms. The values decrease to the coefficient; radial smooth trial directions give increasing lower bounds by the variational quotient ell(v)^2/H[v]. All entries are projected strip Green sums, including the finite affine block and row inversion. No pressure-density evaluation is necessary once the base critical field and contact intervals are known.

**No uncharged zeros next to the shrinking pressure interval.** The equality of support and the whole edge zero set can also be checked from the inherited near-onset estimates, rather than inferred merely from confinement of pressure. In CONTACT_AFFINE the local representation has pressure mass m_p=O(d), support [a,b] of width W=o(m_p) and regular outer curvature h'' tending to a_0>0 on a fixed small collar of the phase point, with h''' bounded there. P18 gives the actual inverse-square-root density with a bounded angular factor at each fixed positive load; the local twice-differentiated kernel is kappa log(|x-s|/L)+beta+R(x-s), with R' uniformly bounded. The logarithmic potential is continuous up to both endpoints: at fixed load the density is in L^p for any 1<p<2 and the log translates are continuous in its conjugate L^(p') norm on a fixed bounded interval. Thus g''(b)=g''(a)=0 since g=0 on [a,b]. For x>b,
$$
 g'''(x)=h'''(x)+\kappa\int_a^b\frac{dp(s)}{x-s}
                  +\int_a^b R'(x-s)\,dp(s).
$$
Choose a sufficiently small fixed c>0 in consistent length/force units. For 0<x-b<=c m_p, W=o(m_p) gives the middle term >=kappa/(2c), larger than the absolute regular bounds. Hence g''>0 immediately outside b. Farther out in the fixed collar, x-b>=c m_p gives g''>=a_0/2+kappa m_p log(c m_p/L)-O(m_p)>0 for small load. The left edge of the interval follows with reversed derivative sign. Starting with zero value and slope at the tips proves strict positive gap in the entire exterior collar. Outside it the base gap and uniform convergence give positivity. Together with the established inward-slope surface confinement, this verifies Z=support p for sufficiently small positive loads under the inherited interval/density hypotheses. No quantitative small-load cutoff is asserted.

For the two reference geometries this theorem applies at every sufficiently small fixed positive load increment for which the already derived global confinement, interval selection and P18 positive pressure (CONTACT_AFFINE, FIVE_STEPS, CONTACT_PATCH and SHARP_CONTACT_SAMPLING §1) apply. Their strict onset geometry and A1 screens are the inherited ones. P18 has R->1 uniformly, so the pressure support is the entire intervals. This gives existence and an exact convergent analytical expression for the previously missing odd leading coefficient on that near-onset branch. It does not certify a quantitative upper endpoint for that branch, or give its numerical value at a prescribed load, and the inherited contact-interval proof remains subject to independent review.

### 10.3. Finite isolated contacts (X19)

Another exact case is a zero set consisting of finitely many isolated points, anywhere on the closed overlap. This need not be the actual reference contact set at positive load. The normal p is a nonnegative atomic measure supported there. Then C_rad=C, with equality and inequality point traces as in X17; no positive inward slope is required.

First approximate any critical direction by smooth fields, repairing finitely many trace values with smooth disjoint local lifts so the values at the contact points are exactly the original ones. The repairs tend to zero by continuity of the evaluations. For a point where that value is positive no further change is needed. At a point where the value is zero remove the local smooth gap in a shrinking disk by a logarithmic cutoff chi_eps that is one on radius eps², zero outside radius eps, and satisfies |grad chi|<=C/(r |log eps|), |D² chi|<=C/(r² |log eps|) in the transition. Such a cutoff follows by smoothing a function of log r with bounded first/second derivatives on the rescaled log interval, constant near its endpoints. In that disk the smooth gap is O(r), with bounded first/second derivatives. Multiplying it by chi_eps costs o(1) in H²: the leading two cutoff derivative terms have squared integrals O(1/|log eps|), and the remaining term is supported on vanishing area. At an overlap edge use a smooth local extension of the smooth gap and the same whole-disk estimate for opposite half changes restricted to the sheets. Keep all disks disjoint. Correct the carrier with the compatible lift. The resulting direction has zero gap on a neighborhood of every zero-value contact point and positive gap near the other points. Away from those neighborhoods g has a positive minimum. It is therefore radial, with exactly zero pressure work, and can approximate v by choosing the cutoff scale after the smooth approximation. This proves the density. The use of logarithmic capacity is essential: a fixed-shape shrinking cutoff applied to a linear gap has an O(1) second-derivative cost in two dimensions.

With all contact points loaded, X18's matrix formula is now finite, using their complete list instead of a dense limit. With unloaded points add their inequalities; the projection is a finite positive quadratic active-set problem with equality at the loaded points and nonnegative trace at the others. This gives X17's exact coefficient including that case. It is not a claim that positive-load reference contact reduces to points.

### 10.4. A curvature contribution for nondegenerate interior contact curves (X20)

For an alternative specified contact geometry, allow finitely many disjoint smooth closed interior curves Gamma_i, separated from each other and from the edges. In addition allow the edge intervals of X18. Assume these constitute the entire zero set; p has full support there, and on each interior curve has bounded positive density p_i(s) with respect to arc length. In a two-sided tubular coordinate r normal to the curve require the uniform expansion
$$
 g(s,r)=a_i(s)r^2+o(r^2),\qquad a_i(s)\ge a_0>0
$$
with continuous a_i. No pointwise normal derivative of an H² field is used; only its L² trace on a smooth curve. The exact critical subspace is again E_Z, the fields with zero gap trace on all these sets. Define the augmented positive form on it
$$
 H_c[v]=H[v]+\sum_i\int_{\Gamma_i}
           \frac{p_i(s)}{2a_i(s)}\,|\partial_n Cv|^2\,ds.
$$
Then the coefficient is
$$
 \boxed{C_{\rm odd}=\frac{K^2}{4M}
                \|\ell|_{E_Z}\|_{H_c^{-1}}^2.}\tag{X20}
$$
This has a genuine additional normal-compliance penalty. In this case radial critical density need not hold: on a quadratic contact curve any feasible radial direction with zero trace must also have zero normal trace, whereas E_Z permits a nonzero normal trace. For example locally g=r² and a zero-work direction r satisfy the tangent constraint but not radial feasibility. The trace of the normal derivative on a curve is continuous in H², so merely flattening it in an arbitrarily thin strip is not a density proof.

**Lower energy bound.** At the biased critical field u+theta v_theta from X17, take a weak limit v in E_Z. For any bounded smooth scalar z(s) on a curve, apply nonpenetration at r=theta z(s). Taylor integration of the H² gap of v_theta in the normal variable has L²_s remainder O(theta^(3/2)) because its H² norm is bounded in the smooth tube; this follows from Cauchy-Schwarz on each normal segment. Divide the inequality by theta² to obtain after integrating against the bounded p_i
$$
 \liminf_{\theta\downarrow0}\frac{1}{\theta}
       \int_{\Gamma_i} p_i Cv_\theta(s,0)\,ds
 \ge -\int_{\Gamma_i} p_i(a_i z^2+z\,\partial_n Cv)\,ds.
$$
The normal traces converge strongly in L² after subsequence, by the H^(1/2) trace bound and compactness on the curve. The Taylor remainder divided by theta in the direction term tends to zero in L². Maximizing the right over smooth z by density gives int p_i |partial_n Cv|²/(4a_i). Sum over all curves; edge contributions to A(u,v_theta)/theta are nonnegative because the gap at original contacts is nonnegative. The factor two in the expansion of X17 gives precisely H_c. Weak lower semicontinuity now implies the limsup price coefficient is at most sup_{v in E_Z}[-H_c[v]-K ell(v)]/M.

**Matching second-order recovery.** Smooth directions in E_Z with traces vanishing on neighborhoods of the edge intervals are dense in E_Z: use the trace correction of X18, and for each interior smooth closed curve correct the trace to zero by a bounded local H^(3/2)-to-H² lift in tubular coordinates. The same Fourier Gaussian lift in a periodic arc coordinate, with a transverse cutoff, proves this bound; smooth coordinate changes preserve H² on the fixed tube. Correct the carrier as above. These approximants also converge in H_c since the normal trace bound and p_i/a_i boundedness control its extra term. For a fixed smooth such v write b_i=partial_n Cv on Gamma_i. Choose a smooth w in E with trace on each curve strictly above b_i²/(4a_i) by a positive tolerance and within twice that tolerance of it, by uniform smooth approximation of the continuous function and a smooth lift. Give w zero gap in the edge collars. A compatible carrier subtraction preserves those properties. The trial u+theta v+theta² w is feasible for small theta: near a curve g=a_i r²+o(r²) and Cv=b_i r+O(r²), so for bounded r/theta the leading expression is
$$
 a_i(r/\theta)^2+b_i(r/\theta)+Cw(s,0)
 \ge\text{positive tolerance}.
$$
For |r|/theta sufficiently large, the uniform positive quadratic gap dominates the bounded linear direction and bounded theta² correction. Edge collars use the positive inward slope and the trace-zero neighborhood from X18, and the compact remaining region has positive g. In the expansion the extra term 2 A(u,w) tends to sum int p_i b_i²/(2a_i) as the tolerance decreases. Feasibility at the biased price gives the opposite liminf inequality for the coefficient, by taking the smooth density limit and completing the square in H_c. This proves X20. Its exact inverse can be evaluated by increasing smooth trial subspaces in E_Z, or by a convergent Galerkin Riesz construction with the bounded curve-trace form; it need not equal the finite unconstrained Green inverse. The coefficient is positive by the multiplicative variation (its trace and normal derivative vanish at these curves). No such interior-curve geometry has been shown for the reference loads, and X20 does not apply to flat contact patches with higher-order detachment or arbitrary nonsmooth active sets.

These results resolve the quadratic bias limit on the inherited small-load edge-contact branch and give general sharp analytical expressions under the stated contact geometry hypotheses. They also specify exactly the remaining obstruction on the unrestricted finite-load branch: radial density or a second-order recovery with the correct curvature form must be proved for its actual zero set. Neither C^{1,1} sensitivity nor a finite discretized pressure supports a universal second derivative. No numerical coefficient or new actual high-load topology is claimed.


### 10.5. Closed onset limit of the odd-count coefficient (X21)

Keep the inherited small-positive-load branch of X18, with the free fundamental simple in each sheet, the strict onset geometry inequalities and the separated physical edge contacts. Use the normalization $G[u_d]=L$, which leaves X18 unchanged because both its squared functional norm and $M$ scale by the square of the critical-field amplitude. In this subsection write $\mathfrak b=2\Delta_0^2+\Delta_\epsilon^2$, $\rho=1-2\epsilon/o$, and
$$
 \Sigma_0=\phi(b/2)+\phi(b/2-o),\qquad
 \Sigma_\epsilon=\phi(b/2-\epsilon)+\phi(b/2-o+\epsilon).
$$
The sums and differences use the same normalized free eigenfunction as CONTACT. Put
$$
 J_0=2\rho\Delta_0\Sigma_0+\Delta_\epsilon\Sigma_\epsilon,\qquad
 B_0=2\rho^2\Sigma_0^2+\Sigma_\epsilon^2-\mathfrak b.
$$
Then $B_0>0$ by the inherited odd stability inequality $\Sigma_\epsilon^2>\mathfrak b$, and
$$
 \boxed{\lim_{d\downarrow0}\frac{C_{\rm odd}(d)}{d}
       =\frac{2LJ_0^2}{\mathfrak b^2 B_0}.}\tag{X21}
$$
The order of limits is the odd count tending to infinity at fixed positive $d$, followed by $d\downarrow0$. This is not a joint count-load approximation with a uniform remainder.

**Proof.** The symmetric critical field with fixed cosine carrier is invariant under reflection in $x$ and under the combined interchange/reflection of the sheets and a half-period shift. This follows by uniqueness in the fixed-carrier minimization. The two edge intervals are centered at their limiting cosine extrema $0,L/2$ respectively: reflection and the connected shrinking support imply these centers. The functional $\ell_d$ is odd under the combined symmetry and even under longitudinal reflection; the form and the trace-zero space in X18 are invariant. Orthogonal symmetry projection therefore restricts its Riesz representative to this sector without changing its norm. The low free energy directions in that sector consist of the opposite fundamental cosine amplitudes $w_A$ with gap $\Sigma(y)\cos(qx)$ and the relative tilt $w_T$ with gap $2y/o-1$. Here $G[w_A]=L$, $\Sigma(y)$ is the sum of the two local free transverse shapes, and the tilt has zero bending and geometric energy. All other directions in this sector have a fixed free spectral gap after common gauge removal. This follows from the single-sheet fundamental isolation and the free affine decomposition; the even carrier and constant relative opening are in the other sector, and the sine is removed by longitudinal reflection.

Write $v=a w_A+c w_T+f$. With $K(d)/d\to2L/\mathfrak b$, the leading installed form divided by $d$ on the low directions is
$$
 L\left[-a^2+\frac{2}{\mathfrak b}
                   (a^2\Sigma_\epsilon^2/2+c^2\rho^2)\right].
$$
This is positive definite since $\rho>0$ and $\Sigma_\epsilon^2>\mathfrak b$. The stable form controls $\|f\|_{H^2}^2$ uniformly. The spring cross terms between low and stable directions are bounded by $O(d)(|a|+|c|)\|f\|_{H^2}$ and are absorbed by a vanishing fraction of the low and stable bounds. Consequently $H_d[v]/d\le1$ implies bounded low coefficients and $\|f\|_{H^2}=O(\sqrt d)$. Every subsequential limit of vectors in the trace-zero space satisfies $c=a\Sigma_0$, by continuity of the traces at the limiting contact points. With $w_*=w_A+\Sigma_0w_T$, the lower energy bound is
$$
 \liminf H_d[v]/d\ \ge\ L a^2 B_0/\mathfrak b .
$$
The two row gaps of $w_*$ are $\Sigma_\epsilon\cos(qx)\mp\rho\Sigma_0$. Using the row gaps $\Delta_0\mp\Delta_\epsilon\cos(qx)$ of $u_0$, direct integration yields $\ell_0(w_*)=-J_0$. Thus $\ell_d(v)\to-aJ_0$, by strong convergence of the base field and compactness of the traces. Taking the supremum of $\ell_d(v)^2$ under the above unit energy condition gives the upper bound for $d\|\ell_d|_{E_Z}\|_{H_d^{-1}}^2$.

For the matching lower bound start from $w_*$. Its gap trace vanishes quadratically in longitudinal distance at both limiting contact centers (the cosine has zero derivative). If $W_d$ is the larger contact interval width, choose a cutoff radius $r_d$ containing these intervals, tending to zero with $r_d^2=o(d)$; the inherited exponential width law permits, for example, $r_d=2\sqrt{L W_d}$. Remove the edge gap traces of $w_*$ on the intervals by multiplying them by smooth longitudinal cutoffs supported within radius $r_d$ and lifting the corrections with a smooth transverse cutoff of the same radius. Only the edge trace is removed, not the full local gap. The correction amplitude is $O(r_d^2)$, its derivatives of order at most two are $O(r_d^{2-j})$, and its support area is $O(r_d^2)$, so its $H^2$ norm is $O(r_d)=o(\sqrt d)$. The lifts act on the actual full sheets, including both sides of the interior line of the continuing sheet. Symmetry projection preserves the corrected zero traces and the required sector; it does not change the leading low direction. This gives an admissible direction in the X18 trace-zero subspace with
$$
 H_d[v]/d\to L B_0/\mathfrak b,\qquad \ell_d(v)\to-J_0 .
$$
(The cross term with the original low direction in the free form is zero at $\sigma_0$, and its remaining terms are $O(d)\|v-w_*\|$.) Therefore
$$
 d\|\ell_d|_{E_Z}\|_{H_d^{-1}}^2\to \frac{\mathfrak b J_0^2}{L B_0}.
$$
Substitute this identity, $M_d\to\mathfrak b/2$, and $K(d)/d\to 2L/\mathfrak b$ into X18. This proves X21 without solving a nonzero-load contact interval or taking a derivative of its unknown width.

Using the inherited directed free-mode bracket, the script [odd_onset_coefficient.py](../verification/analytical_validation/odd_onset_coefficient.py) gives the following outward brackets on the numerical value of $C_{\rm odd}/d$ in the stated N, mm and MPa convention:
- $(o,\epsilon)=(20,5)$ mm: $[27679.658707,27679.658710]$;
- $(o,\epsilon)=(40,10)$ mm: $[9860.211715,9860.211718]$.

These are onset limits, not values at a prescribed positive load, and they inherit the small-load contact branch and the free-root certificate. The sign and normalization of the quadratic curvature term in X20 and the moment correction in D12 are checked separately by exact rational arithmetic. Neither verification substitutes for the continuum proofs.

## 11. Extension of the bias calculation to free rows and connected mass components

[D20–D24](SHARP_AREA_DISCRETENESS.md) use the two recovery inequalities in §10 with a general transverse distribution in place of a single bias functional. The proof first averages the macroscopic change over translations and then recovers the independent microscopic cost using compact multiplicative tests. It gives a projected Green metric for count selection in the linear critical-space case. This includes the two-row odd coefficient above, the sharp joint correction when the count error is of order $n^{-1/2}$, and an arithmetic penalty for positive bands under the stated hypotheses. It assumes no unused maximizing transverse levels. X11 continues to apply without that restriction. X14 remains the finer bias-subtracted result for odd counts on the extreme pair.
