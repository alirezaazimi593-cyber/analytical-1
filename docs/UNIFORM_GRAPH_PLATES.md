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

## 8. A free boundary selected by the prescribed material data

We now allow the saturated band to detach from the outer rows. This removes the equality tuning of H13 on an **open set** of two-sheet data. Use §1 with one bilateral edge. The Poisson ratios and the two constant axial resultants are inputs. The output contains four line masses and a proper central area band. All lengths in the transfer below are in the $s$ coordinate.

Take input germs $\delta_i=\tau\lambda_i+O(\tau^2)$, $\nu_i=\tau c_i+O(\tau^2)$, $D_i=D_i^0+O(\tau)$ analytic at zero, with $D_i^0,c_i>0$, $\lambda_1<0<\lambda_2$ and $D_1^0\lambda_1+D_2^0\lambda_2>0$. Equivalently the scaled inputs $(D_i,\delta_i/\tau,\nu_i/\tau)$ can be treated as independent parameters near these leading values. Define
$$
 t=\frac{-D_1^0\lambda_1}{D_1^0\lambda_1+D_2^0\lambda_2},\quad
 a=(t+1,t),\quad \kappa=-D_1^0\lambda_1 a_1=D_2^0\lambda_2 a_2,\quad
 P_0=\kappa(1/D_1^0+1/D_2^0).
$$
For $u=\sqrt2$ put
$$
 S(x)=\sinh(ux)/u,\quad C(x)=(\cosh(ux)-1)/2,\quad
 V(x)=(S(x)-x)/2,\quad W(x)=(C(x)-x^2/2)/2 .
$$
Thus $W'=V,V'=C,C'=S$. Define $j(x)=W(x)/V(x)$ for $x>0$, $j(0)=0$, and
$$
 \Phi(x)=C(T+x)-j(x)S(T+x)-(T+x-j(x))S(T),\qquad
 \xi=(a_1c_1-a_2c_2)/P_0 .
$$
The input screen and leading half-width are
$$
 \boxed{\Phi(0)<\xi<\Phi(B),\qquad
 x_0=\Phi^{-1}(\xi),\qquad b_0=B-x_0.} \tag{H18}
$$
This is a sufficient test, not a classification outside the interval. Both endpoints of the screen are explicit. The monotone inverse is a scalar transcendental root with bisection brackets of length $B2^{-n}$ after $n$ steps.

**Monotonicity proof.** The ratio $C/V$ decreases strictly since
$C^2-SV=[ux\sinh(ux)-2(\cosh(ux)-1)]/4>0$ by the power series. Hence $V(x)/C(x)$ increases, and $j(x)$ is its average with positive weight $C$ over $(0,x)$. Thus $0<j(x)<V(x)/C(x)<x$ and $j'=1-jC/V>0$. Differentiation gives
$$
 \Phi'=j\{(C(x)/V(x))[S(T+x)-S(T)]-\cosh(u(T+x))\}>0 .
$$
Indeed after multiplication of the braces by $V(x)$ the coefficients of $\cosh(uT)$ and $S(T)$ are respectively $CS-V\cosh(ux)=(x\cosh(ux)-S)/2$ and $2(C^2-SV)$, both positive. Also $j(x)=x/4+O(x^3)$ and $\Phi(0)=C(T)-TS(T)<0$.

### 8.1. Exact equations and invertibility

At nonzero $\tau$ solve for five unknowns $z,h,p,r,x$, starting at $z=t$, $x=x_0$. Write $b_*=B-x$. Start the common central transfer of §2 at amplitudes $(z+1,z)$, curvature $\tau h$, slopes and third derivatives zero. Use its weighted common equation only until $b_*$. Beyond that point solve the homogeneous individual equations all the way to $H$. At $b_*$ and $B$ keep the first three state entries continuous and apply third derivative jumps
$$
 -\tau p(1/D_1,-1/D_2),\qquad
 -\tau r(1/D_1,-1/D_2)
$$
respectively. In addition to the two free moment and two free shear conditions impose $U_1(B)-U_2(B)=1$. Divide all five residuals by $\tau$. Their singularities are removable since the zero-order transfers are constant for all five unknowns. No fitted edge restraint enters these equations.

In the limiting shear equations the weighted sum is
$-H[D_1^0\lambda_1(z+1)+D_2^0\lambda_2 z]$. Its derivative fixes $z$. With this sum zero the central curvature increment is $h\cosh(us)$. The first shear equation gives $p+r=\kappa(T+x)$. The gap increment on the unloaded connector interval $s=b_*+y$, $0\le y\le x$, is
$$
 P_0\{W(y)-(p/\kappa)V(y)\}.
$$
Indeed its equation is $\mathscr L g_1=P_0$ with zero initial value, slope and curvature and initial third derivative $-P_0p/\kappa$. Thus the return condition fixes $p=\kappa j(x)$ and $r=\kappa(T+x-j(x))$. The two tip curvature increments equal
$$
 h\cosh(uH)-\lambda_i a_i C(T+x)
 -\frac{\epsilon_i}{D_i^0}[p S(T+x)+r S(T)],\qquad
 (\epsilon_1,\epsilon_2)=(1,-1).
$$
Set these equal to $a_i c_i$. Their difference is H18 and either remaining equation fixes $h$. This triangular elimination proves nonsingularity: the successive pivots are nonzero by the weighted sum assumption, the first shear coefficient, $V(x_0)>0$, $\Phi'(x_0)>0$ and $\cosh(uH)>0$. By the analytic implicit function theorem these equations determine a unique nearby branch. The coefficient recursion of §2 applies to the five **divided** residuals. This is uniform on compact subsets of the strict input region by finite covering and local uniqueness.

### 8.2. Global certificate, uniqueness and sharp count cost

Let $g=U_1-U_2$. In the central interval $g=1$. In the open gap interval the first-order correction is strictly negative since $j(y)<j(x_0)$ there. To make the sign uniform up to both ends use $v=y/x$ and divide $(g-1)/\tau$ by $v^3(1-v)$. The exact zero jets at the inner end and the return condition make this quotient continuous jointly in $v,\tau$, including the endpoints. Its limit is strictly negative at zero by the initial third derivative and at one by $V(x_0)j'(x_0)>0$. Therefore $0<g<1$ between the central band and the outer row. Both amplitudes remain positive. There is no exposure restriction outside the permitted strip.

With $s=q(y-b/2)$ and physical area $dz_{\rm ph}=dx_{\rm phys}\,dy$ the unique optimum is
$$
 \boxed{\begin{aligned}
 d\mu_*={}&1_{|s|<b_*}k_A(s)\,dz_{\rm ph}\\
 &+q^3\tau\,dx_{\rm phys}
 \sum_{\pm}\{p\,\delta_{b/2\pm b_*/q}(dy)+r\,\delta_{b/2\pm B/q}(dy)\},\\
 k_A(s)={}&-q^4D_1(\mathscr L U_1+\delta_1 U_1)
          =q^4(\tau\kappa+O(\tau^2)).
 \end{aligned}} \tag{H19}
$$
All five parts are positive. The jump signs give stationarity for the two phases as in H14. Stability follows from H15 since the derivative coefficient tends uniformly to $a_i^2$, the tip terms of size $O(\tau)$ are absorbed by the trace bound, the two sheets are connected on positive area, and the higher-mode screen holds by continuity. The two distinct outer rows control the relative affine motions. Thus no untested mode is omitted. Summed phase exposure is $g^2\le1$, equal to one exactly where stiffness is installed. Equality of any competitor's cost forces support there, then polarization of the two zero fields as in H14 forces the entire measure since the jump in displacement between sheets is one on this set. This proves global uniqueness, including against longitudinally varying measures.

The exact cost is $(2L/q)\int_0^{b_*}k_A(s)\,ds+2Lq^3\tau(p+r)$, with leading value $2Lq^3 H\tau\kappa$. The area and line fractions tend respectively to $(B-x_0)/H$ and $(T+x_0)/H$. At each fixed small positive $\tau$,
$$
 \boxed{\lim_{N\to\infty}N^2(K_N-K)=
 \mathcal Q_2(1/D_1+1/D_2)
 \left[\frac{2L}{q}\int_0^{b_*} k_A^{2/3}\,ds\right]^3 .} \tag{H20}
$$
For the lower bound in §5 use clamped tests inside the central open band only. Outside it the unused exposure subtracts a nonnegative slack from the summed available excess. For the upper bound discretize all four rows by the same sublinear count construction of §5 and restrict the smooth area rules and their reserve to the central band. On every installation the carrier difference is exactly one times its phase. Thus the direct error, residual and strengthening proof of H16 applies. Count density is proportional to $k_A^{2/3}$ there. In particular the ordered limit of the coefficient divided by $\tau^2$ is $\mathcal Q_2(1/D_1^0+1/D_2^0)q^8\kappa^2[2L(B-x_0)/q]^3$. As $\xi\uparrow\Phi(B)$ with the other leading factors fixed, this last expression vanishes cubically in $\Phi(B)-\xi$ by the positive derivative. No uniform transition for simultaneous $N,\tau,\xi$ limits is implied.

### 8.3. Equal material constants and prescribed uniform stress

Take $B=1$, $T=1/100$, $\lambda_1=-1$, $\lambda_2=2$, $D_1^0=D_2^0$ and $c_1=c_2=1/25$. Then $t=1$, $P_0=4$, $\xi=1/100$. The rational enclosure in [Benchmarks](BENCHMARKS.md) verifies H18 and $0.200<x_0<0.201$. For any fixed $E,\sigma,q>0$, use the same Young modulus and $\nu=\tau/25$ on both sheets and thicknesses
$$
 t_i=\sqrt{\frac{12(1-\nu^2)\sigma}{E q^2(1-\tau\lambda_i)}} .
$$
The identities $D_i=Et_i^3/[12(1-\nu^2)]$, $n_i=\sigma t_i$ give exactly the prescribed $\delta_i=\tau\lambda_i$. The different thicknesses are fixed before optimizing. The strict screen and local invertibility also allow small independent changes of the scaled material and load inputs. This provides an equal-material, uniform-stress existence result with different thicknesses and positive clearance. It does not certify a particular finite value of $\tau$, identical thicknesses, or a unilateral staggered lap.

## 9. Five regimes and the exact switching curves at small contrast

The construction actually classifies the two-sheet problem locally across the entire scaled mismatch axis. Use the exact scaled parameters $\lambda_i=\delta_i/\tau$, $c_i=\nu_i/\tau$ and the actual $D_i$ in §8's definitions of $t,a,\kappa,P_0,\xi$. Fix $B,T,D_i,\lambda_i,c_2$ and vary $c_1=(P_0\xi+a_2 c_2)/a_1$. The following assertion is uniform on any **fixed compact** mismatch interval as $\tau\downarrow0$ with the strict leading sign assumptions of §8. Only inputs with $0<\nu_i<1/2$ are used physically. The construction can be continued mathematically through bounded negative scaled $c_1$ when a switching value falls outside the physical interval. It also holds locally uniformly in the other parameters away from degeneracy.

Put $Z(y)=\cosh(uy)$ and $\Psi(y)=C(y)-yS(y)$. There are four ordered analytic switching values $\xi_i(\tau)$ with initial values
$$
 \boxed{\begin{aligned}
 \xi_1(0)&=\Psi(H),&\xi_2(0)&=\Psi(T),\\
 \xi_3(0)&=\Phi(B),&
 \xi_4(0)&=C(H)-H S(T)-Z(H)W(B)/C(B).
 \end{aligned}} \tag{H21}
$$
In the table a cut is $s=\pm B$, an inner row is $s=\pm b_*$, and the center is $s=0$. Each positive-length area interval has strictly positive density throughout its interior.

| Mismatch at the actual $\tau$ | Unique support | Count exponent |
|---|---|---|
| $\xi\le\xi_1$ | center only | 3 |
| $\xi_1<\xi<\xi_2$ | central area and its two inner rows | 2 |
| $\xi=\xi_2$ | full permitted area and both cuts | 2 |
| $\xi_2<\xi<\xi_3$ | central area, its two inner rows and both cuts | 2 |
| $\xi_3\le\xi<\xi_4$ | center and both cuts | 3 |
| $\xi\ge\xi_4$ | both cuts only | 3 |

This is a classification in a small-contrast family. No monotonic progression in applied stress for an arbitrary fixed geometry is assumed. Below we specify the exact switches by transfers, including the points where a support component disappears.

### 9.1. Parametrization and leading signed gaps

Use the two free moment and two shear equations divided by $\tau$ as before. In a half-strip a center row of half strength $q^3\tau p$ means initial third derivatives $-\tau p(1/D_1,-1/D_2)$, since even extension doubles the jump. Each cut has strength $q^3\tau r$. In row-only solutions start the second derivatives at $\tau(h+P_0 b',h)$, writing $b'$ for a scalar curvature parameter, not a derivative of the width. Use central amplitudes $(z+1,z)$ unless specified otherwise. On free pieces use the individual homogeneous propagation. Determine $c_1$ as an output and thus determine $\xi$. In all charts below the unknown common amplitude $z$ is fixed to first order by the weighted shear sum, a remaining point reaction by the first shear, $h$ by the second moment and $c_1$ by the first moment. All pivots are nonzero by §8. When another equation is needed it is stated explicitly. The signed gaps below are limits of $(g-1)/(\tau P_0)$.

1. **Center only.** Set $r=0$ and prescribe $b'\le0$. To leading order $p=\kappa H$, the signed gap on $[0,B]$ is $b'C(y)+W(y)-HV(y)$ and $\xi=\Psi(H)+b' Z(H)$. The gap correction is strictly negative away from zero because $j(y)<y\le B<H$. The exact first switch is the value at $b'=0$.

2. **Area without cut rows.** Use the central transfer up to $B-x$, $0\le x\le B$, prescribe $r=0$ and solve for $p$. Now $p=\kappa(T+x)$ at leading order. On the interval from the inner row to the cut the signed gap is $W(y)-(T+x)V(y)$, $0\le y\le x$. It is negative for $y>0$. The leading mismatch is $\Psi(T+x)$, strictly decreasing since $\Psi'(y)=-y Z(y)$. The endpoint $x=B$ matches chart 1 at zero curvature difference. At $x=0$ the row lies on the cut, defining the exact second switch.

3. **Area with both cut rows.** Prescribe $x\in[0,B]$ in §8. In place of solving for $x$ solve for $c_1$. Divide the return equation by $\tau x^3$ using the triple zero at the inner end. At $x=0$ use analytic continuation. The additional pivot in $p$ is $-P_0 V(x)/(\kappa x^3)$ in the limit, nonzero even at zero. Thus $\xi=\Phi(x)+O(\tau)$ analytically through both endpoints. At $x=0$ the divided equation gives exactly $p=0$, so $r$ now supplies the same entire cut reaction as in chart 2. At $x=B$ the two inner rows become one center row, defining the third switch.

4. **Center and cuts.** Use $z+1,z$ at zero. Prescribe the fraction $v=p/(p+r)$ and impose $g(B)=1$, solving also for $b'$. At leading order $p+r=\kappa H$ and
$$
 b'=\frac{vH V(B)-W(B)}{C(B)},\qquad
 \xi=C(H)-H S(T)+b' Z(H)-vH[S(H)-S(T)] .
$$
The additional pivot is $P_0 C(B)>0$ in the return equation after shear elimination. The range is from $v=0$ to the **actual** chart 3 terminal fraction, equal to $j(B)/H+O(\tau)$. The latter gives exactly $b'=0$ by uniqueness. The derivative of the leading $\xi$ in $v$ is negative by the positive braces in §8's derivative of $\Phi$. The signed gap $b'C(y)+W(y)-vH V(y)$ is linear in $v$. At the upper limiting fraction it is negative on $(0,B)$ by §8. At zero fraction it is negative there because $W/C=(W/V)(V/C)$ is strictly increasing. At $v=0$ only the cuts carry force. This defines the fourth switch.

5. **Cuts only.** Set $p=0$, prescribe $l\ge0$ and change the central amplitudes to $(z+1-\tau P_0 l,z)$. Impose $g(B)=1$. To leading order $r=\kappa H$, $b'=(l-W(B))/C(B)$ and $\xi=C(H)-H S(T)+b' Z(H)$. The signed gap is the zero-fraction profile of chart 4 plus $l(C(y)/C(B)-1)$. It is negative on $[0,B)$ for $l>0$. The mismatch increases strictly with $l$.

### 9.2. Why this remains a partition at positive contrast

The transfers and all divided equations above are analytic at zero. Use compact parameter ranges covering the chosen mismatch interval, extending the finite charts a little across their endpoints. Invertibility of the displayed leading systems gives analytic solutions with convergence of their parameter derivatives of every fixed order. At a shared endpoint the same physical transfer solves both systems, so local uniqueness identifies the actual values. The leading slopes in charts 1, 2, 4 and 5 stay strictly signed. Chart 3 has a vanishing initial slope. Here $\partial_x\xi(0,\tau)=0$ **exactly**: holding $z,h,c_1$ fixed, shortening the central propagation by $x$ and replacing its last length by free propagation changes the state at $B$ to first order only in the third derivatives. The difference there has zero $D$-weighted sum by the common equation. The first variation of $p$ also changes only those same opposite force coordinates since $p(0)=0$. A change of $r$ cancels both variations, while $p'$ is fixed by the divided return equation independently of $r$. This solves the linearized system with $c_1'=0$. Since $\Phi''(0)=Z(T)/2>0$, analytic continuity gives strict increase for small $x>0$ and then on the remaining compact interval. The strict order in H21 follows from these leading monotonicities and $T>0$. This proves coverage and gives exact switching series by the implicit recursion of §2.

For sign preservation at moving endpoints the following details matter. The first two charts have negative cubic term at the emitting row, uniformly so in chart 2 since $T>0$. Chart 1 also has nonpositive initial curvature difference. In chart 3 the actual $p$ is positive for $x>0$ by its zero at zero and leading slope $\kappa/4$ there. In §8's return quotient divide additionally by $x^4$ when using $y=xv$. The Taylor series starts at $x^4$ since $p=O(x)$. At $x=0,\tau=0$ the normalized signed gap is $-v^3(1-v)/24$, so division by $v^3(1-v)$ preserves strict negativity through that corner. Chart 4 has $b'\le0$ exactly by the positive derivative in $v$ and its exact terminal zero. Near that end the center cubic term is uniformly negative. Elsewhere the quadratic term is strictly negative. At $B$ the return slopes of both limiting profiles are positive by strict positivity of $j'(B)$ and $(W/C)'(B)$, hence so are all intermediate slopes. Chart 5 has negative curvature near $l=0$, a nonpositive initial mismatch and positive return slope. Away from these endpoint neighborhoods all signs follow by compactness. The amplitudes stay positive and the signed gap stays above $-1$ in physical units ($g$ is uniformly close to one). All stated nonzero reactions stay positive by continuity and the exact zero-fraction parametrizations.

H15 now supplies stability and the phase certificate proves global uniqueness in every chart. For a center-only installation the relative affine tilt vanishing at the center has zero geometric work and survives in the mean harmonic. Keep it in the feasibility test. It is decoupled and invisible to the center grid in the recovery, so use the complementary inverse only on its orthogonal complement. For the other charts distinct levels control both affine coefficients. Every comparison is at fixed input before the count limit.

### 9.3. Sharp cost on the row side of the switches

On every positive area chart use H20, with the actual interval and existing rows. On the remaining charts write $m_i$ for the **total** stiffness of each distinct positive row (twice the half reaction at the center times $L$). Then
$$
 \boxed{\lim_{N\to\infty}N^3(K_N-K)
 =\frac{\zeta(3)L^2}{16\pi^3}(D_1^{-1}+D_2^{-1})
 \left(\sum_i\sqrt{m_i}\right)^4.} \tag{H22}
$$
Here are the changes needed to [U7–U9](ALL_TARGET_DISCRETENESS.md). Near-minimal measures converge weakly to the unique optimum by compactness. In disjoint fixed bands around the rows interpolate all actual points in each band by U7, with a smooth transverse cutoff equal to one near its row. For each phase perturb the two sheets by opposite shares of the interpolant times that phase and $-s_i/N^3$, with shares $D_j^{-1}/(D_1^{-1}+D_2^{-1})$ on sheet $j$. The difference of the two shares with their signs gives unit gap change. Summing phases removes their squared factors. The continuous first variation vanishes and the continuous row integral of each interpolant is zero. The competing linear term times $N^3$ tends to $-2\sum_i s_i m_i$ by interpolation, weak concentration, $g=1$ at the rows and the uniform sup bound. The base term is at most the cost excess. Compact support removes each Poisson determinant. Derivatives on phase or cutoff cost $o(N^3)$ before perturbation scaling by U7's first derivative bound and Cauchy–Schwarz. Thus if the limiting band fractions are $\alpha_i$ the quadratic contribution after scaling is at most $\sum_i s_i^2\alpha_i^3/[H_I L^2(D_1^{-1}+D_2^{-1})]$, $H_I=\zeta(3)/(16\pi^3)$. Optimize the $s_i$ and then the fractions to obtain H22, including an infinite lower bound for a missing fraction.

For recovery use uniform grids with fractions proportional to $\sqrt{m_i}$. Carrier products integrate exactly. The complementary inverse on high longitudinal harmonics has diagonal row response $L^2(D_1^{-1}+D_2^{-1})/(32\pi^3|n|^3)$ to leading order and negligible cross terms by the interior rescaling in U9, applied separately to the two sheets. The two compliances add because the forces are opposite. Fixed continuous row work is a bounded finite matrix perturbation producing only second-order resolvent errors at high harmonics. Summing the two shifted alias tails as in U9 gives half the right side of H22 per unit phase at scale $N^{-3}$. The first carrier block couples only to these high aliases. Norm convergence on the gapped complement and proportional strengthening as in H5 give the upper bound, with the invisible center tilt left decoupled. No assertion of a uniform count remainder across a switch is made.
