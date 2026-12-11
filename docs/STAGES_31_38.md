# Recovered intermediate developments: spectral theory and constrained relaxation (stages 31–38)

## Provenance

This file reconstructs the detailed retained record of the intermediate analytical conversation on 2026-12-11. It is not a recovered verbatim transcript. The original texts and code for these stages are not currently accessible. Statements below distinguish exact reductions, proofs that can be checked directly, and reported numerical or asymptotic results requiring independent verification. All results use prescribed prestress, not a design-dependent G. Retain relative affine freedoms, and remove only common gauges. If B has a relative kernel, handle it explicitly or use a coercive augmented norm before invoking an energy-space theorem.

## Stage 31 — spectral visibility, resolvent and inverse design

Let H be the Hilbert space with coercive energy inner product B (after the appropriate treatment of its kernel); T self-adjoint compact nonnegative, G(u,v)=<Tu,v>_B; C:H->Z bounded into a finite-dimensional observation space; K>=0. Then the pencil in the energy metric is

$$
I+C^*KC-\sigma T.
$$

Define H_d=intersection_{n>=0} ker CT^n and H_v=closure span{T^n ran C*:n>=0}. Orthogonality gives H_d=H_v^perp. Self-adjointness makes both invariant under T; the stiffness perturbation is zero on H_d and takes values in H_v. For an eigenspace E_j with dimension m_j, its dark multiplicity is m_j-rank(C|E_j). This is an invariant-space statement: a vector in ker C alone need not be an eigenvector or lie in H_d.

For sigma outside the unconnected poles the exact secular equation is

$$
R(\sigma)=C(I-\sigma T)^{-1}C^*,\qquad
\det(I+K^{1/2}R(\sigma)K^{1/2})=0.
$$

A null vector of the small matrix reconstructs the full field by applying the unconnected resolvent to the corresponding observation load. At poles use the full pencil or an explicit pole-projected block, rather than omitting pole eigenvectors. Positive finite-rank perturbations give the usual min-max interlacing for ordered positive buckling loads, with the appropriate rank and existence of the indexed loads.

For a fixed candidate observation set and target sigma below the rigid ceiling, define condensed energy F_star(y)=inf_{Cu=y}(B[u]-sigma G[u]). When the restriction to ker C is coercive and C is surjective onto the independent coordinates, this is a quadratic form. The target condition is F_star+K>=0 in matrix order. Diagonal or block-diagonal physical stiffness budgets form an SDP; general PSD K is a relaxed design class (see THEORY.md). A cone contact constraint is not in general invariant under the dark/visible projections, so the bilateral splitting cannot be copied into the cone problem.

## Stage 32 — observation Gramian and certified reduction

For 0<alpha<sigma_1^0 in consistent load units set X=alpha T, ||X||<1. Define the positive observation Gramian

$$
W_\alpha=\sum_{n=0}^\infty X^n C^*C X^n,\qquad
W_\alpha-XW_\alpha X=C^*C.
$$

In a B-orthonormal spectral basis of T, with x_i=alpha/sigma_i^0, the block formula is W_ij=C_i^*C_j/(1-x_i x_j); zero geometric eigenvalues are included with x_i=0. The nonnegative summands give ker W_alpha=H_d. For finite observation space this Gramian is compact. If P_p projects onto the leading p Gramian eigenvectors and omega_{p+1} is the next eigenvalue, then

$$
\sum_{n\ge0}\|CX^n(I-P_p)u\|^2
\le\omega_{p+1}\|u\|_B^2.
$$

Thus sqrt(omega_{p+1}) controls the weighted observation sequence, not directly every load error. Projection of the Stein identity and residual evaluation allow a Krylov-type approximation without forming the full spectral expansion. Near a target pole, use a retained unstable/critical block and stable complement rather than an uncontrolled single global truncation. The retained record also describes rational Krylov/Stein residual bounds and hybrid Schur reductions; original detailed algorithm, shift schedule and numerical implementation are unavailable here, so no performance certification is asserted.

For a coercive complement with norm H_F, unilateral minimization is a metric projection onto the feasible closed convex set. Projection is nonexpansive when the set is fixed; changes in the admissible set with a critical amplitude need their own continuity estimates.

## Stage 33 — harmonic observation design and exact alias reduction

For a finite harmonic target space and prescribed trace stiffness, maximize the smallest eigenvalue of its observation Gram matrix (E-optimal design). In the special case of the real cosine/sine modes 1..M, uniformly spaced points with equal stiffness balance all squared observations and cross terms when N>=2M+1. Orthogonality follows by vanishing discrete moments of orders 1..2M. For M=1 without the constant mode, two equal points separated by a quarter wavelength already balance the sine/cosine pair; equispacing over the full period at two antipodal points would fail. These are sufficient constructions for that finite harmonic space, not all generalized E-optimal plate designs.

The exact periodic alias elimination for a retained harmonic and uncoupled stable higher harmonics gives

$$
K_{\rm eff}=(K^{-1}+R_{\rm alias})^{-1}.
$$

Here K and R_alias must be in the same discrete or line observation normalization. For bounded total line stiffness and normal plate point observation the leading alias compliance is proportional to pitch cubed, because the single transverse trace symbol is proportional to |q|^-3. The membrane/slope case is different (STAGES_45_46.md).

## Stage 34 — Bloch strip and dispersive correction

For period h, Bloch quasi-wavenumber kappa and harmonic q_l=kappa+2pi l/h, the free-strip operator is

$$
D(\partial_y^2-q_l^2)^2-\sigma t q_l^2.
$$

At each free edge, W''-nu q_l² W=0 and W'''-(2-nu)q_l² W'=0. Its forced Green response is a four-exponential (or repeated-root) solution with the point shear jump and free boundary conditions. The alias compliance in per-connector coordinates was reported as R_alias=h² H+O(h⁴) for fixed retained kappa, separated rows, normal point observation and bounded stress. With connector stiffness K_h=h Lambda this gives the equivalent *line* stiffness

$$
\Lambda_{\rm eff}=\Lambda-h^3\Lambda H\Lambda+O(h^5).
$$

Equivalently the line-normalized alias compliance is h times the per-connector compliance. H contains the local Green coefficient and appropriate rigidity factors. On a spectrally isolated observable band edge, an ordinary quadratic band expansion can give a detuning cost of order tau² (tau denotes the small band detuning here, not the count/stiffness ratio). Do not claim a full band gap in an infinite plate pair: the common plate branch can have infimum zero at vanishing longitudinal wave number. The exact dispersion/edge constants and any nondegenerate band hypotheses must be recovered for each application.

## Stage 35 — finite rigid layouts versus full compatibility

Define Z_A=ker(full relative compatibility observation), Z_N=ker C_N. Nested subspaces imply

$$
\sigma_{\rm cr}\le\sigma_{R,N}\le\sigma_A.
$$

If there is a fixed forbidden strip next to the interface edge, take a connector-invisible perturbation v supported there. If the fully compatible critical field e_A has nonzero residual Q_A(e_A,v), then an appropriate signed perturbation e_A+epsilon v lowers its Rayleigh quotient; for contact choose an admissible one-sided variation with negative cross work. This can leave a strictly positive ceiling deficit independent of count and stiffness. The required cross work/sign is essential.

At a fixed finite layout, with isolated G-normalized rigid mode and independent bounded observations, let f_j be the rigid reactions at the connector coordinates. For scalar stiffnesses increasing proportionally,

$$
\sigma_{R,N}-\sigma_{\rm cr}
=\sum_j |f_j|^2/k_j+O(K^{-2}),\qquad K=\sum k_j.
$$

Minimization gives k_j proportional to |f_j| and leading loss (sum |f_j|)²/K by Cauchy–Schwarz. This assumes positive relative stiffness for the controlled coordinates and a fixed spectral gap; zero-reaction coordinates need separate treatment rather than substituting zero in the expansion.

For a degenerate constrained cluster with reaction row f_j^T in a G-orthonormal basis, the loss matrix is sum f_j f_j^T/k_j. Its optimized largest eigenvalue has the dual expression

$$
\frac1K\max_{X\succeq0,\ \operatorname{tr}X=1}
\left(\sum_j\sqrt{f_j^TXf_j}\right)^2 .
$$

Indeed largest eigenvalue is the maximum of trace against such X; minimization over positive stiffness fractions is convex and the max is linear in X before minimization. The scalar allocation for a fixed X follows by Cauchy–Schwarz. Boundary allocations use an infimum/limit; a minimax argument is required for equality. The uniform cluster theorem in TWO_MECHANISMS.md supplies an independent fixed-layout error route, not a proof of the joint layout limit.

### Two-plate fully compatible reference

b=150 mm, overlap o=20 mm, t=1.5 mm, L=1000 mm, E=200000 MPa, nu=.3. The union width is 280 mm and co-located perfectly compatible scalar bending has D_eff=a(y)D and t_eff=a(y)t with a=1,2,1 on widths 130,20,130 mm. Use a 4-by-4 displacement/slope/moment/shear transfer on each interval with continuity of physical state and both outside edges free. At q=2pi/L the historically reported lowest stress is 1.5149992857 MPa versus 1.493833022 for a single free strip. These are not the four-angle eccentric ceiling ~92.995 MPa. A first-load claim requires all longitudinal/transverse branches to be screened, not just a root of one determinant. Neither the exact original transfer code nor the interval certificate was recovered.

## Stage 36 — vector kinematics and partial interaction

A Kirchhoff–Love facet has membrane u in H^1 and normal w in H^2. Physical surface observation includes u^parallel+w n-zeta grad w; average this over positive connector footprints for the tangential/slopes channels. Point evaluation of u or grad w in 2D is not a bounded observation. Do not impose it in the energy space without regularization.

A reduced beam partial-interaction model, after eliminating axial/relative variables, yields the reported form

$$
D_{\rm eff}(q)=D_0+R_A^T L(q^2I+L)^{-1}R_A.
$$

Here L is the positive semidefinite axial-slip stiffness operator normalized by the relevant axial rigidity, R_A the coupling from bending to that normalized axial coordinate, and D_0 the no-composite baseline. It follows by diagonalizing L: on a channel of eigenvalue ell, the composite contribution is multiplied by ell/(q²+ell), between zero and one for q nonzero. The formula is for the reduced quadratic beam model, not an identity for arbitrary folded full plate fields; the original coordinate definitions were not recovered. In a 1D beam shear channel the regular periodic sampling correction has order h², rather than the h³ of a 2D plate normal trace.

## Stage 37 — full-field mechanism projections and mixing

Use chosen kinematic subspaces for common global motion, common twist, relative section distortion and intra-component/local deformation. If P_G,P_T,P_D,P_L are mutually G-orthogonal projections on the relevant geometric quotient, their sum is identity and the fractions G[P_alpha u]/G[u] sum to one. Such a decomposition must be defined and verified for each section; a kinematic basis is not automatically G-orthogonal or a GBT modal basis.

Connection energy has cross work:

$$
S[u]=\sum_\alpha S[P_\alpha u]+2\sum_{\alpha<\beta}
\langle CP_\alpha u,KCP_\beta u\rangle .
$$

Thus cancellation in observation can occur despite sizeable individual components. The index S[u]/sum S[P_alpha u] is defined for positive denominator; for m components it lies between 0 and m by the triangle and Cauchy–Schwarz inequalities. This is a diagnostic of connector work, not a new additive mechanical energy partition.

Retaining a mechanism block and eliminating its stable full-field complement gives an exact Schur form when the complement is coercive. Symmetry can separate invariant sectors (e.g. D4 for the symmetric linear section); a nonzero off-diagonal term between two near modes leads to mixed eigenvectors and avoided crossing in the 2-by-2 reduced matrix. With unilateral contact, a symmetry of the cone does not imply that independent signed sector minimizations are valid. See TWO_MECHANISMS.md for the later rigorous uniform pair theorem.

## Stage 38 — exact deficit formula for a compatible critical cluster with contact

Let sigma_A be the compatible critical load; E_A is its finite G-orthonormal critical space, F its G-orthogonal complement. Assume K_cone is a closed convex cone and E_A is in its lineality (both signs admissible), so K_cone=E_A+(K_cone intersect F). Let Q_A=B-sigma_A G, H=Q_A|_F+S|_F, and assume H is uniformly coercive in the chosen energy norm. Put b_i(v)=Q_A(e_i,v), b(v)=(b_i(v)). The compatible eigenvectors have zero observation, so connector cross terms vanish. For u=Ea+v,

$$
Q_{\sigma_A-\Delta}[u]+S[u]=
H[v]+\Delta G[v]+\Delta |a|^2+2a^T b(v).
$$

For Delta>0 minimize over a, obtaining H[v]+Delta G[v]-||b(v)||²/Delta. Hence the exact loss of first load (provided no unrelated negative directions/zero-energy gauge remain) is

$$
\boxed{\Delta=\sup_{v\in K_{\rm cone}\cap F,\ v\ne0}
\frac{2\|b(v)\|^2}
{H[v]+\sqrt{H[v]^2+4G[v]\|b(v)\|^2}}}.
$$

The zero-loss case follows by continuity. This is a scalar-root representation of a cone supremum, not an explicit solution of every active set. Define eta=sup ||b(v)||²/H[v] over the same cone and c=sup G[v]/H[v]. Since G>=0,

$$
\frac{2\eta}{1+\sqrt{1+4c\eta}}\le\Delta\le\eta,\qquad
0\le\eta-\Delta\le c\eta^2 .
$$

The last inequality follows by rationalizing the lower bound or the root equation. The leading compliance functional for a critical amplitude a is exactly

$$
\mathcal F(a)=\sup_{v\in K_{\rm cone}\cap F}
[-2a^Tb(v)-H[v]]
=\|\Pi_{K_{\rm cone}\cap F}^{H}(-H^{-1}b^*a)\|_H^2 .
$$

Projection identity follows by completing the square and orthogonality of a cone projection to its residual. F(a) is convex, positively 2-homogeneous (not necessarily even); sqrt(F(a)) is Lipschitz with constant at most sqrt(eta), since it equals the nonnegative support function of the cone intersect the H-unit ball. eta=max_{|a|=1} F(a). For bilateral F this becomes a^T b H^-1 b^* a, a finite-dimensional PSD compliance matrix. For a nearly degenerate retained cluster a diagonal load separation D_A competes with F(a), giving leading min over |a|=1 of a^T D_A a-F(a) when the complement is controlled. Error estimates for shifted clusters need their own uniformity.

Uniform H-coercivity for a family of penalties is typically obtained by contradiction: bounded normalized energy sequences have compact geometric convergence, vanishing penalty observations force weak limits into the compatible space, and the compatible gap excludes a nonzero limiting complementary instability. This proof needs the actual penalty-enforcement and compactness hypotheses, especially when point coordinates move or the relative affine kernel is present. Without the lineality assumption the exact scalar elimination may violate contact; instead use the fixed-amplitude constrained reduction in CONTACT.md.

## Dependencies and limits

These steps link the general observation theory to the boundary-layer optimization in STAGES_29_44.md and the vector model in STAGES_45_46.md. No original Krylov scripts or stage-by-stage numerical proofs have been recovered. Distinguish this archival reconstruction from fresh verification and from the later new modal-pair proof.
