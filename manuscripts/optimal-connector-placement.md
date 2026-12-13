# Optimal Connector Placement for Buckling of Overlapping Plates with Unilateral Contact: The Sharp Cost of Discreteness

## Abstract

For overlapping periodic Kirchhoff–Love plates under prescribed compression and unilateral contact, we ask how much stiffness is lost by limiting the number of connectors. In both reference geometries near onset, two equal screws half a period apart on the midline outperform every two-screw design on the extreme permitted rows. For three to five sites we determine the initial slopes under vanishing first moments on each row and prove a quantitative deficit without this restriction. At any fixed target between free buckling and the rigid ceiling, the optimal continuous distribution is unique. It consists of uniform longitudinal rows and a bounded area density. For rows alone, the excess cost of $N$ sites is asymptotic to $\zeta(3)L^2(\sum_i\sqrt{b_i})^4/(16\pi^3 D_rN^3)$ in terms of the total row stiffnesses $b_i$ and relative rigidity $D_r$. If the optimum has any nonzero area density $\rho$, the excess is instead asymptotic to $\mathcal Q_2(\int\rho^{2/3})^3/(D_rN^2)$, even with additional rows. For identical strengths and regular contact, a constrained complementary energy determines the additional cost of rounding mass fractions on separated components when all exposure maxima belong to the support. For freely chosen strengths the limiting site density is proportional to $\rho^{2/3}$. We characterize formation of a positive band by two maxima of the critical exposure in a region of positive residual. Under the external Gaussian minorant G of §8.56, the sharp evaluation gives the planar factor $3L(2,\chi_{-3})/(64\pi^2)$. Under the same input, in a positive band asymptotically optimal sites have locally triangular neighborhoods up to rotation for a fraction tending to one. The proof retains full plate fields and permits contact at the springs, arbitrary locations and unequal stiffnesses. At fixed positive clearance, approaching the rigid ceiling forces actual endpoint atoms and excludes other support within each fixed multiple of the layer width. Vanishing clearance gives a separate limit. Under strict near-onset conditions the extra stiffness needed when checking contact only at $m$ optimally chosen points is asymptotic to $C_Z\log(m)/m^3$. Its coefficient comes from the two ends of each pressure interval. In a joint onset limit the ratio of patch width to sampling pitch determines the change in count law. We derive a finite-ratio coefficient and an explicit optimal staggering range. At fixed target under a strict spectral screen, coverage of the translated reaction support characterizes convergence of sampled prices.

**Keywords** — elastic buckling, unilateral contact, connector placement, inverse design, Kirchhoff–Love plate, discrete stiffness.

## 1. Introduction

An increase in connector stiffness can compensate for some of the relative motion between overlapping sheets. A finite set of connectors, however, samples that motion only at individual sites. For a prescribed buckling stress this distinction leads to a design question with a measurable answer: how much stiffness is lost to discretization even after all connector positions and stiffnesses have been optimized?

Analytical models of built-up members already resolve discrete fastener locations and their influence on flexural buckling [1]. Generalized beam theory also accommodates fasteners of adjustable stiffness and resolves competing cross-sectional deformation modes [2]. In a separate line of work, complementarity eigenvalue formulations describe plate buckling against unilateral obstacles [3]. Here the unknown is a stiffness distribution, and stability must hold against every displacement satisfying nonpenetration throughout the overlap. The continuous and discrete design problems therefore share both a target stress and a contact constraint. This makes their difference an intrinsic cost of restricting the connector count within the specified model.

The argument has three parts. First, a translated family of critical gaps identifies where continuous stiffness can be most effective. Second, independent plate perturbations in contact-free bands give a lower bound for every discrete competitor. Third, a stiffness correction on equally spaced grids recovers feasibility against the full cone of displacements. The equality of the two bounds determines the coefficient. No assumed finite collection of plate modes enters the structural stability constraint.

A different design question arises if the allowed rows approach the physical edges. How many sites are necessary even if individual stiffness is unlimited? Sections 8.12–8.15 identify a logarithmic count threshold, the budget penalty below the critical log ratio and the compatible moment controlling its high-target limit. These are leading extreme-row laws. The unrestricted transverse design in this same clearance limit can use interior sites and has a different cost.

Sections 8.16–8.20 return to fixed positive clearance and raise the target toward the rigid ceiling. The governing quantity is the loss in rigid stress per unit increase in clearance. It determines both the leading continuous budget and the length scale that a discrete layout must resolve.

The general fixed-target result in §§8.21–8.30 treats contact at a connector without moving the connector to a nominal row. Averaging longitudinal interpolants over oblique projections gives a sharp perturbation through all actual sites. A fourth-order identity for the averaged squared gap limits the possible forms of the continuous distribution. Together these tools separate changes in the optimal support from changes in the local plate compliance. The area case uses a second local result: optimal positive quadrature against a squared Hessian norm has the same scaled constant on periodic squares and clamped test squares. This identity allows a sharp comparison even when a competing layout transfers mass between neighborhoods.

## 2. Geometry, energies and inverse problem

Appendices A–C give the mode-selection determinant, Fourier conventions, finite-grid budget and a projected Green series with a tail bound. Let $x$ have period $L$. The transverse intervals of the sheets are $I_1=[o-b,o]$ and $I_2=[0,b]$, where $0<o<b$. Their overlap is $0\le y\le o$. Each sheet has thickness $t$, modulus $E$, Poisson ratio $0<\nu<1/2$, and rigidity $D_s=Et^3/[12(1-\nu^2)]$. Put $D_r=D_s/2$. The stress $\sigma$ is uniform longitudinal compression, prescribed independently of the connection design. Both longitudinal edges of each sheet are free. This is a co-located midsurface model for incremental normal opening, with no eccentric composite bending or membrane slip transfer.

Write $u=(w_1,w_2)$ in the product of periodic $H^2$ spaces and $Cu=g=w_1-w_2$ on the overlap. In a convention omitting the common energy factor $1/2$, define
$$
 B[u]=D_s\sum_i\int_{\Omega_i}
 \big(w_{i,xx}^2+w_{i,yy}^2+2\nu w_{i,xx}w_{i,yy}
       +2(1-\nu)w_{i,xy}^2\big),\qquad
 G[u]=t\sum_i\int_{\Omega_i} w_{i,x}^2 .
 \tag{1}
$$
The sheets initially touch without pressure. The frictionless cone is $\mathcal K=\{u:Cu\ge0\}$ on the entire closed overlap. Common invisible affine motions are quotiented out. A *relative* affine opening $a+cy$ has zero $B$ and $G$ but affects springs and admissibility; it is retained. Point evaluation of $g$ is continuous on this energy space.

Fix $0<\epsilon<o/2$. The allowed connector set is $\mathcal P=\mathbb T_L\times[\epsilon,o-\epsilon]$. A nonnegative stiffness measure $\mu$ stores $S_\mu[u]=\int_{\mathcal P}g^2\,d\mu$. A point mass $k_i$ is a bilateral linear spring in the opening coordinate. With lengths in mm and forces in N, $k_i$ and $\mu(\mathcal P)$ are in N/mm, and a longitudinal line density is in N/mm$^2$. For target $\sigma_\star$, let $Q=B-\sigma_\star G$. Define
$$
 K_N^\star=\inf_\mu\{\mu(\mathcal P):\#\operatorname{supp}\mu\le N,\quad
             Q[u]+S_\mu[u]\ge0\ \text{for every }u\in\mathcal K\}.
 \tag{2}
$$
Removing the count restriction defines $K_\infty^\star$. Infima allow merging of coincident springs. The objective accounts for purchased elastic stiffness. Connector strength, pull-out, preload, friction and manufacturing costs would define other design problems.

## 3. Free mode and continuous target stiffness

Let $q=2\pi/L$. Assume the first positive free-sheet level $\sigma_0$ is the isolated even fundamental at this longitudinal frequency, simple in the transverse problem. The two sheet amplitudes and the longitudinal sine/cosine pair are retained. A stable complement is taken orthogonal to the free critical modes in $G$; for the relative affine ambiguity in the stable representative use transverse mean and first moment of each sheet at harmonic zero equal to zero. In centered coordinates the free transverse shape satisfies
$$
 D_s(\partial_y^2-q^2)^2\phi=\sigma_0 t q^2\phi,\qquad
 \phi''-\nu q^2\phi=\phi'''-(2-\nu)q^2\phi'=0\quad (y=\pm b/2).
 \tag{3}
$$
Normalize by $tq^2\int\phi^2=1$. Set $a=b/2$, $\eta=\sqrt{\sigma_0 t/(D_s q^2)}$ and $r_\pm=q\sqrt{1\pm\eta}$. The free Rayleigh quotient bounds $\sqrt{1-\nu^2}\le\eta<1$ by completing the bending square and testing a constant; the constant fails the free moment condition for $\nu>0$. In the centered transverse coordinate $s$, $\phi=A_-\cosh(r_-s)+A_+\cosh(r_+s)$. The two boundary equations (3) have zero determinant at $\sigma_0$; their shear equation gives
$$
 \frac{A_+}{A_-}=
 \frac{r_-[(2-\nu)q^2-r_-^2]\sinh(r_-a)}{r_+[r_+^2-(2-\nu)q^2]\sinh(r_+a)}>0 .
 \tag{4}
$$
Choose the positive sign. Set $F(y)=\phi(y+a-o)-\phi(y-a)$, $\Delta_0=-F(0)$, $\Delta_\epsilon=-F(\epsilon)$, $\Sigma_0=\phi(a)+\phi(a-o)$ and $\Sigma_\epsilon=\phi(a-\epsilon)+\phi(a-o+\epsilon)$. Strict convexity of $\phi$ gives $F'(y)>0$ and $F(o-y)=-F(y)$. Write $\rho=1-2\epsilon/o$. The results below assume
$$
 \rho\Sigma_0>\Delta_0,\qquad
 \Sigma_\epsilon^2>\mathfrak b,\qquad
 \mathfrak b=2\Delta_0^2+\Delta_\epsilon^2 .
 \tag{5}
$$
These inequalities concern the free mode and can be checked before solving a contact problem.

Let $y_1=\epsilon$, $y_2=o-\epsilon$, and $T[u]=\sum_r\int_0^L g(x,y_r)^2dx$. For two uniform rows of density $\Lambda$, define $\sigma(\Lambda)=\inf_{u\in\mathcal K,\,G[u]>0}(B[u]+\Lambda T[u])/G[u]$. For sufficiently small $d=\sigma_\star-\sigma_0>0$ there is a unique small $\Lambda_\star$ for which $\sigma(\Lambda_\star)=\sigma_\star$. Its leading expansion is
$$
 \Lambda_\star=\frac{d}{\mathfrak b}+O(d^2).
 \tag{6}
$$

**Reduction at onset.** On the free critical space write the gap as an affine function $h(y)$ plus the real part of $(a_1\phi_1-a_2\phi_2)e^{iqx}$. Nonpenetration requires $h(y)\ge|a_1\phi_1-a_2\phi_2|$. Put $a_S=(a_1+a_2)/\sqrt2$, $a_A=(a_1-a_2)/\sqrt2$. Affine interpolation between the endpoint openings gives
$$
 h(y_1)^2+h(y_2)^2\ge
 \Delta_0^2|a_S|^2+\rho^2\Sigma_0^2|a_A|^2 .
$$
Indeed the left side is $\rho^2(h(0)^2+h(o)^2)+(1-\rho^2)(h(0)+h(o))^2/2$; apply the two endpoint amplitude bounds and the triangle inequality. The oscillatory contribution to $T/L$ is $(\Delta_\epsilon^2|a_S|^2+\Sigma_\epsilon^2|a_A|^2)/2$, while $G/L=(|a_S|^2+|a_A|^2)/2$. Condition (5) selects the equal-amplitude orbit with constant minimum opening. In the normalization $G[u_0]=L$, its gap is $g_0=\Delta_0+F(y)\cos(qx)$ and $T[u_0]/L=\mathfrak b$.

For $\Lambda>0$ the two rows control both relative affine coordinates. Bending controls the complement of the full affine kernel. The two distinct row values determine an affine opening, and the trace of the affine-free part is bounded by its bending norm. Thus bending and row work together control the relative affine coordinates, so $B+\Lambda T$ controls the norm after removal of the common gauges. Weak compactness at $G=1$, compactness of $G$ and lower semicontinuity give a global minimizer. Subtracting its free critical and affine parts leaves a stable component $f$ controlled by the free spectral gap. Comparison with $u_0$ first gives $\|f\|=O(\sqrt\Lambda)$ and bounded row and affine amplitudes. Removing $f$ and adding a constant opening $\|Cf\|_\infty$ gives an admissible reduced trial with row energy differing by $O(\|f\|)$ and geometric work differing by $O(\|f\|^2)$. Reduced optimality then implies $c\|f\|^2\le C\Lambda(\|f\|+\|f\|^2)$, hence $\|f\|=O(\Lambda)$. This gives (6) and convergence to the phase orbit of $u_0$. Concavity as an infimum of affine functions gives continuity for positive $\Lambda$. For $\Lambda_2>\Lambda_1$, testing the $\Lambda_2$ minimizer $u_2$ at $\Lambda_1$ gives $\sigma(\Lambda_2)-\sigma(\Lambda_1)\ge(\Lambda_2-\Lambda_1)T[u_2]/G[u_2]$. The quotient on the right tends to $\mathfrak b>0$.

**Exact row symmetry.** Interchange the sheets with reversed displacement signs, reflect $y$ about $o/2$, and translate by $L/2$. This involution preserves all forms and the cone. In its odd sector the free wave has row work $\Sigma_\epsilon^2G$. The affine tilt is longitudinally constant and orthogonal to that wave in row work. Eliminating it and absorbing the cross work with the stable complement by the spectral gap yields an odd-sector bilateral lower stress $\sigma_0+\Lambda\Sigma_\epsilon^2-O(\Lambda^2)$. The base trial gives the full upper stress $\sigma_0+\Lambda\mathfrak b$. By (5) the odd form is strictly positive at the critical stress for small $\Lambda$. The even part of any minimizer is feasible by convexity, hence has nonnegative target form. Energy orthogonality forces the odd part to vanish. The two row traces consequently have identical phase-averaged squares.

## 4. Main theorem and its mechanical meaning

For the geometry and onset hypotheses of Sections 2–3, fix $d>0$ sufficiently small, independently of $N$. Then
$$
 \boxed{\quad K_\infty^\star=2L\Lambda_\star,\qquad
 K_N^\star=K_\infty^\star+
 \frac{16L^4\Lambda_\star^2H_I}{D_r N^3}+o(N^{-3}),
 \qquad H_I=\frac{\zeta(3)}{16\pi^3}.\quad} \tag{7}
$$
Any sequence attaining the coefficient in (7) assigns asymptotically half its sites to each nearer extreme permitted row. Rounding $N/2$ to integers and placing uniform grids on those two rows suffices. The two grids may have different origins. At a given finite count the theorem does not determine a unique longitudinal pattern.

The coefficient can also be written $4L^2 H_I(K_\infty^\star)^2/D_r$. Thus the local material parameter and the continuous minimum budget determine the leading cost without resolving all individual optimal sites. For fixed geometry the additional stiffness falls by a factor tending to eight upon doubling the count. Neither expression predicts the ultimate strength of a fabricated member.

## 5. Global continuous optimum and admissible local perturbations

Put $\theta=2\pi x/L$, let $\tau$ be a phase uniformly distributed on the circle and write $g_\tau(\theta,y)=g(\theta-\tau,y)$ for a two-row critical gap. Use $\langle\cdot\rangle$ for phase average, $\psi(y)=\langle g_\tau^2\rangle$, and $\psi_*=\psi(y_1)=\psi(y_2)>0$. We will need the quantitative estimate
$$
 \psi_*-\psi(y)\ge c\,\operatorname{dist}(y,\{y_1,y_2\})
 \quad (y_1\le y\le y_2). \tag{8}
$$
Here is the required regularity argument. Use the same phase and normalization as at onset for all minimizing fields. Stationarity on the cone supplies a positive pressure measure supported on the zero gap: the residual is positive on nonnegative gaps and a constant relative opening is a strict feasible direction. Testing it on that opening bounds the mass by $\Lambda\sum_r\int g(x,y_r)dx=O(\Lambda)$. Row forces also have total variation $O(\Lambda)$. At high wave number $k$, scaling the transverse variable by $|k|$ makes the strip energy uniformly coercive in scaled $H^2$ in units $D_s|k|^3$. Point value and slope evaluation are bounded uniformly on scaled intervals of length at least one. Each Fourier load therefore produces a displacement of order $\Lambda |k|^{-3}$ and a physical transverse derivative of order $\Lambda |k|^{-2}$. Both first derivatives are summable. The finitely many low harmonics converge in $C_y^1$ by the energy convergence and one-dimensional embedding. Hence the phase-aligned gaps converge in $C^1$ to $g_0$. The limiting $\psi$ is $\Delta_0^2+F^2/2$, which decreases strictly near $y_1$, increases strictly near $y_2$ and has a strict deficit on the remaining compact interior. The same margins yield (8) for all small positive $d$.

Testing each $u_\tau$ against a feasible $\mu$ and averaging gives $\int\psi\,d\mu\ge 2L\Lambda_\star\psi_*$. Inequality (8) proves the first assertion of (7) and confines every optimal continuous design to the two permitted extreme rows. Uniform density there is one attaining design. Since $\Delta_0>|\Delta_\epsilon|$, there are disjoint narrow bands around the rows where every critical translated gap is bounded below by a positive constant. Fix such bands strictly inside the overlap. On plate fields supported there with clamped transverse cuts the form $Q$ is coercive, by transverse Poincaré on $w_x$ after making the bands sufficiently narrow. Denote this space by $V$ and use norm $Q[v]^{1/2}$. A fixed small ball in $V$ around each critical field is contact admissible.

The two bands are independent in this norm. Their row compliance blocks $R_m^V$ at spatial Fourier index $m$ are positive definite: one can prescribe independent smooth row values in the two bands. As $|m|\to\infty$,
$$
 |m|^3R_m^V\longrightarrow\gamma I,\qquad
 \gamma=\frac{L^2}{32\pi^3D_r}. \tag{9}
$$
Indeed a single infinite strip-interior response has leading symbol $(2\pi D_s)^{-1}\int_{\mathbb R}(k^2+\xi^2)^{-2}d\xi=1/(4D_s|k|^3)$. The two sheets add in relative displacement and point-load Fourier synthesis divides by $L$. Prestress gives a relative $O(k^{-2})$ perturbation. Reflections from the clamped cuts decay exponentially up to polynomial factors at the fixed transverse clearance. With $k=2\pi m/L$ this gives (9). The interior symbol applies even though contact pressure can act at a physical free edge.

## 6. Lower bound for arbitrary spring locations

Write $b_* = L\Lambda_\star$ for one continuous row budget, $K=\sum k_i$, $\delta=K-2b_*$ and $\ell_i=\operatorname{dist}(y_i,\{y_1,y_2\})$. By the construction in Section 7 it suffices to consider feasible competitors with $\delta=O(N^{-3})$. Their excess work on each translated critical field is $D_\tau=\sum k_i g_\tau(X_i)^2-2b_*\psi_*\ge0$. Its mean is $\psi_*\delta-\sum k_i(\psi_*-\psi(y_i))$. Since these nonnegative functions are uniformly Lipschitz, $\sup D_\tau\to0$.

On perturbing $u_\tau$ by $v\in V$, the discrete target form becomes $D_\tau+2l_\tau(v)+A_N[v]$, with $A_N=Q|_V+S_\mu|_V$ and $l_\tau(v)=\sum k_i g_\tau(X_i)Cv(X_i)-\langle p^*_\tau,Cv\rangle$. Here $p^*_\tau$ denotes the **spring force** of the continuous rows, of density $b_* g_\tau\,d\theta/(2\pi)$ on each; the contact pressure vanishes on the test bands. The negative Riesz direction in the admissible ball shows $\sup_\tau\|l_\tau\|\to0$, since $A_N$ is uniformly bounded and coercive. The unconstrained minimizer $v_\tau=-A_N^{-1}l_\tau$ is therefore in that ball. Define $p_i=k_i(g_\tau(X_i)+Cv_\tau(X_i))$. Testing stationarity and completing squares gives, in the dual norm $\|p\|_{R^V}=\|C^*p\|_{V'}$,
$$
 \psi_*\delta\ge \sum k_i(\psi_*-\psi(y_i))+
 \left\langle\sum |p_i-k_i g_\tau(X_i)|^2/k_i+
                 \|p-p_\tau^*\|_{R^V}^2\right\rangle . \tag{10}
$$

Move each force, retaining its value and phase, to the nearer permitted row. Call the new force $\widetilde p$. The spring layout need not remain feasible under this proof operation. By (8)–(10), $\sum k_i\ell_i=O(\delta)$. For any $1/2<\alpha<1$, the $H^2$ displacement trace is $C^{0,\alpha}$. The mean-square dual norm of the move, after taking the square root, is bounded by a constant times
$$
 \sum k_i\ell_i^\alpha+
 \left\langle\sum |p_i-k_i g_\tau(X_i)|^2/k_i\right\rangle^{1/2}
          \left(\sum k_i\ell_i^{2\alpha}\right)^{1/2}
 =O(\delta^\alpha+\delta)=o(N^{-3/2}).
$$
Consequently $\langle\|\widetilde p-p_\tau^*\|_{R^V}^2\rangle\le\psi_*\delta+o(N^{-3})$. This estimate allows arbitrary transverse placement in the lower bound.

Let $P_{rj}(m)$ be the spatial Fourier moment at $m$ of the $e^{-ij\tau}$ coefficient of the moved force on row $r$. The reference spring force at this phase harmonic has only spatial index $j$, with moment $b_*\widehat g_r(j)$. Parseval and $R_j^V>0$ imply $P_{rj}(j)\to b_*\widehat g_r(j)$ for every fixed $j$. The other spatial moments cannot all vanish for a finite set of sites. In detail, if a complex measure on at most $n$ circle sites has moments $a_\ell$ and total $a_0$, then, for either sign and $0<t_0<1$,
$$
 \sum_{\ell\ge1}t_0^\ell|a_{\pm\ell}|^2
 \ge |a_0|^2\,\frac{t_0^n}{1-t_0^n}. \tag{11}
$$
To see this, its generating function including the constant term is a sum of Hardy reproducing kernels at radius $\sqrt{t_0}$. The orthogonal complement of their span is the product of the corresponding finite Blaschke factor and $H^2$ of the disk (functions vanishing at the nodes factor by that product). The squared projection norm of the constant function onto the span is $1-|B(0)|^2=1-t_0^n$ for $n$ distinct nodes. Evaluation at zero and Cauchy–Schwarz give (11) after subtracting the constant. Merging sites only strengthens the bound.

For finitely many fixed shifts $|j|\le J$ and any $0<\eta'<1$, positivity at finite indices and (9) give
$$
 R_{j+\ell}^V\succeq (1-\eta')\gamma I
 \frac{\int_0^T u^2e^{-|\ell|u}du}{\Gamma(3)},\qquad \ell\ne0 ,
$$
for a common $T>0$. At high frequencies use the integral to infinity; on the finite remaining set decrease $T$. Apply (11) to demodulated forces on each row with $n=N_r$ assigned sites and $t_0=e^{-u}$. Integration and Parseval bound $\psi_*\delta+o(N^{-3})$ below by
$$
 \sum_{r,|j|\le J}|P_{rj}(j)|^2
 \frac{2(1-\eta')\gamma}{\Gamma(3)}\int_0^T \frac{u^2\,du}{e^{N_ru}-1}.
$$
The positive mean gap at $j=0$ forces both $N_r$ to be of order $N$. Along a subsequence let $N_r/N\to\alpha_r$. Multiplying by $N^3$, sending $\eta'\downarrow0$ and then $J\to\infty$, and using $\sum_j|\widehat g_r(j)|^2=\psi_*$ yields
$$
 \liminf N^3\delta\ \ge\ 2\zeta(3)\gamma b_*^2
                  (\alpha_1^{-3}+\alpha_2^{-3}). \tag{12}
$$
The count fractions sum to at most one. Strict convexity gives the unique minimum at $\alpha_1=\alpha_2=1/2$.

## 7. An attaining design and stability of its full field

Place $n_r$ equal springs on a uniform grid on row $r$, with $n_1+n_2=N$ and both counts proportional to $N$. Begin with budget $b_*$ on each row. It would be insufficient to test the grids on the continuous critical field alone: a discrete design also admits deformations between adjacent springs.

Write $Q_*=Q+S_*$ for the continuous optimal form. Split a field into its free negative projection $Ea$ at the target and a complement $w\in F_c$ containing both the stable free fields and the relative affine modes. On $F_c$, $H=Q_*|_{F_c}$ is coercive by the free gap and the two distinct rows. At fixed $a$ minimize $Q_*$ over admissible $Ea+w$; call the minimizer $u_a$ and its value $\Phi(a)\ge0$. Strict convexity on $F_c$ gives uniqueness. For $|a|=1$ these fields form a compact set in the energy norm: boundedness follows from coercivity and feasible constant-opening trials. Changing $a$ by a small amount costs an $O(|\delta a|)$ constant opening to transfer feasibility in both directions. This gives continuity of minimum values, then strong continuity of minimizers by coercivity. All fields on the zero set of $\Phi$ are critical and have a common positive gap in narrow bands around the spring rows. The same holds on a compact neighborhood $U$ of that set.

On $U$ the row gap Fourier coefficients have a uniform exponential tail. Indeed the constrained equilibrium on $F_c$ has bounded contact mass by the constant-opening test, and its sources other than the row springs are separated transversely from the rows or confined to finitely many low harmonics. Transfer from a separated source at high frequency decays exponentially, since the two transverse decay rates are $|k|(1+O(|k|^{-1}))$. The row self-response is multiplied by the bounded inverse of $I+b_*R_m$ at high frequencies. Polynomial factors from derivative traces can be absorbed by a slightly smaller exponential rate. This argument only uses smoothness at the interior connector rows.

Let $\delta S_N$ be the uncorrected grid work minus $S_*$ and $l_{a,N}=\delta S_N(u_a,\cdot)|_{F_c}$. The trapezoidal error in the row square is exponentially small uniformly on $U$. The residual force coefficient at spatial index $m$ equals $b_*$ times the sum of $\widehat g_{a,r}(j)$ for $j\equiv m\pmod{n_r}$, $j\ne m$, with unit phase factors for shifted grids. At high $m$ the row compliance of $H$ has principal term $\gamma |m|^{-3}I$; adding the uniform springs changes the inverse row response by $O(|m|^{-6})$. Low blocks of $H^{-1}$ are bounded. Therefore
$$
 \|l_{a,N}\|_{H^{-1}}^2=
  2\zeta(3)\gamma b_*^2\sum_r n_r^{-3}\psi_r(a)+o(N^{-3}),
 \qquad \psi_r(a)=\sum_j|\widehat g_{a,r}(j)|^2. \tag{13}
$$
For a direct justification, retain $|j|\le M$ first. Distinct retained frequencies do not alias on the same row for $n_r>2M$. The principal matrix is diagonal even when aliases from different rows coincide. Summing $|j+\ell n_r|^{-3}$ over nonzero $\ell$ gives $2\zeta(3)n_r^{-3}[1+o(1)]$. For $M<|j|<n_r/2$, weighted alias energy is bounded by $C n_r^{-3}$ times the squared Fourier tail, by distinct residues. The remaining frequencies, including the Nyquist endpoints, are exponentially small in the compliance norm by absolute summability of the compliance blocks and the uniform trace decay. This proves (13) uniformly by first taking $N\to\infty$ and then $M\to\infty$.

Increase the purchased budget of row $r$ to
$$
 b_{r,N}=b_*+2\zeta(3)\gamma b_*^2n_r^{-3}+\eta_N N^{-3}.
 \tag{14}
$$
Here $\eta_N$ has units of row stiffness. Choose it positive and tending to zero slowly enough to dominate the uniform remainder; Appendix B gives the exact common-grid alternative when no remainder modulus is available. The additional work cancels (13); the increment changes the residual by only $O(N^{-3})$ in the dual norm. The row grid forms converge in operator norm on the energy space by uniform Hölder continuity of bounded traces. Hence the corrected complement $H_N=(Q+S_N)|_{F_c}$ is coercive and its inverse converges to $H^{-1}$. For any admissible $u_a+v$ at the same $a$, the variational inequality gives $Q_*(u_a,v)\ge0$. With $\delta S$ now the corrected work difference, completion of squares yields
$$
 (Q+S_N)[u_a+v]\ge
 \Phi(a)+\delta S[u_a]-\|\delta S(u_a,\cdot)\|_{H_N^{-1}}^2 .
$$
On $U$ this is nonnegative for large $N$ by (13)–(14) and the positive lower bound on $\sum_r\psi_r(a)$ near the critical set. Away from a smaller neighborhood $\Phi$ has a strictly positive margin; operator convergence and compactness suffice. The case $a=0$ follows from complement coercivity. Positive homogeneity covers all amplitudes. Taking $n_r=N/2+O(1)$ and summing (14) gives $16\cdot2\zeta(3)\gamma b_*^2$ as the upper coefficient, equal to (12). Substitution of (9) proves (7).

## 8. Analytical evaluation and order of limits

### 8.1 Exact target specification

The scalar $\Lambda_\star$ at fixed $d$ is the contact-constrained two-row stiffness. Its exact characterization, after the location optimization has been eliminated, is
$$
 \Lambda_\star=\sup_{u\in\mathcal K,\ T[u]>0}
         \frac{(\sigma_\star G[u]-B[u])_+}{T[u]}. \tag{15}
$$
Fields with $T=0$ have nonnegative target form in the target interval of the theorem, by feasibility of the continuous optimum. A bilateral Green determinant by itself does not evaluate (15).

An exact convergent representation can also be given using a finite polynomial optimization at each term, with exact input constants or arithmetic over their ordered coefficient field. Nondimensionalize each axis and enumerate all pairs of finite trigonometric polynomials in $2\pi x/L$ with polynomial transverse coefficients and rational real coefficients. For a definite enumeration at stage $n$, allow Fourier and transverse degrees at most $n$ and rational coefficients $p/q_0$ with $|p|\le n$, $1\le q_0\le n$ in fixed dimensionless coordinates; append previously unlisted trials in lexicographic coefficient order, with rational numbers in lowest terms and zero padding for the coefficient arrays. Index the resulting list by $j$ in (16). For each pair add the constant relative opening $[-\min C u]_+$ on the closed overlap, and denote the repaired trial by $v_j$. Its minimum gap before repair is an algebraic extremum over the input coefficient field: substitute the circle coordinates $(c,s)=(\cos\theta,\sin\theta)$ and minimize a polynomial on $c^2+s^2=1$ and the closed transverse interval, including both endpoints. Real polynomial quantifier elimination handles stationary continua as well as isolated extrema. The forms (1) and $T$ on each trial integrate exactly by Fourier orthogonality and polynomial antiderivatives. Define $h_j$ by (15) on $v_j$ and take $h_j=0$ when $T[v_j]=0$. Then
$$
 \Lambda_\star=\lim_{n\to\infty}\max_{j\le n} h_j .
 \tag{16}
$$
Periodic smoothing, Fourier truncation and polynomial approximation in transverse $H^2$ give density before repair. The repair tends to zero along any approximating sequence for an admissible field by the uniform embedding. At each field with positive $T$ the quotient is continuous. These observations prove (16). It is a monotone closed-limit representation with no asserted finite-term error rate. The following onset formula provides more direct access to the mechanical parameters.

### 8.2 Second-order continuous budget

Fix the phase and scale of a global minimizer by its free fundamental projection, equal to that of $u_0$. In the sheet-interchange even sector the remaining relative affine displacement is a constant opening. Write $r$ for unit relative opening and $f$ for the even stable complement, excluding the free critical eigenspace and affine kernel while retaining every stable transverse mode at the fundamental longitudinal frequency. Let $H_0=(B-\sigma_0G)|_{\mathrm{stable,even}}$. At fixed small $f$ the energy-minimizing constant correction is $-\min(g_0+Cf)$, since the sum of row openings is positive in a neighborhood of the base solution. The two base zeros $P_-=(0,0)$, $P_+=(L/2,o)$ are interchanged by symmetry. Normalized stable fields have a uniform Hölder modulus, so the correction is $-Cf(P_-)+o(\|f\|)$ uniformly: any minimizing point of the perturbed gap tends to the two-point zero set. Define
$$
 \mathcal L f=f-rCf(P_-),\qquad
 z(f)=T(u_0,\mathcal L f),\qquad
 J=\frac{z(H_0^{-1}z)}{L}\ge0 ,
$$
with $T(\cdot,\cdot)$ the bilinear row form. Expanding the quotient at $\|f\|=O(\Lambda)$ gives $d=\mathfrak b\Lambda+\{H_0[f]+2\Lambda z(f)\}/L+o(\Lambda^2)$ at the minimum. The exact constant repair of $f=-\Lambda H_0^{-1}z$ supplies the matching trial. Thus
$$
 \boxed{\quad \Lambda_\star=\frac{d}{\mathfrak b}
              +\frac{J}{\mathfrak b^3}d^2+o(d^2).\quad} \tag{17}
$$
A convergent spectral expression for $LJ$ is $\sum_\ell |z(e_\ell)|^2/(1-\sigma_0\tau_\ell)$, where $e_\ell$ are $B$-orthonormal on the stable even space, $G(e_\ell,v)=\tau_\ell B(e_\ell,v)$, including an orthonormal basis of the geometric nullspace. Boundedness of $z$ and the stable gap ensure convergence. For each nonzero Fourier harmonic the transverse solutions follow from (3) with the corresponding wave number and eigenstress, or from its four-component transfer exponential. At the zero harmonic the transverse operator is $D_s\partial_y^4$ on the affine-free subspace. Equations (3)–(4), (7) and (17) give the coefficient through cubic order in $d$:
$$
 \lim_{N\to\infty} N^3(K_N^\star-K_\infty^\star)
 = \frac{16 L^4 H_I}{D_r}
 \left(\frac{d^2}{\mathfrak b^2}+\frac{2Jd^3}{\mathfrak b^4}+o(d^3)\right)
 \quad(d\downarrow0). \tag{18}
$$
The inner limit here is at fixed positive $d$. Replacing it by an arbitrary joint limit would require uniform error estimates absent from this argument.

### 8.3 Comparison with bilateral kinematics

Removing the nonpenetration constraint permits a zero mean relative opening. For two uniform rows, the free critical row quotient then has eigenvalues $\Delta_\epsilon^2$ and $\Sigma_\epsilon^2$ per longitudinal phase. Thus $\Lambda_{\star,\mathrm{bil}}=d/\Delta_\epsilon^2+O(d^2)$ by complementary coercivity. The equal-amplitude phase is simple within each complex harmonic and its transverse gap remains exposed at the permitted extremes. The phase lower bound and grid upper bound of Sections 5–7 apply to the bilateral space: the local test ball requires no contact margin, the positive complement can be minimized without an obstacle, and the nonzero first harmonic replaces the mean in the count argument. Hence the same interior coefficient multiplies $\Lambda_{\star,\mathrm{bil}}^2$. The ratio of sharp excess-stiffness coefficients tends to
$$
 \left(\frac{\Delta_\epsilon^2}{2\Delta_0^2+\Delta_\epsilon^2}\right)^2 .
$$
Taking $\epsilon\downarrow0$ subsequently gives $1/9$. The corresponding continuous-budget ratio tends to $1/3$. These are different observables. Neither number represents a strength multiplier or an instruction to install a connector at a free edge.

### 8.4 Numerical verification and independent finite-strip check

As a reproducible example, take $E=200000$ MPa, $\nu=0.3$, $t=1.5$ mm, $b=150$ mm, $o=20$ mm, $L=1000$ mm and $\epsilon=5$ mm. The free stress is enclosed in $[1.493833022071262207528240241235,1.493833022071262207528240241236]$ MPa. The independently evaluated mode satisfies both inequalities (5); $\mathfrak b$ is enclosed in $[0.048169369493087710475991673073,0.048169369493087710475991673074]$ and Appendix C gives $J\in[3.425935044965975,3.425935065170714]$. For the fixed target increment $d=10^{-6}$ MPa the full-continuum continuous optimum and leading coefficient are enclosed in
$$
 K_\infty^\star\in[0.0415815093539472460031587,0.0415815093539472640377098]\ {\mathrm{N/mm}},
$$
$$
 A_{\mathrm{th}}\in[0.0005422065726882747051,0.0005422065726884238205]\ {\mathrm{N/mm}}.
$$
The directed-interval energy computation uses a point-contact relaxation for the stable bound and an explicitly repaired nonpenetrating full-domain trial for the unstable bound. It controls all longitudinal phases and the omitted harmonic tail. The phase-averaged continuous witness exposure and contact-free row-gap margins are positive uniformly for this geometry and $0<d\le10^{-6}$ MPa. For equal aligned grids of even $N/2$ points per row, calculate the discrete common-density budget independently at this same target. Define $R_N=N^3(K_N^{\mathrm{grid}}-K_\infty^\star)/A_{\mathrm{th}}$.

| Total $N$ | Full-continuum directed interval for $R_N$ |
|---:|---:|
|8|11.904874341–11.904874342|
|16|8.841207529–8.841207532|
|32|5.700822949–5.700822961|
|64|3.018066514–3.018066539|
|128|1.577178758–1.577179006|
|256|1.091954058–1.091955177|
|512|1.002664330–1.002673270|
|1024|0.999758017–1.000035627|

A separate conforming Hermite–Fourier finite-strip calculation assembles the full-width element energies and uses no analytic Green response, previous stiffness budget or fitted asymptotic coefficient. Its fundamental is enriched by the exact free shape to resolve the small target increment. With 480 transverse cubic elements, the finite-strip ratios at $N=512,1024$ are approximately $(0.93251,0.78439)$ for maximum longitudinal index 512, $(0.98084,0.92656)$ for index 1024, and $(0.99514,0.97201)$ for index 2048. The gradual convergence, and the large pre-asymptotic ratios at small counts in the full-continuum calculation, are retained rather than fitted away. Twelve reconstructed finite-strip fields have been checked by rational polynomial integration and outward-rounded mode/stress arithmetic: nonpenetration holds throughout the overlap and their full target energies are strictly negative at the reported trial stiffnesses. These are independent one-sided instability certificates; they are not two-sided FE bounds on the difference of the two optima. At the finest reported finite-strip setting the absolute continuous-budget error still exceeds the high-count excess, so apparent agreement of the ratio alone is insufficient to certify FE accuracy.

The complete derivations, numerical error checks, executable source, raw outputs, and reproduction commands are in [directed continuum verification](../verification/analytical_validation/CERTIFIED.md) and [independent finite-strip verification](../verification/analytical_validation/FINITE_STRIP.md). The numerical example checks the model and its sharp law, not physical screw transfer or an experiment. It does not certify finite-count optimality for arbitrary irregular layouts. Full shell/solid FE and physical measurements remain separate: the stiffness difference at $N=512$ is of order $4.05\times10^{-12}$ N/mm, extremely small relative to the continuous budget, and the ideal point model does not impose a practical minimum fastener pitch.

### 8.5 Independent checks of the exponent, geometry and row offset

The coefficient and the exponent can be tested separately. Let $D_N=K_N^{\mathrm{grid}}-K_\infty^\star$ for an aligned grid and use the same fixed target $d=10^{-6}$ MPa at both counts. From independently enclosed budgets, form $p_N=\log_2(D_N/D_{2N})$. Theoretical coefficient (7) is absent from this operation. For $N=64,256,512$ the respective enclosures are $[3.9362781,3.9362785]$, $[3.1230605,3.1230750]$ and $[3.0037873,3.0042008]$. A slope fitted at intermediate counts would give a materially different exponent.

A second continuum check doubles the overlap and edge clearance to $o=40$ mm and $\epsilon=10$ mm, keeping all sheet properties, period and stress increment fixed. Both conditions (5) are reevaluated. The certified transverse exposure margin exceeds 0.000641907842370 and the normalized critical gap on either spring row exceeds 0.102964412402479 for $0<d'\le10^{-6}$ MPa. The extreme permitted rows thus realize the global continuous budget in this range. At $d=10^{-6}$ MPa the budget lies in $[0.0148007474454827268751846,0.0148007474454827422316595]$ N/mm. The projected-compliance coefficient $J$ lies in $[9.706641344203805,9.706643073792561]$.

A half-pitch shift of the upper grid provides a contact test with different connector coordinates. For $n=N/2$ equally spaced sites per row, a half-period translation shifts a grid by $n/2$ pitches. The sheet-exchange symmetry therefore applies to aligned grids for even $n$ and half-pitch grids for odd $n$. In the latter case the factor $(-1)^m$ in the reflected row trace must be retained at the original harmonic $m=r+\ell n$ before summing aliases. Contact pressure is free to develop anywhere in the overlap. A stable upper endpoint tests every mode phase; a lower endpoint uses a repaired full-surface trial as in Section 8.4.

| Geometry $(o,\epsilon)$ in mm | Grid | $N$ | Directed interval for $R_N$ |
|---|---|---:|---:|
| $(20,5)$ | half-pitch | 30 | $[1.739867241,1.742523062]$ |
| $(20,5)$ | half-pitch | 62 | $[1.049889321,1.049907676]$ |
| $(20,5)$ | half-pitch | 126 | $[1.364982263,1.364984342]$ |
| $(20,5)$ | half-pitch | 510 | $[1.002726800,1.002756004]$ |
| $(40,10)$ | aligned | 64 | $[1.576234608,1.576235124]$ |
| $(40,10)$ | aligned | 256 | $[1.002713625,1.002726214]$ |
| $(40,10)$ | aligned | 512 | $[0.999981295,1.000041332]$ |

![Normalized excess stiffness at fixed target increment of one millionth of a megapascal. Symbols give interval midpoints and error bars give directed enclosures. The right panel enlarges the high-count range. Connecting lines identify each count sequence.](connector-validation.png)

For the bilateral control, the two critically loaded residues can also be tested without imposing sheet-exchange symmetry. If the upper row is offset by $\delta$ pitches, its alias at $m=1+\ell n$ has relative phase $e^{2\pi i\ell\delta}$ after removal of the fundamental phase. With critical observation matrix $C$, let $Z$ sum the complementary two-row Green matrices conjugated by $\mathrm{diag}(1,e^{2\pi i\ell\delta})$. The necessary and sufficient common-density stiffness is $2L/\lambda_{\min}(CC^*/d-Z)$ for a positive denominator. At $N=14$ in the reference geometry the budgets at offsets $0,1/4,1/2$ are respectively $0.3742596015$, $0.3742971013$ and $0.3743253556$ N/mm (rounded). The analytical supplement gives the derivation, all fifteen interval comparisons, tail control, and the scalar cross-check available at symmetry-compatible offsets.

### 8.6 Independent field and real-space finite-element checks

For the reference geometry, the Fourier/Hermite model with maximum transverse element length 1.25 mm gives $\sigma_0=1.493833022073115$ MPa, the second transverse stress in the fundamental block 32.34162 MPa, and the first stress in the second longitudinal block 6.08057 MPa. Its normalized $\Delta_0=0.1463304043766$ agrees with the determinant check in Section 8.4. In the periodic tensor-spline calculation with 4096 longitudinal cells and transverse spacing 0.625 mm, a physical sinusoidal row load at $m=256$ gives diagonal and cross responses of 0.99805 and 0.00000186 in units $\gamma/|m|^3$ from (9).

An additional series at $d=3\times10^{-5}$ MPa compares the prescribed continuous-row design with aligned discrete grids at the same physical target. This increment is above the quantitative global-exposure interval established in Section 8.4. Here the normalization uses the computed continuous *two-row* budget. At $N=512$ the Fourier/Hermite calculation gives $R_N\in[0.977,1.015]$ and the tensor-spline calculation gives $[0.974,1.011]$ (outward display rounding). Each interval covers the phase and contact tests in the respective finite space in floating-point arithmetic. The two formulations share transverse element work and complementary elimination. Their absolute continuous budgets differ by more than the small discrete excess; these finite-space intervals do not certify the continuum subtraction.

A separately assembled real-space tensor plate model searches the entire overlap for penetration, adds contact sites and releases negative reactions. For 128 longitudinal cells and 30 transverse elements per sheet at the same target, its continuous budget is 1.30128216 N/mm for the prescribed common cosine orientation. For 16 aligned connectors the two orientations tested give 1.30084102 and 1.30247101 N/mm. Across ten matched mesh, count and phase comparisons, the maximum relative difference between direct and condensed budgets was $5.37\times10^{-9}$. Selecting the smaller result would miss the governing orientation even on the same mesh. With variable individual stiffness at twelve fixed sites, full-surface witness cuts and feasible finite-space designs give budget bounds of $[1.30384,1.30422]$ N/mm for a 4:8 row allocation, $[1.30854,1.31141]$ for the specified clustered sites and $[1.40166,1.40488]$ with four sites moved to mid-overlap. These are optimization brackets for the specified layouts, with no asserted universal finite-count ranking. The code, raw endpoints, optimality gaps, field checks and reproduction commands are given in the [analytical and field verification supplement](../verification/analytical_validation/EXTENDED_CHECKS.md).

### 8.7 Finite-load continuation, placement loss and invisible ceiling

A quantitative continuation beyond the preceding near-onset certificate is available in the [finite-load analytical supplement](../docs/FINITE_LOAD_PLACEMENT.md). It separates global continuous placement, the contact-free neighborhoods needed for the sharp count law, and absolute target attainability. Let $\beta=\mathfrak b$, $\Gamma=\min(s_1,s_2)-\sigma_0$ with $s_1,s_2$ the spectral lower bounds of Appendix A, and $\overline J_d=J_{\rm up}/(1-d/\Gamma)$, where $J_{\rm up}\ge J$. For positive denominator and the explicit odd-sector screen in the supplement, the exact two-row target density $\Lambda_R$ and its normalized stable complementary energy $X^2=(B-\sigma_\star G)[f]/L$ obey
$$
 \frac d\beta\le\Lambda_R(d)\le\frac{d\beta}{\beta^2-d\overline J_d},
 \qquad X\le\Lambda_R\sqrt{\overline J_d}.
$$
The second inequality follows from the variational inequality toward the feasible free carrier, not from an assumed contact pressure. Full-width trace inequalities and separation of the harmonic energies then give explicit uniform lower margins for transverse exposure and the row gap. Directed evaluations using the previously enclosed $J$ give the following **sufficient** ranges, each covering every positive increment up to the stated endpoint.

| $(o,\epsilon)$ (mm) | Global continuous placement $d_{\max}$ (MPa) | Placement and contact-free rows $d_{\max}$ (MPa) |
|---|---:|---:|
|$(20,5)$|0.00027|0.000085|
|$(40,10)$|0.00054|0.00024|

These extend the earlier $10^{-6}$ MPa quantitative certificate; the smaller column supplies the conditions used in the sharp count proof. At the larger placement endpoints the lower bounds on row gap are inconclusive, not evidence of contact. These ranges are not the true maximal intervals.

There is also an exact finite-load placement criterion below the invisible ceiling. For the two-row critical set normalized by $G=1$, average each squared gap over longitudinal translations and transverse reflection, obtaining $\psi_u(y)$. The two extreme rows are globally budget-optimal if and only if a probability mixture of critical fields has its averaged exposure everywhere no larger than its row exposure. This follows from convex minimax and the directional derivative of the first stress with respect to stiffness redistribution. In the single critical orbit ensured by the odd-sector screen the criterion reduces to $\psi(y)\le\psi(\epsilon)$ for all permitted $y$. A strict interior excess gives a design direction with a strict improvement at the same budget, hence a smaller feasible budget. A mode crossing or contact reaching a row need not cause that excess.

For the invisible ceiling, nonpenetration and zero gap at the two interior rows imply zero normal derivative there. Replacing the gap on the strip between rows by zero while retaining the common displacement preserves the full cone and reduces target energy below the clamped-strip level. Under the stated spectral isolation screen this proves equality of the invisible ceilings for two rows and arbitrary permitted connector measures. A compatible cosine field constant across the overlap and quadratic on the nonoverlapping wings yields an explicit two-by-two Rayleigh upper bound on this common ceiling. For the reference geometry no design can attain a target increment strictly above $0.0356491789100708$ MPa; for the second geometry the corresponding upper bound is $0.0443275868914473$ MPa. These are upper bounds on absolute attainability, not observed interior placement transitions. The exact first transition within the attainable range is still unresolved. The supplement gives an a posteriori exposure-error criterion for certifying that transition and includes the executed interval source and raw results.

### 8.8 All-load inverse design and the unattainable ceiling

The [all-load supplement](../docs/ALL_LOAD_PLACEMENT.md) gives a sufficient symmetry screen for the entire attainable interval, a design-variable elimination, and a constructive exact closed-limit criterion for the first placement transition. Let $\sigma_U=\sigma_0+d_U$ be an upper bound on the common invisible ceiling, with $\sigma_U<\min(s_1,s_2)$. Put $S_{\min}=2\phi((b-o)/2)$ and $A_1^2=b/[(1-\sigma_U/s_1)D_s\,2(1-\nu)q^2]$. The screen
$$
 S_{\min}^2>\mathfrak b+4d_U A_1^2
$$
ensures that the odd carrier is strictly stable for every symmetric continuous design with at least the necessary budget $2Ld/\mathfrak b$, throughout the attainable interval. A pure invisible affine tilt for a midpoint-only design has zero geometric work and is harmless for this stability test. Both reference geometries pass the screen with directed lower margins exceeding 454 and 447, respectively. In particular the two-row critical orbit cannot undergo an odd-carrier crossing at any attainable target in these geometries.

Normalize the even free carrier to $u_0$, write $g=g_0+Cf+a\ge0$, and let $X_d^2=(B-\sigma_\star G)[f]/L$ on the stable affine-free complement. Define $V_Y(d,r)$ as the minimum of $X_d^2$ under full nonpenetration and $\|g(\cdot,y)\|_{L^2(dx/L)}\le r$ at every $y\in Y$. For $Y=R$ the set comprises the two extreme rows; for $Y=P$ it is the whole permitted transverse strip. Convex minimax eliminates the continuous stiffness distribution exactly, giving under the screen
$$
 K_Y(d)=L\sup_{r>0}\frac{(d-V_Y(d,r))_+}{r^2},
 \qquad K_P=K_\infty^\star .
$$
Nested dense linear contact and longitudinal norm tests give monotonically converging finite Gram-matrix expressions for $V_Y$, with entries from the projected analytical Green kernel, and hence decreasing upper budget bounds. Repaired admissible polynomial trials give increasing lower budget bounds. A strictly positive budget advantage $K_R-K_P$ is detected eventually by a strict lower-row/upper-global comparison; since the advantage is continuous below the ceiling, rational target loads suffice in an exact countable-infimum representation of the first transition. Without the screen, a finite polynomial positive-measure LP dual gives a general monotone closed-limit representation of both budgets, but the difference of its two lower endpoints is not itself certified. These are constructive closed-limit formulas, not evaluated transition values or a proof that an interior transition exists.

The ceiling itself has the unique scalar characterization $V_R(d_{\rm inv},0)=V_P(d_{\rm inv},0)=d_{\rm inv}$ within the stable interval. It cannot be attained by finite stiffness: test a common strip-invisible ceiling minimizer plus a small positive multiple of the feasible free carrier. The cross bending/geometric work is negative and the spring penalty starts only at quadratic order. The same trial gives a universal lower bound for every feasible layout below the ceiling,
$$
 K_\infty^\star(d)\ge \frac{2L}{\mathfrak b}
 \left[d+\frac{d^2(1-d_{\rm inv}/\Gamma)}{d_{\rm inv}-d}\right],
 \qquad \Gamma=\min(s_1,s_2)-\sigma_0 .
$$
Thus the required budget diverges at least inversely with distance from the ceiling. The complementary energy inequality further yields $d_{\rm inv}\ge \mathfrak b^2/(J_{\rm up}+\mathfrak b^2/\Gamma)$. The resulting directed ceiling brackets are $[0.0006771550846428,0.0356491789100708]$ MPa for $(o,\epsilon)=(20,5)$ and $[0.0018822801897909,0.0443275868914473]$ MPa for $(40,10)$. Section 8.16 sharpens the divergence bound at fixed clearance. The actual first transition for the two reference clearances remains undetermined. The executed checks concern the symmetry screen and these scalar bounds; the full Gram-matrix continuation remains to be evaluated.

### 8.9 Failure of universal all-load placement: a singular-clearance counterexample

The near-onset optimality theorem cannot in general be extended to every attainable target. The [singular-clearance supplement](../docs/EDGE_CLEARANCE_TRANSITION.md) establishes an open class of counterexamples in the same scalar full-domain cone, with strictly positive permitted clearance. Let $\sigma_C$ denote the first stress of the fully compatible subspace $g=0$ on the entire overlap. It is obtained by a single-field weighted plate on the union, with transverse multiplicity two in the overlap and one on each wing. Its even fundamental follows from a four-state transfer determinant with continuity of displacement, slope and multiplicity-weighted moment and shear. Let $M_C$ denote the per-sheet moment at an overlap edge in that compatible field. For fixed $0<o<b$ and $0<\nu<1/2$, a long-wave expansion with transverse center value one gives
$$
 M_C=-\frac{D_s\nu(1-\nu)}2 b(b-o)q^4+O(q^6)<0
$$
for sufficiently small $q$. In that class the onset and all-range odd screens also hold uniformly for $0<\epsilon\le o/4$.

If $M_C\ne0$, a full-domain admissible variation of the compatible field is obtained by changing one sheet by $-f(y)(1-\operatorname{sign}(M_C)\cos qx)$, where $f(y)=y(1-y/h)^2$ for $0\le y\le h\le o/2$ and zero beyond. The gap is nonnegative everywhere and zero at both overlap endpoints. The cross target work at $\sigma_C$ is $-L|M_C|/2$ by the edge moment term. A small positive multiple produces a strictly smaller Rayleigh stress $\sigma_T<\sigma_C$. Thus the limiting boundary-only invisible stress $\sigma_E$ satisfies $\sigma_0<\sigma_E\le\sigma_T<\sigma_C$. For a fixed target $\sigma_T<\sigma_*<\sigma_C$, the trial forces the extreme pair at positive clearance to have budget $K_R\ge C_*/\epsilon^2$ with explicit $C_*>0$. A uniform areal density on the permitted strip has a finite budget bounded independently of sufficiently small clearance; the supplement derives an explicit sufficient density by a trace lift to the fully compatible subspace and an explicit trimming tolerance. Therefore $K_\infty^\star<K_R<\infty$ for a nonempty range of strictly positive clearances, at an attainable target. By the exact exposure criterion this implies a genuine interior exposure excess in the single-orbit regime. It is not a local polynomial gap counterexample.

The two limits of row control fail to commute: taking infinite stiffness first and then positive clearance to zero gives $\sigma_C$, whereas reversing the limits gives $\sigma_E$. More generally, $\limsup_{\epsilon\downarrow0}d_{\rm end}(\epsilon)\le\sigma_E-\sigma_0<\sigma_C-\sigma_0=\lim_{\epsilon\downarrow0}d_{\rm inv}(\epsilon)$ under the stated screens. This does not change the original fixed-positive-clearance count theorem.

Directed compatible roots for the two dimensional overlaps 20 and 40 mm lie in $[1.514999285718673951,1.514999285718673952]$ and $[1.510064687761057988,1.510064687761057989]$ MPa, respectively. Their per-sheet compatible moments with center displacement one are strictly negative. These roots are upper bounds, not exact positive-clearance invisible stresses. For the 20 mm overlap, the explicit directed strict-loss certificate applies at $\sigma_*=1.514995$ MPa for every $0<\epsilon\le10^{-67}$ mm; the huge sufficient area density and tiny sufficient clearance reflect conservative trace estimates and are not physical design values. The universal proposition is disproved, but the first actual transition for the original 5 and 10 mm clearances and the exact optimal support cardinality remain unresolved; an alternative inward pair may suffice, so strict loss does not imply that at least three rows are necessary.

### 8.10 Sharp singular-clearance law and rotational limit

The [singular-clearance supplement](../docs/SINGULAR_CLEARANCE_LAW.md) strengthens the counterexample in §8.9 to a sharp cost law at every fixed target between $\sigma_E$ and $\sigma_C$. Under the stated clamped-gap screen, define $K_E$ by nonpenetration and zero gap at both physical overlap boundaries and use the inward slope work
$$
 T_s[u]=\int_0^L (g_y(x,0)^2+g_y(x,o)^2)dx,\quad
 F_s(\kappa)=\min_{u\in K_E,G[u]=1}(B[u]+\kappa T_s[u]).
$$
Both inward slopes are nonnegative almost everywhere. The exact full-domain limit is $\lim_{\epsilon\downarrow0}F_\epsilon(\kappa/\epsilon^2)=F_s(\kappa)$ for $\kappa>0$, where $F_\epsilon$ is the two-row stress. In the lower bound, nonpenetration prevents a positive boundary gap from cancelling the inward slope in the $L^2$ Taylor identity; fixed-edge derivative traces are compact in $L^2$ for bounded $H^2$ fields. Recovery uses any fixed edge-invisible field. This is a derived rotational line penalty, not a change of the physical point-opening model. The limit is $\sigma_E$ when $\Lambda\to\infty$ but $\epsilon^2\Lambda\to0$, and $\sigma_C$ when $\epsilon^2\Lambda\to\infty$.

For $\sigma_E<\sigma<\sigma_C$ fixed, the unique root $F_s(\kappa_\star)=\sigma$ is positive and finite, and
$$
 \lim_{\epsilon\downarrow0}\epsilon^2 K_R^\star(\sigma,\epsilon)=2L\kappa_\star,\qquad
 \kappa_\star=\sup_{u\in K_E,T_s>0}\frac{(\sigma G[u]-B[u])_+}{T_s[u]} .
$$
The global budget converges to the finite positive full-overlap optimum $K_P(\sigma,0)$ (clip a strict-feasible measure into the permitted strip). Hence the relative inefficiency of the extreme pair grows as $2L\kappa_\star/[K_P(\sigma,0)\epsilon^2]$. This extends the trial lower bound to a sharp exponent with exact limiting coefficient, without requiring the odd screen. Dense repaired polynomial trials and finite contact relaxations give two-sided convergent closed-limit evaluations of the coefficient. A bilateral two-slope Schur matrix calculated from a sixteen-equation analytical transfer system gives an explicit finite upper coefficient, while the admissible moment-release trial gives a lower bound. Directed evaluations enclose $\kappa_\star$ in $[38437.75361444,476146.97891630]$ N for $o=20$ mm at 1.514995 MPa and $[39657.40494251,361937.05733770]$ N for $o=40$ mm at 1.510060 MPa. These are limiting coefficient bounds, not the exact first transition or finite-clearance estimates. The first transition at the two original clearances remains unresolved; no uniform joint load/clearance limit is asserted.

### 8.11 First loss strictly precedes the rigid-edge ceiling

Let $d_c(\epsilon)$ be the first target increment at which the two extreme rows require more stiffness than unrestricted placement, with the invisible-ceiling increment as the empty-set convention. Assume $\sigma_0<\sigma_E<\sigma_C$ under the hypotheses of §8.10. Let $u_E$ minimize the edge-zero problem with $G[u_E]=1$. Write $P_0$ for longitudinal averaging, $b_0=B[P_0u_E]$, and $c=\max_y(P_0g_E)(y)$. The nonnegative gap is nonzero by strict separation from $\sigma_C$. Its mean vanishes at both endpoints and is positive somewhere inside, so $b_0,c>0$.

Choose a rigid relative translation $r$ of unit opening. For every $\alpha\ge0$, $u_E+\alpha(c r-P_0u_E)$ has gap $g_E+\alpha(c-P_0g_E)\ge0$, with constant value $\alpha c$ at both edges. Its geometric norm stays one. Longitudinal orthogonality gives elastic energy $\sigma_E-2\alpha b_0+\alpha^2 b_0$. Every edge design of total stiffness $M$ stores $M c^2\alpha^2$ on this variation. Minimizing in $\alpha$ lowers the trial stress from $\sigma_E$ by $\Delta(M)=b_0^2/(b_0+M c^2)>0$. The fixed trial gap converges uniformly to its edge values on both approaching rows. Meanwhile the unrestricted budget reaching $\sigma_E$ tends to $M_E=K_P(\sigma_E,0)<\infty$. For each $M>M_E$ this proves strict loss at every fixed target in $(\sigma_E-\Delta(M),\sigma_E]$ for sufficiently small clearance. Consequently
$$
 \limsup_{\epsilon\downarrow0}d_c(\epsilon)
 \le \sigma_E-\sigma_0-\frac{b_0^2}{b_0+M_E c^2}
 < \sigma_E-\sigma_0 .
$$
Thus the edge ceiling cannot determine the first placement transition by the proposed equality. Its role in §8.10 is to mark the onset of the fixed-target inverse-square regime. The [first-transition proof](../docs/FIRST_LOSS_BEFORE_EDGE_CEILING.md) also gives a finite-clearance stress bound and a strictly positive margin expressed entirely through geometry and certified stress bounds. Its construction uses the relative zero-energy opening retained in §2.

### 8.12 Simultaneous connector count and clearance

Keep a fixed target $\sigma_E<\sigma<\sigma_C$, and use $K_{R,N}^\star$ for the best budget with at most $N$ points on the extreme pair. Put $n=\lfloor N/2\rfloor$ and $h=L/n$. The [joint-limit proof](../docs/JOINT_COUNT_CLEARANCE.md) gives
$$
 n\to\infty,\quad \epsilon\downarrow0,\quad
 \frac{1+\max(0,\log(h/\epsilon))}{n}\to0
 \quad\Longrightarrow\quad
 \epsilon^2K_{R,N}^\star\to 2L\kappa_\star(\sigma).
$$
The lower bound relaxes the count constraint. Equal longitudinal grids attain the upper limit. In discrete test pairings the Fourier aliases of the inward gap difference have total squared-error bound proportional to $(1+\max(0,\log(h/\epsilon)))/n$ on bounded-energy fields. Positivity then recovers the continuum inward-slope penalty. For each fixed finite count, in contrast, smooth logarithmic cutoffs around finitely many limiting edge points impose exact rigid constraints at arbitrarily small energy cost on an edge-zero trial. This gives joint paths with increasing count for which no extreme-row layout attains the target, however stiff the springs. Unrestricted transverse placement still converges to the finite budget $K_P(\sigma,0)$ along every joint path. These results establish path dependence; the finite positive limit of $\log(h/\epsilon)/n$ is treated next.

### 8.13 Logarithmic minimum count and critical-regime bounds

The [count and capacity supplement](../docs/LOGARITHMIC_COUNT_CAPACITY.md) extends the supercritical collapse to arbitrary point distributions on the extreme pair, including clustered layouts. A multiscale cutoff formed by mollifying the union of neighborhoods of the projected boundary sites gives a squared $H^2$ modification bound $C_u(1/n+n/\log(h/\epsilon))$ for smooth edge-zero trials, independent of clustering. Thus for every path with $\log(h/\epsilon)/n\to\infty$ the supremum of rigid-layout first stresses tends to $\sigma_E$. In combination with §8.12, the minimum feasible extreme-row count at fixed $\sigma_E<\sigma<\sigma_C$ obeys $N_{\min}=\Theta(\log(L/\epsilon))$.

The preliminary grid bounds in (C10) used respectively the unconstrained slope compliance and a radial gap cutoff. Their dimensionless constants $A_f=1/4+2/[(1-\nu)(3+\nu)]$ and $3/4$ differ. Both can be improved, and the improved values agree.

### 8.14 Exact critical compliance and optimal count

Assume the clamped-gap screen of §8.10. Let $n=\lfloor N/2\rfloor$, $h=L/n$, $\log(h/\epsilon)/n\to\rho\in(0,\infty)$ and $\epsilon^2 K/(2L)\to\kappa\in(0,\infty]$ for the total available stiffness $K$ on the extreme pair. Define
$$
 z=1+\nu,\qquad A=\frac14+\frac6{12-z^2},\qquad
 r=\frac{L A\rho}{\pi D_s}.
$$
The [critical-capacity theorem and proof](../docs/SHARP_CRITICAL_CAPACITY.md) give the same limiting first stress for equal grids and for the supremum over arbitrary positions, clustering, row allocations and spring stiffnesses on this pair:
$$
 \boxed{\lim F^{\rm opt}_{N,\epsilon}(K)=F_s((\kappa^{-1}+r)^{-1}).}
$$
The rigid limit uses $\kappa^{-1}=0$. The additional compliance $r$ has units of inverse force. At each physical edge one sheet ends and the other continues. To bound the sampled gap from below, subtract a convex average of the boundary trace and its positive Poisson smoothing from the sampled opening before dividing by $\epsilon$. The weight $4z/(12-z^2)$ on the smoothed part minimizes the high-frequency compliance while preserving the inequality by nonpenetration. For the matching upper bound, a common angular displacement on both sheets lowers the bending energy without changing the gap. Grouping sites in logarithmic blocks confines the cost of unresolved clusters to a vanishing error. Translation and reflection of the trial fields then bound every competing layout.

For $\sigma_E<\sigma<\sigma_C$ put $\rho_c=\pi D_s/(L A\kappa_\star(\sigma))$. Then
$$
 \boxed{\lim\frac{\epsilon^2 K^\star_{R,N}}{2L}=
 \begin{cases}
 \kappa_\star/(1-\rho/\rho_c),&0<\rho<\rho_c,\\
 +\infty,&\rho\ge\rho_c,
 \end{cases}
 \qquad
 \lim_{\epsilon\downarrow0}\frac{N_{\min}}{\log(L/\epsilon)}=\frac{2}{\rho_c}.}
$$
Strictly above $\rho_c$ even rigid layouts fail eventually. At equality the limiting rigid stress is exactly the target; the leading law leaves eventual finite feasibility there undecided. Uniform grids attain the limiting optimum with arbitrary row phases. A positive fraction of exponentially small nearest-neighbor gaps causes strict loss below the compatibility plateau. These results give no finite integer rounding guarantee.

### 8.15 Compatible moment and the high-target limit

The [rotational ceiling proof](../docs/ROTATIONAL_CEILING.md) gives a finite spectral coefficient. In any real basis of the first compatible eigenspace let $U$ be the geometric Gram matrix and $V$ the $L^2(dx)$ Gram matrix of the two per-sheet interface moment traces taken on the overlap side. Then
$$
 \mathcal C=\tfrac12\lambda_{\max}(V,U),\qquad
 F_s(k)=\sigma_C-\mathcal C/k+O(k^{-2}).
$$
The factor one half follows from the nonnegative inward slopes and the reversal of each moment under a half-period translation. For the simple even solution of §8.9 this reduces to $L M_C^2/(2G[u_C])$. If $\mathcal C>0$ then $\kappa_\star=\mathcal C/(\sigma_C-\sigma)+O(1)$ as $\sigma\uparrow\sigma_C$. In particular
$$
 \lim_{\sigma\uparrow\sigma_C}(\sigma_C-\sigma)
 \lim_{\epsilon\downarrow0}\frac{N_{\min}(\epsilon,\sigma)}{\log(L/\epsilon)}
 =\frac{2L A\mathcal C}{\pi D_s}.
$$
The count and clearance limit comes first. No fixed-positive-clearance divergence exponent follows from this expansion.

### 8.16 Fixed positive clearance and the sharp inverse cube

Fix $e=\epsilon\in(0,o/2)$ and put $I(e)=\sigma_{\rm inv}(e)$, $S(e)=-I'_+(e)$, $\Delta=I(e)-\sigma_\star$, $D=D_r=D_s/2$. The [fixed-clearance theorem](../docs/FIXED_CLEARANCE_CEILING.md) gives $\sigma_0<I(e)<\sigma_C$ and $0<S(e)<\infty$ for the geometry and material range of §2. It needs no single-mode or odd-sector screen. For total stiffness $K$, put $\ell=(2LD/K)^{1/3}$ and $c=(3/4)^{1/3}$. For both the equal continuous extreme rows and the supremum over unrestricted positive measures on the permitted strip,
$$
 F_Y(K)=I(e+c\ell)+o(\ell)=I(e)-cS(e)\ell+o(\ell).
$$
Inverting at this fixed clearance gives
$$
 \boxed{\lim_{\Delta\downarrow0}\Delta^3 K_R^\star
 =\lim_{\Delta\downarrow0}\Delta^3 K_\infty^\star
 =\tfrac32 LD S(e)^3.}
$$
This equivalence at the ceiling permits strict loss of the extreme pair at intermediate loads. Asymptotically optimal measures concentrate a fraction tending to one within distance $\eta\ell$ of the cuts for every fixed $\eta>0$.

The mechanical origin is a slope release. A rigid interior zero of a nonnegative gap also has zero slope. At each cut let $s$ point into the outer clearance and let $m$ be the outer curvature of the rigid gap in the strong averaged sense of (FZ4). With $G=1$, $S$ is the maximum of $D\sum_i\|m_i\|_2^2$ over the rigid minimizing fields. Identity (FZ7) evaluates this quantity by a bulk integral. On the central side set the opening scale to $\ell^2$ and the length scale to $\ell$. With $a=6^{1/3}$ the exact cell is
$$
 \min_{H\in H^2(0,a),\ H\ge0}
 \left\{\int_0^a H''{}^2\,dr+H(0)^2+2m H'(0)\right\}
 =-c m^2,\qquad H_m(r)=\frac{m}{6a}(a-r)^3 .
$$
The remainder after subtracting the minimum is the squared curvature and endpoint error plus $2mH(a)/a$. Since this profile is largest at the cut, the recovery trial also bounds designs with interior sites. The supplement proves the trace, moving-cut identity, lower bound on the full fields and recovery, and gives a finite-matrix closed-limit evaluation of the rigid input.

### 8.17 Prescribed density and change of exponent

If instead the stiffness is spread uniformly over the permitted area, the exact leading budget becomes
$$
 \boxed{K_{\rm area}^\star\sim L(o-2e)D
 \left(\frac{\sqrt2\tanh(\pi/2)\,S(e)}{\Delta}\right)^4 .}
$$
More generally a prescribed longitudinally uniform density proportional near both cuts to the same power $\alpha>-1$ of distance from the nearest cut, with equal leading amplitudes, gives exponent $4+\alpha$. The [weighted layer equation](../docs/FIXED_CLEARANCE_CEILING.md) gives its coefficient by a convergent Volterra series and a scalar root. These are different constraints on purchased stiffness. No change to the prestress or contact model is involved.

### 8.18 Finite counts close to the fixed-clearance ceiling

Let $N_f(\Delta)$ be the least count admitting a finite feasible budget on the permitted strip. The [discrete proof](../docs/FIXED_CLEARANCE_COUNT.md) gives
$$
 N_f(\Delta)=\Theta(LS/\Delta),\qquad
 \boxed{\frac{K_N^\star}{K_\infty^\star}\to1
 \quad\Longleftrightarrow\quad \frac{N\Delta}{LS}\to\infty.}
$$
The same statements hold on the extreme pair. A periodic trace sampling estimate proves sufficiency on equal grids. Empty longitudinal intervals allow nonnegative gap perturbations with zero additional work at every sample. They give strict loss whenever the number of points per layer length stays bounded. The next two sections give the finite-ratio coefficient by a matrix limit and derive the dense expansion.

### 8.19 The count and stiffness transition at fixed clearance

Set $d=2L/N$ **in §§8.19–8.20 only**, so $d$ denotes the nominal spacing and not a stress increment. Let $w=Kd^3/(2LD_r)$ and $\lambda=\Delta/(Sd)$. For either placement class $Y=P$ (the whole permitted strip) or $Y=R$ (the two extreme rows), let $F_{N,Y}$ be the supremum of the first stress at budget $K$ with at most $N$ points. For sequences with $w$ tending to a positive finite value $w_0$ or infinity, the [finite-ratio theorem](../docs/FINITE_RATIO_CAPACITY.md) gives
$$
 \boxed{\frac{I-F_{N,Y}(K)}{Sd}\to C_Y(w_0),\qquad
 \frac{\Delta N_{f,Y}(\Delta)}{2LS}\to C_Y(\infty).}
$$
The second limit takes $\Delta\downarrow0$. The functions $C_P\le C_R$ are strictly decreasing and continuous at positive finite budgets. For $\lambda\to\lambda_0>C_Y(\infty)$ the scaled inverse budget tends to $C_Y^{-1}(\lambda_0)$. At or below that threshold it diverges, and strictly below it even rigid sites eventually fail. Both rigid constants satisfy
$$
 \frac{539}{130784}\le C_Y(\infty)<(3H_I/4)^{1/3}.
$$

To see the origin of the coefficient, rescale distance into the permitted strip by $d$ and gap by $d^2$. At unit rigid curvature the exterior base opening becomes $Q(y)=y_-^2/2$. For a periodic pattern of period $T$, point weights $b_i=k_i d^2/D_r$, and correction $v$, the release per length is the supremum of
$$
 -2\langle v_y(\cdot,0)\rangle_T
 -T^{-1}\int |D^2v|^2-T^{-1}\sum_i b_i v_i^2,
 \qquad Q+v\ge0 .
$$
The integral covers the whole periodic cylinder. The correction can bend on both sides. Take the infimum over periods and patterns with count per length at most one and stiffness per length at most $w$. Repeated patterns attain the limiting infimum by approximation. In the converse direction a single long period containing both projected rows accommodates unequal weights, counts and clusters. The proof uses auxiliary sites of vanishing density to control the joins. A nested Gram-matrix construction eliminates the unknown obstacle field from the evaluation rule. This is a convergent limit, not an elementary formula for the minimizing pattern.

### 8.20 The same interior compliance at both ends of the load range

Let $c=(3/4)^{1/3}$, $s=w^{-1}$, $B=\pi s^{1/3}/16$. For $B\ge4$, a [bounded interpolation and cutoff argument](../docs/DENSE_CEILING_CORRECTION.md) gives, for either class,
$$
 0<s+H_I-\left(\frac{C_Y(w)}{c}\right)^3
 \le \frac{(B^2+2B+2)e^{-B}}{32\pi^3(1-e^{-B})}.
$$
The upper estimate on release uses the exact Fourier compliance of one uniform cut grid. For the lower estimate an integral of finite Blaschke products produces a bounded zero-mean interpolant equal to one at every projected site. Truncating the integral supplies precisely the additional low-frequency energy allowance needed to cut the field off before it violates nonpenetration. The error is smaller than every algebraic power of $w$ as $w\downarrow0$. The equality obtained by dropping the error is not an exact identity at finite density.

For unrestricted placement this yields
$$
 \boxed{\lim_{\lambda\to\infty}
 \lim_{\substack{N\to\infty\\\Delta=2LS\lambda/N}}
 \frac{D_r N^3(K_N^\star-K_\infty^\star)}
 {4L^2(K_\infty^\star)^2}
 =\frac{\zeta(3)}{16\pi^3}.}
$$
The same limit holds for the restricted pair with its own continuous benchmark. Equation (7) gives this constant at fixed target near onset. Here the inner limit approaches the rigid ceiling at fixed scaled count, and only the outer limit makes the grid dense relative to the contact layer. Neither argument establishes a uniform remainder over all intervening stresses. The following result fixes an arbitrary intermediate target first.

### 8.21 Discreteness at every fixed attainable target

Return to fixed $e=\epsilon>0$ and $\sigma_0<\sigma_\star<I(e)$. No contact-free observation band, strict exposure or single-orbit hypothesis is imposed in the [fixed-target theorem](../docs/ALL_TARGET_DISCRETENESS.md). The continuous minimizing measure is unique, including among longitudinally nonuniform competitors. Write
$$
 d\mu_*=\frac{dx}{L}\,d\beta(y),\qquad
 \beta=\sum_i b_i\delta_{y_i}+f(y)\,dy,\qquad
 A=\sum_i\sqrt{b_i}<\infty .
$$
The masses $b_i$ are the total stiffnesses of distinct rows. There is no singular continuous part, and $f$ is bounded. For free transverse placement,
$$
 \boxed{
 \begin{aligned}
 f=0\ \text{a.e.}:\quad&
 K_N^\star-K_\infty^\star
 =\frac{H_I L^2 A^4}{D_r N^3}+o(N^{-3}),\\
 \int f>0:\quad&
 K_N^\star-K_\infty^\star=\frac{\mathcal Q_2 L}{D_r N^2}\left(\int_P f^{2/3}\,dy\right)^3+o(N^{-2}).
 \end{aligned}}
$$
In the row case the limiting count distribution gives fraction $\sqrt{b_i}/A$ to each row, understood by weak convergence when levels accumulate. The equal-pair coefficient of (7) follows for two reflected rows, even after an inward shift or contact at either row. If only the extreme pair is permitted, use its own continuous budget: its equal-pair coefficient is valid throughout the open attainable interval. The [sharp area proof](../docs/SHARP_AREA_DISCRETENESS.md) supplies the second coefficient. The occurrence of an area interval in the reference examples is not assumed.

### 8.22 Why the coefficient survives contact

For each continuous critical field with gap $g$, a relative perturbation $gq$ preserves the cone for either sign of a sufficiently small amplitude. At contact the perturbation vanishes. Averaging over the critical mixture of §8.7 gives both a measure-discrepancy bound and uniqueness. For $n$ sites in a band, project their dimensionless coordinates $(\theta,z)$ to $\theta+tz$ for each real $t$. Interpolate the projected points with zero longitudinal mean by the finite Blaschke construction and average with weight $2/[\pi(1+t^2)^2]$. The resulting physical function is one at every actual site, bounded by eight, and has squared Hessian integral at most $n^3/(H_I L^2)$. Thus bandwise testing recovers the sharp coefficient without a transverse transport estimate.

For the matching construction, the [contact regularity proof](../docs/CONTACT_TRACE_REGULARITY.md) shows that Fourier coefficients of the squared gap on interior rows decay uniformly as $O((1+|j|)^{-5})$. The pressure source in a fourth derivative of the averaged exposure cancels through $g\,p=0$. The remaining regular part has bounded variation. On gaps between active levels, cubic Hermite testing then bounds the square roots of the row masses by a summable sequence. The recovery uses uniform grids on large atoms, positive moment quadrature on small residual masses and a complementary-energy estimate for all admissible fields. A positive density forces the slower lower rate by empty two-dimensional cells.

### 8.23 Clearance sensitivity and changes of support

Let $K(e,\sigma)$ denote the optimum for the entire permitted interval. Tightening $e_1$ to $e_2>e_1$ leaves the budget unchanged exactly when the old stiffness support lies in $[e_2,o-e_2]$. In this case the complete continuous measure stays the same. Write $b_\partial$ for the sum of the two endpoint masses and $(\psi,M)$ for the exposure of a normalized critical mixture and its maximum. With a unique such exposure, the two sensitivities are
$$
 \frac{\partial K}{\partial\sigma}=\frac1M,\qquad
 \frac{\partial K}{\partial e}=-\frac{b_\partial\psi'(e)}{M}.
$$
At ties [equation U14](../docs/ALL_TARGET_DISCRETENESS.md) maximizes the directional expression over supporting mixtures. A zero derivative alone does not imply invariance over a finite change. The same supplement gives a nested finite linear-program rule for the continuous input and the square-root sum. No uniform count remainder across coalescing rows follows from these formulas.

### 8.24 Formation and persistence of an area band

Write $[\,\cdot\,]$ for the longitudinal and critical-mixture average of §8.23. Put $\psi=[g^2]$, $M=\max_P\psi$, $P=[e,o-e]$. On the open permitted interval define
$$
 R(y)=\frac{D_r L}{2M}
 \left[6g_{yy}^2+8g_y g_{yyy}+4g_x g_{xyy}-2g_{xx}^2+
 \frac{\sigma_\star t}{D_r}g_x^2\right].
$$
These are Fourier pairings as specified in the [formation theorem](../docs/AREA_FORMATION.md). The combined residual has a continuous interior representative even at an atom. Twice applying the contact cancellation, first with $g$ and then with $g_y$, gives
$$
 \frac{D_rL}{2M}\psi''''=R\,dy-d\beta,\qquad
 f=R\,1_{\{\psi=M\}}\quad\text{a.e.}
$$
For each supporting mixture, there is a nonzero area part **if and only if** two distinct interior maximizing levels lie in the same connected component of $\{R>0\}$. Between them $\psi=M$ and $d\beta=R\,dy$ with no intervening atoms. Indeed a gap between the levels would have $h=\psi-M<0$, $h=h'=0$ at both ends and $\int(h'')^2=(2M/(D_rL))\int hR<0$. An isolated maximum or a plateau with zero residual does not suffice.

The density, extended by zero, varies continuously in $L^1$ with target stress and clearance in the strict attainable region. Consequently positive area is an open condition and its coefficient tends continuously to zero on approaching a zero-area design. A second test in the model inputs alone uses the finite LP measures of (U12), convolved with the unit-mass tent of width parameter $h$. Integrate their $2/3$ power, take the LP limit first and then $h\downarrow0$. The result is $\int f^{2/3}$. The [two-sided certificates](../docs/AREA_CERTIFICATES.md) control broadening of atomic rows and give a sufficient test that eventually detects every positive area input. A finite unresolved interval containing zero is inconclusive.

### 8.25 Sharp area coefficient and count allocation

Put $\rho=f/L$ in the overlap coordinates and $J=\int_{\mathcal P}\rho^{2/3}\,dx\,dy$. If $J>0$, every sequence attaining the leading coefficient satisfies
$$
 \boxed{\frac1N\sum_{i}\delta_{(x_i,y_i)}
 \rightharpoonup \frac{\rho^{2/3}}{J}\,dx\,dy,\qquad
 \lim N^2(K_N^\star-K_\infty^\star)=\frac{\mathcal Q_2}{D_r}J^3.}
$$
The counting limit and the purchased stiffness limit are different. An atomic row in a mixed design can retain finite stiffness while receiving a vanishing fraction of sites. The [lower bound](../docs/SHARP_AREA_DISCRETENESS.md) tests multiplicative gap perturbations on disjoint squares in positive bands. Their leading cost is the clamped quadrature error against the squared Hessian norm. A square of side $l$, density $\rho_0$ and count $n$ costs asymptotically $\mathcal Q_2\rho_0^2 l^6/(D_r n^2)$. Hölder's inequality gives the allocation and its equality condition.

For recovery, repeat finite periodic patterns with density matched to smooth inner approximations of the bands. A zero-mean periodic tensor controls the high-frequency complementary energy, and a positive stiffness correction at the same sites pays it. The direct work error is of smaller order by the squared-gap estimates of §8.22. The remaining density and all row masses can be represented within a reserve fraction of the count, sent to zero after the fixed-band limit. These arguments fix the target before taking $N\to\infty$.

### 8.26 Universal planar factor

For positive weights summing to one and $j$ points on the unit square torus, put
$$
 \mathcal Q_2=\inf_{j,a,z}\ j^2\sum_{k\in\mathbb Z^2\setminus\{0\}}
 \frac{|\sum_i a_i e^{-2\pi i k\cdot z_i}|^2}{(2\pi|k|)^4}.
$$
The [planar constant proof](../docs/PLANAR_CUBATURE_CONSTANT.md) shows that the same constant is the large-count limit for clamped square tests with unrestricted total positive mass. Finite polynomial tests on those squares give lower certificates. Rational periodic rules with Fourier tails give upper certificates. Equation (P7) turns the bounds into a converging scalar series with a specified truncation error. A separate explicit comparison using the periodic heat kernel and triangular reciprocal lattices gives
$$
 0.003517<\mathcal Q_2<0.003712 .
$$
The independent bounds above can be replaced by an exact special value using [the sharp Gaussian minorant theorem of OpenAI, Theorem 1.2](https://github.com/openai/math/tree/main/preprints/An-atomic-certificate-for-triangular-lattice-universal-optimality-September-26-2026). The following step accounts for the free stiffness of each connector. Compare the periodic heat sum, including self interactions, to a triangular lattice of cell area $v=\sum a_i^2$. The diagonal difference between the heat kernel and its minorant is weighted by exactly $v$. All other differences are nonnegative. The Fourier transform of the minorant is nonnegative and vanishes at the nonzero reciprocal lattice points of the comparison lattice. Thus the zero frequency plus the diagonal difference gives its exact triangular heat sum multiplied by $v$. Subtracting the common background and integrating against $s\,ds$ in heat time gives [P8–P10](../docs/PLANAR_CUBATURE_CONSTANT.md):
$$
 E\ge v^2\mathcal Q_2,\qquad
 \mathcal Q_2=\frac{3L(2,\chi_{-3})}{64\pi^2}
 =\frac{\psi_1(1/3)-\psi_1(2/3)}{192\pi^2}
 =0.0037107414964353046\ldots .
$$
Here $E$ is the Fourier sum before multiplication by $j^2$, $L(2,\chi_{-3})$ is the Dirichlet value for the nontrivial character modulo three and $\psi_1$ denotes trigamma. The triangular limit is optimal against arbitrary positive rules. No finite square-periodic rule attains it. The special value fixes the universal part of the coefficient. The structural factor still depends on the optimal measure.

### 8.27 Local arrangement and individual stiffness

Assume a nonzero area part and attainment of the leading coefficient along a sequence. Put $J=\int\rho^{2/3}\,dA$ and $p=\rho^{2/3}/J$ on the open positive bands $\Omega$. At a site $z_i$ sampled uniformly by count, with nearest distance $s_i$ and stiffness $k_i$, one has in probability
$$
 k_i\sim\frac{J\rho(z_i)^{1/3}}{N},\qquad
 s_i\sim\sqrt{\frac{2}{\sqrt3\,Np(z_i)}} .
$$
In units of $1/\sqrt{Np(z_i)}$ the local configuration tends to a triangular lattice up to rotation. In particular, there are six neighbors in the first shell in the limit. [P11–P12](../docs/PLANAR_CUBATURE_CONSTANT.md) recover the shells from the heat sums and transfer through the clamped boundary. [D7](../docs/SHARP_AREA_DISCRETENESS.md) uses equality in the full-field lower bound to localize this conclusion. It allows exceptional sites, including a vanishing count fraction carrying finite row mass, and gives no single global orientation.

### 8.28 Equal spring stiffness as a design constraint

When all installed springs have the same stiffness, their count distribution must reproduce the stiffness distribution if the budget converges to the continuous minimum $K$. The local lower bound then gives an inverse-square coefficient at least $\mathcal Q_2 K^2|\Omega|/D_r$ for positive area, strictly greater than the unrestricted value for a mixed design or a nonconstant positive density. For rows alone the inverse-cube lower coefficient becomes at least $\zeta(3)L^2K^3\sum_i b_i^{-1}/(16\pi^3D_r)$. This diverges for infinitely many rows. [D8](../docs/SHARP_AREA_DISCRETENESS.md) gives the hypotheses and proof. These constrained lower bounds do not imply matching constructions in general.

### 8.29 What remains at the extreme rows near the ceiling

Fix positive clearance and let $\Delta=I(e)-\sigma_\star\downarrow0$, $K=K_\infty^\star$, $\ell=(2LD_r/K)^{1/3}$, $a=6^{1/3}$ and $S=-I'_+(e)$. Concentration of a measure near the cuts leaves open whether it actually charges either cut. For the unrestricted optimizer the stronger conclusion is
$$
 \beta(\{e\})=\beta(\{o-e\})\sim K/2,\qquad
 \operatorname{supp}\beta\cap\{0<\operatorname{dist}(y,\partial P)\le R\ell\}
 =\varnothing
$$
eventually for each fixed $R>0$, with $P=[e,o-e]$. In particular any residual area component has mass $o(K)$ and retreats beyond every fixed multiple of this length.

For a reflection-averaged critical mixture with $G=1$, compare the mean work of the optimal measure and the extreme uniform rows of the same mass. The row Rayleigh excess over their own first stress is nonnegative and has expectation $o(\ell)$ by §8.16. Equality in the layer bound fixes the curvature and the cut value. Where the limiting curvature vanishes, nonpenetration on the outer side also eliminates a possible affine rise on the inner side. The resulting exposure satisfies
$$
 \frac{\psi(e+\ell r)}{\ell^4}\ \longrightarrow\
 \frac{S}{2LD_r}\left(\frac{(a-r)_+^3}{6a}\right)^2
 \quad\text{in }C^1([0,R]).
$$
Its strictly negative initial derivative and strict drop thereafter exclude every off-cut support point in the stated collar. With §8.23, the same estimate gives $\Delta K'(\alpha,\tau)/(3K)\to\tau+\alpha S$ for fixed increments of clearance and stress. The strong convergence and control of exceptional fields in the mixture are proved in [A21–A23](../docs/AREA_FORMATION.md).

### 8.30 A whole-interval question for the two geometries

Section 8.41 enlarges the two intervals on which the area statistic is known to vanish.

For $(o,e)=(20,5)$ and $(40,10)$ mm the strict exposures in §§8.4–8.5 and uniqueness exclude an area component for $0<\sigma_\star-\sigma_0\le10^{-6}$ MPa. For a test over **all** strict loads set $w=o-2e$, choose any reference stiffness $k_0>0$ and use
$$
 \mathcal I_e=\sup_{\sigma_0<\sigma_\star<I(e)}
 \frac{k_0(\int_P f^{2/3}\,dy)^3}{w(k_0+K)^3}.
$$
This is dimensionless and between zero and $4/27$. A positive value is equivalent to an area band at some attainable stress. The bound $k_0 K^2/(k_0+K)^3$ controls both tails. On each compact intermediate interval the density is locally Hölder in $L^1$ with exponent $1/10$ in budget (improved to $1/6$ below), and [C16–C17](../docs/AREA_CERTIFICATES.md) give converging two-sided bounds including changes of support. The sign of this statistic beyond the certified exclusions is unresolved for both geometries.

For comparison, [H12–H17](../docs/UNIFORM_GRAPH_PLATES.md) give full-width bilateral families with free edges for which positive area is **forced**, including a uniform-compression family with positive Poisson ratios and compulsory rows. Those constructions rely on signed variations and a different geometry. They cannot establish the sign of $\mathcal I_e$ in the unilateral problem.

### 8.31 Separating area stiffness from rows under simultaneous changes of load and clearance

Let $m_h$ be the convolution of the optimal transverse measure with the unit-mass tent of half-width $h$. Use the common density bound $U$ on a compact strict parameter rectangle. The estimate
$$
 d_h(y)=\min\{U,m_h(y-3h),m_h(y),m_h(y+3h)\}
$$
has $L^1$ error at most $h(8V_f+12V+8U)$ with the variation bounds of [C13](../docs/AREA_CERTIFICATES.md). A window containing a row next to a long inactive gap has a shifted companion inside the gap. The remaining nonexceptional atoms cost only $O(h)$ by the cubic Hermite estimates on short gaps. Consequently the two-sided bias in $\int d_h^{2/3}$ is $O(h^{2/3})$. For the sum $r$ of absolute clearance and stress changes in fixed normalized units, [C18–C19](../docs/AREA_CERTIFICATES.md) give
$$
 \|f_2-f_1\|_1=O(r^{1/6}),\quad
 \left|\int f_2^{2/3}-\int f_1^{2/3}\right|=O(r^{1/9}).
$$
In particular the coefficient of the inverse-square law emerging from a row-only point is $O(r^{1/3})$. The estimate concerns the coefficient after the fixed-target count limit. It supplies no joint finite-count expansion.

### 8.32 Strict curvature, a gap-controlled inverse and support changes

For the extreme rows or the whole strip, any normalized supporting maximum $M$ at stress $\sigma$ satisfies
$$
 M(K(\sigma')-K(\sigma))\ge\sigma'-\sigma+c(\sigma'-\sigma)^2,\qquad c>0 .
$$
The [proof of A28–A31](../docs/ALL_LOAD_PLACEMENT.md) perturbs critical fields by fully compatible variations. If all their geometric cross terms vanished, only a clamped antisymmetric gap could carry longitudinal work, at a load above the compatible ceiling. Under the strict symmetry screen of §8.8, satisfied by both examples, $K$ has locally Lipschitz first derivatives in stress and clearance. In particular $M=1/K_\sigma$ decreases strictly. In fixed transported coordinates strong convexity on the normalized carrier slice gives Lipschitz field dependence even through changes of the active support. Consequently [C20](../docs/AREA_CERTIFICATES.md) improves the respective exponents in §8.31 to $1/3$, $2/9$ and $2/3$ under the screen.

For $G=1$ let $D_Y(r)$ be the difference between the rigid ceiling and the least bending energy attainable with mean squared gap at most $r$ at every allowed transverse level. For both examples near $r=0$,
$$
 D_Y(r)\sim \frac43\left(\frac{9LD_rS(e)^3}{2}\right)^{1/4}r^{1/4}.
$$
This equivalent form of the rigid-limit law holds for both allowed sets. Equality of their leading terms does not decide the sign of the area statistic in §8.30.

### 8.33 How much stiffness can remain in the interior?

Use the longitudinal and supporting average of §8.24, writing it as $[\,\cdot\,]$. The quantity $Z=2[g_y^2]+[g_x^2]-\psi''/2$ is convex on the open permitted interval. Its curvature measure satisfies
$$
 Z''=[g_{yy}^2+2g_{xy}^2+g_{xx}^2-\sigma t\,g_x^2/(2D_r)]\,dy+
 M\,d\beta/(D_r L).
$$
A compact cutoff gives an explicit upper bound $C D_r L/h^3$ on all stiffness at transverse distance at least $h$ from both cuts, independent of the total budget. Combining this estimate with exact cut occupation in §8.29 gives $C_2=o((I(e)-\sigma)^{-5})$ for the fixed-target inverse-square coefficient. See [A24–A27](../docs/AREA_FORMATION.md) for constants, the plateau curvature test and the order of limits.

### 8.34 Contact checks and physical connectors have different costs

Impose nonpenetration only at $m$ chosen points but retain the complete displacement space and arbitrary positive connector measures. Write $K_m^{\rm check}$ for the best budget over the check locations as well. With $J_c$ the integral of the supporting mean gap against the optimal transverse mass, [U15–U17](../docs/ALL_TARGET_DISCRETENESS.md) give
$$
 \liminf_{m\to\infty}m^3(K_m^{\rm check}-K)
 \ge\frac{H_I L^2 J_c^2}{D_r M}>0,\qquad
 K_m^{\rm check}-K=O((1+\log m)/m).
$$
Every finite point-check set raises the continuous optimum strictly. The lower proof interpolates the checks with a phase-dependent admissible perturbation. The upper proof repairs a sampled minimizing field using its bounded reaction measure and free-edge Fourier estimates. These bounds do not determine the sharp contact-check exponent. In particular the count $m$ cannot automatically be identified with the number $N$ of installed springs. Restricting the trial displacement space at the same time could change the sign of the error.

### 8.35 Sharp cost for edge contact intervals

Fix positive clearance and then a sufficiently small positive load increment under the strict onset and odd stability screens of [the joint theorem](../docs/SHARP_CONTACT_SAMPLING.md). Keep the load fixed as both counts grow. Normalize pressure by $Q_{\mu_*}(u,v)=\sum_i\int p_i C_i v\,dx$ on the physical edges, with $C_i$ the edge gap and $M$ the maximum mean-square exposure of the same field. At a tip a distance $z$ inside contact, $p_i\sim A z^{-1/2}$. The fixed-load density and a convergent inversion with a tail bound follow from [P18–P20](../docs/CONTACT_PATCH.md). Set
$$
 B_i=\sum_{\text{tips of edge }i}A^2,\qquad
 C_Z=\frac{2\zeta(3)L^3}{(2\pi)^3 D_s M}
 \left[\frac{2}{(1-\nu)(3+\nu)}+\frac14\right]
 \left(\sum_i B_i^{1/4}\right)^4 .
$$
The two terms in brackets represent the terminating sheet and the continuing sheet. For row masses $b_j$, [U18–U23](../docs/SHARP_CONTACT_SAMPLING.md) give
$$
 K_{N,m}^{\rm check}-K=
 \frac{\zeta(3)L^2(\sum_j\sqrt{b_j})^4}{16\pi^3D_r N^3}
 +C_Z\frac{\log m}{m^3}+o(N^{-3}+m^{-3}\log m).
$$
With unrestricted stiffness measures only the check term remains. Optimal check fractions are proportional to $B_i^{1/4}$ when their cost has positive leading share. The logarithm comes from integrating the squared pressure down to the grid scale. Distinct transverse locations decouple at high longitudinal frequencies. The proof uses arbitrary positions in the lower bound and positive nodal pressure rules inside the actual contact intervals in the upper bound.

### 8.36 When the contact patch shrinks as counts increase

The fixed-load law of §8.35 has a nonuniform logarithm. Keep clearance fixed on the same symmetric branch and let $d=\sigma-\sigma_0\downarrow0$ as $m,N\to\infty$. Let $W$ be the width of one pressure interval, $P$ its reaction mass and $A_F$ the sum of the two trace compliances after removing the inverse cube of physical frequency. Put
$$
 r=mW/L,\qquad
 \mathcal F(r)=
 \begin{cases}1+\log(1/r),&r\le1,\\
 (1+\log r)/r,&r\ge1 .
 \end{cases}
$$
With $X=C_N(d)/N^3$ the physical row term in §8.35 and $Y=A_F P^2(L/m)^2\mathcal F(r)/M$, [U24–U28](../docs/SHARP_CONTACT_SAMPLING.md) give
$$
 (1-o(1))X+cY\le K_{N,m}^{\rm check}-K\le(1+o(1))X+CY
$$
for fixed positive comparison constants. For $r\to\infty$ the excess equals
$$
 X+C_Z(d)m^{-3}\log r+o(X+Y).
$$
The necessary and sufficient condition for preserving the leading physical coefficient is therefore
$$
 \frac{N^3}{m^2}\mathcal F(mW/L)\to0.
$$
For example if $d\log m\to0$ this requires $m\sqrt{d/\sigma_0}/N^{3/2}\to\infty$. A count comparable to $L/W$ lies in the transition region. There the check cost alone is of order $d^2/m^2$ in fixed units. Section 8.37 identifies the multiplier at every fixed positive limiting ratio.

The mechanism can also be read directly in the continuous edge displacement. At longitudinal distance $z$ outside a tip, as $z,d\downarrow0$ jointly, put $x=1+2z/W$. Then [U26a](../docs/SHARP_CONTACT_SAMPLING.md) gives
$$
 g\sim\frac{A_F P W^2}{16\pi}
 \left[(2x^2+1)\operatorname{arcosh}x-3x\sqrt{x^2-1}\right].
$$
The bracket produces a $z^{5/2}$ opening law close to the tip and a quadratic times a logarithm on scales large compared with $W$. The proof uses the full two-sheet pressure solution, retaining both relative affine degrees of freedom.

### 8.37 Sharp transition coefficient and optimal staggering

Section 8.39 extends the elementary range below and includes the odd-mode correction for sparse checks.

For $r=mW/L\to r_0\in(0,\infty)$ in §8.36, [U29–U39](../docs/FINITE_PITCH_CONTACT.md) give
$$
 K_{N,m}^{\rm check}-K
 =X+\frac{\kappa P^2}{M}(L/m)^2\mathcal C(r_0)
 +o\left(X+\frac{\kappa P^2}{M}(L/m)^2\right),
 \qquad \kappa=A_F/\pi.
$$
The coefficient has a one-dimensional formula with converging bounds. On either edge the normalized rule has mass one and mean at the translated patch center. Its cost is $r_0^2/16$ plus its pair energy for the kernel $x^2(\log(4|x|/r_0)-3/2)/2$. The two edges see a common phase. For a range of ratios one obtains the elementary optimum
$$
 \mathcal C(r_0)=r_0^2/8+\tfrac32(\log(8/r_0)-3/2),
 \qquad 0<r_0\le8\exp(-7/2).
$$
Equal pitch $2L/m$ with a half-pitch offset after aligning the two contact centers attains this limit, with integer rounding as needed. This is an arrangement of checks. Physical connectors stay strictly inside. U39 also covers $r\to0$ when $\log(1/r)=o(\log m)$.

### 8.38 Contact coverage and the all-target price

At every fixed strictly attainable target under A1, the least checked price converges to $K$ precisely when every point of the translated reaction support is approached uniformly by checks, allowing unrestricted springs or an increasing count tending to infinity. For the best $m$ checks and budget $K$, let $s_{N,m}(K)$ be the greatest attainable sampled critical stress as a supremum. With $G=1$ the leading price excess is
$$
 K_{N,m}^{\rm check}-K\sim K'(\sigma)\,[\sigma-s_{N,m}(K)] .
$$
[U40–U42](../docs/ALL_TARGET_DISCRETENESS.md) prove the conversion using the limiting checked cone even when the spring support changes. [G35–G38](../docs/GENERAL_SPECTRAL_CONTROL.md) reduce a finite checked design to a spectral matrix test at arbitrary loads. The general assembly assumptions alone admit different count exponents as the dimension of the unstable space changes.

For the separate question of a positive area band, [A32–A34](../docs/AREA_FORMATION.md) give a transverse conservation law. It allows the residual test in §8.24 to be evaluated using derivatives through order two and an integrated constant. The sign for either reference geometry is still undetermined.

### 8.39 The sparse limit and a formula joining all pitch ratios

Under the symmetric onset hypotheses of §§8.36–8.37 set $h=L/m$, $Z=\kappa P^2 h^2$, $r=W/h$ and
$$
 \gamma=\frac{\Sigma_0^2}{\Sigma_\epsilon^2-\mathfrak b},\qquad
 J_+=\max(0,\log(1/r)).
$$
The odd free carrier is strictly stable for each small positive $d$, but its inverse work grows like $1/d$. If $r\to0$, a first-moment error excites this sine with opposite signs on the two edges. Higher harmonics add a logarithmic slope compliance. Accounting for both gives the joint equivalent
$$
 \begin{aligned}
 K_{N,m}^{\rm check}-K
 &=X+\frac ZM\left\{\mathcal C(r)-
 \frac{J_+^2}{2[(1+2\gamma)\log m+2\gamma J_+]}\right\}
 +o\left(X+\frac ZM\mathcal F(r)\right).
 \end{aligned}
$$
Here $X$ is the physical spring term of §8.36. For $r\to0$, $d\log m\to t<A$ the check coefficient in units $ZJ_+/M$ tends to $3/2-(A-t)/(2(t+2\gamma A))$. The correction vanishes as $t\uparrow A$. Equal pitch and a half-pitch shift after patch alignment still attain this limit, with opposite pressure-centroid shifts clipped at the bracketing sites. The lower bound pairs the midpoints of the two gaps containing a common auxiliary coordinate. Their difference has zero mean on blocks with common endpoints, canceling linear work from a nonuniform spring purchase.

[U43–U48 and U51–U55](../docs/FINITE_PITCH_CONTACT.md) prove this result, extend the elementary interval of §8.37 to $r\le8\exp(-19/10)$, and give an absolutely convergent series for every fixed $r>0$ with an explicit truncation error. For large ratios $\mathcal C(r)\sim 8\zeta(3)\log r/(\pi^4 r)$. The series uses finite lists which can be very large. It does not specify a single optimal pattern in the whole intermediate region.

The elementary answer includes $r=1$. It cannot continue unchanged for all larger ratios. Put $a=\log(r/8)+3/2$, $b=\log 2$. For $b/2<a\le b$ the exact price on the staggered grids is below that continuation by $2(a-b/2)^2/b$. Each pressure rule needs at most the nearest node and its two neighbors. In pitch units, for a center at $0\le t\le1/2$ relative to the nearest node after reflection, put $w=\max(t,a/(2b))$. The three weights in order are $((w-t)/2,1-w,(w+t)/2)$. U54 proves optimality against the entire grid, and U55 gives strict failure of the continued expression for **every** $r>8\sqrt2\exp(-3/2)$, including $a>b$. Before the further improvement in §8.44, these arguments confine the endpoint of validity between $8\exp(-19/10)$ and $8\sqrt2\exp(-3/2)$.

### 8.40 Contact reactions beyond separated inverse-square-root tips

Under A1 at fixed target the direct deficit in §8.38 is asymptotic to the optimal error in reproducing translated reactions on the checks, including work against the actual gap. Specifically, with $E$ the carrier complement, $T=S_\mu-S_{\mu_*}$ and $p_\theta$ the translated true reaction, the phase cost when $Q_\mu|_E$ is coercive is
$$
 \min_{\omega\ge0,\ \operatorname{supp}\omega\subset Z}
 \left\{\|C^*(p_\theta-\omega)+T(u_\theta,\cdot)\|_{(E,Q_\mu)'}^2+
 2\int g_\theta\,d\omega\right\}-T[u_\theta].
$$
Take the worst phase, then minimize at the continuous budget as in [U49](../docs/ALL_TARGET_DISCRETENESS.md), which also retains any invisible tilt. This fixed-load expression permits arbitrary reaction supports.

For square-integrable nonzero pressures $p_i$ on finitely many separated horizontal lines away from the spring rows, under U50's gap and slope hypotheses, the additional leading cost of checking contact is
$$
 \frac{L^3}{Mm^3}\left(\sum_i (H_i\|p_i\|_2^2)^{1/4}\right)^4 .
$$
Here $H_i=H_e$ on a physical edge and $H_i=H_I/D_r$ on an interior line. The formula permits irregular closed pressure supports on the lines. The logarithm of §8.35 is absent because the squared pressures are integrable. For general assemblies even a single negative direction can admit arbitrary algebraic exponents greater than one, logarithmic corrections or geometric decay [G45](../docs/GENERAL_SPECTRAL_CONTROL.md).

### 8.41 Larger certified intervals of purely atomic design

Section 8.42 sharpens both intervals below and gives an independent upper bound on the admissible load.

For the two reference members the following are sufficient ranges for unique optimality of the extreme row pair on the entire permitted strip.

| Overlap and clearance (mm) | Certified positive stress increment (MPa) |
|---|---:|
| $(20,5)$ | $0<d\le0.01635$ |
| $(40,10)$ | $0<d\le0.01065$ |

The proof bounds the slope of the fundamental gap by a Neumann kernel on the stable derivative space. All remaining harmonics are estimated together by the $L^2$ norm of their departure from the chord joining the two rows. They share a single energy budget with the fundamental correction. A lower bound on the required stiffness further limits the row opening. [F13](../docs/FINITE_LOAD_PLACEMENT.md) gives the inequalities and [the exact rational enclosure](../verification/analytical_validation/chord_certificate.py) evaluates the margins. On both intervals the area statistic vanishes pointwise and the unrestricted leading spring cost is $4H_I L^2 K^2/(D_r N^3)$ at each fixed target. The result does not imply strictly open gaps at the springs or specify where the first change of support occurs above these intervals.

### 8.42 Two-sided localization of possible area formation

At the extreme-row critical field, testing the installed form in the direction of the feasible free mode bounds the root-mean-square gap by $\sqrt{\beta/2}(1-(X^2+Y^2)/d)$ in the normalization of §8.41. This uses the fact that the field is critical and retains the relative constant opening. Combining this inequality with the **exact** projected first-harmonic free-sheet inverse gives the following strict bounds on the rigid increment $d_I=I(e)-\sigma_0$.

| $(o,e)$ in mm | Two extreme rows uniquely optimal, MPa | Rigid increment, MPa | Necessary budget for area, N/mm |
|---|---:|---:|---:|
| $(20,5)$ | $0<d\le0.019639$ | $0.020833<d_I<0.021055$ | $K>6035$ |
| $(40,10)$ | $0<d\le0.013909$ | $0.015688<d_I<0.016048$ | $K>769$ |

The upper trial permits nonzero unilateral opening on the outer parts of the overlap. It has a compatible central strip and a nonzero longitudinal mean. The lower bound uses an averaged derivative at the two cuts of the projected one-dimensional harmonic. See [F14–F17](../docs/FINITE_LOAD_PLACEMENT.md) and [C21](../docs/AREA_CERTIFICATES.md). In particular any positive area regime must lie within a load interval shorter than 0.001416 or 0.002139 MPa, respectively, immediately below the corresponding ceiling. Whether a band occurs there is still undecided.

### 8.43 Measuring the area coefficient by changing the permitted region

Keep the contact obstacle unchanged and prohibit installation over a narrow open transverse interval of half-width $h$ centered at $y$. Write $K_h(y)$ for the resulting optimal cost. Under A1, with $D=D_r$ and $f$ the density of the transverse stiffness measure, at every interior point of an area band and almost everywhere else,
$$
 K_h(y)-K=\frac{c_5}{DL} f(y)^2 h^5+o(h^5),\qquad
 c_5=\frac{a^5}{60}-\frac{B a^4+A}{12},
 \quad a=4\cos(2\pi/9)-1,\quad B=(a-1)/4,\quad A=a-B .
$$
The constant is about $0.07223425316$. In an attaining local replacement, remove the original mass out to distance $ah$ and place it at distances $h$ and $ah$ on both sides. The leading mass per site is $Ah f(y)$ and $Bh f(y)$ respectively. Two moment corrections accommodate variable density. A reverse comparison matching four moments proves the same pointwise band law at arbitrary critical multiplicity. The lower test allows competitors anywhere outside the excluded interval, including longitudinally nonuniform purchases. At a row of mass $b_0>0$ the lower price is instead at least $(b_0^2/(6DL)+o(1))h^3$. In an open gap the cost stays zero. For an interior row under A1 with at least two charged levels, [A38](../docs/AREA_FORMATION.md) gives the sharper distinction
$$
 K_h(y)-K\sim\begin{cases}
 -b_0\psi''(y) h^2/(2M),&\psi''(y)<0,\\
 b_0^2 h^3/(3DL),&\psi''(y)=0.
 \end{cases}
$$
The cubic coefficient includes equal contributions from the loss of exposure and the work of the local correction.

Consequently the density and the fixed-target inverse-square coefficient can be recovered from the local fifth-order price even without separating an atomic component by smoothing. [A35–A37](../docs/AREA_FORMATION.md) give the proof and the precise order of limits.

### 8.44 The pitch interval and the cost of prescribing one grid

[U56–U58](../docs/FINITE_PITCH_CONTACT.md) give the elementary formula of §8.37 throughout $0<r\le8e^{-17/10}$, using an affine bound on the exterior loss and exact rational enclosures of the remaining inequalities. The upper obstruction of §8.39 still applies. Moreover, in the explicit interval of U57, mixing two locally staggered patterns of different pitch strictly improves on a single uniformly staggered pattern even after its pressure weights have been optimized. For each specified pair of periodic lists the full pressure and phase problem reduces to finitely many bordered matrices and quadratic extrema. The remaining choice of the lists is covered by the convergent series of U48.

### 8.45 Finite-count errors, uniform mixed order and identical springs

The [finite-count continuation](../docs/FINITE_COUNT_CLOSURE.md) strengthens F15 by the variance identity of the stable slope dual. A ramp test orthogonal to the positive free mode yields $\|\ell_v-\ell_s\|_*^2\ge b|v-s|/[D_s(2+c_0|v-s|)]$ with $c_0=2(1-\nu)(qb)^2+(qb)^4$. F18 and directed evaluation extend the strict extreme-pair intervals to $d\le0.019662$ and $d\le0.013938$ MPa respectively. Hence the remaining reference area question lies above those endpoints and below the unchanged ceiling brackets. No sign outside these ranges is established.

On a compact strict target range with uniformly coercive complement (in particular transverse mass variance bounded below), let $m_A=\int f$, $F_A=\|f\|_\infty/L$. X1 gives uniform two-sided orders
$
 c(N^{-3}+m_A^3/(F_A N^2))\le K_N^\star-K
 \le C(N^{-3}+m_A^2N^{-2}),
$
with the diffuse term zero at $m_A=0$. The orders match when $F_A\le C_0m_A$. The proof balances the retained atomic square-root allocation with fourth-moment transverse quadrature using the threshold $m_A/m+B_*^2/m^2$, $m\asymp\sqrt N$, and uses a clustered-site-independent hole test for the lower area order. This is not an additive sharp coefficient and need not be sharp for concentrating bands.

For a fixed finite set of positively charged levels at a simple critical orbit with coercive complement, let $p_i=b_i/K$ and $d_n$ be the distance from $p$ to the count-fraction lattice at count $n$. With equal strengths the exact order is $n^{-3}+d_n^2$ at exactly $n$, and the minimum of these orders over $n\le N$ with at most $N$. For commensurate proportions (or asymptotically full counts with $d_n=o(N^{-3/2})$) the sharp coefficient is $(H_I L^2/D_r)K^3\sum_i b_i^{-1}$. A fixed count with lattice mismatch of order $1/n$ instead has inverse-square excess. These comparisons do not establish the arithmetic lower bound when transverse relocation is allowed.

X6 gives an explicit full-field modulus for moving a measure of mass $K$ by coordinate distances at most $h$: $|F(\mu)-F(\nu)|\le2KU_K V_K(h)$, with $U_K,V_K$ expressed by absolutely convergent Fourier trace sums and relative affine control from nonpenetration. It gives a finite-count budget upper test by rounding a continuous design at a higher strict stress; equal weights can be rounded with an additional total variation error. X8 gives the exact extended-real finite-count minimum budget as an increasing limit of finite polynomial test optimizations. X9 encloses the best finite-count stress between increasing dense-tuple checked-contact Green-matrix lower bounds and decreasing dense-trial polynomial upper bounds. It guarantees convergence, not equality decisions in finite time or a computed branch. The two critical leading equalities in H8/M3 admit both finite-feasible and rigid-infeasible limiting paths by diagonal strict comparisons. Specified exact-equality schedules, sharp subleading thresholds and the universal cell optimizers are not determined.

### 8.46 A further elementary finite-pitch interval

U59 in [Finite-pitch contact](../docs/FINITE_PITCH_CONTACT.md) retains the exact exterior logarithmic deficit in the U56 affine comparison, and the combined monotone transverse variable in the tangent margin. It gives the same elementary coefficient
$
 \mathcal C(r)=r^2/8+\tfrac32(\log(8/r)-3/2)
 \qquad(0<r\le8e^{-1.69}).
$
The added interval is verified by 1244 closed rational boxes; the existing equality condition for attaining periodic mixtures is unchanged. Attempts at a larger extension did not certify the full inequality. The actual endpoint and unrestricted optimizer above this new range are still unknown; the U55 failure interval and U57 mixture improvement are unchanged.

### 8.47 Improved capacity bound and local topology

M5 in [Capacity and separated crossover](../docs/SEPARATED_CROSSOVER.md) constructs a nonnegative full crossing correction on each gap between longitudinal site projections. Its value is zero at all actual sites, even off the cuts. With $a=6^{1/3}$, $s=w^{-1/3}$, $B(k)=k/210+4/(105k)+12/(5k^3)$ and $A(k)=1/(900B(k))$, it gives
$
 C_Y(w)\ge (a/2)s+A(k)[(1-e^{-ka s})/(ka s)]^2,\quad
 C_Y(\infty)\ge A(\sqrt{4+2\sqrt{382}})=0.0243949037461562\ldots .
$
The rigid lower bound improves M2; it is not the exact capacity. Under A1/A29 a finite strictly exposed row set with strict inward cut slopes and negative interior exposure curvatures persists locally with Lipschitz locations and masses (A39). A positive band collapsing to an uncharged interior maximum requires $R=0$ in addition to flatness (A40). The two reference signs are still undecided.

### 8.48 A sharp separated-profile crossover

Under a compact strict load range with simple orbit/coercive complement, finitely many fixed rows of limiting positive masses $b_i$, and diffuse mass $m_N$ supported a fixed distance from those rows with uniformly convergent normalized bounded continuous areal profiles $r_N\to r_0$, X10 evaluates the joint limit $\sqrt N m_N\to\lambda<\infty$. Put $A=(H_I L²/D_r)(\sum\sqrt{b_i})^4$, $B=(\mathcal Q_2/D_r)\lambda²(\int r_0^{2/3}dA)^3$. Then the coefficient of $N^{-3}$ is
$
 \min_{0\le\gamma<1}\{A/(1-\gamma)^3+B/\gamma²\}.
$
For positive B the optimal diffuse count fraction is the unique root $3A\gamma^3=2B(1-\gamma)^4$, and the row fractions are $(1-\gamma)\sqrt{b_i}/\sum\sqrt{b_j}$. The proof uses simultaneous disjoint lower tests, an integrated alias estimate T8, and localization of the separated row inverse responses for the upper recovery. This is not a uniform result for collapsing or attaching bands, or a fixed-mixed subleading term. No occurrence of these hypotheses in the reference examples is inferred.

### 8.49 Identical springs on a uniform band

Under the simple-orbit/coercive-complement hypotheses, if the whole continuous optimum is a constant areal density on a single band of area V and has no atoms, D9 proves $\lim N²(K_N^{=}-K)=\mathcal Q_2 K² V/D_r$. The triangular staggered lattice recovery uses only equal weights, with the first and last transverse rows displaced outward by one twenty-fourth of their pitch. This cancels the nonzero mean of the midpoint second primitive and removes a possible leading boundary error. General nonconstant density and mixed equal-strength recovery remain unresolved.

### 8.50 Count arithmetic survives free relocation

For a fixed finite pure-row optimum with the simple orbit/coercive complement of X3, X11 in [Finite-count closure](../docs/FINITE_COUNT_CLOSURE.md) proves the same sharp order $n^{-3}+d_n^2$ for **arbitrary free locations** of exactly n identical springs, and the minimum of those orders over $n\le N$ for at-most counts. A transverse partition into fixed basins around the charged rows and smooth tests equal to the basin indicators near them bound the integer mass mismatch by the U6 negative norm. Motion cannot hide it. Thus X5 applies to the free problem whenever its approximation condition holds. In the two certified F18 reference ranges, X12 gives inverse-square excess for exactly odd counts, and the sharp coefficient $4H_I L^2 K^2/D_r$ at the inverse-cube scale for even counts or the at-most-N problem. An analytic bracket for the odd prefactor follows from the odd multiplicative variation and the complementary inverse norm; equality of its bounds is not claimed. In a rank-one irrational mass family bounded partial quotients suffice for the full inverse-cube limit, whereas an irrational component with unbounded $q_{j+1}/q_j^2$ produces an infinite scaled limsup by X13. These arithmetic alternatives do not assert realization of such irrational masses in the original two-row cases. The general mixed or area equal-strength recovery remains open.

### 8.51 Direct segment-average and contact-grid certificates

F19 in [Finite-load placement](../docs/FINITE_LOAD_PLACEMENT.md) computes the covariance of two stable slope-average functionals by the projected transfer inverse and keeps the separate segment factors. Combining F14 and the full A9 denominator bounds the other-harmonic chord by the minimum of $2(1-v^2)^{3/2}/(3\sqrt3)$ and $\sqrt{j(d)}(1-v^2)/2$, times $C_f\sqrt d$, where $v=X/\sqrt d$ and $j(d)=(1-d/d_U)/(1-d/\Gamma)$. A 65-digit directed certificate on closed rectangles extends the strictly optimal extreme-pair ranges to $d\le0.019720$ and $0.014020$ MPa, respectively; the inward exposure slopes at both cuts are strictly negative there. The ceiling brackets remain unchanged and no actual sign above these new endpoints is inferred.

F20–F21 give an explicit continuum error for the fixed-carrier Green-matrix problem retaining the continuous row work and checking contact on a finite covering of the whole overlap. The energy bound gives a Fourier gap modulus $\omega(h)=O(h\sqrt{1+|\log h|})$, independent of the relative constant opening. Lift the checked minimizer by $\omega(h)$ to repair the whole cone. For fixed $\Lambda_{\max}$ the exact minimum lies between the checked value and that value plus $\mathcal E_h=4\Lambda_{\max}\sqrt{\beta/2}\omega(h)+2\Lambda_{\max}\omega(h)^2$. A finite strict A5 certificate supplies a positive row rms $r_0$ near zero energy, yielding $0\le\Lambda_h-\Lambda_R\le\mathcal E_h/(2r_0^2)$. The repaired field and the earlier a posteriori F14 bounds enclose exposure and its slope at the exact critical purchase. This is an effective rate for the continuum relaxation on strict compact ranges, not an executed branch or an equality-decision algorithm at a transition.

### 8.52 The sharp bias-subtracted odd-count law

In the strict extreme-pair regime with coercive complement, define $K_b(\theta)$ as the exact continuous budget at the prescribed two-row mass fractions $(1\pm\theta)/2$. Set $\theta_n=0$ for even n and $1/n$ for odd n. X14–X16 in [Finite-count closure](../docs/FINITE_COUNT_CLOSURE.md) prove
$
 K^{=,\mathrm{free}}_{n,=}
 =K_b(\theta_n)+\frac{4H_I L^2K^2}{D_r n^3}+o(n^{-3}).
$
For every feasible design within $O(n^{-3})$ of that biased price, the counts are eventually nearest balanced integers and each inward transverse displacement is $O(n^{-2})$. This holds for arbitrary free locations, not just fixed-row competitors. The bias price is even and locally $C^{1,1}$, with $K_b'(\theta)=K_b(\theta)[\psi_\theta(o-e)-\psi_\theta(e)]/(2M_\theta)$, $M_\theta$ the actual weighted exposure. A quadratic bias difference bound excludes count differences of three or more on the odd subsequence. The lower residual uses disjoint projected interpolants on the biased orbit; the upper uses the exact biased continuous masses and U9 uniformly. The price has a closed-limit Green representation, but its quadratic coefficient at zero remains unevaluated. This is a sharp residual after subtraction of the exact bias, not a proved two-term power expansion with an evaluated odd leading coefficient. The reference signs outside F19, shrinking/attached crossover and general mixed equal-strength recovery remain open.

### 8.53 Exact opening maximization and positivity screen

F22 in [Finite-load placement](../docs/FINITE_LOAD_PLACEMENT.md) uses the nonnegative-gap estimate $|f_1(y)|\le\sqrt{\langle g^2\rangle_x}$ for the real first cosine amplitude (Cauchy–Schwarz on the positive or negative half-wave). With $s=1-v^2$ and $j=(1-d/d_U)/(1-d/\Gamma)$ the exact unconstrained joint maximum over $0\le h\le s$ of $\sqrt{s-h}\min(h,\sqrt{jh})$ is
$
 \begin{cases}
 s\sqrt j/2,&j\le s/2,\\
 j\sqrt{s-j},&s/2<j<2s/3,\\
 2s^{3/2}/(3\sqrt3),&j\ge2s/3 .
 \end{cases}
$
The positivity estimate also supplies a lower bound on h; restricting the maximizer and rationalizing the chord difference improve the F19 test. Executed 65-digit interval checks give strict extreme-pair optimality through d=0.019770 and 0.014090 MPa for the two references, with strict inward exposure slopes. Any remaining reference area regime requires respectively K>13389 or K>1702 N/mm and d above these intervals but below the actual ceiling. The ceiling brackets are unchanged; the actual remaining signs are not decided.

### 8.54 Equal strengths on finite variable-density bands

D10–D13 in [Sharp area discreteness](../docs/SHARP_AREA_DISCRETENESS.md) extend D9 to finitely many positive bands separated from finitely many possible row atoms, with continuous density bounded away from zero on each closed band and the fixed-target simple-orbit/coercive-complement hypotheses. For at-most N equal-strength sites,
$
 \frac{\mathcal Q_2K^2|\Omega|}{D_r}\le
 \liminf N^2(K_N^=-K)\le\limsup N^2(K_N^=-K)
 \le\frac{Q_\triangle K^2|\Omega|}{D_r}.
$
Here $Q_\triangle=3L(2,\chi_{-3})/(64\pi^2)$ and G makes $\mathcal Q_2=Q_\triangle$. A compact torus recurrence selects n/N tending to one with all finite component count rounding errors tending to zero. Internal quantile cuts preserve integer component mass, and cell centroid shifts $(s_{j-1}-s_j)/p_j$, with $s_j=p h_j/24$ for regular rows and zero at endpoints, cancel the mean primitive and match the first moment. The squared zero-mean primitive integral is 1/720 in unit cell coordinates. Fourier kernel sums yield the triangular upper coefficient even for continuous nonconstant density. Exactly N is covered for one pure band, not arbitrary exact-count mixed components. With G the equal-strength/free-strength coefficient ratio is $K^2|\Omega|/(\int_\Omega\rho^{2/3}dA)^3$, at least one. Infinite components, vanishing densities at band ends, and moving/attached bands are not covered by this proof.

### 8.55 Sharp odd-count bias and contact curvature

Use X17–X21 in [Finite-count closure](../docs/FINITE_COUNT_CLOSURE.md). At the fixed strict symmetric extreme-pair target, write H for the installed coercive complement, $M$ for the row exposure, and $\ell(v)=\langle g Cv\rangle_e-\langle g Cv\rangle_{o-e}$. Let Z be the whole zero set, p the pressure, and $\mathcal C$ the tangent directions with zero pressure work. The general liminf and limsup of $(K_b(\theta)-K)/\theta^2$ are bracketed by the squared H-projections of $-K H^{-1}\ell/2$, divided by M, onto the closure of radial zero-work directions and onto $\mathcal C$, respectively. The two spaces must not be identified without proof.

For regular edge contact intervals with full pressure support and positive inward slope, X18 proves radial density by boundary-trace compression and bounded lifts. The exact coefficient is
$
 C_{\rm odd}=\frac{K^2}{4M}\|P_{E_Z}^{H}H^{-1}\ell\|_H^2>0,\qquad
 E_Z=\{v:Cv|_Z=0\}\ \text{in the complement}.
$
Dense contact-point trace equalities give a decreasing Green Gram projection formula. X19 similarly proves exactness for finitely many isolated contacts by logarithmic capacity cutoffs, with inequalities for unloaded points. For separated nondegenerate smooth interior contact curves with $g(s,r)=a(s)r^2+o(r^2)$, $a>0$, and bounded positive pressure density p, X20 instead gives
$
 H_c[v]=H[v]+\int_Z\frac{p}{2a}|\partial_n Cv|^2\,ds,\qquad
 C_{\rm odd}=\frac{K^2}{4M}\|\ell|_{E_Z}\|_{H_c^{-1}}^2
$
where the extra integral is only over interior curves. The term follows from second-order nonpenetration at normal distances of order theta; it cannot be omitted by using the unconstrained inverse or simply flattening the normal derivative.

For the inherited near-onset edge branch of the two references, X18 verifies that the entire zero set is the positive-pressure intervals. X21 then eliminates the contact solve from the iterated small-load coefficient limit. Set $\rho_e=1-2\epsilon/o$, $\Sigma_0=\phi(b/2)+\phi(b/2-o)$, $\Sigma_\epsilon=\phi(b/2-\epsilon)+\phi(b/2-o+\epsilon)$, and $J_0=2\rho_e\Delta_0\Sigma_0+\Delta_\epsilon\Sigma_\epsilon$, $B_0=2\rho_e^2\Sigma_0^2+\Sigma_\epsilon^2-\mathfrak b>0$. Then
$
 \lim_{d\downarrow0}\frac{C_{\rm odd}(d)}{d}
 =\frac{2LJ_0^2}{\mathfrak b^2B_0}.
$
This follows by reducing the rescaled coercive response to the free opposite-amplitude cosine plus relative tilt, with trace-zero recovery on exponentially short contact intervals. The directed numerical enclosures are [27679.658707,27679.658710] and [9860.211715,9860.211718] in N, mm, MPa units for the two references. At fixed sufficiently small positive load, exactly odd counts satisfy $\lim_{n\ {\rm odd}}n^2(K^{=,\rm free}_{n,=}-K)=C_{\rm odd}(d)$. The X14 sharp cubic residual still subtracts the entire biased price. These are ordered limits, not a uniform joint count-load expansion. No finite-load bias coefficient beyond the stated contact regimes, or actual interior-curve occurrence in the references, is asserted.

### 8.56 External scalar input and scope of the results

The exact Gaussian-minorant statement G and actual solution entry point in the pinned external Lean source are identified in [Planar cubature constant §11](../docs/PLANAR_CUBATURE_CONSTANT.md). This verifies the statement required by P8, not an independent build or proof-chain audit. The conditional triangular equality and independent scalar brackets are retained. The remaining tasks are listed in the current [roadmap](../docs/ROADMAP.md): actual reference C17/first transition outside F24, general degenerate/irregular contact bias, area/mixed equal strengths outside D14–D19, shrinking/attached crossover and fixed-mixed subleading term, remaining exact cell optimizers and equality schedules, and independent proof/physical validation. No full all-load closure is claimed.

### 8.57 A stronger sufficient test for the reference geometries

In §8.53 the row opening and the denominator of the chord comparison depend on the same unused energy fraction $h$. Keeping that dependence gives two further elementary bounds. With $a=F^2/(2R_b^2)$ in the notation of [F23](../docs/FINITE_LOAD_PLACEMENT.md), the two stationary arguments are
$$
 h_a=(4s-\sqrt{4s^2-3a})/3,\qquad h_b=s^2/(2s-a/j).
$$
Together with the previous bounds they give the following verified exclusions. The first two numerical columns are stress increments in MPa. The last is a necessary total stiffness for positive area in N/mm.

| $(o,e)$ mm | Unique two-row optimum through $d$ | Remaining possible positive-area range | Necessary $K$ |
|---|---:|---|---:|
| $(20,5)$ | 0.019790 | $0.019790<d<d_I<0.021055$ | $>13615$ |
| $(40,10)$ | 0.014120 | $0.014120<d<d_I<0.016048$ | $>1733$ |

The [interval calculation](../verification/analytical_validation/positivity_joint_certificate.py) covers closed boxes throughout the added load intervals. A positive-area optimum in the remaining strips is neither established nor excluded by this test.

### 8.58 The staggered coefficient through a larger pitch ratio

In the scalar comparison of §8.44 a change of pressure has a positive quadratic cost. Testing it with $1-\exp[-x(x-1)]$ in unit-gap coordinates gives [U60–U62](../docs/FINITE_PITCH_CONTACT.md). Thus
$$
 \mathcal C(r)=r^2/8+\tfrac32[\log(8/r)-3/2],
 \qquad 0<r\le8\exp(-8/5).
$$
This bound concerns checks aligned by the two contact centers. It does not move any spring to a physical edge. A global continuation to arbitrary $r$ is already ruled out by U55.

### 8.59 Exact counts depend on connected components

Retain the fixed-target simple-orbit and coercive-complement assumptions of §8.54. Allow finitely many positive pieces with finite one-sided density limits and finitely many rows, including rows attached to a band. Near an end allow $\rho\ge c z^\alpha$ for distance $z$ and $0\le\alpha<2$. [D14–D19](../docs/SHARP_AREA_DISCRETENESS.md) also give alternatives under faster Fourier decay. Let $p$ contain the fractions of total stiffness on **connected components** of the transverse support. With external scalar input G, $d_n=\operatorname{dist}_\infty(np,\mathbb Z^s)$ and $\mathcal A=\mathcal Q_2 K^2|\Omega|/D_r$, the equal-strength price for exactly $n$ sites satisfies
$$
 \mathcal A+c_*d_n^2-o(1)
 \le n^2(K_{[n]}^{=}-K)
 \le\mathcal A+C_*d_n^2+o(1)
$$
for positive fixed constants. Without G the upper bound uses the triangular competitor in place of the scalar optimum. The proof separates a macroscopic mass error from the local clamped tests and uses equal-mass subdivisions near density zeros. Rounding can transfer mass over vanishing distances at an attachment. Across a fixed empty interval the same operation has a positive cost at the leading scale.

Under G an exact count sequence attains the area coefficient precisely when $d_n\to0$. Allowing any diverging but sublinear number of unused sites always suffices. A fixed allowance $B$ suffices for every large count precisely when all component fractions are rational with common denominator at most $B+1$. In particular a connected mixed support needs no allowance.

### 8.60 The price of rounding a prescribed count

The criterion in §8.59 can be sharpened to a coefficient. Assume in addition that every exposure maximum is charged in the sense of belonging to the support, and the fixed-target contact response satisfies the recovery conditions of [D20](../docs/SHARP_AREA_DISCRETENESS.md). These include the regular edge, isolated-point and quadratic interior-curve cases of §8.55. Use $G=1$. Let $p$ be the vector of mass fractions on the connected components. For integer counts $n_i$ totaling $n$ write $a_i=n_i-np_i$.

A component error $a_i$ induces a first-order transverse stiffness variation of mass $Ka_i$ on that component. Inside a band the stiffness can redistribute. At a stationary isolated row of mass $b_i$ a small translation produces a first moment $m_i$, with direct exposure loss $-\psi''(y_i)m_i^2/(2b_i)$. A row at a cut with strictly negative inward slope has zero first moment at this scale. Minimize the sum of those direct losses and the complementary work response over the allowed variations, then divide by $M$. Denote this function by $P(a)$ and its minimum over count vectors by $P_n$. The response in D20 uses the **constrained** field space and includes the normal-trace curvature penalty at a quadratic contact curve.

On a linear critical space with unconstrained stationary moments, $P$ is a positive quadratic form on the sum-zero coordinates. [D23](../docs/SHARP_AREA_DISCRETENESS.md) evaluates its matrix by a projected Green inverse and a Schur complement eliminating all zero-mass redistributions. For two components of fractions $p_1,1-p_1$ this gives
$$
 P_n=P(1,-1)\operatorname{dist}(np_1,\mathbb Z)^2 .
$$
With positive area and external scalar input G, the equal-strength budget satisfies
$$
 n^2(K_{[n]}^{=}-K)=\mathcal A+P_n+o(1).
$$
Without G there are lower and upper scalar bounds with exactly the same additive arithmetic term. In particular the scaled limit can oscillate even though the continuous design is unique.

For a pure finite set of rows no planar equality input is required. With $d_n$ the distance in count units from §8.59,
$$
 K_{[n]}^{=}-K=\frac{P_n}{n^2}
 +\frac{H_I L^2K^3}{D_r n^3}\sum_i\frac1{b_i}
 +o\left(d_n^2/n^2+n^{-3}\right).
$$
Thus the two costs add at the scale $d_n\asymp n^{-1/2}$. If the arithmetic cost dominates, this remainder need not resolve the smaller cubic term. On the symmetric extreme pair the odd coefficient reduces to §8.55 and the even leading coefficient to (7). [D20–D24](../docs/SHARP_AREA_DISCRETENESS.md) also give the at-most-count rule and separate bounds for contacts without second-order recovery.

### 8.61 Reference exclusions and finite-pitch range

[F24](../docs/FINITE_LOAD_PLACEMENT.md) clips each stationary argument of §8.57 to its own branch before maximizing. The extended [C23 certificate](../docs/AREA_CERTIFICATES.md) gives the following necessary conditions for any positive area. Stress increments are in MPa and stiffness is in N/mm.

| $(o,e)$ mm | Unique extreme pair through $d$ | Possible positive area only in | Necessary $K$ |
|---|---:|---|---:|
| $(20,5)$ | 0.019810 | $0.019810<d<d_I<0.021055$ | $>13847$ |
| $(40,10)$ | 0.014138 | $0.014138<d<d_I<0.016048$ | $>1751$ |

The upper stress bounds are enclosures of the rigid ceilings. The proof gives no sign in the remaining attainable intervals.

For the separate question of sample locations, the test $1-(1-e^{-1})x-e^{-x^2}$ on a unit gap vanishes at both anchors and penalizes motion beyond the nearer anchor. Its affine part cancels against a mass- and moment-preserving pressure change. [U63–U64](../docs/FINITE_PITCH_CONTACT.md) control the opposite ray and give
$$
 \mathcal C(r)=r^2/8+\tfrac32[\log(8/r)-3/2],
 \qquad 0<r\le8\exp(-79/50).
$$
This extends the staggered **check** arrangement of §8.58. The purchased springs remain on the permitted interior strip.

### 8.62 Why two screws and two continuous rows give different answers

Fix the number of screws before sending $d=\sigma-\sigma_0$ to zero. For a probability $\lambda$ of installed stiffness write $J$ for the least mean squared gap against $\lambda$ on the feasible free space at $G=L$. With $K_\lambda$ the required total stiffness, [F25–F29](../docs/FINITE_LOAD_PLACEMENT.md) give
$$
 Ld/J\le K_\lambda\le Ld/(J-4C^2d)
$$
for a positive denominator and the explicit stable trace constant there. Write $m^2=(\Delta_0^{-2}+\Sigma_0^{-2})^{-1}$ and $S_c=\Sigma(o/2)/\Sigma_0$. In both references the largest possible $J$ at one and two sites is respectively $m^2(1-S_c)^2$ and $m^2$. The latter requires equal stiffness at $y=o/2$ with longitudinal separation $L/2$.

In fact any two sites confined to the extreme permitted rows satisfy $J\le0.79^2m^2$. The free tests have gaps
$$
 m\left[1\pm(2y/o-1)+
 (\Sigma/\Sigma_0\pm F/\Delta_0)\cos(qx-\theta)\right].
$$
They allow a choice of phase unfavorable to both sites simultaneously. The middle pair cancels the oscillating cross term and its mean opening is at least $m$. The full stable remainder then proves strict savings at every positive increment through $0.0000053$ and $0.0000149$ MPa respectively. This is a finite-load counterexample to applying the continuous design rule directly to two screws.

To attain the continuous leading coefficient $2L/\mathfrak b$ at fixed count one must place half the mass on each extreme row and annihilate its first two nonconstant Fourier moments separately. These conditions also suffice. Six screws are minimal, three equally spaced on each row with independent origins. This concerns the slope at onset. The large-count equivalent in §4 holds with the target fixed.

### 8.63 Continuous placement after removing the rigid projection

For the extreme continuous pair, adding a positive multiple of a strip-invisible ceiling field to the critical field gives stable cross work at least $Ld$. Projecting out that field in the stable norm therefore leaves squared norm per length at most $d(j-h)$ in the notation of [F30–F31](../docs/FINITE_LOAD_PLACEMENT.md). The removed nonfundamental gap has zero transverse curvature on the permitted strip. The chord estimate thus uses $\min(1-v^2,j)-h$ in place of $1-v^2-h$. The resulting [C24 bounds](../docs/AREA_CERTIFICATES.md) supersede the placement intervals in §8.61.

| $(o,e)$ mm | Unique continuous extreme pair through $d$ MPa | Unresolved range below the ceiling | Necessary $K$ for positive area in N/mm |
|---|---:|---|---:|
| $(20,5)$ | 0.019945 | $0.019945<d<d_I<0.021055$ | $>15637$ |
| $(40,10)$ | 0.014330 | $0.014330<d<d_I<0.016048$ | $>1973$ |

An exposure excess would rule out the extreme pair. Additional discrete rows could account for such a loss, so a positive density would still require a separate test.

### 8.64 Fixed counts with balanced rows

Call a row balanced when its stiffness-weighted first Fourier moment vanishes. This condition holds for any uniform polygon with at least two sites. For the present small counts it restricts the feasible designs. With freely chosen strengths write $R_n$ for the largest $J/\Delta_0^2$ from §8.62 among such designs. [F32–F34](../docs/FINITE_LOAD_PLACEMENT.md) solve the three remaining initial slopes in this class, allowing all permitted transverse levels.

| $(o,e)$ mm | $R_3$ | $R_4$ | $R_5$ | Fraction of stiffness in the three-site row at five sites |
|---|---:|---:|---:|---:|
| 20,5 | 1 | 1.04161543 | 1.06727954 | 0.41922023 |
| 40,10 | 1 | 1.04146623 | 1.06699370 | 0.41944731 |

The leading minimum budget is $Ld/(\Delta_0^2 R_n)$. A centered regular triangle attains $R_3$. At four sites the two extreme rows each carry an antipodal pair, with relative shift $L/4$. At five sites one extreme pair faces a weighted triangle on the other extreme row. F34 gives the directions and individual weights algebraically. The proof matches a quadratic lower bound on all feasible free fields with upper tests along two axial phases.

With five **identical** screws the balanced split on both extremes instead gives $J/\Delta_0^2<0.964$, independent of relative phase. Five equally spaced middle sites give one. F26 preserves this strict comparison through $5\cdot10^{-7}$ and $1.4\cdot10^{-6}$ MPa of positive load increment respectively.

Without any moment constraint, [F35](../docs/FINITE_LOAD_PLACEMENT.md) gives $J<\mathfrak b/2-0.002\Delta_0^2$ for every design with at most five sites. The proof moves the sites to the nearer extremes and shows that a smaller deficit would require two moment matrices of rank three. Supplement §19.6 gives a convergent algebraic representation with explicit error for unrestricted coefficients. The unrestricted optimizing layouts remain unclassified.

### 8.65 Joint projection of slope and chord

[F36](../docs/FINITE_LOAD_PLACEMENT.md) accounts for the stable energy required to support the worst segment slope and the cross work with the invisible field simultaneously. The two directions need not be orthogonal. Projecting out their span leaves the nonfundamental gap curvature on the permitted strip unchanged. The resulting [C25](../docs/AREA_CERTIFICATES.md) bounds strengthen §8.63.

| $(o,e)$ mm | Continuous extreme pair optimal through $d$ MPa | Remaining interval | Necessary $K$ for positive area in N/mm |
|---|---:|---|---:|
| 20,5 | 0.020055 | $0.020055<d<d_I<0.021055$ | $>17452$ |
| 40,10 | 0.014470 | $0.014470<d<d_I<0.016048$ | $>2169$ |

### 8.66 Global placement at counts three and four

At fixed count take $d\downarrow0$ in the two reference geometries. Let $\mathcal V_N=\max J/\Delta_0^2$ with no row constraints, as in [F37–F39](../docs/FINITE_LOAD_PLACEMENT.md). Then
$
 K_N^\star(d)=\frac{Ld}{\Delta_0^2\mathcal V_N}+O(d^2),
 \qquad \mathcal V_3=1,\quad \mathcal V_4=R_4 .
$
The same coefficients hold for identical screws. Every optimal triple is centered. Its phase distribution must have zero first moment and $S_c^2\mathbb E(nn^T)\succeq\gamma I$, which also suffice. With equal strengths the longitudinal spacing is $L/3$. The four-site optimum is unique up to symmetry. Each permitted extreme carries half the mass in an equally weighted pair spaced $L/2$ apart, with relative shift $L/4$. The smaller root in F33 gives $R_4$.

The proof uses signed variations of the free carrier and a family of positive combinations of admissible tests. For triples even collinear phases are ruled out off center by an order-two variation of the denominator. For four sites each separated pair yields a pointwise inequality with an opposite signed correction on the other pair. The corrections cancel before summing against the design weights. A finite rational certificate covers the remaining configurations including sites close to the center. These are asymptotic placements. Higher modes can affect positions at a prescribed positive increment.

### 8.67 The fifth site and the strength constraint

Use $v=2y/o-1$. With freely purchased strengths, [F40](../docs/FINITE_LOAD_PLACEMENT.md) proves
$
 R_5\le \mathcal V_5<1.07151,\qquad
 \max_{|\operatorname{median}v_i|\ge.045}J/\Delta_0^2=R_5.
$
Here $R_5$ is the algebraic branch of F34. This includes arbitrary phases on the two extreme levels. Any strict improvement requires a site within $.0225o$ of the center and the angular restriction in F40. The remaining possible relative saving in leading cost compared with the F34 layout is less than $0.422\%$.

For five identical screws every all-extreme layout gives less than $.967$ in this normalization. Every all-middle layout gives at most one. An explicit improvement puts an antipodal pair at $v=-1/2$ and a regular phase triangle at $v=.26$, giving more than $1.0174$ independently of relative phase. The exact optimum among row-balanced equal-strength layouts is the unique stationary determinant root [F41](../docs/FINITE_LOAD_PLACEMENT.md), with triangle height $.24<v<.29$. Thus the distinction between equal and adjustable strengths persists even with both row positions free.

### 8.68 A smaller ceiling and wider recovery intervals

The [F42 trial](../docs/FINITE_LOAD_PLACEMENT.md) has a gap proportional to $(1\pm\cos qx)^2$ outside the rigid strip. Its second longitudinal harmonic lowers the upper bound while maintaining nonpenetration. Together with §8.65 this gives the following necessary conditions for positive area by [C26](../docs/AREA_CERTIFICATES.md).

| Geometry in mm | Remaining increment in MPa | Necessary stiffness in N/mm | Certified continuous pair coverage |
|---|---|---:|---:|
| 20,5 | $.020055<d<d_I<.021014$ | $>18163$ | $>95.43\%$ |
| 40,10 | $.014470<d<d_I<.015981$ | $>2256$ | $>90.54\%$ |

For a finite collection of bands under the recovery hypotheses, [D25–D26](../docs/SHARP_AREA_DISCRETENESS.md) allow polynomial density zeros up to $\alpha<(3+\sqrt7)/2$ using T5. With exponential longitudinal decay of the squared-gap coefficients they also allow a lower density $c_0\exp(-C_0z^{-\theta})$ for $0<\theta<3/2$. The construction stops refining thinly populated rows before their longitudinal count becomes too small.

In the distinct finite-pitch limit of [U65](../docs/FINITE_PITCH_CONTACT.md), retaining the logarithm of the farther anchor in the deficit and using a Gaussian and its derivative gives
$
 \mathcal C(r)=r^2/8+\tfrac32[\log(8/r)-3/2],
 \qquad 0<r\le8e^{-39/25}.
$
This extends the interval of proved optimality of the staggered pattern. The interval endpoint is a sufficient bound.

### 8.69 Every optimal five-identical arrangement breaks row balance

The free-height solution of §8.67 is optimal in its balanced class. Can this restriction be removed while preserving that answer? For both benchmarks the answer is negative. In coordinates $(2y/o-1,n)$ with $n=(\cos qx,\sin qx)$ consider
$
 (-.5,(0,\pm1)),\qquad (.096,(0,-1)),\qquad
 (.326,(\pm\sqrt{1-.331^2},.331)).
$
Each site receives one fifth of the stiffness. For this three-level arrangement and the entire balanced equal-strength class, [F43](../docs/FINITE_LOAD_PLACEMENT.md) gives
$
 \max_{\rm balanced} J/\Delta_0^2<1.0185<1.022<J_{\rm three}/\Delta_0^2 .
$
The upper test uses the stationary height bracket from F41. For the lower test two positive definite matrices certify all admissible free amplitudes using the exact affine-opening identities. Thus every maximizing equal-strength quintuple has a nonzero first phase moment on at least one level. The exhibited layout saves more than $0.342\%$ of the leading cost of the best balanced equal-strength layout. F26 also certifies strict superiority for positive increments through $4\cdot10^{-8}$ and $1.2\cdot10^{-7}$ MPa respectively. Global optimal coordinates remain undetermined.

### 8.70 End density and contact pitch

For fixed-target recovery with the assumptions of [D27–D29](../docs/SHARP_AREA_DISCRETENESS.md), one can allocate the transverse quadrature error as a function of distance $z$ from a vanishing end. If the squared-gap Fourier coefficients decay uniformly as $O(|k|^{-p})$, $p\ge5$, it suffices that
$
 \rho(z)/z^{(3p-8)/2}\longrightarrow\infty.
$
In particular T5 permits every lower power bound with exponent below $7/2$. For exponential Fourier decay the weaker condition $z^{3/2}\log^+(1/\rho(z))\to0$ suffices. The integer and contact qualifications remain in force.

For the separate pitch limit, [U66](../docs/FINITE_PITCH_CONTACT.md) uses a signed three-atom test with exact logarithmic energy. The staggered coefficient in §8.68 holds through $r=8e^{-31/20}$. This bound leaves the sharp endpoint undetermined.

## 9. Discussion and conclusions

In the fixed-clearance near-onset regime, an optimal continuous design concentrates stiffness at the outer boundaries of the *permitted* connector strip. A free edge enters through the global buckling field and through the unilateral constraint, while the local compliance governing loss of stiffness between successive connectors is that of an interior plate point. These two roles explain why a coefficient derived from an interior kernel can describe a design whose global critical field is in edge contact.

At fixed count, §8.62 shows why the continuous rule can fail for two screws and why at least six are required to match its initial slope. Sections 8.63 and 8.65 strengthen the continuous guarantee by projection. Sections 8.66–8.69 give global leading designs at counts three and four and prove that optimal five-identical designs must break row balance.

Sections 8.57–8.61 extend the reference exclusions and staggered interval, isolate the arithmetic cost of exact equal-strength counts and compute its coefficient under contact recovery and support hypotheses. Attachment matters because a rounded fraction of one spring can be transferred locally within a connected support.

Three results have distinct design uses. Equation (7) gives the least leading excess stiffness for a specified target and count. Equation (14) gives an attaining allocation, with the asymptotically optimal count divided equally between the rows. Equation (17) explains how allowing contact changes the continuous stiffness needed near first buckling. The proofs permit unequal springs and arbitrary competing sites; they establish an asymptotic optimum and leave the exact best finite-count pattern undetermined.

The original band proof of (7) uses contact-free rows. Sections 8.21–8.28 remove that restriction for the fixed-target count law and identify the dependence on the entire optimal distribution. The distinction between a row and a positive area band changes both the exponent and the limiting site allocation. Under input G the triangular arrangement in the area limit follows from equality in the local estimates. Equal spring stiffness can strictly increase the leading cost. The model concerns scalar opening transfer and a periodic elastic instability. Sections 8.12–8.15 give the leading extreme-row budget and sharp count threshold as clearance vanishes, and an iterated high-target limit. Sections 8.16–8.20 show why a target approaching the fixed-clearance ceiling requires a separate count law. A uniform expansion joining these limits, finite-footprint shear transfer, initial interface pressure and post-buckling strength require additional analysis. The stated remainder gives neither a prescribed finite-count tolerance nor a numerical onset threshold.

Section 8.35 shows that preserving the leading spring coefficient in the stated fixed-load edge regime requires and suffices that $m/[N(\log N)^{1/3}]\to\infty$. Section 8.36 replaces that estimate by a uniform comparison and determines the sharp coefficient when the number of pitches per shrinking interval diverges. The all-target sampling problem and the occurrence of positive area in the reference geometries remain separate questions.

## Appendix A. Free-mode identification and normalization for (1)–(6)

Here $\Omega_i=(0,L)\times I_i$ with periodic traces in $x$. Bilinear forms use polarization, for example $T(u,v)=\sum_r\int(Cu)(Cv)\,dx$ for real fields. Complex Fourier tests use conjugation of the first argument. For a transverse coefficient $W$ at $k=2\pi m/L$, integration in $x$ reduces the free quotient to
$$
 \frac{D_s\int_{-a}^a [|W''-\nu k^2W|^2+
 (1-\nu^2)k^4|W|^2+2(1-\nu)k^2|W'|^2]\,ds}
 {tk^2\int_{-a}^a |W|^2\,ds}. \tag{A1}
$$
Stationarity gives the differential and natural boundary equations (3). At $m=0$ the geometric work vanishes. For $|m|\ge2$ (A1) exceeds $D_sq^2/t$, the constant-trial upper bound for the first level at $m=1$. For $m=1$, the even-sector determinant is
$$
 \det\begin{pmatrix}
 (r_-^2-\nu q^2)\cosh(r_-a)&(r_+^2-\nu q^2)\cosh(r_+a)\\
 r_-[r_-^2-(2-\nu)q^2]\sinh(r_-a)&
 r_+[r_+^2-(2-\nu)q^2]\sinh(r_+a)
 \end{pmatrix}=0 . \tag{A2}
$$
For the odd sector interchange $\sinh$ and $\cosh$ in the two rows. In the interval $\sqrt{1-\nu^2}\le\eta<1$ select the smallest admissible root over both determinants and verify a simple even first shape as assumed. A sufficient isolation check at $m=1$ is $(1-\nu^2)q^2+2(1-\nu)(\pi/b)^2>q^2$: (A1) on the codimension-one space of zero transverse mean then exceeds the constant-trial quotient by Poincaré. Reflection parity and a nonzero mean imply an even first shape. The factors in the denominator of (4) are positive since $\eta\ge\sqrt{1-\nu^2}>1-\nu$. The absolute scale of the $A_\pm$ follows by integrating their cosh products in (3), using $\int_{-a}^a\cosh(rs)\cosh(ps)\,ds=\sinh((r+p)a)/(r+p)+\sinh((r-p)a)/(r-p)$ with the continuous value at coincident arguments.

Explicitly $\phi_1(y)=\phi(y+a-o)$ and $\phi_2(y)=\phi(y-a)$. At $0,o$ the complex gap amplitudes are $z_\mp=(\mp\Delta_0 a_S+\Sigma_0 a_A)/\sqrt2$. Thus $|z_-|^2+|z_+|^2=\Delta_0^2|a_S|^2+\Sigma_0^2|a_A|^2$ and $|z_-|+|z_+|\ge|z_+-z_-|$. Substitution into the affine interpolation identity in Section 3 gives its bound without assuming real or in-phase modal amplitudes. At the two spring rows use the same formulas with subscript $\epsilon$. The factor $1/2$ in oscillatory row and geometric work comes from $\int_0^L\cos^2(qx)\,dx=L/2$. The assumptions admit an open parameter range. Fix a width and wavelength satisfying the strict isolation check, fix $0<\epsilon/o<1/2$, and let $o$ approach $b$ from below. The two shifted shapes then coincide in the limit, so both $\Delta$ values tend to zero while both $\Sigma$ values stay positive. Continuity gives both strict tests in (5) for sufficiently close, distinct widths. A representative base field is $(\phi_1\cos(qx)+\Delta_0/2,\ \phi_2\cos(qx)-\Delta_0/2)$.

## Appendix B. From work to the sharp coefficient in (7)–(14)

For row traces use $\widehat g(m)=L^{-1}\int_0^L g(x)e^{-imqx}dx$. For a force **measure** use $p(m)=\int e^{-imqx}dp(x)$, so a discrete force at $x_0$ has moment $p\,e^{-imqx_0}$ and the work is $\sum_m\overline{p(m)}\widehat g(m)$ for the corresponding complex pairing. Thus a compliance defined for a unit line-density harmonic is divided by $L$ in the force-moment metric. The single-sheet transverse Fourier integral is $1/(4D_s|k|^3)$ since $\int_{\mathbb R}(1+s^2)^{-2}ds=\pi/2$. Adding the sheets, dividing by $L$ and substituting $k=mq$ gives precisely (9). In particular neither row count nor a second factor of two for real Fourier phases belongs in $\gamma$.

For (10), the equation for $v_\tau$ reads $Q(v_\tau,w)=\langle p_\tau^*-p,Cw\rangle$ for $w\in V$. Consequently $\|p-p_\tau^*\|_{R^V}^2=Q[v_\tau]$ and $\sum |p_i-k_i g_i|^2/k_i=S_\mu[v_\tau]$. The minimum of the perturbed quadratic at this feasible point is $D_\tau-Q[v_\tau]-S_\mu[v_\tau]\ge0$. Average and insert the identity for $\langle D_\tau\rangle$ to obtain (10). The dual quantity is a seminorm on all force measures; only the induced functional on $V$ is measured.

On a row with moved forces $\widetilde p_i(\tau)$ at $\theta_i$, define
$$
 P_{rj}(m)=\sum_{i\to r}e^{-im\theta_i}
     \int_0^{2\pi}\widetilde p_i(\tau)e^{ij\tau}\frac{d\tau}{2\pi}.
$$
In the sign convention of Section 5 this gives the reference moment $b_*\widehat g_r(j)\mathbf1_{m=j}$. For (11), the function $f(z)=\sum_i b_i/(1-\sqrt{t_0}e^{\mp i\theta_i}z)$ has constant coefficient $a_0$ and squared Hardy norm $\sum_{\ell\ge0}t_0^\ell|a_{\pm\ell}|^2$. For distinct nodes the squared norm of the projection of the constant onto their kernel span is $1-t_0^n$. Applying Cauchy–Schwarz to $f(0)$ yields (11) for arbitrary complex weights. The integral converting this bound into (12) satisfies
$$
 \lim_{n\to\infty}n^3\int_0^T\frac{u^2\,du}{e^{nu}-1}
 =\int_0^\infty v^2\sum_{s=1}^\infty e^{-sv}\,dv
 =2\zeta(3).
$$
Both signs of $\ell$ contribute and $\Gamma(3)=2$. The minimum of $\alpha_1^{-3}+\alpha_2^{-3}$ at total count fraction one is $16$. Hence $16\cdot2\zeta(3)\gamma(L\Lambda_\star)^2=16L^4H_I\Lambda_\star^2/D_r$. The units of $L^4\Lambda_\star^2/D_r$ are N/mm, exactly those of a purchased stiffness.

For (13), an unshifted grid of $n$ points acts on a trace mode by $n^{-1}\sum_{i=0}^{n-1}e^{2\pi i(j-m)i/n}=\mathbf1_{n\mid(j-m)}$. Adding an origin $\theta_r$ multiplies this by $e^{i(j-m)\theta_r}$. Subtracting the continuous work removes $j=m$. The squared force scale is $b_*^2$; the two tails give $2\sum_{\ell>0}\ell^{-3}$. This independently reproduces the coefficient in the upper bound.

**Reproducing the attaining design at a specified count.** Equation (14) is an asymptotic existence construction. There is an alternative requiring no choice of the unknown dominating sequence. For $N\ge2$ take $n_1=\lfloor N/2\rfloor,\ n_2=N-n_1$ and set
$$
 T_N[u]=\sum_{r=1}^2\frac{L}{n_r}\sum_{i=0}^{n_r-1}g(x_{ri},y_r)^2,\quad
 x_{ri}=L(i/n_r+\theta_r/(2\pi))\pmod L,\quad
 \Lambda_N^{\mathrm{grid}}=\sup_{\mathcal K,\,T_N[u]>0}
 \frac{(\sigma_\star G[u]-B[u])_+}{T_N[u]}. \tag{B1}
$$
If a field with $T_N=0$ has negative target energy, no finite stiffness on that grid suffices. For sufficiently large $N$ Section 7 excludes this case. The exact common-density design has $k_{ri}=L\Lambda_N^{\mathrm{grid}}/n_r$. Compute the supremum as the limit (16) using $T_N$ in place of $T$. It is a one-sided, convergent characterization without a certified truncation error. The budget $2L\Lambda_N^{\mathrm{grid}}$ is bounded below by (7) and above by twice the larger corrected row budget (14): raising either smaller budget preserves feasibility. The two corrections differ by $O(N^{-4})$ because the counts differ by at most one. The exact grid design therefore attains the same leading coefficient. A fixed target and finite $N$ need not have the continuum optimum as a feasible design.

## Appendix C. Explicit strip calculation of the second-order coefficient

This appendix gives a second route to $J$ in (17), including the zero-frequency contribution and the subtraction at the critical pole. Use physical transverse coordinates and $s_1=1,s_2=-1$. For a sheet $i$, $\delta_z$ denotes the transverse evaluation functional at $z\in I_i$. On the even stable space the functional $z$ of Section 8.2 equals the restriction of the following reflection-invariant full-space functional:
$$
 z_{\mathrm{ext}}(v)=\sum_r\int_0^L [\Delta_0+F(y_r)\cos(qx)]Cv(x,y_r)\,dx
       -L\Delta_0[Cv(0,0)+Cv(L/2,o)] . \tag{C1}
$$
Indeed $T(u_0,r)=2L\Delta_0$ for a unit relative opening and the two point values coincide on even fields. The extension annihilates all affine fields (including relative tilt since $y_1+y_2=o$) and odd-sector fields. Its Fourier **density** coefficients are
$$
 h_{im}=s_i\left[\sum_r
 \left(\Delta_0\mathbf1_{m=0}+\tfrac12F(y_r)\mathbf1_{|m|=1}\right)\delta_{y_r}
 -\Delta_0(\delta_0+(-1)^m\delta_o)\right]. \tag{C2}
$$
In particular $z_{\mathrm{ext}}(v)=L\sum_{i,m}\langle h_{im},\widehat v_{im}\rangle$ for real fields, with conjugate harmonics paired. In the notation below $U_{im}(\sigma)=\langle h_{im},H_{im}(\sigma)h_{im}\rangle$, where $H_{im}$ is the free strip inverse for a unit Fourier **density**, not for a unit force moment.

For $k=|m|q>0$ translate $I_i$ to $[0,b]$ and apply the same translation to test and source positions. For state $(W,W',W'',W''')$, put
$$
 A=\begin{pmatrix}0&1&0&0\\0&0&1&0\\0&0&0&1\\
 \sigma t k^2/D_s-k^4&0&2k^2&0\end{pmatrix},\quad
 E_k(y)=\exp(yA),\quad
 D_k=\begin{pmatrix}-\nu k^2&0&1&0\\0&-(2-\nu)k^2&0&1\end{pmatrix},
 \quad U=\begin{pmatrix}1&0\\0&1\\\nu k^2&0\\0&(2-\nu)k^2\end{pmatrix}.
$$
The boundary conditions at the left end admit precisely the initial columns $U$. For a source at $\xi$, propagate a jump $j=e_4/D_s$ and solve the two right boundary equations. Away from a pole this gives
$$
 H_{im}(y,\xi;\sigma)=e_1^T\!\left[
 \mathbf1_{y\ge\xi}E_k(y-\xi)j
 -E_k(y)U[D_k E_k(b)U]^{-1}D_k E_k(b-\xi)j\right]. \tag{C3}
$$
Take endpoint sources by interior limits. The interior shear $D_s[W'''-(2-\nu)k^2W']$ at a loaded left edge is $+1$ for a positive unit force, and at a loaded right edge is $-1$. These signs follow by integration by parts; $W,W',W''$ are continuous at an interior force and $D_s[W''']=1$ there. These conventions preserve reciprocity.

The constant harmonic has balanced resultant and first moment on each sheet. Its unit moment diagram rises linearly from zero to $\epsilon$, stays constant to $o-\epsilon$, and falls linearly to zero at $o$, up to an immaterial overall sign. Complementary energy gives $U_{i0}=\Delta_0^2(o\epsilon^2-4\epsilon^3/3)/D_s$. At $m=1$ the normalization $tq^2\int\phi_i^2=1$ gives a pole residue $|\langle h_{i1},\phi_i\rangle|^2$. Directly from (C2), this inner product is $\mathfrak b/2$ on each sheet. Hence the evaluable, phase-paired formula is
$$
 J=\sum_{i=1}^2\left[ U_{i0}
 +2\lim_{\delta\downarrow0}\left(U_{i1}(\sigma_0-\delta)
                  -\frac{\mathfrak b^2}{4\delta}\right)
 +2\sum_{m=2}^{\infty}U_{im}(\sigma_0)\right]. \tag{C4}
$$
One may evaluate the finite part algebraically using derivatives at the pole. With $d_1(\sigma)=\det[D_q E_q(b)U]$ and $n_i(\sigma)=d_1(\sigma)U_{i1}(\sigma)$, form $n_i$ from (C3) using the adjugate before setting $\sigma=\sigma_0$. The simple first transverse eigenvalue gives a simple zero of $d_1$ (the derivative pairing of the pencil with the normalized eigensolution is $-tq^2\int\phi_i^2=-1$). Taylor division yields
$$
 \operatorname{FP}_{\sigma_0}U_{i1}
 =\frac{n_i'(\sigma_0)}{d_1'(\sigma_0)}
 -\frac{n_i(\sigma_0)d_1''(\sigma_0)}{2d_1'(\sigma_0)^2}.
$$
Here the primes differentiate stress at fixed geometry and wave number. All entries are entire in stress by the matrix exponential series. This formula avoids subtracting divergent compliance values.

The inverse pole is simple in the spectral parameter in each sheet and phase. Projecting out the normalized first mode gives exactly the finite part in (C4), since the other eigenvectors are $G$-orthogonal to it. The factor $L$ from integrating Fourier work cancels the $1/L$ in the definition of $J$; the factors 2 now count positive and negative longitudinal harmonics. The variational derivation of (17) gives $d=\mathfrak b\Lambda-J\Lambda^2+o(\Lambda^2)$. Inverting this scalar relation gives $+J/\mathfrak b^3$, and squaring yields $2J/\mathfrak b^4$ in (18).

A tail bound allows independent truncation of (C4). Choose $M\ge1$ with $(M+1)qb\ge1$ and set $c=\min\{1-\nu^2-\sigma_0t/[D_s(M+1)^2q^2],\,2(1-\nu)\}>0$. For $m>M$, rescale by $|k|$ in (A1). The target energy controls $cD_s|k|^3(\|W\|_2^2+\|W'\|_2^2)$ in scaled variables. On a scaled unit interval containing any source, $|W(y)|^2\le2(\|W\|_2^2+\|W'\|_2^2)$ by the fundamental theorem of calculus. Each high-harmonic load in (C2) has total variation $2\Delta_0$. Duality, two sheets, two frequency signs and $\sum_{m>M}m^{-3}\le1/(2M^2)$ therefore give
$$
 0\le J-J_{\le M}\le\frac{16\Delta_0^2}{cD_s q^3 M^2}. \tag{C5}
$$
This bounds only the omitted Fourier tail. A determinant root approximation, subtraction near a pole and finite-precision evaluation of (C3) require their own error control.

**Reproduction order.** Specify $b,o,L,t,E,\nu,\epsilon$; identify and normalize the lowest mode by (A1)–(A2) and (4); check (5); compute $\mathfrak b$ and, if a second-order onset budget is wanted, (C2)–(C5). For an exact fixed target use (15)–(16); (17) is its small-$d$ expansion. Insert the resulting line stiffness in (7), using the total count of both rows. Use (B1) for the specified finite grid. Neither the little-$o$ in (7) nor the one-sided limit (16) provides a universal finite-count or fixed-target accuracy tolerance.

## References

1. K. J. R. Rasmussen, M. Khezri, B. W. Schafer and H. Zhang. The mechanics of built-up cold-formed steel members. *Thin-Walled Structures* **154** (2020), 106756. [Publisher](https://doi.org/10.1016/j.tws.2020.106756)
2. C. Basaglia, D. Camotim and R. Gonçalves. GBT-based buckling analysis of cold-formed steel built-up section columns. *Thin-Walled Structures* **215** (2025), 113509. [Publisher](https://doi.org/10.1016/j.tws.2025.113509)
3. J. M. Figueiredo, F. M. F. Simões and A. Pinto da Costa. Unilateral buckling of thin plates by complementarity eigenvalue analyses. *Thin-Walled Structures* **205** (2024), 112387. [Publisher](https://doi.org/10.1016/j.tws.2024.112387)
