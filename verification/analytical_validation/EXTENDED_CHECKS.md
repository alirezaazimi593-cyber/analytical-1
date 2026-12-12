# Additional analytical checks of the inverse buckling law

The baseline is commit 67834cf. Units are mm, N and MPa. This supplement tests fixed-target stiffness budgets for the scalar Kirchhoff–Love model. All directed results below use the same prescribed stress convention, positive edge clearance and surface nonpenetration as the manuscript. Numerical experiments at larger increments are reported separately below.

## Change of registry with unilateral contact

Write the lower row as \(x_j=jL/n\) and the upper as \(x_j=(j+\delta)L/n\), where \(N=2n\) and \(\delta\) is a fraction of the grid pitch. The sheet interchange, transverse reflection, change of displacement sign and longitudinal translation by \(L/2\) used in the continuous proof map the first grid onto the second precisely when \(\delta=n/2\bmod 1\). The reverse map then also holds. Thus aligned rows with even \(n\) and half-pitch rows with odd \(n\) have the same symmetry reduction. For the odd counts below \(n\ge7\), the two real critical phases occur in the two distinct residues \(+1,-1\). The odd-sector bilateral positivity check remains necessary. This argument concerns the symmetry of the *mechanical problem*. The phase of the critical mode relative to the springs is still free.

After changing variables by the half-period on the upper row its force has Fourier factor \((-1)^m\), multiplying the upper transverse trace. For \(m=r+\ell n\) the row-pair observation vector is consequently \(c_m=(0,1,(-1)^{r+\ell n},0)\), with integer representatives \(-\lfloor n/2\rfloor\le r<n-\lfloor n/2\rfloor\). Keeping the factor at the original frequency is essential when \(n\) is odd. This gives exactly the residue work, odd-block check and affine zero-residue minimization in sections 4–5 of [the continuum certificate](CERTIFIED.md). Smooth boundary evaluation, complements, contact repair and force normalization are unchanged by the coordinate translation. The half-pitch odd-count run uses those arguments on the original surface cone.

For the all-phase stable endpoint, the sign test after clearing its positive denominator has the form \(P(\theta)=\sum_j a_j\cos(j\theta)\), up to an outward error \(e\). An additional bound covers an interior extremum when the first coefficient does not control the phase. Retain degrees \(0,\ldots,J\), put \(B_2=\sum_{j=1}^J j^2|a_j|\), and use a mesh of spacing \(h=\pi/256\) on \([0,\pi]\). Linear interpolation and evenness give
\[
 \inf_\theta P(\theta)\ \ge\
 \min_i P_J(ih)-B_2h^2/8-\sum_{j>J}|a_j|-e .
\]
Cosines and all sums are evaluated with outward intervals. A failed positivity test is inconclusive. The upper-endpoint search retains a stiffness only after proving its sign over the entire circle. The lower endpoint has a separately reconstructed and repaired trial. For \(n=15\), the initial coarse upper bound on the normalized ratio exceeded 190. The interpolation bound and one-sided upper search reduce it to 1.742523062.

The six intervals, including both endpoints of every actual grid budget, are in [odd_staggered_results.txt](odd_staggered_results.txt). In particular \(R_{62}\in[1.049889321,1.049907676]\) and \(R_{126}\in[1.364982263,1.364984342]\). The normalized coefficient can increase over an intermediate range of total counts even as the absolute excess falls.

## Bilateral check at arbitrary offset

Let \(u=\phi(y_1)\), \(v=\phi(y_2)\) in one sheet's local coordinate, with the other sheet reflected. Up to row or column permutations and consistent signs the critical observation matrix is \(C=\left(\begin{smallmatrix}u&-v\\v&-u\end{smallmatrix}\right)\). In the positive fundamental residue demodulate the second row by its fundamental phase. If \(R_m\) denotes the two-row relative compliance in density units, remove the critical pole at \(m=1\) and form
\[
 Z=\sum_{\ell\in\mathbb Z} U_\ell R_{1+\ell n} U_\ell^*,
 \qquad U_\ell=\mathrm{diag}(1,e^{2\pi i\ell\delta}).
\]
Using the conjugate phase convention gives the same eigenvalues. A single sheet has diagonal entries \(H_{11},H_{22}\) and mixed entry \(H_{12}\). The relative matrix has equal diagonals \(H_{11}+H_{22}\) and off-diagonal \(2H_{12}\). The negative fundamental residue gives the conjugate test. All other nonzero residues have nonnegative free energy. The zero residue retains the affine opening and tilt and has no negative carrier. Here \(n\ge4\) and \(C\) has full rank.

Stability in the remaining two-dimensional carrier requires \(C^*(\Lambda^{-1}I+Z)^{-1}C\succeq dI\). Congruence and inversion of positive matrices give \(\Lambda^{-1}I\preceq CC^*/d-Z\). If its least eigenvalue is positive, the exact stiffness of the specified equal-spring grid is
\[
 K_b^{\mathrm{grid}}=\frac{2L}{(u^2+v^2)/d-Z_{11}
                         -|2uv/d-Z_{12}|}.
\]
A nonpositive denominator precludes a finite equal density. The leading high-frequency diagonal commutes with every \(U_\ell\). The two scalar Loewner bounds for the omitted tail therefore survive arbitrary offset. The code contracts the four-point Green matrix, encloses each arithmetic progression of the tail, and evaluates the small eigenvalue using the conjugate product. The fifteen results for aligned, quarter-pitch and half-pitch grids are in [register_bilateral_results.txt](register_bilateral_results.txt). Where the layout admits half-period exchange, the general formula is cross-checked against the independently assembled scalar residue formula. The general-offset argument here uses bilateral kinematics.

## Width, tail clearance and exponent check

For the second geometry keep \(b=150,L=1000,t=1.5,E=200000,\nu=0.3\), set \(o=40,\epsilon=10\), and use the same \(d=10^{-6}\). In one sheet the four force stations are \((b-o,b-o+\epsilon,b-\epsilon,b)\). The tail estimate uses the minimum separation/edge clearance \(\min(\epsilon,o-2\epsilon,b-o)\). The slope bounds use \(2\phi'((b-o)/2)\) at the overlap center and \(\phi'(b/2-o+\epsilon)+\phi'(b/2-\epsilon)\) at a row. The implemented sufficient transverse argument assumes \(o<b/2\). Both onset inequalities, odd positivity, all-phase energy signs, transverse exposure and full-gap repair are reevaluated. The rigorous exposure margin exceeds 0.000641907842370 and the normalized row-gap lower bound exceeds 0.102964412402479 for \(0<d'\le10^{-6}\). The two uniform rows thus realize the global continuous budget for this second case. Results and the enclosure for \(J\) are in [alternate_geometry.txt](alternate_geometry.txt).

To audit the rate without using the theoretical coefficient, take separately enclosed budgets \(K_N=[l_N,h_N]\), \(K_c=[l_c,h_c]\). Form \(D_N=[l_N-h_c,h_N-l_c]\), first verify \(\inf D_N>0\), then enclose \(\log_2(D_N/D_{2N})\) by monotonicity. The checker reads printed decimal endpoints as exact rationals and checks consistency with the separately printed ratio. Its [effective orders](effective_orders.txt) run from 3.4292370–3.4292371 for \(8\to16\), through 3.9362781–3.9362785 for \(64\to128\), to 3.0037873–3.0042008 for \(512\to1024\). These are finite-count measurements at one fixed target.

## Independent plate-field checks

The executable field models are in the parent verification directory. Both remove only common affine gauges. The longitudinal spaces are a real Fourier pair for each positive index or periodic cubic splines. Both use full-width conforming cubic Hermite elements transversely. Four-point Gaussian integration is exact for the element polynomials. A curvature-coordinate generalized eigensolve resolves the fundamental without inserting the exact shape. The two longitudinal representations share the complementary solver. A separate real-space tensor-element assembly discovers contacts without Green functions or prescribed contact positions.

In the condensed solver prescribe the two real components \(a=(\cos\theta,\sin\theta)\) of the common fundamental. On its complement the free pencil has two negative directions (the other sheet-amplitude pair). Update by the springs and minimize over the relative affine field. With \(Z_s\) the two affine interpolation columns on the weighted spring sites, the bordered matrix is \(M=\left(\begin{smallmatrix}I/\Lambda+R_{ss}&Z_s\\Z_s^T&0\end{smallmatrix}\right)\). Here \(R\) already has the prescribed common sine and cosine removed. Restricting to \(\ker Z_s^T\) and completing squares gives positive complementary energy when \(M\) has four negative eigenvalues and is nonsingular: two are due to the affine border and two to stabilization of the free negative modes. Continuous rows are diagonal in harmonic space. The fundamental block then supplies one negative eigenvalue per real phase. Higher free harmonics satisfy the plate energy lower bound.

Let \(E_b\) be the minimized bilateral energy matrix at prescribed \(a\), \(ga\) its free gap at two test points, and \(H\) the complementary compliance there. Relax the surface inequalities to those two points. If \(p=-H^{-1}ga\ge0\), the minimum becomes \(a^T(E_b+g^TH^{-1}g)a\). The code checks inertia and the signs of both linear multipliers at both ends of each angular sector, and minimizes the resulting two-dimensional quadratic exactly over that sector, including internal stationary angles. Its upper stiffness ensures stability in the specified Galerkin space. For a separate necessary stiffness reconstruct the field and add a constant opening. On each transverse element the four cubic Bernstein controls enclose the gap in \(y\). Their longitudinal minima are bounded by a derivative Taylor estimate for Fourier traces or cubic Bernstein subdivision for spline traces. The uniform repair and the actual row work give a feasible-field lower stiffness. Operations in these field runs use binary64, without directed rounding. A finite-space upper budget does not bound the continuum budget from above.

For an irregular set of fixed sites each repaired field supplies a linear cut \(\sum_i k_i g_i^2\ge \sigma_\star G-B\). The fixed-site optimization uses a nonnegative dual of this cut system for the lower objective and a phase-tested design for the upper objective, in the finite model. Stiffness weights can all vary. The saved weights and unresolved primal–dual gaps are in [weights.json](../overlap_results/weights.json). The direct real-space assembly independently enforces two gauges and two wave projections, starts with an empty contact set, adds the most penetrating point found by surface search and releases negative reactions. It evaluates the final target energy by quadrature. Its ten runs at prescribed phases are branch diagnostics with mesh refinement; their point search alone is not a proof over all phases or the exact surface.

## Reproduction

Run the interval scripts from this directory using Python with assertions enabled and mpmath 1.3.0, as in CERTIFIED.md.

~~~sh
python -B certified_contact.py --M 1200 --counts 14 30 62 126 254 510
python -B certified_contact.py --M 1200 --overlap 40 --clearance 10 --counts 64 256 512
python -B register_bilateral.py
python -B audit_enclosures.py
~~~

For the independent field runs, use the repository root, Python 3.14, NumPy 2.5.4 and SciPy 1.18.1. Set OPENBLAS_NUM_THREADS to 1. Each line of [overlap_cases.txt](../overlap_cases.txt) supplies the arguments to `python -B -m verification.overlap_run`. Execute `python -B -m verification.overlap_weights` and `python -B -m verification.overlap_direct_fe` for the optimization and direct checks. Each writes its named JSON under [overlap_results](../overlap_results). Run `python -B -m verification.overlap_figure` to recreate the manuscript figure from the printed directed intervals. The raw JSON contains the target stress, degree/mesh, both budget endpoints, phase coverage, field repair, numerical contact diagnostics and the normalized excess where applicable. Raw multiplier units in the direct assembly are force per longitudinal period length for its chosen unit projection. Experiments and physical fastener calibration require measured inputs.

## Subsequent finite-load continuation

The [finite-load supplement](../../docs/FINITE_LOAD_PLACEMENT.md) extends the rigorous global continuous exposure interval from 10^-6 MPa to 0.00027 MPa for the reference and 0.00054 MPa for the second geometry. The distinct contact-free row intervals are 0.000085 and 0.00024 MPa. These follow from new full-energy inequalities and four executed interval checks, not from extrapolation of the real-space FE results. No assertion of actual optimality loss at their endpoints. The supplement gives an exact exposure-mixture criterion and an upper bound on absolute attainable stress; the actual first transition and ceiling remain unresolved.
