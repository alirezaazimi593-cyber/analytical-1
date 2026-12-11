# Optimal Connector Placement for Buckling of Overlapping Plates with Unilateral Contact: The Sharp Cost of Discreteness

## Abstract

Consider two overlapping, axially compressed Kirchhoff–Love plates. A manufacturer can choose the positions and opening stiffnesses of at most $N$ connectors inside the overlap. We ask how much additional total stiffness is required, relative to a continuously distributed design, to attain the same first buckling stress. For identical longitudinally periodic plates, fixed positive edge clearance and a target sufficiently close to free buckling, we derive a sharp inverse-design law. The continuous optimum can be realized by two uniform rows at the extreme permitted transverse positions. If $\Lambda_\star$ denotes the stiffness per unit length of either row, the additional stiffness is $16L^4\Lambda_\star^2H_I/(D_rN^3)+o(N^{-3})$, where $H_I=\zeta(3)/(16\pi^3)$ and $D_r$ is the relative flexural rigidity. The lower bound permits arbitrary transverse and longitudinal locations, clustering and unequal positive stiffnesses. Uniform longitudinal grids with asymptotically half the connectors on each row attain the coefficient. Surface contact enters the result through the continuous target stiffness. Near onset its reduction relative to the unconstrained design is obtained explicitly from the free transverse mode. The proof uses admissible perturbations supported away from the active contact set and the high-frequency compliance of the full plate fields.

**Keywords** — elastic buckling, unilateral contact, connector placement, inverse design, Kirchhoff–Love plate, discrete stiffness.

## 1. Introduction

An increase in connector stiffness can compensate for some of the relative motion between overlapping sheets. A finite set of connectors, however, samples that motion only at individual sites. For a prescribed buckling stress this distinction leads to a design question with a measurable answer: how much stiffness is lost to discretization even after all connector positions and stiffnesses have been optimized?

Analytical models of built-up members already resolve discrete fastener locations and their influence on flexural buckling [1]. Generalized beam theory also accommodates fasteners of adjustable stiffness and resolves competing cross-sectional deformation modes [2]. In a separate line of work, complementarity eigenvalue formulations describe plate buckling against unilateral obstacles [3]. Here the unknown is a stiffness distribution, and stability must hold against every displacement satisfying nonpenetration throughout the overlap. The continuous and discrete design problems therefore share both a target stress and a contact constraint. This makes their difference an intrinsic cost of restricting the connector count within the specified model.

The argument has three parts. First, a translated family of critical gaps identifies where continuous stiffness can be most effective. Second, independent plate perturbations in contact-free bands give a lower bound for every discrete competitor. Third, a stiffness correction on equally spaced grids recovers feasibility against the full cone of displacements. The equality of the two bounds determines the coefficient. No assumed finite collection of plate modes enters the structural stability constraint.

## 2. Geometry, energies and inverse problem

Let $x$ have period $L$. The transverse intervals of the sheets are $I_1=[o-b,o]$ and $I_2=[0,b]$, where $0<o<b$. Their overlap is $0\le y\le o$. Each sheet has thickness $t$, modulus $E$, Poisson ratio $0<\nu<1/2$, and rigidity $D_s=Et^3/[12(1-\nu^2)]$. Put $D_r=D_s/2$. The stress $\sigma$ is uniform longitudinal compression, prescribed independently of the connection design. Both longitudinal edges of each sheet are free. This is a co-located midsurface model for incremental normal opening, with no eccentric composite bending or membrane slip transfer.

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

Let $q=2\pi/L$. Assume the first positive free-sheet level $\sigma_0$ is the isolated even fundamental at this longitudinal frequency, simple in the transverse problem. The two sheet amplitudes and the longitudinal sine/cosine pair are retained. The free transverse shape satisfies
$$
 D_s(\partial_y^2-q^2)^2\phi=\sigma_0 t q^2\phi,\qquad
 \phi''-\nu q^2\phi=\phi'''-(2-\nu)q^2\phi'=0\quad (y=\pm b/2).
 \tag{3}
$$
Normalize by $tq^2\int\phi^2=1$. Set $a=b/2$, $\eta=\sqrt{\sigma_0 t/(D_s q^2)}$ and $r_\pm=q\sqrt{1\pm\eta}$. The free Rayleigh quotient bounds $\sqrt{1-\nu^2}\le\eta<1$ by completing the bending square and testing a constant; the constant fails the free moment condition for $\nu>0$. Thus $\phi=A_-\cosh(r_-y)+A_+\cosh(r_+y)$. The two boundary equations (3) have zero determinant at $\sigma_0$; their shear equation gives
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

Let $y_1=\epsilon$, $y_2=o-\epsilon$, and $T[u]=\sum_r\int_0^L g(x,y_r)^2dx$. For two uniform rows of density $\Lambda$, denote the first constrained Rayleigh value by $\sigma(\Lambda)$. For sufficiently small $d=\sigma_\star-\sigma_0>0$ there is a unique small $\Lambda_\star$ for which $\sigma(\Lambda_\star)=\sigma_\star$. Its leading expansion is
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

For $\Lambda>0$ the two rows control both relative affine coordinates. Bending controls the remaining $H^2$ norm after fixing gauges. Weak compactness at $G=1$, compactness of $G$ and lower semicontinuity give a global minimizer. Subtracting its free critical and affine parts leaves a stable component $f$ controlled by the free spectral gap. Comparison with $u_0$ first gives $\|f\|=O(\sqrt\Lambda)$ and bounded row and affine amplitudes. Removing $f$ and adding a constant opening $\|Cf\|_\infty$ gives an admissible reduced trial with row energy differing by $O(\|f\|)$ and geometric work differing by $O(\|f\|^2)$. Reduced optimality then implies $c\|f\|^2\le C\Lambda(\|f\|+\|f\|^2)$, hence $\|f\|=O(\Lambda)$. This gives (6) and convergence to the phase orbit of $u_0$. Concavity and the strictly positive row work of all normalized minimizers near onset imply continuity and strict increase of $\sigma(\Lambda)$ there.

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
Here is the required regularity argument. Stationarity on the cone supplies a positive pressure measure supported on the zero gap: the residual is positive on nonnegative gaps and a constant relative opening is a strict feasible direction. Testing it on that opening bounds the mass by $\Lambda\sum_r\int g(x,y_r)dx=O(\Lambda)$. Row forces also have total variation $O(\Lambda)$. At high wave number $k$, scaling the transverse variable by $|k|$ makes the strip energy uniformly coercive in scaled $H^2$ in units $D_s|k|^3$. Point value and slope evaluation are bounded uniformly on scaled intervals of length at least one. Each Fourier load therefore produces a displacement of order $\Lambda |k|^{-3}$ and a physical transverse derivative of order $\Lambda |k|^{-2}$. Both first derivatives are summable. The finitely many low harmonics converge in $C_y^1$ by the energy convergence and one-dimensional embedding. Hence the phase-aligned gaps converge in $C^1$ to $g_0$. The limiting $\psi$ is $\Delta_0^2+F^2/2$, which decreases strictly near $y_1$, increases strictly near $y_2$ and has a strict deficit on the remaining compact interior. The same margins yield (8) for all small positive $d$.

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
Choose $\eta_N\downarrow0$ slowly enough to dominate the uniform remainder. The additional work cancels (13); the increment changes the residual by only $O(N^{-3})$ in the dual norm. The row grid forms converge in operator norm on the energy space by uniform Hölder continuity of bounded traces. Hence the corrected complement $H_N=(Q+S_N)|_{F_c}$ is coercive and its inverse converges to $H^{-1}$. For any admissible $u_a+v$ at the same $a$, the variational inequality gives $Q_*(u_a,v)\ge0$. With $\delta S$ now the corrected work difference, completion of squares yields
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

An exact convergent representation can also be given using only finite operations at each term. Nondimensionalize each axis and enumerate all pairs of finite trigonometric polynomials in $2\pi x/L$ with polynomial transverse coefficients and rational real coefficients. For each pair add the constant relative opening $[-\min C u]_+$ on the closed overlap, and denote the repaired trial by $v_j$. Its minimum gap before repair is an algebraic extremum: substitute the circle coordinates $(c,s)=(\cos\theta,\sin\theta)$ and minimize a polynomial on $c^2+s^2=1$ and the closed transverse interval, including both endpoints. Real polynomial quantifier elimination handles stationary continua as well as isolated extrema. The forms (1) and $T$ on each trial integrate exactly by Fourier orthogonality and polynomial antiderivatives. Define $h_j$ by (15) on $v_j$ and take $h_j=0$ when $T[v_j]=0$. Then
$$
 \Lambda_\star=\lim_{n\to\infty}\max_{j\le n} h_j .
 \tag{16}
$$
Periodic smoothing, Fourier truncation and polynomial approximation in transverse $H^2$ give density before repair. The repair tends to zero along any approximating sequence for an admissible field by the uniform embedding. At each field with positive $T$ the quotient is continuous. These observations prove (16). It is a monotone closed-limit representation with no asserted finite-term error rate. The following onset formula provides more direct access to the mechanical parameters.

### 8.2 Second-order continuous budget

Fix the phase and scale of a global minimizer by its free fundamental projection, equal to that of $u_0$. In the sheet-interchange even sector the remaining relative affine displacement is a constant opening. Write $r$ for unit relative opening and $f$ for the even stable complement, excluding the entire first harmonic eigenspace and affine kernel. Let $H_0=(B-\sigma_0G)|_{\mathrm{stable,even}}$. At fixed small $f$ the energy-minimizing constant correction is $-\min(g_0+Cf)$, since the sum of row openings is positive in a neighborhood of the base solution. The two base zeros $P_-=(0,0)$, $P_+=(L/2,o)$ are interchanged by symmetry. Normalized stable fields have a uniform Hölder modulus, so the correction is $-Cf(P_-)+o(\|f\|)$ uniformly: any minimizing point of the perturbed gap tends to the two-point zero set. Define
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

## 9. Discussion and conclusions

The optimal continuous design concentrates stiffness at the outer boundaries of the *permitted* connector strip. A free edge enters through the global buckling field and through the unilateral constraint, while the local compliance governing loss of stiffness between successive connectors is that of an interior plate point. These two roles explain why a coefficient derived from an interior kernel can describe a design whose global critical field is in edge contact.

Three results have distinct design uses. Equation (7) gives the least leading excess stiffness for a specified target and count. Equation (14) gives an attaining allocation, with the asymptotically optimal count divided equally between the rows. Equation (17) explains how allowing contact changes the continuous stiffness needed near first buckling. The proofs permit unequal springs and arbitrary competing sites; they establish an asymptotic optimum and leave the exact best finite-count pattern undetermined.

Positive clearance, fixed prestress and a contact-free neighborhood of each optimal connector row are essential to the proof. The law concerns scalar opening transfer and a periodic elastic instability. A simultaneous zero-clearance limit, shear transfer through a finite footprint, an initially pressurized interface, and post-buckling strength are separate mechanical problems. The stated remainder gives neither a prescribed finite-count tolerance nor a numerical onset threshold.

## References

1. K. J. R. Rasmussen, M. Khezri, B. W. Schafer and H. Zhang. The mechanics of built-up cold-formed steel members. *Thin-Walled Structures* **154** (2020), 106756. [Publisher](https://doi.org/10.1016/j.tws.2020.106756)
2. C. Basaglia, D. Camotim and R. Gonçalves. GBT-based buckling analysis of cold-formed steel built-up section columns. *Thin-Walled Structures* **215** (2025), 113509. [Publisher](https://doi.org/10.1016/j.tws.2025.113509)
3. J. M. Figueiredo, F. M. F. Simões and A. Pinto da Costa. Unilateral buckling of thin plates by complementarity eigenvalue analyses. *Thin-Walled Structures* **205** (2024), 112387. [Publisher](https://doi.org/10.1016/j.tws.2024.112387)
