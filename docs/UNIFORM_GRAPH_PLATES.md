# Mixed area and row optima under uniform compression and positive Poisson ratios

[H1–H11](GRAPH_PLATE_DESIGN.md) use a special transverse load to prove existence of an area optimum. Here compression is **constant throughout each entire sheet**. Both edges are free, $0<\nu_i<1/2$, and the clearance may be any positive number smaller than half the width. The exact inverse construction also forces two line parts. We construct the input parameters together. This is an existence theorem for families of materials and loads, not a claim for independently prescribed identical sheets.

## 1. Input and units

Use the periodic full-domain bilateral model of H1. Put $q=2\pi/L$, $s=q(y-b/2)$, $B=q(b/2-e)>0$, $T=qe>0$, $H=B+T$. Here $B$ is a dimensionless half-width. The entire cross interval is $[-H,H]$, the installation band is $|s|\le B$, and $dz=dx\,dy$ is physical area. For sheet $i$ prescribe rigidity $D_i>0$ and use the full isotropic Hessian energy
$$
 D_i\int [(1-\nu_i)|D^2w_i|^2+\nu_i(\Delta w_i)^2]\,dz
 -n_i\int |w_{i,x}|^2\,dz,\qquad
 n_i=D_i q^2(1-\delta_i).
$$
Use physical plate area in both integrals. The load factor is one. Keep all relative affine motions. Given any common stress $\sigma>0$ one can realize the resultants by $t_i=n_i/\sigma$, $E_i=12D_i(1-\nu_i^2)/t_i^3$ within this ideal plate model.

Choose a connected oriented graph with incidence $B_0$, amplitudes $a_i>0$ with $a_i-a_j=1$ on each oriented edge, and strictly positive edge data $k^0$. Extra dictionary edges with $|a_i-a_j|<1$ are allowed. Take $D_i,k_h^0$ in force times length. Define
$$
 f=B_0 k^0,\quad \lambda_i=-f_i/(D_i a_i),\quad
 D_\Sigma=\sum_i D_i .
$$
This includes every positive tree of H2 and the cyclic families of H8 with connected positive flow. Use a dimensionless parameter $\tau>0$ sufficiently small, chosen before any count limit. We prove that one can take
$$
 \delta_i=\tau\lambda_i+O(\tau^2),\qquad
 \nu_i=\tau c_i+O(\tau^2),\quad c_i>0. \tag{H12}
$$
No step in the membrane stress or edge restraint is used.

## 2. Exact transfer and the selection of material parameters

Write $\mathscr L=\partial_s^4-2\partial_s^2$. Seek even carriers $U_i=a_i+v(s)$ on $[0,B]$, with
$$
 \mathscr L v=-D_\Sigma^{-1}\sum_i D_i\delta_i(a_i+v),
 \qquad (v,v',v'',v''')(0)=(0,0,\tau h,0).
$$
The positive constant $h$ will be fixed below. In each outer interval $B<s<H$ propagate
$$
 \mathscr L U_i+\delta_i U_i=0,\qquad
 (U_i,U_i',U_i'',U_i''')(B+)=(a_i+v,v',v'',v'''+J_i)(B-).
$$
Impose $\sum_i D_iJ_i=0$. These transfers are ordinary matrix exponentials. For example a scalar equation $\mathscr L u+\delta u=c$ uses the state $(u,u',u'',u''',1)$ with first three derivative shifts, fourth row $(-\delta,0,2,0,c)$ and zero last row. Set
$$
 \nu_i=U_i''(H)/U_i(H),\qquad
 F_i=U_i'''(H)-(2-\nu_i)U_i'(H)=0. \tag{H13}
$$
These are precisely the two moment and effective shear conditions per free edge. Reflection supplies the other edge. Set $\delta_i=\tau\lambda_i$ for $i<m$, and solve H13 for $\delta_m,J_1,\ldots,J_{m-1}$ with $J_m$ eliminated.

**Existence and closed series.** At the origin the solution is constant $a_i$ and every denominator is nonzero. In the linearization let $d_i,j_i$ denote increments of $\delta_i,J_i$ and $R=\sum_iD_i a_i d_i/D_\Sigma$. Integrating the derivative of $U'''-2U'$ gives
$$
 dF_i=-BR+j_i-Ta_i d_i,\qquad
 \sum_i D_i dF_i=-H D_\Sigma R.
$$
The term $\nu_i U_i'$ starts quadratically. Thus at fixed $\tau$ the unknown-block Jacobian $M$ is invertible, first determining $d_m$ and then the jumps. The analytic implicit function theorem gives a locally unique branch. If $X=(\delta_m,J_1,\ldots,J_{m-1})$, its convergent series is specified by
$$
 X_n=-M^{-1}[\tau^n]F\left(\tau,\sum_{l=1}^{n-1}\tau^l X_l\right),\qquad X=\sum_{n\ge1}X_n\tau^n .
$$
One may compute transfer derivatives by iterated integrals of the constant base exponential. This gives a closed analytic germ, with no search for a contact set or numerical fitting.

Since $\sum_i D_i a_i\lambda_i=0$, the first derivatives are $\delta_i'(0)=\lambda_i$, $J_i'(0)=T a_i\lambda_i$. The derivative of the carrier curvature is $h\cosh(\sqrt2 s)$ in the band, and at $H$ it equals
$$
 h\cosh(\sqrt2 H)+a_i\lambda_i
 \left[T\sinh(\sqrt2 T)/\sqrt2-(\cosh(\sqrt2 T)-1)/2\right].
$$
This follows by solving $z''-2z=-a_i\lambda_i$ for the outer curvature increment with derivative jump $Ta_i\lambda_i$. Choose $h$ large enough that all displayed values are strictly positive, then divide by $a_i$ to get $c_i$. This proves H12, positivity of $U_i$ and $0<n_i<4D_i q^2(1-\nu_i^2)$ for sufficiently small positive $\tau$.

## 3. Reaction measures and the exact optimum

On the band and on each of its boundary rows define vertex forces
$$
 F_i^A(s)=-q^4 D_i\{\mathscr L v+\delta_i(a_i+v)\},\qquad
 F_i^R=-q^3 D_i J_i .
$$
Both vectors sum to zero. The signs follow from the distributional fourth derivative. At the left cut reflection reverses the third derivative and the order of its traces, so the jump has the **same** sign. The line factor is $q^3$ because $\delta(s-B)=q^{-1}\delta(y-b+e)$. The forces satisfy uniformly
$$
 F^A=q^4(\tau f+O(\tau^2)),\qquad
 F^R=q^3(\tau T f+O(\tau^2)).
$$
Use a fixed right inverse $R_0$ of $B_0$ on the zero-sum space. Set
$$
 k^A=q^4\tau k^0+R_0(F^A-q^4\tau f),\qquad
 k^R=q^3\tau T k^0+R_0(F^R-q^3\tau T f).
$$
All entries are strictly positive. Install $k_h^A dz$ plus $k_h^R dx$ on each of the two rows, using zero on extra edges. These have densities in force/length cubed and force/length squared. The functions $U\cos qx,U\sin qx$ are stationary against **all** tests by the transfer equations and $B_0^TU=\mathbf1$ on the band.

**Stability check.** The mean harmonic is nonnegative and only common affine fields survive at zero there. For $|\ell|\ge2$ complete the bending square in the transverse curvature to retain $(1-\nu_i^2)(\ell q)^4$ times squared amplitude, which gives strict positivity by the load bound. In the fundamental harmonic use dimensionless $s$ and remove the common positive factor $q^3$ per longitudinal phase integral. At $\tau=0$ the form is $\sum D_i\int(|u_i''|^2+2|u_i'|^2)$, coercive off the sheetwise constants by Poincaré. At first order on constants the matrix is
$$
 2H\{\operatorname{diag}(D_i\lambda_i)+\mathcal L(k^0)\}.
$$
Indeed $2B$ comes from area and $2T$ from the rows. The Poisson boundary form vanishes on constants. The H2 ground-state identity makes this matrix positive off $\mathbb R a$, with a simple zero. The complementary block stays coercive by norm continuity. Eliminating it changes the constant block only by $O(\tau^2)$ since the cross block vanishes at zero. Stationarity supplies a true null vector with nonzero projection onto constants, so the remaining eigenvalue is exactly zero. This proves positivity with just the carrier pair in the kernel modulo gauges. For each fixed small $\tau$ there is a complementary gap, by the bending estimate and compact perturbation. No uniform gap as $\tau\to0$ was used.

**Optimality and necessity.** Test any competing design by the two carriers and add. Their summed spring work per unit installation is one on the specified edges and strictly smaller on the extra edges. Feasibility therefore requires at least
$$
 \boxed{K=\int_P a^T F^A\,dz+2L a^T F^R
 =2Lq^3 H\tau\sum_h k_h^0+O(\tau^2).}\tag{H14}
$$
At equality only unit-jump edges can be used and polarization of both zero fields forces
$$
 B_0\,d\mu=F^A dz+F^R dx\,(\delta_e+\delta_{b-e}).
$$
Use arbitrary smooth vector tests multiplied by the two phases as in H2. Multiplication by $a^T$ fixes the total measure, forcing **both** an everywhere positive interior density and the two endpoint rows in every optimum. For a tree it fixes each edge uniquely. Increasing the installed measure strictly raises the stability margin after gauges since it acts on every nonzero carrier. Thus the example is a strict subceiling target. The result concerns bilateral observations. The sign-changing carriers would be inadmissible as unilateral gaps.

## 4. Stability for other flows and a direct verification test

For count recovery we shall vary the flow without varying the vertex forces. For any nonnegative, longitudinally uniform solution of the reaction equations, put $u_i=U_i z_i$ in the fundamental harmonic. In the units of §3 subtract the stationary bilinear form evaluated on $U$ and $(U_i z_i^2)_i$. The exact remainder for real amplitudes is
$$
 \begin{aligned}
 &\sum_i D_i\left\{\int_{-H}^H
 U_i^2(z_i'')^2+2(U_i^2+U_i'^2-2U_i U_i'')(z_i')^2\,ds
 +[2U_i U_i'(z_i')^2]_{-H}^H\right\}\\
 &\hspace{15mm}+\sum_{ij}\int U_iU_j(z_i-z_j)^2\,d\widehat\mu_{ij}.
 \end{aligned}\tag{H15}
$$
Here $d\widehat\mu$ is transverse mass per longitudinal length pushed to $s$ and divided by $q^3$. For complex amplitudes add the two real identities. In the bending form the explicit Poisson term is $-2\nu_i[u_i u_i']$ and cancels on subtraction. The term $4U_iU_i'z_i'z_i''$ gives the displayed endpoint and an integral by parts. The spring difference is the elementary two-vertex identity. All products are legitimate in one-dimensional $H^2$.

For the branch above $U_i^2+U_i'^2-2U_iU_i''$ is uniformly positive and $U_i'(H)>0$ for sufficiently large fixed $h$ and small $\tau$. Indeed its slope's first-order coefficient is $h\sinh(\sqrt2 H)/\sqrt2$ plus a fixed finite term obtained by integrating the curvature in §2. Enlarge $h$ once to dominate this term on every sheet. Alternatively absorb either boundary sign of order $O(\tau)$ by the one-dimensional trace estimate for $z_i'$. Hence any such flow is stable and has only the carrier pair in the fundamental harmonic if its positive edges connect all vertices. For a full complementary gap also require that no relative affine field vanishes on the installed observations. This holds for the connected positive flows on both rows used here. H15 also supplies a test at finite parameters independent of the perturbation argument. It suffices to verify the indicated curvature inequality, outward slopes, carrier positivity, free edges, high-frequency screen and a connected positive reaction solution.

## 5. Local coefficient for a varying vertex force

Use the periodic cell of H8 with $F$ replacing $f$, and denote its value by $Q(F)$. Here $F$ ranges over a compact subset of the relative interior of the force cone $B_0\mathbb R_+^E$, with $a^TF>0$. Assume a bounded choice of flows with all entries bounded below by a fixed positive number, supplied in §3. Extra unsaturated edges are omitted from the local cell. The answer for §3 is
$$
 \boxed{\lim_{N\to\infty} N^2(K_N-K)
 =\left(\int_P Q(F^A(s))^{1/3}\,dz\right)^3.}\tag{H16}
$$
Spatial count probabilities converge to the normalized integrand on area. The compulsory rows contribute to $K$ and receive zero limiting count fraction. For two sheets the cell is $\mathcal Q_2(D_1^{-1}+D_2^{-1})(F_1^A)^2$ with the first sheet high. The integral is an ordinary one-dimensional quadrature times $L/q$ in $s$. The H8 series and converging Riemann sums suffice even when no special value for the cell is known.

**Continuity.** Superposing repeated periodic lists and optimizing count fractions gives
$$
 Q(F+G)^{1/4}\le Q(F)^{1/4}+Q(G)^{1/4},\qquad Q(cF)=c^2Q(F),\quad c>0.
$$
Indeed the scaled norm is bounded by $\sqrt{Q(F)}/\alpha+\sqrt{Q(G)}/(1-\alpha)$ in the limit. Use independent square repetitions approaching any prescribed fractions, then minimize. A one-site list per edge gives $Q(G)\le C|G|^2$ for forces in the cone since the sum of flow masses equals $a^TG$. If $F'$ is close to $F$, write $F'=(1-\eta)F+G$ with $\eta=C_0|F'-F|$, using the positive reserve and $R_0(F'-F)$ to represent $G$. Thus $|G|=O(\eta)$ and interchange of $F,F'$ proves local continuity with a square-root modulus for the fourth root. This also controls transverse freezing.

**Lower bound.** Apply the H8 carrier tests and the clamped Riesz field on disjoint interior squares to $B_0\mu-F^A dz$. Every carrier jump on the saturated edges remains exactly the corresponding phase. For clamped functions the Poisson determinant integrates to zero. Thus the estimate of H8 is unchanged, including $O(\epsilon)$ mass on any extra unsaturated edges. To justify freezing on a square of side $l$, rescale to the unit square (squared cost scales as $l^6$). Let $F_0$ be the center value, $\omega$ the oscillation of the force there and $\eta\downarrow0$ such that $\omega=o(\eta)$. Multiply the local $n$-site rule by $1-\eta$ and add a positive density representing
$$
 F_0-(1-\eta)F^A(z)=\eta F_0+(1-\eta)(F_0-F^A(z))
$$
using the reserve flow at the center and $R_0$. The density is $O(\eta)$. Replace it by positive centroid rules using at most $\sqrt\eta\,n$ extra sites. On the unit square their clamped norm error is at most $C\sqrt\eta/n$ by [P4](PLANAR_CUBATURE_CONSTANT.md), with rounding for large $n$. If $E_n$ denotes the original local dual norm, H8 now yields
$$
 \liminf n E_n\ \ge\
 \frac{\sqrt{Q(F_0)}/(1+\sqrt\eta)-C\sqrt\eta}{1-\eta}.
$$
Counts must diverge on every fixed square by an empty disk test projected by $a$ and strict positivity. Apply the count inequality of H10 with the squared positive parts of these local lower constants. Exhaust the strip and let the maximal diameter and $\eta$ go to zero. This proves the lower bound and the count law by strict convexity on continuity rectangles.

**Upper bound.** Install the rows first with uniform longitudinal grids using $O(N^\gamma)$ sites per edge and row, $2/3<\gamma<1$. These rules integrate carrier products exactly for sufficiently many sites. Their discrepancy acting on a carrier and an arbitrary test has norm $O(N^{-3\gamma/2})=o(N^{-1})$. Indeed the interior trace belongs to $H^{3/2}$ with bounded norm by the plate trace estimate, and Cauchy–Schwarz on the nonzero multiples of the grid count gives the exponent. Keep these rows in the continuous comparison too.

Partition the band into finitely many transverse strips of areas $A_l$ with representative forces $F_l$. Use a fixed small positive dilution $\eta$ and a partition so fine that each force error can be absorbed by half the reserve $\eta k_l^0$ through $R_0$. Choose smooth transverse cutoffs $0\le\chi_l\le1$ compact inside the respective strips and equal to one except on arbitrarily small sets. For each $F_l$ choose a fixed near-optimal periodic pattern of count $j_l$ with positive mean flow $k_l$, using H8's dilution. Use mean density $(1-\eta)\chi_l k_l$ there. Add the remaining flow
$$
 [1-(1-\eta)\chi_l] k_l^0+R_0(F^A-F_l),
 \qquad B_0 k_l^0=F_l,
$$
where $k_l^0$ is the strictly positive reference flow. This is positive, has arbitrarily small $L^2$ norm as the cutoffs fill, the partition refines and $\eta$ decreases, and the combined force is exact. By H15 the resulting fixed comparison has a gap. In fact the rows alone, kept positive on every edge, together with the derivative terms in H15 control relative constants in that harmonic uniformly. They also control mean relative affine fields since there are two distinct rows. Thus the inverse bound used for the reserve can be taken independent of the chosen partition and patterns at fixed $\tau$.

Use a fraction $\theta$ of the count on the remaining density by [Graph plate design §6](GRAPH_PLATE_DESIGN.md), matching carrier products and affine moments on each rectangle. One may partition the whole band for this density irrespective of its jumps. Its carrier error norm is bounded by $C_\theta$ times its $L^2$ norm divided by $N$. Distribute the other sites in fractions $\alpha_l$ summing to one within that remaining budget, with step squared asymptotic to $j_l A_l/[(1-\theta)\alpha_l N]$ and the rounding slack of H5. Allow the sublinear row count separately. The smooth direct errors remain $o(N^{-2})$.

For clarity, in H5 at nonzero Poisson ratio use the tensor $\mathcal A_i X=(1-\nu_i)X+\nu_i\operatorname{tr}(X)I$ on symmetric matrices. Use $\mathcal A_i D^2\phi_i$ as the representing tensor. Its double divergence is $\Delta^2\phi_i$ and on a torus
$\int D^2\phi_i:\mathcal A_iD^2\phi_i=\int|D^2\phi_i|^2$ by Fourier expansion. Apply Cauchy–Schwarz in the physical bending metric. The smooth pattern tensors have disjoint supports, so their squared estimates **add** before taking the square root. As in H5, after subtracting the weak limit of maximizing tests only the principal bending norm remains. For unit phase amplitude its relaxation is bounded, after multiplication by $N^2$, by
$$
 \frac{1}{2(1-\theta)^2}
 \sum_l A_l^3 j_l^2 E_T(\nu_l)/\alpha_l^2+o(1)
$$
for the smooth terms. The reserve and row errors enter by the triangle inequality for the norm. The factor $1/2$ cancels against the phase work per added unit mass by proportional strengthening. Take the count limit first. Minimize over the fractions (proportional to $A_l(j_l^2 E_T)^{1/3}$), take pattern errors to zero, fill cutoffs and refine with vanishing dilution at fixed $\theta$, then send $\theta$ to zero. The continuity argument gives H16. This argument requires no uniformity in $\tau$.

## 6. An explicit two-sheet choice of the germ

Take $D_1=D_2=D_s$, $a=(2,1)$, $k^0=D_s$, $B=T=1$. Then $\lambda=(-1/2,1)$ and $J'(0)=(-1,1)$. Take $h=1$. With $u=\sqrt2$, the curvature correction in §2 is $C=\sinh(u)/u-(\cosh u-1)/2$. Its series has positive coefficients in the expansion in powers of $T$ before setting $T=1$, since each coefficient is proportional to $2n-1$ for $n\ge1$. Also $C<\cosh u<\cosh(2u)$. Thus both Poisson slopes $(\cosh(2u)\mp C)/a_i$ are positive. The trace absorption option in H15 applies. At every fixed sufficiently small positive $\tau$ the exact branch has $K=4Lq^3D_s\tau+O(\tau^2)$, half of its first-order cost in the two rows together. With $A=2L/q$, H16 gives the ordered limit
$$
 \lim_{\tau\downarrow0}\tau^{-2}
 \lim_{N\to\infty}N^2(K_N-K)=2\mathcal Q_2 A^3 q^8 D_s .
$$
The special value of $\mathcal Q_2$ uses P8–P10. The reduction to the scalar cell is independent of that input. This is an overlapping full-width bilateral pair with two positive clearances and distinct material data. The staggered Signorini pair of the manuscript has different fields and different loads.

## 7. Independently prescribed Poisson ratios

There is a complementary construction when material selection in H12 is undesirable. Keep any $0\le\nu_i<1/2$ fixed. Allow the prescribed axial resultant to vary across the width and suppose
$$
 qe\ge\max_i t_i^*,\qquad t_i^*=\sqrt{6/(2-\nu_i)}
$$
where sheets with $\nu_i=0$ need no collar. The following statement restores **every** graph of H10. For each sheet choose $d_i$ as in H1 with the additional screen $1-d_i/(D_iq^4)<4(1-\nu_i^2)$. In the band keep H1's prestress. Outside set $n_i=D_iq^2$ except on the last $t_i^*/q$ of each wing. In that collar write $r\in[0,t_i^*]$ for dimensionless distance toward the free edge and set
$$
 \phi_i=1+\frac{\nu_i}{4-3\nu_i}(r/t_i^*)^4,\qquad
 n_i=D_iq^2\left(1+\frac{\phi_i''''-2\phi_i''}{\phi_i}\right).
$$
Use $\phi_i=1$ elsewhere. Then
$$
 \boxed{\text{H1, H2 and H10 hold with exactly the same costs and cells.}}\tag{H17}
$$

In fact the first three derivatives match at the collar entrance. At the tip $\phi_i''=\nu_i\phi_i$ and $\phi_i'''=(2-\nu_i)\phi_i'$ since $(t_i^*)^2=6/(2-\nu_i)$. Throughout the collar $0\le\phi_i''/\phi_i\le\nu_i$ by monotonicity of $r^2/(1+c r^4)$ when $c r^4<1$. The load ratio is strictly positive and at most $1+24/(5\cdot 9)<4(1-\nu_i^2)$ because the quartic amplitude is below $1/5$ and $(t_i^*)^2\ge3$. Thus higher harmonics pass the strict test.

Set $d_i=0$ temporarily in the band. Each $\phi_i$ is a stationary fundamental field of its single sheet. Apply H15 to this one sheet without springs. The outward derivatives are nonnegative, the derivative coefficient is at least $(1-2\nu_i)\phi_i^2$, and the only fundamental zero is a multiple of $\phi_i$. Restoring $d_i$ adds precisely the H1 potential on the band where every $\phi_i=1$. Thus the carrier tests, matrix sufficiency, reaction identities and component gaps in H1–H2 and H10 hold with transverse profiles $\phi_i$. The local lower perturbations lie inside the flat part, and the tensor calculation of §5 preserves H5 for every sheet. The mean harmonic is unchanged. This proves H17. The same argument works with different outer wing lengths if every collar fits and the installation band is common. H12–H16 and H17 relax different data restrictions. H17 retains a shaped axial resultant, while H12–H16 use uniform axial resultants with correlated material data.
