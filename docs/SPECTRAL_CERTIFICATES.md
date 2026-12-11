# Identifying a first buckling load from analytical data

## Two overlapping strips

Let $q_m=2\pi m/L$ and fix a nonzero longitudinal harmonic. For scalar bending on a single interval or a fully compatible lap, the energy has the weighted form
$$
 B_m=D_s\int w(y)\{|W''-\nu q_m^2 W|^2+(1-\nu^2)q_m^4|W|^2+
               2(1-\nu)q_m^2|W'|^2\}\,dy,\qquad
 G_m=tq_m^2\int w(y)|W|^2\,dy .
$$
Here $w=1$ for a single sheet. For **co-located** sheet fields identified throughout the lap, $w=2$ there and one elsewhere on the joined interval of width $b_c=2b-o$. Continuity of $W,W'$ follows from the $H^2$ overlap constraint. No parallel-axis composite increment is present in this two-strip model. For any allowed widthwise shape,
$$
 \sigma_m\ge {Et^2\over12}q_m^2 .
$$
This also holds for separate sheets with additional positive scalar springs or constraints, by summing the individual inequalities. $m=0$ carries no longitudinal geometric energy. The inequality screens all $|m|\ge2$ in the reported reference interval.

For a single strip impose the one condition $\int W=0$. Poincaré and min–max give a lower bound on the second transverse eigenvalue of harmonic $m$ of
$$
 {Et^2\over12}q_m^2+{2(1-\nu)D_s\over t}(\pi/b)^2 .
$$
For full lap compatibility impose $\int wW=0$. The weighted variance is the minimum of $\int w|W-c|^2$ in $c$; testing the unweighted mean and using $1\le w\le2$ bounds it above by $2(b_c/\pi)^2\int w|W'|^2$. Thus the second transverse lower bound is $Et^2q_m^2/12+(1-\nu)D_s(\pi/b_c)^2/t$. The audit's 26.787119 and 5.111820 MPa apply per transverse problem at $m=1$. On the full real periodic domain sine/cosine multiplicity remains.

For the compatible strip propagate the state with displacement and slope continuous and weighted moment $wD_s(W''-\nu q_m^2W)$ and weighted shear $wD_s(W'''-(2-\nu)q_m^2W')$ continuous at lap junctions. Both force components vanish at the two external free edges. The associated two-by-two end determinant gives the roots. For two rigid *line* ties of separate strips, at a load away from a free-strip pole the characteristic matrix is the two-by-two full free compliance $C(B_m-\sigma G_m)^{-1}C^*$ with row traces in common coordinates. A zero eigenvalue gives a rigid constrained mode by the reaction equation. Its constrained negative index is
$$
 n_-(Q|_{\ker C})=n_-(Q)-n_-(CQ^{-1}C^*)-n_0(CQ^{-1}C^*)
$$
for invertible $Q$, independent constraint rows and finite negative index. This follows by the two block decompositions of the bordered constraint system. Consequently, counting negative directions just below and above a root distinguishes a first root from later ones. Exact coincidences with free poles require projection or the original bordered equations.

## Periodic four-angle section

For the four-angle model retain its membrane and rotary prestress terms, the correct composite segment properties and its corner and eccentric interface transformations. The scalar two-strip comparison above cannot be substituted for this model. There is an exact alternative to selecting a root of the wall determinant by a sign change. For a fixed longitudinal/symmetry sector let $B>0$ be its unloaded elastic form after genuine gauges, and $G=J^*J$ its nonnegative prestress work (including physical weights). Set $T=JB^{-1}J^*$. Assume $T$ is trace class and nonzero in the sector. On bounded transverse intervals the usual membrane $H^1$-to-value and bending $H^2$-to-slope embeddings are Hilbert–Schmidt in one dimension: the squared singular values are bounded by a constant times $n^{-2}$ by the Fourier interval embedding. Bounded coefficient multipliers and finitely many facet matching conditions preserve this property for fixed axial harmonic. This argument requires $G$ to involve at most transverse values of membrane fields and first transverse derivatives of bending fields. A different prestress form needs a fresh check.

For $p\ge1$ let $s_p=\operatorname{tr}(T^p)$. Then an exact closed-limit enclosure for the first positive load is
$$
 (s_p)^{-1/p}\ \le\ \sigma_{1,m,\chi}\ \le\ {s_p\over s_{p+1}},\qquad
 \lim_{p\to\infty}(s_p)^{-1/p}
 =\lim_{p\to\infty}{s_p\over s_{p+1}}=\sigma_{1,m,\chi}.
$$
Indeed for the eigenvalues $\mu_i\ge0$ of $T$, $\mu_1^p\le s_p$ and $s_{p+1}\le\mu_1 s_p$. Both bounds converge by factoring out $\mu_1^p$ and dominated convergence, including repeated top modes. One may use $p\ge2$ and obtain $s_p$ directly as the integral over the cyclic product of $p$ matrix kernels $JB^{-1}J^*$ with trace over component indices. All Green blocks come from the **unloaded** piecewise constant transfer matrices with the section's actual interface maps. On ordered integration simplices these are finite combinations of exponentials and polynomials, with confluent limits at repeated roots. The enclosure therefore needs no search for roots at positive load. A finite-sector minimum of the lower and upper bounds brackets the minimum across those sectors; an analytical high-harmonic lower bound must still exclude the rest. For an independent decimal certificate, exhibit a lower bound for *every* sector and an upper bound in an attaining sector inside the claimed bracket.

The stage-25 and stage-26 numbers remain source-reported. These analytic enclosures prove how the first load can be identified independently. No new table of sector-wise inequalities at the two quoted decimal endpoints has been established. The [stage record](STAGES_24_28.md) specifies the respective high-harmonic screens and kinematics.

## Closed evaluation of trace moments by block exponentials

For each fixed axial and cyclic sector, put the unloaded wall equations in a first-order state with piecewise constant propagation and physical work-conjugate displacement/force coordinates. Denote the local state propagator by E_i(y)=exp(y A_i); use the exact corner/interface maps to define the global transfer. The inverse with specified sector boundary conditions is built by variation of constants and inversion of the finite boundary matching matrix. For an observation J involving values and first transverse derivatives, its kernel J B^-1 J* has on each pair of wall intervals (and each triangular half for coincident intervals) a finite sum of products of matrix exponential entries with constant coefficients. This follows by propagating the unit generalized work jump and applying the two observation maps; a derivative source must be obtained from its virtual work, not treated as a scalar transverse force.

For a trace product of p kernels partition the p-fold integration domain at all material interfaces and order the integration coordinates within each interval. Multiply matrix entries using tensor products: exp(Ax) tensor exp(Bx)=exp((A tensor I+I tensor B)x), and reverse propagation uses -A. The resulting integrands are finite linear combinations of products exp(M_i x_i) in their own variables, with contractions of constant tensors. Nested integrals can be evaluated without diagonalization or division by eigenvalue differences. In particular
$$
 int_0^l e^{A(l-x)} C e^{B x},dx
 = [exp(legin{pmatrix}A&C\0&Bend{pmatrix})]_{12}.
$$
Repeated application, or an upper triangular block system for all ordered variables, evaluates every ordered-simplex product. Constants and polynomial factors use zero or nilpotent blocks. Matrix exponential remainder bounds and rational/interval boundary solves as in STRIP_RESOLVENT certify each trace, with interval radii propagated through the moment quotients or the two-dimensional test of THREE_EXTENSIONS. This supplies a finite analytical procedure for each fixed p without modal truncation; it can be expensive at large p and no complexity claim is made.

The input still must be the actual wall state, physical interface maps, prestress work and cyclic sector of the source. No sector moment values for the two historical four-angle decimal brackets have been computed in this continuation. See VALIDATION_PROTOCOL for the required input and acceptance tests.


## A work-conjugate eight-state wall transfer and an independent high-harmonic screen

The following construction specifies a new analytical implementation route for the compatible folded model. It assumes linear Kirchhoff–Love kinematics, homogeneous isotropic wall segments, prescribed uniform axial stress sigma through each segment, and the full translational plus rotary initial-stress work induced by the displacement \( (U-z w_x,V-z w_y,w)\). If the original source used a different geometric form, its numerical certificate must use that form instead. This derivation does not identify the missing source parameters or certify its decimal brackets.

Let A be steel thickness per unit midsurface width and I its second moment about the chosen neutral surface, with zero first moment. On a single layer A=t, I=t³/12; on co-located locked double layers A=2t,I=2t³/12; on contiguous separated locked double layers A=2t,I=8t³/12. Set C=EA/(1-nu²), mu=EA/[2(1+nu)], D=EI/(1-nu²). Use q=2pi m/L>0, complex amplitude \(U=i u\) and transverse amplitudes v,w, all allowed complex after that phase change. With squared moduli and real cross work the target energy per longitudinal normalization is
$$
 \begin{aligned}
 Q_m={}&\int[
 C(q^2|u|^2+|v'|^2-2\nu q\Re(\bar u v'))
 +\mu|u'+qv|^2-\sigma A q^2(|u|^2+|v|^2)\\
 &+D(|w''-\nu q^2w|^2+(1-\nu^2)q^4|w|^2
       +2(1-\nu)q^2|w'|^2)\\
 &-\sigma q^2\{A|w|^2+I(q^2|w|^2+|w'|^2)\}]dy.
 \end{aligned}
$$
Dropping the I term gives a translational-only prestress variant, not an identical model. The factor L (or L/2 for real cosine/sine) is common to both forms and cancels in a sector load.

Define work-conjugate displacement coordinates \(x=(w,\theta,u,v)^T\), \(\theta=w'\), and forces \(f=(P,M,T,N)^T\) by
$$
 M=D(w''-\nu q^2w),\quad
 P=[2D(1-\nu)-\sigma I]q^2 w'-M',\quad
 T=\mu(u'+qv),\quad N=C(v'-\nu q u).
$$
The boundary term in the polarized first variation (divide the variation of Q by 2) is \(\Re(\overline{\delta x}^T f)\) at the right minus the same at the left. The eight first-order equations are
$$
 \begin{array}{ll}
 w'=\theta,& \theta'=\nu q^2 w+M/D,\\
 u'=T/\mu-qv,&v'=N/C+\nu q u,\\
 P'=[D(1-\nu^2)q^4-\sigma(Aq^2+Iq^4)]w-\nu q^2M,
 &M'=[2D(1-\nu)-\sigma I]q^2\theta-P,\\
 T'=[C(1-\nu^2)-\sigma A]q^2u-\nu qN,
 &N'=qT-\sigma A q^2 v.
 \end{array}
$$
These equations follow by variation and integration by parts, not by fitting a dynamic stiffness. The state matrix is Hamiltonian in the canonical ordering (x,f): the x-to-x block is minus the transpose of the f-to-f block and the two off-diagonal blocks are symmetric. Hence its propagator \(E(\ell)=\exp(\ell\mathcal A)\) preserves the bilinear symplectic work form (the real coefficients also preserve its sesquilinear version). At an interface with fixed invertible displacement map J, use \(x_+=Jx_-\), \(f_+=J^{-T}f_-\) for consistently oriented propagation; outward tractions at a joint have opposite signs. The resulting map is symplectic. A neutral-surface shift z in this convention maps \(u\to u-zq w,\ v\to v-z\theta\), leaving w and theta unchanged. For a rigid fold use the actual orientation-induced transform of physical translations and the signed rotation about the longitudinal axis. A common nominal orientation is insufficient to specify eccentric corner shifts. With four identical oriented quarters the sector equation is det(F-chi I)=0, chi^4=1, as in STAGES_24_28. Complex roots, zero/pole ambiguities and determinant sign alone do not give a first-load count.

**Independent high-mode bound, without assuming a particular corner rotation.** The local bending form satisfies Q_b>0 if
$$
 \sigma<\min\left\{\frac{D(1-\nu^2)q^2}{A+Iq^2},
                       \frac{2D(1-\nu)}{I}\right\}.
$$
Use +infinity for the second term if rotary prestress is omitted, and in that case omit Iq² from the first denominator. This follows directly from the completed square and is valid before imposing any fold constraints.

For membrane write W_m=q²||u||²+||v'||²+||u'+qv||² on a subinterval of length h. Let \(\varphi(y)=6y(h-y)/h^3\) (local y), so int phi=1, phi endpoints zero, ||phi||²=6/(5h), ||phi'||²=12/h³. The weighted mean \(\bar v_\varphi\) satisfies \(q\bar v_\varphi=\int\varphi(u'+qv)+\int\varphi' u\). The fundamental theorem of calculus bounds \(\|v-\bar v_\varphi\|_2\le h\|v'\|_2\). Therefore
$$
 q\|v\|_2\le qh\|v'\|_2+\sqrt{6/5}\|u'+qv\|_2
              +\frac{\sqrt{12}}{qh}\,q\|u\|_2,
$$
$$
 q^2(\|u\|^2+\|v\|^2)
 \le \left[1+(qh)^2+6/5+12/(qh)^2\right]W_m.
$$
The elastic membrane work is at least min(C(1-|nu|),mu) W_m. Subdivide a homogeneous interval of length ell into n=max(1,floor(q ell)) equal pieces. If q ell>=1 then 1<=qh<2 and the bracket is <=18.2 (a deliberately loose bound); otherwise use h=ell. Summing gives a boundary-condition-independent membrane load lower bound
$$
 \sigma_m\ge\frac{\min(C(1-|\nu|),\mu)}
 {A[1+(qh)^2+6/5+12/(qh)^2]} .
$$
Taking the minimum of these bending and membrane bounds over all wall intervals gives a sufficient lower bound for every sector of the assembled compatible model, since imposing compatible corners cannot lower a pointwise-in-field energy bound. For all m>=M with q_M ell>=1 on every interval, the uniform membrane constant 18.2 and the bending first bound evaluated at q_M screen the whole high tail; the bending first function is increasing in q². This supplies an independent tail screening method even if the archived high-mode argument is unavailable.

For each retained m and chi, invert the unloaded state matching system after removing its actual gauges. The elastic energy is coercive in H² bending and H¹ membrane at fixed nonzero q by the estimates above. The geometric form is a bounded combination of L² value and first normal derivative observations; the corresponding map from these one-dimensional energy spaces into L² is Hilbert–Schmidt (H¹->L² singular values O(n^-1)). Thus the unloaded positive operator T=J B^-1 J* is trace class, and the block exponential trace-moment certificate of this file applies to the eight-state system including rotary work. The same q must be used in all moment and sector computations. This gives a finite analytical recipe once the actual J maps, material, lengths, period and prestress convention are supplied. It does not independently enclose the two historical decimal loads.

**Check of Hamiltonian signs.** In the x ordering above, the entries of the x-to-x block are A_x[1,2]=1, A_x[2,1]=nu q², A_x[3,4]=-q, A_x[4,3]=nu q (one-based indices). The f-to-f block is -A_x^T, and the x-to-f block is diag(0,1/D,1/mu,1/C). The f-to-x block is diagonal with the four displayed coefficients of w,theta,u,v. This gives a simple exact regression against errors in bending shear sign, rotary prestress or membrane phase conventions. The resulting transfer is symplectic without post-hoc symmetrization.
