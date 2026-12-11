# From affine observability to the pressure of a global contact minimizer

## 1. Energy space for an assembly

On each bounded plate facet use $H^1$ for membrane displacement and $H^2$ for normal displacement. Enforce fold and end compatibility by closed linear trace conditions. Let $B,G$ be the nonnegative elastic and prescribed geometric forms. Separate the finite-dimensional zero-work space $Z=\ker B\cap\ker G$. Assume coercivity of $B$ off its rigid kernel (facet Korn and plate inequalities with the stated supports); any elastic mechanism carrying geometric work must be retained in the load pencil. Quotient only common gauges invisible also to the connectors and the gap. Opening at a point is a bounded port. Tangential displacement and surface rotation can instead be averaged over positive-area footprints. For port map $S$ on the retained affine coordinates, exact bilateral elimination replaces $K$ by $K^{1/2}(I-P_{K^{1/2}S})K^{1/2}$. In a closed contact cone one must additionally retain the affine feasibility inequalities. [Projection and contact correction](CONTACT_AFFINE.md)

## 2. Minimum number of rows, including redundant affine observations

Let $E$ be the entire first positive free eigenspace of dimension $p$, assumed isolated with a coercive stable complement and with no lower unstable mechanism. For an allowed collection $Y$ of rows let $A_Y$ and $S_Y$ be the stacked observations on $E$ and $Z$, including the square roots of their positive spring weights. Continuous-row observations have finite-dimensional image on these spaces even when their output space consists of functions. Put
$$
 g(Y)=\operatorname{rank}[S_Y\ A_Y]-\operatorname{rank}S_Y,\qquad
 n_*=\min\{k:\max_{|Y|=k}g(Y)=p\}.
$$
Use infinity when the set is empty. Indeed $g$ is the rank after projection off the observed affines; exactly $p-g$ non-affine modal amplitudes admit an undetected affine representative. Spectral compactness turns exclusion of every such amplitude into strict first-load uplift. This is an exact rank criterion, not an elementary number independent of the allowed row family.

There is an algebraic generic test for analytic row parametrizations on a connected open design domain. For a proposed count $k$ compute the maximum ranks $s_k,t_k$ of the two stacked matrices $S$ and $[S\ A]$ using their Gram minors. Both maxima occur simultaneously outside the zero sets of nontrivial real analytic minors. Thus $t_k-s_k=p$ certifies generic uplift at this count. Special configurations where the affine rank drops require their own test: on each locus $\operatorname{rank}S=s$ check for a nonzero $(s+p)$-minor of the augmented observations. This stratification also gives a finite exact enumeration for a finite row catalogue. Tests for continuous row outputs can use Gram matrices in the row trace inner product. Genericity requires the resulting Gram entries to be analytic. Dimension counting alone misses both nodal rows and affine cancellation. For the actual two free sheets the minimum is two nondegenerate transverse rows; for the symmetric fundamental each needs at least three distinct longitudinal phases after affine elimination. [Two-sheet proof](MULTIROW.md)

## 3. Matrix sampling lower bound

At row $r$ let $P_{ri}$ be matrices mapping an arbitrary joint carrier demand to its force at site $i$, and $F_r(n)=\sum_i e^{-in\theta_{ri}}P_{ri}$. For every positive semidefinite channel metric $\Gamma_r$, phase carrier $j$, exponent $s>1$, and at most $N_r$ stations per row,
$$
 \sum_r\sum_{\ell\ne0}
 {F_r(j+\ell)^*\Gamma_r F_r(j+\ell)\over|\ell|^s}
 \succeq 2\zeta(s)\sum_r N_r^{-s}F_r(j)^*\Gamma_r F_r(j).
$$
Test on any joint vector $v$, demodulate by $j$, and apply the scalar Hardy inequality to each coordinate of $\Gamma_r^{1/2}P_{ri}v$. Sum the squared inequalities for both frequency signs and integrate the geometric kernel with Mellin weight. This proves Loewner order simultaneously for all demands. Equality is attained by independent equally spaced grids with demodulated matrix weights constant on each row. Thus the factor cannot be increased even for matrix-valued demands.

A structural corollary permits several vector rows with arbitrary interaction at low frequency. In the square invertible carrier setting of [the row theorem](MULTIROW.md), let each row have fixed positive port shape $H_r$, each station cost $k$ and station stiffness $kH_r$. Suppose the complementary high-frequency limit is block diagonal with blocks $\gamma_r H_r^{-1}$, $\gamma_r>0$, and the restricted low-frequency positivity and affine balance assumptions there hold. Whiten each row's displacements by $H_r^{1/2}$ and forces by $H_r^{-1/2}$. In the whitened problem its inverse spring work is Euclidean and its tail is $\gamma_r I$. The lower-bound correction in the row proof is a scalar multiple of the identity *per row*, and the corrected row budgets $b'_r$ in that proof apply unchanged. The common-grid upper construction within each row handles all channel coordinates. With $b_r^*$ denoting the scalar purchased budget on each continuous row, the sharp coefficient is
$$
 \left[\sum_r(2\zeta(s)\gamma_r(b_r^*)^2)^{1/(s+1)}\right]^{s+1}.
$$
It allows clustered or staggered longitudinal stations. A single row with general nonaligned matrices has the separate polarization formula in [Three extensions](THREE_EXTENSIONS.md). Neither calculation replaces a mixed-order symbol by a scalar cubic tail.

## 4. Global location

For the bilateral two-sheet benchmark at fixed small positive load increment and fixed positive transverse clearance, the admissible class includes every individual screw position in the permitted strip. Its sharp global coefficient is $16L^4\Lambda^2 H_I/D_r$ at order $N^{-3}$. The decisive step is the full-field estimate on transporting reactions from arbitrary sites to the two extreme **permitted** rows. A quadrature inequality on those rows alone would not prove global optimality. The matching grids establish attainability of the coefficient; they are not a hypothesis on competing designs. [Free-placement proof](FREE_PLACEMENT.md)

## 5. Exact symmetry, second-order mass and width under an odd-sector gap

Consider the **fixed two uniform symmetric connector rows** and the full surface gap constraint of [Contact affine](CONTACT_AFFINE.md). Retain its strict onset geometry inequality. Write $\Sigma_\epsilon=\phi_h+\phi_l$, $\Delta_\epsilon=\phi_h-\phi_l$ and $b_0=2\Delta_0^2+\Delta_\epsilon^2$. Impose the additional verifiable inequality
$$
 \Sigma_\epsilon^2>b_0,\qquad\text{equivalently}\qquad 2\phi_h\phi_l>\Delta_0^2. \tag{1}
$$
Here all transverse shape values are in the normalization of [Contact](CONTACT.md). For the representative width 150 mm and length 1000 mm, the positive cosh representation gives $\phi_{\max}/\phi_{\min}\le\cosh(\sqrt2\,q b/2)<2$, since $\sqrt2\,q b/2<1$. Thus $\Delta_0<\phi_{\min}$ and (1) holds. For the symmetric internal rows with $\epsilon=o/4$, the original strict inequality also holds: $\Sigma_0/2>\Delta_0$ follows from $\phi_{\max}/\phi_{\min}<2$. No measured modal amplitudes are needed.

**Symmetry of every first minimizer.** Let $R$ exchange the sheets with reversed normal displacement sign, reflect the transverse coordinate about the lap midpoint, and translate longitudinally by half a period. Its action on the gap is composition with that reflection and translation; it preserves the cone and all energy forms. Remove common gauges. On the odd sector of this involution the first free harmonic is the opposite-sheet amplitude with row energy per geometric work $\Sigma_\epsilon^2$. The odd relative affine tilt is orthogonal to this harmonic in row work by Fourier orthogonality. Its row energy is positive for distinct rows. The odd-sector bilateral first load is at least $\sigma_0+\Lambda\Sigma_\epsilon^2-O(\Lambda^2)$. Indeed for a fundamental amplitude $e$, affine tilt $z$ and stable field $f$, the stable free excess controls $\|f\|^2$. Minimize the row term over $z$ by projecting its traces off the constant-in-$x$ affine tilt. The projection leaves the harmonic unchanged. The remaining cross term is bounded below by $-C\Lambda\|e\|\|f\|$, absorbed at cost $O(\Lambda^2)\|e\|^2$. The geometric work of $f$ is controlled by its norm. This gives the stated lower bound, with pure affine nullity excluded by the positive row stiffness.

The feasible even base trial gives the upper load $\sigma_0+\Lambda b_0$. By (1) the odd target form at the global minimum is strictly positive on nonzero odd fields for sufficiently small $\Lambda$. The even part $(u+Ru)/2$ is feasible by convexity. At the minimum the total target form is zero, its even contribution nonnegative and the sectors energy-orthogonal. The odd part must vanish. This proves exact finite-load interchange symmetry without presuming differentiability of an eigenbranch. In particular the two global edge masses coincide by the affine force balances, even if uniqueness of the field is unavailable.

**Outer expansion.** Translate and scale each minimizer so its first harmonic projection is exactly the base critical mode. The even sector and phase choice leave no other free critical coordinates. The only relative even affine gap is a constant. Write the field as $u_0+f+c r$, where $f$ lies in the even stable complement, $C_\Omega r=1$ and $G[u_0]=G_0=L$. For a fixed small $f$, the optimal constant is the smallest feasible one, $c=-\min(g_0+C_\Omega f)$: the derivative of the spring work in a constant opening is strictly positive near the base field. The two base zeros are exchanged by the symmetry, so $C_\Omega f$ has the same value at both. Consequently
$$
 c=-C_\Omega f(P_-)+o(\|f\|).
$$
The remainder is uniform: possible minimizers of the perturbed gap approach the base zero set by compactness, and normalized perturbations have a common Hölder modulus by the plate embedding. The upper estimate follows by testing the base zeros and the lower estimate uses $g_0\ge0$. Set $Lf=f-rC_\Omega f(P_-)$ in the following formulas (this operator is distinct from the member length).

Let $H=(B-\sigma_0G)|_F$, $\ell(f)=T(u_0,Lf)$, $v=-H^{-1}\ell$, with $T$ the sum of row gap inner products. Since $G(u_0,f)=0$ and affines carry no geometric work, expansion of the quotient gives
$$
 d=b_0\Lambda+G_0^{-1}\{H[f]+2\Lambda\ell(f)\}+o(\Lambda^2)
$$
uniformly for $\|f\|=O(\Lambda)$. This norm bound for global minimizers follows from the corrected reduced trial estimate in [Three extensions](THREE_EXTENSIONS.md); phase and scale normalization preserve the bound on the stable component. Conversely $f=\Lambda v$ with the exact minimizing constant is an admissible competitor. Completing the positive square yields, for every global minimizer,
$$
 f=\Lambda v+o(\Lambda),\quad
 d=b_0\Lambda-J\Lambda^2+o(\Lambda^2),\qquad J=\ell(H^{-1}\ell)/G_0 .
$$
The norm remainder in the first equation follows by comparing the upper and lower energy bounds and coercivity. Thus this expansion does not require choosing a differentiable family from the minimizing set.

**Forces.** Put $I'_r=\int_0^L C_\Omega(Lv)(x,y_r)\,dx$ and $S'=(I'_1+I'_2)/2$. The two integrals coincide by the symmetry. In this fixed projection normalization the exact affine balances give, for each edge,
$$
 M_\pm=L\Delta_0\Lambda+S'\Lambda^2+o(\Lambda^2)
 =m_1d+m_2d^2+o(d^2),\quad
 m_1=L\Delta_0/b_0,\quad m_2=S'/b_0^2+L\Delta_0 J/b_0^3 .
$$
$H^{-1}$ is the unloaded-at-onset **complementary** strip resolvent at $\sigma_0$, with critical harmonics projected off their poles. Its Fourier representation is given in [Contact](CONTACT.md). The expansion identifies the previously undetermined mass coefficient of the global minima in this geometric class.

**Free boundary and regular curvature.** The confinement, connected pressure support and weak arcsine law in [Contact affine](CONTACT_AFFINE.md) apply. For the width prefactor remove the entire harmonics $0,\pm1$ from the self kernel as there. At the base contact location the regular curvature is $a_0+\Lambda a_\Lambda+o(\Lambda)$: the low-mode trace has this expansion directly from $u_0+\Lambda Lv+o(\Lambda)$ (longitudinal differentiation of finitely many harmonics is bounded on the trace). The other high-mode terms in the regular part come from transverse-separated rows and the opposite patch. Their source measures divided by $\Lambda$ converge weakly to the base row openings and the opposite point force of mass $L\Delta_0$. The longitudinally twice differentiated transfer kernels converge uniformly with summable exponential tails, so they give the corresponding limit by integration. This specifies $a_\Lambda$ by the projected Green kernels. The patch midpoint moves by $O(\Lambda)$ from its phase-aligned base zero: its slope vanishes, the base slope has a simple zero there, and the physical first-derivative correction is $O(\Lambda)$ by summing the high-mode first-derivative estimate and using the low-mode expansion. Evaluating the base cosine curvature there changes it by $O(\Lambda^2)$; the normalized regular correction converges uniformly locally. Thus $a_1=a_\Lambda/b_0$ is valid at the actual midpoint. With the matching finite part $\beta$ and $\kappa$ of the same projected kernel the full load-width law is
$$
 W=4L\exp[-a_0/(\kappa m_1d)-\beta/\kappa-a_1/(\kappa m_1)
                 +a_0m_2/(\kappa m_1^2)]\,[1+o(1)].
$$
The equivalent convergent strip series in [Contact patch](CONTACT_PATCH.md) eliminates the regular curvature explicitly; reflection in the longitudinal coordinate fixes the first correction after phase normalization since its complementary forcing is even. This identifies the mass, cumulative pressure and width close to onset for these global minima at **prescribed** uniform rows. It does not assert pointwise finite-load pressure, a general contact solution for arbitrary holes or prestress, or optimality over discrete unilateral designs. Those problems require additional mechanical hypotheses.
