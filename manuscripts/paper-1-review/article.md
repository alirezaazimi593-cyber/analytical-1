# The stiffness cost of discrete connections in overlapping plates under unilateral contact

## Abstract

We determine the extra normal stiffness required when a connection between overlapping plates is restricted to $N$ points per period. The plates are identical, carry prescribed longitudinal compression and can separate anywhere in the overlap. We allow arbitrary spring positions and positive stiffnesses within a strip of fixed positive edge clearance. Near an isolated free buckling mode, two inequalities on the transverse shape select a unique continuous optimum consisting of two uniform rows. At a fixed target stress in this range, the minimum excess over the continuous budget $K_\infty^\star$ is
$\zeta(3)L^2(K_\infty^\star)^2/(4\pi^3D_r N^3)+o(N^{-3})$,
where $L$ is the period and $D_r$ the relative bending rigidity. The coefficient follows from a lower bound on the force error at arbitrary sites and a matching relaxation calculation for two uniform grids. Each row receives asymptotically half the sites. In one example the excess for 64 aligned sites is 3.02 times the leading estimate. Doubling both overlap and clearance reduces that ratio to 1.58 at the same stress increment. In the fixed-count limit at free buckling, both examples select the middle line for one to three sites and the outermost permitted lines from four sites onwards. Six sites suffice to match the initial slope of the continuous budget. For one and two sites the optimal layouts persist at sufficiently small positive stress increments.

**Keywords** — plate buckling, unilateral contact, connector placement, discrete elastic restraints, spectral optimization

## 1. Introduction

Suppose a continuous line of springs raises the buckling stress of an overlapping plate pair to a specified value. Replacing that line by equally spaced springs of the same total stiffness preserves its work on a constant opening. A buckling field can, however, change between the springs. How much additional stiffness is unavoidable even if the designer can move every spring and choose its stiffness independently?

Built-up member models resolve discrete fastener locations [1], and generalized beam theory allows fastener stiffness to enter the buckling calculation [2]. For plates, complementarity eigenvalue analysis describes constraints that act on only one side [3]. These three ingredients motivate a model in which the springs penalize relative opening but the whole overlap remains subject to nonpenetration.

Support placement has also been studied directly. Hu, Khezri and Rasmussen optimized point-support positions for buckling of Levy-type plates [4]. Tenenbaum and Eisenberger derived an analytical solution for rectangular plates with internal point supports [5]. A related resource constraint arises in buckling of a column on an elastic foundation, where the optimal distribution can change with the available support budget [6]. Here we prescribe the stress and minimize the stiffness needed to stabilize two interacting sheets. We compare the unrestricted measure problem with its best approximation by at most $N$ positive atoms, allowing both locations and weights to change.

Two different approximation errors enter this comparison. Periodic trapezoidal quadrature can integrate a fixed analytic trace with exponentially small error [7]. That estimate alone does not control the additional elastic displacement induced by replacing a line force with point forces. Lower bounds for numerical integration in reproducing kernel spaces [8] provide a useful mathematical context for this second question. In Section 6 the relevant metric comes from the plate compliance. We derive the needed moment bound for the shifted complex forces directly, including the step that permits arbitrary transverse positions.

The effect of spacing on a built-up member depends on which deformation the fasteners restrain. Compression tests on built-up cold-formed sections identify local and distortional modes constrained by the fasteners [9]. The model studied here retains one such constraint, relative normal opening. Unlike the clamped plate obstacle problem [10], both surfaces can move, and a relative affine displacement can change the spring work without bending either sheet.

A further comparison concerns the points used in a quadrature rule. Lower bounds for rules on prescribed point sets [11] address a linear integration error. Here the forces at the sites change as the sheets relax. Section 6 first bounds that change by the excess budget. Only then can one use a one-dimensional moment inequality, separately for each phase harmonic. This reduction accounts for sites displaced transversely from the limiting rows.

The proof links three scales. Translation of the critical field selects the transverse locations. Local variations convert the stability constraint into a bound on the change in spring forces. At short wavelengths the relative compliance of the two sheets fixes the cost of that change.

We fix the target increment before passing to the large-count limit. Section 8 compares this limit with calculations at specified pitches and gives separate bounds for larger stress increments.

## 2. Geometry, energies and inverse problem

### 2.1 Plate pair and contact constraint

Let $x$ have period $L$ and let $\Omega_i=\mathbb T_L\times I_i$. The transverse intervals of the sheets are $I_1=[o-b,o]$ and $I_2=[0,b]$, where $0<o<b$. Their overlap is $0\le y\le o$. Each sheet has thickness $t$, modulus $E$, Poisson ratio $0<\nu<1/2$, and rigidity $D_s=Et^3/[12(1-\nu^2)]$. Put $D_r=D_s/2$. The stress $\sigma$ is uniform longitudinal compression, prescribed independently of the connection design.

Both longitudinal edges of each sheet are free. This is a co-located midsurface model for incremental normal opening, with no eccentric composite bending or membrane slip transfer.

Write $u=(w_1,w_2)$ in the product of periodic $H^2$ spaces and $Cu=g=w_1-w_2$ on the overlap. In a convention omitting the common energy factor $1/2$, define

$$
 B[u]=D_s\sum_i\int_{\Omega_i}
 \big(w_{i,xx}^2+w_{i,yy}^2+2\nu w_{i,xx}w_{i,yy}
       +2(1-\nu)w_{i,xy}^2\big),\qquad
 G[u]=t\sum_i\int_{\Omega_i} w_{i,x}^2 .
 \tag{1}
$$

The sheets initially touch without pressure. The frictionless cone is $\mathcal K=\{u:Cu\ge0\}$ on the entire closed overlap. Common invisible affine motions are quotiented out. A *relative* affine opening $a+cy$ has zero $B$ and $G$ but affects springs and admissibility. It is retained. Use the product $H^2$ quotient norm modulo common affine motions. Point evaluation of $g$ is continuous in this norm. Bending alone does not control relative affine openings.

### 2.2 Stiffness as a design variable

Fix $0<\epsilon<o/2$. The allowed connector set is $\mathcal P=\mathbb T_L\times[\epsilon,o-\epsilon]$. A nonnegative stiffness measure $\mu$ stores $S_\mu[u]=\int_{\mathcal P}g^2\,d\mu$. A point mass $k_i$ is a bilateral linear spring in the opening coordinate. With lengths in mm and forces in N, $k_i$ and $\mu(\mathcal P)$ are in N/mm, and a longitudinal line density is in N/mm$^2$.

For target $\sigma_\star$, let $Q=B-\sigma_\star G$. Define

$$
 K_N^\star=\inf_\mu\{\mu(\mathcal P):\#\operatorname{supp}\mu\le N,\quad
             Q[u]+S_\mu[u]\ge0\ \text{for every }u\in\mathcal K\}.
 \tag{2}
$$

Removing the count restriction defines $K_\infty^\star$. Infima allow merging of coincident springs. The objective accounts for purchased elastic stiffness. Connector strength, pull-out, preload, friction and manufacturing costs would define other design problems.

![Transverse geometry and permitted attachment levels](figures/geometry.svg)

**Figure 1.** The sheet traces in panel A are separated horizontally for clarity. The initial physical gap is zero. Panel B shows the overlap in plan. The lines mark the outermost admissible levels, the circles one possible periodic grid. The phase shift is illustrative. Panels A and B are schematic. Panel C shows the normalized free gap at phases separated by half a period. The shaded interval is the permitted strip. Both limiting rows remain open at every phase.

## 3. Free mode and continuous target stiffness

### 3.1 Free spectrum and geometric conditions

Let $q=2\pi/L$. Assume the first positive free-sheet level $\sigma_0$ is the isolated even fundamental at this longitudinal frequency, simple in the transverse problem. The two sheet amplitudes and the longitudinal sine/cosine pair are retained. A stable complement is taken orthogonal to the free critical modes in $G$. For the relative affine ambiguity in the stable representative use transverse mean and first moment of each sheet at harmonic zero equal to zero. In centered coordinates the free transverse shape satisfies

$$
 D_s(\partial_y^2-q^2)^2\phi=\sigma_0 t q^2\phi,\qquad
 \phi''-\nu q^2\phi=\phi'''-(2-\nu)q^2\phi'=0\quad (y=\pm b/2).
 \tag{3}
$$

Normalize by $tq^2\int\phi^2=1$. Set $a=b/2$, $\eta=\sqrt{\sigma_0 t/(D_s q^2)}$ and $r_\pm=q\sqrt{1\pm\eta}$. The free Rayleigh quotient gives $\sqrt{1-\nu^2}\le\eta<1$ by completing the bending square and testing a constant. The constant fails the free moment condition for $\nu>0$. In the centered transverse coordinate $s$, $\phi=A_-\cosh(r_-s)+A_+\cosh(r_+s)$. The two boundary equations (3) have zero determinant at $\sigma_0$. Their shear equation gives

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

### 3.2 A reference design with two uniform rows

Let $y_1=\epsilon$, $y_2=o-\epsilon$, and $T[u]=\sum_r\int_0^L g(x,y_r)^2dx$. For two uniform rows of density $\Lambda$, define $\sigma(\Lambda)=\inf_{u\in\mathcal K,\,G[u]>0}(B[u]+\Lambda T[u])/G[u]$. For sufficiently small $d=\sigma_\star-\sigma_0>0$ there is a unique small $\Lambda_\star$ for which $\sigma(\Lambda_\star)=\sigma_\star$. Its leading expansion is

$$
 \Lambda_\star=\frac{d}{\mathfrak b}+O(d^2).
 \tag{6}
$$

**Selection of the critical amplitudes.** On the free critical space write the gap as an affine function $h(y)$ plus the real part of $(a_1\phi_1-a_2\phi_2)e^{iqx}$. Nonpenetration requires $h(y)\ge|a_1\phi_1-a_2\phi_2|$. Put $a_S=(a_1+a_2)/\sqrt2$, $a_A=(a_1-a_2)/\sqrt2$. Affine interpolation between the endpoint openings gives

$$
 h(y_1)^2+h(y_2)^2\ge
 \Delta_0^2|a_S|^2+\rho^2\Sigma_0^2|a_A|^2 .
$$

Indeed the left side is $\rho^2(h(0)^2+h(o)^2)+(1-\rho^2)(h(0)+h(o))^2/2$. Apply the two endpoint amplitude bounds and the triangle inequality. The oscillatory contribution to $T/L$ is $(\Delta_\epsilon^2|a_S|^2+\Sigma_\epsilon^2|a_A|^2)/2$, while $G/L=(|a_S|^2+|a_A|^2)/2$. Condition (5) selects the equal-amplitude orbit with constant minimum opening. In the normalization $G[u_0]=L$, its gap is $g_0=\Delta_0+F(y)\cos(qx)$ and $T[u_0]/L=\mathfrak b$.

For $\Lambda>0$ the two rows control both relative affine coordinates. Bending controls the complement of the full affine kernel. The two distinct row values determine an affine opening, and the trace of the affine-free part is bounded by its bending norm. Thus bending and row work together control the relative affine coordinates, so $B+\Lambda T$ controls the norm after removal of the common gauges. For a minimizing sequence at $G=L$, the energy bound gives a weakly convergent subsequence. The cone is weakly closed. Compactness of the embedding into $H^1$ preserves the normalization, and lower semicontinuity gives a global minimizer.

Subtracting its free critical and affine parts leaves a stable component $f$ controlled by the free spectral gap. Comparison with $u_0$ first gives $\|f\|=O(\sqrt\Lambda)$ and bounded row and affine amplitudes. Removing $f$ and adding a constant opening $\|Cf\|_\infty$ gives an admissible reduced trial with row energy differing by $O(\|f\|)$ and geometric work differing by $O(\|f\|^2)$. Reduced optimality then implies $c\|f\|^2\le C\Lambda(\|f\|+\|f\|^2)$, hence $\|f\|=O(\Lambda)$. This gives (6) and convergence to the phase orbit of $u_0$.

Concavity as an infimum of affine functions gives continuity for positive $\Lambda$. For $\Lambda_2>\Lambda_1$, testing the $\Lambda_2$ minimizer $u_2$ at $\Lambda_1$ gives $\sigma(\Lambda_2)-\sigma(\Lambda_1)\ge(\Lambda_2-\Lambda_1)T[u_2]/G[u_2]$. The quotient on the right tends to $\mathfrak b>0$.

### 3.3 Why the two rows have equal mean work

 Interchange the sheets with reversed displacement signs, reflect $y$ about $o/2$, and translate by $L/2$. This involution preserves all forms and the cone. In its odd sector the free wave has row work $\Sigma_\epsilon^2G$. The affine tilt is longitudinally constant and orthogonal to that wave in row work. Eliminating it and absorbing the cross work with the stable complement by the spectral gap yields an odd-sector bilateral lower stress $\sigma_0+\Lambda\Sigma_\epsilon^2-O(\Lambda^2)$. The base trial gives the full upper stress $\sigma_0+\Lambda\mathfrak b$. By (5) the odd form is strictly positive at the critical stress for small $\Lambda$. The even part of any minimizer is feasible by convexity, hence has nonnegative target form. Energy orthogonality forces the odd part to vanish. The two row traces consequently have identical phase-averaged squares.

## 4. Optimal rows and the price of a finite count

**Theorem 1.** Assume the geometry and spectral hypotheses of Sections 2–3, including (5). There exists $d_0>0$ such that for each fixed $0<d<d_0$, as $N\to\infty$,

$$
 \boxed{
 K_\infty^\star=2L\Lambda_\star,\qquad
 K_N^\star-K_\infty^\star
 =\frac{16 L^4\Lambda_\star^2 H_I}{D_r N^3}
 +o(N^{-3}),\qquad H_I=\frac{\zeta(3)}{16\pi^3}.
 }\tag{7}
$$

The continuous budget is attained uniquely by uniform stiffness on the two lines $y=\epsilon$ and $y=o-\epsilon$. Assign each discrete site to its nearer line, resolving ties arbitrarily. For any sequence attaining the leading coefficient, each line receives a fraction tending to $1/2$ of the total available count. Uniform longitudinal grids with counts differing by at most one attain this coefficient. Their origins may be chosen independently.

**Interpretation.** Denote the coefficient of $N^{-3}$ by $A_{\rm th}$. Eliminating the line density gives

$$
 A_{\rm th}=\frac{\zeta(3)}{4\pi^3}\frac{L^2}{D_r}(K_\infty^\star)^2 .
$$

Since $D_r$ has units of force times length, $A_{\rm th}$ has units of stiffness. Doubling the number of sites divides the leading **excess** by eight. The continuous portion of the budget remains unchanged.

The proof also quantifies unequal allocations. If the two assigned counts sum to $N$ and their fractions tend to $\alpha$ and $1-\alpha$ with $0<\alpha<1$, the sharp coefficient relative to the optimum is

$$
 \frac{\alpha^{-3}+(1-\alpha)^{-3}}{16}.
$$

This follows from (12) and the construction (14) with the same limiting fractions. A one-third to two-thirds split therefore costs $243/128$ times the optimal leading excess. A change in the longitudinal offset cannot compensate for this allocation penalty at leading order.

**A test at a specified target.** The smallness of $d$ is used to establish properties that can also be checked directly. Suppose the target lies below the next free level, the uniform pair is critical with positive density, and every normalized critical field has equal row exposures, satisfies (8) and has strictly positive gap on both rows. Then (7) holds at that target. One critical orbit suffices for Section 6. For Section 7 the compactness in Section 7.1 turns strict row positivity on the whole critical set into a common margin. In particular, with a strictly positive odd sector, fixing the phase and magnitude of the even free carrier leaves a strictly convex minimization, so one normalized orbit suffices for both checks.

## 5. Global continuous optimum and admissible local perturbations

### 5.1 Exposure of the permitted boundaries

Put $\theta=2\pi x/L$, let $\tau$ be a phase uniformly distributed on the circle and write $g_\tau(\theta,y)=g(\theta-\tau,y)$ for a two-row critical gap. Use $\langle\cdot\rangle$ for phase average, $\psi(y)=\langle g_\tau^2\rangle$, and $\psi_*=\psi(y_1)=\psi(y_2)>0$. We will need the quantitative estimate

$$
 \psi_*-\psi(y)\ge c\,\operatorname{dist}(y,\{y_1,y_2\})
 \quad (y_1\le y\le y_2). \tag{8}
$$

To pass the strict slope of the limiting exposure to a positive target increment, we first establish convergence of the gap derivatives. Use the same phase and normalization as at onset for all minimizing fields. Let $\mathcal R(v)=(B-\sigma_\star G+\Lambda_\star T)(u,v)$ at a minimizing field $u$. Feasible addition gives $\mathcal R(v)\ge0$ if $Cv\ge0$. For a unit constant relative opening $r_0$, testing $\|Cv\|_\infty r_0\pm v$ bounds $|\mathcal R(v)|$ by $\mathcal R(r_0)\|Cv\|_\infty$. The functional therefore factors through the gap and extends by uniform density of smooth periodic gap traces to a positive functional on continuous openings. Its representing measure is supported on the zero set because $\mathcal R(u)=0$. The mass is $\mathcal R(r_0)=\Lambda_\star\sum_r\int g(x,y_r)dx=O(\Lambda_\star)$. Write $\Lambda=\Lambda_\star$ in the estimates below. Row forces also have total variation $O(\Lambda)$.

At high wave number $k$, scaling the transverse variable by $|k|$ makes the strip energy uniformly coercive in scaled $H^2$ in units $D_s|k|^3$. Point value and slope evaluation are bounded uniformly on scaled intervals of length at least one. Each Fourier load therefore produces a displacement of order $\Lambda |k|^{-3}$ and a physical transverse derivative of order $\Lambda |k|^{-2}$. Both first derivatives are summable. The finitely many low harmonics converge in $C_y^1$ by the energy convergence and one-dimensional embedding. Hence the phase-aligned gaps converge in $C^1$ to $g_0$. The limiting $\psi$ is $\Delta_0^2+F^2/2$, which decreases strictly near $y_1$, increases strictly near $y_2$ and has a strict deficit on the remaining compact interior. The same margins yield (8) for all small positive $d$.

### 5.2 Optimality and local freedom of the gap

Testing each $u_\tau$ against a feasible $\mu$ and averaging gives $\int\psi\,d\mu\ge 2L\Lambda_\star\psi_*$. Inequality (8) proves the first assertion of (7) and confines every optimal continuous design to the two outermost permitted rows. Uniform density there is one attaining design.

Since $\Delta_0>|\Delta_\epsilon|$, there are disjoint narrow bands around the rows where every critical translated gap is bounded below by a positive constant. Fix such bands strictly inside the overlap. On plate fields supported there with clamped transverse cuts the form $Q$ is coercive, by transverse Poincaré on $w_x$ after making the bands sufficiently narrow. Denote this space by $V$ and use norm $Q[v]^{1/2}$. By the continuous embedding into $C^0$, there is a radius independent of phase such that $u_\tau+v\in\mathcal K$ whenever $v\in V$ lies in that ball.

**Uniqueness.** Let $\mu$ attain the same budget as the uniform pair $\mu_\star$. The work difference on $u_\tau$ is nonnegative for each phase and has mean zero by the support conclusion. Continuity gives equality at every phase. On the bands just constructed both signs of a small variation are available for either design. Subtracting the two stationarity equations gives $\int g_\tau Cv\,d(\mu-\mu_\star)=0$ for every $v\in V$. Smooth periodic traces can be prescribed independently on the two lines by transverse cutoffs. Hence $g_\tau(\mu-\mu_\star)=0$ there. Strict positivity on both lines gives $\mu=\mu_\star$.

### 5.3 Short-wave compliance

The two bands are independent in this norm. Their row compliance blocks $R_m^V$ at spatial Fourier index $m$ are positive definite: one can prescribe independent smooth row values in the two bands. As $|m|\to\infty$,

$$
 |m|^3R_m^V\longrightarrow\gamma I,\qquad
 \gamma=\frac{L^2}{32\pi^3D_r}. \tag{9}
$$

Indeed a single infinite strip-interior response has leading symbol $(2\pi D_s)^{-1}\int_{\mathbb R}(k^2+\xi^2)^{-2}d\xi=1/(4D_s|k|^3)$. The two sheet compliances add in relative displacement and point-load Fourier synthesis divides by $L$. Prestress gives a relative $O(k^{-2})$ perturbation. The cutoff estimate in Section 7.1 justifies replacing the interior compliance by its whole-line limit at fixed transverse clearance. With $k=2\pi m/L$ this gives (9). The interior symbol applies even though contact pressure can act at a physical free edge.

## 6. Lower bound for arbitrary spring locations

### 6.1 From stability to a bound on force errors

Use $X_i=(x_i,Y_i)$ for a spring location, reserving $y_1,y_2$ for the two reference levels. Discard zero weights. Write $b_* = L\Lambda_\star$ for one continuous row budget, $K=\sum k_i$, $\delta=K-2b_*$ and $\ell_i=\operatorname{dist}(Y_i,\{y_1,y_2\})$. By the construction in Section 7 it suffices to consider feasible competitors with $\delta=O(N^{-3})$. Their excess work on each translated critical field is $D_\tau=\sum k_i g_\tau(X_i)^2-2b_*\psi_*\ge0$. Its mean is $\psi_*\delta-\sum k_i(\psi_*-\psi(Y_i))$. Since the functions $D_\tau$ are nonnegative and uniformly Lipschitz in $\tau$ and their means tend to zero, $\sup_\tau D_\tau\to0$.

On perturbing $u_\tau$ by $v\in V$, the discrete target form becomes $D_\tau+2l_\tau(v)+A_N[v]$, with $A_N=Q|_V+S_\mu|_V$ and $l_\tau(v)=\sum k_i g_\tau(X_i)Cv(X_i)-\langle p^*_\tau,Cv\rangle$. Here $p^*_\tau$ denotes the **spring force** of the continuous rows, of density $b_* g_\tau\,d\theta/(2\pi)$ on each. The contact pressure vanishes on the test bands.

For a unit test in the negative Riesz direction and any sufficiently small step $s>0$, feasibility implies $2s\|l_\tau\|_{V'}\le D_\tau+Cs^2$, with $C$ uniform because the total budget stays bounded. First let $N$ increase and then let $s$ decrease. This gives $\sup_\tau\|l_\tau\|_{V'}\to0$.

The unconstrained minimizer $v_\tau=-A_N^{-1}l_\tau$ is therefore in that ball. Use $p=\sum_i p_i\delta_{X_i}$ with $p_i=k_i(g_\tau(X_i)+Cv_\tau(X_i))$. Testing stationarity and completing squares gives, in the dual norm $\|p\|_{R^V}=\|C^*p\|_{V'}$,

$$
 \psi_*\delta\ge \sum k_i(\psi_*-\psi(Y_i))+
 \left\langle\sum |p_i-k_i g_\tau(X_i)|^2/k_i+
                 \|p-p_\tau^*\|_{R^V}^2\right\rangle . \tag{10}
$$

For clarity, the identity behind (10) is exact before phase averaging. In the $Q$ inner product on $V$, stationarity reads $Q(v_\tau,w)=-\langle p-p_\tau^*,Cw\rangle$ for every $w$. Thus the decrease from $D_\tau$ equals $A_N[v_\tau]=\|p-p_\tau^*\|_{R^V}^2+\sum_i k_i|Cv_\tau(X_i)|^2$. This explains why the dual norm uses the bare band form even though the displacement minimization includes the springs.

### 6.2 Reduction to two lines

Move each force, retaining its value and phase, to the nearer permitted row. Call the new force $\widetilde p$. The spring layout need not remain feasible under this proof operation. By (8)–(10), $\sum k_i\ell_i=O(\delta)$. For any $1/2<\alpha<1$, the $H^2$ displacement trace is $C^{0,\alpha}$. The mean-square dual norm of the move, after taking the square root, is bounded by a constant times

$$
 \sum k_i\ell_i^\alpha+
 \left\langle\sum |p_i-k_i g_\tau(X_i)|^2/k_i\right\rangle^{1/2}
          \left(\sum k_i\ell_i^{2\alpha}\right)^{1/2}
 =O(\delta^\alpha+\delta)=o(N^{-3/2}).
$$

Consequently $\langle\|\widetilde p-p_\tau^*\|_{R^V}^2\rangle\le\psi_*\delta+o(N^{-3})$. This estimate allows arbitrary transverse placement in the lower bound.

### 6.3 A moment inequality for finitely many sites

**Lemma 1 (complex moments).** Inequality (11) holds for arbitrary complex masses on at most $n$ points, with $n\ge1$. In particular the masses need not have a common phase.

Use $\widehat g_r(j)=L^{-1}\int_0^L g(x,y_r)e^{-ijqx}\,dx$ for a row displacement and the unnormalized integral for a force measure. Appendix B records the corresponding work identity. Let $P_{rj}(m)$ be the spatial Fourier moment at $m$ of the $e^{-ij\tau}$ coefficient of the moved force on row $r$. The reference spring force at this phase harmonic has only spatial index $j$, with moment $b_*\widehat g_r(j)$. Parseval and $R_j^V>0$ imply $P_{rj}(j)\to b_*\widehat g_r(j)$ for every fixed $j$. The other spatial moments cannot all vanish for a finite set of sites. In detail, if a complex measure on at most $n$ circle sites has moments $a_\ell$ and total $a_0$, then, for either sign and $0<t_0<1$,

$$
 \sum_{\ell\ge1}t_0^\ell|a_{\pm\ell}|^2
 \ge |a_0|^2\,\frac{t_0^n}{1-t_0^n}. \tag{11}
$$

To see this, its generating function including the constant term is a sum of Hardy reproducing kernels at radius $\sqrt{t_0}$. The orthogonal complement of their span is the product of the corresponding finite Blaschke factor and $H^2$ of the disk (functions vanishing at the nodes factor by that product). The squared projection norm of the constant function onto the span is $1-|B(0)|^2=1-t_0^n$ for $n$ distinct nodes. Evaluation at zero and Cauchy–Schwarz give (11) after subtracting the constant. Merging sites only strengthens the bound.

### 6.4 Summing over the phase harmonics

For finitely many fixed shifts $|j|\le J$ and any $0<\eta'<1$, positivity at finite indices and (9) give

$$
 R_{j+\ell}^V\succeq (1-\eta')\gamma I
 \frac{\int_0^T u^2e^{-|\ell|u}du}{\Gamma(3)},\qquad \ell\ne0 ,
$$

for a common $T>0$. At high frequencies use the integral to infinity. On the finite remaining set decrease $T$. Apply (11) to demodulated forces on each row with $n=N_r$ assigned sites and $t_0=e^{-u}$. Integration and Parseval bound $\psi_*\delta+o(N^{-3})$ below by

$$
 \sum_{r,|j|\le J}|P_{rj}(j)|^2
 \frac{2(1-\eta')\gamma}{\Gamma(3)}\int_0^T \frac{u^2\,du}{e^{N_ru}-1}.
$$

At $j=0$ the limiting force moment on each row is positive because the mean gap is positive. A bounded $N_r$ would leave a positive lower bound on the right while $\delta$ tends to zero. Once $N_r$ diverges, the integral scales as $2\zeta(3)N_r^{-3}$ by Appendix B. Since $\delta=O(N^{-3})$, each count must grow at least proportionally to $N$. Along a subsequence let $N_r/N\to\alpha_r$. Multiplying by $N^3$, sending $\eta'\downarrow0$ and then $J\to\infty$, and using $\sum_j|\widehat g_r(j)|^2=\psi_*$ yields

$$
 \liminf N^3\delta\ \ge\ 2\zeta(3)\gamma b_*^2
                  (\alpha_1^{-3}+\alpha_2^{-3}). \tag{12}
$$

The count fractions sum to at most one. Strict convexity gives the unique minimum at $\alpha_1=\alpha_2=1/2$.

## 7. An attaining design and stability of its full field

### 7.1 Minimization over the complementary fields

Place $n_r$ equal springs on a uniform grid on row $r$, with $n_1+n_2=N$ and both counts proportional to $N$. Begin with budget $b_*$ on each row. It would be insufficient to test the grids on the continuous critical field alone: a discrete design also admits deformations between adjacent springs.

Write $Q_*=Q+S_*$ for the continuous optimal form. Split a field into its free negative projection $Ea$ at the target and a complement $w\in F_c$ containing both the stable free fields and the relative affine modes. On $F_c$, $H=Q_*|_{F_c}$ is coercive by the free spectral gap and the two distinct rows. Indeed $Q$ controls the stable part and the two row traces then control the remaining affine opening. At fixed $a$ minimize $Q_*$ over admissible $Ea+w$. Call the minimizer $u_a$ and its value $\Phi(a)\ge0$. Strict convexity on $F_c$ gives uniqueness.

For $|a|=1$ these fields form a compact set in the energy norm: boundedness follows from coercivity and feasible constant-opening trials. Changing $a$ by a small amount costs an $O(|\delta a|)$ constant opening to transfer feasibility in both directions. This gives continuity of minimum values, then strong continuity of minimizers by coercivity. All fields on the zero set of $\Phi$ are critical and have a common positive gap in narrow bands around the spring rows. The same holds on a compact neighborhood $U$ of that set.

**Lemma 2 (separation).** The row traces have exponentially decaying Fourier coefficients, uniformly on $U$. For $a\in U$ the constrained equilibrium on $F_c$ has bounded pressure mass. The constant relative opening used in Section 5 belongs to $F_c$, so its test bounds the mass uniformly by compactness. At fixed $a$ let $R(v)=Q_*(u_a,v)$ on $F_c$. Feasible addition gives $R(v)\ge0$ whenever $Cv\ge0$. Testing $\|Cv\|_\infty r_0\pm v$ shows that the induced functional on $C(F_c)$ has norm $R(r_0)$ and attains it on the constant one. Extend it to continuous gaps with the same norm by Hahn–Banach. This extension is positive since, for $0\le h\le1$, its value on $1-h$ is at most its value on one. Its representing measure has uniformly bounded mass. A smooth transverse cutoff supported within the open bands can be realized by the zero longitudinal harmonic in $F_c$. Either sign is feasible for a small step. Such cutoffs exhaust the bands, so the measure vanishes there. Projection constraints involve only low harmonics. We give the high-frequency estimate explicitly because the proof of the upper bound requires a remainder uniform in $a$.

Let $k=|m|q$ and rescale the transverse coordinate to $s=ky$. Denote by $A_k$ the polarized single-sheet form of (A1) with the target geometric work subtracted and the factor $D_s k^3$ removed. Its principal terms control the $H^2$ norm uniformly by $0<\nu<1/2$, and the subtracted displacement term has coefficient $\sigma_\star t/(D_s k^2)$. For large $k$,
$$
 A_k(W,W)\ge c\|W\|_{H^2}^2 .
$$
This holds for free ends as well as clamped cuts. For a unit point source at $s_0$ take $f(s)=\sqrt{1+(s-s_0)^2}-1$ and $V=e^{\lambda f}W$. On the finite scaled interval test the rescaled equation $A_k(W,Z)=\overline{Z(s_0)}$ (using the linear-first convention here) with $Z=e^{2\lambda f}W$. Since $|f'|,|f''|\le1$, the product rule gives
$$
 \left|A_k(e^{-\lambda f}V,e^{\lambda f}V)-A_k(V,V)\right|
 \le C\lambda\|V\|_{H^2}^2,\qquad 0<\lambda\le1 .
$$
Indeed every derivative falling on a weight supplies at least one factor of $\lambda$, and the opposite exponentials cancel. Fix $\lambda$ so that $C\lambda<c/2$. The unit-interval trace inequality bounds $|V(s_0)|$ by $C'\|V\|_{H^2}$ uniformly up to either end. Consequently the inverse kernel for a transverse point load in the Fourier density convention is bounded by
$$
 \frac{C''}{D_s k^3}\exp(-\lambda k|y-y_0|).
$$
A change in the constant absorbs $f(s)\ge |s-s_0|-1$. This estimate integrates against measures of bounded total variation.

For completeness, the leading diagonal coefficient in the free strip is also the whole-line coefficient used in (9). For an interior source multiply the scaled whole-line solution by a smooth cutoff equal to one near the source and zero near both ends. Place its transition at scaled distance at least $k\delta$ for fixed $\delta>0$, with first and second derivatives bounded independently of $k$. The same weighted estimate on the line follows by using bounded smooth truncations of $f$ with uniformly bounded first two derivatives, then taking the limit. Subtracting the weak equation tested with the cutoff times the test field leaves only terms supported on the transition. Cauchy–Schwarz bounds this residual by $O(e^{-\lambda k\delta})$ in the scaled dual norm. Coercivity controls the correction. The argument applies equally to the clamped bands in Section 5. On the whole line the rescaled operator differs from its zero-prestress limit by $O(k^{-2})$ in form norm, giving the same order in the inverse by the resolvent identity.

Apply the separated-source estimate to the pressure. For high harmonics the row traces then solve a two-dimensional linear system with matrix $I+b_*R_m$, where $R_m$ is the free relative compliance in force-moment units. Its inverse is uniformly bounded because $R_m$ is positive and $O(|m|^{-3})$. Thus $|\widehat g_{a,r}(m)|\le C e^{-\beta|m|}$ for some $\beta>0$ uniformly on $U$. This estimate uses positive separation at the connector rows and does not require a smooth contact pressure.

### 7.2 The energy of the grid residual

**Lemma 3 (grid relaxation).** Equation (13) holds uniformly on $U$ for both row counts proportional to $N$, independently of the two grid origins.

Let $\delta S_N$ be the uncorrected grid work minus $S_*$ and $l_{a,N}=\delta S_N(u_a,\cdot)|_{F_c}$. The trapezoidal error in the row square is exponentially small uniformly on $U$. The residual force coefficient at spatial index $m$ equals $b_*$ times the sum of $\widehat g_{a,r}(j)$ for $j\equiv m\pmod{n_r}$, $j\ne m$, with unit phase factors for shifted grids. At high $m$ the row compliance of $H$ has principal term $\gamma |m|^{-3}I$. Adding the uniform springs changes the inverse row response by $O(|m|^{-6})$. Low blocks of $H^{-1}$ are bounded. Therefore

$$
 \|l_{a,N}\|_{H^{-1}}^2=
  2\zeta(3)\gamma b_*^2\sum_r n_r^{-3}\psi_r(a)+o(N^{-3}),
 \qquad \psi_r(a)=\sum_j|\widehat g_{a,r}(j)|^2. \tag{13}
$$

For a direct justification, retain $|j|\le M$ first. Distinct retained frequencies do not alias on the same row for $n_r>2M$. The principal matrix is diagonal even when aliases from different rows coincide. Summing $|j+\ell n_r|^{-3}$ over nonzero $\ell$ gives $2\zeta(3)n_r^{-3}[1+o(1)]$. For $M<|j|<n_r/2$, weighted alias energy is bounded by $C n_r^{-3}$ times the squared Fourier tail, by distinct residues. The remaining frequencies, including the Nyquist endpoints, are exponentially small in the compliance norm by absolute summability of the compliance blocks and the uniform trace decay. This proves (13) uniformly by first taking $N\to\infty$ and then $M\to\infty$.

One can quantify the remainder in (13). Section 7.1 gives a block error $O(|m|^{-5})$ after removal of the principal diagonal term. For $|j|<n/2$ the two aliases at $\ell n\pm j$ with $\ell\ge1$ contribute a combined scalar weight $2(\ell n)^{-3}+O(j^2(\ell n)^{-5})$ by Taylor's theorem. The block error, including cross terms bounded by the sum of the two squared components, costs $O(N^{-5})$ after summation. Uniform exponential decay bounds the second frequency moment and the discarded tail. Thus (13) has error $O(N^{-5})$ for count fractions bounded below.

Moreover the trace on an interior row belongs to the periodic Sobolev space $H^{3/2}$ with bounded trace operator. This space is an algebra, as follows by convolution using the summability of absolute Fourier coefficients and the triangle inequality for the frequency weights. For a product $h$ of two traces, the grid error in its mean is bounded by
$$
 \sum_{\ell\ne0}|\widehat h(\ell n)|
 \le (2\zeta(3))^{1/2} n^{-3/2}\|h\|_{H^{3/2}},
$$
using weights $(1+m^2)^{3/2}$ in the squared norm. This bound is independent of the grid origin.

### 7.3 Restoring stability for every admissible field

**Lemma 4 (stability).** A positive sequence $\eta_N\to0$ exists for which (14) makes the grid feasible on the entire cone for all sufficiently large $N$.

Increase the purchased budget of row $r$ to

$$
 b_{r,N}=b_*+2\zeta(3)\gamma b_*^2n_r^{-3}+\eta_N N^{-3}.
 \tag{14}
$$

Here $\eta_N$ has units of row stiffness. The estimate below gives a specific choice. Appendix B gives a direct test for a specified count. The additional work cancels (13). The increment changes the residual by only $O(N^{-3})$ in the dual norm.

The row grid forms converge in operator norm on the energy space by uniform Hölder continuity of bounded traces. Hence the corrected complement $H_N=(Q+S_N)|_{F_c}$ is coercive and its inverse converges to $H^{-1}$. For any admissible $u_a+v$ at the same $a$, the variational inequality gives $Q_*(u_a,v)\ge0$. With $\delta S$ now the corrected work difference, completion of squares yields

$$
 (Q+S_N)[u_a+v]\ge
 \Phi(a)+\delta S[u_a]-\|\delta S(u_a,\cdot)\|_{H_N^{-1}}^2 .
$$

On $U$ this is nonnegative for large $N$ by (13)–(14) and the positive lower bound on $\sum_r\psi_r(a)$ near the critical set. Away from a smaller neighborhood $\Phi$ has a strictly positive margin. Operator convergence and compactness suffice. The case $a=0$ follows from complement coercivity. Positive homogeneity covers all amplitudes. Taking $n_r=N/2+O(1)$ and summing (14) gives $16\cdot2\zeta(3)\gamma b_*^2$ as the upper coefficient, equal to (12). Substitution of (9) proves (7).

In particular one may take $\eta_N=b_*/N$. Indeed the trace estimate gives $\|H_N^{-1}-H^{-1}\|=O(N^{-3/2})$ by the resolvent identity. The uncorrected residual has norm $O(N^{-3/2})$, so changing the inverse or adding the $O(N^{-3})$ residual correction changes its squared dual norm by $O(N^{-9/2})$. The grid error on the unperturbed row squares is exponentially small. The positive margin $b_*N^{-4}\sum_r\psi_r(a)$ therefore dominates all remainders on $U$. This gives an explicit asymptotically sufficient purchase without specifying the first feasible count.

## 8. Analytical evaluation and order of limits

### 8.1 Exact target specification

The scalar $\Lambda_\star$ at fixed $d$ is the contact-constrained two-row stiffness. Its exact characterization, after the location optimization has been eliminated, is

$$
 \Lambda_\star=\sup_{u\in\mathcal K,\ T[u]>0}
         \frac{(\sigma_\star G[u]-B[u])_+}{T[u]}. \tag{15}
$$

Fields with $T=0$ have nonnegative target form in the target interval of the theorem, by feasibility of the continuous optimum. A bilateral Green determinant by itself does not evaluate (15).

An exact convergent representation can also be given using a finite polynomial optimization at each term, with exact input constants or arithmetic over their ordered coefficient field. Nondimensionalize each axis and enumerate all pairs of finite trigonometric polynomials in $2\pi x/L$ with polynomial transverse coefficients and rational real coefficients. For a definite enumeration at stage $n$, allow Fourier and transverse degrees at most $n$ and rational coefficients $p/q_0$ with $|p|\le n$, $1\le q_0\le n$ in fixed dimensionless coordinates. Append previously unlisted trials in lexicographic coefficient order, with rational numbers in lowest terms and zero padding for the coefficient arrays. Index the resulting list by $j$ in (16).

For each pair add the constant relative opening $[-\min C u]_+$ on the closed overlap, and denote the repaired trial by $v_j$. Its minimum gap before repair is an algebraic extremum over the input coefficient field: substitute the circle coordinates $(c,s)=(\cos\theta,\sin\theta)$ and minimize a polynomial on $c^2+s^2=1$ and the closed transverse interval, including both endpoints. Real polynomial quantifier elimination handles stationary continua as well as isolated extrema. The forms (1) and $T$ on each trial integrate exactly by Fourier orthogonality and polynomial antiderivatives. Define $h_j$ by (15) on $v_j$ and take $h_j=0$ when $T[v_j]=0$. Then

$$
 \Lambda_\star=\lim_{n\to\infty}\max_{j\le n} h_j .
 \tag{16}
$$

Periodic smoothing, Fourier truncation and polynomial approximation in transverse $H^2$ give density before repair. The repair tends to zero along any approximating sequence for an admissible field by the uniform embedding. At each field with positive $T$ the quotient is continuous. These observations prove (16). It is a monotone variational limit with no asserted finite-term error rate. The following onset formula provides more direct access to the mechanical parameters.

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

### 8.4 How early does the inverse cube describe a grid?

Take $E=200000$ MPa, $\nu=0.3$, $t=1.5$ mm, $b=150$ mm, $o=20$ mm, $L=1000$ mm and $\epsilon=5$ mm. The permitted rows are 10 mm apart. The free stress is approximately $1.4938330220712622$ MPa. The free shape satisfies (5), with $\mathfrak b\approx0.04816937$ in the normalization of Section 3. We hold the target increment at $10^{-6}$ MPa.

The [directed continuum calculation](../../verification/analytical_validation/CERTIFIED.md) gives $K_\infty^\star\approx0.041581509354$ N/mm and $A_{\rm th}\approx0.000542206573$ N/mm. To assess the approximation, consider equal aligned grids with $N/2$ springs per row. Define

$$
 R_N=\frac{N^3(K_N^{\rm grid}-K_\infty^\star)}{A_{\rm th}},
 \qquad K_N^{\rm grid}=2L\Lambda_N^{\rm grid}
$$

using (B1). The exposure and gap checks in Section 5 of the linked continuum calculation put this target in the range of the test following Theorem 1. Table 1 reproduces intervals obtained for this particular grid. The calculation bounds the continuous and grid problems separately before forming the difference. The rounded budgets above are insufficient for reproducing the table by subtraction.

**Table 1.** Excess stiffness of aligned grids relative to the leading term.

| Total sites $N$ | Pitch on each row (mm) | Enclosure of $R_N$ |
|---:|---:|---:|
| 8 | 250 | 11.904874341–11.904874342 |
| 16 | 125 | 8.841207530–8.841207531 |
| 32 | 62.5 | 5.700822951–5.700822957 |
| 64 | 31.25 | 3.018066514–3.018066539 |
| 128 | 15.625 | 1.577178758–1.577179006 |
| 256 | 7.8125 | 1.091954058–1.091955177 |
| 512 | 3.90625 | 1.002664330–1.002673270 |
| 1024 | 1.953125 | 0.999758017–1.000035627 |

At 64 sites the excess is still about three times its asymptotic estimate. At 512 sites the relative discrepancy in the excess is below $0.27\%$, but the excess itself is only about $4.05\times10^{-12}$ N/mm. The last interval contains one, so these data do not establish the sign of the remainder at 1024 sites. None of the entries establishes that the aligned grid minimizes the budget at that finite count.

The [independent finite-strip calculation](../../verification/analytical_validation/FINITE_STRIP.md) illustrates the resolution needed for this comparison. With 480 transverse elements, raising the longitudinal cutoff from 512 to 2048 changes the estimated $R_{1024}$ from about 0.784 to 0.972. Resolving the free mode accurately is only one part of the calculation. The high harmonics generated by individual springs determine the small budget difference.

![Allocation penalty and grid convergence](figures/cost.svg)

**Figure 2.** Panel A shows the sharp relative penalty from Section 4 for a prescribed limiting split. Panel B shows the midpoints of the grid enclosures in Section 8.4 on a doubling sequence. Interval widths are smaller than the markers. The dashed lines mark unity. Panel A compares two leading coefficients, while panel B compares a finite grid with its own asymptote.

At the same increment, doubling the overlap and clearance to 40 and 10 mm gives $K_\infty^\star\simeq0.01480074744548$ N/mm. The enclosures for $R_{64}$ and $R_{256}$ are $[1.576234608,1.576235124]$ and $[1.002713625,1.002726214]$. The two examples have the same pitch at a given count. A pitch alone cannot specify the accuracy of the approximation. In both cases the interval tests at $0<d\le10^{-6}$ MPa give a positive exposure margin and a positive row gap. With the normalization of Section 3, the row gap exceeds 0.03965 and 0.10296, respectively. These are modal amplitudes, not measured separations.

### 8.5 Stiffness bounds at larger stress increments

The distinction between total budget and excess becomes important away from onset. Table 2 bounds the total continuous budget at increments up to 14,000 times the increment in Section 8.4. The lower bound tests every permitted design. The upper bound gives a sufficient purchase on the two uniform rows. Neither bound uses an extrapolation of (7).

| $d$ (MPa) | $o=20$, $\epsilon=5$ mm | $o=40$, $\epsilon=10$ mm |
|---:|---:|---:|
| 0.001 | [43.58, 196.61] | [15.77, 71.58] |
| 0.005 | [272.11, 1232.93] | [107.52, 493.99] |
| 0.010 | [790.38, 3614.95] | [394.36, 1883.56] |
| 0.014 | [1736.02, 8070.17] | [1665.42, 9601.98] |

**Table 2.** Bounds on $K_\infty^\star$ in N/mm, rounded outwards. The intervals reflect the difference between the tests in Appendix D. They are not numerical error bars on an estimated optimum.

At $d=0.014$ MPa the first geometry requires at least 1736 N/mm. The linear term in (6) alone would predict about 581 N/mm. This discrepancy concerns the baseline purchase, before any finite-count correction. The bounds do not resolve the ranking of the two geometries at this increment.

## 9. Discussion and conclusions

The placement and count decisions have different mechanical origins. The critical opening, averaged over longitudinal translations, selects the two outermost permitted levels. At either level there is a neighborhood in which the sheets remain separated for the critical family. A point spring there excites the short waves of an interior plate. Their compliance decays with the inverse cube of wave number. The moment bound in Section 6 makes this local response unavoidable even for irregular sites with independently chosen stiffnesses.

For a prescribed target in the theorem's range, the design calculation begins with the continuous row problem (15). Once the budget is known, (7) gives the leading penalty for a total count and (14) distributes that penalty between rows. For a specified finite grid, (B1) provides a separate stability test. The benchmark shows why the leading term alone cannot certify a coarse design.

Two restrictions matter in interpreting the result. First, the clearance stays positive as $N$ increases. Moving a row toward a free edge on the scale of the pitch changes the local compliance problem. Second, the target is fixed as the count increases. The theorem does not rank all layouts with a small prescribed number of screws as the target approaches free buckling. In particular, the equal count split is an asymptotic conclusion.

At fixed count two the order of limits changes the placement decision. Appendix E proves that the unique optimal limiting design in both examples places two equal springs on the middle line half a period apart. Its cost divided by $d$ tends to 46703.66745 and 16631.87943 N/(mm MPa), respectively. In contrast, a design restricted to the two outermost levels has a strictly larger leading cost by compactness. The proof tests the gap throughout the overlap. Checking only its two endpoints gives a different coefficient.

Appendix F gives the fixed-count coefficients. In these examples the transition from a middle line to two outer lines occurs between three and four sites at onset. The fifth site changes the optimal stiffness split. The sixth removes the remaining first-order deficit. These count thresholds apply to the stated geometries and variable stiffnesses. For one and two sites Appendix G proves that the exact optimal locations persist over a nonzero stress interval. Its endpoint is unknown.

Finally, the design variable is incremental normal stiffness under prescribed compression. A prediction for a fabricated connection would require a model for the load path, the fastener footprint and its force–displacement law, together with the relevant geometric imperfections. The calculated stiffness budget is a property of the stated stability model.

## Data and code availability

The [computational supplement](../../verification/analytical_validation/) contains the interval calculations, finite-strip comparison and input data. The two geometries use the same sheet and period. The [reproduction instructions](README.md) specify the counts, cutoffs and checks for Tables 1 and 2. No experimental data enter the estimates.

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

Explicitly $\phi_1(y)=\phi(y+a-o)$ and $\phi_2(y)=\phi(y-a)$. At $0,o$ the complex gap amplitudes are $z_\mp=(\mp\Delta_0 a_S+\Sigma_0 a_A)/\sqrt2$. Thus $|z_-|^2+|z_+|^2=\Delta_0^2|a_S|^2+\Sigma_0^2|a_A|^2$ and $|z_-|+|z_+|\ge|z_+-z_-|$. Substitution into the affine interpolation identity in Section 3 gives its bound without assuming real or in-phase modal amplitudes. At the two spring rows use the same formulas with subscript $\epsilon$. The factor $1/2$ in oscillatory row and geometric work comes from $\int_0^L\cos^2(qx)\,dx=L/2$.

The assumptions admit an open parameter range. Fix a width and wavelength satisfying the strict isolation check, fix $0<\epsilon/o<1/2$, and let $o$ approach $b$ from below. The two shifted shapes then coincide in the limit, so both $\Delta$ values tend to zero while both $\Sigma$ values stay positive. Continuity gives both strict tests in (5) for sufficiently close, distinct widths. A representative base field is $(\phi_1\cos(qx)+\Delta_0/2,\ \phi_2\cos(qx)-\Delta_0/2)$.

## Appendix B. From work to the sharp coefficient in (7)–(14)

For row traces use $\widehat g(m)=L^{-1}\int_0^L g(x)e^{-imqx}dx$. For a force **measure** use $p(m)=\int e^{-imqx}dp(x)$, so a discrete force at $x_0$ has moment $p\,e^{-imqx_0}$ and the work is $\sum_m\overline{p(m)}\widehat g(m)$ for the corresponding complex pairing. Thus a compliance defined for a unit line-density harmonic is divided by $L$ in the force-moment metric. The single-sheet transverse Fourier integral is $1/(4D_s|k|^3)$ since $\int_{\mathbb R}(1+s^2)^{-2}ds=\pi/2$. Adding the sheets, dividing by $L$ and substituting $k=mq$ gives precisely (9). In particular neither row count nor a second factor of two for real Fourier phases belongs in $\gamma$.

For (10), the equation for $v_\tau$ reads $Q(v_\tau,w)=\langle p_\tau^*-p,Cw\rangle$ for $w\in V$. Consequently $\|p-p_\tau^*\|_{R^V}^2=Q[v_\tau]$ and $\sum |p_i-k_i g_i|^2/k_i=S_\mu[v_\tau]$. The minimum of the perturbed quadratic at this feasible point is $D_\tau-Q[v_\tau]-S_\mu[v_\tau]\ge0$. Average and insert the identity for $\langle D_\tau\rangle$ to obtain (10). The dual quantity is a seminorm on all force measures. Only the induced functional on $V$ is measured.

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

For (13), an unshifted grid of $n$ points acts on a trace mode by $n^{-1}\sum_{i=0}^{n-1}e^{2\pi i(j-m)i/n}=\mathbf1_{n\mid(j-m)}$. Adding an origin $\theta_r$ multiplies this by $e^{i(j-m)\theta_r}$. Subtracting the continuous work removes $j=m$. The squared force scale is $b_*^2$. The two tails give $2\sum_{\ell>0}\ell^{-3}$. This independently reproduces the coefficient in the upper bound.

**Reproducing the attaining design at a specified count.** The explicit margin in (14) suffices for all sufficiently large counts. To test a given count directly, use the following common-density construction. For $N\ge2$ take $n_1=\lfloor N/2\rfloor,\ n_2=N-n_1$ and set

$$
 T_N[u]=\sum_{r=1}^2\frac{L}{n_r}\sum_{i=0}^{n_r-1}g(x_{ri},y_r)^2,\quad
 x_{ri}=L(i/n_r+\theta_r/(2\pi))\pmod L,\quad
 \Lambda_N^{\mathrm{grid}}=\sup_{\mathcal K,\,T_N[u]>0}
 \frac{(\sigma_\star G[u]-B[u])_+}{T_N[u]}. \tag{B1}
$$

If a field with $T_N=0$ has negative target energy, no finite stiffness on that grid suffices. For sufficiently large $N$ Section 7 excludes this case. The exact common-density design has $k_{ri}=L\Lambda_N^{\mathrm{grid}}/n_r$. Compute the supremum as the limit (16) using $T_N$ in place of $T$. It is a one-sided, convergent characterization without a certified truncation error. The budget $2L\Lambda_N^{\mathrm{grid}}$ is bounded below by (7) and above by twice the larger corrected row budget (14): raising either smaller budget preserves feasibility. The two corrections differ by $O(N^{-4})$ because the counts differ by at most one. The exact grid design therefore attains the same leading coefficient. At a fixed finite count, using the continuous budget on the grid can leave the target unstable.

## Appendix C. Explicit strip calculation of the second-order coefficient

This appendix gives a second route to $J$ in (17), including the zero-frequency contribution and the subtraction at the critical pole. Use physical transverse coordinates and $s_1=1,s_2=-1$. For a sheet $i$, $\delta_z$ denotes the transverse evaluation functional at $z\in I_i$. On the even stable space the functional $z$ of Section 8.2 equals the restriction of a reflection-invariant functional on the full space given by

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

Take endpoint sources by interior limits. The interior shear $D_s[W'''-(2-\nu)k^2W']$ at a loaded left edge is $+1$ for a positive unit force, and at a loaded right edge is $-1$. These signs follow by integration by parts. $W,W',W''$ are continuous at an interior force and $D_s[W''']=1$ there. These conventions preserve reciprocity.

The constant harmonic has balanced resultant and first moment on each sheet. Its unit moment diagram rises linearly from zero to $\epsilon$, stays constant to $o-\epsilon$, and falls linearly to zero at $o$, up to an immaterial overall sign. Complementary energy gives $U_{i0}=\Delta_0^2(o\epsilon^2-4\epsilon^3/3)/D_s$. At $m=1$ the normalization $tq^2\int\phi_i^2=1$ gives a pole residue $|\langle h_{i1},\phi_i\rangle|^2$. For sheet 1 the two row terms in (C2) pair with $\phi_1$ to give $\Delta_\epsilon^2/2$ and the endpoint terms give $\Delta_0^2$. Both differences reverse for sheet 2 and so does $s_i$. Thus the pairing is $\mathfrak b/2$ on each sheet. With the normalization in (3), the singular part at $\sigma_0-\delta$ is therefore $\mathfrak b^2/(4\delta)$ per sheet and per signed harmonic. This gives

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

The inverse pole is simple in the spectral parameter in each sheet and phase. Projecting out the normalized first mode gives exactly the finite part in (C4), since the other eigenvectors are $G$-orthogonal to it. The factor $L$ from integrating Fourier work cancels the $1/L$ in the definition of $J$. The factors 2 now count positive and negative longitudinal harmonics. The variational derivation of (17) gives $d=\mathfrak b\Lambda-J\Lambda^2+o(\Lambda^2)$. Inverting this scalar relation gives $+J/\mathfrak b^3$, and squaring yields $2J/\mathfrak b^4$ in (18).

A tail bound allows independent truncation of (C4). Choose $M\ge1$ with $(M+1)qb\ge1$ and set $c=\min\{1-\nu^2-\sigma_0t/[D_s(M+1)^2q^2],\,2(1-\nu)\}>0$. For $m>M$, rescale by $|k|$ in (A1). The target energy controls $cD_s|k|^3(\|W\|_2^2+\|W'\|_2^2)$ in scaled variables. On a scaled unit interval containing any source, $|W(y)|^2\le2(\|W\|_2^2+\|W'\|_2^2)$ by the fundamental theorem of calculus. Each high-harmonic load in (C2) has total variation $2\Delta_0$. Duality, two sheets, two frequency signs and $\sum_{m>M}m^{-3}\le1/(2M^2)$ therefore give

$$
 0\le J-J_{\le M}\le\frac{16\Delta_0^2}{cD_s q^3 M^2}. \tag{C5}
$$

This bounds only the omitted Fourier tail. A determinant root approximation, subtraction near a pole and finite-precision evaluation of (C3) require their own error control.

**Evaluation sequence.** Specify $b,o,L,t,E,\nu,\epsilon$. Identify and normalize the lowest mode by (A1)–(A2) and (4). Check (5). Compute $\mathfrak b$ and, if a second-order onset budget is wanted, (C2)–(C5). For an exact fixed target use (15)–(16). (17) is its small-$d$ expansion. Insert the resulting line stiffness in (7), using the total count of both rows. Use (B1) for the specified finite grid. Neither the little-$o$ in (7) nor the one-sided limit (16) provides a universal finite-count or fixed-target accuracy tolerance.

## Appendix D. Bounds for the total budget

Write $\Gamma$ for the gap above $\sigma_0$ on the stable complement. A lower bound follows from Appendix A by taking the smaller of the zero-mean fundamental bound and the bound for the second longitudinal harmonic, then subtracting $\sigma_0$. Suppose a feasible field $w$ vanishes in relative opening throughout the permitted strip, with $B[w]\le(\sigma_0+d_U)G[w]$ and $d<d_U<\Gamma$. Use a trial whose free projection is the equal-sheet carrier of $u_0$, after scaling and translation. Then $G[w]\le L/(1-d_U/\Gamma)$ by the gap. Apply the target test to $w+s u_0$ for $s\ge0$, translating both fields together and averaging. The constant is at most $(d_U-d)G[w]$, the linear term is $-2sdL$, and the quadratic coefficient is at most $K\mathfrak b/2-dL$. Nonnegativity gives
$$
 K_\infty^\star\ge\frac{2Ld}{\mathfrak b}
 \left(1+\frac{d(1-d_U/\Gamma)}{d_U-d}\right). \tag{D1}
$$
For Table 2 the two trial increments are 0.021014 and 0.015981 MPa. The piecewise polynomials in the accompanying rigid-field calculation match value and slope at each join. With $z=y-o/2$ and $V=C(|z|-o/2+\epsilon)_+^2$ their gap on the overlap is $V(1+\operatorname{sign}(z)\cos(qx))^2$. The reflected sheets have equal fundamental projections. This construction permits opening outside the strip. The quotient is bounded by direct polynomial integration.

For the upper bound take the first harmonic on one sheet. Let $C_-$ and $C_+$ be the stable compliances at the target for the difference and sum of the two row evaluations. Compute them by (C3), adding $\phi_i\otimes\phi_i/d$ to remove the negative free mode. In the even and odd sectors of Section 3.3 the fundamental trace on one row is respectively the difference and sum of the two evaluations on one sheet. The opposite row has the same amplitude in modulus. With a unit free carrier the stable correction to a row amplitude is bounded by $\sqrt{C_\pm}X$, where $X^2$ is the stable fundamental target work divided by $L$. Indeed the factor two for the reflected sheet cancels the longitudinal mean of the squared cosine. The same bound holds for the complex amplitude by applying it to both components.

The even projection of an admissible field has nonnegative gap. For a nonnegative trace $g$ of first harmonic amplitude $f$, rotate the phase and use $|f|\le2\langle g(\cos)_+\rangle\le\langle g^2\rangle^{1/2}$. The odd projection only gives $\langle g^2\rangle\ge|f|^2/2$. Hence the target work divided by $L$ in either sector is bounded below by
$$
 -d+X^2+c\Lambda(a-\sqrt{C}X)_+^2,
$$
where $(c,a,C)=(2,\Delta_\epsilon,C_-)$ or $(1,\Sigma_\epsilon,C_+)$. Other harmonics have nonnegative elastic minus geometric work. Fields with zero carrier need no estimate. Minimizing in $X$ and adding the orthogonal sectors shows that, for positive denominators,
$$
 K_\infty^\star\le
 \frac{2Ld}{\min\{2(\Delta_\epsilon^2-dC_-),\,\Sigma_\epsilon^2-dC_+\}}. \tag{D2}
$$
This argument certifies feasibility without assuming that either sector has a prescribed contact set.

## Appendix E. Two sites at the onset of buckling

Use the two geometries of Section 8, with all positions and positive strengths free. Write $v=2y/o-1$, $P=F/\Delta_0$, $S=(\phi_1+\phi_2)/\Sigma_0$ as functions of $v$, and $\chi=(\Delta_0/\Sigma_0)^2$. For $0\le z\le1$ put
$$
 T(z)=\frac{1+P(z)}{S(z)+z},\qquad
 \tau=T(z_*),\qquad
 P'(z_*)[S(z_*)+z_*]=[1+P(z_*)][1+S'(z_*)]. \tag{E1}
$$
Primes here mean derivatives in the dimensionless coordinate. The root in $(0,1)$ is unique.

**Theorem 2.** At fixed count two, as $d\downarrow0$,
$$
 K_2^\star=\frac{Ld}{\Delta_0^2}(1+\chi\tau^2)+O(d^2). \tag{E2}
$$
The unique layout attaining this first-order coefficient, up to translation and interchange, has equal weights, both heights $o/2$ and longitudinal separation $L/2$. Every sequence optimal to first order approaches this family.

**Shape estimates.** The positive hyperbolic sums in Section 3 give $P(1)=S(1)=1$, $P$ odd, $S$ even, with nonnegative derivatives on $[0,1]$. Direct interval substitution gives
$$
 P'(0)>.995,\quad S(0)>.997,\quad S'(1)<.01,\quad
 0<\chi<.001,\quad P'''(0)S(0)>P'(1)S''(1)+2S'''(1).
$$
Thus the numerator $N$ of $T'$ with denominator $(S+z)^2$ satisfies $N''=P'''(S+z)+P''(1+S')-P'S''-(1+P)S'''>0$. The same substitution gives $N(0)<0<N(1)$. Hence there is one crossing, a strict minimum of $T$, and $.99<\tau<1$ since $P(z)\ge.995z$ and $T(1)=1$. The two values of $\tau$ are approximately $0.999933795$ and $0.999721312$, respectively.

**Reduction to free fields.** In units of $\Delta_0$ write the free gap and normalization as
$$
 H+Dv+(P(v)a+S(v)b)\cdot n,\qquad
 G/L=|a|^2+\chi|b|^2,\qquad n=(\cos qx,\sin qx).
$$
Here $a,b$ are real two-vectors local to this proof. For a probability on the sites let $J$ be the minimum physical mean square gap at unit normalization $G/L=1$, subject to $H+Dv\ge|Pa+Sb|$ everywhere. The minimum exists and depends continuously on the design. Indeed $H\ge|D|$, the oscillatory part is uniformly bounded and the permitted strip has $|v|\le1/2$, so large $H$ can be discarded uniformly.

A free trial requires $KJ\ge Ld$. Conversely at unit carrier normalization the stable component has target work $X^2$ controlling its squared energy norm uniformly for small $d$. Absorb the relative affine part into the free field. Removing the stable component and adding a constant opening to repair contact changes the root mean square gap by at most $C X$, uniformly in the design, by the trace bound. Total target work is therefore at least
$$
 -Ld+X^2+K(\sqrt J-CX)_+^2\ge -Ld+\frac{KJ}{1+KC^2}.
$$
Zero carrier needs no estimate. Thus maximizing $J$ determines the leading cost, with a quadratic remainder wherever $J$ is bounded away from zero.

**Middle pair.** By homogeneity set $H=1$, possible since $H=0$ forces both endpoint amplitudes to vanish. Write $A=|a|$ and resolve $b$ along $a$ with scalar component $u\ge0$, reflecting the transverse coordinate if necessary. For $A=0$ choose the axis along $b$. The endpoint tests give $A\le1$, $D\ge A+u-1$ and $|a+b|+|a-b|\le2$. The last inequality describes the ellipse with foci $\pm a$, so $u\le1$ and $|b|^2-u^2\le(1-A^2)(1-u^2)$, also in the degenerate case $A=1$. Project the constraint at $-z_*$ along this axis. It gives
$$
 (S(z_*)+z_*)u\le 1+P(z_*)A+z_*(1-A),
 \qquad u\le\tau+1-A .
$$
Consequently $|b|^2\le\tau^2+4(1-A)$ and $A^2+\chi|b|^2\le1+\chi\tau^2$. The equal antipodal middle pair has normalized mean square at least one in these units, since its oscillations cancel in the mean.

For any unit $e$ take $a=e$, $b=\tau e$, $D=\tau$. This field is feasible. At $v=-z$ the upper amplitude inequality follows from $\tau\le T(z)$ and the lower one from $P(z)\le z\le S(z)$. At $v=z$ use $P(z)\le z$, $S(z)\le1$ and $\tau\le1$. Taking $e$ perpendicular to the pair makes both gaps one. Hence $J=\Delta_0^2/(1+\chi\tau^2)$ there.

**All competing layouts.** Keep this trial and write $B(v)=P(v)+\tau S(v)>0$ on the permitted strip. If both sites are in one closed half, reflect to make their heights nonpositive and take $e$ with both phase projections nonpositive. Both gaps are at most one and any off-center site gives strict inequality. For mixed heights reflect and reorder to write them as $-x,y$ with $0<y\le x\le1/2$. Put $c=\tau y/B(y)<1$. Choose $e\cdot n_2=-c$ and the sign of the perpendicular component so $e\cdot n_1\le-c(n_1\cdot n_2)\le c$. Since $B(-x)<B(y)$, the first gap is strictly below one and the second equals one. Thus no off-center design ties the middle pair.

At the center, two directions which are not opposite admit a common strictly negative projection. For opposite directions of weights $w,1-w$, the mean square is $1+2(2w-1)s+s^2$ with $s=\tau S(0)e\cdot n_1$. Small signed $s$ improve the test unless $w=1/2$. This also excludes a single site. Compactness and continuity of $J$ now give the sequence assertion. Appendix G addresses persistence at positive stress increments.

**One site.** With the notation of (E1), $S_c=S(0)$, the maximum of $J$ for a single site is
$$
 J_1=\frac{\Delta_0^2(1-S_c\tau)^2}{1+\chi\tau^2}. \tag{E3}
$$
Only the middle line attains it. To prove the lower bound there, scale $|a|=1$, set $t=|b|$ locally, and reflect to make $a\cdot b\ge0$. The endpoint conditions give $H\ge\max(1,t)$. We need a lower bound on $(H-S_ct)/\sqrt{1+\chi t^2}$. For $t\le\tau$ the bound from $H\ge1$ decreases to the required value. For $t\ge2$ the bound from $H\ge t$ increases from a strictly larger value, and its limit covers $a=0$.

For $\tau\le t\le2$ put $z=z_*$ and $c=a\cdot b/t$. Interpolation of the actual constraints at $1,-z$ gives
$$
 (1+z)H\ge z|a+b|+|S(z)b-P(z)a|.
$$
Projection along $b$ gives $|S(z)b-P(z)a|\ge S(z)t-P(z)c$. Furthermore $|a+b|\ge t+c+(1-c^2)/6$ by rationalizing the square root. Since $z-P(z)\le.005z$, the sum is at least $z(1+t)+S(z)t-P(z)$. Hence $H-S_ct\ge d_0+d_1t$ with
$$
 d_0=\frac{z-P(z)}{1+z},\qquad d_1=\frac{z+S(z)}{1+z}-S_c .
$$
The interval tests give $d_1>2\chi d_0>0$ and $2(1-S_c)/\sqrt{1+4\chi}>(1-S_c\tau)/\sqrt{1+\chi\tau^2}$. The normalized affine lower bound is therefore increasing up to $t=2$, and at $\tau$ it is exact by (E1). The trial above with $e$ opposite the site direction attains (E3). At a noncentral site the same trial and its transverse reflection give mean gap $1-\tau S(v)<1-\tau S_c$. At least one of the two nonnegative gaps is strictly smaller, proving strict loss.

## Appendix F. Fixed-count coefficients for the reference plates

In the notation of Appendix E define $p=P(1/2)$ and $V_N=\max J/\Delta_0^2$ over probability layouts on at most $N$ sites. The free test and stable correction give
$$
 K_N^\star=\frac{Ld}{\Delta_0^2 V_N}+O(d^2)\qquad(d\downarrow0,\ N\ \text{fixed}). \tag{F1}
$$
The following classification uses independently selectable stiffnesses. The complete proofs, including the finite inequalities for five sites, are in [Sections 17, 19, 21, 22 and 26 of the supplement](../../docs/FINITE_LOAD_PLACEMENT.md).

| Count | $V_N$ | Overlap 20 mm | Overlap 40 mm |
|---:|---|---:|---:|
| 1 | $(1-S_c\tau)^2/(1+\chi\tau^2)$ | 0.0000004070 | 0.0000062275 |
| 2 | $1/(1+\chi\tau^2)$ | 0.99995365 | 0.99986869 |
| 3 | $1$ | 1 | 1 |
| 4 | $R_4$ | 1.04161543 | 1.04146623 |
| 5 | $R_5$ | 1.06727954 | 1.06699370 |
| 6 or more | $1+p^2/2$ | 1.12479097 | 1.12416816 |

The one-site penalty is large because a free field can almost close at the spring while preserving the gap constraint. A second site half a period away prevents that cancellation. Three equally spaced middle sites attain the third value. Four sites use equal antipodal pairs on the outermost permitted lines with phase axes in quadrature. The two algebraic branches $R_4,R_5$ are given by (F33) and (F34) of the supplement.

At five sites the negative row in the reflected coordinates carries an equal antipodal pair on axis two with total mass $1-w$. The positive row carries three directions $(1,0),(-k,\pm\sqrt{1-k^2})$ with conditional weights $k/(1+k),1/[2(1+k)],1/[2(1+k)]$, where $k=c/w$ in (F34). This is one attaining triangle. The row fractions $w$ are approximately 0.41922 and 0.41945. The proof first excludes layouts outside a narrow range of the median height and phase bisector. In the remaining range it bounds a positive combination of trial squares at every admissible site using convex hulls in the phase and height variables. The finite certificate uses integer arithmetic for the trial comparisons. Equality requires balanced rows with the second moments in Section 26.3. Five identical springs cannot realize these row fractions.

For six or more sites, place half the stiffness on each outermost line and use a regular polygon of at least three phases on each. Their first and second moments vanish. They integrate every free squared gap exactly as the continuous rows do because a free gap has only the constant and fundamental harmonics. The phase average of the translated critical wave supplies the matching upper bound. Matching this first derivative of cost does not eliminate the excess at fixed positive stress.

## Appendix G. Persistence of the one-site and two-site layouts

**Theorem 3.** In each reference geometry there exists $d_c>0$ such that for every $0<d<d_c$ the unique optimal one-site location is on the middle line. For the same range the unique optimal two-site layout consists of two equal springs on that line separated by half a period. Uniqueness allows translation and permutation. The assertion concerns exact positions and fractions at positive load. It gives no numerical lower bound for $d_c$.

**A critical test at the proposed design.** In each case let $K_c$ be the minimum budget for the stated layout and $\lambda_c$ its probability. By Appendix E, $K_c=Ld/J_c+O(d^2)$ where $J_c$ is its free value. There is a field with zero target work at this budget. Indeed the minimum at $G=1$ is attained and continuous in positive budget. Bending bounds the field modulo affine modes. Contact bounds the relative affine opening below at the two endpoints after the bounded remainder is removed, and a purchased interior value bounds it above at the middle. Compactness in $C^0$ and $H^1$ gives attainment and lower semicontinuity. A fixed test gives upper semicontinuity. Minimality then gives equality at the target.

Split a zero field as $U_d+f_d$ where $U_d$ contains the free fundamental and affine parts. Fix the affine decomposition by a bounded linear projection on the zero harmonic. The stable part $f_d$ is orthogonal to the fundamental in $G$. The carrier is nonzero by the gap, so normalize $G[U_d]=L$. If $X^2=Q[f_d]$, the estimate of Appendix E implies
$$
 0\ge -Ld+X^2+K_c(J_c-2C\sqrt{J_c}X).
$$
Thus $X=O(d)$, $\|f_d\|_{H^2}=O(d)$ and the affine coefficients stay bounded by the same contact and site argument. Every limit of $U_d$ minimizes the free problem at the proposed design. Likewise any competing feasible layout of cost at most $K_c$ has $J\ge Ld/K_c$ and must approach the same design family by Appendix E.

It suffices to exclude a sequence of distinct competing layouts with $d\downarrow0$. Pass to a convergent subsequence of the smooth fields. For two sites at phases $0,\pi$, equality in the ellipse estimate forces $A=1$, $b$ parallel to $a$, $|b|=\tau$ in the scale $H=1$, and the endpoint constraints fix $D$. The phase projection vanishes at both sites. After reflection the limiting gap divided by $g_b=\Delta_0/\sqrt{1+\chi\tau^2}$ is
$$
 1+\tau v+[P(v)+\tau S(v)]\sin\theta,\qquad \theta=qx .
$$
For one site at zero the corresponding expression replaces $\sin\theta$ by $-\cos\theta$. Indeed equality in (E3) forces $t=\tau$, $c=1$ by the strict projection estimate for $c<1$, and the constant and tilt follow from endpoint equality. Both limits have a strictly positive gap on a fixed band around zero at all phases because $1-\tau S_c>0$.

**Transport of the stable part.** Write $T$ for a small longitudinal translation of the argument and $X_i$ for the nearby proposed sites, with reference sites $X_i^0$. Use the trial
$$
 U_d\circ T+ f_d\circ A,\qquad A(X_i)=X_i^0 .
$$
Here $A$ agrees with $T$ outside the open band. In local phase and transverse coordinates take $A=T+\sum_i\zeta_i(X_i^0-TX_i)$, using smooth disjoint cutoffs supported inside the band and equal to one around the reference sites. For sufficiently small parameter changes this is a diffeomorphism on both sheets, identical on the overlap. Outside the band contact is preserved by translation, inside by strict positivity and the small uniform norm of $f_d$. At zero parameters both maps are the identity.

Divide target work by $K_c g_b^2$. As a function of positions, fractions and translation, its difference from the reference value zero converges in $C^2$ on a small parameter neighborhood to the difference of the corresponding normalized free spring squares. To see this, the smooth part alone has translation-invariant $Q$. The cross term is $-2dG(U_d\circ T,f_d\circ A)$ by the free eigen-equation. Changing variables by $A$ in this integral and in $Q[f_d\circ A]$ puts all parameter derivatives on smooth bounded coefficients and on the smooth fundamental. The remaining factors contain derivatives of the fixed stable field of order at most two. Both contributions are $O(d^2)$ including two parameter derivatives, while $K_c$ is of order $d$. The stable values in the spring terms are frozen at the reference points. This argument uses no point slopes of a plate field.

**One site.** Take $T$ to be the identity. The limiting squared gap has derivative $2(1-\tau S_c)(\tau-P'(0))>0$ at zero by the interval tests. Reflection supplies the opposite derivative. Hence one trial gives negative work at every sufficiently close nonzero height, uniformly along the sequence.

**Two sites.** Use translation and interchange to write the two phases as $-\eta/2,\pi+\eta/2$ with $\eta\ge0$. Use heights $m+z,m-z$ in the $v$ coordinate and fractions $(1+\delta)/2,(1-\delta)/2$. Put $B_0=\tau S_c$ and $D_1=\tau+P'(0)/B_0$. For each $\rho=\pm1$ reflect the reference field transversely if necessary so the limit has $v$ replaced by $\rho v$. Take $T$ to add $s/B_0$ to phase, where
$$
 s=-\delta-\rho D_1 z.
$$
Average the resulting normalized work with the test for $(-z,-\delta)$ pulled back by $\theta\mapsto\pi-\theta$. This reflection exchanges the sites at the given $\eta$. The average $W_{d,\rho}$ is even under simultaneous reversal of $z,\delta$ and zero at the origin. Both tests must have nonnegative work for a feasible design at budget $K_c$.

The limiting derivatives in $m,\eta$ at the origin are $2\rho\tau,-B_0$. For $m=\eta=0$ the limiting quadratic term is
$$
 \tau^2z^2+s^2+2\rho D_1 zs+2\delta(s+\rho\tau z)
 =(\tau^2-D_1^2)z^2-\delta^2+2\rho(\tau-D_1)z\delta .
$$
Indeed the two gaps through second order are $1\pm(\rho\tau z+s)+\rho P'(0)zs/B_0$. The quadratic form is strictly negative definite for either sign, since $D_1>\tau$ and its determinant is $2\tau(D_1-\tau)>0$. Evenness cancels the linear terms in $z,\delta$ exactly at every $d$. Uniform $C^2$ convergence therefore gives $W_{d,\rho}(0,z,\delta,0)\le-c(z^2+\delta^2)$ for some $c>0$, with arguments ordered as $m,z,\delta,\eta$. In a sufficiently small common neighborhood choose $\rho$ opposite the sign of $m$. Integration of the first derivatives in $m$ and $\eta$ then gives
$$
 W_{d,\rho}\le-c(z^2+\delta^2)-\tau |m|-B_0\eta/2 .
$$
Every distinct nearby layout fails at budget $K_c$, hence also at any smaller budget. This contradicts the proposed sequence and proves the theorem.

## References

1. K. J. R. Rasmussen, M. Khezri, B. W. Schafer and H. Zhang. The mechanics of built-up cold-formed steel members. *Thin-Walled Structures* **154** (2020), 106756. [Publisher](https://doi.org/10.1016/j.tws.2020.106756)
2. C. Basaglia, D. Camotim and R. Gonçalves. GBT-based buckling analysis of cold-formed steel built-up section columns. *Thin-Walled Structures* **215** (2025), 113509. [Publisher](https://doi.org/10.1016/j.tws.2025.113509)
3. J. M. Figueiredo, F. M. F. Simões and A. Pinto da Costa. Unilateral buckling of thin plates by complementarity eigenvalue analyses. *Thin-Walled Structures* **205** (2024), 112387. [Publisher](https://doi.org/10.1016/j.tws.2024.112387)
4. Y. Hu, M. Khezri and K. J. R. Rasmussen. Optimal positioning of internal point-supports in Levy-type plates for buckling load maximisation. *Thin-Walled Structures* **157** (2020), 106940. [Publisher](https://doi.org/10.1016/j.tws.2020.106940)
5. J. Tenenbaum and M. Eisenberger. Analytic solution for buckling of rectangular isotropic plates with internal point supports. *Thin-Walled Structures* **163** (2021), 107640. [Publisher](https://doi.org/10.1016/j.tws.2021.107640)
6. D. Rayneau-Kirkhope, R. Farr, K. Ding and Y. Mao. Bifurcations in the optimal elastic foundation for a buckling column. [arXiv:1010.5360](https://arxiv.org/abs/1010.5360) (2010). [Publisher](https://doi.org/10.1016/j.physleta.2010.10.054)
7. L. N. Trefethen and J. A. C. Weideman. The exponentially convergent trapezoidal rule. *SIAM Review* **56** (2014), 385–458. [Publisher](https://doi.org/10.1137/130932132)
8. A. Hinrichs, D. Krieg, E. Novak and J. Vybíral. Lower bounds for integration and recovery in $L_2$. *Journal of Complexity* **72** (2022), 101662. [Publisher](https://doi.org/10.1016/j.jco.2022.101662)
9. M. Abbasi, K. J. R. Rasmussen, M. Khezri and B. W. Schafer. Experimental investigation of the sectional buckling of built-up cold-formed steel columns. *Journal of Constructional Steel Research* **203** (2023), 107803. [Publisher](https://doi.org/10.1016/j.jcsr.2023.107803)
10. S. C. Brenner, L. Y. Sung and K. Wang. Additive Schwarz preconditioners for C$^0$ interior penalty methods for the obstacle problem of clamped Kirchhoff plates. *Numerical Methods for Partial Differential Equations* **38** (2022), 102–117. [Publisher](https://doi.org/10.1002/num.22834)
11. A. Hinrichs, D. Krieg, E. Novak and J. Vybíral. Lower bounds for the error of quadrature formulas for Hilbert spaces. *Journal of Complexity* **65** (2021), 101544. [Publisher](https://doi.org/10.1016/j.jco.2020.101544)
