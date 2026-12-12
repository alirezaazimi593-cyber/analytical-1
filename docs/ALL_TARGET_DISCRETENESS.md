# Discreteness at every fixed attainable target

The unrestricted scalar design has a unique optimal stiffness measure. Its transverse distribution determines the leading count law. This extends [manuscript (7)](../manuscripts/optimal-connector-placement.md) beyond the onset interval. The proof does not require a positive gap on the connector rows, strict transverse exposure, an odd-sector estimate or a simple critical mode.

## 1. Scope and result

Use the complete periodic two-sheet model of manuscript §2. Fix $0<e<o/2$, $0<o<b$, $0<\nu<1/2$, period $L$, $D=D_r=D_s/2$ and prescribed uniform stress
$$
 \sigma_0<\sigma<I(e).
$$
Both inequalities are strict. $I$ is the [common rigid ceiling](FIXED_CLEARANCE_CEILING.md). Work on the product of the periodic $H^2$ spaces of the full sheets modulo common affine motions. Retain all relative affine motions. Write $g=Cu$, $\mathcal K=\{g\ge0\}$ on the whole overlap, $Q=B-\sigma G$, $Q_\mu=Q+\int g^2\,d\mu$ with no half factor. The manufactured points are in $\mathbb T_L\times P$, $P=[e,o-e]$. The cone models initially touching frictionless plates without initial pressure. Use either the entire permitted interval or a fixed finite reflection-invariant set of permitted transverse levels including the extreme pair. Compare discrete and continuous budgets **within the same class**. Write $K=K_\infty^\star$ in this note.

There is just one minimizing measure, even among measures with arbitrary longitudinal dependence. It has the form
$$
 d\mu_*=\frac{dx}{L}\,d\beta(y),\qquad
 \beta=\sum_i b_i\delta_{y_i}+f(y)\,dy,\qquad
 f\ge0,\quad f\in L^\infty,\quad \sum_i\sqrt{b_i}<\infty. \tag{U1}
$$
Only distinct positive atoms are listed. The measure is reflection symmetric, $K=\beta(P)$, and there is no singular continuous part. For the finite permitted set the density vanishes. The following alternatives are exhaustive for the stated model:
$$
 \boxed{\begin{aligned}
 f=0\ {\rm a.e.}:\quad
 &\lim_{N\to\infty}N^3(K_N^\star-K)
 =\frac{H_I L^2}{D}\left(\sum_i\sqrt{b_i}\right)^4,
 \qquad H_I=\frac{\zeta(3)}{16\pi^3},\\
 \int f>0:\quad &K_N^\star-K=\Theta(N^{-2}).
 \end{aligned}} \tag{U2}
$$
The second line is sharpened to an equivalent and a site allocation in [Sharp area coefficient](SHARP_AREA_DISCRETENESS.md). These are implications of the actual optimal support. They do not assert that both types occur in a particular geometry. The ratio to the equal-pair coefficient in the first line is $(\sum_i\sqrt{b_i/K})^4/4$. If the continuous optimum is exactly two reflected rows, **wherever they are located**, the original coefficient $4H_I L^2K^2/D$ holds. For $r$ equal rows the multiplier of $H_I L^2 K^2/D$ is $r^2$. In particular when the two extreme rows alone are allowed, the law with their own continuous budget holds at every fixed target in the interval, even with contact at a row. In the free problem one must check the continuous support. Counting local maxima of the gap is insufficient.

For atomic designs attaining the coefficient the normalized counting measures of transverse sites converge weakly to
$$
 \sum_i \frac{\sqrt{b_i}}{\sum_j\sqrt{b_j}}\delta_{y_i}. \tag{U3}
$$
This allows longitudinal grid phases to vary. Units check: $L^2 b_i^2/D$ is stiffness. Every limit here fixes the stress and clearance first. The [moving-target limit](FINITE_RATIO_CAPACITY.md) is separate.

## 2. Existence, complementary exposure and uniqueness

Existence follows from weak compactness of bounded positive measures on the compact permitted set and continuity of the work for each field. Feasibility follows from the extreme rows and strict target inequality. Positive budget is necessary by a free trial with an added relative opening. Average an optimizer over translations and signed sheet reflection to obtain a symmetric product optimizer $\mu_*$. The following compactness observation covers a possible single interior observation. For masses bounded below away from zero, bounded $B+\int g^2d\mu$ on the cone bounds $H^2$ modulo common gauges uniformly. Subtract the two affine approximations. The relative affine gap is bounded below on $[0,o]$ by a fixed negative constant and bounded above at some permitted point. Its distance from both physical edges is at least $e$, so both coefficients are bounded. This is cone coercivity; a midpoint observation alone need not be coercive on the whole linear space.

The first stress at the optimum is exactly $\sigma$ by compactness at $G=1$ and scaling down the budget if the inequality were strict. The normalized critical set $\mathcal U$ is compact in $H^2$ by convergence of energy along minimizing subsequences. Every member has strictly positive work. Otherwise the gap vanishes on the support and the mean gap $\bar g$ cannot be identically zero since compatibility would give a stress at least $\sigma_C>\sigma$. It cannot be affine since it is nonnegative and has a zero at an interior level. With $P_0$ the longitudinal mean and $r$ the unit relative opening, $u+\tau[(\max\bar g)r-P_0u]$ is feasible for $\tau\ge0$, leaves $G$ unchanged, lowers $B$ to first order by $2\tau B[P_0u]>0$ and costs only quadratic spring work. This contradicts criticality.

There is a probability mixture on $\mathcal U$, including uniform translations and reflection, such that
$$
 \psi(y)=\mathbb E[g_u(x,y)^2]\le M,\qquad
 \psi=M\text{ on }\operatorname{supp}\beta,\qquad
 M=K^{-1}\mathbb E\int g_u^2d\mu_*>0 . \tag{U4}
$$
Indeed at fixed mass the first stress cannot be improved. The right derivative towards any probability distribution of that mass is the minimum of the work differences over $\mathcal U$, by compactness of minimizers as in [F1–F2](FINITE_LOAD_PLACEMENT.md). Apply bilinear minimax to probability mixtures of the two compact sets. Their common inequality is U4, with equality by averaging on $\mu_*$. The bound applies at allowed levels only.

Let $\mu$ be any feasible competitor of excess $\delta=\mu(\mathcal P)-K$. Then
$$
 0\le\mathbb E Q_\mu[u]=M\delta-\int(M-\psi)d\mu\le M\delta . \tag{U5}
$$
For a real periodic $H^2$ function $q$ supported in the open overlap, write $V_u(q)$ for opposite half-changes giving gap $g_u q$, extended by zero at the edges. The two signs of a small perturbation preserve contact, including all points where $g_u=0$. Hence $Q_{\mu_*}(u,V_u(q))=0$ by stationarity. For $\|q\|_{H^2}\le1$, the product bound and compactness uniformly bound $|Q_\mu[V_u(q)]|$ for bounded masses. The two inequalities at perturbation size $\sqrt\delta$ (or a limiting size at zero) imply
$$
 \left|\int q\,\psi\,d(\mu-\mu_*)\right|\le C\sqrt\delta\|q\|_{H^2}.
$$
Throughout, $Q_\mu(u,v)$ denotes the symmetric bilinear form. Using U5, and a smooth cutoff one on the permitted strip, we obtain
$$
 \left|\int q\,d(\mu-\mu_*)\right|\le C(\sqrt\delta+\delta)\|q\|_{H^2}. \tag{U6}
$$
In particular at $\delta=0$ all smooth tests agree. This proves full uniqueness and weak convergence of near-optimal measures. This argument uses only the fixed cone and positive interior clearance.

The [trace and support proof](CONTACT_TRACE_REGULARITY.md) derives U1 from U4. It also supplies two estimates used for the upper bound: uniform $O((1+|m|)^{-5})$ Fourier coefficients of the **squared** gap on $P$, and a fourth derivative formula for the phase average with bounded-variation regular part. The estimates include contact at a connector.

## 3. A projected interpolation lemma

Let $n$ arbitrary points have coordinates $(x_j,y_j)$ in the overlap. There is a real periodic function $q$ on the entire cylinder with
$$
 \begin{gathered}
 \langle q(\cdot,y)\rangle_x=0,\quad q(x_j,y_j)=1,\quad
 \|q\|_\infty\le8,\quad \|\nabla q\|_\infty\le C n/L,\\
 \int_{\mathbb T_L\times\mathbb R}|D^2q|^2\le \frac{n^3}{H_I L^2}. \tag{U7}
 \end{gathered}
$$
The construction is useful when moving an observation to a nominal row would cost too much energy. Introduce $\theta=2\pi x/L$, $z=2\pi y/L$. For each real $t$ project to the angles $\theta_j+t z_j$ modulo $2\pi$. By [Z3 and its construction](DENSE_CEILING_CORRECTION.md), on a circle scaled to period $n$ there is a real zero-mean interpolant $p_t$ of these angles with values one, sup norm at most eight and angular derivative bounded by $C n$. Its coefficients in angle satisfy
$$
 \sum_{k\ne0}|k|^3|\widehat p_t(k)|^2\le n^3/(2\zeta(3)).
$$
Multiplicity may be retained in the finite Blaschke product, so the coefficients are measurable in $t$. Take
$$
 h(t)=\frac{2}{\pi(1+t^2)^2},\qquad
 q(x,y)=\int_{\mathbb R} h(t)p_t(\theta+tz)\,dt .
$$
The first moment of $h$ is finite and its integral is one. Every projected phase agrees at its original physical point. For $k\ne0$ the coefficient in $\theta$ is the Fourier integral of $h(t)\widehat p_t(k)$ at frequency $kz$. Plancherel on $z$ gives the squared physical Hessian norm
$$
 \frac{16\pi^4}{L^2}\int (1+t^2)^2 h(t)^2
       \sum_{k\ne0}|k|^3|\widehat p_t(k)|^2\,dt
 \le\frac{16\pi^3 n^3}{L^2\zeta(3)} .
$$
The factor $1/|k|$ comes from the change of Fourier variable in $z$. In particular there is **no** penalty involving the transverse spread of the sites. The angular weight is the equality weight for Cauchy–Schwarz with the plate symbol. This proves U7.

## 4. Sharp lower bound for every atom

It suffices to consider a sequence with $\delta=O(N^{-3})$. Choose finitely many atoms and disjoint fixed narrow bands about them in the open overlap. In each band select the sites in its inner half, with count $n_i$. They have mass at least $b_i-o(1)$ by U6, choosing band boundaries null for $\beta$. Apply U7 to those sites and multiply by a smooth cutoff equal to one on the inner half, zero off the band. The result $q_i$ keeps its zero mean at each height. Its Hessian bound increases by $O_{\rm band}(n_i^{5/2}+1)$ by the derivative bound and the product rule. Annular sites are charged an error at most eight times their mass. As bands shrink after the count limit those masses tend to zero.

For fixed nonnegative $s_i$ perturb each translated trial by
$$
 u-N^{-3}\sum_i s_i V_u(q_i) .
$$
The perturbation preserves the whole cone for large $N$. In the averaged linear term the continuous spring pairing vanishes by zero mean. The discrete pairing on each band is at least $M b_i-o_{\rm band}(1)-o_N(1)$ by U4–U6 and U7. For the quadratic term integrate the compact relative determinant to zero. The leading energy is $D\int \psi |D^2q_i|^2$; all remaining terms are $O_{\rm band}(N^{5/2}+1)$ by the uniform energy norms and the first derivative bound. Spring quadratics are bounded and distinct bands have no cross work. On the whole band $\psi\le M+o_{\rm band}(1)$ by continuity, also on the unpermitted side of an extreme cut.

Pass to a subsequence of normalized counting measures on $P$ (total mass at most one), choosing band boundaries null for that limit as well. Write $\alpha_i$ for its mass at $y_i$. Use U5 and take the count limit followed by shrinking the bands. After division by $M$,
$$
 \liminf N^3\delta\ge\sum_i\left(2s_i b_i-
 \frac{D}{H_I L^2}\alpha_i^3 s_i^2\right).
$$
Optimizing the finitely many $s_i$, then exhausting the atoms, gives $(H_I L^2/D)\sum_i b_i^2/\alpha_i^3$ with infinity for a missing atom. Hölder's inequality and $\sum\alpha_i\le1$ give the first lower bound of U2 and the equality condition U3. It requires no quadratic or linear decay of exposure away from an atom.

## 5. Lower bound for a density

If $\int f>0$, restrict to a measurable subregion of positive area on which the density of $\mu_*$ relative to area exceeds a positive constant. On the periodic overlap take squares of side $h\asymp N^{-1/2}$ with a sufficiently small fixed prefactor. There are at least $2N$ disjoint squares in a fixed interior neighborhood whose middle halves meet the subregion in area at least a fixed fraction of $h^2$. For example take a compact positive-area subset of density points with uniformly small missing fraction in all sufficiently small surrounding disks; a grid square containing such a point has the property by comparison with the disk of twice its diameter. At least $N$ such squares contain no site in their interiors. Sum $N$ nonnegative smooth bumps supported in these squares, equal to one on their middle halves. Its integral against $\mu_*-\mu$ is bounded below by a fixed positive constant while its $H^2$ norm is at most $C\sqrt N/h=O(N)$. Apply U6 to obtain $\delta\ge c_0 N^{-2}$ for bounded excess. This proof works with a measurable density set, without any assumed open patch.

## 6. Sufficient stability estimate on the full cone

Use the finite-dimensional free subspace $E$ spanned by all affine-free free modes with eigenvalue at most $\sigma$, including equality. On its $G$-orthogonal complement $F$ include all relative affine motions. The free form is coercive there after removing the affine part, by the gap to the next distinct free level. This follows from compactness of $G$ relative to the affine-free bending norm. Let $Z$ be the relative affine kernel of the observations on $\operatorname{supp}\beta$. If there are at least two levels it is zero. For just one level it consists of tilts vanishing there. On $F/Z$, $H=Q_{\mu_*}|_F$ is coercive by affine control at the observed levels. All designs constructed below use only levels in the support and their work differences vanish on $Z$.

For $a\in E$, $|a|=1$ in any fixed Euclidean coordinates, minimize $Q_{\mu_*}$ over admissible $u_a=a+v_a$, $v_a\in F$. A sufficiently large relative opening is strictly feasible. Coercivity modulo $Z$ bounds minimizing sequences in the quotient, and the cone bounds the remaining tilt by the affine argument of §2. Thus a minimizer exists, unique modulo $Z$, and its value $\Phi(a)$ is nonnegative. All these minimizers form a compact family: shifting $a$ can be compensated by a constant opening of order the shift, giving continuity of values, then strong convergence along subsequences by coercivity on $F/Z$ and bounded finite-dimensional tilts. At $\Phi=0$ the work $S_{\mu_*}[u_a]$ is strictly positive by §2 ($G[u_a]>0$); hence uniformly positive on a neighborhood of the zero set. The first variation at fixed projection gives $Q_{\mu_*}(u_a,v)\ge0$ whenever $u_a+v$ is admissible with $v\in F$.

For a positive design with work difference $T=S_N-S_{\mu_*}$ tending to zero in form norm, completing squares on $F/Z$ gives
$$
 (Q+S_N)[u_a+v]\ge
 \Phi(a)+T[u_a]-(1+o(1))\|T(u_a,\cdot)\|_{H^{-1}}^2 . \tag{U8}
$$
The dual norm refers to the inverse of $H$ on the quotient. The convergence follows from weak measure convergence with bounded masses by compactness of the displacement traces. Projection zero is stable directly on $F$; positive homogeneity covers all nonzero projections. Thus a uniform negative remainder of size $r_N\to0$ on the right can be paid for by increasing all purchased weights by a common relative $O(r_N)$ with a sufficiently large fixed constant. Indeed on the neighborhood of the zero set the work is bounded below, the norm change in the linear functional is $O(r_N)$, and off the neighborhood $\Phi$ has a positive margin. If the residual norm is $O(\sqrt{r_N})$ these extra squared-norm terms are $o(r_N)$. More generally a residual tending to zero suffices for this last observation.

### 6.1. Leading term on any fixed finite set of rows

On level $i$ use a uniform longitudinal grid of $n_i$ sites with total mass $b_i$, arbitrary phase. For a fixed finite set $J$ with each $n_i$ proportional to $N$, let $T_J$ denote only its quadrature error. Uniformly on the minimizing family,
$$
 T_J[u_a]=O_J(N^{-5}),\qquad
 \|T_J(u_a,\cdot)\|_{H^{-1}}^2=
 \frac{H_I L^2}{D}\sum_{i\in J}
 \frac{b_i^2}{n_i^3}\psi_{u_a}(y_i)+o_J(N^{-3}). \tag{U9}
$$
The first assertion is T5 in the [trace proof](CONTACT_TRACE_REGULARITY.md). For the second use the Fourier calculation of manuscript (13) with the following details. At longitudinal index $m$, the row observation matrix of the inverse form has leading diagonal $L^2/(32\pi^3 D|m|^3)$ and off-diagonal $o(|m|^{-3})$ for distinct fixed rows. The on-line value follows from the whole-line kernel $1/(4D |2\pi m/L|^3)$ divided by $L$. For a direct justification rescale around each fixed interior row by $|2\pi m/L|$. The bounded-energy maximizing fields for twice the value load minus the mode form have locally weakly convergent $H^2$ subsequences, since the prestress term is relatively $O(|m|^{-2})$. Separate the neighborhoods, drop the nonnegative spring work, and use lower semicontinuity. Conversely compactly supported approximations to the independent full-line responses have vanishing rescaled spring work by bounded total mass and the trace bound. Polarization gives the asserted matrix limit. Low blocks on $F/Z$ are bounded.

The residual at index $m$ uses the sum of gap coefficients at $j=m+\ell n_i$, $\ell\ne0$, times phases and $b_i$. Fixed low $j$ give the two signs of $\zeta(3)$ in the high aliases; distinct retained $j$ have disjoint residues within one row. The tail up to $|j|<n_i/2$ costs $O(n_i^{-3})$ times the squared coefficient tail. For $|j|\ge n_i/2$ the sum of absolute coefficients per residue is $O(n_i^{-3})$ by T3, hence the cost is $O(n_i^{-6})$ by summability of the inverse blocks. Cauchy–Schwarz controls cross terms, with the high-frequency cross-row matrix tending to zero relative to the diagonal. This proves U9 even with additional dense or atomic spring work in $H$.

## 7. Simultaneous quadrature estimates for the remaining rows

We record the quantitative construction to address accumulation of rows. Implicit constants may depend on the fixed model and $K$. For counting estimates choose fixed units of stiffness (equivalently divide masses by $K$ in all thresholds).

**Transverse rule.** Keep every atom larger than a threshold $b_0$ separately. For the remaining mass $M_0$ cut $P$ into intervals of length at most $C/m$ and residual mass $p_j\le 2 b_0$ each. Insert the kept atoms as partition boundaries so none is in an open interval. This uses $O(m+M_0/b_0+\#\mathrm{kept}+1)$ intervals: subdivide first for width and boundaries, then successively at cumulative masses $b_0$ allowing a final atom of size at most $b_0$. Assign boundary masses only once. Replace each nonempty interval measure by at most five positive nodes in its closed support matching polynomials through degree four, by the convex hull of the four nonconstant moments. Keep longitudinal density uniform for this step. The resulting mass difference $\eta_y$ satisfies
$$
 \|\eta_y\|_{(H^2)'}^2\le C m^{-3}\sum_j p_j^2,\qquad
 \left|\int\psi_{u_a}\,d\eta_y\right|
 \le C\left[m^{-4}\max_j p_j+
              m^{-3}(\max_j p_j) M_0\right]. \tag{U10}
$$
In the first norm interpret $\eta_y$ on the periodic strip with uniform longitudinal measure. Subtract the affine Taylor polynomial of the longitudinal average on each interval; the sup error is bounded by its length to the power $3/2$ times the local second derivative norm. Sum by Cauchy–Schwarz. For the second inequality apply T6, subtracting a fourth-degree polynomial with fourth derivative a constant representative of the BV density on the interval, matching derivatives through order three at its left from inside. The sup error is bounded by $C(l_j^4\operatorname{Var}_j F_{u_a}+l_j^3\beta(\mathrm{int}\,j))$ with length $l_j$. Boundary jumps do not enter the open-interval integral. Sum after multiplying by $2p_j$. Degenerate point intervals need no quadrature.

**Longitudinal rule.** On any collection of rows of masses $a_j$ and integer counts $r_j\ge1$ there exist grid phases for which the bare measure difference $\eta_x$ satisfies
$$
 \|\eta_x\|_{(H^2)'}^2\le C\sum_j a_j^2 r_j^{-3},\qquad
 \left|\int g_{u_a}^2\,d\eta_x\right|\le C\sum_j a_j r_j^{-5}. \tag{U11}
$$
Indeed average the squared first norm over independent uniform phases. Cross terms vanish by zero mean in the dual Hilbert space, and each diagonal bound follows from the $H^{3/2}$ row trace and the two signs of the inverse-cube alias sum. Fix one realizing choice. The second bound holds for all phases by T5. No random design is needed. For either rule the norm of its bilinear work on $(u_a,v)$ is bounded by $C\|\eta\|_{(H^2)'}\|v\|_{F/Z}$, by the two-dimensional $H^2$ product bound on the overlap, boundedness of $u_a$ and a bounded representative of $v$. Both observations annihilate $Z$. This supplies uniform estimates for U8, without any count-dependent row-separation constant.

## 8. Attainment of the rates and coefficient

**Density present.** Choose $m=\lfloor\eta\sqrt N\rfloor$ for sufficiently small fixed $\eta>0$, and $b_0=K/m$. There are at most $m$ kept atoms. Allocate half the count allowance to these proportionally to square roots (round down), and use $m$ sites at each residual quadrature node. This fits the count by §7. If the kept set is empty skip that allocation. Otherwise the least kept count is at least a constant times $N/m$ since $\sum_{\rm kept}\sqrt{b_i}\le\sqrt{mK}$. Thus the first sum in U11 for the kept rows is $O((mK)^2/N^3)=O(N^{-2})$ and the second is $O(N^{-5/2})$. For the residual nodes $\sum a_j^2\le C K^2/m$. U10 and U11 give squared norms and absolute diagonal errors $O(N^{-2})$. Apply U8 and pay a relative $O(N^{-2})$ increase. Together with §5 this proves the second line of U2.

**Purely atomic.** Put $A=\sum\sqrt{b_i}<\infty$. If the list is finite, use all rows as $J$ in U9, allocate according to U3 and increase row masses by $(H_I L^2/D)b_i^2/n_i^3$. This cancels U9 in U8. The added work's grid error and squared-norm effects are $o(N^{-3})$; a further relative $o(N^{-3})$ pays the remainder as in §6.

For an infinite list, fix a small count reserve $0<\rho<1/2$, $m=\lfloor\eta\sqrt N\rfloor$ with $\eta$ sufficiently small depending on $\rho$, and threshold $b_0=\tau K/N$ with fixed $0<\tau<1$. Then
$$
 \#\mathrm{kept}=o(\sqrt N),\qquad M_0=o(N^{-1/2}).
$$
Indeed $\sqrt{b_0}\#\mathrm{kept}\to0$ by dominated convergence against the summable square roots, and $M_0\le\sqrt{b_0}\sum_{b_i\le b_0}\sqrt{b_i}$. Assign each kept atom
$$
 n_i=\left\lfloor(1-\rho)N\sqrt{b_i}/A\right\rfloor.
$$
The rounding is uniformly negligible. Each residual quadrature node receives $m$ sites. For fixed $\eta,\tau$ the interval count is $O(m)+o(\sqrt N)$, with absolute leading constant from the width partition, so the reserve suffices.

Use U9 on a fixed initial set $J$ of atoms (all eventually kept), and apply U11 to the other kept rows. Their squared residual norm is at most $C N^{-3}\sum_{i\notin J}\sqrt{b_i}$ and their absolute diagonal error at most $C_\tau N^{-3}\sum_{i\notin J}\sqrt{b_i}$ since $N^2 b_i^2\ge\tau^2 K^2$. For the residual quadrature nodes U10 and U11 give $o_{\eta,\tau}(N^{-3})$ for both squared norms: use $\sum p_j^2\le2 b_0 M_0$. Their longitudinal diagonal error is $O(m^{-5}M_0)=o_{\eta,\tau}(N^{-3})$. The transverse diagonal error is at most $C\eta^{-4}\tau N^{-3}+o_{\eta,\tau}(N^{-3})$.

Pay the U9 row increments on $J$ only. The leading squared norm of this initial error is bounded by $C N^{-3}$ in the limsup with $C$ independent of $J$ by the explicit coefficient and the bounded exposures. The cross term with the other errors is thus bounded after multiplication by $N^3$ by $C(\sum_{i\notin J}\sqrt{b_i})^{1/2}+o(1)$. U8 pays all remaining errors by common scaling. First take the count limsup, then exhaust $J$, then let $\tau\downarrow0$ at fixed $\eta,\rho$. The resulting upper coefficient is at most
$$
 \frac{H_I L^2}{D}\frac{A^4}{(1-\rho)^3}.
$$
Finally send $\rho\downarrow0$. This proves the exact first line of U2, including infinitely many accumulating rows. There is no assumption of an optimal finite truncation or of uniform constants in a growing fixed-row inverse matrix.

## 9. Closed-limit evaluation without an assumed list of optimal rows

The coefficient in U2 is explicit in the unique continuous stiffness. There is also an evaluation using only finite linear inequalities, polynomial integration and ordered limits. Use a countable dense sequence of smooth real trigonometric and transverse polynomial cone trials. For instance approximate both sheets in $H^2$ by Fourier-polynomials with rational coefficients, and include all positive rational relative constant lifts for which nonpenetration holds. This is dense by uniform displacement convergence and arbitrarily small positive lifts. For each trial the test on the closed overlap is polynomial on the unit circle and a real interval. Ignore $G=0$ trials. Its phase-averaged exposure $p_j(y)=\langle g_j^2\rangle_x$ is a polynomial in $y$.

On a transverse grid of mesh tending to zero, minimize total nonnegative mass subject to the first $n$ constraints
$$
 \int p_j\,d\beta_n\ge -Q[u_j]\qquad(1\le j\le n).
$$
For a finite allowed set use the actual levels. For an interval refine sufficiently that moving to the nearest grid point changes each of the first $n$ exposures by at most $\eta_n$, with $\eta_n\downarrow0$ (use the maximum polynomial derivative). Allow a slack $B_0\eta_n$ on each right-hand side, where $B_0$ is any finite upper budget bound. Alternatively use a growing bound $B_0=n$ in fixed units and $\eta_n=n^{-3}$, skipping any infeasible initial problems. Nearest-node transport of the optimum is eventually feasible for the relaxed tests. Every subsequential weak limit satisfies all constraints and hence the whole cone by density. Uniqueness implies $\beta_n\to\beta$ weakly and masses converge to $K$. Each finite LP can be evaluated by finite face enumeration. No finite LP feasibility test alone certifies stability on the whole field space.

For $h>0$ define $W_h(y,z)=(1-|y-z|/h)_+$. Then the generalized square-root sum is
$$
 \mathcal A=\lim_{h\downarrow0}\lim_{\eta\downarrow0}\lim_{n\to\infty}
 \int_P\frac{d\beta_n(y)}
 {\sqrt{\eta+\int_P W_h(y,z)\,d\beta_n(z)}} . \tag{U12}
$$
At fixed $h,\eta>0$ the map is continuous by uniform convergence of the kernel averages. Monotone convergence then gives $\int\beta(\{y\})^{-1/2}d\beta(y)$ with positive mass at non-atoms interpreted as infinity. By U1 this is finite exactly in the pure row case, when it equals $\sum\sqrt{b_i}$. Equivalently the inverse-cube coefficient in U2 is valid as an extended-real limit at every fixed target. An infinite coefficient here means the slower inverse-square rate. The order of limits in U12 matters. Taking square roots directly on an arbitrary numerical grid can count a split atom twice.

## 10. Dependence on the load and clearance

For this section use the unrestricted interval and write $K(e,\sigma)$, $\beta_{e,\sigma}$ for the continuous optimum. For any two clearances $e_1<e_2$ with both targets attainable at the same stress, uniqueness gives the exact test
$$
 K(e_1,\sigma)=K(e_2,\sigma)
 \quad\Longleftrightarrow\quad
 \operatorname{supp}\beta_{e_1,\sigma}\subset[e_2,o-e_2]. \tag{U13}
$$
Necessity follows because the tighter optimizer is also an optimizer on the larger interval. In the equality case the complete measures and hence the atomic coefficient, when finite, agree. Losing any part of the support makes the cost strictly greater, even if the first derivative is zero.

Here is a local derivative formula allowing mode ties. Let $\mathfrak D$ contain all mixtures satisfying U4 with $G=1$, and write $b_\partial=\beta(\{e\})+\beta(\{o-e\})$. For a directional increment $(\alpha,\tau)$ of clearance and target,
$$
 \boxed{\lim_{h\downarrow0}
 \frac{K(e+h\alpha,\sigma+h\tau)-K(e,\sigma)}h
 =\max_{(\psi,M)\in\mathfrak D}
 \frac{\tau-\alpha b_\partial\psi'(e)}{M}.} \tag{U14}
$$
The derivative at the left cut is taken in increasing $y$. It is nonpositive if the cut is active. If neither endpoint has mass the derivative in clearance is zero. If the critical exposure is unique, $K_\sigma=1/M$ and $K_e=-b_\partial\psi'(e)/M$. The factor $b_\partial$ is the sum at both ends, not the mass at one end.

For proof, at nearby parameters transport old designs by $T_h(y)=y+h\alpha V(y)$, $V(y)=(o-2y)/(o-2e)$, which maps the old interval onto the new one. First, the optimal measures vary weakly continuously. A design strictly feasible at a slightly higher stress exists by the ceiling inequality and uniform extreme rows. Mixing an arbitrarily small fraction of that design into the optimum gives a strict margin for normalized fields. This margin survives small transports and parameter changes by the cone compactness argument of §2 (otherwise take normalized violating fields with bounded energy). This gives upper semicontinuity of masses; weak limits give lower semicontinuity and uniqueness identifies the limit. Normalized critical fields for nearby optimizers then have strongly convergent subsequences by convergence of their energies and works. The interior estimates T1–T2 are uniform on this compact parameter range. They give convergence in $C^1$ on a slightly larger band along the same subsequences. Alternatively use T3 for the gap and its first derivatives. Thus the nearby mixtures have subsequential limits satisfying U4, with derivative convergence in the exposure and $M$ bounded away from zero. In U4 the inequality passes by interval transport and equality on the limiting support follows from equality of the integrated work.

Test the new feasible optimizer pulled back by $T_h^{-1}$ against each old mixture, evaluating the actual work at the transported levels. With $K_h$ the new mass, this gives
$$
 0\le -h\tau+M(K_h-K)+h\alpha\int V\psi'\,d\beta+o(h).
$$
For the reverse comparison test the old design against a new mixture and expand by the inverse transport. Along a converging subsequence of mixtures the resulting upper slope bound is the same expression with the limiting mixture. Every interior active level is a maximum with zero derivative, and reflection gives $\int V\psi'\,d\beta=b_\partial\psi'(e)$. This proves U14. In particular a vanishing clearance derivative is weaker than the finite-change support test U13.

The functional $\mathcal A$ in U12 is lower semicontinuous under weak convergence, as a supremum of continuous regularized integrals. Thus merging or splitting nearly coincident rows need not preserve the leading discrete coefficient continuously. One cannot infer a uniform error across a support transition merely from continuity of the continuous optimum.

## 11. Scope

The two-row interval law holds without locating any transition. For the free strip, U1–U2 are a support-dependent theorem, not evidence that a diffuse branch, a third row or a particular transition stress occurs in either reference geometry. In the density case see [Formation and persistence](AREA_FORMATION.md), [Planar constant](PLANAR_CUBATURE_CONSTANT.md) and [Sharp area coefficient](SHARP_AREA_DISCRETENESS.md) for the local criterion and the sharp prefactor. In the row case U2 gives the exact coefficient with a convergent analytical rule for its continuous input. No uniform remainder as clearance vanishes, as levels merge, or as the target approaches the rigid ceiling is asserted.

## 12. Sampling contact is a separate inverse problem

Keep the full staggered two-sheet setting of §1, fixed clearance and strict target, and the whole permitted connector interval. Replace only the constraint $g\ge0$ by checks at a set $Z$ of at most $m$ points anywhere in the closed overlap. Keep **all** plate fields as tests. Let $K^{\rm check}_m$ be the infimum over the check locations and over arbitrary nonnegative connector measures. Check sites carry no purchased stiffness and need not coincide with springs. Relaxing nonpenetration enlarges the test cone, so the price can only increase. The direction of this inequality need not hold for a simultaneous displacement discretization.

For any supporting U4 mixture put $h(y)=\mathbb E g_u(x,y)$ and
$J=\int h\,d\beta$. Both $h$ and $\psi$ are independent of $x$. One has $J>0$ since $g\ge0$ everywhere and $\psi=M>0$ on the support. Then
$$
 \boxed{\quad K_m^{\rm check}>K\ \ (m<\infty),\qquad
 \liminf_{m\to\infty}m^3(K_m^{\rm check}-K)
 \ \ge\ \frac{H_I L^2 J^2}{D M}>0 .\quad}\tag{U15}
$$
No A1 symmetry screen, pressure density, prescribed contact curve or separation between checks is needed. The bound is one-sided. It need not be the true exponent or coefficient.

**Proof.** Use the real cylinder interpolant $p$ of U7 at the check sites, padding by repetitions or arbitrary points to $m\ge1$. Fix a smooth transverse cutoff $\chi$ compact inside the physical overlap, equal to one on $P$ and between zero and one. Take a smooth scalar cutoff $0\le\zeta\le1$, zero below $M/4$ and one above $M/2$. Define
$$
 a(y)=\chi(y)\zeta(\psi(y))\,h(y)/\psi(y)
$$
with zero at a vanishing denominator. This function belongs to $H^2$ by longitudinal averaging, the $H^2$ product bound, compactness of U4 fields and smooth composition away from zero. On the full cylinder put $F_u=1-a g_u$, extending the product by zero. Then
$$
 \mathbb E F_u^2=1-(2\chi\zeta-\chi^2\zeta^2)h^2/\psi\le1 .
$$
Use the virtual relative displacement $v_u=1-pF_u$ by adding opposite halves restricted to the two physical domains. Denote this pair by $V_u$. At each check $v_u=a g_u$, so $u-t V_u$ passes all checks for $0\le t\le(1+\|a\|_\infty)^{-1}$. This variation is designed for the enlarged test cone. It need not preserve the actual obstacle.

Take any check-feasible design $\mu$ of mass $K+\epsilon$. It is also feasible for the true cone. By U5 its summed excess energy on the mixture is at most $M\epsilon$ and $\int (M-\psi)d\mu\le M\epsilon$. The elastic and geometric mixed terms in $\mathbb E Q(u,V_u)$ vanish. The constant relative opening has zero work, and for the product with $p$ all expected coefficients multiplying derivatives of $p$ are longitudinally invariant by the uniform translations in U4. Each derivative has zero longitudinal mean in distributions. This can equivalently be seen by translating the fixed interpolant in the averaged bilinear expression and using its zero average in $H^2$ on bounded strips. Thus
$$
 \mathbb E Q_\mu(u,V_u)
 =\int [h-p(h-a\psi)]\,d\mu=J+o(1)
 \quad(\epsilon\to0)
$$
uniformly over check locations. Indeed $h-a\psi=0$ on $P$ where $\psi\ge M/2$, the complementary mass is at most $2\epsilon$, $\|p\|_\infty\le8$, and U6 gives weak convergence to $\mu_*$. This cancellation avoids estimating a high-frequency integral by weak convergence alone.

For bounded masses the quadratic work obeys
$$
 \mathbb E Q_\mu[V_u]\le
 \frac{D m^3}{H_I L^2}+O(m^{5/2}+1).
$$
To verify the constant, drop the negative geometric term and bound the spring term by the uniform sup bounds. Bound the sheet bending energies by their extensions to the entire cylinder, using positivity of the bending density. The two half changes give $D=D_s/2$. The cylinder determinant of $pF_u$ integrates to zero by periodic integration and $H^2$ approximation, since U7 and its zero longitudinal mean control the lower norms as well. The leading Hessian term $F_u D^2 p$ has averaged squared norm at most the U7 bound. The other terms have norm $O(m+1)$ by the derivative and sup estimates of U7 and fixed compact support of $ag_u$. This proves the estimate including its cross error.

For fixed $m$, a sequence with $\epsilon\to0$ would contradict
$0\le M\epsilon-2t(J+o(1))+t^2 O_m(1)$ at a sufficiently small fixed positive $t$. The zero-check case follows by inclusion. For the scaled bound take any sequence with bounded $m^3\epsilon$ and use $t=J H_I L^2/(D m^3)$ in the same inequality with the displayed leading cost. This proves U15 also for infima not attained. Its coefficient is invariant under common rescaling of the critical fields. The pressure enters through total mean opening work, without requiring point pressure evaluation.

### 12.1. Convergence from above and the two counts

For the original problem retain both periodic sheets and their physical longitudinal free edges. We obtain
$$
 \boxed{K_m^{\rm check}-K=O\big((1+\log m)/m\big).}\tag{U16}
$$
Use a rectangular periodic grid of the whole overlap of spacing at most $h=O(m^{-1/2})$ in fixed units, including its two transverse endpoints, with at most $m$ vertices. The following repair estimate is uniform for **arbitrary** connector layouts of mass bounded above and bounded away from zero in the permitted strip.

If the layout fails the sampled test, take a first sampled minimizer with $G=1$, load $0\le s_m<\sigma$. Such a minimizer exists by compactness. Bending bounds the remainder from sheetwise affine fields in $H^2$ and hence in sup norm. The grid enforces lower bounds on the relative affine part at both physical overlap edges. Bounded spring work supplies an upper bound at some point a fixed positive distance from both edges. This bounds the two affine coefficients after common gauges. Thus weak limits preserve the cone and normalization.

The first variation of $B+S_\mu-s_mG$ is represented, after removal of the common factor two, by nonnegative reactions at active check sites. Indeed it is nonnegative towards every feasible field since the quadratic form is nonnegative on the sampled cone and vanishes on the minimizer. Finite linear inequality duality gives the representation. Testing a unit relative opening gives total reaction $\int g\,d\mu\le\sqrt{\sigma\mu(\mathcal P)}$. The signed loads on each sheet, reaction minus spring work density $g\,d\mu$ up to orientation, therefore have uniformly bounded total variation, even if reactions concentrate at physical edges.

For clarity the resulting displacement interpolation bound holds up to the free edges. For a longitudinal Fourier coefficient $W$ of either sheet with $k=2\pi |n|/L$ large use $r=k(y-y_{\rm left})$ and denote the rescaled coefficient by $U$. The modal energy after division by $D_s k^3$ controls $\|U\|_{H^2(0,kb)}^2$ uniformly by positivity of the bending tensor and the relative $O(k^{-2})$ prestress. The right side is bounded by $Ck^{-3}\|U\|_\infty$ since the Fourier measure has bounded variation, including endpoint terms. Unit-interval embedding therefore gives $\|U\|_{H^2}\le C k^{-3}$. In the open rescaled interval
$$
 U''''=2U''-(1-s_m t/(D_s k^2))U+\rho_k,\qquad
 \|\rho_k\|_{\rm TV}\le C k^{-3}.
$$
On every unit interval, including intervals adjacent to the ends, $(U'')''$ has total variation at most $C k^{-3}$. Twice integrate that measure to leave an affine function whose coefficients are bounded by its local $L^2$ norm. This gives $\|U''\|_\infty\le C k^{-3}$ uniformly without imposing an interior formula at an edge load. The finitely many low modes, including the mean, obey the corresponding fixed bound by the original $H^2$ estimate and the same integrated equation on fixed intervals. Hence
$$
 \|W_n\|_\infty\le C(1+|n|)^{-3},\qquad
 \|W_n''\|_\infty\le C(1+|n|)^{-1}
$$
in physical coordinates. Constants absorb the fixed longitudinal Fourier normalization.

Use the positive bilinear grid interpolant of the sampled gap. Modes through $|n|\le h^{-1}$ have total second pure derivative sup bounds $O(1+|\log h|)$ in both directions. Successive one-dimensional linear interpolation thus costs $O(h^2(1+|\log h|))$. The remaining series and its positive interpolant cost $O(h^2)$ by the first bound. The interpolant is nonnegative. Consequently adding a **constant** relative opening of $O(h^2(1+|\log h|))$ repairs the minimizer on the whole physical overlap with no change in $B,G$. Cauchy–Schwarz bounds the cost in spring work by the same order.

Mix the true optimizer with a fixed finite-cost layout feasible at a higher target $\sigma+\eta<I(e)$ in proportion $C_0 h^2(1+|\log h|)$. On the repaired unit field this gives a margin at least $C_0 h^2(1+|\log h|)\eta$. The repair constants can use common bounds on the two budgets. Taking $C_0$ large enough contradicts failure of the sampled test. This proves U16. Boundary checks are not installed springs.

If at most $N$ physical springs are also allowed write the joint optimum $K_{N,m}^{\rm check}$. At a fixed target take the higher-target design to have a fixed finite number $n_0$ of springs by G1, and mix with a near optimum for $N-n_0$ springs. The same proof gives
$$
 \boxed{\max(K_N^\star,K_m^{\rm check})
 \le K_{N,m}^{\rm check}\le K_{N-n_0}^\star+O((1+\log m)/m) .}\tag{U17}
$$
The constants are uniform for large $N,m$ at fixed inputs. Consequently to keep the total excess $O(N^{-p})$ for $p=3$ on rows or $p=2$ on area, necessarily $m=\Omega(N^{p/3})$. A sufficient condition for the exact **same** leading coefficient as continuous contact is $m/[N^p(1+\log m)]\to\infty$. If the desired coefficient is $C_p>0$, necessarily $\liminf m/N^{p/3}\ge(H_I L^2 J^2/(D M C_p))^{1/3}$. These separate bounds leave a gap. They neither add the two cost coefficients nor give a sharp simultaneous refinement law.

For fixed edge contact intervals with nonzero inverse square-root tip coefficients and a coercive carrier complement, [U18–U23](SHARP_CONTACT_SAMPLING.md) close this gap. The check term is $C_Z m^{-3}\log m$ and adds to the row term. The more general bounds above still cover other contact sets.

[U24–U28](SHARP_CONTACT_SAMPLING.md) also justify the row coefficient as the target decreases to onset under the symmetric branch hypotheses. The proof rescales the transverse mass by the stress increment before proving its concentration. It controls the low harmonics separately as their inverse grows.

## 13. All-target conversion from sampled stress loss to stiffness loss

Use $G[u]=1$ throughout this section. Assume [the strict A1 screen](ALL_LOAD_PLACEMENT.md), in particular for the two reference geometries there. Fix any $\sigma_0<\sigma<I(e)$. Allow a finite spring count $N\to\infty$ or unrestricted springs, and $m\to\infty$ arbitrary checks. Define the **direct** value
$$
 s_{N,m}(k)=\sup_{\mu(\mathcal P)=k,\ \#\operatorname{supp}\mu\le N,\ |Z|\le m}
 \inf_{G[v]=1,\ Cv|_Z\ge0}(B+S_\mu)[v].
$$
All sites may move with $k$. Put $K=K(\sigma)$, $M=1/K'(\sigma)>0$ and $\epsilon_{N,m}=\sigma-s_{N,m}(K)$. Then for every joint count path
$$
 \boxed{K_{N,m}^{\rm check}(\sigma)-K
       \sim \epsilon_{N,m}/M.}\tag{U40}
$$
This gives a leading coefficient conversion at the single continuous budget for arbitrary contact sets. It does not posit a power law for the remaining direct stress deficit. The same statement holds if every count pair uses a prescribed sequence of check sets for which the inverse prices converge to $K$ and have positive excess.

**Proof of uniform slope.** Consider any sequence of individual designs of mass tending to $K$ with sampled critical stresses tending to $\sigma$. Take subsequences with weak limiting spring measure and Hausdorff limiting closed check set $Z_0$ in the physical overlap (empty sets may be treated separately). Continuous cone tests give feasibility of the limit at $\sigma$, so U6 identifies $\mu_*$. Moreover $Q_{\mu_*}$ is nonnegative on the entire cone checked at $Z_0$. Indeed any fixed field nonnegative there can be repaired on the moving sets by a constant relative opening tending to zero. The same conclusion for $G=0$ follows from nonnegative bending and springs.

If the limiting spring support is confined to the midline, there must be limiting checks on both sides of it. To see this take the even continuous critical field of A29. On the limiting checked cone it is still a zero. Its polarized first variation is nonnegative towards the cone. This functional factors through the gap restricted to $Z_0$, since fields with zero restrictions have either sign. The resulting positive functional on the range has norm bounded by its value on unit opening, which also gives a positive extension to continuous functions by norm-preserving extension. Its representing measure has mass $\int g\,d\mu_*>0$ by positive work and nonnegativity. The empty check case is thus impossible. The measure is supported on the zero gap by stationarity. It equals the full-contact reaction because smooth gaps are realizable densely on the whole overlap. The even field and symmetric design give reflection symmetry with a half-period shift. If all reaction were on the midline, testing the relative affine and constant motions gives force balance but alone would not exclude this case. For a midpoint-only **spring** design it is excluded as follows. The reaction is then on a line where the spring exposure is positive. On the midline its modes consist only of the mean and the even higher harmonics. Test stationarity with precisely those harmonics of the full field, retaining the mean. If both measures are on that line, this gives
$$
 (B-\sigma G)[u_{\rm even\ harmonics}]+S_{\mu_*}[u]=0
$$
because the test gap there equals the whole gap. The first term is nonnegative by the free spectral gap under A1, the second strictly positive. Thus in the midpoint-only spring case both sides are checked. For any spring support with at least two transverse levels no such check assertion is needed.

Consequently sampled near-minimizers with $G=1$ and bounded work have bounded full norm after common gauges. The nonaffine part is bounded by bending. With two limiting spring levels use the positive limiting affine Gram matrix. At a single limiting level symmetry places it at the midpoint. A diverging affine part divided by its norm would limit to a nonzero tilt vanishing there, excluded by checks strictly on both sides. This argument also applies after any proportional budget perturbation tending to zero.

For the limiting sampled cone every normalized critical field has the same spring work $KM$. Indeed the odd sector is strictly positive off invisible affine tilts by A1. On the complement of the even carrier pair the full quadratic is nonnegative and its kernel consists only of invisible relative affines by the free gap and the odd estimate. A critical field must have nonzero carrier projection. Match it by a positive multiple of a translate of the even continuous critical field, which is feasible on every checked set. The midpoint of these two zeros is feasible. The parallelogram identity makes the difference have nonpositive quadratic work. It must therefore be an invisible affine. Normalization fixes the scale and gives the assertion. This uses convexity of the sampled cone, without assuming any symmetry of its check locations.

Now weak limits of normalized near-minimizers are normalized by compactness of $G$, feasible by uniform trace convergence, and critical by lower semicontinuity. Their spring works converge to $KM$. Proportional changes $k\mapsto k+\delta$ with $\delta\to0$ change the individual sampled stress by
$$
 (M+o(1))\delta .\tag{U41}
$$
Indeed the stresses still tend to $\sigma$ by the elementary relative comparison of nonnegative forms. Test each budget with normalized near-minimizers of the other within $o(|\delta|)$, whose work per unit mass tends to $M$. The same subsequence argument covers nonattainment.

Finally U15–U17 give convergence and strictly positive excess. Direct optimization at $K$ has positive deficit as well, since a zero deficit would allow arbitrarily close feasible prices by U41, contradicting U15. Scaling near inverse optima down to $K$ yields $\epsilon_{N,m}\le(M+o(1))(K_{N,m}^{\rm check}-K)$. Scaling direct near optima up by $(1+\eta)\epsilon_{N,m}/M$ gives feasibility for every fixed $\eta>0$ eventually. This proves U40. [G35–G37](GENERAL_SPECTRAL_CONTROL.md) give a finite spectral test for each finite checked direct design, including repeated modes and poles.

For a different issue, [U29–U39](FINITE_PITCH_CONTACT.md) compute the simultaneous finite-pitch coefficient on the symmetric onset branch. U40 alone does not imply uniformity as $\sigma$ moves to an endpoint.

### 13.1. Exactly which sets of checks suffice in the limit?

Let $\mathcal S$ be the closed union of supports of the full physical reaction of the even critical field and all its translates. It has the product form $\mathbb T_L\times Y_c$ with $Y_c$ the compact transverse reaction projection. Use arbitrary prescribed check sets $Z_j$ on the closed overlap and unrestricted springs or $N_j\to\infty$. Then
$$
 \boxed{K_{N_j,Z_j}^{\rm check}\to K\quad\Longleftrightarrow\quad
 \sup_{x\in\mathcal S}\operatorname{dist}(x,Z_j)\to0.}\tag{U42}
$$
Only the directed distance occurs. A fixed closed check set supports the exact continuous spring price iff it contains $\mathcal S$.

Necessity follows by the limiting checked cone argument above applied to every translated critical field. Its reaction is unique on continuous gap tests and supported on every Hausdorff limit. Compactness upgrades this inclusion to the directed condition. Conversely on any limiting set containing $\mathcal S$, match an arbitrary nonzero even carrier by a scaled translate $u$ and write the field as $u+v$. The complementary form on $v$ is nonnegative by A1. Its linear pairing with $u$ is nonnegative by the reaction identity since the field is checked on the support. With zero projection only the complementary form remains. Thus $\mu_*$ works on every such limiting cone, and normalized zeros have positive spring work $KM$ as in the proof above. Increase its mass by any fixed positive fraction and approximate the resulting measure weakly by permitted positive atoms within the growing count. If sampled feasibility failed on a subsequence, normalized violating fields would have bounded bending and spring work. The affine compactness argument above applies because each limiting set contains $\mathcal S$, which meets both sides in the midpoint-only case. A weak limit would have nonpositive increased form at unit normalization, contradicting the strictly positive work at zeros. Let the fraction tend to zero. This proves U42. The fixed-set assertion follows by the same necessity argument and the direct sufficiency at $\mu_*$. With coverage, $K_{N_j,Z_j}^{\rm check}-K$ and the associated direct stress loss obey U40 whenever the former is positive.

In particular the entire overlap needs asymptotically dense checks exactly when the reaction projection fills the transverse interval. On an edge-only branch arbitrary checks far from both edges cannot replace missing coverage of either active edge. This criterion concerns convergence of prices, not the sharp rate of that convergence.

## 14. A sharp reaction-error equivalent without a contact topology assumption

Continue under A1 and U40 at a fixed strict target with $G[u]=1$. This gives a coefficient in terms of the **known continuous solution** and approximation of its translated reactions. It does not require estimating a difference of two spectral roots. The rate need not be a power. Use fixed units. Write $u_\theta$ for the normalized critical translates, $p_\theta$ for their positive gap reaction, $Q_*=Q_{\mu_*}$ and $E$ for the kernel of the even fundamental projection. In particular
$$
 Q_*(u_\theta,v)=\int Cv\,dp_\theta,\qquad
 g_\theta=Cu_\theta,\qquad \int g_\theta\,dp_\theta=0.
$$
Here $C$ takes the gap on the entire overlap. First suppose the spring optimum has two or more distinct transverse levels, so $Q_*|_E$ is coercive by A1. A modification below covers the only remaining case.

Consider competing layouts of **exactly** mass $K$, at most $N$ springs (or unrestricted), and at most $m$ checks $Z$. Set $T=S_\mu-S_{\mu_*}$. Restrict to $\|T\|\le c_*/2$ in the Hilbert form norm, where $c_*$ is a fixed lower gap on $E$. Define
$$
 \begin{aligned}
 D_\theta(\mu,Z)&=\min_{\omega\ge0,\ \operatorname{supp}\omega\subset Z}
 \left\{\left\|C^*(p_\theta-\omega)+T(u_\theta,\cdot)
          \right\|_{(E,Q_\mu)'}^2+2\int g_\theta\,d\omega\right\},\\
 R(\mu,Z)&=\sup_\theta\{D_\theta(\mu,Z)-T[u_\theta]\},\qquad
 R_{N,m}=\inf_{\mu,Z}R(\mu,Z).
 \end{aligned}
$$
Then, along every joint count path of U40,
$$
 \boxed{\sigma-s_{N,m}(K)\sim R_{N,m},\qquad
 K_{N,m}^{\rm check}-K\sim R_{N,m}/M.}\tag{U49}
$$
For an individual layout the term $2\int g_\theta\,d\omega$ prices using checks where the actual gap is positive. Taking just a distance to the reaction support loses this contribution. The negative direct term is essential with longitudinally modulated purchases. At fixed $\mu_*$ this formula uses only the squared dual error plus slack. The optimized formula allows simultaneous changes in spring locations and strengths.

**Proof.** At a fixed phase the displayed difference equals the negative minimum of $Q_\mu[u_\theta+v]$ over $v\in E$ with $C(u_\theta+v)|_Z\ge0$. Introduce multipliers $2\omega$, minimize the coercive quadratic and use the stationarity identity above. The signs follow from subtracting the checked gaps. Strict feasibility follows by a constant opening. Equivalently project onto the finite intersection of half-spaces in the $Q_\mu$ metric. Its projection normal belongs to the cone of finitely many active normals by finite-dimensional separation on their span. This proves attainment and the formula for every finite list of checks. For fixed sites the minimum in $D_\theta$ uses a positive semidefinite Gram matrix and nonnegative weights. Its value follows by enumerating faces and solving the linear stationarity equations with the complementary inequalities. The inverse can use a single continuous Green operator on $E$ and the convergent series in $-Q_*^{-1}T$ with norm at most $1/2$. Only translated reaction pairings vary with phase.

The normalized carrier projection fixes a positive lower bound $G[u_\theta+v]\ge g_*>0$ by the free harmonic decomposition. The phase mean of $T[u_\theta]$ is nonpositive by U4. Thus $R\ge0$. Any field with nonzero carrier amplitude is a positive multiple of one of these tests. The zero projection is stable by coercivity. Therefore the actual stress loss $b=\sigma-s(\mu,Z)$ satisfies $0\le b\le R/g_*$. Nonnegativity uses the continuous optimum and the fact that checks relax the cone.

If $b\to0$, U40's compactness proof gives $\mu\rightharpoonup\mu_*$ and $\|T\|\to0$ by compact traces. Every normalized $G=1$ negative or zero test then has subsequential limit equal to a normalized translate, possibly plus an invisible affine in the exceptional case below. Its carrier projection thus converges in magnitude to the prescribed magnitude. This statement is uniform by contradiction on subsequences. In the slice of prescribed amplitude every negative test consequently has $G=1+o(1)$. Dividing by this $G$ proves $b=(1+o(1))R$ for these individual designs. Take direct near-optimizers first, which eventually satisfy the restriction on $T$ and give $R_{N,m}\to0$. Then take near-minimizers of $R$, which have $b\to0$ by the elementary bound. Infima can be approached to vanishing relative error by positivity from U15 and U40. This proves U49. Prescribed converging check sets work by the same argument.

**Midpoint-only springs.** Let $l$ be a nonzero relative affine tilt invisible at the midpoint. Split $E=E_0\oplus\mathbb R l$ with $E_0$ a closed complement containing the constant opening, and use the gap restriction only on $E_0$. In the phase formula take the supremum also over $z\in\mathbb R$. Replace $u_\theta,g_\theta,E$ there by $u_\theta+zl,g_\theta+zCl,E_0$, respectively, keeping $p_\theta$ fixed. Indeed $Q_*(l,\cdot)=0$. The linear slack may now have either sign. For fixed $z$ strict feasibility still holds. If there is a negative checked test with zero projection, adding large positive multiples of it to $u_\theta$ keeps the same projection and makes the infimum $-\infty$, so $R=+\infty$. Otherwise the previous bound applies. For $b\to0$ the two-sided affine control and normalization of U40 give exactly the same passage to the limit. This proves U49 also in this case. No artificial tilt stiffness is introduced.

There is an ordered finite interpretation of the outer infimum. For a fixed design and phase use the preceding Gram rule, and in the tilt case maximize the piecewise quadratic value over its finitely many $z$ intervals (the face equations and inequalities are affine in $z$). One may also use the primal negative infimum with dense fields and strictly positive checked traces, by the constant opening repair. It makes $R$ lower semicontinuous jointly in layouts and check coordinates, since each strictly checked test persists in a neighborhood. For a direct nested evaluation on the compact restricted design set, use dense slice tests $w_i=u_{\theta_i}+v_i$ with $v_i\in E$. Take the maximum of zero and the first $n$ continuous functions
$$
 \min(1,n[\min_Z Cw_i]_+)\,[-Q_\mu[w_i]]_+ .
$$
For no checks the first factor is one. This increases to $R$ and its compact minima increase to the minimum by subsequence compactness. Compute each continuous minimum by a dense layout list on the **unrestricted mass simplex** with a penalty $j(\|T\|-c_*/2)_+$ and let $j\to\infty$ first at fixed $n$ after dense minimization. The norm is continuous by compact traces and is a limit of finite unit-test maxima. This specifies the rate for arbitrary pressure support by ordered limits, without a uniform power or a finite stopping guarantee.

## 15. An explicit rate for square-integrable pressure on separated lines

The logarithm in U18 need not occur. Retain hypotheses 1–2 of [Sharp contact sampling](SHARP_CONTACT_SAMPLING.md) at fixed load, with the carrier projection taken on the free fundamental pair as there. Replace hypothesis 3 by these conditions:

* The reaction is $\sum_i p_i(x)\,dx\,\delta_{y_i}$ on finitely many distinct lines separated from the spring levels. Each $0\le p_i\in L^2(\mathbb T_L)$ is nonzero. The lines can be physical overlap edges or strictly inside. Additional gap zeros may carry no reaction.
* For a physical edge line use a $C^1$ gap with strictly positive inward derivative near its pressure support. For interior lines no slope assumption is imposed. For the lower bound at a physical edge when the zero set is larger, localize the longitudinal tests in the indicated slope neighborhood.

Define
$$
 A_i=\begin{cases}
 A_F&\text{physical edge},\\
 1/(4D)&\text{interior},
 \end{cases}
 \qquad H_i=\frac{2\zeta(3)A_i}{(2\pi)^3},\qquad
 c_i=H_i L^3\|p_i\|_2^2/M .
$$
Use unaveraged longitudinal integrals for the norms. Then
$$
 \boxed{K_{N,m}^{\rm check}-K=C_N N^{-3}
 +\frac{(\sum_i c_i^{1/4})^4}{m^3}
 +o(N^{-3}+m^{-3}).}\tag{U50}
$$
Omit the first term for unlimited springs. When the check contribution has positive limiting share the counts in arbitrarily small disjoint collars have fractions $c_i^{1/4}/\sum c_l^{1/4}$. There is no interval or finite-tip decomposition of the pressure support in this result.

**Lower estimate.** Use the independent U18 spring test. For an interior line take a fixed smooth periodic function $T$ approximating $p_i$ in $L^2$ and the U7 projected cylinder interpolant $q_i$ through **all** checks in its collar. Use relative gap $(1-q_i)\chi_i(y)T(x-\theta)$ with a smooth cutoff equal to one at the line and supported inside the collar. Its value vanishes at every check. Use opposite half displacements. The translated mean pressure pairing is $\int p_i T$ by zero mean of $q_i$ at each height. There is no spring work in this collar. The averaged squared bending bound is
$$
 \frac{D n_i^3}{H_I L^3}\int T^2+O_T(n_i^{5/2}+1),
$$
by U7, product expansion and compact transverse support, where $n_i$ counts checks in the collar. Here $H_I/D=H_i$ exactly. The translated multiplier can have either sign.

On a physical edge use the lift in U18 §3 with $T$ fixed smooth supported in the positive-slope neighborhood and safety subtraction $m^{-6}$ on the **whole** line. Its averaged energy divided by $m^3$ is at most $(n_i/m)^3\int T^2/(H_iL^3)+o(1)$ by the same Fourier estimate. To handle additional gap zeros outside this neighborhood, multiply the lifted field by a smooth longitudinal cutoff translated with $T$, equal to one on its support, between zero and one, with support in the slope neighborhood. For this cutoff choose transverse collar width sufficiently small that the inward inequality holds throughout the support. The leading Hessian term can only decrease in the positive bending metric. Lower derivative terms are $o(m^3)$ by the uniform $L^2$ bound of the lift and interpolation with its $O(m^{3/2})$ Hessian norm. At projected sites the trace before cutoff is negative by the safety margin. The U18 Poisson estimate for the inward change uses only the $O(1)$ sup norm and $O(m)$ Lipschitz bound of the trace here. Thus subtracting the lift at a fixed multiple of $m^{-3}$ passes all checks, also after multiplication by the cutoff since the original gap is nonnegative. The average linear contribution is $\int p_i T+o(1)$. Such smooth approximants exist by compactness of the pressure support inside the slope neighborhood.

Optimize the scalar multiples of $m^{-3}$, then let $T\to p_i$. For fractions $\alpha_i$ this costs at least $\sum_i c_i/\alpha_i^3$ in the scaled price, with an infinite bound for any vanishing fraction. The collars can be fixed before taking the limit. Minimizing over the simplex gives U50 and its allocation.

**Recovery and slack on irregular zero sets.** On each line use uniform grids of step $h_i=L/n_i$ with the stated fractions. Use the unmodified positive linear interpolation assignment of U22, including at grid nodes outside the zero set. Write $g_i$ for the unshifted trace. Then $g_i\in H^3(\mathbb T_L)$. Indeed each high harmonic is a diagonal compliance $O(|k|^{-3})$ times the corresponding pressure coefficient, plus separated transfer from the other pressure lines and spring levels. The free high blocks are invertible. The same three-order bound follows by rescaled energy and trace, and all right-hand sides have square-summable coefficients by the $L^2$ hypotheses and bounded displacement on the spring rows. Finitely many remaining modes do not affect this conclusion.

The trace and its first two derivatives vanish almost everywhere on $\{p_i>0\}$ by contact and the Sobolev level-set property, and so does its third derivative almost everywhere there. In fact the first two derivatives and the trace vanish on the **closed support** of $p_i\,dx$ by continuity. The third derivative vanishes almost everywhere on that closed set by applying the level-set property to the second derivative. For any cell meeting the support, Taylor integration from a support point gives a nodal value bounded by $C h_i^{5/2}\|g_i'''\|_{2,\rm cell}$. The assigned mass is at most $h_i^{1/2}\|p_i\|_{2,\rm cell}$. Hence total slack is bounded by
$$
 C h_i^3\|p_i\|_2\,\|g_i'''\|_{L^2(\{\operatorname{dist}(\cdot,\operatorname{supp}p_i)\le h_i\})}
 =o(h_i^3)
$$
uniformly in translation. This step is needed since the check points themselves can have strictly positive gap.

For the squared residual, first approximate each fixed $p_i$ by a finite trigonometric sum. U22 gives $H_i h_i^3\|p_i\|_2^2$ to leading order by the separated symbol of U23, using the continuing profile on both sheets at an interior line. Pass to $L^2$ by the uniform interpolation bound of U22 and the triangle inequality on the norm. All bounded modes have residual $O(h_i^2)$ at fixed load. Thus the separated spring and check terms add as in U23. Completion of the square with proportional additional stiffness proves U50. If some separated physical edge lines instead satisfy the genuine nonzero tip hypotheses of U18, those lines alone determine the leading logarithmic check term. Allocate $m/(\log m)^{1/4}$ sites per remaining square-integrable line, which costs $o(m^{-3}\log m)$ on each and uses $o(m)$ sites in total. Use the lower tests just on the singular lines for that leading equivalent.

## Finite-count and uniform mixed continuation

[FINITE_COUNT_CLOSURE.md §§2–5](FINITE_COUNT_CLOSURE.md) derives X1–X2, uniform compact-strict-range count orders subject to variance/coercivity and the specified area nonconcentration for matching orders; X6–X9 give an explicit full-field spatial rounding bound and two-sided closed-limit finite-count stress evaluation, including arbitrary locations. X8 gives an extended-real exact budget limit even at equality. This is not a sharp remainder or an evaluated optimum for a particular finite count.
