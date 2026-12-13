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

## 10. Connected support, vanishing density and exact integer counts

Use the fixed target, positive clearance, simple carrier orbit and coercive complement of §9. All displacements are still full plate fields. A component here means a **connected component of the transverse support**, with its endpoints included. The following extension distinguishes attachment from separation.

Suppose there are finitely many components, each either a single row or a nondegenerate closed interval. On the latter allow finitely many positive row atoms, including at the ends, and a finite partition into subintervals with continuous strictly positive areal density in the interior of each. Assume finite one-sided limits, possibly zero or unequal. Split at all atoms. The one-sided condition at each end of a subinterval, in physical distance $z$ from that end, is
$$
 \rho\ge c z^\alpha,\qquad c>0,\qquad 0\le\alpha<2
 \tag{D14}
$$
in some neighborhood, with constants allowed to differ. Alternatively one may omit D14 on a side if the actual squared critical gap has uniform longitudinal coefficient bound $C(1+|k|)^{-p}$ there and D14 holds with $\alpha<p-3$, $p\ge5$. The universal case uses T5. A further version for faster Fourier decay is specified below. Let $p_j$ now denote the **whole component mass** divided by $K$, not the separate row or subband proportions. Put
$$
 \mathcal A=\frac{\mathcal Q_2 K^2|\Omega|}{D_r},\quad
 \mathcal B=\frac{Q_\triangle K^2|\Omega|}{D_r},\quad
 d_n=\operatorname{dist}_\infty(np,\mathbb Z^s).
$$
Here $s$ counts connected components and the positive area is nonempty. Write $K_{[n]}^{=}$ for the infimum with exactly $n$ equal springs, allowing their common stiffness to be optimized. There are constants $c_*,C_*>0$ independent of the integer sequence such that
$$
 \boxed{\mathcal A+c_* d_n^2-o(1)
 \le n^2(K_{[n]}^{=}-K)
 \le \mathcal B+C_*d_n^2+o(1).}\tag{D15}
$$
Thus D10 holds for at-most counts in this class. Under scalar input G, the following equivalence holds on every subsequence:
$$
 \boxed{ n^2(K_{[n]}^{=}-K)\longrightarrow\mathcal A
 \quad\Longleftrightarrow\quad d_n\longrightarrow0. }\tag{D16}
$$
In particular a connected band with attached or embedded rows has the sharp coefficient for every count tending to infinity. For separated components the liminf is $\mathcal A$ and the limsup is strictly greater under G. Indeed D11 gives recurrence, but convergence of $np$ to zero on the torus for all successive integers would imply $p=0$ on that torus. This argument gives a strict arithmetic obstruction even if there are unused exposure maxima in the gaps.

### 10.1. Paying for a missing integer in addition to the area term

Here is a useful strengthened D3. For a feasible sequence with excess $O(n^{-2})$, let $\Delta=\mu_n-\mu_*$ and fix finitely many smooth transverse tests $\chi$ supported strictly in the physical overlap. For each of these tests,
$$
 n^2\delta_n\ \ge\ \mathcal A+
 c_\chi\left(n\int\psi\chi\,d\Delta\right)^2-o(1),
 \qquad c_\chi>0 .\tag{D17}
$$
As in D3 use the Riesz field $q$ on finitely many small interior squares and add $a\chi/n$ to the multiplier $tq$ in the relative variation. Both signs of $a$ are admissible for large $n$ for bounded parameters. U6 bounds $n\int\psi\chi\,d\Delta$ (or apply the two signs directly to U5). The extra averaged linear gain is $2a n\int\psi\chi\,d\Delta$ in the scaled inequality and the quadratic cost is bounded above by $C_\chi a^2$ with $C_\chi$ fixed positive. The cross term vanishes in the successive limits of small squares. Indeed $nq$ has bounded $H^2$ norm and $H^1$ norm $O(l)$, so it tends weakly to zero in $H^2$ as the maximum side $l$ tends to zero, uniformly for the admissible $n$ by the clamped estimates. Multiplication by a fixed $H^2$ field preserves weak convergence by the two-dimensional product bound. Compactness of translates gives uniformity and the spring cross term is controlled by the sup bound $O(l)$. Thus after optimizing $a$ one retains a strictly positive multiple of the squared scalar defect in addition to the D3 contribution. More formally pass to a subsequence realizing the lower limit of the difference in D17, then apply D3 and D8 on each fixed family, exhaust the positive bands with $l\downarrow0$ and send the density oscillation to zero. The finitely many atom levels do not reduce the exhausted area. This proves D17 simultaneously for any fixed finite list by taking the minimum constant and the maximum squared defect.

Choose one cutoff per component equal to one in a small closed neighborhood and zero outside a larger disjoint neighborhood. Choose a further nonnegative test supported away from the support, one on the remaining compact part of the permitted strip outside the small neighborhoods. By U5 every actual point has $M-\psi=O(1/n)$ since its mass is $(K+\delta_n)/n$. If even one lies in the remaining part, the extra test gives a scaled defect at least $KM/2$ for large $n$. Otherwise all points have definite component labels. For the component tests the scaled defect is
$$
 MK(n_j-np_j)+O(1/n)
$$
by U5 applied to the **sum** of the exposure deficits. Taking the largest defect proves the lower bound since $d_n\le1/2$. This also shows that at sharp equality all points eventually lie in any fixed neighborhood of the support, even if that neighborhood omits some exposure maxima.

### 10.2. Transfer rounding within one connected component

Choose integers $n_j$ summing to $n$ with $\max|n_j-np_j|\le C_s d_n$. Indeed if $sd_n<1$ use nearest integers, otherwise use cumulative rounding. With $k=K/n$ rescale each component to mass $n_j k$. The signed smooth-scale error has total variation $O(d_n/n)$, zero total mass and zero diagonal work on each translate, as in §9.1. In a band component round the mass of every atom **up** to the next multiple of $k$, taking the missing amount from one incident continuous interval. At each internal join between positive pieces round the cumulative mass to an integer multiple of $k$ by transferring at most $k$ between its two sides. Equivalently, after the atoms are rounded, round cumulative continuous masses in order and put each correction on a shrinking collar of the corresponding join. For a positive increment add uniform longitudinal mass distributed proportionally to the density on that collar and subtract it on the opposite side. Use disjoint one-sided collars each of continuous mass $\sqrt n\,k$ before correction. They exist and shrink by positivity on each open piece. The relative density change is $O(n^{-1/2})$ and nonnegativity holds. If a collar is used twice, combine the two corrections, each of size at most $k$. Components consisting of a single row need no such repair.

All these internal transfers have norm $o(1/n)$ on $H^2$ tests by uniform continuity of its unit ball on the compact plate, and have exactly zero orbit diagonal since the exposure is constant on the entire component. Thus each continuous piece now carries an integer number of equal masses without shifting its ends. These transfers are intermediate continuous comparisons only. Physical atoms use uniform longitudinal grids with their assigned counts. Touching a positive band causes no leading cross term because the atomic grid error is $O(n^{-3/2})$ by U9 before combination. The continuous rescaling error of order $d_n/n$ has negligible cross term with the regular area construction: multiplied by $n$ it lies in a fixed finite-dimensional bounded set of functionals for each translate, whereas the scaled regular error is weakly null by §9.4. Uniformity follows from compactness of the orbit. This yields a quadratic, rather than linear, upper penalty in D15.

### 10.3. A count construction at a low-density end

Trim a short interval of length $\ell$ at any vanishing end and move its **inner** boundary to a cumulative integer quantile, a shift $O_\ell(1/n)$. The rest is covered by §9 on fixed positive subbands. The small multiplicative density changes above preserve its ratio bounds. In the trimmed part use the following construction with its actual integer count $m$. For fixed $\ell$ this count grows proportionally to $n$. Its ordered unit quantile cells have mass $k$ each. Choose a power of two $m_0$ between $m/4$ and $m/2$ and divide the list into at most four consecutive groups of sizes comparable to $m_0$ by using $\lfloor m/m_0\rfloor$ nearly equal groups. Recursively split a group of count $j$ into $\lfloor j/2\rfloor,\lceil j/2\rceil$ whenever its physical width $w$ satisfies $jw>L$. Singletons eventually pass since $\ell<L$. Each terminal group is represented by a uniform longitudinal row of $j$ sites at its mass centroid. It satisfies $jw\le L$.

The terminal groups obey
$$
 \sum_{\rm leaves}1/j\le C\ell/L+o_\ell(1).\tag{D18}
$$
To see this charge each leaf to its parent which failed the width test, except for the bounded number of roots with reciprocal counts $O_\ell(1/n)$. The sum of reciprocal counts over all failed nodes is bounded by a constant times the sum over **minimal** failed nodes (those with no failed children). Assign each failed node to any minimal failed descendant. Along any ancestral chain each child has at most two thirds the count of its parent, hence a geometric sum. The minimal failed intervals are disjoint and their widths exceed $L/j$. A child count is at least one third the parent count. This proves D18 even if the density oscillates.

The zero Fourier mode of the signed quadrature error on each group has a second primitive supported there by exact mass and centroid. Its sup norm is at most $kjw/L\le k$. Thus its summed squared tensor norm is $O(k^2 L\ell)$. For the nonzero modes choose independent uniform row phases temporarily. The off-row terms have expectation zero. By the line inverse $1/(4|\xi|^3)$ each row contributes at most $C k^2 L^2/j$ in squared tensor norm. By D18 some phases give a total $O(k^2 L\ell)+o_\ell(k^2)$ in squared norm. This choice is independent of the translated displacement. The tensor bound controls the entire complementary residual against $g Cv$ by the product inequality, with a constant independent of $\ell$.

For the diagonal estimate D14 implies **every** interval of width $w$ in this end has mass at least $c' w^{1+\alpha}$, including the small rescalings. A failed parent thus satisfies $j\ge c'' n^{1/(2+\alpha)}$, since $w>L/j$. This holds with a changed constant for its children. T5 gives a diagonal alias bound $C k\sum j^{1-p}$, where $p=5$ normally. For clarity, D18 alone would require a stronger exponent restriction. To recover the full D14 range use the following finer count by scale.

For a dyadic size $J\le j<2J$ of failed nodes, split into at most two generations of pairwise disjoint intervals (two consecutive splits reduce counts to at most $\lceil j/4\rceil$, and small counts are absent for large $n$). If the nearer end of such an interval has coordinate $z$ from the vanishing endpoint, its mass is at least $c'z^\alpha L/(2J)$ and at most $2Jk$. For $\alpha>0$ this gives $z\le C(J^2/n)^{1/\alpha}$. Disjointness and width $>L/(2J)$ give at most
$$
 C\left(1+J(J^2/n)^{1/\alpha}\right)
$$
nodes there, also at most $C_\ell J$ for the trimmed interval. The leaves are bounded by twice this count at comparable parent size. For $J\ge\sqrt n$ the resulting sum of $j^{1-p}$ is $O_\ell(n^{(2-p)/2})$. Below $\sqrt n$ sum the first bound from $J\gtrsim n^{1/(2+\alpha)}$. The two geometric sums are bounded by
$$
 C_\ell(1+\log n)\left(n^{(1-p)/(2+\alpha)}+n^{(2-p)/2}\right)=o(n^{-1})
$$
for $\alpha<p-3$ and $p>4$. At $\alpha=0$ only $J\gtrsim\sqrt n$ occurs. Consequently the actual diagonal error is $o(n^{-2})$ with no assumption on the signs of the aliases.

Combine these estimates with §9.4, first letting $n$ grow, then letting the regular partition error and the trimmed lengths tend to zero. The trimmed scaled residual costs $O(\sqrt\ell)$ in norm, so all its cross terms disappear. A common increase of stiffness as in U8 proves D15. The original at-most law follows by D11 applied to connected components. The proof still needs quantitative control of aliases for an arbitrarily flat zero, and it does not evaluate the exact excess on every nonresonant integer sequence.

### 10.4. A separate condition permitting flat ends

One can instead assume an exponential bound $C\exp(-\gamma |k|)$ on the squared-gap coefficients in an end interval and the following lower bound on continuous mass for all subintervals of small width $w$ there:
$$
 \mu_*(\mathbb T_L\times I)\ge c w\exp(-C_0 w^{-\theta}),\qquad 0<\theta<1.
$$
For instance a density bounded below by $c'\exp(-C' z^{-\theta})$ satisfies the mass condition by using the farther half of each interval. The failed-parent test gives $j^2\exp(C_0(j/L)^\theta)\ge c' n$. Hence every leaf count grows faster than $\log n$. The sum of the aliases is bounded by total mass times a constant times the largest exponential tail, and is smaller than every inverse power of $n$. No derivative of a density at its zero is used. This is a conditional alternative. Exponential trace decay is not inferred from contact regularity alone.

### 10.5. Count schedules with a bounded allowance

Under G let $0\le B_N=o(N)$ be an integer allowance. The sharp D10 coefficient for a count chosen between $N-B_N$ and $N$ holds along any sequence precisely when
$$
 \min_{N-B_N\le n\le N} d_n\longrightarrow0.\tag{D19}
$$
This follows from D15 since $n/N\to1$ uniformly in the window. For any diverging allowance the condition holds by the fixed-accuracy bounded return gaps in D11. For a fixed allowance $B$ over **all** large $N$ it holds exactly for rational component proportions with least common denominator $q\le B+1$. In the rational case every block of $q$ consecutive counts contains a multiple of $q$, and shorter blocks can avoid it by a fixed positive distance. Otherwise the closure of $Np$ on the torus is an infinite compact group. Choose a point different from $jp$ for all $0\le j\le B$; arbitrarily late visits to a small neighborhood of it miss every allowed return. This proves the assertion, including the one-component case $q=1$. The allowance counts unused connectors and never changes the physical contact constraint.

## 11. The coefficient of the integer penalty at a fixed target

This section computes the quadratic price left between the two constants of D15 for a class with regular contact. It also treats a purely atomic design at the scale where arithmetic and the cubic grid error compete. The rules are identical positive springs, with free positions in the **whole** permitted strip. All tests use the full plates.

### 11.1. Scope and formulas

Retain the fixed strict target, positive clearance and coercive carrier complement of §9. Allow the finite components and end conditions of §10, or only finitely many distinct positive rows with that same coercivity. Require

1. the entire maximum set of $\psi$ on the permitted interval to equal the support of $\beta$ (no uncharged maximizing levels),
2. a $C^2$ exposure near every isolated row, with one-sided expansion at a permitted cut,
3. one of the contact recoveries below, with a bounded gap-preserving correction to the prescribed carrier as in [X17–X20](FINITE_COUNT_CLOSURE.md).

The second condition follows also from the local trace bounds T3 in the original problem. The first is a real restriction. We do not impose an exposure gap next to a band end. Weights, pressures and carrier are normalized at $G[u]=1$. Write $A=Q_{\mu_*}$, $E$ for the carrier complement, $H=A|_E$, $Z$ for the full physical zero set, and $M=\max\psi$.

Use the closed cone $\mathcal V=\{v\in E:Cv\ge0\text{ on }Z,\ A(u,v)=0\}$ and $H_c=H$ if radial zero-work directions are dense there, including X18 and X19. For X20 use $\mathcal V=E_Z$ and the augmented form
$$
 H_c[v]=H[v]+\sum_\Gamma\int_\Gamma
 \frac{p_\Gamma}{2a_\Gamma}|\partial_n Cv|^2\,ds .
$$
These are alternatives. In X20 the normal trace is a curve trace. It is never a point port. The two properties used below, with $\tau\downarrow0$, are:

- For bounded $v_\tau\rightharpoonup v$ in $E$ with $u+\tau v_\tau$ feasible and $A(u,v_\tau)=O(\tau)$, $v\in\mathcal V$ and $\liminf 2A(u,v_\tau)/\tau\ge H_c[v]-H[v]$.
- Each $v\in\mathcal V$ admits such a sequence with strong convergence and equality in the limit.

For radial density these follow from the nonnegative first variation and a diagonal choice of radial approximants. For X20 these are exactly the normal-coordinate lower estimate and the smooth quadratic lift of its proof, which apply to any bounded feasible sequence and any direction, respectively. Translate the whole statement for a different phase.

Let $S_i$ be the connected transverse components and $p_i=\beta(S_i)/K$. For $a\in\mathbb R^s$ of sum zero define the following transverse distributions $\eta$ in $H^{-2}$ (dual of $H^2$ on a fixed open neighborhood of the permitted strip). The action is on a scalar test $q$.

- On every interval component allow **all** such distributions supported there with mass $Ka_i$. Mass means evaluation against a smooth cutoff one near that component and zero near the others.
- At a singleton $y_i$ of mass $b_i$ use $Ka_i q(y_i)+m_i q'(y_i)$. If $\psi'(y_i)\ne0$ impose $m_i=0$. At a stationary cut the sign of $m_i$ must point into the strip, with no sign constraint at interior points.

Write $\mathcal T(a)$ for their sum class. Define
$$
 L_\eta(v)=\eta\!\left(y\mapsto \langle g\,Cv\rangle_x\right),\qquad
 J(\eta)=\sup_{v\in\mathcal V}\{-H_c[v]-2L_\eta(v)\},
$$
$$
 \boxed{P(a)=\frac1M\min_{\eta\in\mathcal T(a)}
 \left[J(\eta)+
 \sum_{\text{stationary singletons }i}
 \frac{-\psi''(y_i)}{2b_i}m_i^2\right].}\tag{D20}
$$
Here $g=Cu$. Boundedness of $L_\eta$ follows by the $H^2$ product estimate and longitudinal averaging. The sign convention on $m_i$ is a physical first moment. A stationary flat row has zero direct penalty but still enters the complementary inverse. Put
$$
 P_n=\min_{\sum n_i=n,\ n_i\in\mathbb Z_{\ge0}}P((n_i-np_i)_i).
$$
When there is a positive band, the result is
$$
 \boxed{\mathcal A+P_n-o(1)\ \le\
 n^2(K_{[n]}^{=}-K)\ \le\ \mathcal B+P_n+o(1).}\tag{D21}
$$
Thus with scalar input G, $n^2(K_{[n]}^{=}-K)=\mathcal A+P_n+o(1)$ even if the residues do not converge. Without any band the result is independent of G:
$$
 \boxed{K_{[n]}^{=}-K=
 \frac{P_n}{n^2}+\frac{C_R}{n^3}
 +o\left(\frac{d_n^2}{n^2}+\frac1{n^3}\right),\quad
 C_R=\frac{H_I L^2 K^3}{D_r}\sum_i b_i^{-1}.}\tag{D22}
$$
Here $d_n$ is the **count** distance of D15, not the distance in mass fractions used in X11. The cubic coefficient in D22 is a separate sharp term when $d_n=O(n^{-1/2})$. For larger errors the stated remainder does not isolate a cubic correction after the quadratic approximation. X14 subtracts the exact biased price in its own two-row case and is stronger at that finer scale.

### 11.2. Positivity and a Green matrix evaluation

There are fixed constants $c,C>0$ with
$$
 c\|\eta\|_{-2}^2\le J(\eta)\le C\|\eta\|_{-2}^2.
$$
For the lower bound use relative change $gq(y)$ with a cutoff compact in the open overlap and opposite half-displacements. Correct its carrier with a gap-zero field. Both signs are radial zero-work directions since they multiply the original gap by a positive factor for sufficiently small amplitude. Their $H_c$ norm is bounded by $C\|q\|_{H^2}$, also for X20 by bounded trace. Their pairing is $\eta(\psi q)=M\eta(q)$, since $\psi=M$ on intervals, its derivative vanishes at stationary atoms and the other atoms have no derivative term. To justify the interval assertion, the annihilator in $H^2$ of smooth test densities in the open interval consists of functions zero there, with both value and first derivative zero at the ends. Such functions are approximable by functions vanishing on a neighborhood of the closed interval by the clamped $H^2_0$ characterization on its exterior (extend away from the fixed outer boundary). Hence every distribution supported in the closed interval annihilates them. Optimizing the signed scalar multiple proves the bound. The upper bound is coercivity.

The class is weakly closed and $J$ is weakly lower semicontinuous as a supremum of continuous affine functionals. This proves attainment. Fixed smooth unit-mass densities and unit row atoms give $P(a)\le C|a|^2$, while cutoff tests give $P(a)\ge c|a|^2$. Convexity and finiteness give continuity on the sum-zero space. Scaling gives positive homogeneity of degree two. Nearest cumulative rounding as in D15 and these bounds show $P_n\asymp d_n^2$, and only offsets $|n_i-np_i|\le C d_n$ need be considered for minimizers.

When $\mathcal V$ is a linear space and no one-sided moment is free, D20 is a quadratic form. Choose representatives $e_i$ of unit changes of mass fraction against the last component, with zero moment, so $\eta=\sum_{i<s}a_i e_i+z$ where $z$ has zero component masses. The Gram form is
$$
 B(\eta,\xi)=\langle L_\eta|_{\mathcal V},H_c^{-1}L_\xi|_{\mathcal V}\rangle
 +\sum_i[-\psi''(y_i)/(2b_i)]m_i(\eta)m_i(\xi)
$$
with the sum restricted as in D20 and the inverse taken **on** $\mathcal V$. With independent nuisance directions $z_j$ spanning the zero-mass space or a nested dense list there, the answer is
$$
 \boxed{P(a)=\frac1M\lim_{k\to\infty}
 a_{<s}^T(B_{ee}-B_{ez}B_{zz}^{-1}B_{ze})_k a_{<s}.}\tag{D23}
$$
Omit the subtraction for an empty nuisance space. The minimum decreases to the exact one by density and continuity. Smooth zero-mass directions in the open positive pieces suffice, by the annihilator argument and correction of the mass with a fixed bump. The countable directions can use smooth approximations to point masses at rational interior points. The Gram entries use the X18 projected Green construction with $H_c$ in place of $H$ when appropriate. For finite rows no transverse limit is needed. One-sided moment variables use a finite constrained quadratic minimization instead, enumerating faces when $\mathcal V$ is linear. For X19 with unused isolated zero-pressure contacts the projection in $J$ is onto a cone as in X17. Fixed finite-dimensional outer truncations then use a piecewise quadratic projection on the finitely many trace inequalities after eliminating the equality traces. Formula D20 remains valid. These are closed limits in continuous critical data, without a claim of elementary dependence on the sheet constants.

### 11.3. Compactness at the arithmetic scale

Use $\tau=1/n$ in D21 and $\tau=\max(d_n/n,n^{-3/2})$ in D22. The available comparison bounds D15 and X11 permit restriction to excess $\delta=O(\tau^2)$. Write $\beta_n$ for the transverse marginal of a competing layout. U6 gives boundedness of $(\beta_n-\beta)/\tau$ in the indicated dual norm. Pass to a weak limit $\eta$. U5 bounds $\int(M-\psi)d\beta_n$ by $M\delta$, so each point has exposure deficit $O(n\tau^2)=o(1)$. By strictness away from the support, all sites lie eventually in arbitrary fixed neighborhoods of the components. Testing cutoffs gives bounded
$$
 a_{n,i}=(n_i-np_i)/(n\tau)\to a_i
$$
on a subsequence, and $\eta$ has masses $Ka_i$. The difference from using the actual spring value $(K+\delta)/n$ in this calculation is $O(\delta/\tau)$. The limit is supported on the original closed components.

At an isolated point the only continuous point-supported distributions on $H^2$ in one dimension are value and first derivative. This follows also by clamped approximation of functions with both traces zero. Testing a local linear function identifies $m_i$ as the limit of the first moment divided by $\tau$. At a cut it has the required sign. A nonzero inward slope forces absolute first moment $O(\tau^2)$ by the direct deficit. At a stationary row the one-sided or two-sided Taylor expansion and the inequality between the second moment and squared first moment divided by mass give
$$
 \liminf \tau^{-2}\int(M-\psi)d\beta_n
 \ge \sum_i\frac{-\psi''(y_i)}{2b_i}m_i^2.
$$
For zero curvature use nonnegativity. No expansion at density endpoints is needed.

### 11.4. Lower bound with two simultaneous corrections

For any fixed $v\in\mathcal V$ use the strongly recovering $v_\tau$ of §11.1 and translate $w_\tau=u+\tau v_\tau$ through the whole circle. Writing $Q_n$ for the competing form, the averaged expansion is
$$
 \mathbb E Q_n[w_\tau]
 = M\delta-\int(M-\psi)d\beta_n
 +\tau^2\{H_c[v]+2L_\eta(v)+o(1)\}.
$$
Indeed the linear spring difference pairs the bounded scaled marginal with a strongly converging $H^2$ product, and the remaining quadratic perturbation tends to zero by compact trace convergence.

A second test is needed **on these very same fields**. In the area case use the D3 direct sum of compact clamped tests with multipliers $tq$ supported inside the positive pieces. Apply the relative change $-t(Cw_\tau)q$ instead of $-tgq$. This preserves feasibility. The norm of $q$ is $O(\tau)$ and that of $q/\tau$ in $H^1$ is $O(l)$ as in D17. Hence all bilinear terms of order $\tau^2$ between the macro correction and the local variation tend to zero on the scaled level after the square size tends to zero. In detail the corrections divided by $\tau$ coming from $v_\tau$ converge strongly, while products with $q/\tau$ converge weakly to zero in the successive limits. The term involving $A(u,(Cv_\tau)q/\tau)$ obeys the same estimate with a fixed bounded lift to opposite sheet changes. All spring terms in these cross estimates are bounded by the vanishing sup norm of $q/\tau$ times a uniform constant. For the principal linear term with $gq$, stationarity is exact and averaging uses $\psi=M$ on the squares. Thus the optimization and exhaustion of D3 and D8 subtract at least $M\mathcal A/n^2$ at leading order from the displayed upper bound on trial work.

In the row case use the U7 tests and the lower argument of [U2 §4](ALL_TARGET_DISCRETENESS.md) with fixed disjoint bands. The counts satisfy $n_i/n\to p_i$. The additional multipliers are fixed multiples of $n^{-3}q_i$. They have $H^2$ norm $O(n^{-3/2})$, first derivative $O(n^{-2})$ and amplitude $O(n^{-3})$. Dividing by $\tau$ hence gives a weakly null family. The same product estimates remove their cross terms, even at the arithmetic crossover. All points in the chosen bands approach their own rows, so the projection interpolation and the quadratic estimate of U7 give the gain
$$
 \frac{M H_I L^2}{D_r n^3}\sum_i b_i^2/p_i^3
 =\frac{M C_R}{n^3}
$$
up to $o(\tau^2)$ after shrinking the bands. If $n^{-3}=o(\tau^2)$ this step can be omitted.

Nonnegativity now gives the desired sum by taking the supremum over $v$ and then using D20 at the limiting $a$. Continuity of $P$ and positive homogeneity replace $\tau^2P(a)$ by $P((n_i-np_i)_i)/n^2+o(\tau^2)$ on each such subsequence. The competitor's integer vector can only cost more than the minimum.

### 11.5. Upper bound with the same coefficient

Choose integer offsets minimizing $P_n$. They give bounded $a_n$ by §11.2. On any subsequence let $a_n\to a$ after extraction. Begin at total mass $K$ and choose directions with cost arbitrarily close to D20 at $a$. On interval components use smooth signed densities compactly supported inside the positive pieces, correcting their masses by $K(a_{n,i}-a_i)$ times fixed unit bumps. They approximate the required distributions by §11.2. For each fixed approximation, adding $\tau$ times these densities preserves positivity eventually. On isolated rows use mass $b_i+\tau Ka_{n,i}$ and shift by $\tau m_i/b_i$. This remains permitted. These changes produce exactly the component masses $Kn_i/n$. The continuous transverse change divided by $\tau$ converges **strongly** to the chosen direction in the dual norm, since first-order translation of a point mass has remainder $O(|\text{shift}|^{3/2})$ on the $H^2$ unit ball. The direct deficit divided by $\tau^2$ tends to the sum in D20. The longitudinally uniform form difference applied to $u$ and divided by $\tau$ thus converges in dual norm to $L_\eta$ for the chosen approximation, by bounded multiplication and averaging.

Discretize these intermediate components with $n_i$ equal sites. The proof of §§9–10 is unchanged for a fixed smooth perturbation multiplied by $\tau$ supported on compact positive interiors. On trimmed bands the same density ratios and one-sided bounds hold, and the internal transfers are $o(1/n)$ in dual norm and have zero diagonal work. The diagonals of all area and row grid errors are $o(\tau^2)$ by T5 and §10.3, using the squared gap of the **original** critical field, including on shifted rows. Denote the remaining linear error on $u$ divided by $\tau$ by $R_n$, using coordinates translated back to the phase of $u$. In the band case the construction gives
$$
 R_n\rightharpoonup0,\qquad \limsup\|R_n\|_{H^{-1}}^2\le M\mathcal B .
$$
Here and below $H^{-1}$ denotes the dual of the complementary energy. For the shrinking end collars use a diagonal choice so their scaled norm tends to zero and regular interiors are weakly null as in §9.4. In the row case U9 gives
$$
 \|R_n\|_{H^{-1}}^2=\frac{M C_R}{n^3\tau^2}+o(1),\qquad R_n\rightharpoonup0.
$$
Indeed the row levels converge to separated interior limits, and the rescaled modal inverse and trace estimates of U9 are uniform there. Bounded frequencies have $O(n^{-3})$ linear alias error before scaling, so density of finite harmonics proves weak convergence. All assertions hold along arbitrary phase sequences by compactness of translates, or translation of the uniform dual estimates.

Increase all strengths proportionally by total $\Delta=O(\tau^2)$. Suppose feasibility fails. The complementary form stays coercive by weak convergence of the measures and compact trace embedding. Thus a negative field can be scaled to $u+\tau v_n$ in translated coordinates with $v_n\in E$ bounded: the direct work at $u$ is $O(\tau^2)$, the linear difference is $O(\tau)$ and $A(u,v_n)\ge0$ by feasibility of the field on the physical cone. The same inequality gives $A(u,v_n)=O(\tau)$. Pass to $v_n\rightharpoonup v$. The complement energy splits as $H[v]+H[v_n-v]+o(1)$. Apply §11.1 to the reaction work. The macroscopic linear term gives $2L_\eta(v)$ and
$$
 H[v_n-v]+2R_n(v_n)\ge-\|R_n\|_{H^{-1}}^2+o(1)
$$
by weak nullity on $v$. Hence the possible loss is at most the D20 charge times $M\tau^2$ plus the grid term. The proportional increase adds $M\Delta+o(\tau^2)$. Taking $\Delta$ equal to the proposed upper bound plus an arbitrarily small positive multiple of $\tau^2$ contradicts negativity after choosing the approximation errors smaller. This proves D21 and D22 on every subsequence.

### 11.6. Examples and interpretation

For two components in the linear case without one-sided moment constraints put $p=p_1$ and let $b_{\rm eff}=P(1,-1)$. Then
$$
 P_n=b_{\rm eff}\,\operatorname{dist}(np,\mathbb Z)^2.
$$
For fixed levels at the two extreme cuts with nonzero exposure slopes the nuisance space is empty, and $b_{\rm eff}=K^2\|\ell|_{\mathcal V}\|_{H_c^{-1}}^2/M$. At $p=1/2$ odd counts contribute $b_{\rm eff}/4$ at order $n^{-2}$, exactly X18 or X20, and even counts give X5. With two separated positive band components the same distance law uses the Schur complement, which permits **redistribution throughout both bands**. Under G and irrational $p$, all subsequential values of the scaled exact-count excess fill $[\mathcal A,\mathcal A+b_{\rm eff}/4]$ by density of the irrational rotation. For $p=l/q$ in lowest terms they form the finite set $\mathcal A+b_{\rm eff}\min(j,q-j)^2/q^2$, $0\le j<q$.

For more components, rounding each fraction independently need not minimize the effective quadratic form. D23 defines the metric for the constrained nearest-integer problem. For a fixed allowance of unused springs take the least of the finitely many resulting leading costs, with the actual count in each denominator. These are conditional fixed-target formulas. Neither strict absence of spare maxima nor regularity of the contact response is being deduced from the count data.

### 11.7. At-most schedules and a check on contact assumptions

For pure rows let $W_n=P_n/n^2+C_R/n^3$. Then
$$
 \boxed{ K_N^{=}-K\sim\min_{1\le n\le N} W_n. }\tag{D24}
$$
Indeed $W_n$ is comparable to the whole remainder scale in D22, tends to zero, and is positive. Any minimizing counts for either problem diverge since bounded counts have a strict positive gap by U1 and compactness. Thus the relative remainder can be squeezed uniformly on the relevant tail. This refines the order comparison X11 under the additional assumptions of §11.1. It does not identify a single minimizing count when leading candidates tie.

If the second-order contact recovery of §11.1 is unavailable, one can retain rigorous brackets. Use $H_c=H$ and in D20 compute $P^-$ with the closed radial cone of X17, $P^+$ with its full critical cone. Use each one's own integer minimum. Then D21 holds with $P_n^-$ below and $P_n^+$ above. The corresponding bounds for D22 are
$$
 C_R/n^3+P_n^-/n^2-o(\tau^2)
 \le K_{[n]}^{=}-K\le
 C_R/n^3+P_n^+/n^2+o(\tau^2).
$$
For the lower tests only radial approximation is needed. For the upper estimate the first variation may be discarded after using it to put the weak limit in the critical cone. Both projections still see the two signed multiplicative tests of §11.2. Agreement follows, for instance, if at a lower minimizing distribution the projection on the full cone is radial in closure. In the curve case X20 the curvature form gives a sharper result than these brackets.

The strict support hypothesis remains necessary for the **argument** identifying labels. A neutral unused level could carry a bounded number of complete springs with no first-order exposure loss. D15–D19 still apply without assuming away such levels. The distinction prevents interpreting D20 as an unconditional formula for an arbitrary unilateral optimizer.

## 12. Stopping transverse refinement before longitudinal aliasing dominates

In §§10–11 retain the finite-component, regular interior, fixed-load and mechanical hypotheses. The following replaces **only** the one-sided lower density condition. Write $p\ge5$ for the uniform squared-gap Fourier decay exponent there. Then the polynomial range of D14 can be enlarged to
$$
 \boxed{0\le\alpha<
 \alpha_p=\frac{3p-9+\sqrt{(3p-9)^2-8}}4 .}\tag{D25}
$$
For T5 this is $(3+\sqrt7)/2$. With uniform exponential squared-gap Fourier decay an alternative is
$$
 \boxed{\rho(z)\ge c_0\exp(-C_0 z^{-\theta}),\qquad 0<\theta<3/2.}\tag{D26}
$$
Unlike the general interval-mass formulation in §10.4, D26 uses distance to the designated end. Neither bound assumes monotone density. These extensions leave the constants and the hypotheses on recovery, arithmetic labels and scalar input G unchanged.

**Proof.** In each trimmed end of §10.3 stop splitting as soon as either $jw\le L$ or $j\le J$, with integer $J\to\infty$, $J=o(\sqrt n)$. Keep the same centroids and independent longitudinal phases. For fixed trim and sufficiently large $n$ the root counts exceed $J$. Every leaf has at least $J/2$ sites and every split still fails the width test, so D18 and the nonzero-mode estimate hold unchanged. Call leaves with $jw>L$ wide. Their additional squared zero-mode tensor cost divided by $k^2$ is bounded by a fixed multiple of
$$
 J^2\sum_{\rm wide}w^3
$$
by integrating the squared second-primitive bound of §10.3 on each disjoint interval. Here $k\asymp1/n$ is the common spring strength. It suffices that this expression tend to zero. Bounding all the widths by $L/j$ would discard this extra freedom.

For D25 it suffices to handle $\alpha\ge p-3$. Choose $J=\lceil n^\delta\rceil$ with
$$
 \max\left\{\frac1{p-1},\frac{\alpha-1}{\alpha(p-2)-2}\right\}
 <\delta<\frac3{5+2\alpha}.
$$
Indeed the second lower bound dominates the first when $\alpha\ge p-3$, and the resulting strict condition is $2\alpha^2+(9-3p)\alpha+1<0$. Set $W=(J/n)^{1/(1+\alpha)}$. Each wide interval has mass at most $C J/n$, hence width at most $C W$ by integration of the lower density. Those meeting $[0,W]$ contribute $O(W^3)$ to the cube sum by disjointness. For a remaining interval with left coordinate $z\ge W$, $w\le C(J/n)z^{-\alpha}$ and $z+w\le C'z$. Consequently
$$
 \sum_{\rm wide} w^3
 \le C W^3+C(J/n)^2\int_W^\infty t^{-2\alpha}\,dt
 \le C' W^3 .
$$
The upper restriction on $\delta$ is exactly what gives $J^2W^3=o(1)$.

To estimate the diagonal aliases count leaves by their split parents of dyadic count $H$ up to $2H$. The width and disjointness argument of §10.3 gives at most $C(1+H(H^2/n)^{1/\alpha})$ such parents, and at most $C_\ell H$ above $\sqrt n$. The child and parent counts are comparable. Summing the geometric bounds from $H\gtrsim J$ gives
$$
 n\sum_{\rm leaves}j^{1-p}
 \le C_\ell n\left[J^{1-p}+n^{-1/\alpha}J^{2-p+2/\alpha}
             +n^{(2-p)/2}\right]=o(1).
$$
Here $2-p+2/\alpha<0$. These are precisely the two lower restrictions on $\delta$ and $p>4$. Thus the diagonal error remains $o(n^{-2})$.

For D26 take $J=\lceil A\log n\rceil$ with $A$ large enough that the uniform exponential tail beyond $J/2$ is $o(n^{-2})$. Each wide leaf ends at a distance $b$ from the vanishing end. Its farther half has density at least $c_0\exp(-2^\theta C_0 b^{-\theta})$ and length above $L/(2J)$. Since its mass is at most $C J/n$, all wide leaves lie inside a single interval of length $O((\log n)^{-1/\theta})$. Disjointness bounds $J^2\sum w^3$ by $O((\log n)^{2-3/\theta})=o(1)$. The bounded density rescalings in §10.2 preserve these estimates. The same successive trim limits and §11 recovery argument now apply.

More generally the stopping proof applies for any $J$ as above if $J^2\sum_{\rm wide}w^3=o(1)$ and the sum of the absolute diagonal alias bounds over the leaves is $o(n^{-2})$. This is a sufficient test. For arbitrarily flat ends T5 alone does not establish either estimate by this argument.

## 13. A distance-dependent row count

The D25 exponent can be increased again. In the framework of §§10–12, keep the finite-component and mechanical assumptions and the uniform bound $C(1+|k|)^{-p}$ on the squared-gap Fourier coefficients, $p\ge5$. At any vanishing end it suffices that
$$
 \boxed{\lim_{z\downarrow0}\frac{\rho(z)}{z^{A}}=+\infty,
 \qquad A=\frac{3p-8}{2}.}\tag{D27}
$$
Use a fixed length unit for $z$. Thus T5 permits every $\alpha<7/2$ in D14 and even $z^{7/2}$ times a factor diverging arbitrarily slowly. This condition is sufficient. A pure power at equality is not covered. The idea is to spend more of the available transverse error near the end, where a row of small physical width may contain very few screws.

**Tree and energy.** Rescale lengths by $L$, absorbing fixed factors into constants. Fix $0<\varepsilon<1$, set
$$
 N_0=n^{1/(p-1)},\quad b_0=\varepsilon^2 N_0^{-2/3},
 \quad a=3/4,\qquad
 h(b)=1+\varepsilon b_0^{-1/2}\max(1,b/b_0)^{-a}.
$$
On a trim of length $\ell$ stop the §10.3 tree when the node of count $j$, width $w$ and farther endpoint $b$ satisfies $jw\le h(b)$. Singletons pass. All split nodes fail the old width test, so the disjoint minimal-node charging proof of D18 still applies. Thus the nonzero-mode squared tensor bound is unchanged. For the zero mode divide its squared bound by the common stiffness squared. By disjointness and monotonicity,
$$
 \sum_{\rm leaves} j^2w^3\le \sum w h(b)^2
 \le \int_0^\ell h(z)^2\,dz\le 2\ell+6\varepsilon^2 .
$$
The last integral uses $2a>1$. These constants are independent of the mass lower bound near the end.

**Diagonal terms.** Charge children to split parents. Root leaves with fixed trim give $o(1)$ in $n\sum j^{1-p}$. Group split parents into shells $B/2<b\le B$, $B=2^i b_0$, and count bins $H\le j<2H$ with dyadic $H$. In a bin the intervals have bounded overlap since count halves up to rounding on each descent (split counts are at least two). Their widths exceed $h(B)/(2H)$ and they lie in $[0,B]$. Hence their number is at most $C B H/h(B)$. Each child count is at least a third of the parent count. If every split parent in a shell has count at least $J_B$, summing over bins bounds its contribution by
$$
 Cn\,\frac{B}{h(B)} J_B^{2-p}.\tag{D28}
$$
This remains an upper bound when the lower cutoff is below one.

For $B\le b_0$ take $J_B=h(B)/B$. The sum over these shells is at most
$$
 C n(b_0^{3/2}/\varepsilon)^{p-1}=C\varepsilon^{2(p-1)}.
$$
For $B>b_0$ first choose any $M>0$ and trim so that the rescaled density is at least $M z^A$ throughout. D27 allows this also after the bounded rescalings of §10.2, which are bounded away from zero. On the farther half of each parent $z\ge B/4$. Its mass is comparable to $j/n$ and at least $c M B^A w$. Thus take $J_B=c'\sqrt{n M B^A h(B)}$ in D28. With $t=B/b_0$ and $h(B)\ge\varepsilon b_0^{-1/2}t^{-a}$, the shell bound becomes
$$
 C\,\varepsilon^{-p/2} M^{-(p-2)/2}
 n^{(4-p)/2} b_0^{1+p/4-A(p-2)/2}
 t^{1+ap/2-A(p-2)/2}.
$$
The exponent of $t$ is negative for all $p\ge5$. Substitution of $b_0$ cancels the power of $n$ exactly by $A=(3p-8)/2$. Hence the outer sum is at most $C(\varepsilon,p)M^{-(p-2)/2}$ independently of $n,\ell$. First choose $\varepsilon$ small, then $M$ large, then a sufficiently short fixed trim. Take $n$ to infinity with these choices before taking the error tolerance to zero. This makes the scaled diagonal aliases and the scaled tensor norm on the trim arbitrarily small simultaneously. As in §10.3 the diagonal estimate uses absolute values, so the phases selected for the tensor norm work for all translated fields. The regular interior and integer corrections are unchanged. This proves D27 with the same qualifications on G and contact recovery as in §§10–11.

**An exponential analogue.** With coefficient decay $C e^{-\gamma|k|}$ one can also replace the specific D26 density by
$$
 \boxed{z^{3/2}\log^+(1/\rho(z))\longrightarrow0.}\tag{D29}
$$
Indeed use the D26 count floor $J=\lceil C_1\log n\rceil$ for sufficiently large $C_1$. Given any $\delta>0$, near the end the density is at least $\exp(-\delta z^{-3/2})$ up to a fixed factor. The farther-half estimate in §12 confines wide leaves to $b\le C(\delta/\log n)^{2/3}$ for all sufficiently large $n$ with $C$ independent of $\delta$. Consequently their scaled squared zero-mode error is at most $C'\delta^2$. Let $\delta$ decrease after the count limit. For example D29 permits $\exp[-z^{-3/2}/\log(1/z)]$ near zero. No exponential decay of the squared gap follows from this density condition alone.
