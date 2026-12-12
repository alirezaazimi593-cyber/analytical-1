# Capacity bounds, topology stability and a sharp separated crossover

Continuation of [FINITE_COUNT_CLOSURE](FINITE_COUNT_CLOSURE.md), [FINITE_RATIO_CAPACITY](FINITE_RATIO_CAPACITY.md), [AREA_FORMATION](AREA_FORMATION.md) and [SHARP_AREA_DISCRETENESS](SHARP_AREA_DISCRETENESS.md) at e0013f1af95058c180f87a2556cb51be7aaad7d7. Use the full periodic, identical Kirchhoff–Love two-sheet model, prescribed prestress independent of spring design, frictionless initially touching unilateral gap, fixed positive clearance, no half factors, D=D_r, and only common affine gauge removal. No result below assumes an actual area band has been found in either original geometry. The sharp planar coefficient inherits external input G in P8; this continuation does not independently verify that input.

## 1. A larger universal lower capacity bound (M5)

Use exactly the dimensionless cell M4 (including the outside Y<0). Let a=6^(1/3), c=a/2, s=w^(-1/3), and define
$$
 B(k)=\frac{k}{210}+\frac4{105k}+\frac{12}{5k^3},\qquad
 A(k)=\frac1{900B(k)},\qquad
 k_*=\sqrt{4+2\sqrt{382}} .
$$
Then for either class of patterns, for every k>0,
$$
 \boxed{
 C_Y(w)\ge c s+
 A(k)\left(\frac{1-\exp(-ka s)}{ka s}\right)^2,\qquad
 C_Y(\infty)\ge A(k_*).
 }\tag{M5}
$$
Take the continuous value at s=0. One can maximize the first bound over k, or combine it with Z1/Z8 by taking their maximum. The best k for the rigid bound need not maximize the finite-w bound. In particular A(7)=343/14130, and A(k_*)=0.0243949037461562... instead of 539/130784=0.0041212992414974... in M2 (about 5.92 times the old lower bound). This is not the exact rigid constant; the strict grid upper comparison of Z8 remains valid. The dense-end bounds Z1/Z8 may be stronger at small w.

**Proof.** On a unit longitudinal interval take f(X)=X²(1-X)². On the entire transverse line take the nonnegative, continuously differentiable function
$$
 G_k(Y)=
 \begin{cases}(k^{-1}-2Y)e^{kY},&Y<0,\\ k^{-1}e^{-kY},&Y\ge0.\end{cases}
$$
It has G_k'(0)=-1, and both pieces are in H² when joined. Their exact integrals are
$$
 \int_0^1 f=1/30,\quad
 (\int f²,\int(f')²,\int(f'')²)=(1/630,2/105,4/5),
$$
$$
 (\int_{\mathbb R}G_k²,\int(G_k')²,\int(G_k'')²)
 =(3/k³,1/k,3k).
$$
So the Hessian norm squared of fG_k is B(k). For an arbitrary M4 pattern, project all its sites to the longitudinal circle and merge projections only for purposes of finding gaps. Let the distinct projections determine cyclic intervals of lengths l_j (positive), sum l_j=T, number n<=T. There is no restriction on their individual lengths. On such an interval starting at x_j use
$$
 V_j(X,Y)=l_j^2 f((X-x_j)/l_j)G_k(Y/l_j)
$$
and zero outside the interval, using the periodic interpretation at a seam. Both value and first derivatives match zero there. It is nonnegative, vanishes at *every actual site* at any height, has Hessian norm squared l_j² B(k), and minus the integral of its inward slope on the cut equals l_j²/30. Distinct intervals have disjoint energy supports.

For the rigid problem insert v=sum_j A_j V_j, with A_j=(30 B(k))^(-1)>0. Each correction preserves Q+v>=0 and every rigid constraint. The release is at least A(k) sum l_j²/T>=A(k) by Jensen, since n/T<=1. The case of no projections gives infinite release as in M4. Differentiation of B(k) gives k⁴-8k²-1512=0 and its positive minimizing root k_*. This proof uses the actual rigid constraints, not a penalty limit.

For finite w use the FZ9 mean profile U from Z5 with scale s: U=s²/a-csY for Y<0 and U=s²(a-Y/s)_+³/(6a) for Y>=0. It is nonnegative everywhere. Its Hessian and slope release with continuous cut penalty w U(0)² is c s. Since U is decreasing inward and the discrete weight density is at most w, its work at the actual sites is at most that penalty. Adding any nonnegative linear combination of V_j leaves the sampled work unchanged. The mean curvature is U''=1-Y/(as) on (0,as) and zero elsewhere. Integration by parts yields
$$
 -\int (V_j)_Y(X,0)dX-\int U''(Y)(V_j)_{YY}dXdY
 =\frac1{as}\int[V_j(X,0)-V_j(X,as)]dX
 =\frac{l_j²}{30}\frac{1-e^{-ka s/l_j}}{ka s/l_j}.
$$
All expressions have the M4 cell scaling; the linear and cross terms are twice this quantity. Maximize separately over each A_j>=0 to obtain added release A(k)/T times
$$
 \sum_j l_j^2 [(1-e^{-z_j})/z_j]^2,\qquad z_j=ka s/l_j .
$$
For fixed t=ka s>0 the summand as a function of l is [l²(1-e^{-t/l})/t]². The nonnegative expression inside the square is convex, since the second derivative of l²(1-e^{-t/l}) is 2-e^{-z}(2+2z+z²)>=0. Extend it by zero at l=0. Its square is convex as well. Jensen and the increasing secant from zero show that the sum divided by T is at least its value at l=1, since n/T<=1. The bound thus holds for every admissible pattern before taking the infimum in M4. All tests have finite Hessian energy and obey the obstacle also on the outside. No symmetry or periodic-grid optimality is used.

In physical variables M3 implies liminf Delta N_f/(2LS)>=A(k_*); equivalently the lower coefficient in the leading minimum count law increases by the same factor relative to M2. The new lower bound does not decide the exact equality schedule in X9 or the order of the next term.

## 2. Local stability of the support and an onset exclusion (A39–A40)

Fix clearance and a strict target in a compact interval where A1 and the hypotheses of A29 hold. Use the even normalized critical exposure with G=1, denoted psi_s, its maximum M_s, and the unique measure beta_s. Suppose at s=s_0 the entire maximum set is a **finite** set of charged levels y_i (all masses positive). Assume at every interior level psi''(y_i)<0, and at a charged left cut psi'(e)<0, at a charged right cut psi'(o-e)>0 (derivatives in the increasing y coordinate).

Then on a neighborhood of s_0 the optimum has exactly the same number of rows, no diffuse mass, and each row remains near its original level. Charged cuts remain at those cuts. The interior row locations and row masses are locally Lipschitz in s:
$$
 \boxed{|y_i(s)-y_i(s_0)|+|b_i(s)-b_i(s_0)|\le C|s-s_0|.}\tag{A39}
$$
The units in this estimate are fixed. The neighborhood is not asserted to be uniform to either attainable endpoint. For this result the exact maximum set matters, not only the set of charged levels.

**Proof.** A29 gives strong H² Lipschitz continuity after a common phase choice. The Hilbert-valued one-dimensional trace estimate on the fixed interior band applied to g and g_y gives Lipschitz continuity of psi and psi' in the sup norm: psi'=2<g g_y>_x, and both L²_x-valued traces are uniformly controlled by H². T6 bounds psi''' uniformly on the same band, including one-sided traces at atoms, so psi'' is equicontinuous. Together with uniform convergence this gives convergence in C² (for example integrate the second difference of psi with step t; the error is O(t) and the difference of the quotients is O(|s-s_0|/t²)). The constants are uniform on a compact strict interval by the same bounds as X1. For cuts one can use a slightly larger physical interior band, or one-sided differences. M_s is Lipschitz by taking the maximum. Choose disjoint neighborhoods of the charged levels, so the inward cut slopes have strict sign and interior second derivatives are strictly negative throughout each neighborhood. The compact remainder has a strict exposure gap from M. These properties persist locally. There is at most one maximizing point in each neighborhood, and only the cut itself can maximize in a cut neighborhood. By U14 each neighborhood must still carry positive mass, testing with a continuous function supported inside it. Thus exactly one charged level remains in each, and U4 excludes all other mass. At interior levels use psi_s'(y_i(s))=0 and the uniform strictly negative curvature in that neighborhood, together with the Lipschitz psi' estimate, to obtain the location bound. For the mass use a smooth bump equal to one on the smaller neighborhood of that row and zero near the others. The improved Lipschitz negative H²-norm bound in C20 (fixed clearance) gives the mass estimate. Reapply the same argument at nearby parameters to obtain local Lipschitz dependence between any two of them.

A complementary screen concerns a sequence of positive bands appearing at a strict target s_0 where there is no diffuse mass. Assume A1/A29 and the local residual continuity of A15–A19. Suppose compact positive subintervals shrink to an interior point y_0 and their support points converge to it. The earlier A19 argument forces psi=M, psi'=psi''=0, R>=0 there. In addition,
$$
 \boxed{\beta_{s_0}(\{y_0\})=0\quad\Longrightarrow\quad R_{s_0}(y_0)=0.}\tag{A40}
$$
If R(y_0)>0, it stays positive on a neighborhood. A17 makes the maximum set in its positive component an interval, singleton or empty. With no diffuse mass and the given maximum it must be a singleton. U4 then confines any local mass to the singleton; the assumed absence of an atom makes this mass zero. A16 gives psi''''=(2M/(DL))R>0 on the neighborhood and psi is C⁴ there. At a local maximum with psi'=psi''=0 the third derivative must be zero and the fourth derivative nonpositive, by the two-sided Taylor expansion. This is a contradiction. Thus an interior band born from an uncharged point requires vanishing residual as well as the flatness conditions. A flat *charged* row is different: the third derivative can jump by A16, so the argument does not exclude a positive R there.

For the first loss of strict extreme-pair placement at an interior strict target, A39 implies an additional interior equal-exposure point or loss of the strict inward cut slope. For the first appearance of diffuse mass, A39 excludes every strictly exposed nondegenerate finite-row configuration. A40 is a necessary condition, not a sufficient bifurcation law; it does not locate the two reference transitions. A possible band collapsing to a cut needs separate one-sided analysis.

## 3. A sharper integrated alias bound (T8)

The following consequence of T1–T5 is needed because an O(h^5) pointwise squared-trace alias is not small enough for a moving target with area mass of order N^(-1/2). On a compact strict range with the uniform bounds in X1, let y_j be consecutive equally spaced levels in a fixed interior band with step h, with arbitrary common offset. For n large,
$$
 \boxed{
 h\sum_j |\widehat{g^2}_n(y_j)|
 \le C\{|n|^{-5}(h+|n|^{-1})+|n|^{-6}\}.
 }\tag{T8}
$$
The sum is restricted to the band. The same estimate holds when multiplied by any uniformly bounded transverse weights. In particular summing over the nonzero longitudinal aliases at a grid with period step h=L/m gives O(h^6), uniformly in longitudinal phase. This is an integrated estimate, not an improved pointwise trace theorem.

**Proof.** In the proof of T3/T5, keep the decaying transverse kernel in the high-mode source bound instead of replacing it by its maximum. On a slightly larger compact interior band, for a bounded positive transverse source measure theta (the transverse marginals of pressure and spring mass, plus harmless cutoff contributions), the high gap modes satisfy
$$
 |g_j(y)|\le C|j|^{-3}\left(\int e^{-c|j||y-z|}d\theta(z)+e^{-c|j|}\right).
$$
The mass of theta is uniformly bounded. This follows directly from T4, the bounded source total variation and separated cutoff commutators of T3; the finite projection forcing has only low longitudinal modes. At each z the arithmetic series of exponentials over equally spaced levels satisfies h sum exp(-c|j||y_l-z|)<=C(h+1/|j|), uniformly in the offset. For the high-high terms of the T5 convolution use this bound on one factor and T3's sup bound on the other. Both indices have size at least |n|/4. Summing |j|^-3 |n-j|^-3 gives O(|n|^-5), so the weighted high-high sum is O(|n|^-5(h+1/|n|)). For the low-high pressure term use the actual proof of T5: its per-source bound is C|n|^-5 exp(-c'|n||y-z|). This follows from the second-moment convolution estimate there and g=grad g=0 at the interior contact sources, absorbing the factor |y-z|² into the exponential. The same exponential sum applies. The spring low-high term is O(|n|^-6) pointwise because its high source coefficient is O(|n|^-3); the other separated terms decay faster. The weighted sum of the pointwise term stays O(|n|^-6) on the fixed band. This proves T8. At aliases n=km with m=L/h, sum the bound using the convergent powers of |k|; the result is O(h^6). All constants refer to a fixed positive physical clearance.

## 4. A sharp uniform mixed law for separated nonconcentrating profiles (X10)

This is a conditional theorem for the original plate model, not an assertion that these conditions hold at a reference transition. The load may depend on the count. Fix the geometry and clearance. Let the target s_N approach a strict target s_0, in a compact interval with a simple even translated critical orbit and uniformly coercive complement, as in X3 and A29. Suppose its unique optimal transverse measure has:
* a fixed finite nonempty list of distinct charged levels y_i with masses b_(i,N)->b_i>0;
* a diffuse part of mass m_N, supported a fixed positive distance from those levels. When m_N>0 write its areal density as m_N r_N(y) (thus integral of r_N over the two-dimensional strip is one);
* nonnegative r_N converging in essential sup norm to a bounded nonnegative continuous profile r_0 on the permitted strip, integral one. It suffices that the limit be continuous on finitely many bands and admit exhaustion by compact positive subbands with negligible omitted mass. The diffuse supports stay separated from the rows. At m_N=0 no profile is needed.

Assume sqrt(N) m_N -> lambda in [0,infinity). For lambda>0 put
$$
 J_0=\int_{\mathcal P} r_0^{2/3}dA,\quad
 A=\frac{H_I L²}{D}\left(\sum_i\sqrt{b_i}\right)^4,\quad
 B=\frac{\mathcal Q_2}{D}\lambda² J_0³.
$$
If lambda=0 put B=0, requiring only a uniform bound on r_N. Then the full free-position, free-strength problem satisfies
$$
 \boxed{
 \lim_{N\to\infty}N³(K_N^\star(s_N)-K(s_N))
 = \min_{0\le\gamma<1}
 \left\{\frac A{(1-\gamma)^3}+\frac B{\gamma²}\right\}.
 }\tag{X10}
$$
Here B/gamma² is infinity at gamma=0 for B>0, zero for B=0. When B>0 the unique minimizer is the root
$$
 3A\gamma^3=2B(1-\gamma)^4,\qquad 0<\gamma<1.
$$
At that root the value is A(1+gamma/2)/(1-gamma)^4. The optimal limiting count fraction on the diffuse bands is gamma, with normalized spatial count density r_0^(2/3)/J_0 there. The fraction at row i is (1-gamma)sqrt(b_i)/sum sqrt(b_j). At B=0 the limiting value is A. The formula is algebraic, without a remaining coupled cell optimization under these hypotheses. It inherits the single planar scalar of D1. It is not a two-term equivalent at a fixed positive diffuse mass.

**Lower bound.** X1 gives a bounded N³ excess on the stated sequence, with the uniform constants in its proof. For any competing sequence with bounded N³ excess, U6 holds uniformly. Its mass converges to the limiting continuous measure. Moreover on a compact positive limiting subband, testing U6 with a fixed smooth function supported there and dividing by m_N (lambda>0) proves local weak convergence of the normalized discrete mass to r_0 dA. Thus the number of sites in each fixed interior square of positive area tends to infinity; otherwise compact extraction in a smaller open square would give a finite atomic limit rather than its positive density. Choose finite small squares inside positive subbands where r_0 varies relatively by at most eta² and stays bounded below. Essential uniform convergence gives the same oscillation bounds, with arbitrarily small slack, for r_N. D2's local centroid completion proof gives clamped error norm
$$
 e_{j,N}\ge m_N\,\frac{\sup_{B_j}r_N\, l_j³}{n_j}
  \left(\frac{\sqrt{\mathcal Q_2}}{1+\eta}-C\eta-o(1)\right).
$$
All tests use the actual density on the square; all such squares eventually belong to positive diffuse bands up to null sets by A16, continuity and U4. Thus the critical exposure is M_N on the entire square by continuity. The D3 sign-preserving perturbations are supported inside these squares.

Independently perform U7's projected interpolation lower tests in disjoint fixed narrow neighborhoods of the finitely many charged levels, avoiding every selected square. Uniform weak mass convergence gives the row mass lower limits b_i, and uniform T2 bounds and continuity in the stress parameter give the same Hessian leading estimate in U2 §4. Use the sum of the row and area test changes on the U4 orbit: the changes have disjoint supports, so all bending, geometric and spring quadratic cross works vanish. The two linear work estimates use the same M_N, bounded above and below by positive constants. The row test amplitude is O(N^-3); the area Riesz test has H² norm O(N^-3/2) by U6. Their sup norms tend to zero, so the common multiplicative perturbation preserves the whole cone. Optimize the coefficients independently in the quadratic inequalities as in U2 §4 and D3. Along a weak limit of normalized count measures, then shrink row neighborhoods and exhaust the positive subbands, the bound is
$$
 \liminf N³\delta_N\ge
 \frac{H_I L²}{D}\sum_i\frac{b_i²}{\alpha_i³}
 +\frac{\lambda²\mathcal Q_2}{D}
   \frac{J_0³}{\gamma²},
 \qquad \sum_i\alpha_i+\gamma\le1 .
$$
The usual infinity convention applies for a positive term with zero fraction. For the second term this is precisely D3 and Hölder with the factor N m_N²->lambda²; localized subbands also give the allocation equality condition of D2. The row and area test estimates are taken for fixed families before the count limit and then exhausted, not a simultaneous growing-family assertion. At lambda=0 omit the area tests. Minimizing over the fractions gives the asserted lower bound and the stated necessary fractions at equality.

**Upper bound, preparation.** Fix positive fractions alpha_i,gamma and a small reserve theta>0, reducing the main count by a fraction theta. Use the U9 longitudinal grids at the fixed rows, with the actual masses b_(i,N). All estimates there hold uniformly along the load sequence: the stable high-frequency inverse block limit is uniform for bounded stress and mass on separated fixed interior levels, and the gap Fourier estimates and compactness used there are uniform by X1. The direct diagonal work is O(N^-5). Pay their positive row increments (H_I L²/D)b_(i,N)²/n_i³.

For the main diffuse part choose finitely many fixed smooth nonnegative functions r_j compactly supported on disjoint positive subbands, below r_0 by a strict margin wherever nonzero. By essential uniform convergence they are below r_N for large N. Their union approximates its total unit mass and J_0, with omitted normalized mass eta arbitrarily small. Use D4–D5 for the main grids with density m_N r_j and spacings h_j of order N^-1/2. For clarity the direct diagonal estimate is now o(N^-3): at any normalized carrier phase the continuous exposure equals M_N on these charged bands, so the transverse quadrature of the mean is just M_N times the smooth density quadrature, with error O(h_j^k) for any fixed k by its Fourier aliases. The longitudinal error after the transverse grid sum is O(h_j^6) by T8, times m_N. Thus no O(N^-3) term is lost at crossover. The D4 oscillating tensor dual bound is uniform after division by m_N h_j², by the same compactness proof (the profile r_j is fixed, and only g and the stable complementary form vary). The positive D5 increments have masses (E(nu)/D)m_N² h_j⁴ int r_j², where E(nu) is the selected periodic scalar rule's energy. Their work pays the corresponding leading squared residual at every critical phase.

**Separation of the leading residuals.** The row and area squared inverse errors add at this scale, not just by a triangle inequality. Here is the localization argument for this step. In the stable complement, for a row error discard the finitely bounded frequency part and the low-amplitude alias tails by the U9 estimates, so their dual norm is o(N^-3/2). More explicitly first retain finitely many fixed carrier Fourier coefficients of the gap in the aliases k n_i+j, k nonzero; take the count limit, then let the number retained tend to infinity. The omitted tail has arbitrarily small scaled norm uniformly by T3/U9. For each retained row load use the full-line relative Hessian Riesz kernel at its longitudinal frequency xi, proportional to (1+|xi||y-y_i|)exp(-|xi||y-y_i|)/(4D|xi|³), with the same Fourier convention as U9. Use opposite half changes of the two sheets and multiply by a smooth transverse cutoff in a fixed tube around that row disjoint from the area supports and other row tubes. In the principal Hessian norm this has the same norm and pairing to leading order: the cutoff changes the kernel by exponentially small terms in |xi| times a polynomial, summable on the aliases. It is orthogonal to the finitely many free carrier frequencies for sufficiently large N. The relative bending determinant integrates to zero on the cutoff support; the mean component cancels. The difference between the actual stable Riesz functional and this principal Hessian pairing, after multiplication by N^(3/2), tends to zero in the complementary dual norm. Indeed the cutoff errors vanish, the high-frequency fields with this scaling are bounded in H² and weakly null, and geometric and continuous spring work are compact lower-order forms, uniformly for the bounded weakly convergent measures (use compactness in continuous displacement and H¹). This establishes localization of the Riesz representatives up to o(N^-3/2), taking the retained-tail limit as above. Their cross work with the main area functional is zero on the cutoff fields because of separation, and o(N^-3) on the inverse error since the main area functional has norm O(N^-3/2). The same argument applies across distinct rows. The argument requires the fixed separation in the hypotheses; it cannot be applied when a band meets a row at a moving scale.

**Reserve and recovery.** The residual density has mass q_N<=C eta m_N for sufficiently large N (with eta increased slightly to cover the approximation error), and is bounded by C m_N. All atoms were retained separately. Use width intervals O(1/m) with m a small multiple of sqrt(N), then the U10 positive quadrature through degree four within the support and U11 longitudinal grids of m points per node. Their count fits the fixed reserve. The largest interval mass is O(m_N/m); sum p_j²<=C(m_N/m)q_N. U10–U11 bound their total squared dual error by C_theta m^-4 m_N q_N, which is O(C_theta eta N^-3). The direct transverse work is *exactly zero* for every normalized critical phase since every node lies in the original allowed support, where psi=M_N, and masses match. The longitudinal direct work is O(q_N m^-5)=O(C_theta eta N^-3). These estimates also hold when lambda=0, with the scaled errors tending to zero if the entire diffuse mass is assigned to the reserve. All correction grids converge in work form norm. The reserve cross work costs at most O(C_theta sqrt(eta) N^-3) by Cauchy–Schwarz. The positive main increments plus a common strengthening pay the remaining diagonal and squared dual errors by U8. The only carrier family is the simple orbit, so there is no uncontrolled noncritical direction in this application of U8; the complement gap is uniform.

For the fixed main bands the D5 allocation calculation gives leading scaled area cost at most (E(nu)j²/D) lambda²/(main diffuse fraction)² times the cube of sum (V_i² int r_i²)^(1/3). As in D5 this last quantity tends to J_0³ by fine subbands and inner smooth cutoffs. Send the profile approximation error to zero at fixed reserve, choose the periodic scalar rules approaching Q_2, then send theta to zero. The row allocation cost is the U9 sum at fractions alpha_i. Optimize them and gamma. At lambda=0 use only the main row grids and a reserve for the residual, then send the reserve to zero. This proves X10.

The scalar relation is strictly convex in gamma for B>0. Useful **iterated coefficient** expansions as B/A varies are
$$
 \begin{aligned}
 B/A\downarrow0:\quad &\gamma\sim(2B/(3A))^{1/3},\\
 &\min=A+\tfrac92 A(2B/(3A))^{1/3}
       +O(A(B/A)^{2/3}),\\
 B/A\uparrow\infty:\quad &1-\gamma\sim(3A/(2B))^{1/4},\\
 &\min=B+\tfrac83 B(3A/(2B))^{1/4}
       +O(B(A/B)^{1/2}).
 \end{aligned}
$$
These follow by substituting the stationary equation and expanding. They are expansions of the limiting scalar function, not the subleading N^(-9/4) coefficient of a fixed mixed plate. In particular the proof cannot interchange the limit lambda->infinity with N->infinity. A shrinking concentrating band, new tiny atoms, a band attached to a charged row, and the occurrence of the assumed profiles in either original geometry are not decided here.

## 5. Sharp equal-strength recovery for a uniform pure band (D9)

At a fixed strict target assume the simple orbit and coercive complement as in X3. Suppose, conditionally, the entire optimal measure is a constant areal density rho>0 on one band Omega=T_L x [a,b] within the permitted strip, with no atomic part, K=rho V, V=L(b-a). This hypothesis is not asserted to hold for the reference geometries. Then identical spring strengths with at most N sites attain the D8 lower bound:
$$
 \boxed{\lim_{N\to\infty}N²(K_N^{=}-K)
       =\mathcal Q_2 K² V/D.}\tag{D9}
$$
The number of sites used is asymptotically N, no repeated sites are needed, and their typical interior pattern is triangular. A boundary correction is important: simply truncating a periodic equal-weight grid can introduce a transverse moment error of order N^-1 and hence an additional leading squared norm.

**Construction.** Choose integer n_x,n_y with n_y even, n=n_x n_y<=N, n/N->1, spacings h_x=L/n_x,h_y=(b-a)/n_y and h_y/h_x->sqrt(3)/2. For example round down counts proportional to sqrt(N), taking n_y even and reserving O(sqrt(N)) sites to fit; both ratios converge. At each y_j=a+(j+1/2)h_y for j=0,...,n_y-1 put n_x equally spaced longitudinal sites, shift odd rows by h_x/2. Give every site weight K/n=rho h_x h_y. Move only the first row down by h_y/24 and last row up by h_y/24, keeping both inside the band. The mass is unchanged, and the equal-weight transverse rule preserves the first moment. No site is on a physical overlap edge.

**Boundary estimate.** Write eta_y=rho(h_y sum delta_(y_j)-1_[a,b]dy) for the modified transverse error (use the longitudinal area normalization). Its compact second primitive F defined by integrating the hinge (y-z)_+ against eta_y exists because both moments vanish. In each unmodified interior cell the original midpoint primitive equals rho h_y² P(t), t=(y-y_cell)/h_y, with P(t)=-t²/2+(t-1/2)_+, mean -1/24. The first row displacement adds rho h_y²/24 between the two end cells; the opposite displacement restores zero outside. Thus in all interior cells F=rho h_y²(P(t)+1/24) is periodic of zero mean, and in the two end cells its absolute value is O(rho h_y²). Consequently F/h_y² is uniformly bounded and weakly tends to zero in L². This is the explicit correction of the low-frequency moment.

Take a fixed smooth transverse cutoff r between zero and one, supported in the band interior, equal to one except in a boundary strip of width O(eps). Split the measure difference into r times the unmodified bulk lattice difference and (1-r) times the remaining actual difference. This is a proof decomposition only: the constructed site weights remain exactly equal. For a transverse averaged H² test phi, the latter's longitudinal mean error is
$$
 \int F[(1-r)\phi]''.
$$
The part with two derivatives on phi is at most C h_y² sqrt(eps)||phi||_(H²) by the support of 1-r. For fixed cutoff the terms with at most one derivative on phi are o(h_y²) uniformly on bounded H² tests: F/h_y² is weakly null and those derivatives are precompact in L² on the fixed band. For the nonzero longitudinal part, its aliases are m n_x, m nonzero, with arbitrary phases. The full-cylinder inverse Hessian kernel for each alias k=2pi |m|/h_x has absolute bound C k^-3(1+k|y-y'|) exp(-k|y-y'|), by the Fourier transform of (xi²+k²)^-2. The modified row spacings are still comparable to h_y. Since k h_y is bounded below for |m|>=1, the absolute row sums of the rescaled exponential matrices are bounded independently of the count and m. The Schur inequality and the sum of k^-3 bound the squared dual error by C h_x³ sum_j (rho h_y(1-r(y_j)))², hence by C h_x³ h_y(eps+h_y). Fixed longitudinal factors L are absorbed in C. Test functions on the physical overlap can be extended by a fixed cutoff supported strictly inside it; the H² norm bound then applies on the full cylinder. Multiplication by the uniformly bounded H² gap is bounded in H². Therefore the remaining boundary functional on the stable complement has dual norm at most C h_x² sqrt(eps)+o_eps(h_x²). The leading constant in C is independent of eps; only the little-oh term uses cutoff derivatives. This handles the boundary without an unproved periodic truncation estimate.

**Interior coefficient and exact strengths.** The main unmodified lattice has rectangular period h_x by 2h_y with two equally weighted sites; its cell area per site is h_x h_y. After rescaling to unit covolume its reciprocal lattice tends to the triangular reciprocal lattice, so the scalar oscillating tensor squared norm per area divided by (h_x h_y)² tends to Q_triangle by absolute convergence of the reciprocal fourth-power sum, uniformly for aspect ratios in a compact range. Apply the D4 compactness/tensor argument to the smooth fixed r rho on the interior. It yields squared dual norm at most
$$
 (\mathcal Q_2/D)(h_x h_y)^2\int_\Omega r²\rho² g^2 + o_\epsilon(h_x^4)
$$
with the limiting triangular constant, for every critical phase. Uniformity follows either from the Fourier tail bound for the rescaled tensors on the rectangular torus or from finite Fourier truncation followed by that uniform tail. The integral of g² in x is L M on the entire band. By the boundary estimate and Cauchy–Schwarz the full squared norm has scaled limsup at most M Q_2 K² V/D + C sqrt(eps)+C eps after multiplication by n². Send eps down to zero after the count limit. The direct diagonal work is o(n^-2): the averaged part is exactly zero by total mass and psi=M on the band; the longitudinal part is O(K n_x^-5) by T5, including the shifted end rows. Strengthen all sites proportionally by an excess (Q_2 K² V/D+epsilon_0)n^-2, with epsilon_0>0. U8 pays the squared norm and the diagonal error, since critical work is KM>0 and the simple orbit is the whole nonzero-carrier family. Send epsilon_0 to zero; all site strengths remain identical. The lower bound is D8 for arbitrary layouts, so this proves D9. Pure variable densities and mixed measures with finite separated row mass have additional mass allocation/boundary issues; this argument does not establish the general D8 upper bound.

## 6. Scope and arithmetic

The [small arithmetic check](../verification/analytical_validation/capacity_and_crossover_checks.py) verifies exact integrals for M5, the rational k=7 lower constant, the midpoint second primitive and moment cancellation for D9, and the algebra of the stationary value of X10. [Executed output](../verification/analytical_validation/capacity_and_crossover_checks_results.txt). The decimal for k_* is display-only; the analytical radical and rational bound are exact. No full reference contact branch, Green limit programs, physical validation or independent proof of P8 has been run. The additional assumptions in A39–A40, X10 and D9 are explicit. M5 is a strict improvement of the *rigid lower bound*, not a solution for either universal cell function.

Remaining first-paper tasks: actual sign of C17 and first support loss in the two reference geometries; general sharp crossover for shrinking, concentrating or attached bands and the fixed-mixed subleading law; general equal-strength recovery with nonconstant density/row mass or arbitrary relocations; exact finite-ratio and finite-pitch pattern optimizers; sharp finite-count remainders and prescribed equality schedules at critical counts. The existing F18 and U59 certified intervals are unchanged. The main fixed-target U1/U2/D1 theorem is support-conditional in its classification and inherits the external planar input. Neither a universal reference support classification nor independent review of all inherited arguments is claimed.

**Follow-up to the equal-strength scope:** X11–X13 in FINITE_COUNT_CLOSURE §8 resolve the earlier free-relocation caveat for fixed finite pure-row optima, under the simple orbit/coercive complement. They do not cover equal-strength mixed or general area distributions. The other limitations in §6 remain unchanged.


**Further fixed-target equal-strength recovery:** D10–D13 of [SHARP_AREA_DISCRETENESS](SHARP_AREA_DISCRETENESS.md) now cover a finite union of separated positive bands with continuous density bounded below on the closed bands, including a finite number of separated row atoms. The exact triangular constant for at-most counts follows with input G. This resolves part of the remaining D9 scope, not the moving concentrating/attached-band crossover or arbitrary vanishing-density/infinite support. X17–X21 of FINITE_COUNT_CLOSURE resolve the odd-count prefactor in specified contact geometries and its actual reference onset limit. F22 further improves the reference strict row intervals; C17 remains unresolved above them.
