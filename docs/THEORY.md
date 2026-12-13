# Analytical theory and principal derivations

## 1. Energy and full-field solution
Work on a real or complex Hilbert energy space with rigid common gauges removed, B coercive on the appropriate quotient, G nonnegative/compact relative to B for discrete buckling spectra, bounded observation C, and K positive semidefinite. Hold the pre-buckling stress distribution fixed unless rederived. The generalized buckling pencil is
$$ (B+C^*KC)u=\sigma Gu. $$
For a plate, $D=Et^3/[12(1-\nu^2)]$, $B=D\int(w_{xx}^2+w_{yy}^2+2\nu w_{xx}w_{yy}+2(1-\nu)w_{xy}^2)$, $G=t\int w_x^2$. For periodic x, q_m=2πm/L and
$$ L_qW=D(\partial_y^2-q^2)^2W-\sigma tq^2W. $$
Free unloaded edges: $W''-\nu q^2W=0,\ W'''-(2-\nu)q^2W'=0$.
Homogeneous roots $r_\pm^2=q^2\pm|q|\sqrt{\sigma t/D}$; use analytic continuation or repeated-root basis when needed. State transition $Y(y)=e^{yA}Y(0)$ plus point-force jumps. Green function reconstructs all fields, not an assumed edge shape.

## 2. Visibility and ceilings
$T=B^{-1}G$ in the energy metric. Invisible invariant space
$$ \mathcal H_{\rm dark}=\bigcap_{n\ge0}\ker(CT^n). $$
An unconnected eigenvector with Cu=0 retains its eigenvalue under all positive K. For an eigenspace E_j, invisible multiplicity = dim(E_j)-rank(C|E_j). Do not equate every kinematic null vector with a spectral dark mode.
For fixed K and positions, min–max gives $\sigma_{\rm cr}\le\sigma_{R,N}\le\sigma_A$ where the admissible spaces are nested: full compatibility implies discrete compatibility. At fixed finite N and isolated constrained mode, the stiff-penalty correction may scale as 1/K. A finite forbidden strip can prevent convergence to the full compatibility ceiling even as N,K→∞.

## 3. Exact inverse target (bilateral)
Let $Q_0=B-\sigma_\star G$, with finite negative space E, positive coercive F, no target pole; relative affine kernels must be treated separately. Normalize E by G and put $D_\star=\operatorname{diag}(\sigma_\star-\sigma_i^0)$, $R_F=C_F Q_F^{-1} C_F^*$. Elimination of F gives
$$ S_E=-D_\star+C_E^*(K^{-1}+R_F)^{-1}C_E. $$
Thus stability is equivalent to $D_\star^{-1/2}C_E^*(K^{-1}+R_F)^{-1}C_E D_\star^{-1/2}\succeq I$. For semidefinite K use its square-root form or a limit. This is a sufficient but not necessary condition on a unilateral cone.

For invertible Q0 and finite observation space let $R=CQ_0^{-1}C^*$. When $n_-(R)=n_-(Q_0)=p$, the unrestricted PSD matrix trace-budget optimum is $K^\star=R_-^\dagger$, budget $\sum_{i=1}^p\rho_i^{-1}$ for negative eigenvalues $-\rho_i$. The proof is given below and uses a fixed observation metric; heterogeneous channels have different units and require a dimensionally meaningful weight. Independent screws impose diagonal/block constraints; the unrestricted optimum is not a direct screw design.

## 4. Measure-valued design and witness
Let $\mu=\sum_j k_j\delta_{P_j}$ or a nonnegative finite measure. Minimize $K=\mu(\mathcal P)$ subject to
$$ Q_0[u]+\int |C_Pu|^2\,d\mu(P)\ge0 $$
for all u in the relevant space or cone. A sufficient global certificate uses critical admissible fields u_l and positive weights absorbed into their normalization, $\Psi(P)=\sum_l|C_Pu_l|^2\le1$, with $\Psi=1$ on the support of a feasible candidate $\mu^\star$. Then every feasible K obeys $K\ge\int\Psi d\mu\ge-\sum_lQ_0[u_l]=K^\star$. Averaging translations is allowed by periodicity/convexity. For existence and exact duality see G1–G4 in §11 below. Uniqueness needs additional information. The mere maximum of a first-mode displacement is not sufficient.

Exact 1D periodic model with stiffness D_s and deficit d: for N nodes, admissible if $L\sqrt{d/D_s}/(2N)<\pi/2$,
$$ K_N^\star=2N\sqrt{D_sd}\tan[(L/2N)\sqrt{d/D_s}]. $$
Cell elimination with common endpoints gives -2D_sω tan(ωl_j/2); Jensen convexity yields equal spacing; equal stiffness attains bound. Expansion:
$$ K_N^\star=dL+d^2L^3/(12D_sN^2)+d^3L^5/(120D_s^2N^4)+O(N^{-6}). $$
Check the cell Dirichlet threshold before applying.

## 5. Discreteness, asymptotic constants and order of limits
For an interior single plate $\widehat G(k)=\int_{\mathbb R}[D(k^2+\xi^2)^2]^{-1}d\xi/(2\pi)=1/(4D|k|^3)$ at leading order. Free half-plane edge coefficient $2/[D(1-\nu)(3+\nu)|k|^3]$. Relative rigidity for identical plates $D_r=D/2$.
$$ H_I=\zeta(3)/(16\pi^3),\quad H_F=H_I[1/2+4/((1-\nu)(3+\nu))]. $$
For fixed interior rows, periodic alias compliance $R_{\rm alias}\sim H_Ih^3/D_r$. For the limit one free edge and one interior observation use H_F, subject to the clearance/h ordering.

For a probability measure on at most n nodes on the circle, the reported sharp periodic bound for s>1 is
$$ \sum_{m\ne0}|\widehat\mu(m)|^2/|m|^s\ge2\zeta(s)/n^s. $$
Hardy/Blaschke witness: for each t>0 choose real mean-zero f_t with f_t(x_j)=1 and weighted squared Fourier norm (exp(nt)-1)/2; Cauchy–Schwarz then integration with t^(s-1)/Γ(s) yields the bound. Equispaced equal weights attain it. The construction and uniform spatial localization must be fully checked before asserting a global plate theorem.

For fixed target and m separated optimal continuous rows with stiffness Λ_r, candidate sharp law
$$ K_N^\star=K_\infty^\star+A^\star/N^3+o(N^{-3}),\quad A^\star=L^4[\sum_r(\Lambda_r^2 H_r/D_{r,r})^{1/4}]^4. $$
Derive row allocation by minimizing $\sum c_r/\alpha_r^3$ with Σα=1; $\alpha_r\propto c_r^{1/4}$. Two equal rows yield $16 L^4\Lambda^2H_r/D_r$. Periodic upper constructions do not alone prove arbitrary-layout optimality. Need uniform localization for clustered points/vanishing weights, strict support certificate, cutoff energy, low modes, separation and contact feasibility. The two-row coefficient is conditional for contact and global arbitrary designs.

Near compatibility, prior results report deficit $C_K K^{-1/3}+C_D K^{2/3}N^{-3}$ in a separated flexible regime and $N^{-1}+K^{-1/3}$ in a joint scale bound, with crossover K/K_ref~N^3. Nonzero moment reaction and access to boundary layers are required; not uniform across all regimes. Reported allocation $K_e\propto|\beta_e|^{3/2}/\sqrt{D_{r,e}}$, $N_e\propto|\beta_e|^{3/4}/\sqrt{D_{r,e}}$ under specific cell assumptions. Do not generalize without recovering definitions and units.

## 6. Capacity and vector transfer
Normal point observations on H2 plate are continuous; membrane H1 point values in 2D and point slopes of H2 are not. Logarithmic cutoff with value 1 at radius ε and 0 at R costs $2\pi/\log(R/\epsilon)\to0$. Finite footprint is required for those critical channels. Matrix local compliance $R_a=H\log(\ell_0/a)+R_{\rm finite}+o(1)$; effective stiffness $(K^{-1}+R_{\rm local})^{-1}$.
For periodic vector observations the principal blocks may scale as |q|^-1, |q|^-2, |q|^-3 (tangent, mixed, normal). Alias renormalization
$$ \Lambda_{\rm eff}=(\Lambda^{-1}+R_{\rm alias})^{-1},\qquad
\Lambda_h=\Lambda_c^{1/2}(I-\Lambda_c^{1/2}R_{\rm alias}\Lambda_c^{1/2})^{-1}\Lambda_c^{1/2}. $$
Require the middle matrix positive definite. Reported N^-1 tangential/slope and N^-3 pure normal costs are for a suitable regularized periodic regime, not point membrane constraints. Finite footprint may produce N^-2 bias in normal channels. Proposed generic exponent $\gamma=(2p-2r-d_\Omega+d_\Gamma)/d_\Gamma$ is only a scaling hypothesis; point evaluation needs $p-r>d_\Omega/2$, critical cases require log/footprint treatment. A disk intersecting an edge is not an interior disk.

## 7. Topology and modal competition
For identical components and common edge observation, $Q=I_m\otimes Q_0+L_{\rm graph}\otimes S_0$ diagonalizes by graph eigenvectors. General components instead require $\operatorname{diag}(Q_i)+\sum_e C_e^*K_e C_e$. Generic planar rigid ring of m bodies with independent pin constraints: m-3 relative mechanisms, or $3m-\operatorname{rank}(C_{\rm rigid})-3$. Not a proof of exact dark elastic modes.
Mechanism projection decomposition $I=P_G+P_T+P_D+P_L$ has additive geometric fractions only for G-orthogonal projections. Connector cancellation index $S[u]/\sum_\alpha S[P_\alpha u]$ is defined if denominator positive; cross terms can reduce or amplify observation. GBT describes deformation; this program seeks to quantify control of deformation. Do not claim equivalence or comparable maturity.

## Proof of the unrestricted matrix budget and scope of the modal theorem

Identify the self-adjoint invertible target form $Q_0$ with its energy-space operator. Let the negative eigenpairs of $R=CQ_0^{-1}C^*$ be $Re_i=-\rho_i e_i$, with $\rho_i>0$ and orthonormal $e_i$, and assume their number equals the finite negative index of $Q_0$. Put $v_i=Q_0^{-1}C^*e_i$. Then $Q_0(v_i,v_j)=-\rho_i\delta_{ij}$ and $Cv_i=-\rho_i e_i$. Testing any feasible stiffness on $v_i$ yields $e_i^*Ke_i\ge1/\rho_i$. Positivity of $K$ therefore gives $\operatorname{tr}K\ge\sum_i1/\rho_i$.

On the $Q_0$-orthogonal complement of the span of the $v_i$, $Q_0\ge0$ by exhaustion of the negative index; there $e_i^*Cu=0$. Hence $K_*=\sum_i e_i e_i^*/\rho_i$ cancels the negative block exactly, introduces no cross term and attains the trace bound. This proof fixes the meaning of $R_-$ as the positive magnitude of the negative part. A cost across unlike physical channels requires prior nondimensionalization or a prescribed metric. Positivity on the entire space is sufficient on a contact cone. For a *single* homogeneous gap inequality the cone and its negative cover the space, so positivity there can even be equivalent; for several coupled contact inequalities necessity in general fails.

The [uniform pair theorem](TWO_MECHANISMS.md) addresses a complementary direct problem, giving both ordered loads and their finite-stiffness error when the rigid load separation may vanish.

## Intermediate derivations and proof dependencies

For the detailed reconstruction of stages 29–46, use [STAGES_29_44.md](STAGES_29_44.md) for the near-compatible cell and sharp circular quadrature/interior microproblem, [STAGES_31_38.md](STAGES_31_38.md) for the observation Gramian and exact unilateral cluster deficit reduction, and [STAGES_45_46.md](STAGES_45_46.md) for full-plane vector symbols and finite-footprint alias formulas. Their analytical status and limit order are explicit. In particular the near-ceiling two-term law and fixed-target discreteness coefficient are distinct. Do not equate a local cell or periodic exact result with a global structural optimum without the uniform localization theorem.


## 8. Sharp fixed-target discreteness on a prescribed periodic scalar row (new proof)

This is a new analytical completion, not a recovered stage-51 transcript. It removes arbitrary-longitudinal-layout uncertainty on ONE prescribed row, including multiple critical harmonics. It does not prove arbitrary transverse placement, multiple interacting rows, contact, or a joint near-ceiling limit.

Let the target form be invertible after only justified gauges/relative affine treatment. Its negative space has one visible direction per carrier \(j\in\mathcal M\), a finite set of integers (complexification of real sine/cosine pairs is allowed). Normalize its scalar row trace to \(e^{ij\theta}\), \(\theta=2\pi x/L\), and its negative energy to \(-d_j|u_j|^2\), \(d_j>0\). The positive complement is coercive, translation invariant, and its row compliance has absolutely convergent Fourier series \(R(\theta,\phi)=\sum_m r_m e^{im(\theta-\phi)}\), \(r_m\ge0\). Assume \(r_m>0\) for \(m\notin\mathcal M\), and
\[
r_m\sim\gamma |m|^{-s}\quad (m\to\pm\infty),\qquad s>1,\quad \gamma>0.
\]
The coefficients at the carrier frequencies are positive-complement compliances, NOT full indefinite Green coefficients. A zero coefficient outside the carrier set, an unobserved negative direction, unresolved affine kernel, or multiple independent negative directions with the same scalar trace harmonic is not covered.

Set \(a_j=1/d_j-r_j>0\), \(a_*=\min_j a_j\), \(B_\infty=1/a_*\). This is the exact continuous minimum total stiffness: translation averaging of the feasible measure gives a uniform feasible measure of the same cost, and its Fourier equations require \(1/B\le a_j\) for every carrier. Let \(B_N\) be the infimum over at most N distinct points on this row, with positive independent spring weights (coincident points can be merged). Then
\[
\boxed{\lim_{N\to\infty}N^s(B_N-B_\infty)=2\gamma\zeta(s)B_\infty^2.}
\]
Here the target is fixed before N tends to infinity.

**Proof of the global lower bound on this row.** At any feasible design write \(C_{ij}=e^{ij\theta_i}\), \(M=\operatorname{diag}(1/k_i)+R_N\), \(D=\operatorname{diag}(d_j)\). Section 3 gives \(C^*M^{-1}C\succeq D\). In particular C has full column rank and for each j,
\[
\min_{C^*p=e_j}p^*Mp=e_j^*(C^*M^{-1}C)^{-1}e_j\le 1/d_j.
\]
For such p put \(b_i=p_i e^{-ij\theta_i}\) and \(\widehat b(\ell)=\sum_i b_i e^{-i\ell\theta_i}\). Thus \(\widehat b(0)=1\), \(\widehat b(k-j)=0\) for all other carriers k. Cauchy–Schwarz gives \(\sum_i|p_i|^2/k_i\ge1/B\), \(B=\sum_i k_i\), and
\[
p^*Mp\ge1/B+r_j+\sum_{\ell\ne0}r_{j+\ell}|\widehat b(\ell)|^2.
\]
The coefficients b can be complex and signed. For \(0<t<1\), the Hardy model-space proof of stage 41 applies separately to both frequency signs, because each generating function has value one at zero even for complex b:
\[
\sum_{\ell\ge1}t^\ell|\widehat b(\pm\ell)|^2\ge t^N/(1-t^N).
\]
Using N rather than the actual node count only weakens the bound.

For arbitrary \(\epsilon\in(0,1)\) there exists \(T>0\), independent of layouts and N, such that, at every \(\ell\ne0\) not constrained to vanish,
\[
r_{j+\ell}\ge (1-\epsilon)\gamma m_T(|\ell|),\quad
m_T(n)=\frac1{\Gamma(s)}\int_0^T u^{s-1}e^{-nu}\,du.
\]
Indeed \(m_T(n)\le n^{-s}\), which handles the high frequencies by the assumed asymptotic; on the remaining finite set use strict positivity and \(m_T(n)\to0\) as T tends to zero. At constrained holes the Fourier coefficients vanish, so the minorant can be inserted there as well. Tonelli and the Hardy inequality yield the layout-independent lower bound
\[
\sum_{\ell\ne0}r_{j+\ell}|\widehat b(\ell)|^2
\ge\frac{2(1-\epsilon)\gamma}{\Gamma(s)}
\int_0^T\frac{u^{s-1}}{e^{Nu}-1}\,du.
\]
After scaling \(v=Nu\), the integral tends, after multiplication by \(N^s\), to \(\Gamma(s)\zeta(s)\). Choose a carrier achieving \(a_*\). Feasibility then requires \(1/B\le a_*-(2(1-\epsilon)\gamma\zeta(s)+o(1))N^{-s}\). Invert, then send epsilon to zero. This proof is uniform over clustered nodes and vanishing spring weights; no local spacing assumption is made.

Remarks on the hypotheses. (i) The condition \(s>1\) is needed: for \(s\le1\) the integral \(\int_0^\infty v^{s-1}/(e^v-1)\,dv\) diverges at the origin, and \(s=1\) is a logarithmic borderline not covered here. (ii) If the two tails differ, \(r_m\sim\gamma_\pm|m|^{-s}\) as \(m\to\pm\infty\), the Hardy bound is applied to each sign separately and the limit is \(N^s(B_N-B_\infty)\to(\gamma_++\gamma_-)\zeta(s)B_\infty^2\). (iii) The identification of \(B_\infty=1/a_*\) with the continuous-measure infimum rests on translation averaging. The two bounds above already prove \(B_N\to1/a_*\), so \(B_\infty:=\lim B_N\) may be taken as the definition without that step.

**Matching upper bound.** For equal stiffness and equally spaced nodes with N larger than the span of the carrier indices, the carrier columns belong to distinct discrete Fourier classes. The minimized compliance matrix is diagonal with entries
\[
1/B+r_j+\sum_{\ell\ne0} r_{j+\ell N}.
\]
Thus the exact uniform-grid budget is
\[
B_N^{\rm grid}=\max_j\left(a_j-\sum_{\ell\ne0}r_{j+\ell N}\right)^{-1}
\]
when all denominators are positive. Dominated convergence (the finite carrier set is fixed) gives \(N^s\sum_{\ell\ne0}r_{j+\ell N}\to2\gamma\zeta(s)\). The domination uses \(r_m\le C|m|^{-s}\) for all \(m\ne0\), which follows from the asymptotic together with positivity off the finite exceptional set, and \(|j+\ell N|\ge N|\ell|/2\), valid for \(N>2\max_{j\in\mathcal M}|j|\). This matches the lower bound. The theorem does not assert exact finite-N optimality of the grid for a general symbol.

For a single carrier with an even demodulated moment sequence \(r_{j\pm n}=\int_0^1 t^n d\omega(t)\), the same proof without truncation gives the exact finite-N minimum \(B_N=(a_j-2\sum_{\ell\ge1}r_{j+\ell N})^{-1}\) if its denominator is positive. If nonpositive, no finite positive budget on N nodes works. The equally spaced equal-weight design attains the minimum.

**Mechanical normalization.** For a fixed interior point-normal row of identical independent plates with relative bending rigidity \(D_r\), the principal Fourier coefficient of the relative trace is \(r_m\sim [4L D_r |2\pi m/L|^3]^{-1}\). Consequently \(\gamma=L^2/(32\pi^3D_r)\), \(s=3\), and, with \(\Lambda=B_\infty/L\),
\[
B_N-B_\infty\sim\frac{L^4\Lambda^2 H_I}{D_r N^3},
\qquad H_I=\zeta(3)/(16\pi^3).
\]
For a justified edge principal symbol substitute its corresponding coefficient, but a boundary observation is not an admissible installed screw in the two-plate benchmark. The actual two-plate fundamental has a dark mode on any single scalar row. Its sharp two-row law, including affine treatment and the complement checks, is proved in [Multirow design](MULTIROW.md). A finite rectangular footprint with a sinc-squared multiplier and shifted singularities does not satisfy this positive power asymptotic; the local N^-4 spline theory from the other chat is a distinct conditional result. In particular do not infer N^-4 by merely setting s=4 here.

## 9. Exact target multiplicity and spectral orthogonality (from the overlapping chat)

For an invertible self-adjoint target form H with finite negative index r, bounded C of finite row dimension m, and SPD K on the active observation range, define N=-C H^{-1} C^*, J=K^{-1}-N. Two Schur congruences of the block matrix with blocks H, C^*, C, -K^{-1} give (in infinite dimension the inertia additivity is applied with H invertible, of finite negative index, and C of finite rank, so the argument reduces to a finite-dimensional one)
\[
n_-(H+C^*KC)=r-n_-(J)-n_0(J),\qquad
\dim\ker(H+C^*KC)=n_0(J).
\]
Thus a stable target with exact nullity p requires and suffices that \(n_0(J)=p,\ n_-(J)=r-p\). Here a critical-load interpretation also requires a positive geometric form on the target nullspace and the usual coercive elastic pencil; a gauge nullity is not a buckling mode.

For maximal multiplicity p=r, J must be PSD of rank m-r. Hence all such positive stiffnesses satisfy \(K^{-1}=N+Y^*Y\succ0\), \(\operatorname{rank}Y=m-r\). When m=r this is the unique \(K=N^{-1}\) provided \(N\succ0\). If springs are scalar independent, this requires \(N_{ij}=0\) for i≠j and \(N_{ii}>0\), giving \(k_i=1/N_{ii}\). For m=3,r=2 and nonzero off-diagonal entries, rank-one completion requires \(N_{12}N_{13}N_{23}<0\) and positive denominators; \(1/k_i=N_{ii}-N_{ij}N_{ik}/N_{jk}\) for distinct indices. If N can be made entrywise nonnegative off diagonal by sign changes and its interaction graph is connected, a PSD J has at most simple zero by Perron–Frobenius; maximal degeneracy r≥2 is then impossible with independent scalar springs.

For two vector observation sites each with a two-dimensional direction space, fix unit v at site 1. If \(z=N_{21}v\ne0\), choose \(w=J_2 z/\|z\|\), where \(J_2\) is the 90-degree rotation. This enforces \(w^TN_{21}v=0\). If both diagonal projected compliances are positive and r=2, the two independent directional stiffnesses are their reciprocals. This is a sufficient exact construction, not a claim of optimal orientation, feasibility for isotropic screws, or arbitrary multimode crossing. The separate four-channel example from the chat has different boundary conditions; its historical numerical results are not imported or rerun here. G6 and G10 below treat bilateral poles. For contact use the cone conditions of G1–G4.

Small algebraic regressions are in verification/test_periodic_design.py.

## 10. Affine observability and sharp multirow continuation

The scalar result of §8 cannot stabilize the two-sheet fundamental with just one opening row. The affine-eliminated station rank determines strict uplift. For the symmetric internal pair, finite-frequency cross compliance and the two independent plate amplitudes enter the continuous budget through a two-by-two Hermitian matrix. The new proof gives both the sharp coefficient and the optimal split of the total station count. A critical-field dual inequality also extends the lower bound to arbitrary transverse positions in the permitted strip near bilateral onset. [Affine projection and matrix theorem](MULTIROW.md) · [Free-placement proof](FREE_PLACEMENT.md)

## 11. General inverse theorem and full spectral count

[General spectral control G1–G10](GENERAL_SPECTRAL_CONTROL.md) supplies the hypotheses missing from the opening summary. It permits a finite elastic kernel and norm-continuous compact families of bounded, price-normalized ports. G1–G4 give strict subceiling feasibility, the exact finite-list dual, count approximation and a necessary supporting mixture on a fixed cone. G5 gives a bilateral reaction test for uniqueness. G6 and G10 count through target poles by eliminating only the gapped complement. For fixed bilateral prestress, let $d$ be the rigid ceiling, $U$ a $G$-orthonormal rigid first cluster, $Y=U^{\perp_G}$ and $Rv=(B-dG)(U,v)$. Then
$$
 \lim_{\delta\downarrow0}\delta K(d-\delta)
 =\min_{\eta\ge0}\{\eta(P):\int|C_pv|^2d\eta\ge|Rv|^2\quad(v\in Y)\}.
$$
G7–G9 distinguish zero, finite positive and infinite values, give the measure representation and derive the bounded correction for a finite catalogue. Only the bilateral results permit free elimination of the rigid amplitudes.

## 12. A full-field graph realization

[Graph plate design H1–H9](GRAPH_PLATE_DESIGN.md) derives the graph from a family of complete periodic sheet fields with internal observations, a prescribed stepped membrane stress and zero Poisson ratio. For a fixed target and sign-normalized unit jumps, the active vertex forces determine a positive area distribution. The leading discrete cost uses the signed incidence matrix and the inverse bending rigidities. A coupled periodic cell series covers positive trees and connected saturated graphs with a positive flow. Special values include complete bipartite transfers, a directed three-sheet path and an arithmetic restriction on star designs. The graph is an installation dictionary, not a truncation of the admissible displacements.

## 13. Extensions and limits of the reduction

The fixed-stress dual uses one set of inequalities for every design. Under load redistribution [G11–G13](GENERAL_SPECTRAL_CONTROL.md) first fix the equilibrium state, add its equilibrium inequalities to the separation and then take the outer infimum. The incremental rigid-cluster loss for positive fixed proportions becomes
$$
 \lambda_{\max}\{RP_C^{-1}R^*+d\,G(x_1)(U,U)\}/K+O(K^{-2}).
$$
The second term inside the braces can have either sign. For folded walls G15 eliminates precisely the unrestricted coercive subspace. G16 permits a constrained reaction price if the rigid cluster lies in the lineality of a convex cone. The shape of a changing contact set requires separate state information.

[H10–H11](GRAPH_PLATE_DESIGN.md) remove the connected-positive-flow hypothesis for the **resulting count law** in the H1 family by passing to the union of feasible edge supports. Different transmitting components receive counts proportional to the cube roots of their individual coefficients. [H12–H17](UNIFORM_GRAPH_PLATES.md) replace the special prestress and zero Poisson ratio by two independent constructions. For varying vertex force on a strictly active graph the coefficient is $(\int Q(F^A)^{1/3} dz)^3$. A finite number of compulsory rows can be recovered at sublinear count in that construction.

For the staggered unilateral benchmark see [A21–A23](AREA_FORMATION.md) for exact endpoint occupation near the ceiling and [C16–C17](AREA_CERTIFICATES.md) for quantitative diffuse stability and global load enclosures. The limits in A21 concern a moving stress, whereas H16 first fixes the material parameter and target.

## 14. Changing active sets and changing reaction rank

[Uniform graph plates §§8–9](UNIFORM_GRAPH_PLATES.md) use detachment of the area support to solve the two-sheet inverse problem on an open set of scaled inputs. H21 gives the five support regimes with finite-contrast switches determined by analytic transfer, and H20/H22 give their sharp leading count laws. This is a bilateral common-width model. For the separate staggered unilateral geometry, [C18–C19](AREA_CERTIFICATES.md) bound the area density changes under joint clearance and stress variation.

[General control §§11–12](GENERAL_SPECTRAL_CONTROL.md) remove the proportion floor for bounded finite-catalogue optimization with free linear equilibrium, and retain the full complementary spectrum in the analytic reduction. A convergent fractional-power expansion follows from one-variable subanalytic preparation. The continuum contact calculation uses a specified incremental potential. The pressure-induced line term is a slope trace integrated over the line. It cannot justify installing a point rotational spring.

## 15. One-sided reactions, pressure resolution and inverse observations

[General control §§13–14](GENERAL_SPECTRAL_CONTROL.md) prove a sharp finite-catalogue theorem with any finite set of homogeneous linear contact inequalities. The coefficient uses the squared negative part of the reaction pairing with admissible variations. A finite conic splitting and a distance estimate for the zero set of a nonnegative quadratic form on a polyhedral cone yield a bounded price remainder. G29 gives its limit. G30–G31 express the exact dual of a squared-observation cap on arbitrary cones. G32–G34 compute how the exponent and coefficient change under contact sampling in a reduced example.

For the staggered plates [A28–A31](ALL_LOAD_PLACEMENT.md) give strong price curvature and a single-field cap law under the stated screen. [A24–A27](AREA_FORMATION.md) and [C20](AREA_CERTIFICATES.md) give an absolute interior mass bound and a joint modulus. [U15–U17](ALL_TARGET_DISCRETENESS.md) separate sampling of the contact constraint from sampling of the stiffness.

## Joint refinement on separated edge intervals

[P18–P20](CONTACT_PATCH.md) upgrade the weak onset limit to a weighted fixed-load density with a convergent self-interaction series. [U18–U23](SHARP_CONTACT_SAMPLING.md) use its tip coefficients to match the arbitrary-site lower bound to a positive grid rule. The two counts enter additively to leading order on the stated stable branch. The limit fixes stress first.

## Counts at a moving onset target

[U24–U28](SHARP_CONTACT_SAMPLING.md) prove a uniform comparison on the symmetric stable edge branch. The explicit width equivalent of [Five steps](FIVE_STEPS.md) can be inserted into the count condition. The result uses the $O(1/d)$ inverse on low harmonics and the uniform high-frequency inverse on the remaining plate modes. U26a gives the closed external gap profile from the angular pressure estimate.

## Finite-ratio and all-target results

[U29–U39](FINITE_PITCH_CONTACT.md) express the transition coefficient through the centered positive rules for a logarithmic kernel. The common phase and the permitted longitudinal spring modulation both enter the proof. [U40–U42](ALL_TARGET_DISCRETENESS.md) instead fix the load and characterize the requisite sampled set by the reaction projection. [G35–G38](GENERAL_SPECTRAL_CONTROL.md) give a multi-component criterion in the full negative space, including zero modes, and an obstruction to a common power law. [A32–A34](AREA_FORMATION.md) give an independent second-derivative formulation of the band criterion.

## 17. Which rates depend on the contact mechanism?

[U52](FINITE_PITCH_CONTACT.md) joins the sparse, finite and dense regimes in one onset equivalent. With $J_+=\max(0,\log(L/(mW)))$, the dimensionless finite-ratio coefficient needs the subtraction
$$
 \frac{J_+^2}{2[(1+2\gamma)\log m+2\gamma J_+]},
 \qquad \gamma=\frac{\Sigma_0^2}{\Sigma_\epsilon^2-\mathfrak b}.
$$
It comes from allowing opposite first moments of the edge reaction rules. At fixed target [U49–U50](ALL_TARGET_DISCRETENESS.md) use pressure error in the complementary energy norm and the slack at the chosen checks. [G45](GENERAL_SPECTRAL_CONTROL.md) shows exactly why topology and negative dimension alone cannot replace the reaction data. For the original plates a separate [chord certificate](FINITE_LOAD_PLACEMENT.md) excludes any area contribution over extended finite-stress ranges.

The fixed-cone energy tests are separate from the history-dependent residual of [G39–G44](GENERAL_SPECTRAL_CONTROL.md). In a sliding patch perturbations of the radius $fp$ contribute to the tangent. Under one scalar coupled compliance the whole loading history enters through two moving interval endpoints. Their running extrema give a closed expression even with repeated reversals.

## 18. Recovering the installation density by a local change of design domain

The fifth-order price of a narrow installation exclusion is proportional to the square of the local transverse density, with the explicit cell constant in [A35](AREA_FORMATION.md). The associated area coefficient can therefore be written using only optimal costs. Contact remains continuous throughout the exclusion. This differs from removing contact checks, where the reaction data in U49 govern the leading loss. [C21](AREA_CERTIFICATES.md) narrows the load interval in which the area test is needed in the two reference geometries. The [hard contact history](GENERAL_SPECTRAL_CONTROL.md) uses a separate equilibrium law and does not inherit the conservative cost formula without another derivation.

## Fixed-count and continuous limits

[F37–F41](FINITE_LOAD_PLACEMENT.md) concern fixed count followed by onset, with full freedom in the relative affine field. [C26](AREA_CERTIFICATES.md) uses a rigid-strip upper trial and the earlier continuous lower coverage. [D25–D26](SHARP_AREA_DISCRETENESS.md) concern fixed-target recovery as the count grows, while [U65](FINITE_PITCH_CONTACT.md) uses a joint pitch and contact-width limit. These statements have different orders of limits.
