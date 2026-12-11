# Mechanical realization and exclusion of fractional leading powers

## 1. What must be realized mechanically?

HIGHER_ORDER_DESIGN §6 is an exact abstract construction of p=16/3, not a prescribed Kirchhoff–Love section. The negative carrier matrices, observations, and stable compliance of a real structure cannot be chosen independently. This continuation establishes a mechanical exclusion criterion, solves a concrete free-placement vector-plate model (with both slow and fast symbol groups present), and derives a joint eccentricity/count law. It does NOT claim a fixed thin-walled geometry realizing the fractional example.

### 1.1 Strict-complementarity exclusion for two physical power groups

Use the fixed prescribed-row rectangular model of HIGHER_ORDER_DESIGN with two exponents s<t, strictly feasible target, unique strictly positive continuous optimum b*, and the hypotheses of RECTANGULAR_MIXED §8. Let P_j be the active kernel of F_j(b*) and Z_j=U(b*,R_j)T_j. Write E_s for the physical slow-group projection, and H for the purchased shape. The first-scale coefficient vanishes if and only if
$$
 E_s H^{1/2}Z_jY_j^{1/2}=0
 \quad\text{for every optimal dual }Y\text{ and every }j .
$$
Indeed its rowwise summands are squared Frobenius norms with strictly positive principal matrices. The maximum of the sum of nonnegative summands vanishes exactly when every such summand vanishes. If some dual is positive definite on each active kernel (strict complementarity on the active spaces), this forces E_s H^{1/2} Z_j P_j=0 for every j. All active nonzero forces then belong to the fast group; some is nonzero since the active demand D_j a is nonzero. The active-power theorem gives p=t, with positive coefficient (the row KKT equations imply the multipliers are nonzero). Equivalently use the PSD alias loss compressed to P_j, which is O(N^-t) and has off-kernel square norm bounded by O(N^-s-t), and the universal lower bound of HIGHER_ORDER_DESIGN. If the first-scale coefficient is positive, p=s.

Thus, under these hypotheses, **a leading exponent strictly between s and t requires both a slow-visible active direction and failure of strict complementarity:** at least one slow-visible active direction must be excluded from the ranges of every optimal multiplier. More precisely the span of these ranges lies in the kernel of the slow observation. The synthetic fractional example has exactly this feature: a rank-one charged fast direction in a larger critical kernel, and an uncharged slow constraint. This is a necessary criterion, not a sufficient characterization of p=16/3. The same reasoning excludes a fractional intermediate leading power for a simple active mechanism with a nonzero multiplier. Nonunique/boundary optima, unrestricted transverse support and contact with nonisolated critical sets require their own versions; do not assert generic strict complementarity for all thin-walled sections.

## 2. Fully specified vector two-strip benchmark

Take the reference periodic geometry:
- x in T_L, L=1000 mm; y intervals [0,150] and [130,280] mm; b=150 mm, overlap o=20 mm.
- E=200000 N/mm², nu=0.3, t=1.5 mm, D=Et³/[12(1-nu²)], membrane C=Et/(1-nu²), mu=Et/[2(1+nu)]. Both longitudinal edges of each plate are free.
- Prescribed uniform axial compressive stress sigma, with translational-only geometric work sigma*t*int(|u_x|²+|v_x|²+|w_x|²) on each plate. This is the standard reduced initial-stress plate variant used for the scalar reference bending model; rotary prestress, contact and changes of the prestress are excluded. In particular this is not the separated fully locked four-angle composite model.
- Each station has three work-conjugate displacement gaps, purchased scalar stiffness k>0 times identity (all three displacement components in mm). Observation and adjoint traction use the same uniform disk of fixed radius a=2 mm. Allow any station center y in Y=[135,145] mm and arbitrary x; all footprints lie inside both plates. There is no physical minimum spacing in the limit N->infinity. Overlapping distributed observations are mathematical, not actual overlapping holes.
- In the co-located case e=0 the port is relative midsurface translation. In the separated case e=t/2 the two faces meet at a common transfer plane, with local signed offsets e_1=e, e_2=-e. The bilateral port (not unilateral bearing or hole contact) is the averaged difference of the two face displacements:
$$
 C_y(\theta)U=\mathcal D_a\begin{pmatrix}
 u_1-u_2-e(w_{1,x}+w_{2,x})\\
 v_1-v_2-e(w_{1,y}+w_{2,y})\\
 w_1-w_2
 \end{pmatrix}(\theta,y).
$$
Here u,v,w are the axial, transverse and normal midsurface displacements; \(\mathcal D_a\) denotes the normalized disk average. The same port with variable e in [0,t/2] defines a mathematical family of lever arms. Only e=0 and e=t/2 are the two specified midplane/face idealizations; the family is not an assertion about actual screw calibration.

The elastic form is the sum of the standard isotropic membrane and Kirchhoff–Love bending forms, in H1 for (u,v) and H2 for w. At each nonzero q use the phase change u_axial=i u in the membrane formula of SPECTRAL_CERTIFICATES. At zero harmonic the geometric work vanishes; retain all rigid membrane constants and affine bending fields before quotienting only their common invisible kernel. Under the two uniform rows, the normal relative affine gap is determined by its two row values, the tangent x relative constant by its value, and the tangent y relative constant corrected by the common affine slope by its value. These observations control the visible zero-energy directions. This does not fix relative affine amplitudes to zero. The rotation/reflection (x,y,z)->(x,280-y,-z) interchanges the plates and transforms port components by diag(-1,1,1) combined with exchanging rows. This is a symmetry also of the eccentric model (the transverse and normal displacement components reverse under the rotation). A simple reflection of y with no transformation of the normal and tangent components would not justify the parity separation.

### 2.1 Complete free-spectrum isolation

Let q=2pi/L. The bending spectral screens in SPECTRAL_CERTIFICATES exclude all |m|>=2 below
$$
 \lambda_2=Et^2(2q)^2/12.
$$
The second transverse bending level at m=1 is above this by the mean-zero Poincare bound in that file. The membrane estimate in the eight-state section of SPECTRAL_CERTIFICATES gives a much larger uniform lower bound: for m=1, q b=0.94248..., so its bracket \(1+(qb)^2+6/5+12/(qb)^2\) is below 18.2; for m>=2 subdivide as there to bound the bracket by 18.2. Hence every nonzero membrane harmonic has first load at least min(C(1-nu),mu)/(18.2 t)>4000 MPa. Thus the only negative carriers for sigma=sigma0+d with sufficiently small d>0 are m=±1, each with the two independent first bending amplitudes; no membrane mode is negative. This uses the full spaces, not a widthwise truncation. Zero-mode affines are treated as above.

The first bending mode on a single plate is simple in its transverse space because the constant trial gives upper load D q²/t below the second transverse lower bound. It is even, since every odd mode is in the screened mean-zero space. Its first stress obeys \(D(1-\nu^2)q^2/t\le\sigma_0<Dq^2/t\), with strict upper inequality since the constant trial violates the free moment condition for nu>0. Define
$$
 \chi=\sqrt{\sigma_0 t/D}/q,\quad r_\pm=q\sqrt{1\pm\chi},\quad
 A=\frac{(\chi+\nu-1)\cosh(r_-b/2)}
          {(1+\chi-\nu)\cosh(r_+b/2)}.
$$
The even shape is
$$
 \phi(z)=\frac{\cosh(r_-z)+A\cosh(r_+z)}
                 {\sqrt{L t q^2\int_{-b/2}^{b/2}
                     (\cosh(r_-z)+A\cosh(r_+z))^2 dz}},
$$
with z measured from the plate center. Both coefficients are positive since chi>=sqrt(1-nu²)>1-nu. The remaining free shear equation is
$$
 r_-[r_-^2-(2-\nu)q^2]\sinh(r_-b/2)
 +A r_+[r_+^2-(2-\nu)q^2]\sinh(r_+b/2)=0 .
$$
Select the first root using the spectral screen and the variational upper/lower bounds; the reported reference value is recovered independently in §6. The L factor in normalization is deliberate: the physical row budget b_r is total stiffness (N/mm), not line stiffness.

For a harmonic exp(iqx), the disk has transverse weight
$$
 k_{q,a}(s)=\frac{2\sin(q\sqrt{a^2-s^2})}{\pi a^2 q}\,1_{|s|<a}
$$
(the q=0 limit is continuous). Averaging exp(iqx)cosh(rz) gives exp(iqx)cosh(rz) times the entire multiplier
$$
 M(r)=\sum_{n=0}^{\infty}
      \frac{[a^2(r^2-q^2)/4]^n}{n!(n+1)!}
 =\frac{2 I_1(a\sqrt{r^2-q^2})}{a\sqrt{r^2-q^2}}.
$$
Use J_1 for negative r²-q². For our qa<pi/2 the integral of cos(qx)cosh(rs) over the disk is positive. Let \(\bar\phi(z)\) be the same cosh combination with each coefficient multiplied by M(r), with the *original* G normalization. Its derivative is the averaged slope. The positivity of these coefficients implies strict monotonicity of \(\bar\phi,\bar\phi',\bar\phi'',\ldots\) on z>0 (the derivatives of successive even/odd cosh combinations), in particular \(\bar\phi>0,\bar\phi'>0,\bar\phi''>0,\bar\phi'''>0\) there.

## 3. Exact continuous optimum and global transverse exposure

Define the observation of the two fundamental amplitudes at each transverse location y by the 3x2 matrix
$$
 T_y=
 \begin{pmatrix}
 -ieq\,\bar\phi(y-75)&-ieq\,\bar\phi(y-205)\\
 -e\,\bar\phi'(y-75)&-e\,\bar\phi'(y-205)\\
 \bar\phi(y-75)&-\bar\phi(y-205)
 \end{pmatrix}.
$$
Let T stack y=135,145, and denote a_+=(1,1)/sqrt2, a_-=(1,-1)/sqrt2. The normal block alone has rank two. The squared row observation eigenvalues of T*T are
$$
 s_+=\Delta^2+e^2q^2\Sigma^2+e^2(\Delta')^2,\qquad
 s_-=\Sigma^2+e^2q^2\Delta^2+e^2(\Sigma')^2,
$$
where \(\Delta=\bar\phi(70)-\bar\phi(60)>0,\ \Sigma=\bar\phi(70)+\bar\phi(60)\), and \(\Delta',\Sigma'\) denote the difference and sum of the derivatives at those positive coordinates. They follow by evaluating both rows on a_±, using parity. Since e q<1, \(s_--s_+=(1-e^2 q^2)(\Sigma^2-\Delta^2)+4e^2\bar\phi'(70)\bar\phi'(60)>0\). No special numerical tuning of these eigenvalues is assumed.

At fixed sigma=sigma0+d, let R(d) be the 6x6 compliance of the positive complement at harmonic 1 in these row observations. It is PSD; no inverse of the negative fundamental is included. By reflection/rotation, \(T^*(I+bR)^{-1}T\) is diagonal in a_± for equal total row budget b. The exact symmetric optimum is the unique small positive solution of
$$
 \boxed{d=b\, (T a_+)^*(I+bR(d))^{-1}(T a_+).} \tag{8}
$$
Use the other parity and the affine constraints to certify the first load as below. The scalar right side is strictly increasing in b, since its derivative is \(\|(I+bR)^{-1}Ta_+\|^2>0\). It is b*s_++O(b²), uniformly for small d by the complementary gap. Thus b(d)=d/s_++O(d²); for small d the other parity is strictly stable since its energy correction is b*s_-+O(b²)>d. All other harmonics are stable independently of positive connector work; the zero-mode affine kernel after quotient is controlled. The critical displacement for amplitude a_+ is the fundamental plus its unique positive-complement response. Its exact row and all-location port traces are
$$
 g_{\rm rows}=(I+bR)^{-1}T a_+,\qquad
 g(y)=T_y a_+-b\,C_y Q_F^{-1}C_{\rm rows}^* g_{\rm rows}. \tag{9}
$$
These are harmonic coefficients; the actual complex field has multiplier exp(iqx). The disk operator is C1 in y as proved in VECTOR_FREE_CONTACT §7, so convergence to \(g_0(y)=T_y a_+\) is in C1 on Y.

For y>=140 set z_1=y-75 and z_2=205-y, so z_1>=z_2>0. The magnitudes of the three free observations are proportional to \(\bar\phi(z_1)+\bar\phi(z_2)\), \(\bar\phi'(z_1)-\bar\phi'(z_2)\), and \(\bar\phi(z_1)-\bar\phi(z_2)\), respectively (the first two multiplied by e q and e). They are all nondecreasing away from the midpoint, and the last is strictly increasing. Each is nonnegative and convex on this half-interval by the positive cosh coefficients. Therefore \(Q_0(y)=\|g_0(y)\|^2\) is even about 140, strictly increasing for y>140 and has strictly positive derivative there, including the right permitted endpoint. For sufficiently small d, by C1 convergence, symmetry, and the strict compact interior value gap, the exact function \(Q(y)=\|g(y)\|^2\) attains its maximum exactly at y=135,145 and satisfies
$$
 \boxed{1-\Psi(y)\ge c\min(y-135,145-y),\quad
 \Psi(y)=Q(y)/Q(145),\quad \Psi(135)=\Psi(145)=1.} \tag{10}
$$
Testing the exact critical displacement on any feasible positive measure proves its total budget is at least 2b. The two uniform rows attain that bound. This proves global continuous optimality for unrestricted longitudinal and transverse positions, not just optimality among the two fixed rows.

Every continuous optimal measure has support on the two rows by (10). Its translation average is feasible with row budgets b_1,b_2. The same critical field has zero energy for that average; nonnegativity of the target form implies its full stationarity. Subtracting stationarity for b,b yields \(\sum_r(b_r-b) C_{y_r}^*g_r=0\) in the harmonic-1 energy space. These port loads are independent: the disk supports of the rows have disjoint transverse projections, membrane components can be tested independently, and then normal components by localized smooth bending fields. The partial Fourier disk weight is not identically zero near its support endpoints. Both row traces are nonzero. Hence b_1=b_2=b. This is uniqueness of the averaged budgets, not uniqueness of the longitudinal measure.

**Closed evaluation of (8)–(9).** The exact complementary R(d) is obtained from the full, invertible harmonic-1 target Green matrix by adding \(d^{-1}TT^*\), since the negative G-normalized energy is -d I. Use the eight-state transfer of SPECTRAL_CERTIFICATES with rotary prestress omitted and the actual free natural end conditions, or separate membrane and bending transfers; apply the linear disk port and its work adjoint to the Green matrix. In particular each entry is an explicit double integral over the two finite transverse disk intervals with weight k_{q,a}, including derivatives for eccentric slopes. Use the correct work-conjugate derivative source. Formula (9) at other y uses the corresponding mixed observation-to-row Green matrix with the same pole subtraction. This is an exact finite integral/transfer prescription; a near-pole binary64 subtraction is not certified. Since R is finite, (8) can equivalently be multiplied by det(I+bR) and the unique small positive real root selected. No FE or assumed trial-mode compliance is required. The pole-free complementary inverse defines the same formula without subtraction.

### 3.1 An explicit sufficient target interval

The near-onset statement can be made quantitative without any sampled compliance or unknown derivative of a Green kernel. Work with the full L-normalized elastic norm B on harmonic 1, and choose \(0<d<\bar d=\lambda_2/2-\sigma_0\) so \(Q_F\ge\alpha B\) with alpha=1/2. Let
$$
 J=1+(qb)^2+6/5+12/(qb)^2,\quad c_m=\min(C(1-\nu),\mu),
$$
where b in J is the sheet width 150 mm (not the row budget; in the rest of this subsection write B_r for the equal row budget). Define
$$
 U_0=[D(1-\nu^2)]^{-1/2}q^{-2},\
 U_1=[2D(1-\nu)]^{-1/2}q^{-1},\
 U_2=D^{-1/2}+\nu q^2 U_0,
$$
$$
 M_m=\frac{\sqrt J}{q\sqrt{c_m}},\qquad
 M_m'=\frac{\sqrt{(1+\sqrt J)^2+1}}{\sqrt{c_m}},\qquad
 k_2=\frac8{\pi^2a}.
$$
The L2 norm of the membrane displacement vector on a sheet is <=M_m times the square root of its membrane work per unit length. Its derivative is <=M_m' times that norm, by the membrane estimate and \(u'=(u'+qv)-qv\). The bending value, slope and second derivative norms are bounded by U0,U1,U2 times the bending work norm per unit length as in FREE_PLACEMENT §4. Since \(\|k_{q,a}\|_2^2\le k_2\), triangle/Cauchy–Schwarz for the membrane and bending components, and for the two sheets, give the full operator bounds
$$
 C_0^2=\frac{2k_2}{L}[M_m^2+(1+e^2q^2)U_0^2+e^2U_1^2],\qquad
 C_1^2=\frac{2k_2}{L}[(M_m')^2+(1+e^2q^2)U_1^2+e^2U_2^2]
$$
for C_y and its y derivative in the full B norm. Thus \(r_0=2C_0^2/\alpha\) bounds ||R||. For \(d<s_+/(2r_0)\), (8) has solution \(d/s_+\le B_r\le 2d/s_+\) by its upper/lower bounds \(B_rs_+/(1+B_r r_0)\le{\rm RHS}\le B_rs_+\). If \(B_r r_0<s_-/s_+-1\), the other parity is strictly stable.

Put \(A_0'=C_0\sqrt2 C_0\sqrt{s_+}/\alpha\) and \(A_1'=C_1\sqrt2 C_0\sqrt{s_+}/\alpha\) (the primes are labels, not derivatives of the principal A0 in §4). Then (9) gives \(\|g-g_0\|_\infty\le B_r A_0'\), \(\|g'-g_0'\|_\infty\le B_r A_1'\).
Let
$$
 M_0=\|g_0(145)\|,\quad M_1=\|g_0'(145)\|,\quad
 \Delta_Q=Q_0(145)-Q_0(142.5)>0,\quad
 v_Q=Q_0'(142.5)>0 .
$$
These are explicit hyperbolic/Bessel expressions. The norms M0,M1 bound their suprema by the convex/nondecreasing shape components above (for derivative of the sum use the nonnegative increasing derivative on the right; absolute values by reflection). Q0' is increasing on the right by convexity. Take
$$
 B_{\rm lim}=\min\left\{\frac1{r_0},\
 \frac{s_-/s_+-1}{2r_0},\ \frac{M_0}{A_0'},\
 \frac{\Delta_Q}{12M_0 A_0'},\
 \frac{v_Q}{4(M_1 A_0'+2M_0 A_1')}\right\}.
$$
Then an explicit sufficient target radius is
$$
 \boxed{d_{\rm cert}(e)=
 \min\{\bar d,\ s_+/(2r_0),\ s_+B_{\rm lim}/2\}.} \tag{11}
$$
Indeed for B_r<B_lim the value perturbation is at most \(3M_0 B_r A_0'\), so two such errors are less than half the interior gap; the derivative perturbation is at most \(2B_r(M_1 A_0'+2M_0 A_1')<v_Q/2\) on the outer interval. Reflection gives the other endpoint. The linear slack follows by the positive derivative on the outer strips and positive gap on the middle. This is a conservative sufficient radius, not the maximum range of global exposure. It is positive for e in the entire compact interval [0,t/2], and has a positive uniform minimum by continuity. It is not a proof at the old scalar target 1.51 MPa.

## 4. Sharp discrete law for arbitrary locations in this model

The complementary row high-frequency symbols for the fixed interior disks are as in [PRESTRESSED_DISK_SYMBOL](PRESTRESSED_DISK_SYMBOL.md), with Be=e/D-e/D=0 in the leading mixed block, and with all three port channels. Unlike the unloaded membrane formula, the specified translational membrane initial-stress work retains the stress resultant S=sigma*t in the principal coefficient. Define J_x(S,e),J_y(S,e) by (1) there; the two identical sheets give
$$
 V_t(e)=\frac{2L^3}{360\pi^2 a^3}\operatorname{diag}(J_x(S,e),J_y(S,e)),
 \qquad V_n=\frac{2L^5}{14175\pi^2 a^3D}. \tag{12}
$$
Both are strictly positive. Off-row scaled principal symbols vanish since the centers are separated and inside the two facets. Bending translational prestress changes lower terms; membrane translational prestress does not. The low-stress membrane half-line bound and the corrected finite-strip transfer are verified in PRESTRESSED_DISK_SYMBOL §3. These hypotheses hold uniformly on the compact e interval. The fixed-load carrier transfer, all powers and the subsequent proof structure are unchanged by this correction.

For the free-location theorem, choose the trial V space of fields supported within two disjoint transverse bands of half-width 3 mm about y=135,145, clamped in w,w_y and zero in membrane displacements on their boundaries. They contain the complete disks with positive margin. For m=0 Poincare gives coercivity; for nonzero m the membrane screen and the bending slope term \(2D(1-\nu)q_m^2\|w'\|^2\), with transverse Poincare on the bands, absorb the geometric work. For example \(2D(1-\nu)(\pi/6)^2/t\) alone exceeds the fixed target throughout (11). Uniform coercivity in the full elastic norm follows by retaining a positive fraction of those bounds and the remaining squares. All finite row force compliances on V are positive definite: disjoint disk supports and independent membrane tests remove the two tangential forces, then normal tests remove the remaining force on each row. At each m the transverse partial Fourier disk weight is nonzero arbitrarily near its support endpoints. At m=0 this uses the continuous limiting weight. The clamped-band principal symbols agree with the full-strip interior ones. For the upper proof the full complement Q_*|F includes the visible relative affine directions, and is coercive since the continuous row work controls that finite-dimensional nullspace; common invisible gauge directions are quotiented. The high-m inverse there differs from the unconnected inverse by the finite row spring correction, whose scaled relative norm tends to zero by the resolvent identity. These facts verify the V and complementary assumptions of VECTOR_FREE_CONTACT rather than assuming a finite truncated model. The bilateral critical set is a single harmonic/parity phase orbit, the complementary minimizers are linear with finite carrier support, and the quadratic growth assumption of §6 holds by the strict other-parity gap (d fixed). Thus no pressure regularity condition is needed. All global witnesses on this orbit have the same normalized observation work and coefficient. Reflection gives equal contributions on the two rows.

Write g=g(145), decomposed into tangent g_t and normal g_n, and Q=||g||². Then:
* e=0: the membrane and bending forms and the identity spring metric split exactly. The membrane part is already nonnegative, with only the above gauge issue. In particular the discrete feasibility reduces exactly to the normal scalar problem, even for nonuniform locations, and g_t=0. The sharper active law at exponent 6 gives
$$
 \boxed{K_N-K_* \sim 128 b(d)^2 V_n N^{-6}.} \tag{13}
$$
* fixed e=t/2: the fundamental tangent x magnitude at both rows is \(e q\Sigma/\sqrt2>0\). For all sufficiently small d it stays nonzero by (9); a more explicit restriction is \(B_r A_0'< e q\Sigma/(2\sqrt2)\), which follows in particular from a sufficiently small d using (11). The first principal scale is then 4, and
$$
 \boxed{K_N-K_* \sim
 32 b(d)^2 \frac{g_t^*V_t(e)g_t}{Q}\,N^{-4}.} \tag{14}
$$
The same holds for any fixed e>0 in this small-offset family for sufficiently small d. Both laws are global among arbitrary allowed transverse and longitudinal station centers and positive weights, under the fixed-footprint mathematical design class. The limiting fractions assigned to the nearer endpoints are 1/2,1/2 since both row coefficients are equal and strictly positive. They do not assert exact uniformity of finite-N optimal layouts.

At fixed e and fixed target, the exponents are therefore 6 or 4, not 16/3. The mechanical cause is exact decoupling at e=0, versus visible tangent force work on a *charged simple critical mode* at nonzero e. The absence of the larger uncharged critical space prevents the fractional mechanism of HIGHER_ORDER_DESIGN §6 in this certified near-onset regime.


## 5. Uniform eccentricity/count crossover and its distinction from a fixed fractional power

Fix one positive d smaller than the uniform onset radius of (11), decreasing it if necessary as below. Consider the compact lever-arm family \(0\le e\le e_{\max}=t/2\) with all other model data fixed. Write b(e), g(e), Q(e)=||g(e)||² for (8)–(9) at the right row. All are continuous, b,Q bounded above and strictly away from zero for this fixed d. The other parity and complement are uniformly stable: the inequalities in §3.1 can be made strict on the compact interval by taking d smaller than the positive minimum of the sufficient radii. The exposure constant in (10) may also be chosen uniformly positive using the same value/derivative margins. The disk observation and all the principal symbol estimates are uniform in e, because e only enters fixed bounded polynomial observation coefficients. There is no assertion of uniformity as d tends to zero simultaneously with N.

The following formula holds with a **relative** remainder, uniformly for every sequence e=e_N in the compact interval:
$$
 \boxed{\begin{aligned}
 K_N(e)-K_*(e)&=
 [\mathcal C_4(e)N^{-4}+\mathcal C_6(e)N^{-6}](1+o(1)),\\
 \mathcal C_4(e)&=32 b(e)^2\,g_t(e)^*V_t(e)g_t(e)/Q(e),\\
 \mathcal C_6(e)&=128 b(e)^2\,V_n|g_n(e)|^2/Q(e).
 \end{aligned}} \tag{15}
$$
Choose d small enough that the normal trace at the right row is bounded away from zero uniformly in e. This follows from the uniform O(d) bound in (9), since its fundamental value \(\Delta/\sqrt2>0\) is independent of e. Consequently the bracket is positive even at e=0. Formula (15) is a leading crossover law: at nonzero fixed e it does NOT determine an independent second term of the asymptotic series, since the o(1) relative remainder may be larger than N^-6.

**Upper bound.** Let n=floor(N/2) and use n equally spaced stations on each of the two optimal rows. The paired-symbol upper test in HIGHER_ORDER_DESIGN gives a sufficient shift of the row compliance by (1+eta)W(n), with \(W_r(n)=\operatorname{diag}(n^{-4}V_t,n^{-6}V_n)\), uniformly for fixed eta>0 and all sufficiently large n. Reflection is preserved by this majorant. At b(e) the exact loss of the a_+ carrier quadratic form from adding W is
$$
 Z^*W^{1/2}(I+W^{1/2}U(b,R)W^{1/2})^{-1}W^{1/2}Z,\quad
 Z=b(e)g_{\rm rows}(e).
$$
It equals \(Z^*WZ(1+O(\|W\|))\) uniformly, including when the slow force is small. This uses PSD work, not a norm estimate divided by a vanishing tangent component. The derivative of the scalar RHS of (8) with respect to the common budget is \(2Q(e)>0\), with a uniform lower bound. Its change for these small perturbations is o(1) uniformly by continuity on a compact set. Increasing the two common budgets until the active constraint is restored therefore costs \((1+\eta+o(1))2 b(e)^2[g_t^*V_tg_t n^{-4}+V_n|g_n|^2 n^{-6}]/Q(e)\). The other parity remains strictly stable. All retained carrier demands are covered by the grid test, as well as the affine balance. Replace n by N/2 with relative o(1) and let eta decrease to zero. This is the upper bound of (15) on the entire field.

**Lower bound for arbitrary free locations.** Use the exact complex harmonic critical field of (9) on the bilateral full space; positivity on real fields is equivalent to that of its complexification. Write Delta=K_N(e)-K_*(e) for a near-optimal design's budget excess (the same argument applies to budgets approaching the infimum). Its excess is bounded by a constant multiple of the bracket of (15) by the upper bound. The variational completion in VECTOR_FREE_CONTACT §2 on the coercive band space V now has no cone restriction: the minimum over V is feasible as a trial for the stability inequality for every perturbation. The exact inequality, before division by the critical row work, is
$$
 Q(e)\Delta\ \ge\
 \sum_i k_i[Q(e)-\|g_e(y_i)\|^2]
 +\sum_i\|p_i-k_i e^{i\theta_i}g_e(y_i)\|^2/k_i
 +\|L-L_*\|_{V'}^2 .
$$
Here L and L_* are the actual optimizing force and the continuous critical force loads on V, and the phase is theta_i=q x_i. All constants can be chosen uniformly because the family of witnesses and V coefficients is compact and bounded. Linear exposure gives sum k_i dist(y_i,{135,145})=O(Delta). The ideal row load \(L^0=\sum_i C_{y_{r(i)}}(\theta_i)^* k_i e^{i\theta_i}g_{r(i)}(e)\) has total difference from L_* of order O(sqrt Delta) in V'. Moving actual forces to the rows costs O(Delta) in that norm: use the Lipschitz observation, bounded g and the spring defect to estimate the distance-weighted force sum by \(C\sum k_i d_i+C(\Delta\sum k_i d_i^2)^{1/2}=O(\Delta)\). Replacing them by the ideal loads costs O(sqrt Delta) in total norm, but at high spatial frequencies its cost is at most \(\epsilon_M O(\sqrt\Delta)\) by the compact family of evaluations on V and the finite-dimensional port space, with epsilon_M->0 uniformly in e. This is the high-tail argument of VECTOR_FREE_CONTACT §7; it is simpler here since exposure is linear. Hence for any fixed small tolerance the high-frequency squared norm of L^0-L_* is bounded by (1+eta)Q(e)Delta, and the full norm by C Delta. Q(e) has a positive lower bound, so all relative comparisons are uniform.

In m!=1 the ideal row moments are exactly \(b_{N,r}g_r(e)\mu_r(m-1)\) with positive purchased-weight probability measures. Their high-frequency work is bounded below by the uniform scaled principal Loewner comparison, and sign pairing eliminates the mixed odd term. At finitely many missing low frequencies m!=1, positivity of the V row compliance uniformly in e bounds the squared moments by C Delta. Truncate the Mellin integral at a sufficiently small positive T to absorb that finite sum into eta Q(e)Delta. Apply the scalar Hardy inequality to both power groups simultaneously, with each actual count padded to \(n_r=\max(N_r,\lfloor\sqrt N\rfloor)\). This gives, after choosing the comparison tolerances sufficiently small,
$$
 (1+\eta)Q(e)\Delta
 \ \ge\ \sum_r b_{N,r}^2
 \left[g_{r,t}(e)^*V_t(e)g_{r,t}(e)n_r^{-4}
       +V_n|g_{r,n}(e)|^2 n_r^{-6}\right].
$$
Uniformity does not require dividing by \(g_{r,t}\), which vanishes at e=0. In particular the error budget is O(eta Delta), not O(eta N^-4). Padding ensures uniform relative convergence of the truncated moment integrals, even if an actual row count were small. For every near-optimal sequence e_N, use compactness of e_N and of bounded positive stiffness measures. Along any subsequence with e_N->e0, feasibility passes to a limit by uniform continuity of the observations in e and location. The limit cost is 2b(e0) and linear exposure and uniqueness of averaged budgets force each assigned budget to tend to b(e0). It follows that b_{N,r}/b(e_N)->1 uniformly along near-optimal sequences. Reflection gives identical row coefficients at current e, and Jensen's inequality gives \(\sum_r n_r^{-s}\ge 2[(N+2\lfloor\sqrt N\rfloor)/2]^{-s}\) for both s=4,6. Take the liminf relative to the positive bracket of (15), then eta->0. This proves the uniform leading law. In fact each leading-optimal sequence has half the count on each endpoint, since the two power groups individually have the same unique optimal fraction and at least one group supplies a nonvanishing fraction of the bracket along each subsequence.

### 5.1 Small lever arm and the mechanical tangent-force condition

Let \(C_m\) denote the two tangential relative membrane observation rows (both components on both stations), let \(R_m^{\rm mem}=C_m Q_{\rm mem}^{-1} C_m^*\) at harmonic 1, and let \(\mathcal S w\) denote the two rows of averaged slopes of \(w_1+w_2\) (the axial component is i q times the averaged value). Stationarity of the membrane fields at the symmetric critical mode gives exactly
$$
 Q_{\rm mem}u=-b(e) C_m^*g_{{\rm rows},t},\qquad
 \boxed{g_{{\rm rows},t}=-e(I+b(e)R_m^{\rm mem})^{-1}\mathcal S w(e).} \tag{16}
$$
Here the membrane energy is strictly positive at harmonic 1 as established above. At e=0, \(w(0)\) is the normal-only critical field, and \(\mathcal S w(0)\ne0\) for sufficiently small fixed d, since its free axial row value is i q Sigma/sqrt2. The same nonzero observation holds uniformly in e for small d by the bounded complementary correction in (9) applied to this bounded slope operator. This proves nonzero tangent force for every e>0 in the compact family without a lower bound on e.

The equation (8) has a simple scalar root, and its data are analytic in e (the port is linear in e, the stable complement itself is independent of e). Reflection and changing the sign of membrane displacements show that b(e), the normal/bending critical field and Q(e) are even in e, whereas the tangent trace is odd. Thus
$$
 g_t(e)=e\,\ell_t+O(e^3),\quad
 \ell_t=-[(I+b(0)R_m^{\rm mem})^{-1}\mathcal S w(0)]_{\rm right\ row},\quad
 \ell_t\ne0 .
$$
The last property follows from nonzero stacked slope, invertibility and symmetry making the two row norms equal. Let
$$
 A_e=\frac{32 b(0)^2\ell_t^*V_t(0)\ell_t}{Q(0)}>0,\qquad
 A_n=128 b(0)^2 V_n>0.
$$
Then \(\mathcal C_4(e)=A_e e^2+O(e^4)\) and \(\mathcal C_6(e)\to A_n\). Equations (15)–(16) give the sharp regimes for any sequence e_N->0:
$$
 \boxed{
 K_N(e_N)-K_*(e_N)\sim A_e e_N^2 N^{-4}+A_n N^{-6}.} \tag{17}
$$
For e_N N->0 the sextic term dominates; for e_N N->ell in (0,infty) the sextic coefficient becomes A_n+A_e ell²; for e_N N->infty the tangent term dominates. In particular taking \(e_N=\ell N^{-2/3}\), with a fixed positive length ell, gives the exponent \(16/3\) with coefficient \(A_e\ell^2\) relative to the continuous optimum of each member. This is a mechanically derived **joint parameter limit**, not the fixed-section fractional curvature law of HIGHER_ORDER_DESIGN §6. A real assembly with a fixed sheet thickness and face offsets has a fixed e. No geometry or stiffness modification as N varies may be hidden in a fixed-section exponent claim.

### 5.2 A mechanical screening equation for the inverse realization problem

For any collection of independent parallel flat facets with positive nonzero-harmonic membrane target energy, a block-diagonal purchased metric between normal and tangential ports, and common work-conjugate face translations, consider a critical harmonic with nonzero q. If its physical tangent force vanishes on all rows of positive budget, membrane equilibrium forces all nonzero-harmonic membrane displacements to vanish. On a connection between facets i,j, the remaining zero-tangent-gap equations are therefore
$$
 e_i \overline w_i=e_j\overline w_j,\qquad
 e_i \overline {w_{i,y}}=e_j\overline {w_{j,y}} .
$$
Here signed e_i,e_j are the offsets of that port and the bars denote the same harmonic footprint averages, not average over an entire period. The first equation uses the nonzero factor i q. Normal gaps can still be nonzero. This gives a concrete mechanical test for a possible charged fast-only active field in §1.1. If any positively purchased row has an injective map from the relevant negative modes to these two slope observations and the target is sufficiently close to their isolated onset (bounded O(d) complementary correction), no nonzero fast-only critical field exists in that model.

For the shifted reference pair, even one row of the overlap has the two by two slope-sum matrix with columns proportional to \((i q\bar\phi(z_1),\bar\phi'(z_1))\) and \((i q\bar\phi(z_2),-\bar\phi'(z_2))\). Its determinant has magnitude \(q(\bar\phi(z_1)\bar\phi'(z_2)+\bar\phi(z_2)\bar\phi'(z_1))>0\) on the compact permitted interval. Thus no hidden charged fast-only near-onset mode with opposite nonzero offsets is possible even by selecting other interior rows in this reference geometry. For arbitrary prescribed row sets, to use the small-correction argument also require that the optimal total budget is O(d); here the two slope channels at any single row already have full negative rank for fixed e>0, giving such a feasible continuous bound as d->0. This statement excludes zero slow work at an active field; the general higher-order theorem may then give a positive quartic coefficient for prescribed rows under its other hypotheses. The proof is not a global support/exposure theorem for a different geometry.

To realize the fixed-section fractional mechanism, the inverse mechanical search must instead find a coupled structure with a sufficiently large critical kernel, a positively charged fast-only space satisfying the physical equations above (or their folded-frame analogues), and a simultaneously critical slow-visible direction outside every optimal multiplier range. Its full positive complement, strict feasibility, and the higher-order projected constraints analogous to (6) of HIGHER_ORDER_DESIGN must be checked. Exact or approximate matching of only a few eigenvalues is insufficient. The reference shifted pair fails this necessary test; no fixed thin-walled section with p=16/3 has been certified here.


## 6. Independent closed-transfer evaluation at a fixed target

This supplies actual six-channel complementary data for the concrete model, not only a limiting onset-mode estimate. Use the real axial phase frame (u_axial=i u, divide the axial port by i) and the eight-state Hamiltonian A8 of SPECTRAL_CERTIFICATES with translational prestress only. Set E(y)=exp(A8 y), \(F=E(b)_{f,x}\) where b is sheet width; \(\Pi_x,\Pi_f\) select its displacement and force states. For a port P_i acting on the four displacement components x, define \(\mathsf P_i=P_i\Pi_x,\ \mathsf J_i=\Pi_f^TP_i^T\). Variation of constants for a point force requires the force-state jump \(-P_i^T p\), because the boundary work from the two sides of a source is minus the jump times the test displacement. The free left and right ends have zero force state. Thus for a point observation at y and source at z the full (not pole-subtracted) response is
$$
 \mathsf P_i E(y)\Pi_x^T F^{-1}\Pi_f E(b-z)\mathsf J_j
 -1_{y>z}\mathsf P_i E(y-z)\mathsf J_j.
$$
The matrix disk multiplier is the entire series \(\mathsf M=M(A8)\) of §2.1, with \(r^2\) replaced by \(A8^2\). Averaging E(y+u) over the disk yields E(y)M. For the first term use M on both sides of the middle boundary inverse; all these exponential functions commute on their respective side, not across the boundary inverse. In the particular term, for disjoint transverse disk supports with y>z the exact integral is E(y-z)M², and for y<z it is zero. At equal centers use
$$
 \mathsf Z=\int_{-a}^{a}\int_{-a}^{u}
          k_{q,a}(u) k_{q,a}(v) E(u-v)\,dv\,du .
$$
Sum the two sheets' responses with the appropriate signed port matrices and divide by L for the periodic total stiffness normalization. Then add \(TT^*/d\) to remove the negative pole. This gives exactly R in (8). Matrix functions or convergent series are valid even at confluent roots; the small regression uses an eigendecomposition only at the specified nonconfluent parameters. This expression uses the actual full plate domain and exact free-edge boundary conditions. In the numerical calculation only the bounded triangular integral uses Gauss quadrature (after u=a sin theta); the large near-pole homogeneous term uses analytic disk multipliers at 60 decimal digits. No post-hoc symmetrization of the compliance is performed.

The reference evaluation uses d=10^-9 MPa, fixed before the count limit. Independent solution of the free shear equation gives sigma0=1.49383302207126220752824 MPa. The sufficient radii from (11) and the complete harmonic-1 complementary evaluations are:

| quantity | e=0 | e=0.75 mm |
|---|---:|---:|
| s_+ | 5.34434188890e-6 | 1.55928017544e-5 |
| s_- | .461466695831 | .461466816331 |
| d_cert (MPa) | 4.51500130e-9 | 4.51802784e-9 |
| K_* (N/mm), at d=1e-9 | .000374227573379907 | .000128264313564661 |
| C_4 (N/mm) | 0 | 9.28396236787e-8 |
| C_6 (N/mm), crossover coefficient | .129556022592319 | .00521636279181729 |
| min eigenvalue of R, approximate (mm/N) | 2.684028122e-8 | 7.913306752e-8 |

V_n=28909.1991737 mm/N; the two tangential entries of V_t are (.390277319749,.707383015750) mm/N at e=0 and (1.073257150227,.878127973370) mm/N at e=.75 mm. The very small load increment is chosen to lie within the explicit conservative onset estimate, not to represent a practically significant strengthening target. The fixed-e leading laws at this d are respectively \(.129556022592319 N^{-6}\) and \(9.28396236787\,10^{-8} N^{-4}\) N/mm for the budget excess. The normal coefficient in the eccentric column is for the uniform crossover formula; at this fixed nonzero e it is not a proved second asymptotic coefficient.

A second sequential check, d->0 after extracting the coefficient at fixed d, gives \(b(e)/d\to1/s_+\), and \(C_6(0)/d^2\to1.2955601010376604\,10^{17}\), \(C_4(.75)/d^2\to9.283962136617315\,10^{10}\), with corresponding stiffness/stress² units. Do not interchange that near-onset limit with the count or lever-arm limit.

The calculations are reproduced by verification/test_mechanical_realization.py. The free root and analytic disk multiplier were cross-checked against direct disk integrals. At d=10^-9 the 20- and 40-point Gauss rules in each triangular variable agree to the tolerances in the test; raw reciprocity norm is below 1e-20 and positive-work eigenvalues are checked without symmetrizing R. Numerical values use multiprecision with binary64 quadrature nodes, not outward rounding or interval enclosures. The proof of the sufficient radius is analytical, but its displayed decimal evaluation is not an interval certificate. The fixed target does not validate the larger historical scalar target. No full discrete/FE solve or experiment has been performed.

For completeness the restricted positive-complement force hypothesis for the prescribed-row grid test holds here: if a force lies in ker T_j^* at a negative carrier and its complementary compliance work is zero, it annihilates both the negative amplitudes and all stable fields and hence all harmonic fields. Independence of the disk port loads established in §3 then makes the force zero. At zero use the identical argument with the actual affine balance; at all other harmonics no negative or affine field is omitted. The same property is uniform for the compact e family at finitely many fixed modes by continuity and positivity.


## 7. A sufficient local derivative criterion for fixed-section fractional realization

The inverse mechanical search need not reproduce the exact synthetic matrices of HIGHER_ORDER_DESIGN §6. The following criterion uses only derivatives at a true continuous optimum and a stable complementary block. It is an analytical sufficient theorem for prescribed rows. It still requires a section satisfying the criterion; it does not assert such a section has been found.

Use the fixed bilateral model of HIGHER_ORDER_DESIGN, with exactly three purchased row budgets, two exponent groups \(s<t\) with \(t>4s/3\), the sign-paired symbol hypotheses, and a unique strictly positive continuous optimal budget \(b^*\). Assume strict continuous feasibility and the low-frequency force conditions there. Write the continuous constraints \(F_j(b)=T_j^*U(b,R_j)T_j-D_j\succeq0\); they are analytic and matrix concave near b*. In a square-carrier system the equivalent concave constraints \(S_j-X(b)\succeq0\) may be used, with additive alias loss W instead. Work in a real symmetric phase frame on the following active kernels (or assume the relevant off-diagonal derivative always lies on a fixed real line, and rotate it to be real). In general complex frames a fourth real design coordinate might be needed; that case is not proved here.

Suppose:
1. Exactly two carrier constraints (excluding conjugate duplicates) are active. At carrier f the kernel has dimension two, with orthonormal vectors u,v and all its complementary eigenvalues strictly positive. At carrier s the kernel has dimension one, vector r, and its complement is strictly positive. All other constraints have strict margin.
2. The three real linear coordinates on h=b-b* given by
$$
 A=u^*F_f'(b^*)[h]u,\quad B=u^*F_f'(b^*)[h]v,\quad C=v^*F_f'(b^*)[h]v
$$
are invertible as a map of the three budgets. The cost derivative (in fact the exact linear excess) is \(\sum h_i=\gamma A,\ \gamma>0\). This expresses the rank-one charged direction u, with v uncharged. Let \(h_C\) be the inverse image of (0,0,1). Choose the sign of v so the slow critical derivative is
$$
 r^*F_s'(b^*)[h]r=\beta A+\kappa B,\quad \kappa>0 .
$$
In particular it has zero derivative along h_C. These are structural equalities, not approximate small numerical values.
3. Put \(Q_f=I-uu^*-vv^*\) (an orthogonal projection in the carrier amplitude space), and let the inverse below act only on its range. Define
$$
 \boxed{k_c=
 -\tfrac12 u^*F_f''(b^*)[h_C,h_C]u
 +u^*F_f'[h_C] Q_f (Q_fF_f(b^*)Q_f)^{-1} Q_f F_f'[h_C]u>0.}
$$
Both terms are nonnegative by matrix concavity and the positive complementary block. This is the exact curvature coefficient, with a factor 1/2 in the Hessian term. If there is no complement the second term is zero.
4. Both u and v have exactly zero slow force at b* in carrier f; for the rectangular constraints this means \(E_s H^{1/2}Z_f u=E_s H^{1/2}Z_f v=0\), where \(Z_j=U(b^*,R_j)T_j\). For square constraints use the carrier vectors themselves as whitened forces. The slow alias quadratic forms at r have positive row coefficients \(d_i=(Z_s r)_i^* V_{i,s}(Z_s r)_i>0\) for each of the three rows (or \(r_i^*V_{i,s}r_i\) in the square constraint). Here V includes the paired zeta factor. These d_i are fixed physical coefficients, not derivatives with respect to b.

Then the exact arbitrary-longitudinal-layout law is
$$
 \boxed{
 \lim_{N\to\infty}N^{4s/3}(K_N-K_*)=
 \gamma\,3\,2^{-2/3} k_c^{1/3}
 \left[\frac{(\sum_i d_i^{1/(s+1)})^{s+1}}{\kappa}\right]^{4/3}.} \tag{18}
$$
The limiting optimal count fractions are \(d_i^{1/(s+1)}/\sum_k d_k^{1/(s+1)}\). With s=4,t=6 this is a sufficient derivative-level realization of the fixed-section 16/3 law. There is no prescribed count or fixed ratio of discrete budget corrections.

**Proof.** Use the effective problem (1) of HIGHER_ORDER_DESIGN and its count-dilation comparison. For continuous carrier f, eliminate its strictly positive complementary block. The resulting two by two Schur matrix S_f is analytic near b*. Its first-order matrix is [[A,B],[B,C]], and its (1,1) entry along the C direction is \(-k_c C^2+o(C^2)\) after subtracting the linear part. In particular the formula for k_c follows by Taylor expansion and the exact Schur inverse at b*. Since F_f is concave, each diagonal of S_f is at most its respective linear part A or C (the Schur subtraction is PSD).

For the lower bound take near-optimal feasible effective designs with excess O(N^-4s/3), supplied by the upper construction below. Dropping aliases gives continuous feasibility; compactness and uniqueness give h->0. Thus \(A\ge0,C\ge0\) and \(A=O(N^{-4s/3})\), by the exact cost equality. Positivity of S_f gives
$$
 |B|\le\sqrt{AC}+O((|A|+|B|+|C|)^2).
$$
For small h this implies \(|B|\le c(\sqrt{AC}+A^2+C^2)\) after absorbing the B² term. Necessarily C=O(sqrt A): otherwise along a subsequence C/sqrt A->infty, the last inequality implies B/C->0 and A/C²->0, and the expansion of S_f(1,1) is \(A-k_c C^2+o(C^2)<0\), a contradiction. This argument also covers A=0, for which continuous uniqueness forces h=0. Consequently B=O(A^{3/4}) (for small A), C=O(A^1/2). In particular B=O(N^-s), C=O(N^-2s/3).

All row counts must tend to infinity. Indeed the slow active test at r for the effective carrier s has alias loss
$$
 L_s(b,n)=Z_s(b)^*W^{1/2}(I+W^{1/2}U(b,R_s)W^{1/2})^{-1}W^{1/2}Z_s(b)
$$
as an operator on carrier amplitudes. Its r-work is bounded below by a uniform positive multiple of \(\sum_i d_i n_i^{-s}\) near b*, since 1<=n_i and W is uniformly bounded, \(Z_s(b)r\to Z_s(b^*)r\) with every slow row component nonzero, and the paired alias matrix is block diagonal in the physical exponent groups. If a row count remained bounded this would contradict the convergence of the continuous r-work to zero. In the square constraint the same estimate is immediate from W. Hence W->0, and the exact PSD resolvent expression gives the sharper relative lower bound \((1-o(1))\sum_i d_i n_i^{-s}\) for the r-work. The first derivative of its continuous constraint is \(\beta A+\kappa B\), with remainder O(||h||²)=O(N^-4s/3). It follows that \(B\ge(1-o(1))\kappa^{-1}\sum_i d_i n_i^{-s}\); the sum is at least a positive constant times N^-s, so the remainder is negligible. Since B=O(N^-s) and every d_i>0, all n_i/N are bounded below by a positive constant.

Now |S_f(1,2)|=|B+o(N^-s)| is bounded below by c N^-s; A=O(N^-4s/3) and S_f(2,2)<=C imply C>=c' N^-2s/3. The established scales give
$$
 S_{f,11}=A-k_c C^2+o(N^{-4s/3}),\quad
 S_{f,12}=B+o(N^{-s}),\quad
 S_{f,22}=C+o(N^{-2s/3}).
$$
The second diagonal is strictly positive and its scalar Schur inequality implies \(A\ge k_c C^2+B^2/C+o(N^{-4s/3})\). For limiting positive count fractions alpha let \(D_\alpha=\sum_i d_i\alpha_i^{-s}\). The scaled cost is at least
$$
 \gamma\min_{c>0}\{k_c c^2+(D_\alpha/\kappa)^2/c\}
 =\gamma\,3\,2^{-2/3} k_c^{1/3}(D_\alpha/\kappa)^{4/3}.
$$
Hölder minimizes D_alpha at the stated fractions. This proves the lower effective coefficient.

For the upper bound fix positive alpha and n_i/N->alpha_i; write \(D_N=\sum_i d_i n_i^{-s}\). Choose the inverse coordinate map with
$$
 B=D_N/\kappa+L_0 N^{-4s/3},\quad
 C=[(D_\alpha/\kappa)^2/(2 k_c)]^{1/3} N^{-2s/3},\quad
 A=k_c C^2+B^2/C+\epsilon N^{-4s/3}.
$$
The continuous fast Schur has least eigenvalue bounded below by a positive multiple of epsilon N^-4s/3 for sufficiently large N. To justify keeping the fast aliases: use the full effective fast PSD loss \(L_f\) as above. At fixed b* its slow force projection on both critical vectors is zero. For the perturbed b the lifted critical plane (using the analytic Schur complement) differs from the old one by O(||h||)=O(N^-2s/3). Hence the compressed loss is bounded by \(O(N^{-t})+O(N^{-s}\|h\|^2)=o(N^{-4s/3})\), using the grouped paired symbol and bounded U,Z. Eliminating the complementary block after subtracting L_f only adds a correction bounded by \(O(\|L_f\|)\) times this compressed loss, since \(L_f^2\preceq\|L_f\|L_f\) and the complementary inverse remains bounded. Thus the fast stability margin survives. At slow carrier s the first-order active work is \(\kappa B+\beta A\). Its alias r-work is \(D_N+o(N^{-4s/3})\): all counts are comparable to N, the change in force is O(||h||), and t>4s/3, with relative resolvent correction O(N^-s). The remaining continuous Taylor and complementary Schur costs are O(N^-4s/3). Choosing L_0 sufficiently large gives strict slow stability without changing leading B. Other carriers remain positive, and all b stay positive. Sending epsilon->0 proves the matching upper. The count-dilation comparison of HIGHER_ORDER_DESIGN transfers the positive leading power to arbitrary actual layouts; using the lower effective test with padded counts and fixed tolerance gives the same fraction conclusion by strict convexity of D_alpha and then tolerance->0.

### 7.1 Exact reduction to the earlier synthetic benchmark

For the square inverse-budget constraints of HIGHER_ORDER_DESIGN §6, use *purchased-budget* variations h_i=b_i-1, rather than the inverse-budget variations in that file. The three linear coordinates are \(A=(h_1+h_2+h_3)/3,\ B=(h_1-h_2)/\sqrt6,\ C=(h_1+h_2)/2\), so gamma=3, kappa=1/sqrt6. Along h_C=(1,1,-2), the expansion \(1-1/(1+h_i)=h_i-h_i^2+O(h_i^3)\) contributes 2 to k_c through its charged diagonal. The fast positive w complement contributes another 2 from the squared u-w work divided by its unit gap. Hence \(k_c=4\). The slow row coefficients are \(d_i=c_s\omega_i\). Substitution in (18) gives exactly the previous coefficient 9 times the 4/3 power, because \(3\gamma\,2^{-2/3}4^{1/3}=9\). This check demonstrates that (18) does not depend on arbitrary choices between inverse and direct budget coordinates.

The theorem gives a mechanically testable finite set of equalities, inequalities, and derivatives for the inverse problem, rather than requiring a prescribed six by six carrier matrix. It does not establish that a specific fabricated folded assembly realizes those equalities. Approximate satisfaction at a fixed perturbation may restore a quartic law at sufficiently large N; parameter tuning must be exact or its simultaneous count limit stated separately. The reference pair solved in §§2–6 fails conditions 1 and 4 at nonzero e, and at e=0 has only the fast branch. Its exact exponents and the joint crossover must not be confused with (18).


### 7.2 Direct closed evaluation of the derivatives

For the rectangular constraints set \(G=(I+R_j K)^{-1}T_j\), \(\dot K=\operatorname{diag}_i(h_i I_i)\) and hold the target, R_j and T_j fixed. Differentiating twice gives
$$
 F'_j[h]=G^*\dot K G,\qquad
 \boxed{F_j''[h,h]=-2G^*\dot K (I+R_j K)^{-1}R_j\dot K G.}
$$
The central factor equals \(R_j^{1/2}(I+R_j^{1/2}K R_j^{1/2})^{-1}R_j^{1/2}\), so the Hessian is NSD, including singular R_j. Mixed derivatives follow by polarization. Thus the coordinate matrix of condition 2, its inverse direction h_C, and k_c can all be evaluated from the same closed carrier transfer data used for continuous stability. They require no finite differencing of close buckling eigenvalues. In §7 the paired principal sum must be block diagonal between the two exponent groups (or separately prove the relative projected-loss and row lower estimates used there); the general positive-Mellin criterion alone was not used for the stated proof.

The two additional regressions verify k_c=4 directly in purchased-budget coordinates for the earlier synthetic example and verify the rectangular Hessian by independent multiprecision differentiation of the exact scalar quadratic work. The derivative criterion is still conditional, with no fixed physical geometry realizing it certified in this continuation.

## Subsequent inverse construction and symbol correction

The prestressed membrane principal constants in (12) and §6 have been corrected using PRESTRESSED_DISK_SYMBOL. The old unloaded numerical C4 is historical; the exact carrier data and C6 have not changed. INVERSE_MECHANICAL now realizes the derivative conditions of §7 in a fixed six-strip full-domain hybrid continuum using distributed positive elastic lever couplings, a rigid reaction frame, and compound two-output stations. The two critical blocks share one harmonic but are mechanically independent at every design. It is not an ordinary screw-only section. Its §7 proves an obstruction for the corresponding simple pairwise identical-copy architecture and a reflection-parity obstruction.
