# Four-angle folded member under prescribed axial prestress

The supplied 19-page Persian PDF gives stages 24–28. Page ranges overlap where a new stage starts mid-page. The section consists of four identical angles with overlapping legs and cyclic symmetry. The coordinate along the member is periodic, with period $L$. All stresses below refer to elastic buckling of the stated model. Numerical values and enclosures are transcribed from that document. Its interval arithmetic, root counts and outward rounding cannot be independently replayed from the PDF alone.

## 24 · Which load does an invisible field bound? (pp. 1–4)

Let $X_A$ be the fields compatible throughout the relevant interfaces. If $v\in X_A$ is admissible for contact and $G[v]>0$, then for every admitted connector design with $Cv=0$,
$$
 \sigma_{\rm cr}(K)\le \sigma_A\le B[v]/G[v].
$$
The first inequality uses the same prestress, spaces and kinematics on both sides. Minimizing over a larger conforming trial space tightens the upper bound. It still takes a *lower* bound or complete inertia count to establish a first load. For the co-located four-angle model the source reports 128.307 MPa for a distortional trial and successively 67.912331, 67.094196 and 65.361256 MPa when wall deformation can accompany distortion. Optimizing the transverse function within the last trial family leaves the other kinematic restrictions in place. The source also gives a separate eccentric trial bound of 112.735985 MPa. Each trial below 150 MPa excludes that target under its own model. No calculation of installed screw stiffness is needed for this exclusion.

Condensation of complementary fields gives $A-C^*H^{-1}C$ when $H$ is coercive and the complementary field is unrestricted. On a contact cone the minimizing complementary field must also satisfy the gap inequality. Cyclic symmetry alone does not permit independent signed Fourier-sector minimizations on that cone.

## 25 · Co-located full compatibility (pp. 4–8)

A doubled region with common mid-surface kinematics contributes twice the bending rigidity of one leg. For axial harmonic $m$, put $q_m=2\pi m/L$. On uniform wall intervals propagate the eight-component displacement/force state $(W,\theta,U,V;P,M,T,N)$ with its constant-coefficient matrix exponential. Multiply interval propagators in physical order to form $T_{\rm wall}$. With $R$ the frame change to the next wall, one quarter-turn has map $F=RT_{\rm wall}$. Periodicity gives
$$
 \det(F^4-I)=\prod_{\chi\in\{1,-1,i,-i\}}\det(F-\chi I)=0 .
$$
This reduction applies to the linear fully compatible member. Positive elastic and geometric energies on the omitted modes and a count below the candidate root are required to select the first load. Equation (3531) of the source screens high longitudinal harmonics with the bending estimate of 72.51529047 MPa for $m\ge7$, together with its membrane estimate. The reported first-load enclosure is **65.34439913–65.34439914 MPa**, $m=3,\chi=-1$. Its full wavelength is $L/3$. The trial ceiling from stage 24 is about 0.01686 MPa above this enclosure.

## 26 · Separated steel mid-surfaces and composite action (pp. 8–12)

For two perfectly locked sheets, each of thickness $t$, the centroids are at $\pm t/2$ from the composite neutral surface. The parallel-axis identity gives
$$
 2\{t^3/12+t(t/2)^2\}=8t^3/12 .
$$
It scales bending and the through-thickness second moment of the prestress by eight. Membrane and translational prestress terms scale by two. These multipliers assume common material and axial stress and complete composite kinematics in the lap. They cannot be assigned directly to a finite screw group. For $t=1.5$ mm the corrected single/lap/single segment lengths are 65.75, 20 and 64.25 mm in the orientation of the source. A displacement change $x_i=J_e x_A$ requires $f_i=J_e^{-T}f_A$ to preserve $f^T\delta x$. Applying a displacement transform to the forces as well changes interface work.

The reported nominal-segment result is 92.956526 MPa. The corrected result is **92.994687–92.994688 MPa**. The source screens $m\ge8$ by 94.70333739 MPa and checks the remaining branches. The roughly 42.3% difference from stage 25 measures a change of kinematics and geometry. The different nondimensional thin-limit coefficients (35.691976 and 50.787810 in the source normalization) can coexist with both dimensional loads vanishing in the thin limit.

## 27 · Approaching the compatible ceiling (pp. 12–16)

Write $\Delta_\infty(K)=\sigma_A-\sigma_{\rm opt}(\infty,K)$, with total stiffness $K$ in N/mm. The source considers initially unprestressed unilateral contact, an opening restraint, regularized shear transfer and a nonzero compatible edge-moment reaction. Rows may approach the edge from inside. The mechanism is competition between bending relaxation and connector work in a narrow layer. If the assumed local relaxation and matching bounds hold, its width is proportional to $K^{-1/3}$ in fixed units and
$$
 \Delta_\infty(K)\sim C_K K^{-1/3},\qquad
 K_{\rm req}(\sigma)\sim C_K^3/(\sigma_A-\sigma)^3 .
$$
For this example the reported $C_K$ is 416.927095 MPa·(N/mm)$^{1/3}$. The two groups of four moment-carrying edges receive 47.4299% and 52.5701% of the leading opening stiffness. Using the inverse expression far from the ceiling or with fixed inaccessible boundary strips has no justification from this expansion.

## 28 · Count and budget in the same experiment (pp. 16–19)

With a fixed reference stiffness $K_0>0$, the source proposes two-sided order bounds proportional to
$$
 N^{-1}+(K/K_0)^{-1/3}.
$$
Comparison constants carry stress units and depend on the fixed section and admissible design class. The unsampled longitudinal intervals provide a one-sided obstruction even for infinitely rigid screws. Page 17 gives $\liminf_{N\to\infty}N\Delta(N,\infty)\ge 2.611283$ MPa for its benchmark. This is a lower bound for the coefficient. Matching powers at $K/K_0\asymp N^3$ gives an order crossover. A sharp transition function for finite $N/(K/K_0)^{1/3}$ is explicitly left open in (3779).

The upper construction samples the opening trace on longitudinal rows. Its $H^{3/2}$ sampling error involves the cube of the pitch and yields a relative stiffness correction of order $(K/K_0)/N^3$ in fixed geometry. Thus $N/(K/K_0)^{1/3}\to\infty$ is the stated sufficient scale for resolving the continuous leading coefficient, subject to uniformity of the trial construction. A cap on each screw stiffness introduces a separate constraint. The locally relaxed count law $n_e(x)\propto|\beta_e(x)|$ follows by minimizing $\sum_e\int\beta_e^2/n_e$ at fixed $\sum_e\int n_e$ via Cauchy–Schwarz. It applies to that functional. The $3/4$ exponent in the later cell model minimizes a different functional. Neither allocation alone proves global finite-count optimality.

The four-angle ceiling, the two-overlapping-strip benchmark and the isolated load pair in the [general theorem](TWO_MECHANISMS.md) have different admissible fields and different meanings. Their numerical loads cannot be transferred between sections.
