# The stiffness cost of discrete connections in overlapping plates under unilateral contact

## Abstract

We determine the additional normal stiffness required to replace continuous connections by point springs between two overlapping compressed plates. The plates have free longitudinal edges, frictionless unilateral contact, prescribed prestress and positive installation clearance. Two free-mode inequalities select a unique continuous optimum near buckling, with half the stiffness on each outermost permitted line. For independently chosen strengths the minimum excess is asymptotic to $\zeta(3)L^2(K_\infty^\star)^2/(4\pi^3D_rN^3)$, uniformly down to onset in the stated regime. Here $N$ counts both rows, $L$ is the period, $D_r$ the relative bending rigidity and $K_\infty^\star$ the continuous budget. A lower bound for arbitrary sites and a matching grid construction give the same coefficient. In two reference geometries six sites first recover the continuous initial slope. With identical springs an odd count introduces a relative penalty of order $N^{-2}$ through relative tilt. A computer-assisted bound on the exact opening establishes continuous two-row optimality through at least 99.25% and 98.61% of the attainable stress increments in the two geometries. Independent interval calculations for aligned grids show that the leading term can substantially underestimate the excess at coarse pitches.

**Keywords** — plate buckling, unilateral contact, connector placement, discrete elastic restraints, spectral optimization

## 1. Introduction

Suppose a continuous line of springs raises the buckling stress of an overlapping plate pair to a specified value. Replacing that line by equally spaced springs of the same total stiffness preserves its work on a constant opening. A buckling field can, however, change between the springs. How much additional stiffness is unavoidable even if the designer can move every spring and choose its stiffness independently?

Built-up member models resolve discrete fastener locations [1], and generalized beam theory allows fastener stiffness to enter the buckling calculation [2]. For plates, complementarity eigenvalue analysis describes constraints that act on only one side [3]. These three ingredients motivate a model in which the springs penalize relative opening but the whole overlap remains subject to nonpenetration.

Support placement has also been studied directly. Hu, Khezri and Rasmussen optimized point-support positions for buckling of Levy-type plates [4]. Tenenbaum and Eisenberger derived an analytical solution for rectangular plates with internal point supports [5]. A related resource constraint arises in buckling of a column on an elastic foundation, where the optimal distribution can change with the available support budget [6]. Here we prescribe the stress and minimize the stiffness needed to stabilize two interacting sheets. We compare the unrestricted measure problem with its best approximation by at most $N$ positive atoms, allowing both locations and weights to change.

Two different approximation errors enter this comparison. Periodic trapezoidal quadrature can integrate a fixed analytic trace with exponentially small error [7]. That estimate alone does not control the additional elastic displacement induced by replacing a line force with point forces. Lower bounds for numerical integration in reproducing kernel spaces [8] provide a useful mathematical context for this second question. In Section 6 the relevant metric comes from the plate compliance. We derive the needed moment bound for the shifted complex forces directly, including the step that permits arbitrary transverse positions.

The effect of spacing on a built-up member depends on which deformation the fasteners restrain. Compression tests on built-up cold-formed sections identify local and distortional modes constrained by the fasteners [9]. The model studied here retains one such constraint, relative normal opening. Unlike the clamped plate obstacle problem [10], both surfaces can move, and a relative affine displacement can change the spring work without bending either sheet.

A further comparison concerns the points used in a quadrature rule. Lower bounds for rules on prescribed point sets [11] address a linear integration error. Here the forces at the sites change as the sheets relax. Section 6 first bounds that change by the excess budget. Only then can one use a one-dimensional moment inequality, separately for each phase harmonic. This reduction accounts for sites displaced transversely from the limiting rows.

The proof links three scales. Translation of the critical field selects the transverse locations. Local variations convert the stability constraint into a bound on the change in spring forces. At short wavelengths the relative compliance of the two sheets fixes the cost of that change.

The placement test at higher stress is sensitive to small changes in opening near an installed row. Equal costs on a sampled grid can obscure such a change. We bound the exposure error between the two rows, including the inward derivative at the cut, and propagate this bound over closed intervals of stress.

Sections 4 to 7 establish the fixed-target law. Section 8 compares grid costs and continuous layouts. Appendices E to P address finite counts and the joint limit. Appendices Q to U treat prescribed stress, support transitions and the interval proof of Theorem 17.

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

Equation (18) takes the inner limit at fixed positive $d$. Appendix J supplies the additional estimates for a simultaneous limit and distinguishes the accuracy needed for the cubic correction.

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

using (B1). The exposure and gap checks in Section 5 of the linked continuum calculation put this target in the range of the test following Theorem 1. Table 1 also gives the results for $(o,\epsilon)=(40,10)$ mm, where $K_\infty^\star\approx 0.01480074744548$ N/mm and $A_{\rm th}\approx 0.00006869601975$ N/mm. Each column uses its own continuous budget. The calculation bounds the continuous and grid problems separately before forming the difference. The rounded budgets above are insufficient for reproducing the table by subtraction.

**Table 1.** Aligned-grid excess divided by the leading term at $d=10^{-6}$ MPa. Column labels give overlap and clearance in mm.

| $N$ | Pitch (mm) | $(20,5)$ | $(40,10)$ |
| ---: | ---: | ---: | ---: |
| 8 | 250 | 11.904874341–11.904874342 | 9.248074778–9.248074779 |
| 16 | 125 | 8.841207530–8.841207531 | 5.739350309–5.739350311 |
| 32 | 62.5 | 5.700822951–5.700822957 | 3.017681313–3.017681332 |
| 64 | 31.25 | 3.018066514–3.018066539 | 1.576234635–1.576234700 |
| 128 | 15.625 | 1.577178758–1.577179006 | 1.092038396–1.092038912 |
| 256 | 7.8125 | 1.091954058–1.091955177 | 1.002715319–1.002719436 |
| 512 | 3.90625 | 1.002664330–1.002673270 | 1.000008407–1.000041332 |
| 1024 | 1.95312 | 0.999758017–1.000035627 | 0.999852607–1.000116000 |

At 64 sites the excess is about 3.02 times the leading term for the first geometry and 1.58 times for the second. At 512 sites in the first geometry the relative discrepancy in the excess is below $0.27\%$, but the excess itself is only about $4.05\times10^{-12}$ N/mm. Both final intervals contain one, leaving the sign of the remainder at 1024 sites unresolved. None of the entries establishes that the aligned grid minimizes the budget at that finite count.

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

### 8.6 What changes when the count or the individual stiffness is prescribed?

Let $d=\sigma_\star-\sigma_0$ and $k_0=2L/\mathfrak b$. The stiffness excess follows three distinct laws. Appendices H to K give the proofs. The clearance and plate dimensions stay fixed throughout these limits.

**Location and count.** In the range (H1), which includes both examples, the best single level is the middle line for three sites. Four equal springs on two antipodal pairs in quadrature beat every single-level layout. At six, regular triples on the two outermost lines first integrate all squared free openings exactly. Only the statement about six needs no extra shape bounds beyond Section 3. For a general count below six with positive maximum free work $J_N$, the excess starts at $(L/J_N-k_0)d$. For each fixed count of six or more with selectable strengths, the linear term vanishes but the quadratic term is strictly positive. Equation (I3) accounts for the first change of the design itself, including changes to phases and strengths.

**A common limit.** Write $\mathcal E_N=K_N^\star-K_\infty^\star$. Theorems 5 and 6 connect the count expansion to the onset expansion:

$$
 \mathcal E_N=B_N d^2+o_N(d^2)\quad(N\ge6),\qquad
 \lim_{N\to\infty}N^3B_N=
 \lim_{\substack{N\to\infty\\ d\downarrow0}}\frac{N^3\mathcal E_N}{d^2}
 =\frac{\zeta(3)L^2 k_0^2}{4\pi^3D_r}. \tag{19}
$$

The high harmonics of the continuous spring traces are proportional to the purchased budget. This extra small factor and a separate scaling of the affine opening make the count estimate uniform down to onset. The relative remainder in (J1) is $O(N^{-1})$. It is an upper bound on the error order, with geometry-dependent constants.

**Identical springs.** Exactly $N$ identical springs give the same leading joint cost at even counts. An odd count leaves at least one site of imbalance between the two sides. The admissible tilt of the opening converts that imbalance into a larger loss. Equation (K1) gives the relative excess at odd counts as $C_0^2/(A E_0 N^2)$ to leading order, about $0.666656/N^2$ and $0.666551/N^2$ in the two examples. At seven identical springs (K2) gives normalized free work in $(1.10948795,1.10948796)$ and $(1.10887605,1.10887606)$, respectively. Six already achieve the larger continuous slopes in Appendix F. Seven identical springs require more total stiffness than six near onset. On the same optimal seven positions the loss can be removed to first order by giving each of the three springs in one row $4/3$ times the stiffness of each of the four in the other. Allowing independent stiffnesses removes the integer obstruction. These comparisons concern total normal stiffness at a specified stress.

### 8.7 Why adding two identical springs can cost more

At six, eight and ten identical sites, exactness of the first two Fourier moments forces regular polygons on each row. At first order the rows can slide past one another. The second-order force at a point has a compliance contribution from the opposite row and another from the contact reactions. Their relative signs change with the number of sites per row. Appendices L to O resolve the resulting competition and prove that the minimizing layouts persist over a positive interval of stress increments in the two examples.

With a common origin and pitch $L/l$ on each row, $l=N/2$, the optimal shift is zero at six, $L/8$ at eight, and zero at ten. The second-order excess coefficients in the 20 mm example are approximately $14.886$, $2.090$ and $2.574$ million $\mathrm{N}/(\mathrm{mm}\,\mathrm{MPa}^2)$, respectively. In the 40 mm example they are $1.527$, $0.208$ and $0.238$ million in the same units. Thus eight identical sites require less total stiffness than ten sufficiently close to onset. The two costs have the same first derivative there. This comparison concerns exactly the specified number of equal springs. With free strengths and an upper count constraint the optimum cannot increase when more sites become available.

At five identical sites the two-line assumption already fails at first order. Appendix N excludes every arrangement on two levels, including arbitrary longitudinal phases. At three identical sites and at four sites with free strengths, Appendix P proves positive-load persistence of the middle triangle and the two quadrature pairs. The intervals of exact persistence are existence results. The much smaller explicit comparison intervals in Appendices H, K and N quantify particular strict inequalities.

### 8.8 How far do the two extreme rows remain optimal?

At a prescribed stress, let $K_R$ denote the least cost of two equal uniform rows at $y=\epsilon,o-\epsilon$ and $K_P$ the minimum over the full permitted strip. A transverse level is an entire line parallel to the loading direction. In particular, a purchase on two levels can contain arbitrarily many springs. The optimum with just two point springs is a different problem, resolved near onset in Appendices E and G.

**Theorem 17 (certified range of the continuous optimum).** Use the sheet data in Section 8.4 and the two geometries in Table 3. For every $0<d=\sigma_\star-\sigma_0\le d_B$, one has $K_P=K_R$. An optimum places half the budget uniformly on each extreme permitted line. Every optimal measure is supported on these two levels. At each fixed stress in this range, (S1) therefore gives (7) for independently selectable strengths. This last implication uses the full-field fixed-target result of Appendix S. It requires no extrapolation of the near-onset separation hypothesis in Section 5.

**Table 3.** Certified continuous placement. The increments are in MPa. Cells count closed intervals added beyond $d_0$.

| $(o,\epsilon)$ mm | Levels (mm) | $d_0$ | $d_B$ | $d_U$ | Cells | Coverage |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| (20,5) | 5, 15 | 0.020055 | 0.020858 | 0.021014 | 26 | 99.25% |
| (40,10) | 10, 30 | 0.014470 | 0.015760 | 0.015981 | 30 | 98.61% |

Here $d_U$ is a strict upper bound on $d_I=I(\epsilon)-\sigma_0$ from the rigid trial in Appendix D. Coverage is $100d_B/d_U$ rounded down to two decimals and bounds the fraction of the attainable increment from below. In contrast, $100d_B/\sigma_0$ is only 1.40% and 1.06%, respectively, rounded to nearest. The free stress is approximately 1.493833022071262 MPa. The intervals $d_B<d<d_I$ remain unclassified. A strict loss at another clearance is known (Appendix R).

**Proof.** The projected chord estimate F36 in the finite-load supplement covers the range through $d_0$. Appendix U proves a strict exposure deficit on the permitted interior for each additional closed stress interval in Table 3. Indeed, for any feasible measure $\mu$, averaging the target inequality over longitudinal translations of $u_R$ gives $0\le -K_R\psi_R(\epsilon)+\int\psi_R(y)\,d\mu$. This tests even those designs that vary along the loading direction. A design with any positive mass at interior levels fails the averaged test at the pair budget. This proves the claim, with the count coefficient following from $(2\sqrt{K_P/2})^4=4K_P^2$.

**Table 4.** Enclosures of the continuous budget in N/mm from Appendix U, rounded outwards. The trial functions bound price even when their costs differ.

| $o$ (mm) | $d$ (MPa) | Lower bound | Upper bound |
| ---: | ---: | ---: | ---: |
| 20 | 0.020055 | 39805 | 40143 |
| 20 | 0.020800 | 825374 | 845234 |
| 20 | 0.020858 | 4461744 | 4676013 |
| 40 | 0.014470 | 4909 | 4938 |
| 40 | 0.015650 | 135013 | 136777 |
| 40 | 0.015760 | 1044977 | 1083063 |

The distinct questions of location and price can be seen at $d=0.020800$ MPa for the 20 mm overlap. The endpoint trials in Table 4 allow a spread of about 2.4% in cost. The exact exposure is strictly below its cut value throughout the interior. The proof uses both endpoint traces of the error field. At the last certified targets, Table 4 also shows how rapidly the required stiffness grows for a small further increase in stress. Equality of two nearly coincident numerical minima would give no such conclusion.

Appendix Q uses the signed free inverse, including its negative pole, to represent each reciprocal budget. Appendix T gives a one-sided error of order $n^{-2}$ and two conic formulations. The smaller has $O(n^3)$ scalar variables and sign constraints. The resolution index $n$ is independent of the spring count $N$. The present certificates require only feasible force trials.

### 8.9 Verification of the field, price and count law

**Free response.** An independent calculation propagated $(W,W',W'',W''')$ from the two free ends, imposing zero moment and effective shear there, continuity through the second derivative at an interior source and a right-minus-left jump of $1/D_s$ in the third derivative. End sources were evaluated by the interior limit. Before symmetrization, the four-point matrices at harmonics 1, 2, 5, 12 and 24 in each geometry agreed with the decaying-basis construction to relative Frobenius error below $10^{-48}$ at common inputs. This measures agreement of two high-precision evaluations. The free eigenvalue and material constants were shared. At the fundamental, adding the carrier outer product divided by $d$ removed the negative pole. At increments $10^{-5},10^{-8},10^{-11}$ MPa the corrected diagonal approached 7.11116403 and 3.97175482, respectively, at the first permitted level in single-sheet coordinates.

**Continuous layout.** We assembled the two-sheet energy independently of the Green matrices using integrated Chebyshev polynomials and angular cosines orthonormal in angular probability. The symmetric slice retains the constant relative opening. After scaling the stable coordinates $z$ to unit energy and writing $a$ for the negative coordinate, the constraint $a\ge\sqrt{1+\|z\|^2}$ fixes at least one unit of negative free work. Minimizing the largest candidate row norm then estimates the reciprocal square root of the budget. The contact constraints were refined at violated samples. We compared the extreme pair, a pair shifted inward by one transverse step, the cuts with the midpoint, the cuts with a reflected interior pair, and all permitted levels on the grid. Additional levels could receive zero stiffness.

**Table 5.** Strip budget estimates in N/mm under joint refinement. Columns show angular order and transverse polynomial degree. Entries are floating-point diagnostics.

| $o$ (mm) | $d$ (MPa) | (6,12) | (12,20) | (18,28) | (24,32) |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 20 | 0.000001 | 0.041580262 | 0.041581159 | 0.041581347 | 0.041581416 |
| 20 | 0.010000 | 1410.20 | 1420.39 | 1421.14 | 1421.27 |
| 20 | 0.020055 | 39248.65 | 39699.71 | 39790.74 | 39805.90 |
| 20 | 0.020800 | 715089.01 | 793020.29 | 821596.37 | 825436.14 |
| 40 | 0.000001 | 0.014800588 | 0.014800702 | 0.014800727 | 0.014800736 |
| 40 | 0.010000 | 715.03 | 718.70 | 718.95 | 719.05 |
| 40 | 0.014470 | 4858.02 | 4903.98 | 4908.83 | 4910.02 |
| 40 | 0.015650 | 122668.00 | 133489.10 | 134716.28 | 135071.76 |

Four pairs of angular order and polynomial degree, $(6,12),(12,20),(18,28),(24,32)$, gave 160 solves over the eight targets and five families. The finest design grid had 81 levels. Contact was sampled at 161 transverse points with angular refinement. Of the 160 solves, 81 met the requested solver tolerance and 79 returned reduced accuracy. The largest primal and dual residuals were $1.02\times10^{-6}$ and $1.01\times10^{-7}$ rounded up. A finer angular scan found a minimum scaled gap of approximately $-1.44\times10^{-5}$. The raw fields consequently cannot serve as admissible trials without further checks. The gap scan and solver residuals use the scaled coordinates of the computational supplement. Appendix U verifies a lifted polynomial on the entire overlap and recomputes its energy independently. Its force construction uses the Ritz pressure multipliers as candidate weights. Thus the two tests share inputs. Only positive force scores furnish upper costs. Filtering a fixed pressure more weakly can even produce a nonpositive score.

At $d=10^{-6}$ MPa the finest unrounded strip estimates differ from the directed continuous budgets by relative amounts of $2.24\times10^{-6}$ and $8.03\times10^{-7}$, respectively. These errors exceed the relative grid excess at large counts, which is why Table 1 uses separate interval calculations. At the two targets 0.020800 and 0.015650 MPa, the finest pair and strip estimates differed by relative amounts of about $2.47\times10^{-7}$ and $8.12\times10^{-7}$. Moving each row inward by 0.125 and 0.250 mm, respectively, increased the estimated costs by 10.14% and 11.91%. These finite moves depend on the chosen mesh. Eight additional linear programs allowed 4050 independent purchases on a 50 by 81 grid. They tested only 50 translates of one repaired field. Since its squared gap has angular degree at most 48, exact phase averaging predicts a normalized minimum of one, reproduced to within $2.45\times10^{-15}$. This checks translation and normalization. Stability against all admissible fields still requires the argument in Appendix U.

**Discrete excess.** At the common increment in Table 1, directed calculations enclosed each continuous and aligned-grid budget separately. Two floating-point refinements used 2000 and 3000 harmonics and 8192 and 16384 phase samples, respectively. Each of the 32 resulting budget brackets contained the corresponding directed grid interval. The two implementations share the analytical reduction. Separate tests evaluated (11) in 480 signed complex-moment cases, including equality on regular polygons. Symbolic integration of the whole-line kernel in (9) and the factors of two in (12)–(14) reproduced the coefficient in (7). Tests of the positive reconstruction in Appendix T also verified the two convolution multipliers and norm contraction for 49 orders. These calculations address normalization and the attaining family. The lower bound for arbitrary locations follows from Section 6.

## 9. Discussion and conclusions

The placement and count decisions have different mechanical origins. Near onset the squared critical opening, averaged over longitudinal translations, selects the two outermost permitted levels. At either level there is a neighborhood in which the sheets remain separated for the critical family. A point spring there excites the short waves of an interior plate. Their compliance decays with the inverse cube of wave number. The moment bound in Section 6 makes this local response unavoidable even for irregular sites with independently chosen stiffnesses.

For a prescribed target in the theorem's range, the design calculation begins with the continuous row problem (15). Once the budget is known, (7) gives the leading penalty for a total count and (14) distributes that penalty between rows. For a specified finite grid, (B1) provides a separate stability test. The benchmark shows why the leading term alone cannot certify a coarse design.

Two restrictions matter in interpreting the result. First, the clearance stays positive as $N$ increases. Moving a row toward a free edge on the scale of the pitch changes the local compliance problem. Second, the equal count split describes a large-count optimum. At fixed small counts the available phase moments matter. If every spring must be identical, prescribing an odd count can make the excess larger than at the preceding even count.

At fixed count two the order of limits changes the placement decision. Appendix E proves that the unique optimal limiting design in both examples places two equal springs on the middle line half a period apart. Its cost divided by $d$ tends to 46703.66745 and 16631.87943 N/(mm MPa), respectively. In contrast, a design restricted to the two outermost levels has a strictly larger leading cost by compactness. The proof tests the gap throughout the overlap. Checking only its two endpoints gives a different coefficient.

Appendix F gives the fixed-count coefficients. In these examples the transition from a middle line to two outer lines occurs between three and four sites at onset. The fifth site changes the optimal stiffness split. The sixth removes the remaining first-order deficit. Appendix H extends the two thresholds to a geometric range, while the precise maximizing coordinates for four and five sites in Appendix F use the two reference shapes. Appendices G, M, O and P identify several exact positive-load optima near onset. Their persistence endpoints are unknown.

Theorem 17 extends the continuous placement decision to $d=0.020858$ and $0.015760$ MPa, respectively. In these ranges a third charged level cannot improve the continuous budget. For a specified small number of springs, phase constraints can still favor a middle line. The placement sign remains open between each certified endpoint and the corresponding ceiling. Appendix S distinguishes the motion of a pair from the appearance of additional rows. Both can preserve the inverse cube.

Two effects can produce an inverse square. At odd counts a constraint on identical strengths prevents an equal row split. With freely chosen strengths a positive area component of the continuous optimum changes the dimension of the sampling problem. A change in row locations or a strict price advantage over the extreme pair alone does not distinguish these mechanisms. At fixed target the normalized cost of requiring the pair can be bracketed directly by (T6).

Finally, the design variable is incremental normal stiffness under prescribed compression. A prediction for a fabricated connection would require a model for the load path, the fastener footprint and its force–displacement law, together with the relevant geometric imperfections. The calculated stiffness budget is a property of the stated stability model.

## Data and code availability

The [computational supplement](../../verification/analytical_validation/) contains the interval calculations, finite-strip comparison and input data. The two geometries use the same sheet and period. The [reproduction instructions](README.md) specify the counts, cutoffs and checks for Tables 1 to 5. The [verification report](../../verification/analytical_validation/paper1_checks/README.md) contains the field and grid diagnostics. The [interval proof](../../docs/PAIR_RECHECK.md), [verifier](../../verification/analytical_validation/pair_certificate.py) and [cell bounds](../../verification/analytical_validation/pair_certificate_results.txt) document Theorem 17. No experimental data enter the estimates.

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

## Appendix H. A geometric range for the count thresholds

**Theorem 4.** In the model of Section 2, a sufficient range, with independent variation subject to the displayed bounds, is

$$
 \frac14\le\nu<\frac12,\qquad
 0<\frac bL\le .16,\qquad
 0<\frac ob\le .30,\qquad
 \frac oL\le .042,\qquad
 .10\le\frac{\epsilon}{o}\le .48 . \tag{H1}
$$

For independently selectable positive strengths at onset, all optimal triples are centered. The first count at which a single transverse level is strictly suboptimal is four. The first count attaining the continuous slope is six. The conclusions about these two first counts also hold for identical springs. For the latter class only even counts from six on attain the slope. The four-site construction below proves strict improvement throughout (H1). The stronger identification of the global four-site optimum in Appendix F uses additional tests specific to those examples.

**Shape estimates.** Use the normalization of Appendix E, put $r=\rho$, $z=qo/\sqrt2$, $\delta=z^2/6$ and let $S_c=S(0)$. The isolation test in Appendix A holds since $2(1-\nu)(\pi/b)^2>\nu^2q^2$. Here $z<.19$. The two positive hyperbolic terms of the mode imply that $P$ and $S$ are convex combinations, separately, of $\sinh(\xi v)/\sinh\xi$ and $\cosh(\xi v)/\cosh\xi$ with $\xi=r_\pm o/2\le z$. The common shift $(b-o)/2$ is positive. Thus

$$
 1-\delta\le P(v)/v\le1,\qquad
 .98<S_c\le S\le1,\qquad |P''|,|S''|\le z^2 .
 \tag{H2}
$$

Use the continuous ratio at zero and $\sinh z/z\le(1-z^2/6)^{-1}$ by the series. Also $P/S$ is strictly increasing since the two sheet shapes in their ratio increase and decrease respectively on this overlap. The moment condition gives $\phi''(b/2)=\nu q^2\phi(b/2)$. Throughout $[0,b/2]$ the curvature lies between this value divided by $\cosh(qb/\sqrt2)$ and the value itself. Integrating twice from the symmetry plane and taking the difference at $b/2,b/2-o$ gives

$$
 .82\delta<\frac{\nu q^2o(b-o)}{4\cosh(qb/\sqrt2)}
 \le\sqrt\chi\le\frac{\nu q^2o(b-o)}{2(2-.064)}<.034<.04\le r .
 \tag{H3}
$$

Indeed $\cosh(qb/\sqrt2)<2$, $(b-o)/o\ge7/3$ and $o(b-o)\le b^2/4$. The upper curvature bound gives $\Delta_0/\phi(b/2)\le\nu q^2o(b-o)/2<.064$, so $\Sigma_0/\phi(b/2)>2-.064$. Thus (5) holds, including $S(r)^2>\chi(2+P(r)^2)$.

**Feasible tests.** In units of $\Delta_0$ use a unit vector $a$, a vector $b'$ with $t=|b'|\le .82$, and phase direction $n=(\cos qx,\sin qx)$. The sampled opening and denominator are

$$
 H+vD+P(v)a\cdot n+S(v)b'\cdot n,\qquad
 1+\chi t^2,\qquad H\pm D=|a\pm b'|.
$$

These endpoint choices are feasible everywhere. In fact $1\le H\le\sqrt{1+t^2}$, $|D|\le t$, and $(H+vD)^2-|va+b'|^2=(1-v^2)(1-D^2)$. Dividing by the sum gives a margin of at least $.07(1-v^2)$ since the sum is at most $2(\sqrt{1+t^2}+t)$. Linear interpolation in (H2) costs at most $(1+t)z^2(1-v^2)/2$. If $b'=u a$, the affine part is $1+uv$.

On a single level take $u=-v$ and average over opposite directions. The mean square is at most $(1-v^2)^2+v^2<1$ off center. At the center the value is at most one by $b'=0$. A regular triple achieves one since the true affine midpoint is at least $|a|$ even for general amplitudes, and $S_c^2/2>\chi$. More generally equality there requires and suffices that $\mathbb E n=0$ and $S_c^2\mathbb E(nn^T)\succeq\chi I$, by taking signed small parallel tests and then using the midpoint bound. Here $\mathbb E$ uses the purchased probability weights.

**Excluding mixed triples.** Repeat a site with split weight if necessary. In a single closed half order $0\le v_1\le v_2\le v_3$ after reflection. Set $u=-P(v_2)/S(v_2)$ and choose $a$ perpendicular to $n_1$ with $a\cdot n_3\le0$. All gaps are at most one and the denominator exceeds one if $v_2>0$. If $v_2=0<v_3$, use $a=-n_3$, $u=0$. It remains to exclude heights $-x<0\le y\le w$, $w>0$.

Suppose the minimum quotient is at least one. Put $c_i=a\cdot n_i$, $E_2=\mathbb E(Pc)^2$ (mean of the squares), $M=\mathbb E(Sn)$. Opposite tests at $b'=0$ give $2|\mathbb E(Pc)|\le E_2$. Average opposite $a$ with the same $b'$ of length $t=\sqrt{E_2}$ opposed to $M$. The affine slope changes sign. The averaged numerator is at most $1+2t^2-2t|M|+(\sqrt{E_2}+.8t)^2$. Consequently

$$
 2|\mathbb E(Pc)|\le E_2,\qquad |M|\le2.62\sqrt{E_2}.
 \tag{H4}
$$

For $E_2=0$ take $t\downarrow0$. At $y=0$, testing perpendicular to $n_1$ forces $c_3=0$ by the first inequality, then $M=0$ and all phases are collinear.

For $y>0$ set $T=P(y)/S(y)$ and use $u=-T$. Choose $a$ with

$$
 c_1=k=\frac{xT}{P(x)+S(x)T},\qquad
 c_3=k\cos\alpha-\sqrt{1-k^2}|\sin\alpha|,
$$

where $\alpha$ separates $n_1,n_3$. Here $k\le T/.99<.83$. The first gap is one and the second at most one. The third must exceed one, forcing $c_3>wT/(P(w)-S(w)T)\ge T$. Comparing with $k$ gives

$$
 .01>P(w)/w-P(x)/x>T(S(x)/x+S(w)/w).
$$

Hence $T<.01021w$, and $\sqrt{1-k^2}|\sin\alpha|<k-T$ gives $|\sin\alpha|<.019T$, $\cos\alpha>.999$. Reset $a\perp n_1$. Then $\sqrt{E_2}<.0082$ and $|M|<.022$. Denote the three weights by $w_i$. Projection onto $n_1$ and the reverse triangle inequality yield $.98(.999)(1-w_2)-w_2<.022$ and $.98w_2-(1-w_2)<.022$. Thus $.48<w_2<.52$, and projection also gives $n_1\cdot n_2<-.75$. Taking $a=n_1$, $b'=0$ bounds the gaps by $1,1-.75P(y),1+P(w)$, hence $w_2P(y)\le3w_3P(w)$.

Return to $a\perp n_1$. If $E_2>0$, the two nonzero terms $w_iP(v_i)c_i$ have opposite signs and absolute ratio between $3/7$ and $7/3$ by (H4) and $E_2\le .8\mathbb E|Pc|$. Therefore

$$
 \begin{aligned}
 E_2&\le w_2c_2^2 P(y)[P(y)+7P(w)]<.046w_2c_2^2,\\
 |M|&\ge [.98-(7/3)P(y)/P(w)]w_2|c_2|>.95w_2|c_2|.
 \end{aligned}
$$

This contradicts $.95^2(.48)>2.62^2(.046)$. Thus $E_2=0$ and $M=0$, again forcing collinearity.

Write $n_i=\sigma_i n$, $\sigma_i=\pm1$. Stationarity at the perpendicular test, rotating $a$ and varying $u$ separately, gives $\mathbb E(\sigma P)=\mathbb E v=0$. Since $\mathbb E(\sigma S)=0$, the singleton sign occurs at the middle height by strict increase of $P/S$ and weighted averaging. Orient $n$ so $\sigma_2=-1$. Then $(1-w_2)/w_2\le1/.98$. For $X=v-\sigma P$, $\mathbb E X=0$ and $|X|\le .8\delta$ except at the singleton. The mean identity bounds its second moment by

$$
 \mathbb E X^2\le (.8\delta)^2(1-w_2)/w_2<\chi .
$$

Choosing $a\cdot n=-u$, $b'=ua$ now gives gaps $1+uX-u^2\sigma S$ whose mean square is $1+u^2\mathbb E X^2+O(u^3)$, below the denominator for small positive $u$. This excludes all mixed triples. At most two centered sites cannot have both zero mean and full rank. Thus the best one- and two-site designs cannot reach one. For two sites (E2) and its unique centered attaining pair extend to (H1) with $\tau=\min_{0\le u\le1}T(u)$, taking any minimizing $z_*$ in the proof. Indeed $\tau\in(.99,1]$ by (H2), $S(u)\ge u$ since $S'(1)\le z^2<1$, and the ellipse argument uses $4\chi<1$. For the competing layouts $B(v)=P(v)+\tau S(v)$ is strictly increasing and positive on $[-.8,.8]$ by (H2) and $P'\ge1-\delta$. Hence the same projection gives $B(-x)<B(y)$, $\tau y/B(y)<1$ for $0<y\le x\le .8$. No uniqueness of the scalar minimizer is needed.

For one site (E3) also extends. Put $h_c=1-S_c$. The same curvature bound used in (H3), integrated on the two halves of the overlap about its midpoint, gives $h_c\ge\nu q^2o^2/[8\cosh(qb/\sqrt2)]\ge3\delta/16$. Also $1-\tau\le\delta$ and $z_*>0$ since $T(0)>1$. Repeat the interpolation proof of (E3) up to $t=10$, replacing $1/6$ by $1/22$ in the rationalization and $.005$ by $\delta<1/22$. Since $d_0\le z_*\delta/(1+z_*)$ and $d_1\ge z_*h_c/(1+z_*)$, one has $d_1>10\chi d_0$. For $t\ge10$ the bound from $H\ge t$ suffices since $10h_c/\sqrt{1+100\chi}>h_c+\delta$. The same reflected trials exclude all off-center positions.

**Four and six.** Put $p=P(r),s=S(r)$. Place two equal antipodal pairs on the extreme levels with perpendicular axes and equal row budgets. For arbitrary amplitudes the affine mean square is at least $|a|^2+r^2|b'|^2$ by the endpoint bound. The oscillatory contribution is $[(pa_1+sb'_1)^2+(-pa_2+sb'_2)^2]/2$. The least generalized eigenvalue $R$ of either block solves

$$
 (1+p^2/2-R)(r^2+s^2/2-\chi R)=p^2s^2/4. \tag{H5}
$$

The smaller root exceeds one by positive definiteness at one, since $r^2>\chi$. Equality uses $a$ along the first axis, $b'=-psa/[2(r^2+s^2/2-\chi R)]$. This is feasible since $R\le 1+p^2/2$ and $r^2>\chi R$ in (H1) by the upper bound $\sqrt\chi<.034$ from (H3). Thus $|b'|\le r/.98<.82$.

Finally the phase average of the base wave bounds the normalized value by $1+p^2/2$. Equality requires support on the extreme levels and constant phase work. This kills the first moment of the row difference and second moment of the sum. Stationarity under $b'=ua$ kills the mass difference, first moment of the sum and second moment of the difference, with respective factors $r+ps/2,s+rp,ps/2$. Conversely these conditions integrate every free squared opening exactly. Each row needs three sites since the weighted Gram matrix of $1,e^{iqx},e^{2iqx}$ must be the identity. Equality at three forces equal weights and cube-root phases by unitarity. This last argument only needs (5) and the spectral hypotheses, since infinitesimal parallel tests are feasible by strict interior slack and the positive inward slopes at the endpoints. It will be used in Appendix I.

**A comparison at positive load.** If two design classes have free works bounded respectively below by $J_a$ and above by $J_b<J_a$, the first is strictly cheaper when $LC^2d<J_a-J_b$ in the norm of Appendix E. Indeed its upper cost is $Ld/(J_a-LC^2d)$ and the other costs at least $Ld/J_b$. This compares the quadrature pairs in (H5) with every single level using the gap $\Delta_0^2(R-1)$. It also compares regular triples on the two rows with every five-site design in Appendix F using $\Delta_0^2(A-R_5)$, $A=1+p^2/2$. The trace estimate (F26) of the placement supplement gives $LC^2<1512$ in the reference units through $d=.022$ MPa. Conservative inclusive endpoints for the two comparisons, respectively, are $5.8\,10^{-7},8.0\,10^{-7}$ MPa at 20 mm and $1.6\,10^{-6},2.2\,10^{-6}$ MPa at 40 mm. These bounds concern strict ordering, not persistence of every maximizing coordinate.

## Appendix I. The exact second-order problem at fixed count

**Theorem 5.** Assume Sections 2 and 3, including (5), and independently variable strengths. Set $j_0=\mathfrak b/2$, $k_0=L/j_0$. Let $\mathcal M_N$ consist of probability measures on at most $N$ sites satisfying the equality conditions at the end of Appendix H. Write $\lambda_*$ for the equal uniform row probability. For every fixed $N\ge6$,

$$
 K_N^\star-K_\infty^\star=B_Nd^2+o_N(d^2),\qquad 0<B_N<\infty .
 \tag{I1}
$$

For smaller counts the difference is $(L/J_N-k_0)d+O_N(d^2)$ when $J_N=\max_\lambda J(\lambda)>0$, using the free work of Appendix E. Its linear coefficient is strictly positive. A zero $J_N$ precludes any positive increment. Thus in particular both examples pass from linear to quadratic loss at six.

**An explicit coefficient formula.** Use the full stable space $F_s$ after removing the affine kernel and all four free carrier coordinates. Equip it with the energy $H_s=B-\sigma_0G$, without division by $L$. For a phase $\theta$ let $g_\theta^0=\Delta_0+F(y)\cos(qx-\theta)$. Its two zeros $P_\pm^\theta$ are the translates of those in Section 8.2, indexed by $v=\pm1$. Define

$$
 \begin{aligned}
 D_\theta f&=Cf-\tfrac{1-v}2 Cf(P_-^\theta)-\tfrac{1+v}2 Cf(P_+^\theta),\\
 Z_{\lambda,\theta}f&=\int g_\theta^0 D_\theta f\,d\lambda,\qquad
 W_\lambda(\theta)=\|Z_{\lambda,\theta}\|_{H_s^{-1}}^2 .
 \end{aligned} \tag{I2}
$$

Let $\mathcal P_2^0$ be the real zero-mean trigonometric polynomials of degree at most two. Then

$$
 \boxed{
 B_N=\frac{k_0^2}{j_0}
 \left[\min_{\lambda\in\mathcal M_N,\ h\in\mathcal P_2^0}
  \max_\theta\{W_\lambda(\theta)-h(\theta)\}-W_*\right],
 \qquad W_*=\frac{J}{4L}.
 } \tag{I3}
$$

Here $J$ without a design argument denotes (17). In fact $Z_{\lambda_*,0}=z_{\rm ext}/(2L)$ by (C1), and $W_{\lambda_*}$ is constant. Formula (I3) is a finite design and phase extremum with explicit spectral kernels. It does not assert that the optimizing coordinates have elementary expressions.

One may compute (I2) by (C3) with the load $g_\theta^0\lambda$ minus its two affine resultant weights at the moving zeros. The weights are $\int g_\theta^0(1\pm v)/2\,d\lambda=\Delta_0/2$ by the moments. Use force moments, dividing the density inverse by $L$, and remove both sheets' fundamental poles. The zero harmonic is equilibrated. Equivalently sum $|Z_{\lambda,\theta}e_i|^2$ over any $H_s$-orthonormal stable basis. Beyond spatial harmonic $M$ satisfying (C5), each sheet's force variation is bounded by $2\Delta_0$, giving uniform error at most $16\Delta_0^2/(LcD_sq^3 M^2)$ by the same proof. A uniform kernel error perturbs the minimum of maxima by at most that error. For fixed $\lambda$ the inner minimum of maxima also equals the largest average of $W_\lambda$ on at most five phases with probability weights integrating the first two harmonics to zero. Indeed at a minimizing polynomial the convex hull of the four harmonic coordinates of its active phases contains zero, or strict separation yields a descent direction by compactness. In four dimensions any such convex combination reduces to five points by eliminating affine dependencies. Conversely any such average is a lower bound. Existence follows from compactness of $\mathcal M_N$, norm continuity of point evaluation on the stable dual, and boundedness of the polynomial coefficients on sublevels by the zero mean and the lower bound on $h$.

**Necessity.** Finitely many sites and weights form a compact parameter space with collisions allowed. Take a sequence $d\downarrow0$ and feasible designs $\lambda_d$ of budgets $K=k_0d+c_dd^2$ with bounded $c_d$. Such near-minimizers exist by Appendix E and a pair of polygons. Extract $\lambda_d\to\lambda$, $c_d\to c$. Free testing gives $\lambda\in\mathcal M_N$. Put $U_d(\theta)=\int(g_\theta^0)^2d\lambda_d$. Its mean is at most $j_0$ and $U_d\ge Ld/K=j_0-O(d)$. Consequently $h_d=(U_d-\langle U_d\rangle)/(k_0d)$ is bounded in $\mathcal P_2^0$ by its Fourier integrals. Pass to a limit $h$.

Test the carrier with added stable displacement $df$ and affine correction producing the gap $g_\theta^0+dD_\theta f$. A further constant $o(d)$ restores feasibility uniformly for bounded $f$ and all phases. Indeed possible negative minima approach the two base zeros, and $D_\theta f$ vanishes there with a common Hölder modulus. The target work is

$$
 -Ld+KU_d(\theta)+d^2\{H_s[f]+2k_0 Z_{\lambda,\theta}f\}+o(d^2).
$$

Minimize the braces by the negative Riesz representative times $k_0$. Dropping the nonpositive mean deficit now requires $cj_0\ge k_0^2\max_\theta(W_\lambda-h)$. This lower test allows the actual sites to move off the rows and the limiting sites to coalesce.

**Realizability of the correction.** Fix $\lambda\in\mathcal M_N$. Within just one row vary positive masses at fixed row total and vary phases. The differential of the first two complex moments has real rank four. Otherwise a nonzero real combination of the four harmonics would take one constant value and have zero derivative at every positive site of the row. Subtracting that constant gives at least three double zeros, impossible for a nonzero trigonometric polynomial of degree two by multiplying by $e^{2iqx}$. The coefficients of both harmonics in $(g_\theta^0)^2$ are nonzero on this row. Thus an $O(d)$ perturbation of weights and phases realizes

$$
 U_d=j_0+k_0d h+O(d^2)
$$

for any prescribed $h$, with the same count. A linear path in local coordinates suffices. On any free field of bounded amplitudes and affine opening the change of work is $O(d)$, and after division by $d$ the first variation converges continuously in these coordinates.

**Sufficiency on the entire cone.** Use this path and $K=k_0d+cd^2$ with $cj_0>k_0^2\max(W_\lambda-h)$. If negative tests existed along a sequence, normalize the free carrier to $G=L$. A zero carrier is stable. Write $f_d$ for the stable part. The free gap repair in Appendix E and $J(\lambda_d)\ge j_0-O(d)$ imply $\|f_d\|=O(d)$ by solving the quadratic bound for negative work. For the latter estimate, affine openings of free minimizing fields stay bounded since the strip is strictly interior, and the unperturbed work is at least $j_0$. The actual affine coefficients are bounded as well, since the purchased mean square is bounded, the carrier is bounded and the physical endpoint inequalities bound the negative parts of the affine endpoint values. Passing to a subsequence, the limiting free gap must minimize for $\lambda$. By exact integration of free squares and Section 3 it is $g_\theta^0$ for some $\theta$.

For clarity, write the current carrier amplitude as the complex function $A(y)$, with gap oscillation $\Re(e^{iqx}A(y))$. Let $l$ interpolate $|A(0)|,|A(o)|$. The gap $g^b=l+\Re(e^{iqx}A(y))$ is feasible near the limiting orbit by strict interior slack and strict inward slopes of $l-|A|$ near both endpoints. At each endpoint choose the phase position $P_\pm^d$ minimizing the current oscillation. These converge to $P_\pm^\theta$. The actual affine opening at each end is at least $l-Cf_d(P_\pm^d)$ there. Interpolation gives a lower gap on both rows by adding to $g^b$ the expression $D_\theta f_d$ with the current points substituted. This lower gap is positive there for small $d$ by strict row slack. Hence squaring preserves the bound. The unperturbed work on $g^b$ is at least $j_0$, and the path variation on it is $k_0dh(\theta)+o(d)$. The stable cross term uses $Z_{\lambda,\theta}$ with $o(d)$ error by uniform continuity of stable unit traces. The resulting work divided by $d^2$ is bounded below by

$$
 cj_0+k_0^2 h(\theta)+H_s[f_d/d]+2k_0 Z_{\lambda,\theta}(f_d/d)+o(1)
 \ \ge\ cj_0-k_0^2(W_\lambda(\theta)-h(\theta))+o(1).
$$

This contradicts negativity. Letting $c$ decrease to the bound and subtracting (17) proves the formula.

**Strictness and six sites.** Translation averaging and polarization give

$$
 \langle W_\lambda\rangle-W_*=
 \left\langle\|Z_{\lambda,\theta}-Z_{\lambda_*,\theta}\|_{H_s^{-1}}^2\right\rangle .
 \tag{I4}
$$

Indeed translating back to phase zero averages the design to $\lambda_*$ and acts isometrically on $F_s$. Equality would annihilate every stable test. The mean in the original phase coordinates of the difference functional is $\Delta_0\int Cf\,d(\lambda-\lambda_*)$, as the endpoint terms cancel. High spatial harmonics $|m|\ge2$ admit arbitrary independent smooth row values, so all those moments of the row differences vanish. The other moments already agree. Fourier uniqueness contradicts atomicity. Compactness now gives strict positivity for fixed $N$.

At six sites the rows are equilateral triples. Translation by one third of a period preserves the design, so averaging any competing $h$ over the three translations removes it without increasing the maximum. Up to reflection and translation only a relative angle $\alpha\in[0,\pi/3]$ remains. Thus the exact six-site coefficient is

$$
 B_6=\frac{k_0^2}{j_0}
 \left[\min_{0\le\alpha\le\pi/3}
 \max_{0\le\theta\le2\pi/3}W_{\lambda(\alpha)}(\theta)-W_*\right].
 \tag{I5}
$$

Here $\lambda(\alpha)$ gives mass $1/6$ to phases $2\pi i/3$ on one row and $2\pi i/3+\alpha$ on the other, $i=0,1,2$. Unperturbed equal springs already realize this coefficient at the minimizing offset. Appendix L resolves this angle in both examples.

## Appendix J. Uniform count law down to onset

**Theorem 6.** Fix the geometry and hypotheses of Theorem 1. There are $d_1>0$, a count $N_0$ and a finite constant $C$ independent of $d,N$ such that

$$
 \left|\frac{N^3(K_N^\star-K_\infty^\star)}
 {32\zeta(3)\gamma b_*^2}-1\right|\le\frac C N
 \qquad (0<d\le d_1,\ N\ge N_0).
 \tag{J1}
$$

Here $b_*=K_\infty^\star/2$ and $\gamma$ is (9). The constants may depend on clearance. In particular

$$
 \lim_{\substack{d\downarrow0\\N\to\infty}}
 \frac{N^3(K_N^\star-K_\infty^\star)}{d^2}
 =\lim_{N\to\infty}N^3B_N
 =\frac{\zeta(3)L^2 k_0^2}{4\pi^3D_r}.
 \tag{J2}
$$

The joint limit concerns the leading coefficient. The cubic correction in (18) follows along joint paths with $N^{-1}=o(d)$ in fixed stress units. No condition on the path is needed in (J2).

**Upper estimate.** Write $b'=b_*$ locally, so $b'\asymp d$. A difficulty at onset is the loss of stiffness on the two relative affine modes. In Section 7 give the complement $w=f+l$, stable plus relative affine, the norm

$$
 \|w\|_{b'}^2=\|f\|_{H_s}^2+b'(|l(y_1)|^2+|l(y_2)|^2).
$$

The continuous form $H$ is uniformly equivalent to this norm. Indeed the stable target energy controls $f$ and the row work controls the two affine values after subtracting its stable traces. Constants below are uniform after reducing $d_1$.

Normalize the carrier by $G=L$. At fixed carrier, comparison with a bounded feasible affine opening gives bounded row traces in mean square and $f=O(\sqrt{b'})$ for the continuous constrained minimizer. The affine coefficients are bounded. Removing $f$ and repairing by a constant of order $\|f\|$ improves the estimate to $f=O(b')$ by minimality. At zero order the affine minimizer is unique. It interpolates the endpoint amplitudes when feasible, and in general minimizes a strictly convex two-row work over the closed feasible affine set. This minimum and its minimizer are continuous in the carrier by compactness and the constant repair argument. More explicitly, along any sequence tending to a carrier at $d=0$, the stable part vanishes and comparison with each feasible free opening gives the unique limiting affine minimizer. By Section 3 the limiting minimum row work minus $j_0$ vanishes only on the base orbit. Hence on a fixed closed neighborhood $U$ of that orbit there is a common open gap on fixed bands around the two rows, with $\sum_r\psi_r$ bounded below. Outside $U$ the margin $\Phi$ is at least $c b'$ for some $c>0$, by the same compactness argument and $Ld/(2b')\to j_0$.

For carriers in $U$, the constant-opening test gives pressure mass $O(b')$. The scaled estimate of Lemma 2 therefore gives

$$
 |\widehat g_{a,r}(m)|\le C b'e^{-\beta|m|}\qquad (|m|\ge2).
 \tag{J3}
$$

The finitely many noncarrier harmonics omitted from the large-frequency proof obey the estimate by the stable bound. The low carrier coefficients are bounded. For $n_r\asymp N$, quadrature of the square thus costs $O(b'^2 e^{-cN})$ in work, since the low polynomial square is integrated exactly for $n_r\ge3$. In the residual of Lemma 3 the affine test sees only the mean alias, of size $O(b'^2 e^{-cN})$ before scaling. Its scaled norm is $O(b'^{3/2}e^{-cN})$. The other low blocks are uniformly bounded on the stable space. The zero block couples stable and affine components, but all its scaled residuals are exponentially small with norm $O(b'^{3/2}e^{-cN})$.

For precision, the compliance expansion of Section 7 is uniform for stress in this compact interval by the same scaled coercivity and cutoff proof. The paired aliases of $|j|<n_r/2$ have scalar error bounded by $C(1+j^2)n_r^{-5}$ after summing over the nonzero multiples. The matrix error is bounded by the sum of squared row components times $C|m|^{-5}$. Equation (J3) bounds the discarded tail including any alias into the zero block. Thus (13) has absolute error $O(b'^2N^{-5})$. In the scaled complement norm the grid form error is $O(N^{-3/2})$ by the product estimate of Section 7 applied to the traces multiplied by $\sqrt{b'}$. The affine-affine error vanishes for the uncorrected grid. The inverse changes by $O(N^{-3/2})$ in these norms.

Purchase on each row

$$
 b_{r,N}=b'+2\zeta(3)\gamma b'^2 n_r^{-3}
               +\gamma b'^2 N^{-4}. \tag{J4}
$$

This adds $O(b'N^{-3})$ to the scaled operator and $O(b'^{3/2}N^{-3})$ to the scaled residual. The original residual has norm $O(b'N^{-3/2})$ on $U$. The inverse and residual changes therefore affect its squared norm by $O(b'^2 N^{-9/2})$. The margin in (J4) dominates this and the quadrature error for large $N$. Outside $U$, even the general trace estimate bounds the work perturbation by $O(b'N^{-3/2})$ and the squared residual by $O(b'N^{-3})$, since the minimizing row traces are bounded in $H^{3/2}$ by the stable and affine estimates. The margin $c b'$ suffices. Section 7.3 proves feasibility. Rounding the equal split changes the sum of inverse cubes by $O(N^{-5})$. This gives the upper half of (J1).

**Lower estimate.** By the upper bound restrict to feasible budgets with $\delta=K-2b'\le C b'^2 N^{-3}$. The bands, exposure slope, perturbation radius and positive lower bound on $\psi_*$ in Section 5 can all be chosen uniformly. So can (10). Indeed $D_\tau$ has bounded Lipschitz constant and vanishing mean uniformly, by the uniform first derivative bounds. The small-step test in Section 6.1 then puts the minimizing perturbation inside the common radius. In moving the forces to the rows use exponent $5/6$ in Section 6.2 and retain the mass factor. The root mean square movement in the dual norm is at most

$$
 C(K^{1/6}\delta^{5/6}+\delta)\le C N^{-1}\sqrt{\delta}.
$$

Here $\sum k_i\ell_i=O(\delta)$ and the second term follows by weighted Cauchy-Schwarz in (10). Thus the moved mean square error is at most $\psi_*\delta(1+C/N)$.

There exists $A\ge1$ such that uniformly for every integer $m$,

$$
 R_m^V\succeq\frac{\gamma I}{(|m|+A)^3}.
$$

For large $m$ use the uniform $O(|m|^{-5})$ remainder of the clamped band symbol. For the finitely many remaining indices use continuity and positive definiteness. At phase harmonic $j$ of row $r$ let $P=P_{rj}(j)$, $G_j=b'\widehat g_r(j)$ and $a=A+|j|$. The diagonal and the shifted moments together contribute at least

$$
 \frac{\gamma}{a^3}|P-G_j|^2+
  2\gamma |P|^2\sum_{k\ge1}(kN_r+a)^{-3}.
$$

For the second term integrate (11) with weight $u^2e^{-au}/2$ on $(0,\infty)$ for both signs. With no sites take $P=0$ and retain only the diagonal. Since $kN_r+a\le k(N_r+a)$, minimizing the resulting quadratic over complex $P$ gives a lower bound

$$
 \frac{2\gamma\zeta(3)|G_j|^2}{(N_r+a)^3+2\zeta(3)a^3}
 \ \ge\ \frac{2\gamma\zeta(3)|G_j|^2}{(N_r+D a)^3},
 \qquad D=1+(2\zeta(3))^{1/3}.
$$

This last bound holds for $N_r=0$ too. Sum in $j$ and use Jensen with probabilities $|\widehat g_r(j)|^2/\psi_*$. Their mean $|j|$ is uniformly bounded by $M_1$ by Section 5 or (J3). A second application of convexity across rows gives

$$
 \delta(1+C/N)\ge
 2\gamma\zeta(3)b'^2\sum_r [N_r+D(A+M_1)]^{-3}
 \ge \frac{32\gamma\zeta(3)b'^2}{[N+2D(A+M_1)]^3}.
 \tag{J5}
$$

This proves (J1). Substitute (6) to obtain the joint limit. Alternatively first take $d\downarrow0$ at each fixed $N\ge N_0$ using (I1), then send $N$ to infinity. Both give (J2). Together with strictness at the finitely many smaller counts this yields constants $0<c_1<c_2$ and a common small interval on which

$$
 c_1d^2/N^3\le K_N^\star-K_\infty^\star\le c_2d^2/N^3
 \qquad(N\ge6).
$$

The constants and the onset of the asymptotic count range in (J1) are existence bounds. A specified coarse grid still requires a separate test such as (B1).

## Appendix K. The cost of requiring identical springs

Here $K_N^{=}$ requires **exactly** $N$ equal positive strengths. Counts include multiplicities. With at most $N$ one could omit a site. Put $r=\rho$, $p=P(r)$, $s=S(r)$ and

$$
 A=1+p^2/2,\qquad B_0=r^2+s^2/2,\qquad
 C_0=r+ps/2,\qquad E_0=B_0-\chi A>0.
$$

**Theorem 7.** Under Sections 2 and 3 including (5), along arbitrary joint paths $d\downarrow0$, $N\to\infty$,

$$
 \boxed{
 K_N^{=}-K_\infty^\star\ \sim\
 \begin{cases}
  32\zeta(3)\gamma b_*^2/N^3,& N\ \text{even},\\
  K_\infty^\star C_0^2/(A E_0 N^2),& N\ \text{odd}.
 \end{cases}} \tag{K1}
$$

The even result follows from (J1) and the equal allocation in (J4). The odd result includes arbitrary placements, even away from the rows. Two regular grids with counts differing by one attain its leading coefficient. This inverse square arises from integer allocation on two lines. It needs no continuously distributed area of springs.

**Exact odd counts at onset.** For every sufficiently large odd $N$ the exact normalized maximum free work for equal strengths is the smaller root

$$
 (A-R)(B_0-\chi R)=C_0^2/N^2.
 \tag{K2}
$$

In (H1) this holds for every odd $N\ge11$. In both reference geometries it holds for **every odd $N\ge7$**. To see why transverse motion cannot improve the two rows, set

$$
 c(v)=v+P(v)S(v)/2,\quad m=\min_{[0,r]}P',\quad
 M=\max_{[0,r]}c',\quad E=B_0-\chi R.
$$

The smaller root lies in $(0,A)$ by $C_0^2\le A B_0$ and $E_0>0$. It suffices that the parallel tests of Appendix H are feasible for $0\le t\le C_0/(NE)$ with $u=-t$ and that

$$
 N\ge7,\qquad NE_0>2M^2/m^2 . \tag{K3}
$$

For fixed geometry satisfying (5), $m>0$ by the positive hyperbolic sums and $M$ is finite. The tests are feasible in an interval about zero. Within (H1) we have $m>.99$, $M<1.53$ by $P'(1)\le1+z^2/2$ and $S'(1)\le z^2$. Use $E_0\ge r^2+.98^2/2-.04^2(1+.8^2/2)$, retaining $r^2=1/4$ in the examples. These estimates give (K3) and $C_0/(NE)<.26$ in the stated ranges.

Assign each site to its closer row, breaking ties arbitrarily. Reflect so that the positive row has a majority. Put $h_i=r-|v_i|$, $h=\sum_i h_i$. Averaging the parallel tests over directions gives numerator $(1-tv_i)^2+(P(v_i)-t S(v_i))^2/2$ at site $i$. The sum of the linear coefficients is $-2\sum_i c(v_i)$ with $\sum_i c(v_i)\ge C_0-Mh$. Define $x=\min(h,C_0/M)$, so $0\le x\le r$. The total loss in the constant terms satisfies

$$
 D_0=\tfrac12\sum_i(p^2-P(v_i)^2)
 \ \ge\ \tfrac12m^2\sum_i(2rh_i-h_i^2)
 \ \ge\ \tfrac12m^2(2rx-x^2).
$$

For the last step reduce the $h_i$ to nonnegative numbers summing to $x$ and use the square of their sum. Choose $t=(C_0-Mx)/(NE)$, which vanishes if $h\ge C_0/M$. Since $v_i^2+S(v_i)^2/2\le B_0$, the summed mean work minus $NR(1+\chi t^2)$ is at most

$$
 \frac{C_0^2-(C_0-Mx)^2}{NE}-D_0
 \le\left(\frac{M^2}{NE}-\frac{m^2}{2}\right)(2rx-x^2)\le0.
$$

Here $C_0\le Mr$. Any inward motion gives strict inequality, as does a count difference greater than one at the extreme levels. These bounds apply for arbitrary phases.

Conversely take regular polygons of $(N\pm1)/2$ sites on the respective rows. For the least endpoint interpolant $H+Dv$, $HD=a\cdot b'$ and $D^2\le |b'|^2$ in the notation of Appendix H with general vectors. The affine square averaged with the actual row fractions is at least $|a|^2+r^2|b'|^2+2a\cdot b'/N$. Increasing the endpoint openings only increases this affine work. The first two moments of each row integrate the oscillations exactly, yielding the two equal blocks with diagonal $A,B_0$ and cross entry $C_0/N$. This proves attainability. In the stated ranges of (H1), equality also requires both row moments of orders one and two to vanish separately. Indeed at $t=C_0/(NE)$ every direction must give the minimum, and the derivative of work minus target times denominator with respect to $t$ must vanish identically. The first harmonic coefficients on the two rows are proportional to $(1\mp rt)(\pm p-st)$, and the second to $(\pm p-st)^2$. Each pair and its derivatives form an invertible two-by-two matrix, since $p>st$ and $p>rs t^2$ by $t\le1.5r/(NE_0)$ and (K3) with the preceding numerical bounds. Thus all four moments vanish. The same block calculation proves sufficiency. In particular $A-R=C_0^2/(E_0N^2)+O(N^{-4})$. The fixed-count expansion alone would not justify (K1).

**A design consequence at seven sites.** In each reference geometry the rows must contain a regular triangle and a square, with arbitrary relative shift at this order. For four unit complex phases the first two power sums give zero first and second elementary symmetric functions. The third is the product times the conjugate first, also zero. Thus the four phases are the roots of $z^4+\text{constant}=0$. With independently adjustable strengths these same positions match the continuous slope by giving the triangle and square half the budget each. The stiffness per triangle site then exceeds that per square site by a factor of $4/3$. Relative to the best seven identical sites this saves a fraction $1-R/A$ in the limiting total stiffness, between $.0135$ and $.0137$ in both examples. Using six identical springs instead also matches the continuous slope. By the finite comparison in Appendix H with gap $\Delta_0^2(A-R)$, the six-site design and the independently weighted seven-site construction each cost strictly less than every seven-identical design through $d=2.1\,10^{-7}$ and $6.0\,10^{-7}$ MPa respectively for the 20 and 40 mm overlaps.

**Odd lower bound in the full field.** Write $\eta=1/N$, $K_*=K_\infty^\star$. It suffices by the construction below to treat feasible costs $K=K_*[1+O(\eta^2)]$. Normalize the continuous critical field $u_*$ by the free projection of Section 8.2. Then $u_*-u_0=O(d)$ in the energy space including the affine coordinates, by the stable estimate and constant repair. Take an odd free field $h_0$ with gap $\Delta_0(v+S(v)\cos qx)$ and $G[h_0]=L\chi$. Define

$$
 h_d=h_0+v(u_*-u_0)
$$

by multiplying both sheet differences by the affine coordinate extended across the sheets, choosing fixed gauges. This field is odd under Section 3.3. Its gap is $v g_*+\Delta_0(S-vP)\cos qx$. The last coefficient vanishes at both ends and is bounded by a constant times distance to the nearer end. Uniform $C^1$ convergence and the strict inward derivatives at the base zeros imply $g_*\ge c\,\operatorname{dist}(y,\{0,o\})$ on the overlap. Indeed integrate from the nonnegative boundary values near those zeros and use compact slack elsewhere. Thus $u_*+u h_d$ is feasible for both signs of all sufficiently small $u$, uniformly in $d$.

Average its translates. By (8) at $u=0$ the equal-weight mean distance to the assigned rows is $O(\eta^2)$. The phase-averaged cross trace is uniformly Lipschitz, with opposite row values tending to $\pm\Delta_0^2 C_0$. Orient as above, so its discrete mean is at least $\eta(\Delta_0^2 C_0+o(1))-O(\eta^2)$. The averaged unpurchased cross form vanishes by parity. The unpurchased quadratic term $Q[h_d]$ equals $-Ld\chi+O(d^2)$ by free orthogonality, while the mean squared trace tends to $\Delta_0^2 B_0$. At $u=0$ the work is at most $(K-K_*)\psi_*$. With $u=-\eta C_0/E_0$, divide the nonnegative averaged work by $K_*\Delta_0^2\eta^2$. Since $\psi_*/\Delta_0^2\to A$, this requires

$$
 \liminf\frac{K-K_*}{K_*\eta^2}\ge\frac{C_0^2}{A E_0}.
$$

**Odd upper bound.** Use the two polygons above with total cost $K_*(1+c\eta^2)$, $c>C_0^2/(A E_0)$. Let $M_\pm$ be the bilinear continuous row means of gap products, $M=(M_++M_-)/2$, $D=(M_+-M_-)/2$. Relative to $Q_*=Q+K_*M$ the purchased form changes by

$$
 K_*[\eta D+c\eta^2 M+c\eta^3 D+\mathcal R_N],
 \qquad \|\mathcal R_N\|=O(\eta^{3/2}).
$$

The norm uses the ordinary energy space with affine coordinates. Section 7.2 gives the operator estimate and (J3) gives $\mathcal R_N[u_*]=o(\eta^2)$ uniformly. Under the involution $M$ is invariant and $D$ changes sign.

If there were negative tests along a joint sequence, the even free carrier must be nonzero. Otherwise the even complement and entire odd sector are coercive with lower bound $c' d$ times the ordinary squared norm, absorbing the perturbation. For the odd sector this follows by separating the odd free wave and affine tilt, whose leading diagonal coefficients are positive by (5) and $r>0$, and absorbing stable cross terms by the free gap. The stable part keeps a fixed positive coefficient. Translate the field to align the even carrier and scale it to that of $u_*$. This merely changes grid origins in the uniform estimates. Write the test as $u_*+w+z$, with $w$ even and carrier-free, $z$ odd. Let $R_*(v)=Q_*(u_*,v)$. Its nonnegative pressure representation in Section 5 and feasibility of both $u_*+w\pm z$ imply

$$
 R_*(w)\ge \int |Cz|\,d\omega_*\ge0 .
$$

The unperturbed work is exactly $2R_*(w)+Q_*[w]+Q_*[z]$. With $X=\|w\|+\|z\|$, the perturbation is bounded in magnitude by $C d(\eta^2+\eta X+\eta X^2)$ since $D[u_*]=0$. Absorption yields $X=O(\eta)$, stable components $O(\sqrt d\,\eta)$, and $R_*(w)=O(d\eta^2)$.

Pass to a subsequence. The gap of $z/\eta$ converges uniformly to $\Delta_0(l v+S(v)(a_1\cos qx+a_2\sin qx))$. The measure $\omega_*/d$ concentrates at the two base zeros with positive limiting masses by symmetry and the constant-opening test, since $K_*/d\to k_0$. Hence the preceding absolute-value estimate forces $l=a_1$. This step retains the coupling of the tilt to the carrier even though the contact pressure is small.

Divide by $K_*\Delta_0^2\eta^2$. Discard the nonnegative even work and stable target work. The odd quadratic contributes in the limit at least $r^2l^2+(s^2/2-\chi A)|a|^2$. The skew term contributes $2rl+psa_1$, since $D(u_*,w)=0$. The extra purchase contributes $cA$ and the quadrature remainder vanishes by the estimates above. The lower limit is at least

$$
 cA+E_0 a_1^2+2C_0a_1+(s^2/2-\chi A)a_2^2
 \ \ge\ cA-C_0^2/E_0>0 .
$$

This contradicts negativity and proves (K1). For any fixed sufficiently small positive $d$ the same estimates give two-sided order $K_*/N^2$ along odd counts. In the lower test the row cross value stays bounded away from zero, so a sufficiently small fixed multiple of $-\eta$ suffices. For the upper bound, coercivity absorbs the skew cross term at a cost bounded by a constant times $d\eta^2$, covered by choosing $c$ large. The explicit odd coefficient in (K1) uses $d\downarrow0$.

**When sites may be omitted.** If one can choose any count up to $N$ with identical strengths within the chosen design, the free-strength optimum at $N$ is a lower bound. The largest even count at most $N$ gives a matching upper bound at leading order by (J1) and (J4). Thus the leading law is again the even one. For large odd $N$ the ratio of the exact-count excess to that at $N-1$ diverges along every joint path, although the ratio of the total costs tends to one.

## Appendix L. Resolving the six-site angle

**Theorem 8.** In both reference geometries (I5) is minimized only by aligned row triangles, modulo symmetry. Their worst carrier phases relative to a common vertex are $\theta=\pi/6+j\pi/3$, $j=0,\ldots,5$. The coefficient is given by (L4) below with no remaining optimization. The same assertions hold at any geometry of Theorem 5 satisfying (L3).

Let $R_m(y,z)$ denote the real symmetric relative compliance at stress $\sigma_0$ for a longitudinal force moment of order $m\ge2$. Add the two sheet inverses (C3) and divide by $L$. Write $e=\epsilon$, $f=o-e$, $p=\Delta_\epsilon/\Delta_0$ and $c_0=1$, $c_{\pm1}=-p/2$. Define, summing over $j=-1,0,1$ with $m=3n+j$,

$$
 \begin{aligned}
 U_n&=\sum_j c_j^2 R_m(e,e),\\
 V_n&=\sum_j (-1)^j c_j^2 R_m(e,f),\\
 D_n&=\sum_j c_j [R_m(e,0)+(-1)^m R_m(e,o)] .
 \end{aligned}\tag{L1}
$$

For row origins $0,\alpha$ put $x=3(\theta-\alpha/2)$ and $y=3\alpha/2$. By (I2),

$$
 \begin{aligned}
 \frac{W_{\lambda(\alpha)}(\theta)-W_*}{\Delta_0^2}
 &=\sum_{n\ge1}\{U_n+V_n\cos(2ny)-2D_n T_n(x,y)\},\\
 T_n(x,y)&=
 \begin{cases}
 \cos(nx)\cos(ny),&n\ \text{even},\\
 -\sin(nx)\sin(ny),&n\ \text{odd}.
 \end{cases}
 \end{aligned}\tag{L2}
$$

Indeed the two triangles integrate the moments at $m=0,1$ exactly. At every positive index $m\ge2$ their additional force in units of $\Delta_0$ is
$c_j e^{-ij\theta}(\delta_e+(-1)^j e^{-3in\alpha}\delta_f)/2$.
The common contact correction is $-e^{-im\theta}(\delta_0+(-1)^m\delta_o)/2$. Square the sum, subtract the contact square and include the negative frequency. Reflection about $o/2$ interchanges the row kernels. This gives (L2), including the alternating sign of the far contact. All nonlocal kernels have exponential tails by Section 7.1, while $U_n=O(n^{-3})$.

A sufficient pair of strict tests is

$$
 \begin{aligned}
 P_*&=-D_1-\sum_{n\ge1} n|V_n|-\sum_{n\ge2} n|D_n|>0,\\
 Q_*^{\rm ang}&=D_2-\sum_{k\ge2} k^2|D_{2k}|>0 .
 \end{aligned}\tag{L3}
$$

At $y=0$ the decrease from $x=-\pi/2$ to any $x$ is at least $2Q_*^{\rm ang}(1-\cos(2x+\pi))$ by $1-\cos(ku)\le k^2(1-\cos u)$. Now keep $x=-\pi/2$ as $y$ ranges over $[0,\pi/2]$. The $n=1$ contact term increases by $-2D_1\sin y$. For every $n$, $\sin^2(ny)\le n\sin y$, and for even $n$, $1-\cos(ny)\le n\sin y$. For odd $n$ use $|\sin(ny)|\le n\sin y$. The increase of the full expression is therefore at least $2P_*\sin y$. Thus the minimum of the maximum is strict at alignment. In particular the one-sided derivatives of the two reflected active tests in the relative angle have opposite nonzero signs. The phase derivative vanishes at either active phase, so this holds also if the physical phase is held fixed. Substitution yields

$$
 \boxed{B_6=\frac{k_0^2\Delta_0^2}{j_0}
 \left[\sum_{n\ge1}(U_n+V_n)-2\sum_{k\ge1}(-1)^k D_{2k}\right].}
 \tag{L4}
$$

**Enclosures.** In order of increasing overlap the directed lower bounds on $10^9(P_*,Q_*^{\rm ang})$ are $(3503544,172315)$ and $(4099390,251981)$. With length in mm, force in N and stress in MPa, the respective $B_6$ enclosures are $(14885877.152,14885877.387)$ and $(1526732.252,1526732.282)$ in $\mathrm{N}/(\mathrm{mm}\,\mathrm{MPa}^2)$. They concern the excess, with the continuous second-order term already subtracted. Equation (L4) gives the coefficient as an absolutely convergent spectral series.

**Reproducing the bounds.** The script six_offset.py evaluates 500 groups in (L1) by directed integer intervals. For clarity the following gives the inversion and the omitted-tail proof. Use physical distances in a sheet of width $b$. Put $k=mq$, $h=\eta/m$, $a=\sqrt{1-h}$, $c=\sqrt{1+h}$. In units $1/(4hD_s Lk^3)$ the whole-line response to a source at $z$ is
$e^{-ak|x-z|}/a-e^{-ck|x-z|}/c$, with $x$ here a transverse coordinate. This follows by factoring the fourth-order operator. Add homogeneous decays from both ends. For $\xi=a,c$ set $M_\xi=\xi^2-\nu$, $S_\xi=\xi(\xi^2-2+\nu)$, $E_\xi(t)=e^{-\xi kt}$. In the sum and difference of the two end systems, $\sigma=\pm1$, put
$l=(E_a(z)+\sigma E_a(b-z))/a$, $w=-(E_c(z)+\sigma E_c(b-z))/c$. The coefficient pair solves

$$
 \begin{pmatrix}
 M_a(1+\sigma E_a(b))&M_c(1+\sigma E_c(b))\\
 S_a(1-\sigma E_a(b))&S_c(1-\sigma E_c(b))
 \end{pmatrix}
 \binom{u_a}{u_c}=
 \binom{-M_a l-M_c w}{S_a l+S_c w}.
$$

These are the moment and shear conditions (3), with opposite signs of the shear for incident and reflected waves. Add $\sum_{\sigma,\xi}u_\xi [E_\xi(x)+\sigma E_\xi(b-x)]/2$ to the whole-line response. Use endpoint limits and add the sheet with coordinates $o-x,o-z$. For $m\ge1502$, $.9/m<h<1/m$, $.99<a<c<1.01$. The determinant without end exponentials is $aM_c^2-cM_a^2=h[2(1-\nu)(a+c)-2((1-\nu)^2+h^2)/(a+c)]>2h$. The perturbation is below $10e^{-.99kb}<h$, using $b=150$ and $q=2\pi/1000$. Thus each inverse entry is at most $2/h$. All reflected evaluations have the observing row at least 5 mm from either end, and every nonlocal direct evaluation has separation at least 5 mm. With $|l|,|w|\le3$, $|M_\xi|,|S_\xi|<1$ and $D_s Lq^3>10$, each of $U_n,V_n,D_n$, after removing only the direct diagonal of $U_n$, is bounded in absolute value by $10^5 e^{-.09 n}/n$ for $n>500$. Indeed the homogeneous coefficients are each bounded by $24/h$ and $.99(5q)m>.09n$. Multiplying by $n^2$ gives a tail bounded by its first majorant divided by $.08$ since the successive ratio is below $.92$.

The remaining two-sheet direct diagonal is $(1/a-1/c)/(2hD_s Lk^3)$, within factors $.998,1.002$ of $1/(2D_s Lk^3)$ by the mean value theorem. Integrating $(3t+j)^{-3}$ from 501 and 500 bounds its tail from below and above before applying these factors. The verifier brackets negative exponentials by Taylor degrees 23 and 24 after halving to argument at most $1/8$, then squares the intervals. It uses the same free-level enclosure as Appendix H. At $m=2$ a separate scaled transfer calculation via (C3) cross-checks all four response entries in each geometry. The transfer exponential uses 100 Taylor terms beyond the identity and a norm-series tail bound.

## Appendix M. Persistence of the aligned triangles

**Theorem 9.** Under the assumptions of Theorem 8 there exists $d_6>0$ such that for every $0<d<d_6$ the unique optimal design with at most six sites consists of aligned equilateral triples on the outermost permitted rows, with all six strengths equal. Here and below uniqueness is up to common translation, reflection and relabelling. This is a positive-load statement. Its proof gives no numerical value of $d_6$.

**Localization and active phases.** Denote the aligned probability by $\lambda_0$ and its exact critical budget by $K_c(d)$. The necessity and sufficiency proofs of Appendix I applied to this fixed design use $h=0$ and give
$K_c=k_0d+(k_0^2/j_0)\max_\theta W_{\lambda_0}(\theta)d^2+o(d^2)$.
Any sequence of competitors feasible at this budget as $d\downarrow0$ must converge, along subsequences and modulo symmetries, to $\lambda_0$. Indeed the free tests force the limiting moments, and the necessity argument of Appendix I bounds the limiting cost below by the maximum of $W_\lambda$ after averaging the polynomial correction over three shifts. Theorem 8 then forces alignment. This also excludes lost sites and collisions.

At $K_c$ choose a zero field $u_d=U_d+f_d$ as in Appendix G with free projection normalized by $G=L$ and $f_d$ stable. Write $g_d=Cu_d$. Along a subsequence $CU_d\to g_\theta^0$ smoothly, $\|f_d\|=O(d)$. Equality in the lower estimate for the work in the sufficiency proof of Appendix I requires
$W_{\lambda_0}(\theta)=\max W_{\lambda_0}$ and $f_d/d\to-k_0 H_s^{-1}Z_{\lambda_0,\theta}$ strongly by completion of squares. In particular $\theta$ is one of the six phases in Theorem 8. The gap convergence for $Cf_d/d$ also holds in $C^1$. The reaction measure has mass $O(d)$ by the constant-opening test, the six forces have total variation $O(d)$, and Section 5.1 gives a uniformly summable $O(|m|^{-2})$ first-derivative tail after division by $d$. Fixed harmonics converge by the one-dimensional embedding. Thus all phase translates by multiples of $2\pi/3$, their longitudinal reflections and their transverse sheet interchanges give a finite family of critical tests. The interchange here reflects $y$ and exchanges the sheets with reversed signs, without the half-period translation. Its effect on the limiting phase is a shift by $\pi$. The limiting phases of the family contain all six angles of Theorem 8.

**Nearby designs and tests.** Label the nearby sites by their reference vertices. Let $x$ collect the six changes of probability mass and six phase displacements, each group summing to zero after fixing the origin. Let $Y$ collect the six nonnegative inward distances. For one member of the critical family transport $f_d$ by the local maps of Appendix G with identity translation, freezing its values at the displaced sites. Write $u_X=U_d+f_d\circ A_X$ for this test, where $X=(x,Y)$. The same map acts on both sheets in disjoint patches around the six sites. The map is the identity outside the patches. Each test is feasible by the fixed strictly open bands. The maps can be chosen equivariantly under the finite group by using translates and reflections of one radial cutoff in local coordinates.

In addition to this test use $u_X+t h_X$, where

$$
 h_X=h_{\theta}+v(u_X-u_\theta^0),\qquad
 Ch_{\theta}=\Delta_0(v+S(v)\cos(qx_{\rm long}-\theta)).
$$

Here $x_{\rm long}$ denotes the longitudinal coordinate, $u_\theta^0$ is the base free field and $h_\theta$ is the free parallel variation in Appendix K. In the definition of $h_X$ use for $\theta$ the actual phase of the symmetric free carrier of that test at $d$, converging to its limiting phase. This carrier is nonzero for small $d$. The construction in Appendix K works uniformly for both signs of small $t$. Near the endpoints the maps are the identity, the gaps converge in $C^1$ with strict inward slopes near the base zeros, and elsewhere there is uniform slack. In particular $Cu_X$ bounds a fixed positive multiple of distance to the nearer end, and $Ch_X-v Cu_X$ vanishes at both ends with bounded slope.

Write $F_i(X,t)$ for the work of test $i$ under the proposed design at $K_c$, divided by $K_c$. At $X=0$ both $F_i$ and its $t$ derivative vanish at $t=0$ by criticality and two-sided admissibility.

We record the quantitative estimates needed for this family. With the actual carrier phase just specified, $U_d-u_\theta^0=O(\sqrt d)$ in smooth norms up to the common gauges. Indeed after adding a constant $O(d)$ to restore feasibility of $U_d$, the resulting free row work exceeds $j_0$ by at most $O(d)$, by zero target work and the stable bound. The strict amplitude inequality of Section 3 controls the squared antisymmetric amplitude. The repaired endpoint openings exceed their amplitude bounds by $O(d)$ because the affine row work is strictly increasing with each endpoint near the base orbit and the lower estimate already holds at the amplitude bounds. Normalization controls the remaining magnitude. Consequently $Q[h_X]=O(d)$ uniformly. The free part $h_\theta$ has target work $O(d)$ and pairs with any field by $-dG$, while the remainder is $O(\sqrt d)$ in energy norm. This proves a uniform bound on the quadratic coefficient of $F_i$ in $t$.

At $t=0$ subtract the free spring work of $U_d$ from $F_i(X,0)$. The remainder has first and second $X$ derivatives $O(d)$. This follows exactly as in Appendix G by changing variables in the transported stable energy and pairing $U_d$ by $-dG$. The transported values at the springs are constant in $X$. Also the first $X$ derivatives of $\partial_t F_i(X,0)$ converge uniformly near zero to those of the free spring cross work $2\int g_\theta^0 Ch_\theta\,d\lambda_X$ at the limiting phase. Indeed in $Q(u_X,h_X)$ the terms involving $U_d$ or $h_\theta$ pair by $-dG$, with transported factors of size $O(d)$ in the variable terms. The remaining terms pair the transported stable field with $v(U_d-u_\theta^0)$ or $v(f_d\circ A_X)$. After change of variables their derivatives are $O(d^{3/2})$ before division. This argument avoids differentiating the point loads twice.

**Control of all coordinates except relative rotation.** Suppose distinct feasible competitors at $K_c$ exist along a sequence with $d\downarrow0$. Average $F_i(X,0)$ over the full group. Its first derivative in $x$ vanishes at zero by transitivity on the sites and reflection through a vertex. At $Y=0$ the free spring part of this average is independent of $x$ exactly. Three rotations integrate the squared free wave at each site, and interchange equalizes the two row means. Inward derivatives of the average are strictly negative near zero by the strict slopes of $\Delta_0^2+F^2/2$. Hence for constants independent of the sequence,

$$
 0\le \operatorname{avg}_i F_i(X,0)\le -c|Y|+C d |x|^2 .
 \tag{M1}
$$

Each term is nonnegative. It follows that $|Y|\le C d|x|^2$, $F_i(X,0)\le C d|x|^2$ and $|\partial_t F_i(X,0)|\le C\sqrt d\,|x|$ by testing the two signs at $|t|=\sqrt d\,|x|$. Thus $x\ne0$. Take a subsequential unit limit of $x/|x|$. The first variations in this direction of both the free square and the free cross work must vanish at all six limiting phases. Both are polynomials of degree at most two in phase, hence vanish identically.

For the two rows let the signed first variations of their measures act on the harmonics of orders zero, one and two. The free square kills the first moment of their difference and the second of their sum. The parallel cross work kills the mass difference, the first moment of the sum and the second of the difference, with nonzero factors $r+ps/2,s+rp,ps/2$. The total mass variation is zero. Thus each row has zero variations of all these moments. At an equal triangle these equations leave only rotation. Indeed if $a_j$ are mass changes and $b_j$ are phase changes times the reference mass, the complex moments give $\sum(a_j+i b_j)\omega^j=\sum(a_j+2i b_j)\omega^{2j}=0$ with $\omega=e^{2\pi i/3}$. Conjugating the second and subtracting gives constant $b_j$ and then constant $a_j=0$. The only possible unit direction is therefore a nonzero relative rotation.

**Resolving the last direction.** Subtract the three-rotation average of $F_i(X,0)$ for the longitudinally reflected field from that for the original field. Call this difference $T_d(X)$. The two free contributions cancel identically, even for changed row masses, since the longitudinal reflection preserves each row mean. Hence $T_d(0)=0$ and its first and second derivatives are $O(d)$. By (M1), $T_d(X)=O(d |x|^2)$. Taylor expansion divided by $d|x|$ requires the directional derivative of $T_d/d$ in the limiting relative rotation direction to tend to zero.

In this derivative the transport of the field contributes zero. With the design frozen at the reference sites, the transported work is differentiable by the change of variables and the $C^1$ gap. It is nonnegative on both sides of zero and vanishes there. Subtraction therefore leaves precisely the derivative of the spring evaluation on the original fixed field. Along a relative rotation with unit change of $\alpha$, its free square has derivative zero since each triangle integrates that square exactly. The stable square contributes $O(d^2)$ after normalization by $K_c$. The cross term divided by $d$ converges by the $C^1$ limit to

$$
 -2k_0\,\partial_\alpha
  \left.\int g_\theta^0 C(H_s^{-1}Z_{\lambda_0,\theta})\,d\lambda(\alpha)
  \right|_{\alpha=0}
 =-k_0\,\partial_\alpha W_{\lambda(\alpha)}(\theta)\big|_{\alpha=0}.
 \tag{M2}
$$

Here the Riesz field on the left is held fixed. For the identity, the endpoint weights in (I2) are constant along triangle rotations and the squared dual norm of the change in $Z$ is $o(|\alpha|)$ by any trace Hölder exponent above $1/2$. A common rotation makes no contribution at an active phase by phase stationarity. Translation by $2\pi/3$ leaves (M2) invariant. Reflection reverses its sign and (L3) bounds its magnitude away from zero. The derivative of the difference thus cannot vanish in the limiting direction. This contradiction proves local exclusion and, by localization, global uniqueness. Feasibility at any smaller budget would also imply feasibility at $K_c$, completing the argument.

## Appendix N. Five identical sites require at least three levels

**Theorem 10.** In both reference examples, prescribe exactly five equal positive strengths. At onset every maximizing design has at least two sites strictly on each side of the middle line. Reflect so that the signed median is nonnegative. The three nonnegative heights in $v=2y/o-1$ have range greater than $.00002$. In particular no arrangement on one or two transverse levels is optimal, even with arbitrary longitudinal phases. The exclusion of two levels persists through $d=2\,10^{-9}$ and $5.9\,10^{-9}$ MPa for the 20 and 40 mm overlaps respectively. These small intervals certify a ranking, not the full range of its validity.

Use Appendix H with the sharper reference bounds $.995\le P(v)/v\le1$ and $.997\le S(v)\le1$. Write $P_0=.995$, $S_0=.997$. In each trial below the parallel parameter is $-t$. The numerator at a site with projection $c$ onto the chosen phase direction is

$$
 [1-tv+(P(v)-t S(v))c]^2. \tag{N1}
$$

We discard the normalization $1+\chi t^2\ge1$ for upper bounds. All $|t|\le.502$ so the tests are feasible on the entire overlap. It suffices to bound a convex average of tests. Section 24 of the placement supplement gives a competing design with normalized minimum above $1.022$. We show a uniform upper bound $1.02185$ for all the excluded one- and two-level cases.

**At most one site in a strict half.** If all sites are nonnegative, average directions with $t=.2$. The result is bounded by $(1-.2v)^2+(v^2+.04)/2\le1.02$ by convexity on $[0,.5]$. Otherwise take the negative site's direction as axis. With probability $w=.1387$ use this axis and $a=.073$ for $t$. With the remaining probability use either perpendicular direction equally and $b=.140$ for $t$. With $c$ the site projection onto the axis, the mean is

$$
 w[1-av+(P-aS)c]^2+(1-w)[(1-bv)^2+(P-bS)^2(1-c^2)] .
$$

Substitute $P=\kappa v$. Separate convexity gives a bound using endpoints of the height half-interval and of $[P_0,1]$, $[S_0,1]$ for $\kappa,S$. Take $c=1$ on the negative site. For each other site maximize the quadratic on $[-1,1]$ by checking the endpoints and any concave vertex. The weighted total is below $1.021839$ by the rational calculation in five_equal.py. Reflection treats the other half. This includes repeated sites and sites at zero.

**Two negative sites and a common nonnegative height.** The negative heights may be different. Choose a unit bisector giving both negative sites the same projection $k\in[0,1]$, allowing a normal for opposite directions. Suppose the other three heights all equal $u\in[0,.5]$. Set $k_c=.028$.

When $k\ge k_c$, use the bisector and $t=P(u)/S(u)$. The positive oscillations vanish. On a negative site of height $-a$ the gap is at most $1+at-k_c(P_0a+S_0t)$. At the endpoints $a=0,.5$ this gives the uniform upper bound on the total

$$
 \frac25\max\{1,1+u/(2S_0)-k_c(P_0/2+S_0P_0u)\}^2+
 \frac35(1-P_0 u^2)^2 . \tag{N2}
$$

When $k<k_c$, test both signs of the axis with a common $0\le t\le1/2$. On the negative sites let $X_i=1+a_i t$, $Y_i=P(a_i)+S(a_i)t$. Put $X=1+t/2$, $Y=.5+t$, $U=1-ut$, $V=P(u)-S(u)t$. For projections $c_j$ of the three other directions let $\mu$ and $q_2$ be their mean and mean square. They satisfy $q_2\le 2/3+|\mu|$. Indeed for $|3\mu|\le1$, maximize the sum of squares on the section of the cube at fixed sum. At a vertex two coordinates are endpoints, giving at most $2+9\mu^2$. For larger mean use $q_2\le1$.

The better sign costs at most the sign average minus $2|D|$, where
$D=-(k/5)\sum_i X_iY_i+(3/5)\mu UV$.
The part $(3/5)|\mu|V^2$ from the moment bound is at most $|V|[|D|+(2/5)kXY]/U$. Since $|V|\le.5$, $U\ge.75$, the term in $|D|$ is absorbed. Thus an upper bound is

$$
 \frac25(X^2+k_c^2Y^2)+\frac35U^2+\frac25V^2+
 \frac25 k_cXY|V|/U . \tag{N3}
$$

The finite arithmetic is specified here for independent verification. On each interval $[l,h]=[i,i+1]/10000$, $0\le i<5000$, use $h$ in the positive linear term of (N2) and $l$ in its negative terms. For (N3) choose $t=\max(0,(z-.2)/(.6z^2+.5))$ at $z=(l+h)/2$. This same trial covers the whole interval. Use $1-lt$ in the numerator, $1-ht$ in the denominator, and bound $|V|$ by $\max(|P_0l-t|,|h-S_0t|)$. The respective upper bounds over all intervals are $1.021115$ and $1.021679$.

**Separation and positive load.** Move the three nonnegative sites to their smallest height and use the preceding trial there. On the physical strip the derivative of (N1) with respect to $v$ has magnitude below nine by (H2), $P'\le1+.19^2/2$, $|S'|\le.19^2$ and $|t|\le.502$. Undoing a height spread of at most $.00002$ adds at most $(3/5)9(.00002)$ to $1.02185$, still below $1.022$. This proves the asserted strict separation. For a design restricted to two levels, the gap in free work is at least $.00015\Delta_0^2$. Appendix H and the trace constant of (F26) give the stated positive-load comparisons. The proof does not require balance or fixed pair spacing.

**Scope.** The conclusion is a restriction on the full optimizing set. The particular three-level design of (F43) is a witness. Its global optimality has not been established.

## Appendix O. Eight and ten identical springs

**Theorem 11.** For the two reference geometries and exactly eight identical springs the unique optimum for sufficiently small positive $d$ consists of two squares on the extreme levels, staggered by $L/8$. For ten identical springs the unique optimum in that regime consists of two aligned pentagons. The cost excess is $B_N^{=}d^2+o(d^2)$ with coefficients given below. These statements allow common translation, reflection and relabelling. At strict first order the relative origin is arbitrary.

Write $l=N/2=4,5$. Equality in the first-order test requires $l$ phases of equal weights in each row, with vanishing first two moments. The first two elementary symmetric polynomials therefore vanish. The polynomial of degree $l$ with those unit roots has coefficients paired by conjugation times the root product, so its last two nonconstant coefficients also vanish. This leaves precisely a regular polygon. The necessary test in Appendix I applies to equal strengths, and averaging over the $l$ rotations kills $h$. Its fixed-design sufficiency test with $h=0$ gives the converse. Thus we only need the minimum over relative rotations of the maximum of $W_\lambda$.

Use (L1) with $m=l n+j$, $x=l(\theta-\alpha/2)$ and $y=l\alpha/2$. In (L2) the even case now means $l n$ even and the odd case $l n$ odd. This follows from the sign of the far contact. Unoccupied frequencies contribute zero after subtracting the continuous square. Write $Q_*^{\rm ang}$ as in (L3) for each new sequence.

**Squares.** At $y=\pi/2$ the odd terms of the contact sum vanish. Positivity of $Q_*^{\rm ang}$ gives exactly $x=0,\pi$ modulo $2\pi$ as maxima, by the same cosine inequality as in Appendix L. Test $x=\pi$ for $y<\pi/2$. Since $V_1>0$, the increase from the staggered maximum is bounded below by

$$
 2\cos y\left[D_1-\sum_{n\ge2}n(|D_n|+|V_n|)\right].
 \tag{O1}
$$

Use $|\sin(nu)|\le n\sin u$ with $u=\pi/2-y$ and $1-\cos(nu)\le n\sin u$ for even $n$. The bracket is strictly positive.

**Pentagons.** At $y=0$ the maxima are exactly $x=\pm\pi/2$ modulo $2\pi$ by the angular bound. At $x=-\pi/2$ put $t=\sin y$. The increase from the aligned maximum divided by $2t$ for $t>0$ is bounded below by

$$
 \sum_{n=1}^5
 \frac{V_n[(-1)^n T_{2n}(t)-1]/2+
 D_n[T_n(0)-T_n(t)]}{t}
 -\sum_{n>5}n(|V_n|+|D_n|),
 \tag{O2}
$$

where $T_n$ here denotes the Chebyshev polynomial $\cos(n\arccos t)$. This follows by writing $T_n(\sin y)=\cos(n\pi/2-ny)$. Each numerator has zero constant term. The polynomial after division has degree at most nine. On each of 16 equal subintervals of $[0,1]$ substitute $t=(j+z)/16$ and take the smallest Bernstein coefficient in $z$. For power coefficients $a_k$ these coefficients are $\sum_{k=0}^h a_k\binom hk/\binom9k$ at indices $h=0,\ldots,9$, by binomial expansion. The Bernstein basis is nonnegative and sums to one. This certifies strict positivity throughout.

**Enclosures and exact coefficients.** In the order 20 and 40 mm the lower bounds for the bracket in (O1), multiplied by $10^9$, are $1519491,1435080$. Those for (O2) are $32101,31981$. The corresponding lower bounds on $10^9 Q_*^{\rm ang}$ are $95270,96173$ for squares and $52826,42673$ for pentagons. The verifier of Appendix L uses respectively 375 and 300 groups with tail majorant $10^5 e^{-.03 l n}/n$ with $l$ sites per row. Thus the first omitted spatial index is at least 1502 in each case. Put $\varepsilon_4=-1$ and $\varepsilon_5=1$. Then

$$
 B_{2l}^{=}=\frac{k_0^2\Delta_0^2}{j_0}
 \left[\sum_{n\ge1}(U_n+\varepsilon_l^n V_n)
       -2\sum_{k\ge1}(-1)^kD_{2k}\right].
 \tag{O3}
$$

In Appendix L units, the intervals for $B_8^{=}$ are $(2089554.093,2089554.269)$ and $(208311.732,208311.755)$. Those for $B_{10}^{=}$ are $(2574281.571,2574281.712)$ and $(237678.064,237678.083)$. Thus, at sufficiently small positive increments, the optimal eight identical springs require strictly less total stiffness than the optimal ten identical springs in both examples.

**Positive-load uniqueness.** We detail the changes to Appendix M. Use the rotations by $2\pi/l$, reflection through the near vertex at zero, and interchange of the sheets with translation by the optimal offset. These act transitively on the sites, since twice the offset is a polygon period or zero. They generate all $2l$ active phases $\theta=(\pi/2+j\pi)/l$. The derivative in relative rotation has opposite nonzero signs on reflected tests by (O1) or (O2) and phase stationarity. The compactness, transport, slope and averaging arguments through (M1) use only strict band slack, rotation exactness through degree two and transitivity. These conditions still hold. The two moment tests now have $2l$ zeros, and there are no mass changes. On each row the real phase displacements have zero discrete Fourier coefficients at one and two, hence also at their negatives. For $l=4,5$ these exhaust the nonconstant frequencies. Only rotation survives, so the reflected difference argument (M2) again gives a contradiction. This proves the asserted persistence.

## Appendix P. Positive-load persistence at three and four sites

**Theorem 12.** In both reference examples, for sufficiently small positive $d$, the unique optimum for three identical springs is a regular middle triangle. The unique optimum for at most four independently weighted springs is the four equal springs on the two outermost levels, with antipodal pairs in quadrature. As usual common translations, reflections and permutations are immaterial. No numerical endpoint of either persistence interval is asserted.

**A smooth family of admissible variations.** We give details since a direct Hessian of the point-load displacement would require regularity not available here. Use Appendix G to localize competitors at the exact critical budget of the proposed probability. The free optimizers are unique in the respective classes by Appendix H and the unrestricted four-site proof (F37). A zero field $u_d=U_d+f_d$ has stable part $O(d)$ in energy and gap $Cf_d=O(d)$ in $C^1$ by the measure estimate of Appendix M. Its free limit at three sites has normalized gap $1+P(v)\cos(qx-\theta)$ in units of $\Delta_0$, by the strict middle triangle bound. At four sites the limits, after rescaling the carrier, have gaps

$$
 1+t v+(P(v)+t S(v))\cos(qx-\theta),
 \qquad
 (\theta,t)=(0,-x_4),(\pi,-x_4),(\pi/2,x_4),(3\pi/2,x_4).
 \tag{P1}
$$

Here the positive row has phases $0,\pi$ and the negative row $\pi/2,3\pi/2$. Indeed equality in (H5) requires $b'=x_4(-a_1,a_2)$ and $D^2=|b'|^2$ for the least endpoint interpolant. The latter forces parallel amplitudes by $HD=a\cdot b'$, hence one of the two axes. Use unit $|a|$ in both cases. All these free gaps have strict slack in bands around the sites and strict inward slopes near their two zeros by Appendix H. The symmetry group generates the full set in (P1).

Transport the stable field as in Appendix G with a small translation of phase $\beta$ outside the site patches, freezing the transported stable values at the proposed sites. Translate the free field by the same $\beta$ everywhere. Denote the resulting field by $u_{X,\beta}$, where $X$ lists the site and mass changes. In (P1) or the three-site test, write $t_0$ for the limiting value of $t$. To vary $t$, prescribe the endpoint gaps of a free field $h_d^{\rm free}$ to be the actual free gaps of $U_d$ at $v=\pm1$ multiplied respectively by $b_\pm=\pm1/(1\pm t_0)$. This defines a bounded free field modulo common gauges, since the two endpoint harmonic amplitudes determine the two carrier vectors and the endpoint means determine the affine part. Its limit differentiates the displayed gap with respect to $t$. Add to the translated $h_d^{\rm free}$ the transported stable field multiplied by the affine interpolant $b(v)$ of $b_\pm$. Denote the result by $h_{X,\beta}$. Its gap minus $b(v)Cu_{X,\beta}$ vanishes at both endpoints and has uniformly bounded transverse derivative there. As in Appendix M, $u_{X,\beta}+\tau h_{X,\beta}$ is feasible for both signs of small $\tau$, uniformly in the other small parameters.

Normalize target work by the reference budget times $\Delta_0^2$. In the parameters $(X,\beta,\tau)$ this trial work converges in $C^2$ to the corresponding normalized free work minus $R(1+\chi(t_0+\tau)^2)$, where $R=1$ or $R_4$. Indeed every stable factor is the transported $O(d)$ field times a smooth bounded multiplier. The change of variables in Appendix G puts derivatives on smooth coefficients. The free-stable cross term pairs by $-dG$ and stable-stable terms are $O(d^2)$ before normalization. At the origin each exact test gives zero with zero first derivatives in $\beta,\tau$. Thus no rate of convergence of the free amplitudes is required.

**Three identical sites.** Suppose distinct feasible competitors approach the reference along $d\downarrow0$. Write their coordinates as phase changes $z_j$ of zero sum and heights $v_j$, and normalize by the Euclidean length of this joint change. Denote the resulting subsequential unit direction by $(z,v)$. For unmodified critical tests the limiting linear forms are proportional to $\sum v_j\cos(2\pi j/3-\theta)$. Their average over rotations is zero. Feasibility makes each nonnegative, so $v_j=m$ is constant. Use all symmetry images and allow $\tau$ to be a separate linear function of the displacement for each image. The exact average has no first variation by symmetry, including transverse interchange. Its limiting quadratic term along the unit direction is the average of

$$
 \frac{P'(0)^2 m^2}{2}
 +2\tau\left[\left(1+\frac{P'(0)S_c}{2}\right)m
      -\frac{S_c}{3}\sum_j z_j\sin(2\pi j/3-\theta)\right]
 +(S_c^2/2-\chi)\tau^2 .
 \tag{P2}
$$

Here $\tau$ in the quadratic term denotes the variation per unit length. The mixed term independent of $\tau$ between $m$ and phase changes cancels on averaging the three rotations. Minimize each square separately. The phase sums have average zero and cannot all vanish unless $z=0$. Also $(1+P'(0)S_c/2)^2>(S_c^2/2-\chi)P'(0)^2/2$ by (H2). The average is strictly negative, contradicting feasibility by uniform Taylor expansion.

**Four sites.** Work first with proposed sites on the extreme levels. For an inward displacement, the average of the unmodified tests has strictly negative derivative in each inward direction at the limiting layout. Indeed the mean square at a positive vertex, averaged over (P1), is
$1+v^2x_4^2+(P(v)-x_4 S(v))^2/2$.
Its derivative at $r=1/2$ is positive by the bounds below. The other side follows by reflection. Symmetry cancels all tangential and mass derivatives of the exact average at the reference. Thus the sum of the inward distances is $O(|X_{\parallel}|^2)$ for any feasible competitor, where $X_{\parallel}$ consists of phase and mass changes. A pure inward change is already excluded. When taking quadratic upper estimates with trial parameters of order $|X_{\parallel}|$ we may drop the nonpositive inward contribution to the average.

Pass to a unit direction of $X_{\parallel}$ as above. Write the changes of total row masses as $m,-m$, their within-row changes as $\pm w_+,\pm w_-$ in addition to half those totals, and the phase changes as $c_+\pm z_+,c_-\pm z_-$, with $c_++c_-=0$. Use the vertex order of (P1). For a test pointing along the positive pair, define

$$
 \begin{aligned}
 A(t)&=(1+rt)(p+st),\qquad B(t)=(1-rt)(p-st),\\
 u&=p-sx_4,\qquad v_*=p+sx_4,\qquad
 H=(v_*^2-u^2)/2 .
 \end{aligned}
$$

Evaluate $A,B$ and their derivatives at $t=-x_4$. The limiting first variation on the two opposite tests, with the first vertex in each pair at the smaller phase, is

$$
 m[(1-rx_4)^2+u^2-(1+rx_4)^2]\ \pm\ (4A w_+ + B z_-).
$$

The first bracket is negative. Every limiting first variation vanishes by feasibility and zero group mean. Hence $m=0$ and $4A w_+=-B z_-$. Exchanging rows gives the corresponding relation between $w_-$ and $z_+$, with the sign determined by vertex ordering.

Here are the quadratic terms averaged over the two signs pointing along the positive pair. The unvaried test contributes
$[-u^2(c_+^2+z_+^2)+v_*^2(c_-^2+z_-^2)]/2$.
This follows by sign averaging the squared cosine, whose first angular derivative is zero at all four sites. Choose a common angle variation $\beta$ increasing the carrier phase, and opposite $t$ variations for the two signs. Their additional contribution is

$$
 \begin{aligned}
 &H\beta^2+(u^2 c_+-v_*^2 c_-)\beta\\
 &\quad +(r^2+s^2/2-\chi R_4)\tau^2+
       (B'-A'B/A)z_-\tau .
 \end{aligned}\tag{P3}
$$

Indeed the last coefficient differentiates the signed first variation before substituting $4Aw_+=-Bz_-$. The unsigned cross derivative of carrier angle and $t$ vanishes at the axes, since the two unperturbed pairs are antipodal. The other two tests give the exchanged formula with the same minimized squares.

Put $c=c_+=-c_-$. Minimizing the two quadratics and then averaging all tests yields

$$
 \begin{aligned}
 &\left[H-\frac{(u^2+v_*^2)^2}{4H}\right]c^2\\
 &+\left[\frac H2-\frac{(B'-A'B/A)^2}
  {8(r^2+s^2/2-\chi R_4)}\right]\,(z_+^2+z_-^2).
 \end{aligned}\tag{P4}
$$

The first bracket equals $-u^2v_*^2/H$. The second is strictly negative by $.4983<p<.4996$, $.9983<s<.9996$, $.332<x_4<.335$ and $0<\chi<.00014$ in both references. For example $0<H<.36$, $A<.15$, $A'>.8$, $B>.95$, $B'<0$, and the positive quadratic coefficient of $\tau$ is below $.76$. These bounds follow from (H5) and the reference enclosures. The chosen test variations can be taken linear in the actual phase changes with the limiting minimizing coefficients. The exact first variations of the full group average still cancel since the derivatives in the two test parameters vanish at the origin. Thus (P4) contradicts feasibility unless $c=z_+=z_-=0$, which also forces all mass variations to vanish. This contradicts the unit direction and proves the result.

## Appendix Q. An inverse formula at prescribed stress

[Source results, scope and evaluation guide](../../docs/TARGET_BUDGET.md)

**Theorem 13.** Fix a strict target $\sigma_0<\sigma<I(\epsilon)$ below the next free level, with the simple fundamental of Section 3 and the odd-sector screen (A1) of the all-load supplement. Here $I$ is the first stress invisible to both extreme rows, equal to the rigid-strip ceiling. The screen holds throughout the attainable interval of the two references. Let $Y=P=[\epsilon,o-\epsilon]$ or $Y=R=\{\epsilon,o-\epsilon\}$. Denote the corresponding minimum continuous budgets by $K_P=K_\infty^\star$ and $K_R$. There is a two-sided finite expression for each reciprocal budget with a prescribed absolute error. No smallness condition on $d=\sigma-\sigma_0$ beyond the stated hypotheses enters the construction.

**Force normalization.** Use the full energy $Q=B-\sigma G$ and angle $\theta=qx$ with probability measure $d\theta/(2\pi)$. Take two nonnegative measures $a,p$ of equal mass on the overlap, with $a$ supported on $Y$ in the transverse variable. Require

$$
 da=h_y(\theta)\frac{d\theta}{2\pi}\,d\pi(y),\qquad
 \int\|h_y\|_2\,d\pi(y)\le1 . \tag{Q1}
$$

Here $\pi$ may be any finite positive measure. There is no density requirement on $p$. Both measures are invariant under $\theta\mapsto-\theta$ and $(\theta,y)\mapsto(\theta+\pi,o-y)$. Set $s=a-p$ and $s_m(dy)=\int e^{-im\theta}s(d\theta,dy)$. In particular $s_0$ annihilates both affine coordinates. Use the two-sheet force kernels

$$
 R_0(y,z)=\frac{|y-z|^3}{6LD_s},\qquad
 R_m(y,z)=\frac{H_{1m}(y,z;\sigma)+H_{2m}(y,z;\sigma)}{L}
 \quad(m\ge1). \tag{Q2}
$$

Use actual sheet coordinates in (C3). The zero block follows by four differentiations and zero total force and moment on each sheet. Any affine ambiguity drops out. Use the **full** inverse at the target, retaining the negative fundamental. Then

$$
 \boxed{S_Y:=\frac1{K_Y}
  =\max_{a,p}\mathcal D(a,p),\qquad
 \mathcal D=-\sum_{m\in\mathbb Z}
 \iint R_{|m|}(y,z)\,ds_m(y)\,d\overline{s_m}(z).} \tag{Q3}
$$

**Proof.** Average designs over translations and transverse interchange. For a symmetric design the half-period interchange splits the carrier into two sectors. The all-load screen makes the odd sector nonnegative at any possible optimal budget. Fixing the even carrier to that of $u_0$ leaves a strictly convex constrained problem in the stable displacement and relative constant. Longitudinal reflection gives a reflection-even minimizer. Equivalently one may keep the full even sector until the carrier phase has been fixed. In the doubly invariant space the free target form modulo constants has one negative square. Write it as $-z^2+\|w\|^2$ and the action of $s$ on gaps as $bz+\ell(w)$. Then $\mathcal D=b^2-\|\ell\|_*^2$ by inversion. The full inverse gives the same pairing by symmetry. Translation of the forces by half a period can make $b$ positive without changing the score.

If $\mathcal D>0$, on the sheet of the negative cone with $z>0$,

$$
 \sqrt{\mathcal D}\sqrt{-Q[u]}\le bz+\ell(w)
 \le\int Cu\,da\le\max_{y\in Y}\|Cu(\cdot,y)\|_2
$$

for admissible fields. The first inequality follows by squaring after Cauchy-Schwarz, the second by $Cu\ge0$. Test the normalized critical field for the optimal design. Its maximum squared row trace $M$ equals its mean against the optimal probability $\pi_*$, by the supporting-exposure condition. For clarity, varying the optimal probability toward any symmetric pair gives the derivative of the minimized work by testing the old and new minimizers in the opposite problems. Coercivity and uniqueness imply convergence of those minimizers. The derivative is nonpositive by optimality, giving the claimed support condition. Thus $-Q[u_*]=K_Y M$ and $\mathcal D\le 1/K_Y$.

Conversely write $g=Cu_*$. The nonnegative reaction $\omega$ satisfies
$Q(u_*,v)+K_Y\int g Cv\,d\pi_*\,d\theta/(2\pi)=\int Cv\,d\omega$
by the constant-opening argument of Section 5. Its support is in the zero gap. Take $a$ with density $g/\sqrt M$ against the optimal row probability and $p=\omega/(K_Y\sqrt M)$. Condition (Q1) is tight. Testing with the constant opening gives mass balance. Then $C^*s=-Q u_* /(K_Y\sqrt M)$, proving equality. The factor $1/L$ in (Q2) is necessary for total forces. This proves (Q3).

**A finite evaluation without a contact solve.** The following construction is intended as an error certificate. Its enumeration can be expensive. Choose $n\ge2$, $M_n=2(n-1)$, $H=n^2+1$, $D=n^5$ and $\rho=H(4M_n+4)/D$. On the full overlap and on $P$ use $H$ equally spaced transverse nodes including the endpoints. For $R$ repeat the two endpoints in an $H$-entry list. In each list enumerate real polynomials on its entries of the form

$$
 h(\theta)=b_0+2\sum_{m=1}^{M_n} b_m\cos(m\theta).
$$

Coefficients are multiples of $1/D$ with $|b_m|\le1$ for $m>0$ and $0\le b_0\le1+(2M_n+4)/D$. Require, before symmetry averaging,

1. equal sums of constants on the two lists,
2. the sum of $\sqrt{b_0^2+2\sum b_m^2}$ on the design list at most $1+\rho$,
3. every polynomial at each of $J=\lceil 4D M_n(M_n+1)\rceil$ equispaced angles at least $1/D$.

These samples certify positivity everywhere because $|h'|\le M_n(M_n+1)$ and the nearest angle is within $\pi/J$. Average each list under the two symmetries and divide both by $1+\rho$. Merging entries can only decrease the norm sum. Compute (Q3) through $M_n$ and take the largest score and zero, called $s_n$. This uses a finite list of matrix exponentials, arithmetic, square roots and comparisons. A maximum of two real values can also be written $(a+b+|a-b|)/2$.

**Explicit error.** Let $A_m,B_m$ bound $|R_m|,|\partial_y R_m|$ on the overlap. The following recipe suffices. For zero use $o^3/(6LD_s),o^2/(2LD_s)$. For a finite nonzero block take the matrix $A$, $U$, $D_k$, $j$ of (C3) and $T=\exp(b\|A\|)$ in any fixed consistent Euclidean matrix norm, using fixed physical units. Set

$$
 A_m=\frac{2\|j\|}{L}\left[T+T^2\|U\|\,\|(D_k E_k(b)U)^{-1}\|\,\|D_k\|\right],
 \qquad B_m=\|A\| A_m .
$$

The jump has zero displacement, so the same derivative estimate holds across the source. For $m\ge m_0$ choose $m_0$ with $m_0qb\ge1$ and
$c=\min\{(1-\nu)/2,2(1-\nu)\}>0$,
$\sigma t/(D_s m_0^2q^2)\le(1-\nu)/2$.
Use $A_m=C/m^3$, $B_m=Cq/m^2$ with $C=4/(LD_s c q^3)$. In scaled variables the form controls the squared norms of the function and its first two derivatives times $cD_s(mq)^3$ by bounding the mixed bending term by the two pure squares. Unit-interval point and slope trace bounds each cost at most a factor two in the squared norm. Duality and the two sheets give the stated constants.

Write $A_\Sigma,B_\Sigma$ for upper bounds on the sums over both signs including zero. For tails use $\sum_{m\ge j}m^{-p}\le j^{-p}+j^{1-p}/(p-1)$. For $M_n\ge m_0$ one has

$$
 \begin{aligned}
 s_n&\le S_Y\le s_n+E_n,\\
 E_n&=\frac{24}{n^2}\sum_{m=1}^{M_n}m^2 A_m+
 \frac{4C}{M_n^2}+\frac{8o}{n^2}B_\Sigma+16\rho A_\Sigma .
 \end{aligned}\tag{Q4}
$$

To prove this, convolve both maximizing measures in angle with the square of the order-$n$ Fejér kernel normalized to unit mean. Its multipliers $\lambda_m$ are the normalized autocorrelations of $v_j=(1-|j|/n)_+$. They are nonnegative and at most one. The squared norm of the first difference is $2/n$ and $\sum v_j^2=(2n^2+1)/(3n)$. Telescoping the translated differences gives $1-\lambda_m^2\le3m^2/n^2$. Each signed moment has total variation at most two. This proves the first two errors, including both frequency signs. Convolution preserves positivity and contracts (Q1). Assign each measure to nearest respective nodes, preserving its angle dependence. Each displacement is at most $o/n^2$. Reciprocity and the two kernel arguments give the third error.

For each list round the constant coefficients down, then raise selected entries by one unit of $1/D$ to reach the same total $\lfloor D a(\mathrm{overlap})\rfloor/D$. Every constant error is at most $1/D$. Round other coefficients toward zero. Add $(2M_n+3)/D$ to every constant on both lists. The pointwise rounding cost before addition is at most $(2M_n+1)/D$, so the positivity and norm tests hold. Before rescaling each list changes by at most $\rho$ in total variation. Averaging preserves this bound relative to the symmetric pre-rounding measures, using symmetric assignment at grid ties. Rescaling adds at most another $\rho$ per list since their masses are at most $1+\rho$. The signed difference changes by at most $4\rho$ and its old and new variations are at most two. Polarizing gives the last error. This proves (Q4).

The absolute-sum bound gives $E_n=O((1+\log n)/n^2)$. Appendix T uses the stable signs to remove the logarithm from the one-sided score bound for this same list. Once $s_n>0$,

$$
 \boxed{\frac1{s_n+E_n}\le K_Y\le\frac1{s_n},\qquad
 \frac{\text{upper}}{\text{lower}}-1=\frac{E_n}{s_n}.} \tag{Q5}
$$

For every fixed strict target and positive relative tolerance the stopping rule terminates because $S_Y>0$. Intersecting successive intervals preserves validity. For a certified implementation enclose the finite expressions outwards. The list membership tests involve only real algebraic numbers, since all sample angles are rational multiples of a turn. Interval evaluation of the scores can add an arbitrarily small specified enclosure width to (Q4). This is a finite expression at prescribed accuracy, not an elementary finite evaluation of the exact obstacle solution.

**Why finite angular truncation is generally strict.** Suppose every transverse slice of the critical gap is positive on some open angular arc. This holds throughout a sufficiently small onset interval by uniform convergence to the base gap, whose mean is $\Delta_0>0$ at every height. Equality in (Q3) requires $\int g\,dp=0$ by equality in the cone test, after the possible half-turn used above. A nonnegative pressure with finite angular spectrum disintegrates over its transverse marginal into trigonometric polynomials. Indeed all higher conditional coefficients vanish almost everywhere by Fourier uniqueness of the moment measures, simultaneously for the countable set of indices. Such a polynomial vanishing on an open arc is identically zero. This forces $p=0$, hence $a=0$ by mass balance, contradicting positive score. Thus no finite harmonic pressure of this type can give the exact price even in this near-onset case. This excludes one class of shortcuts, without excluding other possible finite formulas.

## Appendix R. What survives at higher stress

**Theorem 14.** Under the hypotheses of Appendix Q let $s_{P,n},s_{R,n}$ be the two finite scores. Use the same error bound $E_n$ for both. Then

$$
 \begin{aligned}
 K_R=K_P
 &\ \Longleftrightarrow\
 s_{P,n}\le s_{R,n}+E_n\quad\text{for every eligible }n,\\
 \max(0,s_{P,n}-s_{R,n}-E_n)
 &\le K_P^{-1}-K_R^{-1}\le s_{P,n}-s_{R,n}+E_n .
 \end{aligned}\tag{R1}
$$

This follows by (Q4) and nesting of the admissible design classes. Every strict loss has a finite witness. A single inconclusive comparison is insufficient to prove equality. The following complementary test can certify equality with a finite strict margin.

**One-field certificate.** Use any admissible doubly symmetric trial $u=u_0+f+a r$ in the carrier normalization of Section 3. Write $g=Cu$, $\psi=\|g(\cdot,y)\|_2^2$ in the angular probability norm. Take $0<K_-\le K_R\le K_+$, for example from (Q5). Set

$$
 \begin{aligned}
 \eta^2&=Q[u]+K_+\psi(\epsilon),\qquad
 \xi=1-\sigma/\sigma_2,\\
 C_1&=\frac{\sqrt{2b}+1/(q\sqrt b)}
 {\sqrt{(1-\nu)D_s L\xi}},\qquad
 C_0=K_-^{-1/2}+o C_1 .
 \end{aligned}
$$

Here $\sigma_2$ is any certified lower bound above the target for the first stable free level after removing the carriers and affine kernel. The symbol $o$ in $C_0$ is overlap width. Put $M_i=\sup_{y\in P}\|\partial_y^i g(\cdot,y)\|_2$ for $i=0,1$ or use upper bounds. Define

$$
 \begin{aligned}
 T&=2\eta(C_0M_1+C_1M_0+\eta C_0 C_1),\\
 F(y)&=\frac{\psi(y)-\psi(\epsilon)}{y-\epsilon}
 \quad(\epsilon<y\le o/2),\qquad F(\epsilon)=\psi'(\epsilon).
 \end{aligned}\tag{R2}
$$

If $\max F+T\le0$, the unrestricted optimum consists of the extreme pair. If $\max F-T>0$, that pair is strictly suboptimal. With a certified strict negative first test, (7) holds at this fixed target, using the all-target count theorem cited below even if there is contact at a row.

**Proof.** Let $u_R$ be the normalized critical field of the extreme pair and $w=u-u_R$. Its carrier vanishes. The variational inequality and the exact quadratic expansion give

$$
 0\le Q[w]+K_R\|Cw(\cdot,\epsilon)\|_2^2
 \le Q[u]+K_R\psi(\epsilon)\le\eta^2 .
$$

On the complement $Q[w]\ge\xi B[w]$. For each sheet subtract the affine part of the zero harmonic using zero mean and first moment in the centered sheet interval. Its transverse derivative vanishes somewhere by integration by parts against the positive parabolic weight vanishing at the ends. Thus its supremum is bounded by $\sqrt b$ times the transverse curvature norm. On the nonzero harmonics apply the one-dimensional trace bound to the transverse slope, using its mean in $y$ and integrating its derivative. The bound is the same curvature term plus $1/(q\sqrt b)$ times the mixed derivative norm by longitudinal Poincaré. Combine the harmonics by orthogonality and the sheets by Cauchy-Schwarz, using $B\ge(1-\nu)D_s\sum\int(w_{yy}^2+2w_{xy}^2)$. The remaining relative affine term is constant by symmetry. Consequently

$$
 \sup_P\|(Cw)_y\|_2\le C_1\eta,\qquad
 \sup_P\|Cw\|_2\le C_0\eta .
$$

The second estimate follows by integration from the row. Differentiating the squared angular norm bounds the exposure derivative error by $T$. Each secant in (R2) is an average of that derivative, so this is a uniform bound even at the permitted endpoint. For the exact field, nonpositive maximum secant is necessary by the first variation in Appendix Q and sufficient by testing all translated critical fields against an arbitrary design. This proves the tests.

In particular the test converges without reconstructing the pressure. Approximate $u_R$ in energy by the dense polynomial fields of Section 8.1, symmetrize and match the carrier by projection, and repair contact by a vanishing constant. As the budget bracket shrinks the residual tends to zero, and $M_i$ stay bounded by the same trace estimates. Strict signs can thus be certified by refinement. For a polynomial trial plus a fixed carrier, bounded derivatives of the explicit functions give interval bounds on the secants using their integral form. A zero margin may require a different argument. Every strict certificate also holds on a neighborhood of its target by continuity of the score expressions and trial work, keeping the same carrier, trial and spectral bounds.

**Relation to the count law.** For the general fixed-target result we use (U1) and (U2) of the all-target discreteness supplement. With only the extreme pair permitted, the reference cost is $K_R$ and the inverse cube with coefficient $\zeta(3)L^2K_R^2/(4\pi^3D_r)$ holds at every fixed strict target. For the full strip the same coefficient with $K_P$ follows whenever (R1) gives equality. More generally, if the optimal transverse masses are purely atomic with sizes $b_i$, the coefficient is $H_I L^2(\sum_i\sqrt{b_i})^4/D_r$. A positive diffuse mass gives order $N^{-2}$. A loss of optimality of the extreme pair alone does not identify the new support or the exponent.

**Limits of an all-load claim.** The positive-clearance counterexample in the edge-clearance supplement satisfies the onset tests and the all-design screen. At $o=20$ mm, $\epsilon=10^{-67}$ mm and $\sigma=1.514995$ MPa it gives a strict attainable loss for the extreme pair. The clearance is a mathematical parameter, not a proposed installation distance. Thus the general onset hypotheses cannot imply extreme-pair optimality on the entire stress interval. For the two reference clearances, Theorem 17 extends F36 through $d=0.020858$ and $0.015760$ MPa, respectively. Table 3 gives the remaining windows and the coverage convention. In the distinct ceiling limit, (FZ2) gives $K_R/K_P\to1$ at fixed clearance. Such a ratio limit allows strict inequality at finite stresses.


## Appendix S. A change of support at a prescribed stress

**Which power applies.** Keep positive clearance and a strict attainable stress fixed. In this appendix the strengths are independently selectable. Write $\mathcal E_N=K_N^\star-K_P$ for unrestricted placement. The full-field results U1–U3 and D1–D2 in the [row](../../docs/ALL_TARGET_DISCRETENESS.md) and [area](../../docs/SHARP_AREA_DISCRETENESS.md) supplements give the unique optimum and the following alternatives.
$$
 d\mu_*=\frac{dx}{L}\left(\sum_i b_i\delta_{y_i}+f(y)\,dy\right),\qquad
 K_P=\sum_i b_i+\int_P f .
$$
There is no singular continuous part. If $f=0$ almost everywhere, then
$$
 \lim_{N\to\infty}N^3\mathcal E_N=C_3
 =\frac{\zeta(3)L^2}{16\pi^3D_r}\left(\sum_i\sqrt{b_i}\right)^4,
 \qquad \alpha_i=\frac{\sqrt{b_i}}{\sum_j\sqrt{b_j}} . \tag{S1}
$$
The $\alpha_i$ are the masses of the weak limit of the transverse counting probabilities. Indeed the mechanical bounds in U2 give the allocation problem with terms $b_i^2/\alpha_i^3$. Apply Hölder to $\sqrt{b_i}=(b_i^2/\alpha_i^3)^{1/4}\alpha_i^{3/4}$ with $\sum_i\alpha_i\le1$. Equality gives (S1), also for countably many rows by finite partial sums and the summability in U1. Two equal rows give $4K_P^2$ for the fourth power, wherever they lie. A stiffness ratio of four gives a limiting count ratio of two. This is not an exact integer rounding prescription.

If $\int_P f>0$, including the mixed case, put $\rho=f/L$ and $J=\int_{\mathcal P}\rho^{2/3}\,dx\,dy$. Then
$$
 \lim_{N\to\infty}N^2\mathcal E_N=C_2
 =\frac{\mathcal Q_2 L}{D_r}\left(\int_P f^{2/3}\,dy\right)^3,\qquad
 p_{\rm count}(x,y)=\frac{\rho(y)^{2/3}}{J}. \tag{S2}
$$
Here $\mathcal Q_2$ is the [planar cubature constant](../../docs/PLANAR_CUBATURE_CONSTANT.md). A row can retain positive stiffness while receiving zero limiting count fraction. The odd equal-strength penalty of Appendix K has a different origin and does not diagnose area mass. These support laws do not require the symmetry screen used below.

For an unrestricted supporting critical mixture let $\psi_*$ be the mean squared opening, $M_*=\max_P\psi_*$ and $\mathcal R$ the continuous residual of [A15–A18](../../docs/AREA_FORMATION.md), defined by $D_rL\psi_*^{(4)}/(2M_*)=\mathcal R\,dy-d\beta$ in the permitted interior, where $\beta$ is the transverse stiffness measure. If $\psi_*(a)=\psi_*(b)=M_*$ at distinct interior points and $\min_{[a,b]}\mathcal R\ge r_0>0$, then $f=\mathcal R$ between them. In fact an intervening open gap with $h=\psi_*-M_*<0$ would have clamped endpoint data and $\int(h'')^2=2M_*\int h\mathcal R/(D_r L)<0$. Conversely positive area mass gives two such points by the continuity of the residual and $f=\mathcal R\,1_{\{\psi_*=M_*\}}$ almost everywhere. In particular
$$
 C_2\ge\frac{\mathcal Q_2 L}{D_r}(b-a)^3r_0^2. \tag{S3}
$$
This test uses the unrestricted field. Failure of (R2) to certify the pair does not establish (S3).

**Theorem 15 (local loss of extreme-pair optimality).** Fix the geometry and assume the hypotheses of Q and the local field continuity and trace bounds used in [A29](../../docs/ALL_LOAD_PLACEMENT.md) and [A39](../../docs/SEPARATED_CROSSOVER.md) on a compact strict stress interval. Normalize both symmetric critical fields to the same free carrier as in R. Subscripts $R,P$ denote the extreme pair and the unrestricted optimum, respectively. Define
$$
 \begin{aligned}
 M_R&=\psi_R(\epsilon),\qquad M_P=\max_P\psi_P,\qquad
 H=\max_P\psi_R-M_R,\\
 \Delta K&=K_R-K_P,\qquad B_{\rm int}=\beta(\operatorname{int}P).
 \end{aligned}
$$
Suppose the pair is optimal at $\sigma_c$ and $\psi_R'(\epsilon)<0$ there. On the strict-loss side sufficiently close to $\sigma_c$, with constants independent of stress locally,
$$
 \Delta K\asymp H^2,\qquad B_{\rm int}\asymp H . \tag{S4}
$$
If all interior ties at $\sigma_c$ have strictly negative second derivative, only finitely many new rows are possible locally and no area component occurs. If there are no interior ties the pair remains optimal. With a single interior tie the new row, whenever loss occurs, is at the midpoint. With exactly one reflected pair of interior ties both new rows occur together. On the strict-loss side under the negative-curvature condition,
$$
 C_3-\frac{\zeta(3)L^2 K_P^2}{4\pi^3D_r}
 \asymp H^{1/2}\asymp(\Delta K)^{1/4}. \tag{S5}
$$
The symbol $\asymp$ means upper and lower bounds by positive multiples in fixed units. The count limit defining $C_3$ is taken first. The theorem does not assume that the stress crosses a transition monotonically.

**Proof and a bound at arbitrary strict targets.** First use only the hypotheses of Q. Put $A=\sqrt{M_R+H}$, $B=\sqrt{M_R}$, $P_0=\sqrt{M_P}$ and $c=K_R^{-1/2}$. With $C_0=c+oC_1$ from (R2) one has
$$
 \boxed{\left(\frac{A-B}{C_0 B+c A}\right)^2
 \le\Delta K\le K_R\left(1-\frac{B^2}{A^2}\right).} \tag{S6}
$$
For the upper bound test the unrestricted purchase on the pair field. It gives $K_P A^2\ge K_R B^2$. For the lower bound let $w=u_P-u_R$ and $b=\sqrt{\psi_P(\epsilon)}$ locally. The pair variational inequality and the support condition for $u_P$ give
$$
 Q[w]+K_R\|Cw(\cdot,\epsilon)\|_2^2+K_R(P_0^2-b^2)
 \le\Delta K P_0^2 .
$$
Indeed $Q[u_P]=-K_P M_P$. The carrier of $w$ vanishes, so $Q[w]\ge0$. By the reverse triangle inequality the two terms multiplied by $K_R$ together dominate $K_R[(B-b)^2+P_0^2-b^2]\ge K_R(B-P_0)^2$ since $b\le P_0$. The trace estimate of R also gives $\sup_P\|Cw\|_2\le C_0\sqrt{\Delta K}\,P_0$. Hence
$$
 A\le(1+C_0\sqrt{\Delta K})P_0,\qquad B\ge(1-c\sqrt{\Delta K})P_0.
$$
Eliminate $P_0$ to obtain (S6). The lower bound does not require charged endpoints in the unrestricted optimum.

For a computable lower estimate use the trial secant $F$ and radius $T$ in (R2). A lower bound on $H$ is the largest of zero and any certified values of $(y-\epsilon)(F(y)-T)$ in the left half. An upper bound on $B$ is $\sqrt{\psi(\epsilon)}+\eta C_0$ using the trial exposure. The fraction in (S6) increases with $A/B=\sqrt{1+H/B^2}$. Thus these two estimates and $c\le K_-^{-1/2}$ give a conservative lower bound on the price difference without solving for $u_P$.

**Local upper estimate.** At $\sigma_c$ the optimal measure is the equal endpoint pair by uniqueness. The normalized fields coincide. Continuity of the unrestricted exposure derivative and the strict inward slope exclude any other maximizer in fixed cut collars. Weak continuity of the measure gives positive mass in each collar, necessarily at its cut. All field norms are locally bounded and $M_R,M_P$ are bounded away from zero. Testing the unrestricted purchase on $u_R$ gives
$$
 0\le Q_{\mu_*}[u_R]=\int_P(\psi_R-M_R)\,d\beta-M_R\Delta K
 \le H B_{\rm int}-M_R\Delta K . \tag{S7}
$$

To control the interior mass in (S7), choose a fixed smooth transverse cutoff $\phi$ supported inside the permitted interval, equal to one outside the two cut collars and between zero and one throughout. Realize $Cv=\phi Cu_R$ by opposite half displacements on the two sheets, extended by zero. The gap of $u_R+t v$ is $(1+t\phi)Cu_R$, so both signs of $t$ with $|t|\le1$ are admissible even at contact. Since the variation vanishes at the cuts, stationarity gives $Q(u_R,v)=0$. Thus the unrestricted cross work equals
$$
 I=\int_{\operatorname{int}P}\psi_R\,d\beta\ge M_R B_{\rm int}
$$
by (S7). The test $u_R-t v$ implies $Q_{\mu_*}[u_R]\ge 2tI-t^2 Q_{\mu_*}[v]$ for $0\le t\le1$. Both $I$ and $Q_{\mu_*}[v]$ have a common finite positive upper bound $D_0$ locally by the bounded fields, fixed cutoff and bounded budgets. Take $t=I/D_0$. Then
$$
 M_R\Delta K+\frac{M_R^2}{D_0}B_{\rm int}^2\le H B_{\rm int}. \tag{S8}
$$
This gives $B_{\rm int}\le D_0 H/M_R^2$ and $\Delta K\le D_0H^2/(4M_R^3)$. Since $A-B=H/(A+B)$, (S6) gives the reverse order for $\Delta K$, and (S7) gives the reverse order for the mass. This proves (S4) without any interior curvature assumption.

Under the additional curvature condition the interior ties are isolated, and finite by compactness outside the collars. Uniform convergence of the exposures and their first two derivatives follows as in A39 from energy continuity and the uniform third-derivative bound of [the contact trace estimate T6](../../docs/CONTACT_TRACE_REGULARITY.md). The bound applies on a slightly larger band still inside the physical overlap. The critical fields and budgets remain bounded on the compact strict interval. Testing by a constant opening bounds the contact masses there, so the source estimates apply to both design classes. Equicontinuity of the second derivatives and uniform convergence then give the asserted convergence by compactness. This step uses continuity only, without assuming that the ties were charged. Strict concavity persists on disjoint small neighborhoods of the ties. The compact remainder has a strict exposure deficit. Thus each such neighborhood carries at most one maximizing level. Symmetry and $B_{\rm int}>0$ give the stated alternatives. Finally the sum of square roots of the new masses lies between $\sqrt{B_{\rm int}}$ and $\sqrt{jB_{\rm int}}$ for $j$ interior ties. The endpoint contribution is $\sqrt{2(K_P-B_{\rm int})}$, differing from $\sqrt{2K_P}$ by $O(B_{\rm int})$. Taking the fourth power in (S1) proves (S5).

For example if $H$ grows linearly with the distance in stress from the transition on one side, the price saving is quadratic in that distance while the change in the inverse-cube coefficient relative to the equal-pair formula at the same budget is of square-root order. Linearity is an additional hypothesis.

**Release of the cut with nonzero curvature.** There is a different local law when the slope vanishes. Keep the local hypotheses of Theorem 15 except for the strict slope. Suppose instead that at $\sigma_c$ only the two cuts maximize exposure and that $\psi_R'(\epsilon)=0$, $\psi_R''(\epsilon)<0$. Put $s=\psi_R'(\epsilon)$ at a nearby stress. For $s\le0$ the pair remains optimal. For $s>0$ the optimum consists of two equally weighted rows at $\epsilon+h$ and $o-\epsilon-h$, and
$$
 H\asymp s^2,\qquad \Delta K\asymp s^2,\qquad h\asymp s . \tag{S9}
$$
The coefficient is exactly the equal-pair expression with $K_P$ in (S1).

Indeed both exposures converge in $C^2$ on the permitted interval by the same interior trace argument applied also to the restricted pair. All maxima lie in two disjoint collars where $-C\le\psi''\le-c_2<0$ for both exposures. Strict concavity gives at most one maximum in each collar. For $s\le0$ the restricted maximum is at the cut and (R2) for the exact field gives equality. For $s>0$ integrating the two curvature bounds gives $s^2/(2C)\le H\le s^2/(2c_2)$ for small $s$. The restricted pair fails, so the unrestricted support consists of a reflected interior pair. The upper estimate in (S6) gives $\Delta K=O(s^2)$.

To see why the price cannot be smaller in order, retain the last term of the variational bound used in (S6). It gives
$$
 c_2h^2/2\le M_P-\psi_P(\epsilon)\le \Delta K M_P/K_R .
$$
Also $\|\psi_P'-\psi_R'\|_\infty\le C'\sqrt{\Delta K}$ by the two trace bounds of R applied to $w$ and the uniform field bounds. Since $\psi_P'(\epsilon+h)=0$, one has $s\le Ch+C'\sqrt{\Delta K}$. Thus $\Delta K$ is bounded below by a positive multiple of $s^2$. Finally the unrestricted design tested on $u_R$ gives $M_R\Delta K\le K_P[\psi_R(\epsilon+h)-M_R]\le K_P s h$. This supplies the lower bound on $h$ and proves (S9).

**Necessary degeneracy for a direct change of power.** If positive area occurs along stresses tending to a strict stress where the pair is optimal, then at that stress some maximizing level must satisfy $\psi_R'=\psi_R''=0$, including one-sided derivatives at the cuts. Indeed take an interior point of a positive plateau at each stress by A18. Compactness and $C^2$ convergence pass the value and the two zero derivatives to a limit point. At the pair optimum the limiting field is the pair field. This argument allows simultaneous interior ties and loss of cut slope. A flat tie alone is not sufficient. Neither a row transition nor a positive plateau is inferred for the two benchmark windows.

## Appendix T. One-sided error and conic evaluation of the inverse price

**Theorem 16.** Use the hypotheses, Fourier normalization, lists and constants of Appendix Q. Here $n$ is the approximation index, $M=2(n-1)$ and $A_1$ is the bound on the first kernel, distinct from the odd-sector test (A1). The very same list maximum $s_n$ satisfies
$$
 \begin{aligned}
 0\le S_Y-s_n&\le E_n^{\rm sign}
 =8A_1(1-\lambda_1^2)+\frac{8o}{n^2}B_\Sigma+16\rho A_\Sigma,\\
 \lambda_1&=1-\frac{3}{2n^2+1}.
 \end{aligned}\tag{T1}
$$
In particular the error is $O(n^{-2})$ for a fixed strict target. This is an upper bound on the loss of optimal score. It gives neither an error equivalent nor a uniform relative tolerance near the ceiling.

**Proof.** Write $d_m$ for the contribution of index $m$ to (Q3), including its minus sign. For $|m|\ge2$ the free block is positive by the next-level assumption. Its inverse is positive in quadratic form, so $d_m\le0$ even for complex force moments. The zero block is unchanged by normalized squared Fejér convolution. With $\lambda_m=0$ beyond the angular cutoff, the loss in the absolutely convergent sum is at most
$$
 \sum_m(1-\lambda_m^2)d_m
 \le(1-\lambda_1^2)(d_1+d_{-1})\le8A_1(1-\lambda_1^2).
$$
The last step uses total variation at most two per signed moment. For $w_j=(n-|j|)_+$, $\sum_j(w_j-w_{j-1})^2=2n$ and $\sum_jw_j^2=n(2n^2+1)/3$. Their lag-one autocorrelation divided by the squared norm gives $\lambda_1$. Apply the transverse assignment and rounding bounds in Q after smoothing. Since $\rho\le10/n^2$ and $1-\lambda_1^2\le3/n^2$, (T1) follows. The improvement over (Q4) comes from the sign of stable work. Arbitrary truncation of a pressure need not preserve positivity.

**Continuous coefficients.** Keep the same transverse nodes and cosine polynomials of Q with real coefficients. Impose both symmetries, equal total means and the design norm sum in (Q1). At every node of both lists impose
$$
 b_0\ge0,\quad |b_m|\le b_0,\quad h(2\pi j/J)\ge\delta b_0,\quad
 \delta=n^{-2},\quad J=4n^2 M(M+1),\quad 0\le j<J .
$$
Since $|h'|\le M(M+1)b_0$, the drop to any nearest angle is at most $\pi b_0/(4n^2)$. All densities are nonnegative. The maximum score $\widehat s_n$ over these compact constraints satisfies
$$
 0\le S_Y-\widehat s_n\le
 8A_1[1-(1-\delta)^2\lambda_1^2]+\frac{8o}{n^2}B_\Sigma . \tag{T2}
$$
Indeed, after smoothing a maximizing pair, mix each density with its own angular mean in proportion $\delta$. This preserves the zero mode and multiplies nonzero harmonics by $1-\delta$. Symmetric nearest-node assignment preserves the margin and contracts the norm sum. The loss estimate of T1 now applies without coefficient rounding.

**Fewer angular constraints.** A second finite cone achieves the same order with only $O(n^3)$ scalar sign constraints. Use $J_0=2M+2$ equally spaced angles $\theta_j=2\pi j/J_0$. At each transverse entry choose nonnegative values $u_j$ and use the actual density
$$
 h(\theta)=\frac1{J_0}\sum_{j=0}^{J_0-1}u_j\,W_n(\theta-\theta_j),
$$
where $W_n$ is the unit-mean squared Fejér kernel of Q. Impose the same two symmetries on the arrays, equal total means and $\sum_{\rm design\ entries}(\sum_j u_j^2/J_0)^{1/2}\le1$. The kernel translates divided by $J_0$ sum to one by discrete orthogonality. Jensen's inequality followed by integration gives (Q1). The means and positivity are preserved and the arrays are bounded. The maximum score $\widetilde s_n$ satisfies
$$
 0\le S_Y-\widetilde s_n\le
 8A_1(1-\lambda_1^4)+\frac{8o}{n^2}B_\Sigma . \tag{T3}
$$
For the recovery test, first convolve the exact measures with $W_n$, move them to transverse nodes and sample those polynomials at the $J_0$ angles. Their means and squared norms are integrated exactly since $J_0>2M$. Reconstruction convolves the polynomials once more with $W_n$ by the same exactness applied to the product with a translate. The second convolution commutes with transverse assignment. Thus relative to the original force measures the multiplier before assignment is $\lambda_m^2$, so the score multiplier is $\lambda_m^4$. This proves (T3). The sample values are auxiliary variables, not physical point springs. The third construction reduces model size at the expense of a larger angular error bound.

**Optimization and stopping.** In either continuous construction, restrict the real coefficient vector $x$ to the balanced symmetry space. By (Q3) its score has the form $b(x)^2-\|Fx\|^2$ with $b$ the linear negative-carrier component and $F^TF$ the positive semidefinite Gram matrix of the stable response. The affine kernel has been annihilated. A half-turn reverses $b$, preserves score and acts by a permutation of the even-sized angular grid. Thus the square root of each finite maximum equals
$$
 \max t,\qquad t\ge0,\qquad \|(Fx,t)\|_2\le b(x), \tag{T4}
$$
subject to the corresponding constraints. The zero case is feasible. Auxiliary radii represent the norm sum. Both models have $O(n^3)$ scalar variables before symmetry reduction. The sampled version in T2 has $O(n^6)$ scalar inequalities. The array version in T3 has $O(n^3)$, in addition to the norm cones. These counts exclude dense matrix storage and do not estimate execution time.

If $0<l\le s\le u$ is a certified enclosure of the chosen finite maximum score and $E$ is its corresponding error, then
$$
 \frac1{u+E}\le K_Y\le\frac1l,\qquad
 \frac{K_{\rm upper}}{K_{\rm lower}}-1=\frac{u-l+E}{l}. \tag{T5}
$$
A feasible force pair alone supplies only a lower score. Independently, every admissible displacement with $Q[v]<0$ bounds $S_Y$ above by $\max_{y\in Y}\|Cv(\cdot,y)\|_2^2/(-Q[v])$ by testing the optimal uniform-in-$x$ design. One may intersect both upper bounds. For $0<L_Y\le S_Y\le U_Y$, the relative price of restriction is bounded by
$$
 \max(0,L_P/U_R-1)\le\frac{K_R-K_P}{K_P}
 =\frac{S_P}{S_R}-1\le U_P/L_R-1 . \tag{T6}
$$
Overlapping intervals alone cannot prove equality. Under (R2) the maximum secant at most $-T$ certifies the pair, a value above $T$ certifies loss, and the intervening range is inconclusive. A zero exact margin can prevent finite termination. Neither finite cone was solved here to extend the certified stress intervals.

## Appendix U. An interval proof of continuous two-row optimality

**Endpoint costs and interpolation in stress.** Let $K_R(d)$ be the cost of the uniform equal pair and let $Q=B-\sigma G$ in full-period units. Write $g=Cu$ and use the angular probability norm throughout. In the symmetric sector the pair energy is $Q[u]+K\|g(\epsilon)\|^2$. The budget is convex in $d$ since it is a supremum of affine lower constraints on $K$ on the fixed cone. Zero row traces impose separate feasibility constraints. Feasibility of two endpoints implies feasibility along their chord by linearity of the full energy.

The odd-sector inequality (A1) of the all-load supplement holds throughout the ranges in Table 3. Its interval test uses an upper bound on the ceiling increment and gives positive margins exceeding 454 and 447, respectively, in the normalization of that supplement. The free form has a single negative direction after restricting to half-period interchange symmetry and even angular parity. Translation aligns the even-sector carrier, and angular reflection averaging leaves it unchanged and discards nonnegative complementary work. Half-period averaging preserves contact. The discarded interchange-odd work is nonnegative for $K\ge 2Ld/\mathfrak b$ by A1. This lower bound already follows by testing the symmetric free trial.

A positive signed score $S$ in (Q3) supplies a feasible endpoint upper cost $1/S$ even before strict attainability has been established. For balanced signed work $s=a-p$, the free inverse of its gap functional has energy $-S$ on the affine quotient. In coordinates with energy $-x_0^2+\|x'\|^2$, two negative-energy vectors have absolute polarized product at least the product of their negative-energy square roots by Cauchy–Schwarz. A half turn of the force changes the carrier sign and preserves its constraints. Choose the sign making the work positive on the test field. Thus for any symmetric admissible $u$ of negative free energy,
$$
 \sqrt{S(-Q[u])}\le \langle a-p,Cu\rangle\le \|g(\epsilon)\|. \tag{U.1}
$$
The last step uses nonnegative pressure, nonpenetration and (Q1) on the pair. This proves the upper bound on the symmetric sector and hence on the full cone by the preceding screen. The finite score is strictly positive and continuous in stress locally, so each endpoint lies strictly below the ceiling. No assumed value of the ceiling enters the comparison.

For an admissible symmetric polynomial trial $u$ put $h=\|g(\epsilon)\|>0$ and $k(d)=-Q[u]/h^2$. Use one fixed trial throughout a closed cell $[a,b]$, chosen from either endpoint. Let $U_a,U_b$ be the two force upper costs. Set
$$
 k_0=\min(k(a),k(b)),\qquad E=\max(U_a-k(a),U_b-k(b)). \tag{U.2}
$$
Then $0<k_0\le K_R$ and $0\le K_R-k(d)\le E$ throughout the cell whenever the checked lower bound is positive. This follows by convexity, with no assumption on monotonicity of the placement sign.

**Trace error between the permitted cuts.** Here $t$ is a dimensionless coordinate and $E$ is a budget error.

Scale the exact symmetric critical pair field $u_R$ to the same free carrier as the trial. The trial has nonzero carrier since $k_0>0$. Let $J$ be the angular half turn, $W=o-2\epsilon$, $t=(y-\epsilon)/W$ and $S_t=(1-t)I+tJ$. Define $v(t)=g(y)/h$, $w=(u_R-u)/h$, $z=Cw(\epsilon)$ and $s^2=Q[w]$. Stationarity in the cone at the critical field gives
$$
 s^2+k_0\|z\|^2\le E. \tag{U.3}
$$
Indeed, expanding the trial pair energy about the exact zero gives a nonnegative cross term along the segment to the trial. The carrier of $w$ vanishes, hence $Q[w]\ge\xi B[w]$ with $\xi=0.72$ by the stable level bounds checked in the verifier. Indeed the first stable level is bounded below by $4(1-\nu^2)D_s q^2/t_{\rm sheet}$, where $t_{\rm sheet}=1.5$ mm, since the complementary fundamental bound in Appendix A is larger. The affine component is retained.

Since $Cw(o-\epsilon)=Jz$, the normalized exact trace is $v(t)+S_t z+r(t)$ with
$$
 \|r(t)\|\le c s t(1-t),\qquad
 c^2=\frac{2W^3}{3D_sL(1-\nu^2)\xi}. \tag{U.4}
$$
Indeed the zero-endpoint inverse of the second derivative on the unit interval has squared kernel norm $t^2(1-t)^2/3$. Scaling back supplies $W^3$. Completing the square in the plate form controls the sheet transverse curvatures by $B/[D_s(1-\nu^2)]$. The two-sheet difference costs a factor two and angular probability a factor $1/L$. Unlike a bound on the entire trace, (U.4) vanishes at both cuts. This makes it possible to divide the exposure difference by distance without amplifying a constant error.

On $0<t\le1/2$ define
$$
 F=\frac{\|v(t)\|^2-1}{t},\qquad
 V=\|v(t)\|^2,\qquad
 A=\left\|\frac{S_t v(t)-v(0)}{t}\right\|^2 . \tag{U.5}
$$
Since $S_0=I$ and $\|v(0)\|=1$, the quotients extend polynomially to zero. The exact exposure difference from the left row, divided by $h^2t$, is at most
$$
 F+2\sqrt{E\left(A/k_0+c^2(1-t)^2V\right)}
   +E\left(c/\sqrt{k_0}+c^2 t(1-t)^2\right). \tag{U.6}
$$
To see this, expand the squares. Self-adjointness of $S_t$ gives the $A$ term and contraction lets us discard $\|S_t z\|^2-\|z\|^2$. Combine the two linear errors by weighted Cauchy–Schwarz. For the mixed error use $2s\|z\|\le E/\sqrt{k_0}$, and for the last square use $s^2\le E$. This proves (U.6). Strict negativity also controls the one-sided derivative. Reflection covers the other half. Translating the exact critical field and averaging its work against any competing purchase now proves the pair lower bound on its budget. Equality forces support on the maximizing levels.

**Enclosing the sign.**

The supplement specifies 58 endpoint trials by exact decimal coefficients and integer stress increments in units of $10^{-6}$ MPa. A Ritz calculation supplied the candidates. The verifier recomputes the inequalities with Arb ball arithmetic, independently of the optimizer residuals.

On sheet one each row of coefficients uses $1,x$ and the twice integrated Chebyshev polynomials $T_0,\ldots,T_{30}$ with both integration constants zero at $x=0$, where $x=2y_{\rm local}/150-1$. Use the orthonormal angular basis $1,\sqrt2\cos(m\theta)$. Sheet two follows by negative reflection and half turn. The constant lift adds half to each opening contribution. Energy uses exact polynomial integration with ball coefficients. The free stress input has lower endpoint $1.493833022071262207528240241235$ MPa and width $10^{-30}$ MPa.

The gap is polynomial in $y/o$ and $(1+\cos\theta)/2$. Tensor Bernstein coefficients, with recursive bisection by de Casteljau, must all be strictly positive on each accepted rectangle. The lift costs no free energy. No contact grid error or solver tolerance is used.

The design force has angular density $g(\theta,\epsilon)/(2h)$ at the left cut and its half-turn translate at the right cut. The two norms sum to one before smoothing. Each pressure triple gives a transverse index in units $o/160$, phase in units $\pi/768$ and positive weight. Use equal reflected angular copies, rescale total mass to the design mean and average by half-period interchange. Apply the unit-mean squared Fejér kernel twice to both measures. This preserves positivity, balance and the (Q1) bound. Its multiplier is the normalized autocorrelation of the triangular sequence. The score therefore uses its fourth power and vanishes beyond mode $2(n-1)$ for these trials. The zero-mode kernel includes both sheets. For positive modes reflection and the two signs give the factor $4/L$ multiplying a single free-sheet kernel. Endpoint sources use the interior limit.

The verifier removes the zero constant of each numerator algebraically before division by $t$. For a polynomial $p(x)=\sum_{j=0}^n a_jx^j$ rescaled to a unit interval, the Bernstein coefficient at index $i$ is $\sum_{j=0}^i a_j\binom{i}{j}/\binom{n}{j}$. Their maximum bounds $p$ from above by the partition of unity. The verifier bounds $F,A,V$ separately by Bernstein coefficients on 16 closed subintervals. The logged upper value is for the chosen endpoint trial. Every cell must pass the strict comparison with $-0.005$ before rounding. The bound uses both endpoint prices even when only one of the two trial fields passes. Equation (U.6) is called P1 in the separate verification note.

To reproduce Table 4 at an endpoint $d$, use the field stored at that endpoint and round $k(d)$ down and $1/S$ up to whole N/mm. The 26 cells of the first geometry and 30 of the second required 1772 and 1382 accepted contact rectangles, respectively. The upper estimate in (U.6) on the final cell was approximately $-0.15936$ for the first geometry and $-0.01234$ for the second. Both runs, at 320 and 448 bits, gave identical printed bounds. The test applies to a closed interval even if the exact location of the worst secant varies with stress. Failure of this sufficient test beyond the reported range does not establish loss of optimality.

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
