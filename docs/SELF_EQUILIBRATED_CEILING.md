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
