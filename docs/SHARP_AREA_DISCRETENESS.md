# Sharp cost and count allocation when the continuous design has area density

This completes the second line of [U2](ALL_TARGET_DISCRETENESS.md) at fixed target. Two companions give the [formation tests](AREA_FORMATION.md) and the [universal scalar and its finite certificates](PLANAR_CUBATURE_CONSTANT.md). The lower bound allows all competing locations and positive weights. The upper bound checks every admissible full field, including fields varying between sample points.

## 1. Statement

Use the [manuscript §2](../manuscripts/optimal-connector-placement.md) identical periodic plates with fixed $0<e<o/2$, $0<o<b$, $0<\nu<1/2$, prescribed stress $\sigma_0<\sigma<I(e)$, $D=D_r=D_s/2$ and no initial pressure. The relative gap $g=Cu$ is nonnegative throughout the overlap. Only common affine motions are removed. Use $B,G$ without a common half factor, $\mathcal P=\mathbb T_L\times[e,o-e]$, and $K=K_\infty^\star$. The unique continuous optimum of U1 is
$$
 \mu_*=\frac{dx}{L}\sum_i b_i\delta_{y_i}+\rho(y)\,dx\,dy,\qquad
 \rho=f/L,\qquad J=\int_{\mathcal P}\rho^{2/3}\,dx\,dy
     =L^{1/3}\int_P f^{2/3}\,dy .
$$
For every fixed target, including a mixed distribution, one has
$$
 \boxed{\lim_{N\to\infty} N^2(K_N^\star-K)
 =\frac{\mathcal Q_2}{D}J^3
 =\frac{\mathcal Q_2 L}{D}\left(\int_P f(y)^{2/3}dy\right)^3.} \tag{D1}
$$
$\mathcal Q_2$ is the dimensionless number in P1–P7, evaluated in P10. If $J>0$ every sequence attaining D1 obeys
$$
 \boxed{\frac1N\sum_{\rm sites}\delta_{(x_i,y_i)}
 \ \rightharpoonup\ \frac{\rho(y)^{2/3}}{J}\,dx\,dy .} \tag{D2}
$$
Use distinct positive sites after merging. The total number divided by $N$ tends to one. Positive row masses in a mixed design still receive their stiffness in the weak measure limit U6, but need no positive fraction of the **count**. If $J=0$, U2–U3 supply the next order and count fractions instead. In mm and N, $\rho$ has units N/mm³ and $J^3/D$ is N/mm. No factor of two from the number of sheets or from the two possible cut neighborhoods is to be inserted in D1.

## 2. Local lower bound on the whole cone

It is enough to take feasible layouts $\mu_N$ with excess $\delta_N=O(N^{-2})$ by U2. They converge weakly to $\mu_*$ by U6. Fix a supporting critical mixture U4 with $\psi=M>0$ on the positive open bands furnished by A17. Write $\Omega$ for the union of their interiors times the periodic line. There $\rho$ is continuous, positive and locally Hölder; no atom lies there and $\int_\Omega\rho^{2/3}=J$.

Take disjoint open squares $B_j$ with closures in $\Omega$, maximum side $l$ small, and let $e_j$ be the clamped dual norm of $\mu_N-\mu_*$ in $B_j$, as in P2. Write $E^2=\sum e_j^2$. On the direct sum of the clamped spaces take the Riesz test $q$ with $\int q\,d(\mu_N-\mu_*)=E^2$ and $\sum\|D^2q\|_2^2=E^2$. Zero extension is conforming, including squares straddling a periodic seam. The global norm U6 and clamped scaling give $E=O(N^{-1})$. In each square of side $l_j$ the bounds are
$$
 \|q\|_\infty\le C l_j e_j,\qquad
 \|\nabla q\|_2\le C l_j e_j,\qquad
 \|q\|_2\le C l_j^2 e_j .
$$
Perturb each critical field by a relative change $-t g q$ using opposite half-displacements. This preserves the full cone for every fixed $t$ eventually. The continuous first variation vanishes by the two feasible signs. Averaged linear work in the competing form is $-2t M E^2$. The quadratic term without $t^2$ is at most $(DM+C l)E^2$: integrate the determinant of the compact relative change to zero, use T2 for the product derivatives, and bound the spring term by total mass times the squared sup norm. The leading square uses precisely the constant $\psi=M$. By U5,
$$
 0\le M\delta_N-2t M E^2+t^2(DM+C l)E^2,\qquad
 \delta_N\ge\frac{E^2}{D+C l/M}. \tag{D3}
$$
The constants are independent of the number of squares at fixed target. This step is why a scalar quadrature constant, rather than a signed reaction or assumed contact pressure, controls the loss.

Fix $0<\eta<1$ and let $r_j=\max_{\bar B_j}\rho$. Choose squares with $\operatorname{osc}_{B_j}\rho\le\eta^2 r_j$. Denote by $n_j$ the number of competing sites in their interiors. For each fixed such square $n_j\to\infty$: a bounded count subsequence could not converge on interior tests to a positive density. Add to the local discrete measure a positive centroid rule for $r_j-\rho$ with at most $\eta n_j$ sites (use $\lfloor\sqrt{\eta n_j}\rfloor$ subdivisions per side). By P4 and scaling, its dual error norm is at most $C\eta r_j l_j^3/n_j$. The resulting rule for the constant $r_j$ obeys P2 without a mass constraint. Thus
$$
 e_j\ge\frac{r_j l_j^3}{n_j}
 \left(\frac{\sqrt{\mathcal Q_2}}{1+\eta}-C\eta-o(1)\right).
$$
Take small enough $\eta$ for the bracket to be positive. By Hölder,
$$
 \sum_j \frac{r_j^2 l_j^6}{n_j^2}
 \ge\frac{(\sum_j r_j^{2/3}l_j^2)^3}{(\sum_j n_j)^2}.
$$
Use finite families first, take $N\to\infty$, then exhaust the open bands by small squares and let $\eta,l\downarrow0$. This is possible by continuity and positivity on compact subbands, or by a fine square mesh after restricting to finitely many compact rectangles. Boundary sites need not be counted in any clamped test. This proves the lower bound of D1.

For D2, pass to a weak limit $\alpha$ of the normalized counting measures, of mass at most one. Apply the same bound separately on either side of a rectangle with $\alpha$-null boundary, exhausting its intersection with $\Omega$ and the complementary open part. If $J_1,J_2$ are the corresponding integrals and $\alpha_1,\alpha_2$ the count proportions, the cost is bounded below by $(\mathcal Q_2/D)(J_1^3/\alpha_1^2+J_2^3/\alpha_2^2)$, with the usual zero conventions. Equality at D1 forces full mass and $\alpha_i=J_i/J$. Such rectangles determine the measure. This proves the allocation claim without prescribing cell shapes.

## 3. Interior periodic construction on smooth subbands

For the upper bound fix a finite positive periodic rule $\nu=\sum_{k=1}^j a_k\delta_{z_k}$ of total weight one on the unit square with $j^2 E(\nu)$ close to $\mathcal Q_2$. It need have no symmetry. Write $\nu_h=h^2\sum_{m\in\mathbb Z^2,k}a_k\delta_{h(m+z_k)}$ in the physical plane, periodized along $x$ with $L/h$ integral, keeping one copy per physical period. Its mean is area measure. Choose finitely many disjoint open horizontal bands $U_i=\mathbb T_L\times(a_i,b_i)$ with closures in $\Omega$. Use smooth functions $0\le r_i(y)\le\rho(y)$ compactly supported there. Denote area $|U_i|$ by $V_i$. Use steps $h_i=L/m_i$ with $m_i\asymp\sqrt N$ integers for each fixed family. Approximate the corresponding part of the continuous measure by $r_i\nu_{h_i}$.

Let $u_a$ be the minimizing family from U §6 and $g_a=Cu_a$. We need two uniform estimates for the total work error $T$ of these bands:
$$
 \begin{aligned}
 T[u_a]&=o(N^{-2}),\\
 \|T(u_a,\cdot)\|_{H^{-1}}^2
 &\le\frac{E(\nu)}{D}\sum_i h_i^4\int_{U_i} r_i^2 g_a^2+o(N^{-2}).
 \end{aligned} \tag{D4}
$$
The inverse norm is on the stable complement of U8 with the **whole** continuous spring measure. When $J>0$ there is no invisible tilt. We prove both estimates since the first is not implied by a bound on the squared residual.

**Direct quadrature on the field.** For each of the $j$ translated square grids, average first along $x$. T5 makes the error $O(h_i^5)$ uniformly. The remaining transverse integrand is $r_i\psi_{u_a}$ in the notation T6. Its fourth distributional derivative has a uniformly bounded BV density on the line, after extension by zero. Indeed T6 gives a BV regular part and a product of $\psi_{u_a}$ with the fixed actual density $f$ on that compact band; the latter density is BV there by A15–A17. Lower product derivatives are BV as well. Thus Fourier transformation and one further integration against a finite measure give decay $O((1+|\xi|)^{-5})$. Periodize with a sufficiently long period that is an integer multiple of $h_i$ or sum the absolutely convergent sampling aliases directly. The shifted transverse rule has error $O(h_i^5)$. This proves the first estimate and also mass accuracy, using just $r_i$ for the latter.

**Oscillating residual.** On the unit torus choose a zero-mean tensor $P=D^2\phi$ with $\Delta^2\phi=\nu-1$, defined by the Fourier series of P1. Thus $\int|P|^2=E(\nu)$. In distributions $\nu_h-1=h^2\operatorname{div}\operatorname{div} P(\cdot/h)$, with the constant one denoting area measure. Consequently
$$
 T(u_a,v)=\sum_i h_i^2\int_{U_i} P(\cdot/h_i):D^2(r_i g_a\, Cv).
$$
To verify the sharp constant take any sequence of unit complementary tests $v$ and fields $u_a$ approaching the supremum. Select a strongly convergent $H^2$ subsequence of the latter and a weakly convergent subsequence of the former. The fixed weak limit of $v$ contributes $o(N^{-1})$ by compactness of the products in $H^2$ and weak convergence of the zero-mean oscillating tensors. For the remaining tests, weakly null in $H^2$, all product terms with fewer than two derivatives on $Cv$ are $o(N^{-1})$ by strong convergence in continuous displacement and $W^{1,4}$, and the bounded $L^2$ tensor norms. Periodic averaging here follows by approximating $P$ in $L^2$ and $|P|^2$ in $L^1$ by trigonometric polynomials.

The weakly null remainders have $B[v]\le1+o(1)$ by the Hilbert splitting and compactness of geometric and spring work. On the supports of the $r_i$,
$$
 D\sum_i\int_{\operatorname{supp} r_i}|D^2 Cv|^2\le1+o(1).
$$
Indeed multiply the relative field by a single smooth transverse cutoff between zero and one equal to one there, supported inside the overlap. Integrate its determinant to zero, discard the positive mean energy in the original form and use strong $H^1$ convergence for the cutoff terms. Now Cauchy–Schwarz and averaging of $|P|^2$ against $r_i^2g_a^2$ give the second estimate of D4. No assumption that the high-frequency response respects contact is needed in this sufficient bound.

**Stiffness correction.** At the same sites add the positive measures
$$
 \frac{E(\nu)}{D}\, h_i^4 r_i^2\,\nu_{h_i}.
$$
Their work on $u_a$ equals the leading right side of D4 plus $o(N^{-2})$. Their dual residual is $O(N^{-2})$. They cost
$$
 \frac{E(\nu)}{D}\sum_i h_i^4\int_{U_i}r_i^2+o(N^{-2}) . \tag{D5}
$$
These increments compensate the loss for the full family in U8, not just a single active displacement.

## 4. Treating all remaining stiffness with a small count reserve

Fix a count fraction $0<\theta<1/2$ for everything outside the smooth rules. Denote by $\gamma$ the remaining transverse mass, that is
$$
 d\gamma=d\beta-L\sum_i r_i(y)\,dy,\qquad
 q=\int_P(f-L\sum_i r_i)\,dy .
$$
The atomic part can be large even when $q$ is small. The following construction gives squared dual error and absolute diagonal error bounded in limsup after multiplication by $N^2$ by $C_\theta q$ (constants may depend on the fixed model). The error can thus be made arbitrarily small **at fixed reserve**. Use [U10–U11](ALL_TARGET_DISCRETENESS.md) with the following details.

Choose $m=\lfloor c_\theta\sqrt N\rfloor$ with $c_\theta$ small. Take all original atoms larger than $K/m$ as separate levels. Their number is at most $m$ and their square-root sum is bounded independently of $N$ by U1. Give them at most half the reserve, with counts rounded down proportional to their square roots, skipping the step for an empty set. Their least count is bounded below by a positive constant times $N/\sqrt m$ and their U11 squared residual is $O_\theta(N^{-3})$. Their diagonal sum is $O_\theta((N/\sqrt m)^{-5})$. The remaining atomic mass $q_m$ tends to zero. Subdivide the residual into at most $C m$ intervals as in U10, keeping the large atoms as boundaries, with lengths at most $C/m$ and residual masses $p_j\le2K/m$. Use at most five positive moment nodes through degree four in each interval, with $m$ longitudinal sites per node. All counts fit for sufficiently small $c_\theta$.

For the transverse dual norm U10 gives $C m^{-3}\sum p_j^2\le C m^{-4}(q+q_m)$. The diagonal bound must use the **original** $\beta$ in T6. The contribution of the regular part is $O(m^{-5})$. The spring-density term is bounded by
$$
 C m^{-3}\sum_j p_j\beta(\mathrm{int}\,j)
 \le C m^{-4}(q+q_m)
$$
because the original $f$ is bounded, every unkept atom remains in $\gamma$, and large atoms are boundaries. The longitudinal rule U11 costs at most $C m^{-4}(q+q_m)$ in squared norm and $C m^{-5}(q+q_m)$ on the diagonal. The independent-phase argument in U11 gives a deterministic choice controlling the full family. Combining the errors proves the assertion. The reserve measures represent the exact residual mass. All resulting work forms converge in operator norm, by the trace compactness and weak measure convergence of the rules.

## 5. Allocation and closing the estimates

For the fixed smooth bands put $B_i=\int_{U_i}r_i^2$ and $Z=\sum_i (V_i^2 B_i)^{1/3}$, omitting zero-mass terms. Give each band the fraction
$$
 p_i=(V_i^2B_i)^{1/3}/Z
$$
of the main count. Choose $L/h_i$ integral so that the count is at most $(1-\theta)Np_i$ and $j V_i/h_i^2\sim(1-\theta)Np_i$. This is possible since the unweighted number of sites in the band is at most $j V_i/h_i^2+O_j(1/h_i)$ for fixed bands. One may choose the largest integer satisfying this upper estimate. The limiting correction mass in D5, after multiplication by $N^2$, is
$$
 \frac{j^2 E(\nu)}{D(1-\theta)^2}\sum_i\frac{V_i^2 B_i}{p_i^2}
 =\frac{j^2 E(\nu)}{D(1-\theta)^2} Z^3 .
$$
Apply U8. The cross term of the reserve and main dual errors costs at most $C_\theta\sqrt q$ on the scaled limsup, using D4 and bounded $Z$, $\|g_a\|_\infty$ and $j^2 E(\nu)$. The reserve itself costs $C_\theta q$. All other scaled errors vanish for the fixed choices. A relative increase of order $(C_\theta(\sqrt q+q)+o(1))/N^2$ pays this remainder by U8. This reasoning first takes $N\to\infty$ for each smooth approximation; derivatives of its cutoffs do not have to be uniformly bounded across refinements.

There are approximations with $q\downarrow0$ and $Z\to J$. Exhaust the open bands of A18 by finite compact subbands, then partition finely where $\rho$ varies little, and use smooth inner cutoffs of the local lower values of $\rho$. On a band with constant value $r$ before tapering, $(V_i^2 B_i)^{1/3}$ tends to $V_i r^{2/3}$ as the taper shrinks. Upper and lower Riemann sums on compact subbands converge and the omitted contributions vanish by boundedness and exhaustion. Thus take the smooth approximation limit first at fixed $\theta$, then $j^2 E(\nu)\downarrow\mathcal Q_2$ by P1, then $\theta\downarrow0$. This gives the sharp upper bound in D1. The case $J=0$ follows separately from U2.

## 6. Closed evaluation, interpretation and limitations

Define $\mathcal B$ by [A20](AREA_FORMATION.md) from the model input LP sequence. Then D1 has coefficient
$$
 \boxed{C_{\rm area}=\frac{L}{D_r}\,\mathcal Q_2\,\mathcal B^3 .} \tag{D6}
$$
[P3](PLANAR_CUBATURE_CONSTANT.md) gives explicit two-sided prefactors and P7 gives a convergent positive series with a certified error **for the universal scalar**. A20 is an ordered limit for the specific continuous structure. An enclosure for P7 alone is not a finite-stage error bound for A20 or for the original plate budget. In terms of allocation, an area element with twice the optimal areal stiffness density gets $2^{2/3}$ times the site density, all else equal. On a region with constant $\rho_0$ and area $V$ carrying all the diffuse mass, the coefficient reduces algebraically to $\mathcal Q_2\rho_0^2 V^3/D_r$. This is a normalization check, not an assertion that such a plateau is attained in a reference geometry.

The limit fixes clearance and target. It does not prescribe the count at which a very small area term dominates row effects. A sharp subleading mixed term and a global classification of finite patterns remain outside this limit. Neither U2 nor D1 interchanges a load transition with the count limit.

## 7. Stiffness and spacing of individual connectors in a positive band

Use the hypotheses of D1 with $J>0$ and any feasible sequence attaining its coefficient. This section uses [P8–P12](PLANAR_CUBATURE_CONSTANT.md), hence input G there. Put $p=\rho^{2/3}/J$ on $\Omega$. Pick a site $z_i$ uniformly by count after merging and let $k_i$ denote its physical stiffness. With probability tending to one the root lies in $\Omega$. In probability,
$$
 \boxed{\frac{N k_i}{J\rho(z_i)^{1/3}}\to1,\qquad
 \sqrt{Np(z_i)}\,\min_{h\ne i}|z_i-z_h|\to
 d=\sqrt{2/\sqrt3}.} \tag{D7}
$$
Use periodic distance in $x$. More generally, after centering at $z_i$ and multiplying lengths by $\sqrt{Np(z_i)}$, every fixed patch converges up to rotation in the sense of P11. Thus a typical site has six near neighbors in the first shell. This assertion concerns count fractions. In a mixed design a vanishing count fraction can still carry finite row stiffness.

**Proof of localization at equality.** Choose successive finite disjoint square families as in §2, with $\eta,l\to0$ and $\sum_B J_B\to J$, $J_B=\int_B\rho^{2/3}$. The squares are open with closures in $\Omega$. Put $r_B=\max_{\bar B}\rho$, side $l_B$, count $n_B$, and local error $e_B$. By D2 for each fixed family,
$$
 \frac{n_B}{N}\longrightarrow \frac{J_B}{J}>0 .
$$
The boundaries have zero limiting count. Take the family index increasing sufficiently slowly with $N$ that the relative errors tend to zero uniformly over each selected family and $\min_B n_B\to\infty$. Also ensure $\eta\min_B n_B\to\infty$. This diagonal choice is possible for any sequence under consideration. Put $X_B=n_B e_B/(r_B l_B^3)$. The local estimate of §2 and P2 give $X_B\ge\sqrt{\mathcal Q_2}-o(1)$ uniformly. Moreover
$$
 \sum_B\frac{n_B}{N}X_B^2
 =(1+o(1))\frac{N^2}{J^3}\sum_B e_B^2
 \le \mathcal Q_2+o(1)
$$
by D3 and attainment, since $J_B=(1+o(1))r_B^{2/3}l_B^2$. The selected squares contain $1-o(1)$ of the count. Hence outside squares of total count $o(N)$ we have $X_B\to\sqrt{\mathcal Q_2}$ uniformly, by choosing a slowly vanishing tolerance.

On each retained square add the §2 centroid rule for $r_B-\rho$, retaining separate indices. Scale to the unit square and divide masses by $r_B l_B^2$. The new count $m_B$ is between $n_B$ and $(1+\eta)n_B$. Its clamped error multiplied by $m_B$ lies between $m_B\sqrt{A_{m_B}}$ and $(1+\eta)(X_B+C\eta)$, hence tends to $\sqrt{\mathcal Q_2}$. P12 and its patch conclusion apply uniformly along these squares: any failure would select a contradicting sequence of unit-square rules. Removing the added $o(n_B)$ sites changes a vanishing fraction of patches. Indeed the good roots with nearest distance at least $d/2$ in scaled units are separated, so each removed site affects boundedly many such roots at fixed range. Uniform count convergence on the unit square from §10 of the planar proof also makes a boundary layer of fixed scaled thickness negligible. Thus outside sites cannot affect the limiting patches.

Finally $m_B/l_B^2=(1+o(1))Np(z)$ uniformly for $z\in B$. The mass unit $r_B l_B^2/m_B$ is $(1+o(1))J\rho(z)^{1/3}/N$. This gives D7 and the patch result. In physical units $p$ is inverse area and $J\rho^{1/3}$ is stiffness. The same comparison gives convergence of the marks of all neighbors in any fixed patch, since exceptional marks affect only a vanishing fraction of separated roots.

**Design consequence.** On two compact positive subbands with a local density ratio of eight, the predicted ratios of count density, individual stiffness and pitch are respectively $4,2,1/2$. This is a local ratio at positive densities, independent of any common orientation.

## 8. Penalty for prescribing identical connectors

Suppose all installed springs in a design have the same stiffness, which may depend on $N$. Count every installation even if locations repeat. Write $K_N^{=}$ for the infimum with at most $N$ such springs. The following are necessary bounds with no assumption on a pitch or grid:
$$
 \boxed{\begin{aligned}
 J>0:\quad &\liminf N^2(K_N^{=}-K)\ \ge\
 \mathcal Q_2 K^2 |\Omega|/D,\\
 J=0:\quad &\liminf N^3(K_N^{=}-K)\ \ge\
 H_I L^2 K^3\sum_i b_i^{-1}/D,\qquad H_I=\zeta(3)/(16\pi^3).
 \end{aligned}} \tag{D8}
$$
For a finite liminf take a subsequence realizing it up to negligible budget error. Let the installed fraction tend to $c\le1$. By U6 the count measure divided by $N$ converges to $c\mu_*/K$ because the weights are equal. In the area case use the local lower estimate of §2 on a fixed finite square family. Each limiting fraction is $c\int_B\rho/K$ since there are no atoms inside the compact subbands and square boundaries are null. If $c=0$ the bound diverges. Otherwise each term $r_B^2l_B^6/(c\int_B\rho/K)^2$ is at least $K^2 l_B^2/c^2$. Exhaustion and D3 give the first line, even with an extra factor $c^{-2}$. For rows use the arbitrary-count lower bound preceding U3 in [the row proof](ALL_TARGET_DISCRETENESS.md) with fractions $cb_i/K$, giving the second line with an extra factor $c^{-3}$. Repeated sites can only weaken these lower estimates when counted separately.

Hölder gives $J^3\le|\Omega|(\int_\Omega\rho)^2\le|\Omega|K^2$. Thus the area bound strictly exceeds D1 if row mass coexists or the positive density is not essentially constant. For rows the strict allocation condition U3 gives a strict penalty unless all masses are equal. Infinitely many rows force divergence at the inverse-cube scale. For finitely many equal rows the unrestricted constant is attained along multiples of their number by U9 with equal counts, equal increments and a common final scaling. D8 does not assert sharpness in the other constrained cases.

## Equal strengths and joint support limit continuation

[FINITE_COUNT_CLOSURE.md §§2–3](FINITE_COUNT_CLOSURE.md) gives uniform mixed order comparisons X1–X2 (not a sharp crossover coefficient). For a fixed finite prescribed set of charged levels with a simple critical orbit/coercive complement, X3–X5 establish the arithmetic order of equal-strength costs and matching sharp recovery for commensurate unequal masses, extending the equal-row recovery in D8. Transverse relocation and sharp equal-strength area recovery are not covered.

## Equal strengths on a constant-density pure band

[D9](SEPARATED_CROSSOVER.md) proves matching sharp recovery for D8 when the entire optimum is one constant-density band with a simple critical orbit/coercive complement. The first and last staggered grid rows are moved outward by one twenty-fourth of the transverse pitch to remove the mean second-primitive defect. No variable-density or mixed equal-strength recovery is inferred.

[The free-location arithmetic continuation X11–X13](FINITE_COUNT_CLOSURE.md#8-equal-strengths-at-free-locations-the-finite-row-arithmetic-law-x11x13) removes the fixed-level restriction for finite pure-row optima with a simple critical orbit/coercive complement. In particular odd versus even exact counts in the two reference F18 intervals have different excess powers even when every site can move freely. The general nonconstant or mixed area upper bound of D8 remains open.

## Bias-subtracted sharp count law

X14–X16 in [FINITE_COUNT_CLOSURE](FINITE_COUNT_CLOSURE.md) give the sharp inverse-cube residual for exactly odd counts in the strict extreme-pair regime: subtract the exact continuous biased price at mass imbalance 1/n, then the coefficient is the same as the symmetric two-row law. Nearest integer counts and O(n^-2) inward site distances are necessary at this accuracy even with free positions. The biased price is locally C^{1,1} and its sensitivity is X15; its quadratic coefficient at zero is not evaluated. This does not address general nonconstant area or mixed equal-strength recovery.


## 9. Sharp identical-strength recovery for finite bands and rows (D10)

This resolves a substantially wider equal-strength case than D9, with variable densities and possibly both kinds of support. Fix the original strict target and positive clearance, and assume the simple translated critical orbit and coercive complementary form used in D9/X14: one can prescribe the two-dimensional longitudinal carrier so its nonzero phases give that orbit, and the full installed form controls its complement. Let the unique continuous optimum of mass K consist of finitely many distinct positive row masses b_i and finitely many positive area bands Omega_j=T_L x [a_j,b_j] (the notation b_j for an interval endpoint is local). The bands have disjoint interiors and are separated from the rows; disjoint band components may be adjacent, since a shared endpoint has zero area. On each closed band the areal density rho_j(y) is continuous and bounded above and **away from zero**; it need not be differentiable. The list of bands is nonempty. This is a conditional support theorem, not an assertion of occurrence in either original reference geometry.

Let Q_triangle be the explicit reciprocal-lattice fourth-power sum of P10, independently of the external minorant. Then
$$
 \boxed{\frac{\mathcal Q_2 K^2|\Omega|}{D_r}
 \le\liminf N^2(K_N^{=}-K)
 \le\limsup N^2(K_N^{=}-K)
 \le\frac{Q_\triangle K^2|\Omega|}{D_r}.}\tag{D10}
$$
Here Omega is the union of the positive bands and at most N sites are allowed. With input G of P8, Q_triangle=Q_2 and both limits agree. All springs in the recovery have identical strengths and the number used is N-o(N). In the special case of just one pure band, the same sharp bound holds with **exactly N** sites, even for variable density. For a fixed finite mixed support it also holds along any exactly-n sequence on which the component count errors below tend to zero. No claim is made for an arbitrary exactly-n sequence on separated multiple components. The proof of the upper bound below does not use G.

### 9.1. Eliminating the rounding of component masses at the inverse-square scale

Let p=(p_1,...,p_r) be the positive vector of proportions of K in the individual rows and bands, summing to one. For at-most counts there exist integers n=n(N)<=N, n/N->1 and nonnegative integer component counts n_i summing to n with
$$
 \max_i|n_i-np_i|=o(1). \tag{D11}
$$
This needs no Diophantine hypothesis. To see it, on the torus R^r/Z^r take the compact group H=closure{mp:m in Z}. For any epsilon>0 the nonnegative multiples of p are dense in H: the pigeonhole principle on finitely many small torus boxes gives arbitrarily accurate positive returns to zero (or an exact positive period), so negative multiples are limits of nonnegative ones. A finite set of these nonnegative multiples covers H by epsilon-balls. Thus there is a finite M_epsilon such that for every N, some integer m in [0,M_epsilon] has Np-mp within epsilon of zero. For N sufficiently large take n=N-m>0. By a slow diagonal epsilon(N)->0 with M_epsilon(N)/N->0 obtain n/N->1. Round the components of np to nearest integers; their sum equals n once the total absolute rounding error is <1. This proves D11. It is the weaker approximation rate appropriate to N^-2, not the rate o(n^-1/2) in the integer errors required at the inverse-cube scale of X5.

Set k=K/n. Rescale the density of each band and the mass of each row by its own scalar so that its mass is n_i k. This is an intermediate continuous measure for comparison only, not a claimed optimum. Its difference from the true measure has total variation o(n^-1) and exactly zero total mass. The form difference in complementary dual norm is o(n^-1) by bounded traces and compactness. Its diagonal work on every translated critical field is exactly zero: each component lies in the exposure maximum set and longitudinal averaging gives M there. A single pure band already has exact mass for n=N, so no recurrence step is needed. The same argument applies to any specified sequence n satisfying D11.

Inside each band fix a fine finite partition into subbands on which the ratio of upper and lower density is at most 1+epsilon. Give the subbands integer counts by rounding the cumulative fractions of the band's count at the fixed cuts. Move the internal cuts to the exact cumulative quantiles of the rescaled density with these counts. The shifts are O(1/n) since the density is bounded below. The new subbands have the same limiting positive widths and a density ratio at most 1+epsilon+o(1); their assigned mass is exactly an integer multiple of k. Thus no mass defect is left at a macro boundary, even if a count is not a product of two integers.

### 9.2. An exact equal-weight quadrature on one subband

Use a subband of width W, mass m k, integer m proportional to n. Let its mean density be rho_bar=m k/(LW). Choose a positive integer n_x nearest sqrt((sqrt(3)/2)Lm/W), put h_x=L/n_x, h_y=W n_x/m. Then h_y/h_x->sqrt(3)/2, both pitches of order n^-1/2. Use R=floor(m/n_x)-1 regular rows of n_x sites and one final row of m-R n_x sites, between n_x and 2n_x-1. All site strengths are k. Divide the subband by transverse mass quantiles into R regular cells with mass per length p=n_x k/L=rho_bar h_y and one final cell with mass per length p_f in [p,2p). Denote actual widths by h_j and mass centroids by c_j. The regular widths satisfy h_j/h_y=1+O(epsilon)+o(1), the final width is comparable to h_y, and adjacent regular widths differ by o(h_y) uniformly, by continuity and the positive lower density. The centroids differ from the cell midpoints by o(h_y), uniformly.

For a compactly supported second primitive of the transverse error with exact zero first moment, prescribe offsets s_0=s_(R+1)=0 and s_j=p h_j/24 for 1<=j<=R. Move the centroid in cell j by
$$
 \boxed{\delta_j=(s_{j-1}-s_j)/p_j,}\tag{D12}
$$
where p_j=p for the regular cells and p_j=p_f for the last. The first shift is -h_1/24, the interior shifts are o(h_y), and the last is p h_R/(24p_f), smaller than its cell width divided by, for example, twelve for small epsilon and sufficiently large n. Every shifted node is strictly inside its cell. Use uniform longitudinal sites on each regular row with phase alternating by h_x/2; use any uniform grid on the last row with its assigned count. This allows arbitrary m, not just a product or an even number of transverse rows.

Let eta_y be the longitudinal mean of the signed quadrature measure minus the rescaled continuous measure. Its second primitive F(y)=int(y-z)_+ d eta_y(z) has derivative zero at every cell boundary, by exact mass matching. Across a cell it changes by -p_j delta_j, since the unshifted centroid matches the first moment. Thus F=s_j at the right boundary of that cell and F=0 outside the subband. Both total mass and first moment match exactly. On regular interior cells continuity of rho gives, uniformly with t the fractional coordinate within the cell,
$$
 F(y)=p h_j[P(t)+1/24]+o(p h_y),\qquad
 P(t)=-t^2/2+(t-1/2)_+ .
$$
Indeed the unshifted primitive differs from p h_j P by o(p h_y), and the shift changes it by at most p|delta_j|. The left offset s_(j-1) differs from p h_j/24 by o(p h_y). The first and last cells have F=O(p h_y). Direct integration gives int_0^1(P+1/24)=0 and int_0^1(P+1/24)^2=1/720. Consequently nF is bounded in L^2 and weakly null, and the mean-mode tensor energy is
$$
 L\int F^2=
 \frac{L p^2}{720}\sum_{\text{regular interior cells}}h_j^3+o(n^{-2}).
$$
At fixed small epsilon its difference from the corresponding uniform-cell expression L W p² h_y²/720 is bounded by O(epsilon)n^-2+o(n^-2). The bound |F|<=C/n also gives negligible energy on fixed-width collars as their widths go to zero. This is an explicit variable-density correction; merely taking quantile midpoints without D12 could introduce an O(n^-1) nonoscillating primitive.

### 9.3. Nonzero aliases and the scalar tensor bound

Work on the whole longitudinally periodic cylinder with transverse line R. For a signed discrepancy eta with the above zero mean moments in its longitudinal mean, construct a tensor T with eta=div div T as follows. Its mean tensor has only yy component F. For each nonzero longitudinal index with wavenumber k_x, solve (partial_y²-k_x²)^2 phi=eta_k by the line kernel
$$
 G_k(s)=\frac{(1+|k_x||s|)e^{-|k_x||s|}}{4|k_x|^3},
$$
and take the Hessian tensor of phi. Parseval gives the tensor's squared L² norm as L int F² plus L sum_k int conjugate(eta_k) G_k eta_k. This holds distributionally by the explicit Fourier multiplier and extends by density to H² tests. The nonzero modes of the continuous uniform-in-x density vanish.

First omit the final row's nonzero longitudinal aliases, keeping its mean in F. Their squared norm is bounded by C L p_f² (L/(m-Rn_x))³=O(n^-5/2), using the summable reciprocal cubes, so they contribute o(n^-1) in norm. On the regular rows the only nonzero coefficients have wavenumbers k_l=2pi l/h_x, l a nonzero integer, and row weights p(-1)^(l j) in a common phase convention. Their squared tensor norm is exactly
$$
 Lp^2\sum_{l\ne0}\sum_{j,j'=1}^R
 (-1)^{l(j-j')}G_{k_l}(y_j-y_{j'}).
$$
The positions y_j are the shifted centroids. Consecutive spacings are comparable to h_y. For every fixed integer difference d and fixed l, away from the first/final cell,
$$
 (y_{j+d}-y_j)/h_y=d+O(\epsilon |d|)+o(1),
$$
uniformly; this follows by summing the widths and using the centroid and offset estimates. Omitting finitely many endpoint pairs for each fixed difference affects a vanishing fraction of rows. The absolute row sums of the rescaled kernels are bounded uniformly by sums of C(1+|l d|) exp(-c|l d|), since h_y/h_x stays bounded above and below. Multiplication by |l|^-3 gives a summable majorant on all l,d, including d=0. Thus truncation first at fixed l,d, then n->infinity, then epsilon->0 gives the uniform staggered-lattice energy per row up to a scaled error tending to zero. This does not assume a differentiable quantile map.

The uniform expression, combined with the zero-mode primitive, is precisely the Fourier energy per area of the periodically repeated staggered grid with horizontal period h_x, vertical period 2h_y and two equal masses per cell. To check this for l!=0, periodize G_k in y; summing over all integer row differences is the two-row cell energy divided by two. For l=0 the periodic zero-mean second primitive is p h_y(P+1/24), as just derived. Rescale to unit area per site h_x h_y and use absolute convergence of the reciprocal fourth-power sum. As h_y/h_x->sqrt(3)/2 its limit is Q_triangle. Since rho_bar h_x h_y=k exactly, we obtain on this subband
$$
 \limsup n^2\|T\|_2^2\le
 (Q_\triangle+\omega(\epsilon))K^2 LW,\qquad
 \omega(\epsilon)\to0.
$$
The error is uniform over fixed macro partitions with ratios bounded by 1+epsilon: the normalized kernel sums have a common majorant, and the mean expression is bounded by the common relative width error. The lengths and density lower bounds are fixed for each partition; no uniform rate in the number of macro subbands is needed. The regular nonzero modes have x-period h_x and only high frequencies, so nT is weakly null by the mean result and Fourier orthogonality. The negligible final row's nonzero modes are harmless even if its grid frequency coincides with a regular alias.

For completeness the tensor energy near a subband end, including its exterior, has bound O(n^-2 delta)+o_delta(n^-2) in a fixed collar of width delta, with a constant for the fixed partition. For the mean this follows from |F|<=C/n. For the nonzero modes retain the sources within distance 2delta of the collar; their full squared norm is bounded by C L p² h_x³ times their count O(delta/h_y+1), by the row-sum bound. For the distant sources use the Hessian kernel bound C |k|^-1(1+|k s|)exp(-|k s|) and their bounded total mass, which makes the integrated norm exponentially small in delta/h_x. Outside a fixed enlargement of the subband the same exponential estimate applies. Thus the leading tensor norm of the sum over finitely many subbands adds: discard fixed small collars, use the separated interiors and the exponential tails, then send delta to zero after the count limit. This also handles adjacent macro subbands and prevents an uncontrolled cross-work between different pitches.

### 9.4. Pass the scalar tensor to the full plate, with equal strengths

Use the critical orbit u, normalized by G=1, and g=Cu. The regular tensors are longitudinally periodic with pitch h_x; their squared magnitude therefore samples the longitudinal average of g² in the limit, uniformly in transverse height and phase. More explicitly on each period in x replace g² by its value at one point at a cost bounded by its uniform modulus of continuity times the tensor norm; the resulting discrete average over periods tends uniformly to psi(y). The mean-mode tensor is included in the same argument. The energy is localized in the original charged subband up to vanishing collars, where psi=M by U4 and continuity. Thus
$$
 \limsup n^2\|g\,T_{\rm all}\|_2^2
 \le M(Q_\triangle+\omega(\epsilon))K^2|\Omega|.
$$
Here extend g with a smooth fixed cutoff outside a neighborhood of the permitted strip, where the tensors have negligible tails; phase uniformity follows from compactness of the orbit in H² and C^0.

To pass to the installed complementary inverse, pair the signed error against g Cv. Integration by parts with the tensor gives its leading term int T_all:g D²(Cv). For a sequence of unit H-norm complementary maximizers of the scaled error, one may take it weakly null whenever the norm of that scaled error is bounded below: the scaled functionals are weakly null by nT_all weakly null on every fixed H² product. Coercivity and compact embedding then give Cv->0 in C^0 and grad Cv->0 strongly in L^4. Hence the product terms with at most one derivative on Cv and the fixed cutoff terms cost o(1) after multiplying the functional by n; the critical g is bounded in H², so grad g belongs to L^4. On such a sequence the localized principal Hessian energy of the relative gap is bounded by H[v]/D_r+o(1): take a fixed smooth cutoff equal to one on the bands, supported inside the physical overlap. The relative bending determinant integrates to zero on its compact support; the cutoff derivative terms vanish by compactness. The full local positive plate bending density dominates the relative part with coefficient D_r, and geometric and spring terms tend to zero by compactness. This proves the asserted sharp complementary inverse upper bound
$$
 \limsup n^2\|(\mu_n-\mu_*)(u,\cdot)\|_{H^{-1}}^2
 \le M(Q_\triangle+\omega(\epsilon))K^2|\Omega|/D_r .
$$
In this inequality the finite atomic rows are represented by their assigned uniform grids: U9 and their counts proportional to n give norm O(n^-3/2), negligible at this scale. The component scaling of §9.1 contributes o(n^-1) by total variation and trace bounds. The error forms themselves tend to zero in operator norm by weak measure convergence and compact displacement traces. All steps are uniform in the single critical phase orbit.

Direct diagonal work is o(n^-2): the longitudinal mean matches exactly because every node and every component lies in the original exposure maximum set, total mass is K, and the continuous measure has no longitude dependence. The nonzero longitudinal aliases cost O(K n^-5/2) by T5, since all area row counts are of order sqrt(n) and the finite atomic row counts of order n. This includes the adjusted last row and moving internal subband boundaries.

By U8 a common increase of all spring strengths, of total excess (Q_triangle K²|Omega|/D_r + any positive tolerance)n^-2, pays the leading squared error after taking the macro ratio epsilon sufficiently small. Positivity of M and the stipulated carrier orbit give stability on the whole cone, not just on that orbit; the complement remains coercive. The common scaling preserves identical springs and exact counts. Take the partition refinement limit after the count limit (or a slow diagonal choice); n/N->1 and D8 give D10. No trial plate mode truncation or pressure separation is used. The proof includes actual varying continuous density, arbitrary integer block counts and finite row masses. It still excludes infinitely many components, densities not bounded away from zero on their bands, and prescribed exactly-n arithmetic not satisfying D11. It does not solve a moving shrinking/attached band or a fixed-mixed next term.

As a corollary, under input G and the stated support hypotheses the equal-strength price relative to freely chosen strengths is the exact fixed-target coefficient ratio
$$
 \boxed{\frac{C_{\rm equal}}{C_{\rm free}}=
 \frac{K^2|\Omega|}{(\int_\Omega \rho^{2/3}dA)^3}\ge1 .}\tag{D13}
$$
Equality requires no row mass and constant positive areal density almost everywhere, by Holder. In the area regime a finite number of atomic row components are not a source of an additional inverse-square rounding penalty when at-most counts are allowed; D11 is the reason. They still consume their fixed fractions of the sites. D10 is not a claim that the reference geometries actually possess a positive band. The sign of C17 remains open outside F22.
