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
