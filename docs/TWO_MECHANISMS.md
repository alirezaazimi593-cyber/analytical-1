# Uniform control of two nearby buckling loads by discrete connections

## Result and scope

Two rigid-connection modes can exchange order as a section or a screw pattern varies. The relevant observable is then a matrix of *reactions* at the connection coordinates. Its two eigenvalues determine the leading load shifts even at an exact crossing. Below we give the absolute error, reconstruct the complete field, and exhibit a class of four-piece sections for which all other mechanisms are separated analytically.

This theorem concerns finite compliance of an isolated pair at a fixed set of bounded bilateral observations. Stage 28 concerns a different simultaneous limit in connector count and total stiffness. An internal modal separation and a screw pitch are independent small parameters.

## Theorem

Let $V$ be a real Hilbert energy space after removal of common gauges. Assume the elastic form $B$ is coercive, $G\ge0$ is bounded and compact relative to $B$, and prestress is fixed up to a scalar load $s$. Let $C:V\to Z$ be a bounded surjection onto finitely many independent connection coordinates. Units and inner product on $Z$ are fixed. Dependent physical observations $D C$ give the stiffness $K=D^*K_{\rm phys}D$ on their range; assume $K>0$. Multiply it by $t>0$, dimensionless. The pencil has form
$$
 Q_s+t C^*KC,\qquad Q_s=B-sG .
$$
On $X=\ker C$ suppose the first pair $d_1\le d_2$ has $G$-orthonormal modes $u_i$; put $Ub=\sum_i b_i u_i$, $D_0=\operatorname{diag}(d_1,d_2)$. Choose an interval $I=[l,h]$, $0\le l<d_1\le d_2<h$, with
$$
 Q_s[f]\ge\alpha\|f\|_V^2,\quad
 F=\{f\in X:G(f,u_i)=0,\ i=1,2\},\quad s\in I,\quad \alpha>0 .
$$
A third constrained load strictly above $h$ gives this bound in the $B$-norm. Choose a lifting $CJ=I_Z$ and subtract its $G$-projection on $U$ so that $G(U,J)=0$. Since $Q_{d_i}(u_i,\cdot)$ vanishes on $X$, it factors uniquely as $r_i^TC$. Define
$$
 T_s=Q_s|_F,\quad L_sz=Q_s(Jz,\cdot)|_F,\quad
 M_s=J^*Q_sJ-L_s^*T_s^{-1}L_s,\quad
 A=K^{-1/2}[r_1,r_2],\quad V_s=K^{-1/2}M_sK^{-1/2}.
$$
Let $a=\|A\|,\ v=\sup_I\|V_s\|$, finite by coercivity. For $t>v$ put
$$
 H=D_0-t^{-1}A^*A,\qquad \varepsilon=\frac{a^2v}{t(t-v)} .
$$
If the intervals $[\lambda_i(H)-\varepsilon,\lambda_i(H)+\varepsilon]$ are interior to $I$, the first two finite-stiffness loads $s_i$ are the only loads in $I$, counted with multiplicity, and
$$
 \boxed{|s_i-\lambda_i(H)|\le\varepsilon,\qquad i=1,2.}
$$
For a rigid pair a distance at least $m>0$ from the endpoints, $t>v+a^2/m$ suffices. Neither threshold contains $(d_2-d_1)^{-1}$. Uniformity across geometries requires uniform $a,v$ and endpoint margins. Both $a^2$ and $v$ scale with $\|K^{-1}\|$, so the thresholds on $t$ are relative to the weakest connection stiffness. A family of patterns with arbitrarily weak individual screws needs a uniform bound on $\|K^{-1}\|$ before the thresholds are uniform.

### Proof and field recovery

Write any field uniquely as $Ub+f+Jz$. The $b,f$ block is zero by the rigid eigen-equations. Its $b,z$ block is $[r_1,r_2]^T$ at every $s$ by the choice of lifting. Complete squares in $f$ and in $z$. The eliminated blocks $T_s$ and $K^{1/2}(tI+V_s)K^{1/2}$ are positive. The remaining form at fixed $b$ is exactly
$$
 P(s)=D_0-sI-A^*(tI+V_s)^{-1}A .
$$
The full negative index and nullity equal those of $P(s)$. The resolvent identity bounds $\|P(s)-(H-sI)\|$ by $\varepsilon$. Moreover $G[Ub+f+Jz]=|b|^2+G[f+Jz]$; minimizing at fixed $b$ yields $P(s')\preceq P(s)-(s'-s)I$ for $s'>s$. Each ordered continuous eigenvalue therefore crosses zero once, in its stated interval. At $l$ the full form is positive, excluding earlier loads by monotonicity. This proves the count, even when both brackets overlap. The threshold follows from $\|D_0-H\|+\varepsilon\le a^2/(t-v)$.

For $b\in\ker P(s)$, the reconstructed field is $Ub+Jz-T_s^{-1}L_sz$, where $z=-K^{-1/2}(tI+V_s)^{-1}Ab$. If the predicted splitting $g=\lambda_2(H)-\lambda_1(H)>\varepsilon$, then $|s_i-\lambda_i(H)|\le\varepsilon$ puts the opposite eigenvalue at distance at least $g-\varepsilon>0$ from $s_i$, and projection on the opposite eigenvector bounds $\sin\angle(b,b_i(H))\le\varepsilon/(g-\varepsilon)$. At coalescence the pair remains identifiable even if an individual direction is undetermined.

Write $p_{ij}=r_i^TK^{-1}r_j$, $h_i=d_i-p_{ii}/t$. The closed prediction is
$$
 \lambda_\pm=(h_1+h_2)/2\ \pm\sqrt{(h_1-h_2)^2/4+p_{12}^2/t^2}.
$$
The common virtual work of the two reaction patterns controls mixing. A symmetry separating them into different invariant sectors suppresses mixing exactly. A zero cross term only at leading order permits higher-order coupling. The formula is explicit given the rigid reactions. Obtaining those reactions for a new arbitrary section still requires its rigid boundary-value problem.

## A four-piece folded section with an analytically certified pair

Take two identical flat covers of width $b$, thickness $t_f$, and two folded side channels with return flanges and facet thicknesses at least $t_s$. Each cover overlaps the returns. Clamp incremental displacement and slope at $x=0,L$. Disjoint screw footprints of positive area fit strictly inside the four laps and in end zones $x\le e$ or $x\ge L-e$, $0<e<L/2$. Use prescribed uniform compressive stress, tied (bilateral) laps and positive elastic bilateral screw stiffness. The laps carry no unilateral contact constraint, so a mode and its negative are both admissible; in a physical gap-free lap one sign of the cover trial field below would press into the return flange. The certificate therefore concerns the bilateral model. A unilateral interface needs a separate argument on the compatible cone, where the pair may reduce to a single mode. All facets have isotropic $E$ and $0<\nu<1/2$. Folds have displacement and angle compatibility. This section models cover, web and flange deformations including eccentric slip at the sheet surfaces.

On each facet use positive plane-stress membrane energy on $H^1$ and the Kirchhoff–Love bending form on $H^2$,
$$
 D_j\!\int[(w_{yy}+\nu w_{xx})^2+(1-\nu^2)w_{xx}^2+
 2(1-\nu)w_{xy}^2],\quad D_j=Et_j^3/[12(1-\nu^2)] .
$$
The geometric form in this model is $\sum_j t_j\int w_{j,x}^2$. A footprint averages the relative physical displacements $u^\parallel+w n-\zeta\nabla w$ at the two surface offsets, in a common frame with bounded weight. These observations are bounded in the stated energy spaces. Clamping gives coercivity by Korn and plate inequalities, and facetwise compact embedding gives relative compactness of $G$. Tangential initial-stress terms, an active contact cone or a different end restraint require a new isolation argument.

Put $A_j=Et_j^2/[12(1-\nu^2)]$ for $j=f,s$, $q=2\pi/L$. Define
$$
 U_*=A_f[2\pi/(L-2e)]^2,\qquad
 L_*=\min\{A_s(1-\nu^2)q^2,\;
 A_f(1-\nu^2)[8\pi/(3L)]^2,\;
 A_f[(1-\nu^2)q^2+2(1-\nu)(\pi/b)^2]\}.
$$

**Isolation certificate.** If $U_*<L_*$, then $d_1\le d_2\le U_*<L_*\le d_3$. For $U_*<h<L_*$ the theorem applies with $\alpha=1-h/L_*$ in the $B$-norm. In a cover-exchange symmetric assembly there is one mode in each parity sector.

**Upper bound.** Give one cover the transverse-uniform field $1-\cos[2\pi(x-e)/(L-2e)]$ between the two end zones and zero elsewhere. Both the field and its slope match at the cuts. It costs zero connector and membrane energy, and its quotient is $U_*$. The two disjoint cover trials span a plane of that quotient.

**Lower bound.** The clamped longitudinal inequality for $\int|w''|^2/\int|w'|^2$ has first value $q^2$. Its determinant factors as $\sin(z/2)[2\sin(z/2)-z\cos(z/2)]$, $z=L\sqrt\lambda>0$. The second root $2\xi$ satisfies $\tan\xi=\xi$, $4\pi/3<\xi<3\pi/2$. Impose one condition per cover, making its transverse mean derivative-orthogonal to the first longitudinal shape. The mean then obeys the second longitudinal bound. The mean-zero fluctuation obeys the first bound and transverse Poincaré applied to $w_x$ adds $2(1-\nu)(\pi/b)^2$. On each side facet retain the first longitudinal bound. Discarding the nonnegative remaining terms yields $B\ge L_*G$ on a subspace of codimension at most two, including after rigid screw constraints. Min–max proves the claim. Under reflection the trial plane supplies both parities and the total count is two.

For example take $\nu=3/10,\ e/L=1/20,\ b/L\le1/5,\ t_s/t_f\ge3/2$. In units $A_fq^2$, $U_*=100/81$, and the three lower bounds are at least $(91/100)(9/4),(91/100)(16/9),91/100+(7/5)(25/4)$, respectively. All exceed $100/81$. Strictness gives a nonempty open family. These are sufficient geometric inequalities. The periodic four-angle section in [stages 24–28](STAGES_24_28.md) uses different prestress terms and end conditions; its reported first load alone cannot certify a pair or its separation from a third load.

## Endpoint formula and a two-sided enclosure without a load sweep

With the fixed lift $J$ above, $z^*M_s z=\inf_{f\in F}Q_s[Jz+f]$. As $G\succeq0$, every function in this infimum decreases with $s$. Congruence with $K^{-1/2}$ gives $V_h\preceq V_s\preceq V_l$. For Hermitian matrices the norm is the maximum absolute Rayleigh value, hence
$$
 v=\max(\|V_l\|,\|V_h\|).
$$
In fact $t+\lambda_{\min}(V_h)>0$ suffices for positive port elimination on the whole interval. With $H_x=D_0-A^*(tI+V_x)^{-1}A$ for $x=l,h$, inverse order gives $H_h\preceq P(s)+sI\preceq H_l$. When the two crossings lie inside $I$, their ordered loads therefore obey $\lambda_i(H_h)\le s_i\le\lambda_i(H_l)$. Strict lower and upper endpoint margins for these enclosures imply the crossing count directly by the monotonicity proof. This uses two evaluations of the complementary response and no separation of the two internal loads.
