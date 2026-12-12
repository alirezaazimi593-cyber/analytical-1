# From full plate fields to a graph design and a sharp multicomponent count law

This is a constructive bilateral family for [G1–G9](GENERAL_SPECTRAL_CONTROL.md). It realizes a positive area optimum at strictly interior ports and permits arbitrarily many components. The tailored prestress and zero Poisson ratio below distinguish it from the two overlapping sheets with uniform prestress and Signorini contact. In particular it supplies no area-onset value for that benchmark.

For arbitrary H1 graphs see §10 below. [Uniform graph plates H12–H17](UNIFORM_GRAPH_PLATES.md) give a uniform-compression family and a second family with independently prescribed Poisson ratios.

## 1. Full-domain family and exact inverse design

There are $m\ge2$ periodic Kirchhoff–Love sheets on $\mathbb T_L\times(0,b)$, both longitudinal edges free. Let $q=2\pi/L$, $P=\mathbb T_L\times[e,b-e]$, $0<e<b/2$, $A=|P|$. Displacements $w_i$ are periodic $H^2$ fields modulo the common transverse affine field. Keep every relative affine field. Each edge $h=ij$ of a connected simple graph permits a bilateral spring at any $z\in P$ with observation $w_i(z)-w_j(z)$. Count one installation per edge and position. Let $b_h$ be its oriented incidence column. All costs are scalar normal stiffness and there is no half factor.

Fix $D_i>0$, $\nu_i=0$ and a prescribed longitudinal membrane resultant at unit load factor
$$
 n_i(y)=D_iq^2-q^{-2}d_i\,1_{[e,b-e]}(y),\qquad
 -3D_iq^4<d_i<D_iq^4 .
$$
It is independent of the connectors, with no transverse shear traction required by the step in axial stress. The target is load factor one, with
$$
 Q[w]=\sum_i \int\{D_i|D^2w_i|^2-n_i(y)|w_{i,x}|^2\}.
$$
Thus $d_i$ has units N/mm³. Assume $\sum_i d_i>0$ and at least one $d_i<0$. These conditions describe a family of inputs at the specified target. Changing the load on one fixed member need not preserve this representation.

Write $\mathcal L(k)=\sum_h k_h b_h b_h^T$. The exact continuous optimum is
$$
 \boxed{\frac{K}{A}=
 \min_{k\ge0}\{\sum_h k_h:\operatorname{diag}d+\mathcal L(k)\succeq0\}
 =\max_{a_i\ge0,\ |a_i-a_j|\le1\ (ij\in E)}
 -\sum_i d_i a_i^2 .} \tag{H1}
$$
The optimal densities $k_h$ are per unit area. For necessity test $w_i=c_i\cos qx$ and $c_i\sin qx$ and add the energies. The coefficient of $c_i^2$ is $A d_i$ and only the total masses of the competing edge measures enter. For sufficiency install the constant densities on $P$. At frequency zero all terms are nonnegative. For $|\ell|\ge2$ the term $(\ell q)^2(D_i(\ell q)^2-n_i)$ is strictly positive. In the fundamental harmonic the energy is the transverse derivative energy
$\sum_i D_i\int(|w_{i,yy}|^2+2q^2|w_{i,y}|^2)$ plus the matrix form on $P$. No edge constraint on the tests was imposed. The constant transverse carrier satisfies both natural free-edge conditions at $\nu=0$. Large common edge density is strictly feasible since the connected Laplacian controls the complement of constants and $\sum d_i>0$. This also controls every relative mean affine motion. By compactness a strict matrix gives strict full-field stability modulo the gauge, so the example lies inside the attainable interval.

For the dual in H1 apply G2 to the finite demand $-\operatorname{diag}d$. A list gives vectors $v_i$ at the vertices with $|v_i-v_j|\le1$ on edges. Replacing each by $a_i=|v_i|$ leaves the objective invariant and decreases distances. Conversely scalar nonnegative lists of length one are allowed. A maximizer exists: connectedness bounds deviations from the minimum by $m-1$, and the negative leading coefficient $-\sum d_i$ bounds the common translation. This proof also works for a general nonnegative transverse profile multiplying $d_i$ in the fundamental potential, replacing $A$ by its integral, if the higher-frequency screen remains strict and the layout uses the same profile.

**Finite algebraic evaluation.** Enumerate faces by choosing active equalities from $a_i=0$, $a_i-a_j=\pm1$. On each nonempty affine hull $a=a_0+Zt$ solve the linear stationarity equations $Z^T\operatorname{diag}(d)(a_0+Zt)=0$ and retain a solution satisfying all inequalities if one exists. Singular solution families have constant objective by the quadratic identity. A maximizer lies in the relative interior of one such face. Taking the largest retained value gives H1 with finite linear algebra and linear feasibility alone. Primal weights can be found by the flow conditions below when $a>0$.

## 2. When is the optimal distribution forced to occupy area?

Fix a maximizing $a$ in H1. Orient edges with $a_i-a_j=1$ from high to low and ignore unsaturated edges. Every optimal measure is supported on saturated edges and obeys the vector measure equation
$$
 \boxed{\sum_{h\ {\rm saturated}} b_h\,d\mu_h
 =-\operatorname{diag}(d)a\,dz\quad\text{on }P.} \tag{H2}
$$
Indeed the two carrier tests for $c=a$ have nonnegative energies summing to zero at equality, and every charged edge must saturate. Polarize each zero field with an arbitrary field. The fundamental derivative terms integrate out by periodicity. Using a common smooth vector test multiplied respectively by cosine and sine and adding gives H2, including the boundary of $P$. In particular multiplying by $a^T$ forces
$$
 \sum_h d\mu_h=(K/A)\,dz .
$$
Positivity excludes every singular component, even with cycles. This gives an explicit family in which a nonzero area part is unavoidable.

For $a_i>0$ constant densities solving H2 are sufficient: the matrix $M=\operatorname{diag}d+\mathcal L(k)$ has $Ma=0$ and
$$
 c^TMc=\sum_{ij} k_{ij}a_i a_j(c_i/a_i-c_j/a_j)^2 .
$$
This follows by expansion. If the saturated graph is a tree, the flow is unique even among measures. Removing an oriented edge, let $S_h$ be the side containing its high endpoint. Summing H2 on that side gives
$$
 k_h=-\sum_{i\in S_h} d_i a_i .
$$
Conversely choose any tree with unit differences on edges, a positive $a$ and positive densities $k_h$. Set $d_i=-(\mathcal L(k)a)_i/a_i$. Then $\sum d_i=\sum_{ij} k_{ij}(a_i-a_j)^2/(a_i a_j)>0$. Rescale the densities down to satisfy the membrane screen. The matrix identity and the matching dual prove optimality. For a graph consisting of this tree, the only zero modes modulo common gauges are $a\cos qx,a\sin qx$: the mean relative affine fields are controlled on $P$, all higher frequencies are positive and the edge identity is connected. A coercive complementary gap follows from compact perturbation of bending with finite affine kernel. The optimal measure is unique and no finite design attains its cost.

## 3. A sharp constant for every positive tree in §2

In §§3–6 use the tree itself as the whole dictionary, positive $a,k$ as above and fixed inputs before $N\to\infty$. Write $B_0=[b_h]$, $D=\operatorname{diag}(D_i)$ and
$$
 T=B_0^T D^{-1}B_0\succ0.
$$
The positivity follows by leaf removal. On the unit square torus choose positive atomic lists $\nu_h$ of masses $k_h$ with total count $j$ over edge types. For a vector of their Fourier coefficients define
$$
 E_T(\nu)=\sum_{n\in\mathbb Z^2\setminus0}
 \frac{\widehat\nu(n)^*T\widehat\nu(n)}{(2\pi |n|)^4},
 \qquad Q_T(k)=\inf_{j,\nu} j^2 E_T(\nu).
$$
In particular negative off-diagonal entries are allowed. The result is
$$
 \boxed{\lim_{N\to\infty} N^2(K_N-K)=A^3 Q_T(k).} \tag{H3}
$$
The normalized count distribution ignoring edge labels converges to $dz/A$ for every sequence attaining H3. The dimensions are $A^3 k_h^2/D_i$ in N/mm. For a single edge the constant reduces to $\mathcal Q_2 k_h^2(D_1^{-1}+D_2^{-1})$. General $T$ requires a coupled cell problem, for which §4 gives a convergent series. Section 7 evaluates an infinite class explicitly.

## 4. Matching clamped cells and an exact series

On a unit open square use clamped vector tests $v_i\in H^2_0$ with norm squared $\sum D_i\|D^2v_i\|_2^2$. Let $A_j^T$ be the infimum squared dual norm of $B_0(\omega-k\,dz)$ over positive edge lists of total count at most $j$ with free masses. The squared norm equals the sum of scalar clamped squared dual norms of the components of $T^{1/2}(\omega-k\,dz)$ by scalar Riesz representation. On a square of side $l$ it scales as $l^6$. One has
$$
 \lim j^2 A_j^T=Q_T(k),\qquad
 0<\lambda_{\min}(T)\mathcal Q_2(\sum_h k_h^{2/3})^3
 \le Q_T(k)\le\lambda_{\max}(T)\mathcal Q_2(\sum_h k_h^{2/3})^3 . \tag{H4}
$$
The bounds use the scalar periodic minimum on each edge and minimize $\sum k_h^2/\alpha_h^2$ over count fractions. For the upper bound repeat fixed nearly optimal patterns independently on each edge to approach those fractions. Only the scalar brackets in [P3](PLANAR_CUBATURE_CONSTANT.md) are needed for positivity and finiteness.

Here are details of the vector extension of [P2–P7](PLANAR_CUBATURE_CONSTANT.md). Repeated periodic lists on the square, tested by zero-extended clamped functions, give the upper limit. For the converse take near minimizers on a lower-limit subsequence. The residuals $u_j=j(\omega-k\,dz)$ have weak limits $u$ componentwise in the clamped dual by positive definiteness of $T$. For a common smooth interior cutoff $\chi$ in $[0,1]$, the periodic mean-free $T$-norm of $\chi(u_j-u)$ has limsup at most the clamped limsup norm of $u_j$. Indeed apply $T^{1/2}$ first, take maximizing unit vector tests and subtract their weak limit. Derivatives of the cutoff applied to the remainder cost $o(1)$ by compactness in $H^1$, and multiplication of its Hessian by $\chi$ does not increase its norm. The fixed limit terms vanish by weak convergence.

Take $\|1-\chi\|_2\le\eta^2$, approximate $\chi u$ by smooth densities $p$ within $\eta$ in the periodic mean-free vector dual, and retain $(1-\eta^2)\chi\omega$. Add, on edge $h$, density
$$
 k_h[1-(1-\eta^2)\chi]-(1-\eta^2)p_h/j.
$$
It is eventually positive and has $L^2$ norm $O(\eta^2)+o(1)$ at fixed choices. Replace it by positive centroid rules using at most $\eta j$ total extra sites split evenly. P4 gives vector norm cost $O(\eta)/j+o(1/j)$ since the number of edges is fixed. Each mass is $k_h+O(1/j)$ by testing $\chi$. Normalize separately: each mean-free error is already $O(1/j)$ by invertibility of $T$, so these factors change the error by $O(j^{-2})$. Multiply by the new count and then send $\eta$ to zero. This proves H4.

To evaluate the infimum without a continuous optimization oracle, set
$$
 L_m^T=\min_{0\le j<3m/2}\frac{m^2 A_j^T}{3-2j/m}.
$$
The partition proof of P6 applies verbatim to the direct sum of the vector test spaces: repetition preserves edge masses, cell squared errors add and the affine bound depends only on total count. Thus $L_m^T\le Q_T(k)$ and $L_m^T\to Q_T(k)$ by H4 and $x^2(3-2x)\le1$. Each fixed $A_j^T>0$ by an empty disk test in one component of the edge residual and the positive eigenvalue bound.

For the finite lower computations enumerate all edge labels of $j$ sites. Use P6's polynomial tests $p q_a$ and Gram matrix $G_0$ with $p=x^2(1-x)^2y^2(1-y)^2$. Use moment columns $h_h$ as in P6 with target integrals multiplied by $k_h$. The polynomial is $\sum_{h,l}T_{hl}h_h^T G_0^{-1}h_l$. Bound each nonnegative effective mass by $k_h\int p+\|D^2p\|_2\sqrt{(1+k^TTk)/\lambda_{\min}(T)}$ using the zero competitor and testing $p$ (the clamped dual norm of unit area is at most one). P6's boundary powers eliminate escaped effective masses separately on each edge. Nested spans and grid derivative bounds give convergent lower numbers. For upper numbers enumerate rational positions and rational fractions of each $k_h$. The square Fourier cutoff tail after radius $R$ is at most $4j^2\lambda_{\max}(T)\sum k_h^2/[(2\pi)^4R^2]$ in the scaled objective. With exact or convergently enclosed data and certified positive lower eigenvalue, dovetail these finite operations as in P7. If $l_s$ is the running lower number first within $2^{-s}$ of the running upper number, then
$$
 Q_T(k)=l_1+\sum_{s\ge1}(l_{s+1}-l_s),\qquad
 0\le Q_T(k)-l_s\le2^{-s}.
$$
This is a convergent specification, not a special-value identity or an error bound for the plate remainder.

## 5. Lower bound against unrestricted locations

Let $\epsilon$ be the cost excess of a feasible design and $r=B_0(\mu-k\,dz)$ on $P$. Both critical carriers have nonnegative energy in the competing form and the sum is exactly $\epsilon$. For any finite disjoint family of open squares with closure in the interior of $P$ and sides at most $l$, take the Riesz field $v$ of $r$ on their direct clamped sum. Extend by zero and put $E^2=\langle r,v\rangle=\sum_i D_i\|D^2v_i\|_2^2$. For $c=\cos qx,\sin qx$ test $ac-cv$. The summed cross term is $-2E^2$ by stationarity of $ac$ in the continuous form, unit edge differences and $\sum c^2=1$. The quadratic part is at most $(1+Cl)E^2$ for bounded total cost: use $\|\nabla v\|_2\le C l E$, $\|v\|_\infty\le C l E$, $\|v\|_2\le C l^2 E$ by clamped scaling, discard the nonpositive prestress and expand the Hessian products. Scaling $v$ optimally yields
$$
 \epsilon\ge E^2/(1+Cl)\ge(1+Cl)^{-1}\sum_B l_B^6 A_{n_B}^T .
$$
Here $n_B$ counts only interior sites. Along a subsequence of bounded scaled cost each fixed $n_B\to\infty$ by H4 and fixed-count positivity. Apply H4 and $\sum l_B^6/n_B^2\ge(\sum l_B^2)^3/(\sum n_B)^2$, then exhaust $P$ and send $l$ to zero. This proves the lower bound. Applying the same estimate separately inside and outside a rectangle whose boundary has zero limiting count forces the two limiting fractions to be proportional to area by strict convexity, with total fraction one. Such rectangles determine the count limit.

## 6. Upper bound and stability of all fields

Fix a periodic list in §3 and reserve $0<\theta<1/2$ of the count. Let $0\le\chi(y)\le1$ be smooth and compact inside the permitted band. Use the periodic lists at step $h=L/m'$ with $m'$ integral and $h^2\sim jA/[(1-\theta)N]$, multiplying masses by $h^2\chi$. Rounding the number of periods down with a relative slack $N^{-1/4}$ absorbs the $O(1/h)$ boundary count. Direct work on pairs of critical carriers and total mass differ from those of $\chi k\,dz$ by $o(h^4)$: longitudinal summation is exact for harmonics through two and transverse sampling of the smooth cutoff has Fourier tails of arbitrarily high order.

For the residual density $(1-\chi)k$ partition $P$ into rectangles with bounded aspect ratio and diameters $O_\theta(N^{-1/2})$. Use at most five sites per edge per rectangle matching the mass, both coordinates and the cosine and sine at frequency $2q$. Such a rule exists since the normalized four moments lie in the convex hull of a compact subset of $\mathbb R^4$ (reduce any affinely dependent convex combination). Choose the mesh to fit the reserve. This integrates every carrier product exactly. Its error against $H^2$ tests is bounded by $C_\theta\|1-\chi\|_2/N$ by subtracting affine functions on each rectangle as in P4. Both parts together converge weakly to the continuous measure. This implies norm convergence of spring forms by compactness of the $H^2$ unit ball in continuous displacement.

Let $H_0$ denote the continuous positive form on a fixed Hilbert complement of the two critical carriers, after quotienting the common gauge. Let $T_h$ be the signed spring error from the smooth part only. For $u=ac$ with $c=\alpha\cos qx+\beta\sin qx$, $\alpha^2+\beta^2=1$, one has uniformly
$$
 \|T_h(u,\cdot)\|_{H_0^{-1}}^2
 \le h^4 E_T(\nu)\int_P\chi^2 c^2\,dz+o(h^4). \tag{H5}
$$
Indeed on the unit torus solve $\Delta^2\phi_i=[B_0(\nu-k)]_i$ with zero mean, writing $k$ for constant density, and set $P_i=D^2\phi_i$. Fourier summation gives $\sum D_i^{-1}\int |P_i|^2=E_T$. Twice integrating by parts gives $T_h(u,v)=h^2\sum_i\int P_i(z/h):D^2(\chi c v_i)$. Along maximizing unit tests take a weak limit and subtract it. Its contribution is $o(h^2)$ by zero-mean oscillation. Terms with fewer than two derivatives on the remainder vanish after dividing by $h^2$ by strong $H^1$ convergence. The remaining bending norm squared is at most $1+o(1)$ by Hilbert splitting and compactness of the lower terms. Weighted Cauchy–Schwarz and periodic averaging of $|P_i|^2$ prove H5. These averaging statements follow by trigonometric approximation in $L^2$ and $L^1$ respectively.

The perturbed complementary form remains coercive and its inverse differs by $o(1)$ in operator norm. In the two-dimensional Schur complement the negative relaxation is bounded above in magnitude by
$$
 h^4 E_T A/2+
 C_{\theta,\nu}(\|1-\chi\|_2+\|1-\chi\|_2^2)N^{-2}+o(N^{-2})
$$
uniformly in the carrier phase, by H5 and the reserve estimate. Increasing all installed masses proportionally by total amount $\Delta K=O(N^{-2})$ adds $\Delta K(1/2+o(1))$ to every normalized carrier and changes the squared residual by $o(N^{-2})$. Thus twice the displayed bound plus arbitrarily small positive slack at scale $N^{-2}$ and compensation for the direct $o(N^{-2})$ error suffice for full feasibility. First take $N\to\infty$, then $\chi\to1$ in $L^2$ at fixed pattern and reserve. The scaled upper bound is $A^3 j^2 E_T/(1-\theta)^2$. Take the pattern infimum and let $\theta\downarrow0$. This proves H3 without imposing periodicity on the competitors.

## 7. Closed forms for stars and paths

**Equal leaves.** Take a central sheet of rigidity $D_c$ and $r$ identical leaves of rigidity $D_l$. Each edge has density $\kappa>0$, with center amplitude $a_c=t+1$, leaf amplitudes $t>0$. Thus
$$
 d_c=-r\kappa/(t+1),\quad d_l=\kappa/t,\quad
 K=A r\kappa,\quad T=D_l^{-1}I+D_c^{-1}\mathbf1\mathbf1^T .
$$
The screen holds for sufficiently small $\kappa$. For every integer $r=u^2+uv+v^2>0$,
$$
 \boxed{Q_T=\mathcal Q_2\kappa^2
 \left(\frac{r^3}{D_l}+\frac{r^2}{D_c}\right).} \tag{H6}
$$
Indeed the first contribution is the sum of individual discrepancies and the second the discrepancy of the union. For $j_i$ sites of each type and $j=\sum j_i$, P1 gives the lower bound
$\mathcal Q_2\kappa^2[D_l^{-1}\sum_i(j/j_i)^2+D_c^{-1}r^2]$ for $j^2 E_T$. Jensen gives the bound in H6. The two terms must be optimized simultaneously.

On a triangular lattice the sublattice obtained by multiplication by $u+v e^{i\pi/3}$ has index $r$ and is similar to the whole lattice. Its $r$ cosets supply the leaf colors. To justify square periods explicitly, let $F$ be a basis matrix for the unit-area triangular lattice, $H$ the integer matrix of this multiplication in that basis. Round $n(FH)^{-1}$ entrywise to an integer matrix $M_n$ and put $F_n=(H M_n)^{-1}$. Then $nF_n\to F$ and
$$
 \mathbb Z^2\subset F_n H\mathbb Z^2\subset F_n\mathbb Z^2 .
$$
On the unit torus each color has $|\det M_n|$ points, the union $r|\det M_n|$. Assign equal weights totaling $\kappa$ per color. The reciprocal lattice sums for the union and each translated color converge after count normalization to the triangular value by uniform lower singular-value bounds and summability of $|m|^{-4}$. Translation phases cancel in the individual squared sums. This proves H6 using [P9–P10](PLANAR_CUBATURE_CONSTANT.md), hence their external Gaussian input. In particular $r=1,3,4,7,9,12,13,\ldots$ give closed cases. There is a strict gap above the right side of H6 for every other positive integer. Indeed equality of infima would give a sequence saturating both terms and $j_i/j\to1/r$. Repeat patterns if needed so counts tend to infinity. By [P11](PLANAR_CUBATURE_CONSTANT.md), a typical root of one fixed color sees a triangular patch both in its color and in the union, since its count fraction stays positive. At union scale $\sqrt j$ a nearest same-color neighbor must have limiting distance $\sqrt r\,\sqrt{2/\sqrt3}$. Take a fixed continuity radius strictly larger. Every union lattice radius squared in units $2/\sqrt3$ is an Eisenstein norm $u^2+uv+v^2$. This forces the stated arithmetic condition. In particular the two-leaf star with the center at the higher amplitude cannot saturate the sum of the separate lower bounds, whereas the directed two-edge path below does.

For four components ($r=3$) of equal rigidity $D_s$, $K=3A\kappa$, the result is
$$
 \boxed{K_N-K\sim\frac{36\mathcal Q_2 A^3\kappa^2}{D_sN^2}
 =\frac{4\mathcal Q_2 A K^2}{D_sN^2}.}
$$
This is a three-interface star of overlapping fields, distinct from a folded four-angle section. At the cell level the union and each individual color are asymptotically triangular. Replacing the union by three coincident copies of the same optimal grid instead multiplies the central contribution by $r^2$ at the same total installation count: the total mass is $r\kappa$ on only $j/r$ distinct sites.

**Directed path.** Take $r$ successive edges, all of density $\kappa$, with $a_i=t+r-i$ for $i=0,\ldots,r$ and $t>0$. Then $d_0=-\kappa/(t+r)$, $d_r=\kappa/t$ and the intermediate $d_i$ vanish. Installing all types on identical grids cancels intermediate reactions. For $r=2$ this strategy is exactly optimal if $D_0=D_2=D_s$:
$$
 Q_T=8\mathcal Q_2\kappa^2/D_s . \tag{H7}
$$
Indeed the end contributions require at least $\mathcal Q_2\kappa^2[(j/j_1)^2+(j/j_2)^2]/D_s$ and the intermediate discrepancy of the difference is nonnegative. Equal counts and identical weighted grids attain the lower limit irrespective of the middle rigidity. Each pair of springs at a common position counts twice. For a general path the coincident construction gives only the upper bound $r^2\mathcal Q_2\kappa^2(D_0^{-1}+D_r^{-1})$ where $D_r$ here denotes the last sheet's rigidity. These examples show why the signs of the mixed terms in $T$ have mechanical consequences.

## 8. Cycles, redundant load paths and additional unsaturated edges

Suppose H1 has a strictly positive maximizing vector $a$, the saturated graph is connected, and there exists a strictly positive constant flow $k^0$ on **all saturated edges** satisfying $B_0 k^0=f=-\operatorname{diag}(d)a$, where $B_0$ now contains exactly those columns. Other available edges may be unsaturated. This includes graphs with arbitrarily many cycles, for instance complete bipartite graphs with two amplitude levels differing by one and $d$ constructed as in §2. Put
$$
 \mathcal F=\{k\ge0:B_0 k=f\},\qquad
 Q_{\rm flow}=\inf_{\nu:\,B_0\nu(\mathbb T^2)=f} j^2 E_T(\nu),
 \qquad T=B_0^TD^{-1}B_0.
$$
The lists are positive on their installed sites, use saturated edges only and have total count $j$. The set $\mathcal F$ is compact since $\mathbf1^T k=a^Tf=K/A$. Then
$$
 \boxed{\lim N^2(K_N-K)=A^3 Q_{\rm flow},\qquad
 Q_{\rm flow}\ge\frac{(a^Tf)^2}{a^TD a}\mathcal Q_2>0.} \tag{H8}
$$
The count limit is again uniform. The coefficient minimizes also over circulating redistributions. One must control the net force rather than invert the singular edge matrix.

**Cell step.** Define the clamped problem with residual $B_0\omega-f\,dz$, free masses and vertex norm as in §4. Projection by $a^T$ gives the scalar discrepancy of total mass since $a^TB_0=\mathbf1^T$. Cauchy–Schwarz with $D$ proves the displayed periodic bound and positivity at each fixed clamped count. For matching, take weak limits of $j(B_0\omega-f\,dz)$ in the clamped vertex dual. Repeat the cutoff argument in the weighted vertex coordinates. These residuals take values in $\operatorname{ran} B_0$. Choose the smooth periodic approximation $p$ to the cutoff weak limit in that same space by Fourier truncation, and a fixed right inverse $J_0$ there. Keep $(1-\eta^2)\chi\omega$ and add vector density
$$
 [1-(1-\eta^2)\chi]k^0-(1-\eta^2)J_0p/j .
$$
The resulting total vertex force differs from $f$ by $O(1/j)$ at fixed cutoff and approximation, by testing the residual against $\chi$. Subtract the right inverse of this difference as a **constant density** before centroid quadrature. This changes no mean-free Fourier coefficient and preserves eventual positivity by the strict reserve $\eta^2 k^0$. Centroids preserve every corrected mass. The §4 error estimate is unchanged. Individual normalization of edge masses would not be justified in this case. This proves equality of the scaled clamped limit and $Q_{\rm flow}$.

The series construction of §4 still applies. For the lower grids bound all effective masses together by testing with the vector $ap$ where $p$ is the clamped polynomial. This bounds their sum by $(a^Tf)\int p+\sqrt{a^TD a}\|D^2p\|_2$ times a sufficient error factor on the second term, for example $1+\sqrt{f^TD^{-1}f}$ multiplying that term. The same test with the boundary powers eliminates escaped effective masses. For the upper enumeration use dense convex combinations of the finitely many vertices of $\mathcal F$ (solve all independent column systems with the other entries zero), then dense mass fractions within each label. In a fixed support face use only its vertices, so zero labels need no new sites. The tail bound uses $\sum k_h^2\le(a^Tf)^2$. This finite enumeration presumes exact face and sign tests on the input, for example algebraic data.

**Plate step.** The summed carrier energy in §5 now equals
$\epsilon-\sum_{\rm unsat}(1-|b_h^Ta|^2)\mu_h(P)$.
Thus the unsaturated mass is $O(\epsilon)$ by finiteness of the graph. Use the clamped Riesz field only for the saturated residual. The omitted linear work is bounded by $C l E\epsilon$ by the sup estimate. Testing with a fixed optimized scale as in §5 gives $E^2/(1+Cl)\le\epsilon+C l E\epsilon$. For bounded scaled costs $E=O(N^{-1})$, so the extra term is negligible. The same exhaustion and equality argument give the lower limit and uniform counts, leaving only $o(N)$ unsaturated sites.

For recovery it suffices to use periodic rules whose mean flows are strictly positive. To verify density at the scaled energy level, repeat any candidate many times so its count is $j'$ and its scaled energy is unchanged. Multiply by $1-\eta^2$ and add uniform square grids for $\eta^2 k^0$ using at most $\eta j'$ extra sites split evenly. Repetition of a one-point rule bounds the added dual norm by $C\eta/j'$ as $j'\to\infty$. The scaled square root increases to at most $(1+\eta)(j\sqrt{E_T}+C\eta)$ in limsup. Let $\eta$ decrease to zero. For each fixed positive mean flow use that flow for the continuous comparison and the reserve in §6. Connectedness and the ground-state identity supply the complementary gap. H5 involves only $B_0\nu$ and holds without column independence. All choices of pattern precede the count limit, so a uniform gap over degenerating flows is unnecessary. This proves H8.

### 8.1. Explicit value for complete bipartite load transfer

Take $p$ high vertices of rigidity $D_+$ and amplitude $t+1$, and $r$ low vertices of rigidity $D_-$ and amplitude $t>0$. Use every cross edge, total density $w>0$ and $d_+=-w/[p(t+1)]$, $d_-=w/(rt)$ on the two groups, with the screen of §1. The constant flow $w/(pr)$ is strictly positive. If $p=g p_0,\ r=g r_0$ with positive integer $g$ and both $p_0,r_0$ Eisenstein norms, then
$$
 \boxed{K=Aw,\qquad Q_{\rm flow}
 =\mathcal Q_2 w^2\left(\frac{p}{D_+}+\frac{r}{D_-}\right).} \tag{H9}
$$
Indeed each high vertex sees the sum of its incident lists of total mass $w/p$, each low vertex the negative of a positive list of mass $w/r$. Within either group the incident counts sum to $j$. Applying P1 at each vertex and Jensen within each group gives the lower bound, including when coincident sites occur. For equality split the two vertex classes into $g$ paired groups of sizes $p_0,r_0$. In each group take one fine triangular lattice. Color its points once by cosets of a similar index-$p_0$ sublattice and independently by cosets of a similar index-$r_0$ sublattice. A pair of colors names an allowed edge. The incident lists at every vertex are triangular, have equal counts within each class and carry equal site weights. To obtain square periods simultaneously in the §7 construction, replace $H$ in the rounding step by $p_0r_0 I$, whose integer image is contained in both coloring sublattices by the adjugate identity. Use identical counts and total mass $w/g$ per paired group. The limit is the stated lower bound. The dilution step of H8 covers unused cross edges. In particular equal group sizes work for **every** size by taking $p_0=r_0=1$. For the four-cycle with $p=r=2$ and equal rigidities $D_s$ the coefficient of $N^{-2}$ is $4\mathcal Q_2 A K^2/D_s$. The signed vertex discrepancy in H8 is essential even though H9 contains only positive terms.

## 9. Scope of H1–H9

H1 and H2 concern any connected graph with the stated tailored loads. H3–H5 require the positive tree construction so that the incidence columns are independent and the active kernel is precisely the carrier pair. H6–H7 are special values under the cited scalar evaluation. H8 separately treats connected saturated graphs admitting a strictly positive flow. The higher-frequency inequality, gap and clearance are fixed throughout. The derivation does not transfer these count constants to a folded cross-section, nonzero Poisson coupling at free edges, unilateral opening, or a connector carrying multiple edge types for one price.

## 10. Removing the support and connectivity assumptions

Return to **every** input of §1, including zero entries of a maximizing vector, ties, neutral sheets and graphs on which no flow is positive on all saturated edges. Fix any maximizer $a$. Form the saturated incidence matrix $B_0$ as in §2 and put $f=-\operatorname{diag}(d)a$. Use the following finite procedure.

1. In $\mathcal F=\{k\ge0:B_0k=f\}$ keep an edge iff its maximum over this polytope is positive. Denote the surviving set by $E_*$.
2. Take the connected components $C$ of $E_*$ with at least one edge. On each use the H8 cell with the restricted columns, force $f_C$ and rigidities. Denote its value by $Q_C$.
3. Put $S=\sum_C Q_C^{1/3}$. Then
$$
 \boxed{\lim_{N\to\infty}N^2(K_N-K)=A^3 S^3,\qquad
 \frac{N_C}{N}\longrightarrow\frac{Q_C^{1/3}}{S}.}\tag{H10}
$$
The second statement holds for sequences achieving the first, with uniform spatial counts within each component. All discarded edges together receive $o(N)$ sites. The graph coefficient for **any** H1 input thus has the convergent series specification of §§4,8 with finitely many algebraic operations and face tests. A special-function simplification of each summand is a separate issue.

**Which components are physical?** H1 and H2 give a nonempty compact polytope. At a zero vertex of $a$ every incident saturated edge points in and $f_i=0$, so all its incident flows vanish. For such a vertex $d_i\ge0$ by the diagonal of any optimal H1 matrix. Other isolated vertices have $d_i=0$ if $a_i>0$. All surviving vertices are positive. Averaging one flow witness per surviving edge gives a simultaneous positive flow $k^0$ there. The ground-state identity in §2 now proves that **every** flow in the polytope is optimal. Thus $E_*$ is the union of supports of optimal constant designs, independent of the chosen maximizer. On each nontrivial component $\sum_{i\in C} d_i>0$ by §2. With only its surviving edges available it satisfies H8. Isolated plates are stable at target without purchases, possibly with neutral modes. This uses nonnegativity as the target criterion.

**Why discarded saturated edges cannot improve the coefficient.** For a feasible competitor of excess $\epsilon$ let $x$ be its saturated total masses divided by $A$. Unsaturated mass is $O(\epsilon)$ by §8. Applying form Cauchy–Schwarz to each carrier and each single-sheet test with the same phase and adding the phases gives
$$
 \|B_0x-f\|\le C(\sqrt\epsilon+\epsilon).
$$
The carrier energies sum to at most $\epsilon$ and the finitely many test energies are bounded at bounded cost. For each discarded saturated column $b_h$, the dual of the linear program maximizing $k_h$ gives $z$ with $B_0^T z\ge e_h$ and $z^T f=0$. Hence $x_h\le z^T(B_0x-f)=O(\sqrt\epsilon)$. This weaker estimate needs the spatial scale in the next step.

In §5 take the direct sum Riesz field for the surviving residuals on all components, on squares of side at most $l$. Write its norm as $E$. The omitted linear work is at most $C l E\sqrt\epsilon$ by the clamped sup estimate. Optimizing the multiplier of the Riesz test gives
$$
 E\le(\sqrt{1+Cl}+Cl)\sqrt\epsilon .
$$
Indeed $\epsilon+(1+Cl)t^2 E^2\ge 2t(E^2-ClE\sqrt\epsilon)$ for $t\ge0$. Now $E^2$ bounds the **sum** of the component clamped errors from below. Apply H8's clamped limit separately on every square and component and use
$$
 \sum_{B,C}l_B^6 Q_C/n_{BC}^2
 \ \ge\ (\sum_{B,C}l_B^2 Q_C^{1/3})^3/N^2 .
$$
Fixed counts in any fixed interior square and component are excluded by positive fixed-count error on bounded scaled-cost sequences. Exhaust the band and take $l\downarrow0$. The same inequality on continuity subrectangles and strict convexity give the count assertions. Install independent H8 recoveries with counts rounded down at the stated fractions. No purchased edge then couples different components, so their forms add on the entire original field space. Relative affine zeros between components are retained. This proves H10, including the case where a common complementary gap for the full graph would be false.

For example take two identically oriented disjoint pairs with amplitudes $(2,1,2,1)$ and demands $d=(-u/2,u,-v/2,v)$, $u,v>0$ small. Add only the bridge $1\to4$ to the pair dictionary. It is saturated but must carry zero flow since vertex 2 consumes all of vertex 1's supply. With common rigidity $D_s$, H10 gives $2 A^3\mathcal Q_2(u^{2/3}+v^{2/3})^3/D_s$ despite the additional allowed bridge.

### 10.1. Completing the equality test for H9

Write $g=\gcd(p,r)$. The separate vertex lower bound in H9 is achieved as an infimum **if and only if** $p/g$ and $r/g$ are both Eisenstein norms. In all other cases the inequality is strict. This uses the Gaussian input of P11.

For necessity, repeat a minimizing sequence periodically to make $j\to\infty$. Equality forces incident count fractions $1/p,1/r$ by Jensen, and equality in the scalar limit at each vertex. By P11, at scale $\sqrt j$ every typical high incident root sees a triangular patch of spacing $d_0\sqrt p$, $d_0=\sqrt{2/\sqrt3}$. The analogous low spacing is $d_0\sqrt r$. Choose a fixed high patch large enough to contain at least $r+1$ indices. It can be chosen with every one of these indices good also for its own low patch of more than twice the radius. Indeed there are only $o(j)$ bad low indices in total. Each lies near only boundedly many good high roots of that fixed high vertex, by separation in a slightly enlarged good high patch. Use continuity radii and a diagonal sequence of tolerances tending to zero.

Two of those indices have the same low endpoint. Their distance has, along a subsequence, squared limit $d_0^2 p n=d_0^2 r m>0$ for two Eisenstein norms $n,m$. Every prime $2\bmod 3$ has even valuation in a norm by P10, so its valuations in $p,r$ have equal parity. After cancellation both reduced integers have even valuations at these primes. Conversely these valuations suffice by the prime factorizations in P10. Apply H9 with this $g$. This proves the assertion. For example the lower formula holds for $(6,8)$ and fails strictly for $(2,3)$. The latter constant is still determined by the H8 series.

### 10.2. Unequal transfer on a two-level graph

Let all surviving edges point from a high class to a low class. Write $w_i=|f_i|>0$ on one component and $s_i=(w_i^2/D_i)^{1/3}$. Summing the vertex errors and minimizing separately within each class gives
$$
 Q_C\ge\mathcal Q_2\left[(\sum_+s_i)^3+(\sum_-s_i)^3\right].\tag{H11}
$$
Equality requires fractions $\alpha_i=s_i/\sum_{\pm}s_j$ on the corresponding side. It also requires a feasible flow supported only on pairs with $w_i/\alpha_i=w_j/\alpha_j$. Indeed the P9 weight variance applied to both incident lists makes $j$ times the weight of a typical installation approach both values on any pair of positive limiting count fraction. P9 and Cauchy–Schwarz make the mass of all negligible count fractions negligible. Taking subsequential limits of the masses proves the test. Its failure proves a strict gap. For a star this rules out equality unless $w_i D_i$ is constant over the leaves. A sufficient case for H11 is a perfect matching pairing equal $w_i$ and equal $\alpha_i$ across it. Use independent nearly optimal scalar grids on the matching at those fractions and the dilution of §8. These tests do not assume equal leaf stiffness or equal sheet rigidity.
