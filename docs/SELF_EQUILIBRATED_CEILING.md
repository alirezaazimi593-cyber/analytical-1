# Self-equilibrated connections: compatible-field obstruction and exact ceiling

## 1. General restriction independent of connector count

In the prescribed-prestress bilateral energy \(B-\lambda G+\sum_i k_i\|C_i U\|²\), any common admissible field U in the kernel of *every allowed* connector observation is unaffected by all connection designs. If G[U]>0,
$$
 \boxed{\lambda_{\rm cr}(K)\le B[U]/G[U].}                        \tag{1}
$$
Here B includes all permanent energy actually present, not a removed reaction bed. Taking the infimum on the common kernel gives a ceiling independent of count, stiffness, position or shape. The infimum is a spectral problem on the compatible subspace. It need not equal the infinite-stiffness ceiling of a specific restricted connector family unless additional density/coercivity hypotheses are proved. This is the variational obstruction of spectral controllability applied to removal of the ideal frame, not a new claim of universal complete locking.

For aligned identical parallel strips occupying the same periodic material rectangle, with only ordinary normal difference observations of matching footprints, the common field W_i=W is invisible regardless of row positions and positive weights. This remains true for any number of normal difference springs, even distributed ones. Take zero membrane displacements. If every sheet has the same E,t,nu, but prescribed stress sigma_i, the exact common first free bending shape gives
$$
 \boxed{\lambda_{\rm cr}\le n\sigma_0/\sum_i\sigma_i.}              \tag{2}
$$
The same holds for co-located matching relative translation ports without offsets (or matching offsets common to both ends of each port). The field is not a rigid gauge: at q=2pi/L it has positive geometric work. For the six-strip stress values of INVERSE_MECHANICAL, all six stresses exceed sigma0, hence the bound is strictly less than 1. Simply removing its frame and replacing its coupling bed and outputs by ordinary aligned normal difference springs cannot preserve the target, much less the tuned three-dimensional critical kernel. A general finite coupled section with different local orientations or different physical offsets is NOT covered by this particular no-go.

## 2. Physically stacked aligned plates and work-conjugate face translations

Take n aligned parallel flat plates on the same in-plane domain T_L × [-b/2,b/2] at fixed midsurface heights z_i. The two longitudinal edges are free. Each plate has E_i,t_i,nu_i and prescribed nonnegative axial stress resultant S_i=sigma_i t_i, with S_sum>0; rotary initial-stress work on individual plates is omitted. Use membrane and Kirchhoff–Love bending energies as in the previous flat-strip model, with \(C_i=E_it_i/(1-\nu_i²)\), \(D_i=E_it_i³/[12(1-\nu_i²)]\). (C_i here is a membrane modulus, not the connector observation.) No reaction frame or distributed lever bed is present. Allow arbitrary positive relative face-translation springs between pairs at matching longitudinal/transverse coordinates with equal observation/traction footprints, signed offsets e_i and e_j satisfying z_i+e_i=z_j+e_j at their common physical transfer plane. Relative normal translation and the two tangential face translations may all be measured. Connector directions and metric may vary, provided they act on that same relative face displacement. We do not model local holes, unilateral contact, or initial stress redistribution. Distinct nonmatching footprint operators and moment transfer beyond these translations require a separate compatibility calculation.

For ANY periodic smooth W and in-plane field (U,V), take
$$
 \boxed{W_i=W,\quad u_i=U-z_i W_x,\quad v_i=V-z_i W_y.}            \tag{3}
$$
The face displacements of the two ends of each connector are then both (U-(z_i+e_i)W_x,V-(z_i+e_i)W_y,W). Their difference vanishes before averaging. Thus (3) is an admissible invisible subspace for every allowed location and stiffness; by density the corresponding H1/H2 fields are admissible. Relative affine modes have not been fixed. This supplies a rigorous compatibility test for eliminating the reaction frame even with genuine nonzero face offsets. It does not assume all compatible fields are of this form for a discrete or averaged connection network.

## 3. Explicit two by two ceiling for arbitrary layer heights and stresses

For fixed q=2pi m/L nonzero, choose fields constant in y,
$$
 W_i=w e^{iqx},\quad u_i=iq(a-z_iw)e^{iqx},\quad v_i=0
$$
with arbitrary complex constants w,a (a has units mm² if w is in mm). This is (3) and is admissible with free natural edges; it need not itself satisfy their natural traction conditions. The common area cancels from the quotient. Direct substitution gives
$$
 \lambda_{\rm cr}\le q²\min_{(w,a)\ne0}
 \frac{\sum_i[D_i|w|²+C_i|a-z_iw|²]}
 {\sum_i S_i[|w|²+q²|a-z_iw|²]}.                                \tag{4}
$$
In the (w,a) coordinates put
$$
 M=\begin{pmatrix}\sum D_i+\sum C_i z_i²&-\sum C_i z_i\\
 -\sum C_i z_i&\sum C_i\end{pmatrix},\quad
 H=\begin{pmatrix}\sum S_i+q²\sum S_i z_i²&-q²\sum S_i z_i\\
 -q²\sum S_i z_i&q²\sum S_i\end{pmatrix}.
$$
Both are positive definite in consistent units since sum D_i,C_i,S_i>0. Let \(\mathcal T=M_{11}H_{22}+M_{22}H_{11}-2M_{12}H_{12}\), \(m=\det M\), \(h=\det H\). Then the smallest generalized eigenvalue gives the completely closed certificate
$$
 \boxed{\lambda_{\rm cr}\le \lambda_{\rm flat}(q)=
 q²\frac{2m}{\mathcal T+\sqrt{\mathcal T²-4mh}}.}                \tag{5}
$$
The discriminant is nonnegative by simultaneous congruence with H^-1/2. The displayed expression avoids subtraction of close positive roots. It is invariant under shifting the origin of heights (change a accordingly). For each fixed (w,a) the quotient in (4) including q² is nondecreasing in q² (write numerator q² A and denominator B+q² C with A>0,B>=0,C>=0). Consequently the smallest of these flat transverse trial bounds is attained at |m|=1; this monotonicity is not asserted for the exact full-compatible transverse spectrum.

If all heights coincide z_i=z0, (5) reduces to min(q² sum D/sum S,sum C/sum S), so in the low bending branch the common constant trial is recovered. The exact free shape in (2) gives the sharper common bending bound for identical plates.

## 4. Full-domain compatible reduction with coincident elastic/stress centroids

For a common Poisson ratio nu and coincident elastic and stress centroids,
$$
 \bar z=\sum C_i z_i/\sum C_i=\sum S_i z_i/\sum S_i,
$$
choose z_i measured relative to this centroid. Substitution of (3) into the membrane/bending and geometric energies cancels all cross terms between U,V and W (separately in B and G). The exact energy restricted to this compatible subspace becomes the sum of a membrane form for (U,V) with coefficient C_sum, and a bending form for W with
$$
 D_{\rm eq}=\sum_i D_i+\sum_i C_i z_i²,\quad S_{\Sigma}=\sum_i S_i,\quad J_S=\sum_i S_i z_i².
$$
In particular the geometric bending work on this subspace includes an induced rotary term from the actual membrane displacements:
$$
 G_{\rm comp,b}[W]=\int_\Omega [S_\Sigma |W_x|²+J_S(|W_{xx}|²+|W_{xy}|²)].
$$
It appears even though the original individual plates omit rotary initial-stress work. Dropping it after imposing compatibility would change the ceiling.

For one nonzero longitudinal harmonic W=f(y)e^{iqx}, the exact compatible bending characteristic equation is that of
$$
 D_{\rm eq} f''''+(\lambda J_S q²-2D_{\rm eq}q²)f''
 +(D_{\rm eq}q^4-\lambda q² S_\Sigma-\lambda J_S q^4)f=0,          \tag{6}
$$
with natural free-edge conditions on both ends:
$$
 f''-\nu q² f=0,\qquad
 D_{\rm eq}(f'''-(2-\nu)q² f')+\lambda J_S q² f'=0.                \tag{7}
$$
These follow by integrating the variational form with respect to the unrestricted f,f' endpoint data; the sign of the prestress shear term follows from the negative geometric work. Use the four-state companion matrix A of (6), with state (f,f',f'',f'''), and boundary matrix
$$
 L_\lambda=\begin{pmatrix}-\nu q²&0&1&0\\
 0&-D_{\rm eq}(2-\nu)q²+\lambda J_S q²&0&D_{\rm eq}\end{pmatrix}.
$$
For a length-b transverse interval the exact characteristic determinant is
$$
 \boxed{\det\begin{pmatrix}L_\lambda\\L_\lambda e^{b A(\lambda,q)}\end{pmatrix}=0.} \tag{8}
$$
This finite matrix-exponential expression covers confluent roots without dividing by their separation. Select the first positive eigenvalue variationally (or with spectral screens); every such compatible bending first value is an upper bound on the original critical load. The compatible membrane spectrum is independent of W under the coincident-centroid assumption; the infimum of both branches and all nonzero harmonics is the exact Rayleigh minimum on (3). At zero harmonic geometric work vanishes in this periodic model. The full-compatible minimum is generally below the constant trial bound, and it can be evaluated without an assumed single transverse shape. If centroids differ, retain membrane-bending coupling in the compatible energy; formula (5) still holds but the separated ODE (6) does not. If Poisson ratios differ the membrane tensor sum and first moment, rather than just scalar C, must be used.

This result uses the entire admissible fields and actual work-conjugate face kinematics. It supplies a necessary feasibility test for any proposed ordinary stacked inverse design. A genuine folded section with different orientations and junction kinematics needs its own compatible subspace and is not excluded by (2) or characterized by (8).

## 5. Remaining inverse realization problem

The hybrid fractional construction cannot simply lose its frame/lever bed while keeping its prescribed stresses and replacing ports by identical aligned normal differences, by (2). The ordinary stacked case with real offsets is different: the compatible membrane strains may raise the ceiling, and (5)/(8) give necessary screens. These are not sufficient criteria for realization of the fractional kernel, nor a proof of impossibility for all folded members. In particular an ordinary self-equilibrated screw-only geometry satisfying all derivative conditions of MECHANICAL_REALIZATION §7 is still not constructed. A folded inverse design must first certify compatible-field feasibility, then the actual active kernel and signed port trace Jacobian, and then the curvature/alias hypotheses. No FE or physical test is claimed.

### Numerical common-mode screen for the six-strip stress data

For three copies at sigma_f and three at sigma_s from INVERSE_MECHANICAL, the bound (2) is (2sigma_0/(sigma_f+sigma_s)), approximately .964368654964. This is strictly less than 1 by the exact tuning inequalities sigma_f,s>sigma0, not by precision of the decimals. It applies when replacing the ideal elements by matching aligned normal difference connections, not to physical stacked offset face ports in §2. The tests compare (5) with independent generalized eigenvalues and height-origin invariance, and (8) with an even hyperbolic root and its full bending Rayleigh quotient.


## 6. Noncoincident elastic and stress centroids: exact coupled transfer

Keep the compatible subspace (3) with a common Poisson ratio, but choose the elastic centroid as z=0, so sum C_i z_i=0 without requiring sum S_i z_i=0. Define
$$
 C=\sum_i C_i,\quad \mu=\sum_i E_it_i/[2(1+\nu)],\quad
 D=\sum_i(D_i+C_i z_i^2),\quad S_j=\sum_i S_i^{layer}z_i^j\ (j=0,1,2).
$$
Here S_i^{layer} is the prescribed axial resultant of layer i per unit load multiplier; S_0>0. The compatible elastic work separates membrane and bending exactly, while the geometric work in the harmonic phase convention U=i u is
$$
 G_q=q^2\int [S_0(|w|^2+|u|^2+|v|^2)
 -2S_1\Re(q\bar w u+\bar\theta v)
 +S_2(q^2|w|^2+|\theta|^2)]dy,\qquad\theta=w'.
$$
The sign follows from the actual layer displacements (u-z_i q w,v-z_i theta,w). In particular S_0 S_2>=S_1² by the layer stress weights. For the target B-lambda G, the work-conjugate displacement/traction state x=(w,theta,u,v), f=(P,M,T,N) satisfies
$$
 x'=A x+B_f f,\qquad f'=Vx-A^T f,
$$
where
$$
 A=\begin{pmatrix}0&1&0&0\\\nu q²&0&0&0\\0&0&0&-q\\0&0&\nu q&0\end{pmatrix},
 \quad B_f=\operatorname{diag}(0,1/D,1/\mu,1/C),
$$
$$
 \boxed{
 V=\begin{pmatrix}
 D(1-\nu²)q⁴-\lambda q²(S_0+S_2q²)&0&\lambda S_1q³&0\\
 0&[2D(1-\nu)-\lambda S_2]q²&0&\lambda S_1q²\\
 \lambda S_1q³&0&[C(1-\nu²)-\lambda S_0]q²&0\\
 0&\lambda S_1q²&0&-\lambda S_0q²
 \end{pmatrix}.}                                                    \tag{9}
$$
The definitions M=D(w''-nu q²w), T=mu(u'+qv), N=C(v'-nu q u) are unchanged. The work-conjugate shear is now \(P=[2D(1-\nu)-\lambda S_2]q²\theta+\lambda S_1q² v-M'\). This extra term must be included in the free boundary and matching conditions, not merely in the interior ODE. These equations follow by first variation of the compatible work; the canonical block symmetry makes the state Hamiltonian. At each free external end set f=0. For a uniform strip, with \(\mathcal H=\begin{pmatrix}A&B_f\\ V&-A^T\end{pmatrix}\),
$$
 \boxed{\det [\exp(b\mathcal H)]_{f,x}=0.}                          \tag{10}
$$
This solves the coupled transverse spectrum with no assumption of a separated membrane eigenmode. At S1=0 the determinant factors into the two previous branches (up to the state ordering). At zero harmonic G vanishes, so there is no positive load restriction from it.

### 6.1 Sufficient high-harmonic and first-level screening

For a segment of length b_j, define the membrane lower bound m_j(q)=min(C(1-|nu|),mu)/J(q b_j), using J(x)=1+x²+6/5+12/x² for 0<x<1 and 18.2 for x>=1 (subdivide as in SPECTRAL_CERTIFICATES). The full membrane work is at least q² m_j(q)(||u||²+||v||²). For q b_j>=1 put g=m_j(q)-lambda S0. If g>0, complete squares in u and v in the target lower bound. Define
$$
 a=D(1-\nu²)-\lambda S_2-\lambda² S_1²/g,\qquad
 c=2D(1-\nu)-\lambda S_2-\lambda² S_1²/g.
$$
The resulting bound after dropping nonnegative completed squares is
$$
 Q_q\ge q²[(a q²-\lambda S_0)||w||²+c||w'||²].
$$
The same bound is valid with the small-q local m_j(q) if q b_j<1 and g>0. Strict inequalities \(a q²>\lambda S_0,\ c>0\) give positivity of all fields (retain the completed squares, so u,v cannot be nonzero with w=0). For all q>=q_M with q_M b_j>=1 this test is monotone in q² with fixed g,a,c; it screens the full high tail. More generally use the constant min of m_j(q_M) and min(C(1-|nu|),mu)/18.2 for all q>=q_M, by monotonic decrease of J on (0,1); this handles narrow segments. The segmentwise bound remains sufficient after imposing any compatible joint conditions. It is a sufficient test, not an assertion that all higher loads are excluded if the test fails.

For a uniform strip the same bound on the codimension-one complex subspace int w dy=0 is positive if \(a q²-\lambda S_0+c(\pi/b)^2>0\) and g,c>0. This follows from the mean-zero Neumann Poincare inequality, with no traction condition imposed on the trial field. Thus at most one transverse eigenvalue can lie at or below a target satisfying these strict inequalities. Combined with a first positive root below that target and the high-tail test, this identifies the first compatible eigenvalue variationally. Numerical determination of a root is still not an interval enclosure.

Example: two identical layers E=200000 MPa, nu=.3, t=1.5 mm, L=1000 mm, b=150 mm, z=(-.75,.75) mm, prescribed stresses (1.604218396814,1.493835473731) MPa treated here as exact decimal parameters of a new example, not the exactly tuned hybrid stresses. Then S0=4.6470808058175 N/mm, S1=-.124180788468375 N, S2=2.61398295327234375 N mm. At lambda=4.21 the membrane and completed-square tests above certify all |m|>=2 and the mean-zero-w subspace at |m|=1. The first characteristic root is approximately 3.85738851170034341. Independent integration of its reconstructed full field gives the same quotient. This is the compatible-subspace ceiling in load multiplier units for the two-layer example, not the critical load of a particular screw layout.

## 7. Transfer at compatible folds and layer terminations

For each oriented wall segment take a right-handed transverse frame t,n=e_x cross t, with the common longitudinal direction e_x. At a rigid fold the restricted displacement field has equal physical translations at the junction and equal small rotation theta about e_x (fixed angle fold). In the real axial phase frame, map a local reference line to a common junction at signed normal offset z by
$$
 S(z)=I-z q\,e_3e_1^T-z\,e_4 e_2^T
$$
in the one-based ordering x=(w,theta,u,v). It maps the local translations to (w,theta,u-zqw,v-ztheta). If the next frame t_+ is obtained by rotation phi of t_- about e_x, the common transverse components obey w_+=cos(phi)w_--sin(phi)v_-, v_+=sin(phi)w_-+cos(phi)v_-. The axial and theta components are invariant. Let R_phi denote this four by four orthogonal matrix. When the actual junction coincides with the two offset lines, the local displacement map and traction map are exactly
$$
 \boxed{J=S(z_+)^{-1} R_\phi S(z_-),\quad
 x_+=Jx_-,\qquad f_+=J^{-T} f_-.}                           \tag{11}
$$
The equality of the two oriented tractions is from stationarity of the restricted energy and the opposite outward signs. This is a symplectic map because x_+^*f_+=x_-^*f_-; it is not a guessed transformation of bending moment alone. For general junctions with tangential offsets, compliant folds or different physical rotation constraints derive the corresponding displacement map from their actual kinematics instead of using (11).

For a serial chain, multiply the segment transfers exp(b_j H_j) and the maps diag(J,J^-T) in physical order. Use the free-end determinant (10) for an open chain, or det(T-I)=0 for a closed chain with a consistently oriented return frame. For a branch node with p incident segments one can keep four common physical displacement/rotation variables and impose each incident segment's local displacement map and the sum of mapped outward tractions equal to zero. Together with both endpoint state vectors and each segment transfer equation this is a finite homogeneous linear system, whose nontrivial nullspace is the characteristic condition. There is no need to invert a segment force-displacement subblock at its poles. For q>0 the restricted elastic energy is coercive before constraints on each finite interval, so the characteristic system is a full-field variational spectral characterization on this specified compatible subspace. This construction assumes an actual compatible wall chain/network geometry. It gives a connector-independent upper ceiling only when the assumed fields annihilate every allowed connector observation, including its footprint and offsets. It is not a general characterization of the common kernel of arbitrary folded discrete connectors.

## 8. Actual shifted two-plate reference with opposite face offsets

Return to the periodic two plates of the original reference, E=200000 MPa, nu=.3, t=1.5 mm, L=1000 mm, transverse domains [0,150] and [130,280] mm, midsurface heights -t/2 and +t/2. Both longitudinal edges of each original sheet are free. Uniform axial stress is sigma on both sheets; the target multiplier in (9) is now sigma in MPa, with S_i^{layer}=t. Consider only matching relative face-translation observations on the common physical face z=0, with footprints fully inside the overlap. Assume no contact, no individual rotary stress work, no initial stress redistribution. Impose the invisible compatible kinematics (3) only on [130,150]; elsewhere each individual sheet has its independent full membrane and bending fields. This is a subspace of the original admissible full fields, not a new supported plate boundary condition. It is invisible for any allowed connector location/positive stiffness or shape in this class, before disk averaging. Consequently its first load is a global upper bound on every actual connected design.

The compatible subspace is exactly represented by three successive intervals: single sheet 130 mm, compatible double sheet 20 mm, single sheet 130 mm. On a single sheet use its own midsurface for the local reference (D=D_single, C=C_single, S0=t, S1=S2=0). In the overlap use the central elastic centroid; then
$$
 \boxed{C_{\rm lap}=2C,\quad\mu_{\rm lap}=2\mu,\quad
 D_{\rm lap}=8D,\quad S_0^{lap}=2t,\quad S_1^{lap}=0,\quad S_2^{lap}=2t(t/2)^2.}    \tag{12}
$$
In particular D_lap=2D+2C(t/2)^2=8D and the stress moment in (12) follows from the actual membrane fields on each sheet, not an independently imposed rotary-stress hypothesis. At y=130 the continuing lower sheet has x_single=S(-t/2)x_lap, so x_lap=S(t/2)x_single. At y=150 the continuing upper sheet has x_single=S(t/2)x_lap. The maps are the same S(t/2) in the propagation direction. All four displacements and work conjugate tractions match in the restricted variational space. The terminating sheet at either joint has no independent trace variation within that restricted space; its contribution is included in the total lap traction. Do not impose an extra individual zero traction at the artificial restricted-space junction. The original free-edge admissible space places no essential restrictions on these trials.

Let E_s(130) and E_l(20) be the state transfers at stress sigma and q, and \(\mathcal J=\operatorname{diag}(S(t/2),S(t/2)^{-T})\). The first compatible stress is obtained from
$$
 \boxed{\det [E_s(130)\mathcal J E_l(20)\mathcal J E_s(130)]_{f,x}=0.}       \tag{13}
$$
At q=2pi/L the first positive root is numerically
$$
 \sigma_{\rm comp}=2.763533236918568964181\ {\rm MPa}.
$$
A 48-digit transfer calculation reconstructs the field from a nonzero free-left displacement vector in the kernel of the right traction block; the right traction residual and direct integration of the actual membrane and bending work on all three intervals agree with (13). The small calculation uses 24-point Gauss rules per interval. No matrix symmetrization or transverse modal truncation is used.

The spectral selection is independently screened at sigma=2.8 MPa: on every interval the membrane bound is positive uniformly for all |m|>=1, using the local small-q bracket or 18.2 subdivision as appropriate. On every interval the bending coefficients \(a_j=D_j(1-\nu²)-2.8 S_{2,j}\), \(c_j=2D_j(1-\nu)-2.8 S_{2,j}\) are positive and \(a_j(2q)^2>2.8 S_{0,j}\); this excludes all higher harmonics. At m=1, w and theta are continuous across the layer junctions; use the global subspace int_0^280 w=0 and the bound
$$
 \min_j a_j\,q²-2.8\max_j S_{0,j}+\min_j c_j(\pi/280)^2>0
$$
to exclude every transverse level except possibly one. These strict inequalities can be verified directly from the given constants, independently of the characteristic root. Thus (13) with its first positive root below 2.8 specifies the first compatible spectrum; the decimal root and residual are multiprecision numerical checks, not interval-certified root existence in a printed decimal bracket. The eigenvalue can also be defined variationally without a numerical root selection.

Therefore all original two-plate designs with these matching full vector face observations satisfy \(\sigma_{\rm cr}\le\sigma_{\rm comp}\). This upper ceiling is larger than the historical scalar opening-only compatible ceiling; the models differ because the relative tangential face observations impose additional membrane strains on the invisible subspace. Neither this result nor the inequality sigma_comp>1.51 proves that a particular connector design can reach 1.51 MPa. The common kernel of finite-radius disk observations may be larger than the pointwise compatible subspace, and the finite stiffness optimum is separate. The actual reference lapped geometry is solved here only for its compatible-subspace spectral ceiling. No ordinary screw-only fractional geometry or physical validation is asserted.


### 8.1 Directed rational certificate of the first compatible root

The earlier decimal evaluation in §8 is now supplemented, for this specific shifted-lap example, by an actual rational interval certificate:
$$
 \boxed{2.7635332369185689<\sigma_{\rm comp}<2.7635332369185690\quad{\rm MPa}.}
$$
The implementation in verification/compatible_enclosure.py uses fixed-point rational endpoints (integer multiples of 10^-65), outward rounding by integer division, and a rational enclosure of pi by Machin's identity with the alternating arctangent remainder. All exact material, stress endpoint and geometry data are rational. The common positive diagonal similarity scaling of the eight-state transfer preserves the sign of the traction block determinant. For each matrix exponential, scale by powers of two until an interval upper bound on the induced infinity norm is <=1. Use the Taylor polynomial through degree 48 and add the explicit remainder bound
$$
 \|R_{48}\|_\infty\le\frac{1}{49!}\frac{50}{49}
$$
to each entry, then square with interval multiplication. All determinant products and sums use exact outward interval operations. There is no inverse of an uncertain boundary block. For the scaled determinant at the lower stress endpoint, a containing decimal interval is [4.02182680868929e-17,4.02182680868930e-17]; at the upper endpoint it is [-2.24455811685977e-17,-2.24455811685976e-17]. The actual rational determinant interval widths are less than 5.13e-55. The signs are checked by exact rational comparisons, not by these displayed rounded decimals.

Continuity of the determinant gives at least one positive root in the bracket. The exact rational inequalities in lap_spectral_screen at target 2.8 verify positivity of all |m|>=2, all membrane-only directions, and the codimension-one mean-zero-w subspace at |m|=1, as described in §8. The nonzero-harmonic elastic form is positive, and the geometric form nonnegative; the min-max principle then permits at most one transverse generalized eigenvalue at or below 2.8 in harmonic 1. Hence the bracket contains the first compatible eigenvalue and no lower positive load of that subspace is missing (harmonic -1 is the conjugate copy). This upgrades only the shifted-lap compatible-subspace root, not the old four-angle numbers, the unequal-centroid example of §6, or the actual finite-stiffness discrete design. The high-precision Rayleigh quotient remains an independent diagnostic. Neither this enclosure nor the upper ceiling certifies the reachability of a target by connectors.
