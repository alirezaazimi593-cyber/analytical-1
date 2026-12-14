# The stiffness cost of replacing continuous connections by point springs in plate buckling with unilateral contact

## Abstract

How much additional normal stiffness is needed to replace a continuous connection by discrete springs without lowering the buckling stress? We study two overlapping periodic plates in frictionless unilateral contact under prescribed compression. For an isolated free fundamental, two equal uniform rows at fixed positive clearance remain optimal near onset through changes of the governing wave. We derive two thresholds for this change under linear shear transfer. With at most $N$ independently weighted normal springs the minimum excess is asymptotic to $\zeta(3)L^2(K_\infty^\star)^2/(4\pi^3D_rN^3)$, where $L$ is the period, $D_r$ the relative bending rigidity and $K_\infty^\star$ the continuous minimum. Under the strict inequalities of Theorem 1 the normal-spring estimate is uniform down to onset. Requiring an odd count of identical springs instead gives a relative excess of order $N^{-2}$ in the joint limit. We then add linear resistance to slip averaged over a fixed area. At zero transfer offset the in-plane motion separates exactly. At positive offset the leading coefficient depends on the normal share of connector work. For any finite set of permitted rows we derive the coefficient and the optimal allocation at every fixed stress above free buckling and below the attainable ceiling. The result allows several critical fields and contact at the rows. For a strip we also derive the inverse-square coefficient from the area density of stiffness and the normal work of the competing critical fields. A dual work identity determines the unique transverse stiffness measure from admissible fields. Two tests on its moments characterize finite row support and the presence of an area component, respectively. We also derive the marginal saving from moving stiffness off the two rows and a test of their global optimality using their critical fields. A slip-cancelling membrane field bounds the benefit of shear for arbitrary patterns and loads. We characterize the limiting normal budget as shear stiffness increases and show why three sites suffice to raise the free buckling stress by shear alone. For combined restraint a force balance on the unstable and neutral modes gives the exact cost at prescribed stress, with separate bounds on pressure and spectral approximation errors. A finite-count location test and uniform stress bounds recover the set of optimal layouts without prescribing rows. For the two reference geometries, one bolt on each outer cut costs at least 3.97 times as much near onset as a specified midpoint pair, even with shear transfer. Four or six bolts recover the continuous slope at onset. At any strictly attainable stress above onset, every finite array costs more than the continuous optimum.

**Keywords** — plate buckling, unilateral contact, elastic restraints, stiffness optimization, discrete supports, interfacial slip

## 1. Introduction

An array of springs can reproduce the work of a continuous connection on a prescribed opening and still fail to stabilize the plates at the same load. Between adjacent springs the plates can bend, redistribute the spring forces and lower the energy. The design question is how much of this loss remains when the locations and the stiffness of every spring can be chosen freely. We prescribe the buckling stress and measure the loss in units of additional normal stiffness per period.

**Discrete restraint and contact.** Models of built-up cold-formed members resolve the locations of individual fasteners [1] and allow their stiffness to enter a generalized beam formulation [2]. Experiments show that the restraint depends on the deformation mode [3]. We distinguish the axial load path from the incremental restraint of a buckling mode. Under specified compression, each connector resists normal opening and may also transmit shear from relative motion of the plate faces. Contact prevents interpenetration everywhere in the overlap. Complementarity formulations address unilateral plate buckling [4]. For a clamped plate against an obstacle, stabilized discretizations and preconditioners address contact and the associated linear systems [5,6]. Here both sheets deform. A relative translation or tilt costs no bending energy but changes feasibility and spring work. This distinction is essential when the row populations differ.

**Choosing the support.** Hu, Khezri and Rasmussen optimized internal point supports for plate buckling [7]. Tenenbaum and Eisenberger obtained analytical buckling solutions with internal point supports [8]. Wang and Friswell studied the stiffness needed to raise a plate frequency with support mass included [9]. For a compressed column the optimal elastic foundation can change with the stiffness available [10]. Related problems optimize a reinforcing network on a membrane [11], a one-dimensional set for a principal eigenvalue [12], or a glued set for a biharmonic plate [13]. These formulations motivate separating the choice of support from the amount of stiffness assigned to it. Our comparison allows any positive stiffness measure on a permitted strip in one problem, and at most $N$ positive atoms on the same strip in the other. Both designs must stabilize the entire cone of admissible displacements.

**Sampling and relaxation.** The periodic trapezoidal rule can integrate a fixed analytic trace with exponentially small error [14]. Optimal sampling on classes of analytic functions [15], quadrature of periodic Fourier integrals [16] and lower bounds in Hilbert spaces [17,18] concern the error of linear information. In the plate problem the forces being sampled change with the design. We first use stability to bound their change in a norm determined by the elastic compliance. Only after this step can a moment inequality for arbitrary complex weights be applied. The algebraic cost survives even when the quadrature error on the unperturbed field is exponentially small.

**Contribution.** We determine the leading difference between two optimized stiffnesses. Translation of the critical opening selects the extreme permitted levels. The short-wave response there determines the exponent, and the sharp moment inequality fixes the coefficient. The lower bound allows irregular sites throughout the strip. The upper bound controls every admissible perturbation of the two sheets. Together they specify both the cost and the limiting allocation of sites. We distinguish prescribing a count from imposing a count ceiling and test the asymptote on finite grids. We also identify when a normal spring alone gives the exact stability test and how to bound the change in the leading cost when slip and bending are coupled.

Sections 2 and 3 identify the design variables and the free-mode conditions. Section 4 states the count law. Sections 5 to 7 prove it at a fixed target. Section 8 examines limits, finite grids and two certified load ranges. Section 8.7 gives an error test for omitting shear. Section 8.8 allows multiple critical fields and any finite set of permitted rows at a strict target. Section 8.9 gives the area coefficient and the limiting density of sites with the same slip law. Section 8.10 derives a direct onset test and a field formulation for identifying support at general stress. The accompanying Supplement contains the uniform estimates, finite-count analysis, prescribed-load formulas and interval certificates. All lettered appendices refer to that Supplement.

## 2. Plate model and inverse stability problem

We consider two identical Kirchhoff plates with a common longitudinal period. Compression is prescribed independently of the connection design. We first define the problem for normal springs. Section 2.3 introduces elastic shear transfer in both the continuous and discrete designs. The initial stress is the same in both designs. Redistribution of the applied load between components is outside this comparison.

### 2.1 Plate pair and contact constraint

Let $x$ have period $L$ and let $\Omega_i=\mathbb T_L\times I_i$. The transverse intervals of the sheets are $I_1=[o-b,o]$ and $I_2=[0,b]$, where $0<o<b$. Their overlap is $0\le y\le o$. Each sheet has thickness $t$, modulus $E$, Poisson ratio $0<\nu<1/2$, and rigidity $D_s=Et^3/[12(1-\nu^2)]$. Put $D_r=D_s/2$. The stress $\sigma$ is uniform longitudinal compression.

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

Removing the count restriction defines $K_\infty^\star$.

Let $d=\sigma_\star-\sigma_0$, where $\sigma_0$ is the first positive buckling stress of one free sheet. For a strict attainable target with $d>0$, write

$$
 \mathcal E_N=K_N^\star-K_\infty^\star,\qquad
 e_N=\frac{\mathcal E_N}{K_\infty^\star}.
$$

Here $\mathcal E_N$ has units of stiffness and $e_N$ is a fraction of the continuous cost. Throughout the main problem $N$ counts both rows together, with no requirement to use every available site. A separate problem in Section 8.3 requires exactly $N$ identical positive springs. Neither formulation charges for strength, installation or support hardware.

For finite infima these minima exist. A bounded sequence of positive measures on the compact permitted set has a weakly convergent subsequence. Each stability inequality passes to the limit because $g^2$ is continuous. In the count-constrained problem, pad the atom list by zero weights and take a convergent subsequence of locations and weights. Coincident atoms can be merged. This argument places no lower bound on the separation between sites.

![Transverse geometry and permitted attachment levels](figures/geometry.svg)

**Figure 1.** The sheet traces in panel A are separated horizontally for clarity. The initial physical gap is zero. Panel B shows the overlap in plan. The lines mark the outermost admissible levels, the circles one possible periodic grid. The phase shift is illustrative. Panels A and B are schematic. Panel C shows the normalized free gap at phases separated by half a period. The shaded interval is the permitted strip. Both limiting rows remain open at every phase.

### 2.3 When shear transfer enters the stability problem

Each plate can carry its prescribed compressive stress without receiving axial load from the other plate. We ask whether a buckling perturbation can nevertheless mobilize shear. Let $v_i$ be periodic in-plane displacements in $H^1(\Omega_i;\mathbb R^2)$ and let $e$ be the distance from each midsurface to the transfer plane. Set $E_i=\operatorname{sym}\nabla v_i$. For a prescribed positive semidefinite matrix $R$ of tangential stiffnesses per unit normal stiffness, use the doubled target energy

$$
 \begin{aligned}
 M[v]&=\frac{Et}{1+\nu}\sum_i\int_{\Omega_i}
 \left(|E_i|^2+\frac{\nu}{1-\nu}(\operatorname{tr} E_i)^2\right),\\
 s&=v_1-v_2-e\nabla(w_1+w_2),\\
 \mathcal Q_{\mu,R}[u,v]&=Q[u]+S_\mu[u]+M[v]
       +\int_{\mathcal P}|\mathcal A s|_R^2\,d\mu .
 \end{aligned}\tag{2a}
$$

Here $|z|_R^2=z^TRz$. The operator $\mathcal A$ takes the mean over a translated rectangle $[-h,h]\times[-c,c]$, with $0<h<L/2$, $0<c<\epsilon$ and periodic wrapping. The square is taken after averaging. Point evaluation of the in-plane field or the plate slope is unbounded in the energy space. The rectangular average is bounded even for an atomic design. Its dimensions stay fixed and observations may overlap. Contact is frictionless between sites. Shear passes through the connectors. Only normal stiffness is priced, with $R$ fixed for both continuous and discrete designs.

**Proposition 1 (exact separation).** If $e=0$, minimizing (2a) over $v$ gives $Q[u]+S_\mu[u]$ for every $u$ and every design. Indeed the added work is nonnegative and $v_1=v_2=0$ attains zero. Hence all feasible designs, critical stresses and optimal costs coincide with those of (2), including at finite count. The same argument works for any bounded slip observation independent of $u$ that vanishes at zero in-plane displacement. It requires homogeneous incremental conditions, a design-independent initial stress, contact independent of $v$ and no other coupling between the fields.

For $e>0$ the minimum added work is still nonnegative, but setting $v=0$ generally leaves slip. The exact reduction is

$$
 \inf_v\mathcal Q_{\mu,R}[u,v]=Q[u]+S_\mu[u]+
 \left\langle b_\mu,(I+T_\mu T_\mu^*)^{-1}b_\mu\right\rangle .
 \tag{2b}
$$

Let $\Pi_\mu$ be the orthogonal projection in $L^2(\mu;\mathbb R^2)$ onto the complement of constant vectors in the range of $R^{1/2}$. Set $b_\mu=e\Pi_\mu R^{1/2}\mathcal A\nabla(w_1+w_2)$ and $T_\mu v=\Pi_\mu R^{1/2}\mathcal A(v_1-v_2)$ on the mean-free membrane space with squared norm $M$. Relative translations give exactly this projection. Korn's inequality makes $T_\mu$ bounded. Minimizing $\|v\|_M^2+\|T_\mu v-b_\mu\|^2$ by its normal equation proves (2b). For zero mass take the correction as zero. It vanishes precisely when $b_\mu=0$. In particular, a spatially constant observed sum of slopes can be cancelled by relative translation.

Sections 3 to 8.6 treat (2), including its exact separated realization. Sections 8.7 to 8.17 include the same linear shear law (2a) in both optimizations.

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

Choose the positive sign. Set $F(y)=\phi(y+a-o)-\phi(y-a)$, $\Delta_0=-F(0)$, $\Delta_\epsilon=-F(\epsilon)$, $\Sigma_0=\phi(a)+\phi(a-o)$ and $\Sigma_\epsilon=\phi(a-\epsilon)+\phi(a-o+\epsilon)$. Strict convexity of $\phi$ gives $F'(y)>0$ and $F(o-y)=-F(y)$. Write $\rho=1-2\epsilon/o$. The normal model uses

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

**Selection of the critical amplitudes.** Put $\phi_1(y)=\phi(y+a-o)$ and $\phi_2(y)=\phi(y-a)$. On the free critical space write the gap as an affine function $h(y)$ plus the real part of $(a_1\phi_1-a_2\phi_2)e^{iqx}$. Nonpenetration requires $h(y)\ge|a_1\phi_1-a_2\phi_2|$. Put $a_S=(a_1+a_2)/\sqrt2$, $a_A=(a_1-a_2)/\sqrt2$. Affine interpolation between the endpoint openings gives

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

## 4. Optimal rows and the sharp stiffness penalty

**Theorem 1 (sharp cost of discrete restraint).** Assume the geometry and free spectrum of Sections 2 and 3 and the strict inequalities (5). For every sufficiently small fixed $d>0$, the unique optimal continuous measure is uniform on the two lines $y_1=\epsilon$ and $y_2=o-\epsilon$, with line density $\Lambda_\star$ on each. As $N\to\infty$,

$$
 \boxed{\begin{aligned}
 K_\infty^\star&=2L\Lambda_\star,\\
 \mathcal E_N&=\frac{A_{\rm th}}{N^3}+o(N^{-3}),\\
 A_{\rm th}&=\frac{\zeta(3)L^2(K_\infty^\star)^2}{4\pi^3D_r}.
 \end{aligned}} \tag{7}
$$

Assign every site to the nearer of the two lines, breaking ties arbitrarily. Every sequence attaining this coefficient assigns $N/2+o(N)$ sites to each line. Uniform grids on the two lines with counts differing by at most one attain it with the row stiffnesses in (14). Each grid origin is arbitrary.

**Uniformity near onset.** There exist $d_1>0$, $N_0$ and $C<\infty$ depending on the fixed geometry and material such that

$$
 \left|\frac{N^3\mathcal E_N}{A_{\rm th}}-1\right|\le\frac{C}{N}
 \qquad (0<d\le d_1,\ N\ge N_0). \tag{7a}
$$

Here $A_{\rm th}$ uses the continuous minimum at the same $d$. The fixed-target proof follows in Sections 5 to 7. Appendix J proves (7a) by scaling the two relative affine coordinates with the row stiffness. No uniformity in vanishing clearance or in distance to the rigid limit is assumed.

**Allocation.** If the assigned fractions tend to $\alpha$ and $1-\alpha$ with $0<\alpha<1$, the least leading excess relative to the balanced split is

$$
 \frac{\alpha^{-3}+(1-\alpha)^{-3}}{16}.
$$

For example, a one-third to two-thirds split multiplies the leading excess by $243/128$. Changing the offset between the rows cannot remove this factor. Equations (12) and (14) give the lower and upper bounds separately.

**Mechanical scale.** Since $D_r$ has units of force times length, the combination $\Pi=L^2K_\infty^\star/D_r$ is dimensionless. Thus $e_N\sim\zeta(3)\Pi/(4\pi^3N^3)$. Doubling the count divides the leading excess by eight. For a small prescribed relative excess $\varepsilon$, the least count $N_{\min}(\varepsilon)$ with $e_N\le\varepsilon$ consequently satisfies

$$
 N_{\min}(\varepsilon)\sim
 \left(\frac{\zeta(3)\Pi}{4\pi^3\varepsilon}\right)^{1/3}
 \qquad(\varepsilon\downarrow0,\ d\ \text{fixed}). \tag{7b}
$$

Indeed $e_N$ is nonincreasing by (2) and positive at every finite count by uniqueness of the continuous optimum and attainment. For any $0<\delta<1$, bracket $e_N$ between $1\pm\delta$ times its leading term for all sufficiently large counts. Invert both bounds, round to integers and let $\delta$ decrease to zero. This inversion provides a scale for the count. A finite design still requires a stability test.

**A test at a specified target.** The smallness of $d$ is used to establish properties that can also be checked directly. Suppose the target lies below the next free level, the uniform pair is critical with positive density, and every normalized critical field has equal row exposures, satisfies (8) and has strictly positive gap on both rows. Then (7) holds at that target. One critical orbit suffices for Section 6. For Section 7 the compactness in Section 7.1 turns strict row positivity on the whole critical set into a common margin. In particular, with a strictly positive odd sector, fixing the phase and magnitude of the even free carrier leaves a strictly convex minimization, so one normalized orbit suffices for both checks.

## 5. Selection of the continuous connection

The continuous placement argument uses the mean spring work over all longitudinal translates of one critical displacement. We call the resulting squared opening at a transverse level its exposure. A strict decrease in exposure on moving inward forces every optimal measure onto the two extreme permitted levels. A separate positivity argument then determines the longitudinal distribution.

### 5.1 Exposure of the permitted boundaries

Put $\theta=2\pi x/L$, let $\tau$ be a phase uniformly distributed on the circle and write $g_\tau(\theta,y)=g(\theta-\tau,y)$ for a two-row critical gap. Use $\langle\cdot\rangle$ for phase average, $\psi(y)=\langle g_\tau^2\rangle$, and $\psi_*=\psi(y_1)=\psi(y_2)>0$. We will need the quantitative estimate

$$
 \psi_*-\psi(y)\ge c\,\operatorname{dist}(y,\{y_1,y_2\})
 \quad (y_1\le y\le y_2). \tag{8}
$$

To pass the strict slope of the limiting exposure to a positive target increment, we first establish convergence of the gap derivatives. Use the same phase and normalization as at onset for all minimizing fields. Let $\mathcal R(v)=(B-\sigma_\star G+\Lambda_\star T)(u,v)$ at a minimizing field $u$. Feasible addition gives $\mathcal R(v)\ge0$ if $Cv\ge0$. For a unit constant relative opening $r_0$, testing $\|Cv\|_\infty r_0\pm v$ bounds $|\mathcal R(v)|$ by $\mathcal R(r_0)\|Cv\|_\infty$. The functional therefore factors through the gap and extends by uniform density of smooth periodic gap traces to a positive functional on continuous openings. Its representing measure is supported on the zero set because $\mathcal R(u)=0$. The mass is $\mathcal R(r_0)=\Lambda_\star\sum_r\int g(x,y_r)dx=O(\Lambda_\star)$. Write $\Lambda=\Lambda_\star$ in the estimates below. Row forces also have total variation $O(\Lambda)$.

At high wave number $k$, scaling the transverse variable by $|k|$ makes the strip energy uniformly coercive in scaled $H^2$ in units $D_s|k|^3$. Point value and slope evaluation are bounded uniformly on scaled intervals of length at least one. Each Fourier load therefore produces a displacement of order $\Lambda |k|^{-3}$ and a physical transverse derivative of order $\Lambda |k|^{-2}$. Both first derivatives are summable. The finitely many low harmonics converge in $C_y^1$ by the energy convergence and one-dimensional embedding. Hence the phase-aligned gaps converge in $C^1$ to $g_0$. The limiting $\psi$ is $\Delta_0^2+F^2/2$, which decreases strictly near $y_1$, increases strictly near $y_2$ and has a strict deficit on the remaining compact interior. The same margins yield (8) for all small positive $d$.

### 5.2 Optimality and local freedom of the gap

Testing each $u_\tau$ against a feasible $\mu$ and averaging gives $\int\psi\,d\mu\ge 2L\Lambda_\star\psi_*$. Inequality (8) proves the continuous optimality assertion in (7) and confines every optimal continuous design to the two outermost permitted rows. Uniform density there is one attaining design.

Since $\Delta_0>|\Delta_\epsilon|$, there are disjoint narrow bands around the rows where every critical translated gap is bounded below by a positive constant. Fix such bands strictly inside the overlap. On plate fields supported there with clamped transverse cuts the form $Q$ is coercive, by transverse Poincaré on $w_x$ after making the bands sufficiently narrow. Denote this space by $V$ and use norm $Q[v]^{1/2}$. By the continuous embedding into $C^0$, there is a radius independent of phase such that $u_\tau+v\in\mathcal K$ whenever $v\in V$ lies in that ball.

**Uniqueness.** Let $\mu$ attain the same budget as the uniform pair $\mu_\star$. The work difference on $u_\tau$ is nonnegative for each phase and has mean zero by the support conclusion. Continuity gives equality at every phase. On the bands just constructed both signs of a small variation are available for either design. Subtracting the two stationarity equations gives $\int g_\tau Cv\,d(\mu-\mu_\star)=0$ for every $v\in V$. Smooth periodic traces can be prescribed independently on the two lines by transverse cutoffs. Hence $g_\tau(\mu-\mu_\star)=0$ there. Strict positivity on both lines gives $\mu=\mu_\star$.

### 5.3 Short-wave compliance

The two bands are independent in this norm. Their row compliance blocks $R_m^V$ at spatial Fourier index $m$ are positive definite because one can prescribe independent smooth row values in the two bands. As $|m|\to\infty$,

$$
 |m|^3R_m^V\longrightarrow\gamma I,\qquad
 \gamma=\frac{L^2}{32\pi^3D_r}. \tag{9}
$$

Indeed a single infinite strip-interior response has leading symbol $(2\pi D_s)^{-1}\int_{\mathbb R}(k^2+\xi^2)^{-2}d\xi=1/(4D_s|k|^3)$. The two sheet compliances add in relative displacement and point-load Fourier synthesis divides by $L$. Prestress gives a relative $O(k^{-2})$ perturbation. The cutoff estimate in Section 7.1 justifies replacing the interior compliance by its whole-line limit at fixed transverse clearance. With $k=2\pi m/L$ this gives (9). The interior symbol applies even though contact pressure can act at a physical free edge.

## 6. A lower bound for arbitrary locations and stiffnesses

We compare the spring forces after local relaxation with those in the continuous critical state. Three steps are needed. Stability limits the force error, the exposure deficit controls the transverse displacement of each force, and the remaining longitudinal error has a sharp lower bound for any set of sites.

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

The order of these estimates matters. Projecting the sites onto the lines before testing stability would impose a restriction on the original design. Here only the relaxed force measure is moved, after (10) has been established on the original sites.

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

## 7. Regular grids and stability of the full displacement field

A grid that integrates the continuous critical opening accurately can still admit a lower-energy field. We therefore minimize at fixed amplitudes of all negative free modes. The remaining field variables include the relative affine motions. Their contribution is controlled by the two rows at every fixed positive target increment.

### 7.1 Minimization over the complementary fields

Place $n_r$ equal springs on a uniform grid on row $r$, with $n_1+n_2=N$ and both counts proportional to $N$. Begin with budget $b_*$ on each row. It would be insufficient to test the grids on the continuous critical field alone because a discrete design also admits deformations between adjacent springs.

Write $Q_*=Q+S_*$ for the continuous optimal form. Split a field into its free negative projection $Ea$ at the target and a complement $w\in F_c$ containing both the stable free fields and the relative affine modes. On $F_c$, $H=Q_*|_{F_c}$ is coercive by the free spectral gap and the two distinct rows. Indeed $Q$ controls the stable part and the two row traces then control the remaining affine opening. At fixed $a$ minimize $Q_*$ over admissible $Ea+w$. Call the minimizer $u_a$ and its value $\Phi(a)\ge0$. Strict convexity on $F_c$ gives uniqueness.

For $|a|=1$ these fields form a compact set in the energy norm. Boundedness follows from coercivity and feasible constant-opening trials. Changing $a$ by a small amount costs an $O(|\delta a|)$ constant opening to transfer feasibility in both directions. This gives continuity of minimum values, then strong continuity of minimizers by coercivity. All fields on the zero set of $\Phi$ are critical and have a common positive gap in narrow bands around the spring rows. The same holds on a compact neighborhood $U$ of that set.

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

## 8. Load, count and the accuracy of the asymptote

### 8.1 Evaluating a prescribed target

**Continuous cost.** At a target where the uniform pair is optimal, stability of that pair gives

$$
 \Lambda_\star=\sup_{u\in\mathcal K,\ T[u]>0}
 \frac{(\sigma_\star G[u]-B[u])_+}{T[u]},\qquad
 K_\infty^\star=2L\Lambda_\star. \tag{15}
$$

This follows by solving each scalar inequality $Q[u]+\Lambda T[u]\ge0$ for $\Lambda$. Feasibility handles the fields with $T[u]=0$. Equation (7) gives a closed coefficient in terms of this cost. The baseline itself still involves unilateral contact. Supplementary Note 1 derives a monotone representation (16) by repairing polynomial trials. Appendices Q and T give a reciprocal formulation and a one-sided error bound under their spectral assumptions. The resolution of these calculations is independent of the spring count.

**Testing a given grid.** For a grid with equal spacing and fixed relative weights, one can replace the integral in $T$ by the corresponding weighted sum and repeat the quotient test, including a separate check on its nullspace. Appendix B states the exact criterion. A common increase in grid stiffness cannot stabilize a negative-work field that vanishes at every spring.

### 8.2 Approaching free buckling

Set $k_0=2L/\mathfrak b$. Combining (6) with (7a) gives

$$
 \lim_{\substack{d\downarrow0\\N\to\infty}}
 \frac{N^3\mathcal E_N}{d^2}
 = \frac{\zeta(3)L^2 k_0^2}{4\pi^3D_r}.
$$

No relation between $d$ and $N$ is required for this limit. The continuous cost to leading order is linear in $d$, whereas the leading loss is quadratic in $d$. The uniform estimate requires control of the affine motions as the spring stiffness vanishes. The higher harmonics of the row opening are themselves of order $d$ with exponential decay, as shown in (J3). This prevents a fixed quadrature error from dominating the small loss. Supplementary Note 1 gives the second-order baseline and distinguishes the additional scale separation needed for a cubic correction.

Holding $N$ fixed gives a different placement question. In both reference geometries the optimal limiting pair of point springs lies on the middle line, half a period apart. Six sites are first sufficient to recover the continuous initial slope. Two regular triples then integrate the squared free openings exactly on their respective lines. Appendices E to I derive the threshold and show that a positive second-order excess remains for every fixed $N\ge6$ with selectable stiffnesses.

### 8.3 Prescribing identical springs

Let $K_N^{=}$ require exactly $N$ positive springs of the same stiffness. In the joint limit $d\downarrow0$, $N\to\infty$, Appendix K gives

$$
 \frac{K_N^{=}-K_\infty^\star}{K_\infty^\star}
 \sim\begin{cases}
 \displaystyle\frac{\zeta(3)\Pi}{4\pi^3N^3}, & N\ \text{even},\\[4pt]
 \displaystyle\frac{C_0^2}{A E_0N^2}, & N\ \text{odd}.
 \end{cases}
$$

The positive constants $A,C_0,E_0$ are free-mode quantities defined before (K1). For the two examples $C_0^2/(A E_0)$ is approximately 0.666656 and 0.666551. With an odd count, assigning the sites to the two sides leaves a population imbalance of at least one. The field can exploit that imbalance through a relative tilt. The lower bound in Appendix K allows the springs to move off the two lines.

If the specification permits **at most** $N$ identical springs, using the largest even count no greater than $N$ gives an upper bound. The freely weighted problem gives a lower bound. Their leading coefficients agree because $(N-1)/N\to1$. Thus the odd-count penalty disappears under a count ceiling. Supplementary Note 2 gives finite-count examples where the distinction affects the preferred design.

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

The first data row of Table 1 illustrates why the denominator matters. At eight sites, using the unrounded stiffness enclosures, the excesses of the aligned grids are about 11.90 and 9.25 times their respective leading terms. Yet the corresponding increases over the continuous budgets are only 0.03032% and 0.00838%. For a directed enclosure $[K_g^-,K_g^+]$ of the grid budget and $[K_c^-,K_c^+]$ of the positive continuous budget, the relative grid excess lies between $K_g^-/K_c^+-1$ and $K_g^+/K_c^--1$. The upper endpoint also bounds the optimum $e_N$ from above.

At 64 sites the ratios are about 3.02 and 1.58. At 512 sites in the first geometry the discrepancy in the excess is below 0.27%, while the excess itself is about $4.05\times10^{-12}$ N/mm. Both final intervals contain one. The calculations cannot resolve the sign of the remainder there. They evaluate one family of grids and do not establish its finite-count optimality.

The [independent finite-strip calculation](../../verification/analytical_validation/FINITE_STRIP.md) illustrates the resolution needed for this comparison. With 480 transverse elements, raising the longitudinal cutoff from 512 to 2048 changes the estimated $R_{1024}$ from about 0.784 to 0.972. Resolving the free mode accurately is only one part of the calculation. The high harmonics generated by individual springs determine the small budget difference.

![Allocation penalty and grid convergence](figures/cost.svg)

**Figure 2.** Panel A shows the sharp relative penalty from Section 4 for a prescribed limiting split. Panel B shows the normalized grid excess for the 20 mm overlap in Table 1 on a doubling sequence. Interval widths are smaller than the markers. The dashed lines mark unity. Panel A compares two leading coefficients, while panel B compares a finite grid with its own asymptote.

The row-gap lower bounds at $0<d\le10^{-6}$ MPa exceed 0.03965 and 0.10296 respectively, in the normalization of Section 3. These are modal amplitudes. The sheets initially touch.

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

### 8.6 How far do the two extreme rows remain optimal?

**Certified extension for the two examples.** Let $K_R$ be the cost of the best equal uniform pair on the extreme lines and $K_P=K_\infty^\star$ the unrestricted cost. Denote by $d_I=I(\epsilon)-\sigma_0$ the supremum of the attainable stress increments, with $I(\epsilon)$ the limiting stress for rigid restraint throughout the permitted strip. In Table 3, $d_U$ bounds $d_I$ from above. The symbol $d_0$ in that table denotes the end of the initial certified interval.

**Theorem 2 (continuous placement at prescribed stress).** For the data of Section 8.4 and each geometry in Table 3, $K_P=K_R$ for every $0<d\le d_B$. Every optimal measure is supported on the two extreme levels. Equal uniform rows attain the minimum. For independently selectable stiffnesses, (7) holds at each fixed target in this range by the fixed-target row theorem (S1). The proof uses the additional spectral and computational checks below.

**Table 3.** Certified continuous placement. The increments are in MPa. Cells count closed intervals added beyond $d_0$.

| $(o,\epsilon)$ mm | Levels (mm) | $d_0$ | $d_B$ | $d_U$ | Cells | Coverage |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| (20,5) | 5, 15 | 0.020055 | 0.020858 | 0.021014 | 26 | 99.25% |
| (40,10) | 10, 30 | 0.014470 | 0.015760 | 0.015981 | 30 | 98.61% |

**Proof and scope of the certificate.** Normalize a critical displacement of the equal pair and denote its phase-averaged squared opening by $\psi_R$. The projected chord bound F36 (see the Supplement guide) covers the range through $d_0$. On each additional closed interval, Appendix U bounds the difference between a feasible trial and the exact critical field. Subtracting the linear interpolant of the trace error makes the remaining error vanish at the two cuts. The estimate (U.6) then bounds the inward exposure difference divided by the distance from the cut. Its strict sign throughout each cell gives $\psi_R(y)<\psi_R(\epsilon)=\psi_R(o-\epsilon)$ at every permitted interior level. The interval calculation includes the endpoints in stress and covers the entire transverse interval by reflection.

For any feasible measure, apply the stability inequality to all translates of the critical field and average. Since the equal pair has zero work on that field, one obtains

$$
 K_R\psi_R(\epsilon)\le\int_{\mathcal P}\psi_R(y)\,d\mu
 \le\mu(\mathcal P)\psi_R(\epsilon).
$$

The endpoint exposure is positive. The pair attains the resulting lower bound, and equality forces support on the two levels. To deduce the count law at these larger fixed targets, the additional input is the full-field row result (S1) for the unique continuous optimum. Substitution of the two masses $K_P/2$ gives $(2\sqrt{K_P/2})^4=4K_P^2$, yielding (7). The placement inequality alone would not establish the count coefficient. This step gives no uniform remainder as $d$ approaches the ceiling.

**Table 4.** Enclosures of the continuous budget in N/mm from Appendix U, rounded outwards. The trial functions bound price even when their costs differ.

| $o$ (mm) | $d$ (MPa) | Lower bound | Upper bound |
| ---: | ---: | ---: | ---: |
| 20 | 0.020055 | 39805 | 40143 |
| 20 | 0.020800 | 825374 | 845234 |
| 20 | 0.020858 | 4461744 | 4676013 |
| 40 | 0.014470 | 4909 | 4938 |
| 40 | 0.015650 | 135013 | 136777 |
| 40 | 0.015760 | 1044977 | 1083063 |

Coverage in Table 3 is $100d_B/d_U$, rounded down. It bounds $100d_B/d_I$ from below. Relative to the free stress, the same certified endpoints represent increases of only 1.40% and 1.06%, respectively. The intervals $d_B<d<d_I$ remain unclassified. The cost increase is already steep in the certified region. For the 20 mm overlap, increasing $d$ from 0.020800 to 0.020858 MPa raises the lower bound in the last row for that geometry to more than five times the previous upper bound. This comparison uses the two enclosures directly.

**Verification.** Supplementary Note 3 compares two evaluations of the free response, a displacement calculation and directed stiffness bounds. Of 160 floating-point solves, 79 reported reduced accuracy. A refined scan detected a negative scaled gap of about $-1.44\times10^{-5}$. The interval proof therefore checks repaired fields over the whole overlap and recomputes their energies. It uses candidates from the same numerical study. Agreement of the raw estimates is a diagnostic. The sign proof uses the certified inequalities.

### 8.7 How shear transfer changes the stiffness penalty

For touching sheets the face offset in (2a) is $e=t/2$. Hold $e>0$ fixed and take $R=\operatorname{diag}(r_x,r_y)$ with $r_x,r_y>0$ in the longitudinal and transverse directions. Multiply $R$ by $\lambda\in[0,1]$ to compare the same plate pair with and without shear transfer. Write $K_N(\lambda)$ and $K(\lambda)$ for the two minima in (2) with stability now required for (2a) at every admissible $(u,v)$. The mass of $\mu$ is still the total normal stiffness.

For a transverse amplitude $Z$, let $\bar Z(y)$ be its average over $[y-c,y+c]$ times $\sin(qh)/(qh)$. Put $\Sigma=\phi_1+\phi_2$ and evaluate the following amplitudes at $y_2=o-\epsilon$,

$$
 \begin{aligned}
 (X,Y)&=(e q\bar\Sigma,e\bar\Sigma'),\quad
 (U,V)=(e q\bar F,e\bar F'),\\
 A_\lambda&=A_0+\lambda(r_x X^2+r_y Y^2)/2,\quad A_0=\mathfrak b/2,\\
 B_\lambda&=(\Sigma_\epsilon^2+\lambda r_x U^2+\lambda r_y V^2)/2 .
 \end{aligned}\tag{15a}
$$

Here $A_\lambda$ is the work per unit stiffness on the equal-amplitude free orbit. The opposite-amplitude mode costs at least $B_\lambda$ before imposing contact. All quantities follow from (4). Each hyperbolic term of rate $p$ acquires the factor $\sin(qh)\sinh(pc)/(qh\,pc)$ on averaging.

**Theorem 3 (fixed target with face slip).** Assume (5), the isolated mode of Section 3 and $B_1>A_1$. Then $B_\lambda>A_\lambda$ throughout the comparison. For every sufficiently small fixed $d>0$ the unique optimal continuous design consists of equal uniform rows at the same two cuts, with $K(\lambda)=Ld/A_\lambda+O(d^2)$. On either row of a critical field of this design, write $P_\lambda=\langle g^2\rangle_x$, $T_\lambda=\langle|\mathcal A s|_R^2\rangle_x$ and $\chi_\lambda=P_\lambda/(P_\lambda+\lambda T_\lambda)$, where brackets denote longitudinal means. Use $\chi_0=1$. For independently chosen site weights,

$$
 \boxed{C_3(\lambda):=\lim_{N\to\infty} N^3[K_N(\lambda)-K(\lambda)]
 =\frac{\zeta(3)L^2}{4\pi^3D_r}K(\lambda)^2\chi_\lambda .}
 \tag{15b}
$$

Every attaining sequence assigns asymptotically half its sites to each cut. Regular grids with nearly equal counts attain the coefficient. Neither the uniform remainder (7a) nor the odd-count law is claimed for positive coupling.

**Mechanism.** Opposite local bending perturbations change $g$ while preserving $w_1+w_2$. They test the full normal force error without disturbing any shear spring. Conversely, at harmonic $m$ the fixed area average gives a slip compliance of order at most $|m|^{-4}$, whereas the point opening retains the $|m|^{-3}$ response in (9). Thus the leading relaxation depends on the normal work alone. The extra stiffness bought to compensate for it acts through both channels. Their ratio gives $\chi_\lambda$. Appendix V proves both bounds and the selection of the rows.

**How much does neglecting shear change the answer?** Put $\theta=K(1)/K(0)$. On the scalar critical field take the smallest possible mean shear work $T_0$ over constant relative translations, averaged over the two rows. Put $D_0=T_0/P_0$. Both ratios below are independent of the amplitude normalization. At the same target,

$$
 \boxed{\frac{1}{1+D_0}\le\theta\le\chi_1\le1,\qquad
 \theta^3\le\frac{C_3(1)}{C_3(0)}\le\theta^2 .}
 \tag{15c}
$$

To see this, test the coupled optimum on the scalar critical field with the minimizing translation. It needs at least $K(0)P_0/(P_0+T_0)$. Conversely test the scalar optimum on the transverse part of the coupled critical field. Stability gives $K(0)P_1\ge K(1)(P_1+T_1)+M[v]$. Equation (15b) finishes the comparison. These bounds compare optimal costs and leading coefficients. They do not order the finite-count differences of two minima.

In particular $D_0\le(1+\tau)^{1/3}-1$ suffices for the scalar coefficient to overestimate the coupled one by at most a fraction $\tau$ of the latter. The test needs only the scalar continuous solution. Near onset let $\xi=(r_x X^2+r_y Y^2)/(2A_0)$. Taking the count limit first,

$$
 \lim_{d\downarrow0}\frac{K(0)}{K(1)}=1+\xi,\qquad
 \lim_{d\downarrow0}\frac{C_3(0)}{C_3(1)}=(1+\xi)^3 .
 \tag{15d}
$$

The criterion thus becomes sharp in this successive limit. For the 20 and 40 mm overlaps of Table 1, respectively, with $e=0.75$ mm, $h=c=2$ mm and $r_x=r_y=1$, the coupled-to-scalar budget ratios approach 0.824568 and 0.930287. The corresponding coefficient ratios approach 0.560633 and 0.805102. For $r_x=r_y=r$, (V.7) places the limiting 5% thresholds on $r$ at approximately 0.07707 and 0.21880, respectively. The tolerance concerns the leading excess coefficient relative to its coupled value. The examples use prescribed ratios and provide no estimate of column strength.

### 8.8 A fixed target with several critical fields

Keep the same linear shear law. First suppose only the two reflected rows are permitted in **both** designs. Neither a small load increment nor a single critical wave is needed in this case. Call a target strict if some finite normal budget with the prescribed shear ratio stabilizes a higher stress on the same permitted set. Write $K(r)$ for the continuous minimum when $R=rI$, and $K_N(r)$ for its discrete counterpart. All statements below concern fixed stress above free buckling, positive edge clearance and independently chosen weights.

**Corollary (two prescribed rows).** At every strict target the equal uniform pair is optimal. For $r>0$,

$$
 \begin{aligned}
 \lim_{N\to\infty}N^3[K_N(r)-K(r)]
 &=\frac{\zeta(3)L^2K(r)^2}{4\pi^3D_r}\,\chi_{\max},\\
 \chi_{\max}&=\max_{u\in\mathcal U}
 \frac{P_1(u)+P_2(u)}{W_1(u)+W_2(u)}
 =1+\frac{r K'_+(r)}{K(r)} .
 \end{aligned}\tag{15e}
$$

Here $\mathcal U$ contains all critical fields of the equal pair normalized by $G=L$. On row $i$, $P_i$ is the mean squared opening and $W_i=P_i+r\langle|\mathcal A s|^2\rangle_x$. The derivative is taken from the right at fixed stress. At a change of critical mode, the largest normal fraction controls the penalty. Below the normal-only ceiling for the pair, this fraction is positive and (15c) holds with $\chi_{\max}$ and the corresponding two-row budgets. The two-row restriction does not establish that the same pair is optimal throughout an unrestricted strip.

**Theorem 4 (finite row support).** Allow any compact set $Y\subset[\epsilon,o-\epsilon]$ of transverse positions, and use (2a) with a fixed positive diagonal $R$ or $R=0$. Suppose the target is strict and a longitudinally uniform continuous optimum has finitely many occupied rows $y_i$ with positive budgets $b_i$. This support hypothesis holds automatically for finite $Y$. Write $K=\sum b_i$. On any level $y$ let $P_u(y)$ and $W_u(y)$ denote the longitudinal means of $g^2$ and $g^2+|\mathcal A s|_R^2$ on a normalized critical field of that optimum.

Consider nonnegative measures $\nu$ on these critical fields with $\int W_u(y)\,d\nu(u)\le1$ throughout $Y$ and equality on every occupied row. Their normalization is by work, not probability. Set $p_i=\int P_u(y_i)\,d\nu(u)$. Appendix W proves that such measures exist and that

$$
 \boxed{\lim_{N\to\infty}N^3(K_N-K)=
 \frac{\zeta(3)L^2}{16\pi^3D_r}
 \left[\max_\nu\sum_i\sqrt{b_i}\,p_i^{1/4}\right]^4 .}
 \tag{15f}
$$

For a positive coefficient the unique limiting fractions of sites at the occupied levels are

$$
 \alpha_i=\frac{\sqrt{b_i}\,p_i^{1/4}}
 {\sum_j\sqrt{b_j}\,p_j^{1/4}} \tag{15g}
$$

at the maximizing vector. Here $0\le p_i\le1$ is the normal share of the total work at row $i$ under the common critical weighting. Counts here are weak limits of transverse counting measures divided by $N$. The optimization includes sites away from the continuous rows. The proof permits contact at those rows and multiple competing critical fields. If the maximum vanishes the excess is $o(N^{-3})$ and (15g) is not asserted.

With normal restraint alone every $p_i=1$, recovering the finite-row case of (S1). With one critical field up to translation, $p_i=P_i/W_i$ and (15f) is explicit in the continuous solution. In general the same measure must weight the fields on every row (Appendix W.8). Maximizing each row's fraction separately can therefore overstate the cost. For the unrestricted strip near onset, Theorem 3 supplies the required support. At larger loads the finite-support condition must be checked or the allowed rows prescribed.

### 8.9 A strip with distributed stiffness

What if some stiffness spreads over an area? Keep (2a), the fixed footprint, the positive clearance, independent weights and a strict target as in Section 8.8. Choose any longitudinally uniform optimum on the permitted strip. Write its decomposition as

$$
 d\mu_*=\rho(y)\,dx\,dy+\frac{dx}{L}\,d\beta_s(y),
 \qquad \beta_s\perp dy . \tag{15h}
$$

Here $\rho$ is stiffness per unit area. The singular part can include rows. Use the same supporting measures as in Theorem 4, with equality on the entire transverse support of $\mu_*$. Put $p_\nu(y)=\int P_u(y)\,d\nu(u)$ and $I(\nu)=\int_{\mathcal P}\rho^{2/3}p_\nu^{1/3}\,dx\,dy$. The dimensionless constant $\mathcal Q_2$ is the planar point quadrature constant defined in Appendix X.

**Theorem 5 (area contribution).** At fixed stress the full minimum satisfies

$$
 \boxed{\lim_{N\to\infty} N^2(K_N-K)
 =\frac{\mathcal Q_2}{D_r}\left[\max_\nu I(\nu)\right]^3 .}
 \tag{15i}
$$

If the maximum is positive, every asymptotically optimal sequence at this scale has the same limiting site density. For any maximizing measure $\nu_*$,

$$
 \frac1N\sum_{\rm sites}\delta_{(x_j,y_j)}
 \ \rightharpoonup\
 \frac{\rho^{2/3}p_{\nu_*}^{1/3}}{I(\nu_*)}\,dx\,dy .
 \tag{15j}
$$

The result requires neither a smooth density nor a finite number of rows. In particular, the coefficient is positive exactly when some supporting mixture detects nonzero normal opening on a set carrying positive area stiffness. The limiting count measure gives zero mass to every area-null set, including a set carrying all the singular stiffness. When the maximum vanishes, (15i) gives only $o(N^{-2})$. Theorem 4 resolves the next scale for finite row support.

With a single critical field up to translation, $p_\nu=P_u/W_u$ on the support. In the separated problem $p_\nu=1$ there, recovering (S2). For a constant density on area $A$ with constant normal fraction $p$ and area budget $K_A$, the coefficient reduces to $\mathcal Q_2 A K_A^2 p/D_r$ in this single-orbit case. The fixed footprint matters in the upper bound. For a grid aligned with its sides the pure longitudinal or transverse slip derivatives need not be compact on the energy ball. Appendix X constructs rules that suppress these harmonics while retaining the sharp normal cost. The theorem evaluates the penalty from a continuous solution. It does not presume area formation for either reference geometry.

### 8.10 Identifying the occupied levels from work

Can the support be determined without prescribing its geometry? A direct test is available near onset. At general stress we give an exact test using fields alone. It replaces the search over connector positions by a dual variational problem. It does not give an elementary phase boundary at arbitrary stress.

For geometrically similar sheets with the same boundary and contact conditions, the dimensionless inputs include

$$
 \left(\frac{o}{b},\frac{\epsilon}{b},\frac{t}{b},\frac{L}{b},
 \frac{e}{b},\frac{h}{L},\frac{c}{b},\nu,r_x,r_y,
 \frac{\sigma_\star}{\sigma_0}\right).
 \tag{15k}
$$

Here $\nu$ in (15k) denotes Poisson's ratio. Scaling all lengths and displacements by $b$ and energy by $D_s$ gives the dimensionless budget $Kb^2/D_s$. In particular, a ratio of shear to normal stiffness alone does not specify the slip observation.

**A test before solving for the connection.** For $e>0$ put $D_x=X^2-U^2$, $D_y=V^2-Y^2$ and $C=\Sigma_\epsilon^2-\mathfrak b$. The definitions in (15a) give $2(B_1-A_1)=C-r_xD_x+r_yD_y$. The two averaged free shapes are positive, so $D_x>0$. With the spectral and geometric assumptions of Theorem 3, its remaining condition is exactly

$$
 r_x<\frac{C}{D_x}+\frac{D_y}{D_x}r_y .
 \tag{15l}
$$

For $e=0.75$ mm and $h=c=2$ mm, the intercept and slope are approximately $(45029.14,0.011665)$ and $(45021.47,0.008019)$ in the order of Table 1. In the isotropic case $0<r_x=r_y=r$, the corresponding upper endpoints for this test are approximately 45560.60 and 45385.43. These are sufficient mode-selection thresholds for sufficiently small positive increments at each fixed ratio. They are neither measured connector properties nor transition loads. Failure of (15l) does not establish area formation.

**Theorem 6 (transverse identification and the area test).** Keep the hypotheses of Theorem 5 on the full permitted strip. Every optimum has the same transverse marginal $\beta$, even if the design is allowed to vary longitudinally. Write $w=o-2\epsilon$, $z=(y-\epsilon)/w$, and use the same symbols for measures pushed to $[0,1]$. Let $m_j=\int z^j\,d\beta$, so $m_0=K$. Then

$$
 \begin{aligned}
 \text{only the two cuts are occupied}
 &\quad\Longleftrightarrow\quad m_1-m_2=0,\\
 \text{at most }j\text{ levels are occupied}
 &\quad\Longleftrightarrow\quad
 \det[m_{a+b}]_{a,b=0}^{j}=0 .
 \end{aligned}\tag{15m}
$$

The test concerns the location of stiffness, independently of the number of point springs used to approximate it. The first equivalence uses reflection symmetry. In particular $m_1=K/2$. A positive value of $m_1-m_2$ detects interior stiffness, which could still consist of just one additional row or a displaced pair. Since $z(1-z)\le1/4$, at least $4(m_1-m_2)$ units of stiffness must lie strictly inside the cuts.

For finite nonnegative measures $B,H$ on the unit interval define $B_{nk}=\int {n\choose k}z^k(1-z)^{n-k}\,dB$, and similarly for $H$. Use the decreasing limit

$$
 J(B,H)=\lim_{n\to\infty}\sum_{k=0}^n
 \left(\frac{B_{nk}H_{nk}}{n+1}\right)^{1/3}.
 \tag{15n}
$$

Positive area stiffness occurs exactly when $J(\beta,\beta)>0$. To decide whether it contributes to the leading cost, take $dH_\nu=p_\nu\,d\beta$ with the common supporting measure of Theorem 5. Then

$$
 \boxed{\lim_{N\to\infty}N^2(K_N-K)=
 \frac{\mathcal Q_2 Lw}{D_r}
 \left[\max_\nu J(\beta,H_\nu)\right]^3.}
 \tag{15o}
$$

Appendix Y derives every moment in these tests from a maximization over admissible fields with no design variable. In the finite-row case its moment equations also recover the masses and normal shares needed in (15f). A finite positive value of a sum in (15n) alone cannot certify its limit. Infinite singular support and an area component with zero normal share must be distinguished from a finite row system.

### 8.11 How much stiffness must leave the proposed rows?

Keep the assumptions of Theorem 6. For a nonempty closed set $S\subset Y$ let $K_S(t)$ be the least total normal stiffness when at most a fraction $t$ may be installed outside $S$. The same fixed shear ratios apply everywhere. The parameter $0\le t\le1$ limits the share of stiffness, independently of the number of bolts. With $S$ equal to the two cuts, $K_S(0)$ is the cost of the equal uniform pair by symmetry, possibly infinite. At $t=1$ the cost is $K$.

For any admissible field with $G=L$ and deficit $d_u=-A[u]>0$, divide its mean connector work by that deficit. Let $F$ be any finite convex combination of the resulting functions $W_u/d_u$. Write $a_F=\max_S F$ and $b_F=\max_Y F$. Both have units of reciprocal stiffness.

**Theorem 7 (redistribution of normal and shear restraint).** With $1/\infty=0$, the reciprocal cost is increasing in the weak sense and concave. It satisfies

$$
 \begin{aligned}
 H_S(t)&=1/K_S(t)=\inf_F\{a_F+t(b_F-a_F)\},\\
 t_S&=\min\{t:H_S(t)=1/K\}=\frac{\beta(Y\setminus S)}{K}\\
 &=\sup_{F:\ b_F>a_F}
 \frac{(1/K-a_F)_+}{b_F-a_F}.
 \end{aligned}\tag{15p}
$$

An empty supremum here means zero. In particular a verified feasible budget $U$ and just one mixture with $a_F<1/U$ exclude every optimum confined to $S$. Replacing $1/K$ by $1/U$ in the last line gives a certified lower bound on the fraction required elsewhere. This test can succeed without solving the continuous design problem.

For the two cuts there is also a local test. Assume a higher stress can be stabilized on those cuts alone. Let $\mathcal U_c$ be the normalized critical family of the equal pair at $K_c=K_S(0)$ and $C_u$ the average of its two row exposures $W_u$. With $\pi$ ranging over probability measures on this family, set

$$
 \begin{aligned}
 \Gamma&=\min_\pi\max_{y\in Y}
       \int_{\mathcal U_c}\frac{W_u(y)}{C_u}\,d\pi(u),\\
 K_S(t)&=K_c[1-(\Gamma-1)t+o(t)],\qquad t\downarrow0,\\
 K_c=K&\quad\Longleftrightarrow\quad\Gamma=1 .
 \end{aligned}\tag{15q}
$$

Thus the pair can be checked using only its critical fields. A gain requires $\Gamma>1$. For a single critical orbit under translation and reflection, average the exposures of the reflected fields before taking the maximum. With competing orbits, moving to the peak of just one field may destabilize another. The shear term in $W_u$ enters both the denominator and the search for the peak.

A positive fraction outside the cuts does not identify an area distribution. To separate the alternatives, let $\mathcal I_\ell$ consist of nonempty finite unions of closed subintervals of $Y$ of total length at most $\ell$. Then

$$
 \begin{aligned}
 \inf_{S\ {\rm finite}} t_S
    &=1-\frac{\sum_y\beta(\{y\})}{K},\\
 \lim_{\ell\downarrow0}\inf_{S\in\mathcal I_\ell}t_S
    &=\frac{L\int_Y\rho(y)\,dy}{K}.
 \end{aligned}\tag{15r}
$$

Their difference gives the singular continuous fraction. The number of intervals must be allowed to grow. Appendix Z proves these statements and gives a sufficient certificate for retaining the pair. The limits classify stiffness mass. The normal work test in (15o) is still needed to infer an inverse-square penalty.

### 8.12 Row placement through a change of critical mode

The condition $B_1>A_1$ selects a particular wave in Theorem 3. Does the placement survive when this condition fails? The two questions can be separated. In this section $\rho=1-2\epsilon/o$ again denotes the geometric ratio in (5).

**Theorem 8 (placement at onset).** Assume the isolated free fundamental of Section 3.1, $0<o<b$, fixed positive clearance and the observation in (2a) with fixed positive diagonal $R$ or $R=0$. Neither inequality in (5) is needed. For each such choice there is a $d_0>0$ such that for $0<d<d_0$ the unique continuous optimum on the strip is the equal uniform pair at the cuts. In particular $\Gamma=1$. At each such fixed target the unrestricted discrete minimum satisfies

$$
 \begin{aligned}
 \lim_{N\to\infty}N^3(K_N-K)
 &=\frac{\zeta(3)L^2K^2}{4\pi^3 D_r}\,\chi_c,\\
 \chi_c&=\max_{u\in\mathcal U_c}
 \frac{P_u(y_1)+P_u(y_2)}{W_u(y_1)+W_u(y_2)}>0 .
 \end{aligned}\tag{15s}
$$

Half the sites go to each cut in the limiting count measure. The neighborhood may depend on all the inputs including the shear ratios. No uniformity as a ratio tends to infinity is assumed.

**Which wave governs?** Write the two free wave amplitudes as $a+b',a-b'$ in the cosine and sine plane, with $|a|^2+|b'|^2=1$. Let $x=|b'|^2$. Use the quantities of (15a) at full coupling and define

$$
 D=A_1-B_1,\qquad D_-=\rho^2\Sigma_0^2,\qquad
 D_+=\Sigma_0^2+(1-\rho^2)\Delta_0^2 .
 \tag{15t}
$$

Let $E_*$ denote the minimum pair work on the admissible normalized free space. The limiting wave selection and the leading stiffness follow from

$$
 \begin{aligned}
 K&=Ld/E_*+O(d^2),\\
 D<D_- &: \quad x=0,\quad E_*=A_1,\\
 D_-<D<D_+ &: \quad 0<x<1,\\
 D>D_+ &: \quad x=1,\quad E_*=B_1+\Sigma_0^2 .
 \end{aligned}\tag{15u}
$$

At $D=D_-$ the first pure wave still minimizes, and at $D=D_+$ the second does. Both boundaries admit mixed free minimizers. These statements concern the reduced problem at onset. Higher order work can select among tied waves. The middle case refers to the coexistence of two amplitude components, with no implication of area stiffness.

For isotropic shear and $D_x>D_y$, the two equalities in (15t) occur at

$$
 r_\pm^{\rm mode}=\frac{C+2D_\pm}{D_x-D_y},
 \tag{15v}
$$

where $C,D_x,D_y$ are from Section 8.10 and $r_\pm^{\rm mode}$ denote stiffness ratios. With the footprint and offset used there the pairs of ratios are approximately $(68362.83,136772.70)$ and $(68160.60,136495.12)$ in Table 1 order. The earlier thresholds near 45000 certify a stronger bilateral comparison. None of these values marks a loss of the two rows near onset or represents a measured fastener ratio.

Appendix Z.4 gives the reduced minimization in the intermediate range and the proof. Its main step is that reflection cancels cross terms in the connector work. Every surviving squared wave profile grows towards the cuts, even when the critical field itself loses reflection symmetry.


### 8.13 A bound at arbitrary stress and the mixed wave at onset

How much extra stability can linear bolt shear supply if the membranes are free to relax? There is a comparison independent of the bolt pattern. Let $K_R(\sigma)$ and $K_0(\sigma)$ denote minimum normal budgets with and without shear in the same design class. Fix the locations allowed, the restrictions on relative weights and any count limit, allowing common rescaling. In this section the subscript $R$ denotes the shear matrix.

**Theorem 9 (comparison by cancelling slip).** For (2a), any positive semidefinite $R$ and any target, put $\kappa=12(e/t)^2$. With infinite costs allowed,

$$
 \boxed{(1+\kappa)K_0\left(\frac{\sigma}{1+\kappa}\right)
 \le K_R(\sigma)\le K_0(\sigma).}
 \tag{15w}
$$

No modal isolation, symmetry of the layout or small load increment enters this comparison. For a fixed probability distribution $q_0$ of normal stiffness, a stronger necessary condition on its budget $k$ holds for every admissible transverse field. Write $P=S_{q_0}[u]$, $T=\|b_{q_0}\|^2$ from (2b), $J=\kappa B[u]$ and $d_u=\sigma G[u]-B[u]$. Then

$$
 d_u\le kP+\frac{kTJ}{kT+J},
 \tag{15x}
$$

with zero fraction at zero denominator. This caps the shear contribution even if the tangential stiffness of every bolt is increased without bound. Appendix Z.5 gives the inverse bound in radicals and a strict counterexample to universal two-row placement with positive shear. For a single bolt the projected observation in (2b) vanishes, so shear gives exactly zero gain in this model with free relative translation.

**The mixed wave.** In the strict middle range of (15u) define $x_0=\Delta_0^2/(\Delta_0^2+\Sigma_0^2)$ and $E_{\rm line}=A_1+(D_--D)x_0$. The intersection of the two lower lines in Z.4 is exact if and only if

$$
 \left|\frac{F(y)}{\Delta_0}+\frac{\Sigma(y)}{\Sigma_0}\right|
 \le \frac{2y}{o}\qquad (0\le y\le o).
 \tag{15y}
$$

This check fails for both geometries in Table 1. In particular $E_*>E_{\rm line}$ throughout their strict mixed ranges. The unrestricted affine tilt and full contact constraint matter even in the free limit.

For all three ranges Appendix Z.6 gives finite expressions $L_n$ using only samples of (4), trigonometric functions, arithmetic, square roots and finite comparisons. They provide the exact convergent representation

$$
 E_*=L_1+\sum_{j=0}^{\infty}(L_{2^{j+1}}-L_{2^j}),
 \qquad 0\le E_*-L_n\le C_n,\quad C_n=O(n^{-1}).
 \tag{15z}
$$

The error bound is explicit. This removes the continuous optimization from each term, at the cost of a growing number of evaluations. It gives the leading budget at onset and does not determine the entire finite-stress branch.


### 8.14 How much normal stiffness can shear replace?

Fix the offset, including $e=t/2$, and write $R=rR_0$ with fixed positive definite $R_0$ and $r>0$. For $R_0=I$, $r=k_t/k_n$. Keep the footprint fixed. Let $\mathcal C$ be either all nonnegative measures on the permitted strip or those with at most $N$ sites. Write $K_{\mathcal C}(r)$ for the minimum normal budget at the specified stress. Define $J_{\mathcal C}$ by buying only averaged slip work with matrix $R_0$, at minimum total weight in the same class. This auxiliary problem removes the normal springs but keeps contact. Infeasibility has cost $+\infty$.

**Theorem 10 (exchange of normal and tangential stiffness).** For any prescribed target and $0<r<s$,

$$
 \frac{r}{s}K_{\mathcal C}(r)\le K_{\mathcal C}(s)\le K_{\mathcal C}(r),
 \qquad
 \lim_{r\to\infty} r K_{\mathcal C}(r)=J_{\mathcal C}.
 \tag{15aa}
$$

The result includes finite counts with movable sites, without an assumption on the critical modes. A finite nonzero shear-only price gives the exact leading normal budget $J_{\mathcal C}/r$. Appendix Z.7 gives a convergent series for the two prices at arbitrary stress using finite polynomial problems.

For unrestricted placement define $\mathcal L$ by the constraint $\mathcal A s=0$ everywhere on the permitted strip, in addition to contact. Let $K_{\mathcal L}$ be the least normal budget needed on these fields alone, retaining their membrane energy. Define the stress

$$
 \sigma_s=\inf_{(u,v)\in\mathcal L,\ G[u]>0}
 \frac{B[u]+M[v]}{G[u]} .
 \tag{15ab}
$$

At a strict target on the strip, meaning that some finite design stabilizes a higher stress at a finite positive ratio, one has

$$
 \lim_{r\to\infty}K_{\rm strip}(r)=K_{\mathcal L},
 \qquad
 K_{\mathcal L}>0\ \Longleftrightarrow\ \sigma_\star>\sigma_s .
 \tag{15ac}
$$

Below $\sigma_s$ the shear-only price is finite. Above it a positive normal budget remains necessary even for arbitrarily strong shear. At equality the limiting normal budget is zero under the strict-target hypothesis. Equation (15aa) still applies there, including an infinite scaled limit. The constraint in (15ab) is on the averaged slip, so the footprint matters. A vanishing fraction of normal stiffness spread over the strip can enforce this constraint in the limit. That argument does not preserve a fixed number of sites.

**A minimum count for shear transfer.** Suppose the free fundamental is as in Section 3.1 and $e>0$. For $d=\sigma_\star-\sigma_0>0$ and any finite $r$,

$$
 K_{\le2}(r)\ge\frac{Ld}{4(\Delta_0^2+\Sigma_0^2)},
 \qquad J_{\le2}=+\infty .
 \tag{15ad}
$$

In contrast, three distinct longitudinal phases on any one permitted level, each with positive shear stiffness, raise the free buckling stress strictly. Thus for all sufficiently small fixed positive increments $0<J_{\le3}<\infty$ and $K_{\le3}(r)\sim J_{\le3}/r$. Three is the minimum count for a strict gain from shear alone in this setting. This does not assert optimality of a particular three-bolt pattern for combined restraint.

For three equal weights at phases $0,2\pi/3,4\pi/3$ on the midpoint level, take $R_0=\operatorname{diag}(s_x,s_y)$. Denote the shear-only cost for that pattern by $J_\triangle$. In the notation of (15a), now evaluated at the midpoint,

$$
 \lim_{d\downarrow0}\frac{J_\triangle}{Ld}
 =\frac{2}{\min(s_x X^2,s_y V^2)} .
 \tag{15ae}
$$

The coefficient is optimal among shear-only patterns confined to the midpoint level. Appendix Z.8 gives the count obstruction for any number of unstable free modes and proves the three-site result. The asymptotic in (15ae) concerns onset. The limit in (15aa) holds at fixed stress.


For the two examples of Table 1 with $R_0=I$, $e=t/2$ and $h=c=2$ mm, the lower coefficients of $d$ in (15ad) are approximately 0.541246 and 0.546215 mm. The corresponding limits of $J_\triangle/d$ are approximately $1.66415\times10^7$ and $2.38618\times10^7$ mm. Combining the two bounds gives a sufficient comparison. If $r>8(\Delta_0^2+\Sigma_0^2)/\min(s_x X^2,s_y V^2)$ for diagonal $R_0$, the three-site pattern with normal and shear work costs strictly less than any two-site design for sufficiently small positive $d$, since $K_{\le3}(r)\le J_\triangle/r$ and the latter budget is feasible on the specified triple. This conservative inequality is not a calibrated transition or a requirement for three bolts in a fabricated joint.


**Exact test for a prescribed pattern at arbitrary stress.** The coefficient in (15aa) can itself be computed spectrally for fixed site probabilities $q_0$. Let $m$ be the number of negative directions of the bare target form, counted with multiplicity after removing rigid motions. Appendix Z.9 forms the difference $Z$ of the unstable and stable compliance matrices, with free neutral observations projected out. For $m>0$ order its positive eigenvalues from largest to smallest. The shear-only price for this pattern is

$$
 J(q_0)=
 \begin{cases}
 1/\lambda_m(Z),& Z\text{ has }m\text{ positive eigenvalues},\\
 +\infty,&\text{otherwise}.
 \end{cases}
 \tag{15af}
$$

If $m=0$ the cost is zero. For $N$ bolts the matrix has size at most $2(N-1)$ and includes the response of the complete stable spectrum. This evaluates the shear-only price of the given layout. The combined finite-ratio problem still requires the unilateral constraint.


### 8.15 A spectral price for opening and shear together

The shear-only eigenvalue formula (15af) permits a constant opening repair at no cost. A normal spring charges for that repair. We now retain the affine opening, the relative membrane translation and every free mode at the target. The pressure can act on the full overlap, including the region outside the installation strip.

Let $q_0$ be a probability of sites and $k$ the total normal stiffness. Use the unit observation $D u=(g,R^{1/2}\mathcal A s)$ in $L^2(q_0)$ and the full gap observation $Cu=g$ on the closed overlap $\Omega_c$. Here $u$ includes both bending and membrane fields. Split the bare target work $B+M-\sigma_\star G$ as $-|x|^2+\|y\|^2$ in normalized negative and positive coordinates. Write $z$ for the entire zero block after removing common gauges. Denote the restrictions of either observation by subscripts $-,+,0$. Let $m=\dim x$ and $\ell=\dim z$.

**Theorem 11 (combined restraint at prescribed stress).** Take any fixed positive semidefinite $R$, including zero. For a vector of connector forces per unit site probability $h$ in the observation metric and a nonnegative finite pressure measure $p$ on $\Omega_c$, put

$$
 b_i=D_i^*h-C_i^*p,\qquad i=-,0,+ .
 \tag{15ag}
$$

If $m=0$ no purchase is required. Otherwise the minimum total normal stiffness $K(q_0)$ for this pattern is given by

$$
 \boxed{\frac1{K(q_0)}=
 \min_{|a|=1}\,
 \max_{\substack{\|h\|_{L^2(q_0)}\le1,\ p\ge0\\b_0=0}}
 \left[(a\cdot b_-)_+^2-\|b_+\|^2\right].}
 \tag{15ah}
$$

Here $v_+=\max(v,0)$ for a scalar and $1/\infty=0$. A zero score means that no finite stiffness suffices. The balance $b_0=0$ includes force and moment balance in the relative affine gap and all neutral modes at a crossing. The two signs of $a$ must be tested separately. No assumption on the number of unstable modes, the contact set, longitudinal symmetry or distance from onset is needed. The formula applies at $e=t/2$ and to discrete, continuous and mixed patterns.

Write $\Lambda(q_0)$ for (15ah). Optimization over any nonempty weakly compact class $\mathcal Q$ of site probabilities gives

$$
 \frac1{K^\star_{\mathcal Q}}=\max_{q_0\in\mathcal Q}\Lambda(q_0).
 \tag{15ai}
$$

The same pattern must work for every direction. In particular the least feasible count at a target above free buckling is the first $N$ with positive maximum over probabilities on at most $N$ sites, or infinity if none exists. Comparing the maximum on the strip with the score of the uniform pair tests the pair whenever the unrestricted cost is finite.

**Controlling the pressure approximation.** Restrict $p$ to at most $n\ell$ freely located atoms and call the resulting score $\Lambda_n$. Let $c_+(z)$ denote the positive-block Riesz vector of gap evaluation at a contact point $z$, and $M_+=\max_{\Omega_c}\|c_+(z)\|$. Then

$$
 0\le\Lambda(q_0)-\Lambda_n(q_0)\le M_+^2/n .
 \tag{15aj}
$$

The same error bound holds after optimizing the placement. Appendix Z.11 improves it to order $n^{-1-\alpha}$ for each fixed $0<\alpha<1$ on the plates, using more pressure points per stage. These points represent reactions. They do not increase the number of bolts. The positive-block compliance in these formulas includes the complete stable spectrum. Appendix Z.12 separates its approximation error from the pressure error.

**General form.** For a closed convex cone of admissible fields the same free split gives a complementary test. Replace the pressure action by any continuous functional nonnegative on the cone, and require $b_-=a$ and $b_0=0$ for each unit direction. The minimum budget is

$$
 K(q_0)=\sup_{|a|=1}\,
 \inf_{\substack{h\in\mathcal O,\ l\in\mathcal K^*\\
 b_-=a,\ b_0=0,\ \|b_+\|\le1}}
 \frac{\|h\|^2}{1-\|b_+\|^2}.
 \tag{15ak}
$$

Here $\mathcal O$ is the observation space, $l$ belongs to the dual cone $\mathcal K^*$ and $b_i=D_i^*h-l_i$. An empty infimum or positive numerator over zero costs infinity, and $0/0$ costs zero. Appendix Z.13 proves the formula for $m>0$ with bounded linear observations, a finite negative block and a gapped positive block. This version allows multiple contact interfaces without assuming a common opening motion. It remains a variational formula.


**Sharing a budget among fixed sites.** For $N$ prescribed sites the force formulation also eliminates the unknown stiffness fractions. Choose one certificate of the two balance equations in (15ak) for each unit direction, now using the unweighted site observations. Write $f_i(a)$ for the corresponding vector force at site $i$ and $c_i(a)=|f_i(a)|^2/(1-\|b_+(a)\|^2)$. Appendix Z.14 specifies the zero conventions. For a bounded family of such vectors let $\bar c$ maximize $\sum_i\sqrt{c_i}$ on their closed convex hull. Then

$$
 K_{\rm sites}=\inf_{\rm families}\left(\sum_i\sqrt{\bar c_i}\right)^2,
 \qquad
 q_i^\star=\frac{\sqrt{\bar c_i}}{\sum_j\sqrt{\bar c_j}} .
 \tag{15al}
$$

The fractions apply to a minimizing family of positive finite cost. The hull combines competing directions before the square root is taken. This result concerns stiffness fractions at fixed sites, distinct from the large-count fractions of (15g).


### 8.16 Locating a finite number of bolts

For a fixed number of bolts, which regions can contain an optimal layout? The question differs from choosing the highest peaks of a single mode. One pattern must restrain every admissible field, including competitors with different contact regions. We give a global location test and then a convergent construction of the optimal coordinates.

**Theorem 12 (site selection and recovery).** Keep (2a), the full contact constraint and fixed prescribed stress. Allow at most $N\ge1$ sites, independent nonnegative weights, a fixed positive semidefinite $R$ and any finite offset. Write $\mathcal D_N=\mathcal P^N$ for the space of ordered site lists. Coincidences and unused slots are permitted. Assume first that the target is above free buckling. For every complete admissible field with $d_u=\sigma_\star G[u]-B[u]-M[u]>0$ form the function

$$
 f_u(s)=\frac{g_u(s)^2+|\mathcal A s_u(s)|_R^2}{d_u},
 \qquad s\in\mathcal P .
 \tag{15am}
$$

Here $s$ is a site and $s_u$ is the slip field. Let $\mathcal F_N$ consist of convex combinations of at most $N$ such functions. A prescribed list $S=(s_1,\ldots,s_N)$ admits some common stiffness allocation of total budget $k>0$ if and only if

$$
 \boxed{\text{for every }F\in\mathcal F_N,\qquad
 S\cap\{s:F(s)\ge1/k\}\ne\varnothing .}
 \tag{15an}
$$

In this intersection $S$ denotes the set of its entries. In particular the exact fixed-count cost satisfies

$$
 \frac1{K_N}=\max_{S\in\mathcal D_N}
 \inf_{F\in\mathcal F_N}\max_{1\le i\le N} F(s_i).
 \tag{15ao}
$$

The cap of $N$ applies to each adverse mixture, independently of the dimension of the unstable space. The layout must pass all mixtures. The maximizing distribution of forces in (15ah) is not required for this test. Appendix Z.15 gives a finite exclusion certificate for any compact region of layout space containing no feasible list.

**Locating the solutions.** Fix a budget $k$ and write $q$ for a probability on the sites. Let $\sigma(q,k)$ be the minimum quotient of elastic and connector work by $G$ on the contact cone. Let $\sigma_j(q,k)$ restrict the fields to nested polynomial spaces as in Z.16. The entire continuous contact inequality is enforced in each space. Denote by $S_N(k)$ and $S_{N,j}(k)$ the respective maxima over positions and fractions. Then for every $q$ and also for the two maxima,

$$
 \boxed{
 \frac{\sigma_j(q,k)}
 {1+(\sqrt{k}\,\tau_j+\sqrt{\sigma_j(q,k)}\,\eta_j)^2}
 \le \sigma(q,k)\le \sigma_j(q,k) .}
 \tag{15ap}
$$

The two tails $\tau_j,\eta_j$ in Z.16 tend to zero independently of the layout. The estimate is uniform on bounded budget intervals. It includes changes of governing mode, coincident sites and zero weights. It requires neither a simple eigenvalue nor a strict stability margin.

For example, let $B$ be any closed box of candidate positions, allowing all fractions, and $U_j(B,k)$ its maximum restricted stress at order $j$. If $U_j(B,k)$ is smaller than the lower bound in (15ap) evaluated at $S_{N,j}(k)$, no globally optimal layout at budget $k$ lies in $B$. Refinement recovers the complete set of stress-maximizing positions. For a prescribed attainable stress use the least budget satisfying $S_N(k)\ge\sigma_\star$. Appendix Z.17 gives a convergent coordinate series and treats ties and threshold equality. The result is an analytical limit of finite polynomial problems. It does not require a conjecture about rows or equal spacing.

**An explicit alternative.** Appendix Z.18 gives a second enclosure using trigonometric and piecewise polynomial fields, with all error constants expressed in the geometry, material, footprint and stiffness ratios. For each fixed $N$ and bounded budget the resulting upper and lower stress bounds differ by $O(j^{-1/2})$ or less. This concerns the approximation order $j$, independently of the physical number of sites. The coordinate series in Z.17 is exact as a nested limit. Without separation between competing optima, a small stress error need not imply a small error in an individual bolt coordinate.


**Corollary (two bolts on reflected levels).** There is a direct exclusion test independent of the magnitude of shear stiffness. Use the free fundamental of Section 3 and two sites at $y$ and $o-y$, $0<y\le o/2$, with arbitrary longitudinal separation and arbitrary relative weights. Put $p=|F(y)|/\Delta_0$, $s=\Sigma(y)/\Sigma_0$ and $d=\sigma_\star-\sigma_0>0$. Then

$$
 K_{\rm refl}(y)\ \ge\
 \frac{Ld}{\Delta_0^2\,\max\{1-s^2,(1-p)^2\}} .
 \tag{15aq}
$$

This holds at every such stress, with infinity allowed. A relative membrane translation cancels both slips on a phase-dependent trial (Appendix Z.19). For one bolt on each extreme cut in the two examples of Table 1, comparison with the equal antipodal midpoint pair gives

$$
 \liminf_{d\downarrow0}
 \frac{K_{\rm refl}(\epsilon)}{K_{\rm mid}}
 \ \ge\ \frac{1}{(1+\chi)\max\{1-s^2,(1-p)^2\}}
 \ >\
 \begin{cases}
 3.99313 & (20,5),\\
 3.97294 & (40,10),
 \end{cases}
 \tag{15ar}
$$

where $\chi=(\Delta_0/\Sigma_0)^2$. The comparison applies also at $e=t/2$. The denominator is the cost of a specified feasible pair of sites, so comparison with the best two sites can only strengthen exclusion. The bound concerns two individual bolts. Continuous rows at the same cuts act at every longitudinal phase, as required by Theorem 8.


### 8.17 How many bolts recover the continuous slope?

A design can match the leading stiffness at onset and still have a positive excess at every small fixed load increment. Let $N_s$ be the least count for which $K_N/K_\infty\to1$ as $d\downarrow0$, with freely chosen positions and nonnegative weights. Here $K_\infty$ is the unrestricted continuous price at the same stress and shear ratios. This count differs from the minimum count for any improvement by shear alone in Section 8.14.

**Theorem 13 (four or six at onset).** Keep the isolated free fundamental, geometry and fixed observation of Theorem 8. Take $R=\operatorname{diag}(r_x,r_y)$ with $r_x,r_y\ge0$, including zero. Define $f=\Delta_\epsilon$, $S=\Sigma_\epsilon$ and use (15a) at the positive cut. Write

$$
 \begin{aligned}
 d_a&=f^2+r_yY^2-r_xX^2,\\
 d_b&=S^2+r_yV^2-r_xU^2,\\
 c_{ab}&=fS+r_yYV-r_xXU .
 \end{aligned}\tag{15as}
$$

Let $E_\parallel$ be the minimum normalized free work of two aligned antipodal pairs of equal weights on the cuts. Appendix Z.21 expresses it in the same three scalar variables as the continuous free work $E_*$, including the mixed branch. Then

$$
 \boxed{
 N_s=\begin{cases}
 4,& c_{ab}=0\ \text{or}\ E_\parallel=E_*,\\
 6,&\text{otherwise}.
 \end{cases}}
 \tag{15at}
$$

When $c_{ab}=0$, rotate one antipodal pair through a quarter period relative to the other. When $E_\parallel=E_*$ the aligned pairs suffice. In all cases two regular triples of equal weights, one on each cut, suffice. Five can never be the least count for this criterion. Every limiting design that recovers the slope has half its stiffness at each cut and zero first angular moment on each. This statement concerns the leading cost and permits moving sites as the load changes.

On the equal-amplitude branch $D\le D_-$ of (15t), including its boundary, the aligned test has the closed form

$$
 E_\parallel=E_*
 \ \Longleftrightarrow\
 d_a=0\quad\text{and}\quad
 \rho^2\Sigma_0^2+\min(r_xU^2,S^2+r_yV^2)\ge A_1 .
 \tag{15au}
$$

On the opposite branch $D\ge D_+$ exchange $d_a$ for $d_b$ and use the inequality in (Z.42). The proof covers the intervening mixed regime without selecting a wave phase in advance.

**All ratios for the two reference geometries.** For the point opening, $e=t/2$ and $h=c=2$ mm, the following simpler criterion holds for both examples at every nonnegative pair of shear ratios,

$$
 N_s=4\quad\Longleftrightarrow\quad
 c_{ab}=0\quad\text{or}\quad
 \left[d_a=0,\,
 \rho^2\Sigma_0^2+\min(r_xU^2,S^2+r_yV^2)\ge A_1\right].
 \tag{15av}
$$

In particular for isotropic shear $r_x=r_y=r$, precisely two ratios give four. They are

$$
 r_{\parallel}=\frac{f^2}{X^2-Y^2},
 \qquad r_{\perp}=\frac{fS}{XU-YV}.
 \tag{15aw}
$$

The two values are approximately $(0.52155452,63414.89803)$ for the 20 mm overlap and $(1.47486742,62687.65340)$ for 40 mm. Equality is at the exact ratios, not at their rounded values. At $r=1$ both examples need six to recover the continuous slope. The large second ratio is a mathematical cancellation, with no calibration to a fastener. The count can change at an isolated ratio even though the optimal leading cost varies continuously. These results do not imply that fewer bolts give inadequate strength for a specified finite design budget.

**Exact cost at positive increment.** For the same point opening and fixed rectangular slip average, take any target above free buckling that is strictly attainable on the strip in the sense of Section 8.8. Then

$$
 \boxed{K_N(\sigma_\star)>K_\infty(\sigma_\star)
       \qquad\text{for every finite }N .}
 \tag{15ax}
$$

Here take a positive diagonal shear matrix or the scalar model. No isolated fundamental or positive normal share is required for (15ax). Appendix Z.22 proves the strict inequality even when the leading inverse-cube coefficient vanishes. Thus for the counts in (15at) the ratio tends to one at onset while remaining strictly greater than one at each fixed strict target. The proof gives no universal rate in the zero-coefficient case.


## 9. Discussion and conclusions

Two operations account for the stiffness loss. A continuous row restrains a smooth opening, so a regular grid integrates its work very accurately. Releasing the plate between the sites permits short waves. Their compliance decays as the inverse cube of wave number. The force estimate and the moment bound show why irregular placement cannot eliminate this contribution, even with individually adjustable stiffnesses.

The two cancellations in Theorem 13 affect the leading budget at onset. Neither removes the finite-count penalty at a fixed positive increment. Theorem 12 permits exclusion of whole regions of the installation domain at a fixed count. Its uniform bounds control the stress attained by the selected pattern. Theorem 11 shows why the shear-only eigenvalue count is insufficient for combined restraint. The contact reaction can change with the tested mode direction, while the purchased distribution must remain fixed. The count obstruction in Theorem 10 comes from relative membrane translation. It concerns individual sites, whereas Theorem 8 concerns continuous rows. Theorem 9 bounds the gain from shear by the membrane cost of cancelling slip. The example in Z.5 shows that positive shear alone cannot guarantee all-load optimality of the cuts. Theorem 8 separates selection of the two rows from selection of the wave. The same rows minimize the continuous cost near onset even when both free amplitude components are required. The best discrete design assigns half the sites to each row in the limit. The leading stiffness penalty depends on the square of the continuous budget. This dependence makes the contact problem important even after the optimal row locations have been found. A good estimate of total stiffness can still be too inaccurate to resolve the discretization loss.

For a specified count, the first decision is whether all springs must be identical and all sites must be used. The parity effect requires both restrictions. The second decision is whether the pitch is small enough for the asymptote to be informative. The finite-grid comparison shows why a design close to its stiffness limit requires the full stability check. The law concerns a fixed positive clearance. Moving a row towards a free edge on the scale of the pitch changes the short-wave problem.

The distinction between a point opening and an averaged slip matters. A normal point force can excite short waves without changing the sum of the plate slopes. The shear work still alters the continuous critical field and the value of an additional unit of stiffness. With a fixed tangential footprint, (15c) gives a test for deciding whether the scalar coefficient is accurate enough. Shrinking the footprint with pitch, averaging the opening as well or changing the initial stress with the design requires a separate analysis.

For two prescribed reflected rows, (15e) gives the fixed-target coefficient even if the controlling mode changes. On a wider permitted set, (15f) uses a common weighting of the critical fields and allows a small corrective purchase on previously unused levels. A finite set of allowed rows and an optimum with finitely many occupied rows are different hypotheses. The former guarantees the latter. For a distributed optimum the corresponding weight in the count density is the cube root of the normal fraction. Equations (15i) and (15j) show why even a small amount of area stiffness can dominate the asymptotic loss if it carries normal work. They leave open whether area stiffness occurs for the reference pairs at higher stress.

Theorem 7 quantifies how much stiffness must leave a proposed set of rows. Its local test requires strict feasibility on the cuts, whereas the fraction test requires strict feasibility only on the strip. Theorem 6 separates detection of interior stiffness from detection of a change in the count exponent. One positive moment can exclude the extreme pair. Establishing a positive area contribution at an arbitrary target requires further information about the entire measure. The rectangular averaging law permits recovery of the shear part even on a closed contact region.

The two load certificates establish continuous placement in most of the attainable increment for the stated geometries. They leave a narrow terminal interval in each example. Other geometries can lose extreme-row optimality (Appendix R). A change of row locations alone need not change the exponent (Appendix S). The two certificates and the identical-spring comparison concern the separated problem. They do not certify the same stress ranges or parity effects with face slip. Predicting the resistance of a fabricated joint would require its load path, footprint, slip and force law, together with imperfections. The present results quantify an elastic stiffness requirement within the stated model.

## Data and code availability

The [Supplement](supplement.md) contains the detailed proofs and numerical diagnostics. The [grid intervals](../../verification/analytical_validation/paper1_checks/intervals.txt), [cell bounds](../../verification/analytical_validation/pair_certificate_results.txt) and [verification protocol](../../verification/analytical_validation/paper1_checks/README.md) specify the computational evidence. The [reproduction guide](README.md) maps each result to its assumptions and checks. The [shear check](../../verification/analytical_validation/shear_penalty_certificate.py) verifies the two onset comparisons and error thresholds in Section 8.7. The [allocation check](../../verification/analytical_validation/critical_rows_certificate.py) tests the algebraic examples in Appendix W.8. The [area check](../../verification/analytical_validation/area_shear_certificate.py) verifies the allocation algebra and moment identities used in Appendix X. The support checks reproduce (15l), the polynomial averaging inverse and finite moment examples of Appendix Y. No experimental observations enter the calculations.

## References

1. K. J. R. Rasmussen, M. Khezri, B. W. Schafer and H. Zhang. The mechanics of built-up cold-formed steel members. *Thin-Walled Structures* **154** (2020), 106756. [DOI](https://doi.org/10.1016/j.tws.2020.106756)

2. C. Basaglia, D. Camotim and R. Gonçalves. GBT-based buckling analysis of cold-formed steel built-up section columns. *Thin-Walled Structures* **215** (2025), 113509. [DOI](https://doi.org/10.1016/j.tws.2025.113509)

3. M. Abbasi, K. J. R. Rasmussen, M. Khezri and B. W. Schafer. Experimental investigation of the sectional buckling of built-up cold-formed steel columns. *Journal of Constructional Steel Research* **203** (2023), 107803. [DOI](https://doi.org/10.1016/j.jcsr.2023.107803)

4. J. M. Figueiredo, F. M. F. Simões and A. Pinto da Costa. Unilateral buckling of thin plates by complementarity eigenvalue analyses. *Thin-Walled Structures* **205** (2024), 112387. [DOI](https://doi.org/10.1016/j.tws.2024.112387)

5. T. Gustafsson, R. Stenberg and J. Videman. A stabilised finite element method for the plate obstacle problem. *BIT Numerical Mathematics* **59** (2019), 97–124. [DOI](https://doi.org/10.1007/s10543-018-0728-7)

6. S. C. Brenner, L. Y. Sung and K. Wang. Additive Schwarz preconditioners for C$^0$ interior penalty methods for the obstacle problem of clamped Kirchhoff plates. *Numerical Methods for Partial Differential Equations* **38** (2022), 102–117. [DOI](https://doi.org/10.1002/num.22834)

7. Y. Hu, M. Khezri and K. J. R. Rasmussen. Optimal positioning of internal point-supports in Levy-type plates for buckling load maximisation. *Thin-Walled Structures* **157** (2020), 106940. [DOI](https://doi.org/10.1016/j.tws.2020.106940)

8. J. Tenenbaum and M. Eisenberger. Analytic solution for buckling of rectangular isotropic plates with internal point supports. *Thin-Walled Structures* **163** (2021), 107640. [DOI](https://doi.org/10.1016/j.tws.2021.107640)

9. D. Wang and M. I. Friswell. Support position optimization with minimum stiffness for plate structures including support mass. *Journal of Sound and Vibration* **499** (2021), 116003. [DOI](https://doi.org/10.1016/j.jsv.2021.116003)

10. D. Rayneau-Kirkhope, R. Farr, K. Ding and Y. Mao. Bifurcations in the optimal elastic foundation for a buckling column. [arXiv:1010.5360](https://arxiv.org/abs/1010.5360) (2010). [DOI](https://doi.org/10.1016/j.physleta.2010.10.054)

11. G. Alberti, G. Buttazzo, S. Guarino Lo Bianco and É. Oudet. Optimal reinforcing networks for elastic membranes. *Networks and Heterogeneous Media* **14** (2019), 589–615. [DOI](https://doi.org/10.3934/nhm.2019023)

12. G. Buttazzo and F. P. Maiale. Optimal one-dimensional structures for the principal eigenvalue of two-dimensional domains. *Nonlinear Analysis* **191** (2020), 111627. [DOI](https://doi.org/10.1016/j.na.2019.111627)

13. A. Lemenant and M. R. Pakzad. The biharmonic optimal support problem. arXiv:2404.00689 (2024). [DOI](https://doi.org/10.48550/arXiv.2404.00689)

14. L. N. Trefethen and J. A. C. Weideman. The exponentially convergent trapezoidal rule. *SIAM Review* **56** (2014), 385–458. [DOI](https://doi.org/10.1137/130932132)

15. K. Yu. Osipenko. On $n$-widths, optimal quadrature formulas, and optimal recovery of functions analytic in a strip. *Russian Academy of Sciences. Izvestiya Mathematics* **45** (1995), 55–78. [DOI](https://doi.org/10.1070/IM1995v045n01ABEH001635)

16. K. Shadimetov, A. Hayotov and B. Abdikayimov. On an optimal quadrature formula in a Hilbert space of periodic functions. *Algorithms* **15** (2022), 344. [DOI](https://doi.org/10.3390/a15100344)

17. A. Hinrichs, D. Krieg, E. Novak and J. Vybíral. Lower bounds for integration and recovery in $L_2$. *Journal of Complexity* **72** (2022), 101662. [DOI](https://doi.org/10.1016/j.jco.2022.101662)

18. A. Hinrichs, D. Krieg, E. Novak and J. Vybíral. Lower bounds for the error of quadrature formulas for Hilbert spaces. *Journal of Complexity* **65** (2021), 101544. [DOI](https://doi.org/10.1016/j.jco.2020.101544)
