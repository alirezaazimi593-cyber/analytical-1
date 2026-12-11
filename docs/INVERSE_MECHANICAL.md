# Inverse spectral-mechanical design: a fixed six-strip continuum construction

## 1. Scope and mechanical architecture

This is a constructive realization of the fractional law of MECHANICAL_REALIZATION §7 by a full-domain Kirchhoff–Love/membrane continuum with fixed parameters. It is a NEW hybrid mechanical model, NOT a conventional unsupported built-up section connected solely by pairwise screws. It uses an ideal rigid reaction frame, permanent distributed elastic lever couplings, and compound two-output connector stations. These ideal elements are explicitly part of the energy; no arbitrary carrier matrices, mode-dependent connectors, or N-dependent parameters are inserted. A realization by ordinary pairwise screws in a self-equilibrated steel section remains open.

Take six identical isotropic flat strips, three in each of two families f (fast normal channel) and s (slow axial tangential channel). Each occupies a copy of the periodic rectangle T_L × [-b/2,b/2] in its local midsurface, with both longitudinal edges free. They may be placed at distinct fixed levels of a reaction frame; the permanent lever systems act between corresponding local material coordinates, independently in the two families. Use E=200000 MPa, nu=.3, t=1.5 mm, b=150 mm, L=1000 mm, disk radius a=2 mm, eccentricity e=.75 mm in the slow family. Each strip has all H1 membrane fields (U,V) and H2 bending fields W, and the separate elastic/geometric forms of SPECTRAL_CERTIFICATES with rotary initial-stress work omitted. Let the load parameter lambda multiply fixed prescribed uniform stresses sigma_f and sigma_s in the two families, determined once below. They need not be equal. The target is lambda=1. This is a prescribed pre-buckling stress model, not a solution of load redistribution through the frame.

For each family define the vector of three normal fields W_f or W_s at corresponding coordinates. Let
$$
 u=(1,1,1)^T/\sqrt3,\quad v=(1,-1,0)^T/\sqrt2,\quad
 w=(1,1,-2)^T/\sqrt6,
$$
$$
 \omega=(1/2,1/6,1/3),\qquad r_i=\sqrt{\omega_i}.
$$
Add the permanent elastic energy
$$
 \mathcal B_c=\int_{\Omega}
 [\rho_f |w^T W_f|^2+\rho_s W_s^*(I-rr^T)W_s]\,dx\,dy,
 \qquad \rho_f=\rho_s=1\ {\rm N/mm^3}.                 \tag{1}
$$
As in the repository, all displayed quadratic forms are twice conventional strain energies. This is nonnegative pointwise. It is an ideal distributed spring/lever bed, with no derivatives or selective axial harmonics. The fast spring measures the mean of strips 1 and 2 relative to strip 3 (with normalization). The slow bed is realizable as three positive weighted differential lever springs reacting against the frame:
$$
 W_s^*(I-rr^T)W_s=\sum_{i<j}|r_j W_{s,i}-r_i W_{s,j}|^2.
$$
This identity follows from ||r||=1; the weighted differential levers are not ordinary unit-ratio pairwise springs.

At row i (i=1,2,3) a compound station at longitudinal coordinate x and local transverse coordinate 0 measures two independent relative displacements against the rigid reaction frame:
$$
 c_{f,i}=\mathcal D_a W_{f,i},\qquad
 c_{s,i}=\mathcal D_a(U_{s,i}-e W_{s,i,x}).
$$
A purchased scalar stiffness k adds k(|c_f|²+|c_s|²), i.e. two equal positive spring outputs, one normal and one axial face translation. It is one purchased compound station for count/budget purposes; if each output is counted as a separate physical connector the count and cost convention must be changed. The rows are on distinct strip pairs with disjoint port supports in the structural domain; all disks are fully internal. The coupling bed and frame are permanent fixed parts, not counted in the optimized station budget. The allowable stations have arbitrary x on the three prescribed rows, arbitrary positive k, no minimum pitch, at most N common-output stations. The transverse coordinate is fixed at the center of each strip. The count limit is mathematical for fixed-radius distributed observations; physical exclusion of overlapping devices caps the count.

There is no cross-family elastic coupling and no cross-product between the two station outputs; the common purchased k and common station position couple their designs. These mechanical features are essential to the construction. All membrane/bending variations are retained; neutral affine and rigid modes at harmonic zero are not fixed. Invisible neutral motions carry no negative geometric energy. Separate them for the force dual, impose balance on their visible traces and retain their admissible zero energy in stability. No assertion of strict positivity on invisible relative affine fields is made.

## 2. Exact inverse tuning of the stresses, not fitting of eigenvalues

For one strip at harmonic q=2pi/L let Q_sigma be its target form, with the full periodic L normalization. Let c_f=D_a W at the strip center and c_s=D_a(U-e W_x) in the real axial phase frame (U=i u_axial_real, divide c_s by i). The first free bending mode phi, free stress sigma0, and disk multiplier M are the closed expressions of MECHANICAL_REALIZATION §2.1, G-normalized with L included. Write tau_f=bar phi(0)>0, tau_s=-e q tau_f≠0. In the following notation R^full_i(sigma,rho) denotes the scalar full port compliance of Q_sigma+rho L int |W|², with i=f or s, and rho=0 or 1. All coefficients are fixed constants after tuning.

Choose common row budget b0=1 N/mm, and define the two prescribed stresses sigma_i as the first load of the corresponding single strip with uniform row spring b0:
$$
 \boxed{1+b_0 R_i^{\rm full}(\sigma_i,0)=0,\qquad
 \sigma_0<\sigma_i\le\sigma_0+b_0|\tau_i|^2.}          \tag{2}
$$
This is an exact scalar inverse spectral prescription. The root in the indicated interval is unique: at sigma0 the free negative onset is a simple transverse mode, observed by the nonzero tau_i. The continuous row spring gives strict uplift by the spectral gap and the observation rank. Testing the free mode gives the upper bound in (2), and using the constant bending trial gives the independent upper bound
$$
 \sigma_i\le Dq^2/t+b_0 \max(1,e^2q^2)/(Ltq^2 b)<2\ {\rm MPa}.
$$
Here the disk multiplier for the constant transverse shape has absolute value <=1, and the G-normalization uses the full period. The bending second transverse and higher harmonic screens in SPECTRAL_CERTIFICATES exceed 5.9 MPa; the membrane screen exceeds 4000 MPa for the chosen geometry. Thus at most one negative transverse mode per copy at m=±1, and no other nonzero negative harmonic. The positive spring gives a simple first mode (second level cannot decrease). Off free poles the scalar rank-one response condition is exactly (2); its left-hand side is strictly increasing in sigma since the derivative of Q_sigma^-1 is Q_sigma^-1 G Q_sigma^-1, strictly positive on the port response (q≠0, G positive on field values). These arguments also exclude accidental extraneous roots in the interval. The free membrane spectrum is included, not discarded.

The complementary compliance in the uncoupled sector and the full stable compliance in the permanently restrained sector are
$$
 R_i^0=R_i^{\rm full}(\sigma_i,0)+|\tau_i|^2/(\sigma_i-\sigma_0),
 \qquad R_i^c=R_i^{\rm full}(\sigma_i,\rho_i).
$$
Both are strictly positive. The first is the positive complementary inverse (negative free amplitude removed); its observation cannot vanish on the entire stable space since a compactly supported disk load is not proportional to the smooth G-weighted first mode. For the slow port the membrane component also gives strictly positive work. For the second, permanent bed stability follows from the completed bending square: at m=1 the added rho_i > t q² (sigma_i - Et² q²/12) (indeed even > t q² sigma_i), and higher harmonics are already strictly stable. Membrane energy is positive. Put d_i^{\rm load}=sigma_i-sigma0 and g_i=tau_i/(1+b0 R_i^0); then (2) says exactly
$$
 d_i^{\rm load}=b_0|\tau_i|^2/(1+b_0R_i^0).
$$

### 2.1 Closed transfer evaluation

Use the eight-state Hamiltonian A8 in MECHANICAL_REALIZATION §6, adding rho to its bending displacement-to-force entry (row P, column W); no other entry changes. With E(y)=exp(y A8), F=E(b)_{f,x}, the observation row P is (1,0,0,0) or (-eq,0,1,0) in the real axial phase frame. Define O=P Pi_x, J=Pi_f^T P^T, the matrix disk multiplier M=M(A8), and the same-disk triangular integral Z of that section. At center z=b/2:
$$
 R^{\rm full}(\sigma,\rho)=L^{-1}
 [O E(z)M\Pi_x^T F^{-1}\Pi_f E(b-z)M J-O\mathsf Z J]. \tag{3}
$$
Here the local coordinate for the transfer is [0,b]. The force jump has the negative sign, as in the previous derivation. This is a convergent integral/matrix exponential formula, with no modal truncation. It is valid off poles and at the stable restrained loads, with the usual confluent limits. Equation (2) together with (3) defines exact fixed stresses. Numerical evaluations below are not substituted for these defining equations in the proof.

## 3. Full stability and the unique continuous optimum

Orthogonal decomposition in the three-component space is exact for the permanent beds, since all strips in each family have identical elastic/geometric forms. In fast family the unrestrained space is span(u,v), with restrained direction w; in slow family the unrestrained space is span(r), with restrained plane r-perp. At the target the negative amplitude matrices are d_f^load I_2 and d_s^load. Stack the row observations in separate family order. The carrier maps and complementary matrices are exactly
$$
 T_f=\tau_f [u\ v],\quad R_f=R_f^0(I-ww^T)+R_f^c ww^T,\qquad
 T_s=\tau_s r,\quad R_s=R_s^0 rr^T+R_s^c(I-rr^T).       \tag{4}
$$
No matrix entries are assigned independently of the continuum. At equal row budgets b0 the constraints F_f and F_s of MECHANICAL_REALIZATION vanish on their entire two- and one-dimensional negative amplitude spaces, by (2). The positive complement remains coercive after treating affine fields, and all other nonzero harmonics are stable. These are two separate constraint blocks at the SAME harmonic (and conjugate), not two different wave numbers; the earlier derivative theorem applies unchanged because the two family forms and their compliance/alias blocks are exactly independent for every budget and every station layout. Equivalently use a single block-diagonal three-dimensional carrier constraint. The full-domain target is nonnegative.

The continuous global optimum over arbitrary longitudinal positive measures on these prescribed rows is 3b0. To prove it, test the critical fast field with component direction u: its row trace g_f u has equal magnitude on all three rows, and its work at b0 is zero. Testing any feasible measure gives \(\sum_i b_i\ge3b_0\). Uniform row measures b0 attain it. Translation averaging is exact for this energy. If a continuous optimum with the same total budget is averaged, the critical field must still have zero work and hence full stationarity. Subtracting stationarity at b0 gives
$$
 \sum_i(b_i-b_0) \overline{g_f u_i}\,c_{f,i}=0
$$
as a linear functional on the full fast harmonic space. Each port is independently testable by a localized smooth field on its own strip, and each g_f u_i is nonzero. Therefore b_i=b0 for every i. This proves uniqueness of the averaged continuous budgets, including exclusion of zero budgets. Uniformly increasing all budgets gives strict positivity of the active matrices by their positive derivatives (T_f and T_s have full column rank). The continuous Slater condition holds. This proof uses the whole field, including the coupling bed, not merely a 3x3 reduced trial.

The force positivity conditions of HIGHER_ORDER_DESIGN follow by independence of the port loads at each harmonic: for fast ports use localized bending tests on each independent strip, for slow ports localized axial membrane tests. The partial Fourier disk weight is nonzero near its transverse endpoints for every finite q, including the q=0 continuous limit. A force in ker T^* with zero complementary compliance annihilates both negative and positive fields and is zero. At zero impose the exact visible affine balance, giving the same argument. Permanent restraints do not change the admissible fields; they change only their energy. The full stable complement is coercive in the elastic-plus-bed norm after separating actual null fields; finite nonzero harmonic gaps and uniform high-frequency bounds give this, with the bed controlling its restrained affine directions at zero.

## 4. High-frequency symbols and necessary prestress correction

The fixed disk principal powers are t=6 for the normal fast port and s=4 for the axial face slow port. The permanent mass-like bed is lower order (O(|q|^-4) relative to bending at high q); across rows (distinct strips) the uncoupled and restrained scalar compliances have the same principal constant, so the cross-row principal terms of (4) cancel. At high m no negative amplitude is removed. Finite-strip interior transfer with free edges has the same principal symbol as the full plane. The correction to the earlier unloaded membrane principal constant matters here: translational membrane geometric work -sigma*t*q² is of the SAME order as the membrane elastic symbol. It cannot be omitted from the exact principal coefficient even for small fixed sigma. See PRESTRESSED_DISK_SYMBOL for derivation and the corrected reference results. The paired sum is scalar in each independent group, with no cross-family terms.

Let S_s=sigma_s t (stress resultant), C=Et/(1-nu²), mu=Et/[2(1+nu)], D=Et³/[12(1-nu²)]. The positive axial principal alias coefficient is
$$
 V_s=\frac{L^3}{360\pi^2a^3}\int_{-1}^1
 \left[\frac{z^2(1-z^2)}{\mu-S_s(1-z^2)}
 +\frac{(1-z^2)^2}{C-S_s(1-z^2)}
 +\frac{e^2}{D}(1-z^2)^2\right]dz .                    \tag{5}
$$
The integral has elementary arctangent evaluation described in PRESTRESSED_DISK_SYMBOL. The fast scalar V_f=L^5/(14175 pi² a³ D). Both are in mm/N and strictly positive. The low membrane stress and strip coercivity bounds verify the finite-strip transfer hypotheses for the prestressed symbol.

## 5. Exact solution of the inverse derivative conditions and fractional coefficient

Use h=b-b0 and the actual reduced carrier derivatives. By (4) the fast trace matrix is g_f [u v], the slow trace is g_s r, in the real phase frame. Consequently the coordinates of MECHANICAL_REALIZATION §7 become
$$
 A=|g_f|^2(h_1+h_2+h_3)/3,\quad
 B=|g_f|^2(h_1-h_2)/\sqrt6,\quad
 C_d=|g_f|^2(h_1+h_2)/2.                                \tag{6}
$$
(C_d is a design coordinate, not membrane modulus.) The Jacobian is invertible, total budget change equals gamma A with gamma=3/|g_f|². Since omega_i=u_i²+u_i v_i/sqrt6, the slow active derivative is exactly
$$
 |g_s|^2\sum_i\omega_i h_i=
 \frac{|g_s|^2}{|g_f|^2}(A+B/\sqrt6).
$$
Thus beta=|g_s|²/|g_f|², kappa=beta/sqrt6>0, and the derivative in the C_d direction is exactly zero. These are algebraic identities of the fixed mechanical architecture, not approximate spectral matches. The fast plane has zero slow work because it has no slow-family displacement. All slow row alias work coefficients are strictly positive,
$$
 d_i=b_0^2 |g_s|^2 V_s\omega_i .
$$

There is no positive *negative-amplitude* complement in F_f (dimension two), but the full elastic complement contributes to the Hessian. Along h_C=(1,1,-2)/|g_f|², diag(h_C)u=sqrt2 w/|g_f|². The closed Hessian identity of MECHANICAL_REALIZATION §7.2 therefore gives
$$
 \boxed{k_c=\frac{2R_f^c}{|g_f|^2(1+b_0 R_f^c)}>0.}     \tag{7}
$$
The positivity comes from reaction deformation in the permanently restrained w direction. This is a genuine compliance of a prestressed plate on a positive elastic bed, not a prescribed curvature constant. All assumptions of the derivative fractional theorem hold (with independent blocks at the same harmonic as explained above). Its proof then applies to the finite effective problem; the lower force sampling and upper grid construction of HIGHER_ORDER_DESIGN apply jointly to the two outputs at each station. There is no relaxation to independently purchased output budgets or counts. Simplifying its coefficient using (6)–(7), for S_omega=sum omega_i^(1/5):
$$
 \boxed{\begin{aligned}
 K_*&=3 b_0,\\
 K_N-K_*&\sim \mathcal C\,N^{-16/3},\\
 \mathcal C&=9\left(\frac{18 R_f^c}{1+b_0 R_f^c}\right)^{1/3}
 \left[b_0^2 V_s S_\omega^5\right]^{4/3},\\
 N_i/N&\longrightarrow \omega_i^{1/5}/S_\omega .
 \end{aligned}}                                                     \tag{8}
$$
This is global in arbitrary longitudinal station positions, clustering and positive purchased weights on the three prescribed rows, for fixed data before N grows. K_N is an infimum. Count fractions are necessary for sequences attaining the leading optimum. The units are N/mm for K and C: the curvature compliance factor has units (mm/N)^(1/3) and the second factor has units (N/mm)^(4/3). No exponent is obtained by varying lever arm, stress, bed or footprint with N.

The mechanism can be interpreted directly: slow-family alias loss forces B=O(N^-4) with positive lower coefficient; the fast-plane stability enforces a cost A >= k_c C_d²+B²/C_d+lower order. Balancing gives C_d=O(N^-8/3), A=O(N^-16/3). The coefficient is the minimum of that scalar balance followed by the exact count allocation. This is a fixed continuum example of a noninteger leading exponent.

## 6. Independent numerical evaluation (not intervals)

Using (3) at 48-digit working precision and 12/24-point Gauss rules in each variable of the bounded triangular term (binary64 quadrature nodes), with exact disk multipliers for the homogeneous term, yields:
| quantity | approximate value |
|---|---:|
| sigma0 (MPa) | 1.4938330220712622075 |
| sigma_f - sigma0 (MPa) | .1103853747427224 |
| sigma_s - sigma0 (MPa) | 2.451659613316508e-6 |
| R_f^0 (mm/N) | .0001535208662443487 |
| R_f^c (mm/N) | .0000223582829721277 |
| R_s^0 (mm/N) | 6.795073943543591e-7 |
| R_s^c (mm/N) | 6.765950179269034e-7 |
| g_f (negative-mode trace) | .3322174451855393 |
| g_s (real axial phase) | -.001565777106550228 |
| V_s (mm/N) | .5366285751159376 |
| K_* (N/mm) | 3 |
| C (N/mm) | 91.82298963714274 |

Count fractions are (.36699275,.29460033,.33840692). The two stresses are approximately 1.604218396814 and 1.493835473731 MPa, fixed by the exact scalar equations, not their printed decimals. The slow stress increment is very small because the eccentric axial slip of the fundamental bending mode is small, despite the fast-family increment being about 0.11 MPa. Near-exact degeneracies are sensitive to fabrication/load errors, so rounding these values or treating them as experimental tolerances is not justified. The numerical test independently differentiates the exact rectangular Hessian in a nontrivial component example and checks the lever identity and the arctangent integral against quadrature. These are not FE, interval enclosures, or a physical demonstration of the lever bed.

## 7. A no-go theorem for simple pairwise realizations of this architecture

Consider instead three identical copies with a constant scalar component coupling matrix M in a permanent normal foundation (as in (1)), one equal purchased row per strip at identical local y, and ordinary nonnegative pairwise difference springs plus any nonnegative individual grounding springs. M has off-diagonal entries <=0. If the graph of nonzero pairwise coupling is connected, its smallest eigenvalue is simple: shift by a large scalar to form an irreducible nonnegative matrix aI-M and apply Perron–Frobenius, or use the Rayleigh quotient absolute-value inequality and the strictly positive minimizer. Orthogonal component diagonalization is exact at equal budgets. For any fixed nonzero bending-critical harmonic the first stability threshold is strictly increasing with the component foundation eigenvalue in the range where the mode has nonzero W (adding a positive normal bed penalizes every such mode). In the isolated low bending branch of §2 this strictness also follows from the attained eigenmode and the positivity of its normal norm. Therefore the smallest component sector alone becomes critical and cannot have the required two-dimensional fast component kernel. This statement concerns a doublet generated by component directions at one harmonic, not unrelated accidental transverse or axial-mode degeneracy.

If the graph is disconnected, a two-dimensional lowest kernel from two components of the graph has a basis of disjoint support. Every row's pair of critical trace amplitudes is proportional to one of two fixed vectors (one per graph component). Hence the three row derivative matrices on the fast plane span a space of dimension at most two, so the three-coordinate Jacobian of (6) cannot be invertible. The same conclusion holds if a third disconnected sector is inactive. A three-dimensional lowest kernel is a different case not covered by the derivative theorem. In particular w w^T itself cannot be a graph difference-spring matrix plus diagonal ground springs: w has three nonzero entries and the product of its three off-diagonal entries is strictly positive, whereas for an all-connected three-edge nonpositive off-diagonal matrix that product is nonpositive. The sign product is invariant under diagonal sign changes. Thus the lever coupling in (1) is genuinely needed for THIS construction and cannot be relabeled as ordinary pairwise screws.

A separate obstruction is reflection symmetry: if a three-row design and its optimum are invariant under a row reflection, the fast charged critical vector u and uncharged v have opposite reflection parities, and the slow critical mode is simple, the derivative coordinate B is odd whereas A,C_d and the slow work derivative are even. An identity slow derivative=beta A+kappa B then forces kappa=0 when the coordinate Jacobian is invertible. The stated assumptions are essential; this does not rule out all symmetric structures. It explains why tuning a symmetric three-row lap is not a direct path to (8).

## 8. What the inverse result establishes

The existence problem for a fixed full-domain *hybrid* thin-walled continuum in the stated class is solved constructively. The physical price is a rigid reaction frame, permanent distributed multi-body lever couplings, distinct prescribed prestresses, and compound equal-stiffness two-output stations. Their work is specified exactly and passive elastic; they are not ordinary screws between two freely moving sheets. A fixed conventional self-equilibrated screw-connected section, with no distributed coupling bed or ideal frame, has not been found or certified. That is a more restrictive inverse problem. Removing the frame and realizing the required coupling using genuine wall junctions without losing the derivative equalities, and quantitative robustness to detuning or device exclusion, remain meaningful tasks. This construction is not a design recommendation or a claim of experimentally validated fractional behavior.

## Detuning and removal of ideal reaction elements

FRACTIONAL_DETUNING now proves the exact scalar slow-load detuning crossover, fixed-sign powers and the constrained sextic branch, with numerical stress scale and count-cap qualifications. SELF_EQUILIBRATED_CEILING proves why simple aligned relative normal connections cannot replace the frame at the same target (compatible common bending mode), and supplies actual stacked-face compatibility ceilings with induced rotary geometric work. This does not remove the frame or permanent lever bed in the fractional realization; the ordinary screw-only inverse geometry remains open.
