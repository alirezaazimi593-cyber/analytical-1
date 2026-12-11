# Free transverse vector placement, including an active contact cone

## 1. A global exposed-design theorem at the first principal scale

This is a sufficient theorem, not an assertion that arbitrary thin-walled sections have an exposed two-row optimum. It treats vector observations on the full elastic field and permits arbitrary transverse and longitudinal locations in the admissible strip. It includes the bilateral space and a homogeneous closed convex contact cone. Prescribed prestress and fixed footprints are used. All hypotheses below refer to one fixed target, geometry and port metric.

Write theta=2pi x/L and normalize longitudinal integration by dtheta/(2pi). Let X be the real Hilbert energy space after removal of common invisible gauges, Q=B-sigma G the unconnected target form, and C_y(theta) the whitened vector gap (H(y)^{1/2} times the physical port), with purchased stiffness scalar k>=0. The compact transverse set Y is an interval or a finite union of closed intervals inside the permitted domain. A design is a finite positive measure mu on T x Y; its work is S_mu[u]=int ||C_y(theta)u||^2 dmu. The admissible cone K is invariant under longitudinal translation. Assume observations uniformly bounded and Holder continuous in operator norm in y, with exponent alpha>0, and norm-continuous in theta uniformly in y. Include the mechanically admissible relative rigid/affine modes.

Assume a feasible continuous optimal design mu_* consisting of finitely many uniform rows at distinct y_r, each with positive total budget b_r. Put K_*=sum b_r. The following hypotheses give an independently checkable certificate:
- Split X=E+F, where E is finite dimensional, Q is negative definite on E, and Q_*|F= (Q+S_*)|F is coercive. For each a in E on its unit sphere there exists a unique constrained complement minimizer u_a in a+F intersect K, and a->u_a is strongly continuous. Assume the cone admits this split for every a, e.g. by a relative constant opening; for the bilateral space this is immediate. Define Phi(a)=Q_*[u_a]>=0. Its zero set A is nonempty and compact. The sum of the mean row observation works is bounded away from zero on A.
- Let q(a,y)=average_theta ||C_y(theta)u_a||^2. This is jointly continuous. A global dual witness is a finite nonnegative measure lambda on A with Psi_lambda(y)=int_A q(a,y)d lambda(a)<=1 on Y and Psi_lambda(y_r)=1 at each of the purchased rows. Denote their set by D. Assume at least one witness lambda_0 satisfies 1-Psi_lambda0(y)>=c dist(y,{y_r})^beta with c,beta>0 and alpha>beta/2. Assume all optimal transverse row budgets, after averaging an optimal measure over theta, equal b_r. The latter is a uniqueness hypothesis on budgets, not on the longitudinal optimum. The witness itself proves global optimality; it need not be assumed separately.
- There is a translation-invariant closed trial subspace V on which Q is coercive, such that u_a translated by any phase plus every sufficiently small V ball is admissible, uniformly on A. In the bilateral case one may choose a sufficiently narrow interior clamped band. In the surface-cone case it suffices that all these variations are supported in a region where every critical gap has a uniform positive margin (membrane fields do not enter the flat normal contact inequality). All observations on V are bounded and Holder as above. Its row compliance R^V_m is strictly positive on every row-force vector at every finite harmonic, including zero. Its high-frequency principal symbol is separated by row, with fixed physical power groups s_{r,l}>1 and scaled positive Hermitian matrices Gamma_{r,+}, Gamma_{r,-}, as in RECTANGULAR_MIXED (4.1) and §4.1. Whiten with the actual row shape H_r. Use the same principal symbol for the coercive full complementary inverse Q_*|F, which is translation invariant (choose E,F invariant under translations).
- In a compact neighborhood of A on the amplitude sphere, the row traces g_{a,r}(theta)=C_{y_r}(theta)u_a have uniformly summable Fourier coefficients with a sufficiently fast tail. For definiteness assume sup_a sum_j (1+|j|)^p ||ghat_{a,r}(j)||<infty for some p>s+2, where s=min_{r,l}s_{r,l}. This sufficient regularity may be replaced by any estimate proving the uniform alias residual and quadrature expansions below. The symbols of Q_*|F have a uniform O((1+|m|)^-s) norm bound. No pressure smoothness on the actual contact set is assumed.

Let E_{r,s} be the physical projection onto exponent s on row r, zero if absent. In whitened force coordinates set
$$
 V_r=\zeta(s)H_r^{1/2}E_{r,s}(\Gamma_{r,+}+\Gamma_{r,-})E_{r,s}H_r^{1/2},
 \quad c_r(\lambda)=b_r^2\int_A\overline{g_{a,r}^*V_rg_{a,r}}\,d\lambda(a).
$$
Bars denote phase average. The infimum K_N is over at most N arbitrary stations with positive scalar purchases and shape H(y). Then
$$
 \boxed{\lim_{N\to\infty}N^s(K_N-K_*)=
 \max_{\lambda\in D}\left(\sum_r c_r(\lambda)^{1/(s+1)}\right)^{s+1}.} \tag{1}
$$
A positive coefficient gives the sharp exponent; a zero coefficient only gives o(N^-s). If all channels have the same exponent this is a first nonzero law, since the row equalities force positive observation work. Fixed positive limiting fractions alpha_r assigned to the nearest exposed row give the lower coefficient max_D sum c_r/alpha_r^s. The matching upper uses those fractions up to o(N) auxiliary sites, which need not be on the original rows. This is why a row-only dual certificate is not sufficient for unrestricted transverse design. No claim is made for arbitrary independently purchased orientations at each site or for physical minimum spacing at fixed radius.

## 2. Exact global lower inequality

Translate u_a by tau, set g_i=C_{y_i}(theta_i)u_{a,tau}, and let D_{a,tau}=S_N[u_{a,tau}]-S_*[u_{a,tau}]>=0 for a in A. The stationarity on V follows by testing both signs of sufficiently small feasible variations. Thus Q(u_{a,tau},v)=-<p_*,Cv>, where p_* on row r is b_r g_{a,r}(theta-tau)dtheta/(2pi), in whitened coordinates. The same completion as CONTACT_DISCRETENESS gives, on V,
$$
 Q_N[u_{a,tau}+v]=D_{a,tau}+2\ell(v)+(Q+S_N)[v],
 \quad \ell(v)=\sum_i k_i g_i^*Cv(X_i)-<p_*,Cv>.
$$
For complex notation take real parts in real work. Use any lambda in D. Integrating D over tau and lambda gives exactly
$$
 \int\overline D d\lambda=\Delta-\sum_i k_i(1-\Psi_\lambda(y_i)),
 \qquad \Delta=K_N-K_*.
$$
This also proves K_N>=K_* by testing every translated critical field. For near-optimal sequences with Delta->0, D tends to zero uniformly on supp lambda x T: its functions are nonnegative and uniformly equicontinuous there (strong compactness of u_a and bounded observations and total stiffness), and every relative open neighborhood of a support point has positive measure. As in CONTACT_DISCRETENESS, uniform coercivity/boundedness of Q+S_N on V and feasibility of a fixed V ball imply sup||ell||->0. Its unconstrained minimizer therefore lies in the feasible ball. Let p_i=k_i(g_i+Cv(X_i)) at this minimizer. Completing squares and using equilibrium on V yields
$$
 \Delta\ge \sum_i k_i(1-\Psi_\lambda(y_i))
 +\int_A\overline{\sum_i\|p_i-k_i g_i\|^2/k_i+
 \|p-p_*\|_{V'}^2}\,d\lambda . \tag{2}
$$
In particular lambda_0 gives sum k_i d_i^beta=O(Delta), d_i the distance to the nearest exposed row. Assign ties arbitrarily. Feasible measures of bounded budget are weakly compact, and feasibility passes to a limit for every field by continuity of the observations. Translation averaging preserves feasibility. The exposure of lambda_0 localizes every limit of a near-optimal sequence to the rows. Uniqueness of the averaged optimal budgets implies b_{N,r}=sum of assigned stiffnesses ->b_r (the assignment is continuous near the separated rows; the mass outside tends to zero).

Transport the p_i of (2) to the assigned rows, without moving the physical design. Let tilde p denote these forces and g_i^r the critical observation at the assigned row and same theta_i. By the Holder trace bound,
$$
 \|\widetilde p-p\|_{L^2(\lambda,\tau;V')}
 \le C\left(\sum_i k_i d_i^\alpha+
 \sqrt{\Delta}\,(\sum_i k_i d_i^{2\alpha})^{1/2}\right)
 =o(\sqrt{\Delta}).
$$
Here for every h>0 the sum k_i d_i^h is O(Delta^{min(h/beta,1)}) by bounded mass, bounded distance and the exposed loss. Also replacing g_i by g_i^r in the square defect costs o(sqrt(Delta)) in its weighted L2 norm because 2alpha>beta. Thus (2) implies
$$
 \Delta+o(\Delta)\ge
 \int\overline{\sum_i\|\widetilde p_i-k_i g_i^r\|^2/k_i+
 \|\widetilde p-p_*\|_{V'}^2}\,d\lambda . \tag{3}
$$
These estimates hold separately for every lambda, using concentration from lambda_0; no need for every witness to have a strict exposing loss. The global upper bound Psi_lambda<=1 is essential, however. Replacing it by conditions only on the rows would invalidate (2).

## 3. Fourier force-defect estimate and sharp count lower bound

Take Fourier coefficients in phase tau of the transported forces and the defect in (3), with the translation convention such that the reference at phase harmonic j has only longitudinal carrier m=j and force b_r ghat_{a,r}(j). Parseval gives a sum of nonnegative energies indexed by j. The reference is absent at m!=j; at those m the actual forces differ from
$$
 b_{N,r}\widehat g_{a,r}(j)\mu_r(m-j),\qquad
 \mu_r(n)=\sum_{i\ {\rm assigned}\ r}(k_i/b_{N,r})e^{-in\theta_i},
$$
by the Fourier coefficient of the spring-work defect. Use the force-defect sampling lemma of RECTANGULAR_MIXED §4.1 (its proof does not require zero carrier mean, as noted in §8). At each fixed a,j the row reference direction is fixed and b_{N,r}->b_r>0. The positive R^V_m at all finite m controls the low frequencies m!=j. Dropping faster groups yields the count lower contribution
$$
 \sum_r b_r^2\widehat g_{a,r}(j)^*V_r\widehat g_{a,r}(j)N_r^{-s}
$$
in the asymptotic liminf, with relative tolerance tending to zero; zero slow components contribute zero. More precisely use the truncated Mellin integrals before passing to the limit. If a row count stays bounded and its slow work is positive, these integrals give a fixed positive bound and contradict Delta->0. If its count grows but N_r/N->0, the scaled lower bound diverges wherever the slow work is positive. This argument does not require uniformity in a,j: apply the lemma separately to each fixed a,j, first take a finite sum in j, and then apply Fatou's lemma to nonnegative energies in a and the full sum. Near-optimal sequences can be restricted to Delta=O(N^-s) by the construction below. Equation (3) then has o(N^-s) error, and for a subsequence of count fractions alpha,
$$
 \liminf N^s\Delta\ge\max_{\lambda\in D}
 \sum_r c_r(\lambda)\alpha_r^{-s}.
$$
At zero alpha use +infty for positive numerator and zero for zero numerator. This proves the free-placement lower bound, including arbitrary transverse clustering and arbitrary positive weights.

## 4. Full-field upper bound and correction measures

Use equal grids on the exposed rows with N_r/N->alpha_r>0. For u_a near A the row quadrature error is o(N^-s) uniformly. Let ell_N=(S_N-S_*)(u_a,.) restricted to F, with H=Q_*|F. The alias expansion is
$$
 \|\ell_N\|_{H^{-1}}^2=
 N^{-s}J_\alpha(a)+o(N^{-s}),\quad
 J_\alpha(a)=\sum_r b_r^2\alpha_r^{-s}
 \overline{g_{a,r}^*V_rg_{a,r}}. \tag{4}
$$
Indeed the row residual at m is the sum of ghat(j) with j congruent to m modulo N_r, excluding j=m, times b_r (unit phase factors if shifted). For fixed finitely many j, the distinct residues within a row and the scaled principal limit give (4) by summing positive and negative nonzero aliases, including any cross-row coincidences via the separated scaled limit. A discarded Fourier tail with |j|<=N_r/2 is bounded in the alias norm by C N^-s sum ||ghat(j)||², using distinct residues; for |j|>N_r/2 the sum of absolute coefficients is O(N^-p), and summability of the operator norms bounds the alias norm by O(N^-p). The triangle inequality and the uniform tail bound justify the limit. For the diagonal quadrature, the Fourier coefficients of ||g||² are a convolution with the same uniform weighted l1 bound, giving O(N^-p). This proves uniformity without extending a contact pressure singularity through the row.

A correction of order N^-s in the purchased measure is allowed to place positive stiffness anywhere in Y and remove stiffness only from the original positive rows. Specifically let h be a real finite signed transverse measure with h^- supported on the exposed rows. Seek
$$
 \int_Y q(a,y)dh(y)\ge J_\alpha(a)\quad(a\in A)
$$
and minimize h(Y). This is a linear semi-infinite tangent problem. Its dual is exactly
$$
 \sup_{\lambda\in D}\int_A J_\alpha(a)d\lambda
 =\max_{\lambda\in D}\sum_r c_r(\lambda)\alpha_r^{-s}. \tag{5}
$$
Here is a justification of no gap. The continuous linear map h->(h(Y),int q dh) takes the cone of such signed measures into R x C(A). The infimum is finite below by any witness, and strict feasibility holds by a sufficiently large multiple of the original row measure, since its work is bounded below on A. Separate the convex attainable set with the added open cone of strict improvements in cost and constraints from the point at the infimum (equivalently use the supporting hyperplane separation proof of Slater duality in R x C(A)). The multiplier of cost is strictly positive: a nonzero positive functional on C(A) alone would contradict strict feasibility. Normalize it to one; the positive functional is a finite Radon measure by the Riesz representation theorem. Minimization over signed row atoms forces equality at those rows; over positive atoms anywhere forces Psi<=1. This yields (5), with the reverse inequality directly from the constraints. The dual set is weak-star compact: it is closed and its mass is bounded by the row equalities and min_A sum q(a,y_r)>0. Thus its maximum exists.

Choose an arbitrarily near-minimal h and add a small multiple of the original row measure to make all constraints strict, with a uniform margin. Approximate its positive off-row part by a finite atomic measure; joint continuity of q on compact A x Y gives uniform work approximation, and preserves strictness. Negative weights only change existing row budgets by O(N^-s), so those budgets stay positive. Represent each new positive atom by a uniform longitudinal grid with a count tending to infinity but o(N); use at most finitely many such rows, subtract their counts from the principal grids. Their total budget is O(N^-s), and quadrature in operator norm tends to zero by the uniform norm continuity of observations on X; hence they approximate their correction work to o(N^-s). No alias expansion for these auxiliary rows is required. Existing row corrections have the same property. The additional residual norm is O(N^-s), so it changes (4) only by o(N^-s).

For a general feasible field u_a+v, v in F, the variational inequality gives Q_*(u_a,v)>=0. With H_N=Q_N|F and delta S=S_N-S_*,
$$
 Q_N[u_a+v]\ge\Phi(a)+\delta S[u_a]-
 \|\delta S(u_a,\cdot)\|_{H_N^{-1}}^2.
$$
The grid operators converge in norm on X by uniform norm continuity, so H_N is coercive and its inverse differs from H^-1 by o(1) in the corresponding operator norms. Strict tangent feasibility on A extends to a compact neighborhood by continuity of q and J, and (4) proves nonnegative energy there for large N. Away from this neighborhood Phi has a positive minimum and norm convergence suffices. For a=0 use complementary coercivity directly. Homogeneity gives stability for the full cone. This proves the upper coefficient (5), with cost h(Y)N^-s, for every positive alpha. Minimize over alpha; the compact-dual minimax and boundary approximation of RECTANGULAR_MIXED §5.1 apply unchanged to c_r(lambda), which are nonnegative continuous linear functions of lambda. This proves (1).

## 5. Mechanical interpretation and verification obligations

For straight homogeneous parallel facets with fully interior fixed circular footprints, the observation is bounded on H1 membrane and H2 normal fields. Translation of the disk average in y has a Lipschitz operator bound: apply the fundamental theorem of calculus to the translated H1 field (or the H1 slopes of w) in L2 and Cauchy–Schwarz against the normalized disk indicator. Thus alpha=1, and a linear or any beta<2 exposed loss is sufficient. A quadratic exposing loss beta=2 is not covered: the transportation error may be of leading order and a new transverse relaxation term is possible.

The trial bands must contain the complete footprints, with a positive margin from contact and physical edges, and Q must be coercive on the band subspace. Small-enough interior footprints and sufficiently narrow clamped bands give this by transverse Poincare for bending and membrane coercivity. This is an explicit geometric/coercivity requirement, not true for every disk radius. For fixed distinct transverse centers, the principal row symbols and their separation follow from RECTANGULAR_MIXED §6, with identical high-frequency boundary correction estimates for the clamped bands. Strict positivity of the finite row compliance requires independence of the observation functionals on V. For the uniform disk on parallel sheets, the transverse partial Fourier disk weights at each q are translates of an analytic profile in the interior of their support and vanish outside that support; the profile is nonzero arbitrarily close to each endpoint (sin(q sqrt(a²-y²))/q, with the limiting sqrt profile at q=0). Distinct translates of equal radius have distinct leftmost endpoints; successive testing on the uncovered small intervals proves independence. Test first the independent membrane components to remove tangent forces, then the normal field to remove normal forces. This establishes strict positivity in this particular full-vector model, provided the support intervals are accessible in V and the relevant sheet force maps have no port redundancy. General rank-deficient observations still require a restricted version.

For bilateral translation-invariant models a critical field has only the finite carrier harmonics, and the complementary minimizers have the same property when the affine part is treated. For the flat surface cone, uniform row trace analyticity in a neighborhood of the critical set follows if every corresponding contact pressure is a fixed transverse distance from all footprint supports and its mass is uniformly bounded. A relative constant opening supplies Slater for the complement and bounds the mass through stationarity, as in CONTACT_AFFINE; verify this also when vector gap components are present. At high q the response from such a separated pressure to a disk trace is exponentially small by the interior Fourier Green bounds. Solving the uniform row equilibrium uses I+R_m diag(b), whose inverse is bounded for large m as R_m->0. The finitely many low harmonics do not affect the weighted l1 estimate. Hence the analytic trace assumption is natural in this separated contact regime; if the active set meets a footprint it can fail and the V-ball argument also fails.

The actual exposed global dual and unique transverse budgets must still be established for a specified vector section. Scalar two-plate symmetry from CONTACT_DISCRETENESS does not establish these facts for general vector ports. Equation (1) solves the arbitrary-location problem under a verifiable global exposure/regularity certificate; it does not calculate the optimal transverse locations of an arbitrary assembly without that certificate. It also does not give the next exponent when all critical slow-channel works vanish. A physical non-overlap/spacing constraint, independently variable port shapes, contact at connector footprints or a changing prestress require different admissible classes.


## 6. Faster active exponent under quantitative growth of the critical set

The universal-scale theorem (1) can be strengthened in an important class. Let s_a be the smallest physical group exponent actually present in a row force \(b_r H_r^{1/2}\widehat g_{a,r}(j)\) of any critical amplitude \(a\in A\) and any phase harmonic j. All slower groups therefore vanish identically in the physical row force on A. Suppose, in addition to the hypotheses of §§1–5:
1. \(\Phi(a)\ge c\,\operatorname{dist}(a,A)^2\) near A in the amplitude sphere.
2. The row trace map on that neighborhood is Lipschitz in the weighted Fourier l1 norm with some exponent p>s_a+2, and is bounded there in the same norm. The other observation bounds and compactness hypotheses remain unchanged.

Then (1) holds with s replaced by s_a, and with V_r and c_r formed at exponent s_a. If the resulting coefficient is zero, it still only asserts o(N^-s_a); not every global dual need charge every active polarization. In particular, with a single exposed row and a unique normalized critical orbit whose observation work is nonzero, all global duals charge that orbit and the coefficient is strictly positive.

For the lower bound nothing changes except using the force-defect lemma at the exponent of each fixed active row direction; the transport error is o(Delta) for any excess scale because alpha>beta/2. Parseval and Fatou give the coefficient with the exact active power. For the upper bound the alias formula on A is now of order N^-s_a, by the exact absence of slower physical force components and the scaled principal limit, even if the full inverse has slow exponent s_0<s_a. Its uniform remainder follows by the same finite-j/tail proof applied to the active trace subspaces: the alias quadratic form for a force with only groups of exponents >=s_a is bounded by C(1+|m|)^-s_a at high frequencies. For a nearby a choose a nearest a_0 in A and write d=||a-a_0||. The residual map is linear in row trace, so its full complementary dual norm differs from that at a_0 by at most C N^-s_0/2 d, by the alias estimate using the Lipschitz weighted Fourier norm. Thus
$$
 \|\ell_N(a)\|_{H^{-1}}^2
 \le N^{-s_a}J_\alpha(a_0)+o(N^{-s_a})
 +C N^{-(s_a+s_0)/2}d+C N^{-s_0}d^2.
$$
The operator-norm convergence of H_N to H multiplies this bound by 1+o(1), which does not affect the following estimate. The diagonal quadrature error is uniformly o(N^-s_a) by p>s_a+2. The correction measure has work \(N^{-s_a}\int q(a,y)dh(y)\), with q continuous uniformly near A. Strict tangent feasibility at a_0 gives a positive margin times N^-s_a, and continuity preserves half that margin near A (including all auxiliary off-row atoms). Finally, the mixed term \(C N^{-(s_a+s_0)/2}d\) is bounded above by \((c/4)d^2+C' N^{-(s_a+s_0)}\) by Young's inequality. The last term is o(N^-s_a), and the quadratic error \(C N^{-s_0}d^2\) is absorbed by the assumed growth of Phi. Thus the full-field upper inequality remains nonnegative near A. The remainder of the proof is unchanged. This avoids wrongly assuming that slow-channel absence on A extends to a whole neighborhood.

For a bilateral model with finitely many carriers, the complementary minimizer is linear in a, its row traces have finite harmonic support, and Phi is a PSD quadratic form; the two growth/Lipschitz assumptions therefore hold whenever the complement is coercive. For unilateral contact the growth and Lipschitz Fourier estimates must be proved for the actual cone minimizers; continuity and pressure confinement alone are not sufficient for the stronger exponent. In the fixed interior disk model the result may give s_a=6 even with a coupled quartic tangent channel, if the global dual and critical-force hypotheses are verified. It is not an assertion that any arbitrary physical vector-contact section has that polarization.


## 7. Quadratic transverse exposure: high-frequency transport rather than total-norm transport

The condition alpha>beta/2 in §§1–3 was sufficient but not necessary. In particular an isolated *interior* optimum of a smooth exposure function will normally have a quadratic loss, not a linear one. We now prove the same sharp coefficient for beta=2 under a different regularity condition. We do not assume that the transverse displacement of the connectors is smaller than the leading square-root excess.

Retain all hypotheses of §§1–5 except the condition alpha>beta/2 and replace the exposure estimate by
$$
 1-\Psi_{\lambda_0}(y)\ge c\,\operatorname{dist}(y,\{y_r\})^2 .
$$
Assume that the observation maps y->C_y(0) are continuously differentiable in operator norm on the transverse intervals, on X and hence on V, including one-sided derivatives at permitted endpoints. It suffices that they extend with that regularity to a neighborhood of each y_r and are uniformly Lipschitz elsewhere. Assume for the following proof that the row principal symbols in V have the sign-paired block-diagonal property of HIGHER_ORDER_DESIGN §1. This holds for the fixed circular disk symbol of RECTANGULAR_MIXED. The upper hypotheses and proof are unchanged. Then formula (1) holds at the universal scale s. With the extra growth and trace Lipschitz hypotheses of §6, it also holds at the faster active scale s_a. No new term is needed in the leading coefficient under these differentiability and sign-sum hypotheses.

**Why total-norm transport is insufficient.** Let d_i=dist(y_i,{y_r}) and Delta=K_N-K_*. Equation (2) of this file gives
$$
 \sum_i k_i d_i^2=O(\Delta)
$$
from lambda_0. For another global witness lambda, the same inequality (2) controls the integrated spring-work defect E and dual load defect F by Delta. Moving the loads to the nearest row now changes their total dual norm by O(sqrt(Delta)), not necessarily o(sqrt(Delta)). Simply reusing (3) would be unjustified. We use only the high longitudinal frequency part of that transport error, because the Hardy lower bound can be obtained with arbitrarily small weights at finitely many low frequencies.

Let \(\Pi_{>M}\) be the orthogonal longitudinal Fourier projection onto |m|>M in the dual norm of V induced by Q|V. The form and V are translation invariant, so Fourier modes are orthogonal. In this proof a load is represented as a functional on V, not as a distribution in an unrelated L2 norm. The derivative of the adjoint of a port evaluation, \(\partial_y C_y(0)^*\), is a continuous family of operators from a finite-dimensional port space into V'. Its images of the unit ball form a compact set as y varies over a compact interval. Therefore the strong convergence \(\Pi_{>M}\to0\) is uniform on this set. At any theta the same estimate holds since translations are isometric and commute with the projection. In particular there are numbers \(\epsilon_M\to0\) such that
$$
 \|\Pi_{>M} C_{y_r}(\theta)^*\|\le\epsilon_M,\qquad
 \|\Pi_{>M}(C_y(\theta)^*-C_{y_r}(\theta)^*)\|\le \epsilon_M |y-y_r|
$$
for y in the same local interval near the row. For y outside that neighborhood use compactness of the evaluation family and a fixed positive lower bound on d_i, giving the same estimate with a possibly enlarged epsilon_M->0. If Y is a union of disjoint intervals, this argument also handles nearest-row assignments across components. The full-norm versions of these estimates have a fixed constant instead of epsilon_M.

For the forces of (2), put \(g_i^r=C_{y_r}(\theta_i)u_{a,\tau}\) with r the assigned row. Define the **ideal row load**
$$
 L^0=\sum_i C_{y_r}(\theta_i)^* k_i g_i^r,\quad
 L=\sum_i C_{y_i}(\theta_i)^*p_i,\quad
 L_*=\sum_r\int C_{y_r}(\theta)^* b_rg_{a,r}(\theta-\tau)
 \frac{d\theta}{2\pi}.
$$
Here L, L^0 and L_* depend on a,tau,N. The integrated squared norm of L-L_* is F. Subtract L^0-L by first moving the actual force p_i, then replacing it by k_i g_i^r. Cauchy–Schwarz and the above derivative bounds give
$$
 \begin{aligned}
 \|\Pi_{>M}(L^0-L)\|
 &\le \epsilon_M\left[
  (\sum_i k_i d_i^2)^{1/2}(\sum_i\|p_i\|^2/k_i)^{1/2}
  +(\sum_i k_i)^{1/2}
    (\sum_i\|p_i-k_i g_i^r\|^2/k_i)^{1/2}\right].
 \end{aligned}
$$
The norms of u_a on A and total budget are bounded. The integral of sum ||p_i||²/k_i is bounded because p_i=k_i g_i+defect and (2) controls the defect. The last squared defect integral is O(Delta), by the uniform Lipschitz bound on g and sum k_i d_i²=O(Delta). These constants may depend on lambda; uniformity over the entire dual set is not needed. Thus
$$
 \int_A\overline{\|\Pi_{>M}(L^0-L)\|^2}\,d\lambda
 \le C_\lambda\epsilon_M^2\Delta,\qquad
 \int_A\overline{\|L^0-L_*\|^2}\,d\lambda\le C_\lambda\Delta .
$$
For every eta>0 take the high cutoff M sufficiently large. The quadratic norm inequality then yields
$$
 \int_A\overline{\|\Pi_{>M}(L^0-L_*)\|^2}\,d\lambda
 \le (1+\eta)\Delta . \tag{6}
$$
Constants and tolerances can be chosen by first using a smaller tolerance in the inequality for the norm of a sum and then choosing M. This is where compactness of the derivative, rather than just a Lipschitz bound, is used.

**Lower coefficient.** Take phase Fourier coefficients of the ideal row load at each fixed finite set |j|<=J. In spatial harmonic m!=j its port force is exactly \(v_{r,j}(m)=b_{N,r}\widehat g_{a,r}(j)\mu_r(m-j)\), with the stiffness probability measures of §3; at m=j subtract the continuous reference. The row budgets converge as in §2, which used exposure and uniqueness, not alpha>beta/2. In (6) keep only |m-j|>M+J. All these modes are high, the reference is absent, and the scaled Loewner comparison of R^V_m with the signed shifted principal symbol has arbitrarily small relative error by increasing M. Pair m-j=k and -k using the reality of the purchased measures, so the block-diagonal sign sum yields a sum of nonnegative scalar powers for every a,j. Use the truncated Mellin weight for each power as in HIGHER_ORDER_DESIGN §2.1. For the finitely many missing nonzero |m-j|<=M+J the full-norm bound above and the strict positivity of the finite-frequency R^V_m give
$$
 \int_A\sum_{|j|\le J}\sum_{0<|m-j|\le M+J}
 \|v_j(m)\|^2\,d\lambda\le C_{\lambda,M,J}\Delta .
$$
Here m=j is excluded, which matters because the reference load is present there. Choose T small so the truncated weights on this finite set cost at most eta Delta. Applying the Hardy integral yields
$$
 (1+O(\eta))\Delta\ \ge
 \sum_{|j|\le J}\int_A\sum_{r,l}
 2b_{N,r}^2 (E_{rl}H_r^{1/2}\widehat g_{a,r}(j))^*
 G_{rl}(E_{rl}H_r^{1/2}\widehat g_{a,r}(j))
 \frac1{\Gamma(s_{rl})}
 \int_0^T\frac{u^{s_{rl}-1}}{e^{N_r u}-1}\,du\,d\lambda .
$$
A row with positive limiting budget has a nonzero number of stations; all such budgets are positive by the retained assumptions. This bound holds along near-optimal sequences; the integral is nonnegative and exact up to the fixed tolerance. At the universal slow scale discard faster groups; for the active scale all slower force groups are exactly absent on A. Pass to a subsequence of fractions, take the liminf after multiplying by N^s (or N^s_a), use the integral asymptotic or its bounded-count positive value, then J->infty and eta->0. Parseval gives exactly max over lambda of sum c_r(lambda)/alpha_r^s, as in §3. The auxiliary-location upper construction of §4 and the faster-growth argument of §6 are unaffected. This proves the extension.

**Mechanical verification of differentiability.** For a fully interior translating uniform disk, observation of a membrane component u in H1, a slope of w in H2, or the normal value itself, is integration against a fixed normalized disk indicator. Its derivative with respect to transverse translation is the same disk average of the weak transverse derivative of the component. Operator-norm differentiability follows from the fundamental theorem for H1 translations into L2, with derivative continuity in operator norm because the translated disk indicator is continuous in L2. Explicitly the difference of two derivative functionals is bounded by the L2 norm of the difference of their shifted indicators times the L2 norm of the component derivative. Integrating these continuous derivative functionals proves differentiability without requiring H2 membrane fields or H3 bending fields. Smooth port shapes and frame maps preserve it. The footprint and its translations must be entirely within the facet, or a suitable extension with the actual observation definition must be justified. Thus beta=2 is now covered for fully interior fixed disks and smooth shapes when the other exposure, cone, coercivity and trace assumptions hold. No result for higher-order flat exposure beta>2, edge-truncated disks, or contact constraints preventing the V-ball is implied.

## Concrete vector application

MECHANICAL_REALIZATION §§2–6 verifies the global exposure, uniqueness of averaged row budgets, full-space complement, band positivity and active-force conditions for the shifted reference pair with fixed interior circular footprints, three translation channels, bilateral translational prestress and a sufficiently small positive target increment. It proves free transverse and longitudinal sharp powers 6 (zero offset) and 4 (opposite nonzero face offsets), plus a uniform lever-arm crossover at fixed d. The actual certificate uses a linear transverse loss at the allowed endpoints, not the quadratic-loss interior theorem. Contact at footprints and general free-location higher-order degeneracy remain separate.
