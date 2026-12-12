# Directed-interval verification of the scalar unilateral-contact manuscript

## Scope and reproducibility

Source: [manuscript at 44bc2fb](https://github.com/alirezaazimi593-cyber/analytical-1/blob/44bc2fb784a0d9391e3072d03393bf09530a83f3/manuscripts/optimal-connector-placement.md). This is the co-located midsurface, scalar opening-only, initially touching, frictionless, longitudinally periodic Kirchhoff–Love model. No eccentricity, vector connector or six-strip model is substituted. The prescribed compression is independent of connector stiffness. Exact inputs in mm, N and MPa: E=200000, nu=3/10, t=3/2, b=150, o=20, L=1000, epsilon=5; q=2*pi/L; D=Et^3/[12(1-nu^2)], Dr=D/2. Allowed connector rows in overlap coordinates are 5 and 15; the equivalent first-sheet coordinates are 135 and 145. All longitudinal phases are allowed in the stability problem. Finite-grid numerical results below concern aligned equal grids with even n=N/2 and equal stiffness. They do not assert finite-N optimality among all irregular layouts.

The new implementation uses Python rational inputs and mpmath.iv at 75 decimal digits. Every arithmetic interval sign assertion must succeed; no binary64 FFT, fitted parameter, extrapolated root, or numerical quadrature is used in this path. Decimal endpoints are rounded outward from the exact dyadic endpoints. The certificate relies on the interval arithmetic implementation, not a formally verified elementary-function library. Preliminary floating-point files are retained as diagnostics, not as certificates. Run without -O (assertions are essential):

~~~sh
cd verification/analytical_validation
python -m pip install -r requirements-certified.txt
python -B certified_contact.py --M 1200 --counts 8 16 32
python -B certified_contact.py --counts 64 128
python -B certified_contact.py --counts 256 512 1024
python -B certified_contact.py --M 1200 --d 3e-7 --counts
python -B certified_contact.py --M 1200 --d 1e-7 --counts
python -B certified_contact.py --M 1200 --d 3e-8 --counts
python -B bilateral_comparison.py
~~~

These seven runs were completed, with the raw logs in this directory. An earlier combined unoptimized run reached the runtime limit; the final implementation bounds the omitted finite mixed coefficients analytically and runs the counts in separate groups. The prior 51-test repository suite was not rerun in this continuation. No FE solver or physical experiment was executed.

## 1. Free mode and normalization

For harmonic m with k=|m|q, the form is
\[
B_m=D\int (|w''-\nu k^2w|^2+2(1-\nu)k^2|w'|^2+(1-\nu^2)k^4|w|^2)\,dy,\quad G_m=tk^2\int|w|^2dy .
\]
At free transverse edges the conditions are w''-nu k²w=0 and w'''-(2-nu)k²w'=0. The even first harmonic shape is cosh(r y)+A cosh(s y), with y measured from the plate center,
\[
r=q\sqrt{1-\eta},\ s=q\sqrt{1+\eta},\
 A=\frac{(\eta+\nu-1)\cosh(rb/2)}{(1+\eta-\nu)\cosh(sb/2)},\
 \sigma=Dq^2\eta^2/t.
\]
The edge shear equation is bisected on rational eta endpoints, checking opposite interval signs at each step. On the codimension-one mean-zero transverse space the Poincare inequality gives the second eigenvalue lower bound
\[
g_1=[D(1-\nu^2)q^2+2D(1-\nu)(\pi/b)^2]/t.
\]
For |m|>=2 the lower bound is g_m=D(1-nu²)(mq)²/t. Both the m=1 second-level bound and m>=2 bound exceed the constant-trial stress Dq²/t. Thus the located even root below that trial stress is the unique first transverse level, and no other harmonic preempts it. The zero harmonic has affine nullspace, handled separately. Cosh products integrate in closed form; normalize t q² int phi²=1, G[u0]=L. No discrete quadrature. Let Delta0=phi(75)-phi(55), Deltae=phi(70)-phi(60), Sigmae=phi(70)+phi(60), Bfr=2 Delta0²+Deltae². Both strict manuscript condition (5) inequalities are checked, not assumed.

Results:
* sigma0 in [1.493833022071262207528240241235,1.493833022071262207528240241236] MPa.
* Delta0 in [0.146330404378617288289986478767,0.146330404378617288289986478768].
* Deltae in [0.073104001271260078420843057374,0.073104001271260078420843057375].
* Bfr in [0.048169369493087710475991673073,0.048169369493087710475991673074].

## 2. Green calculation, pole removal and the infinite tail

Use local transverse coordinates [0,b], observations Y=(130,135,145,150). For the nonzero harmonic set z=ky, W=kb, a=sqrt(1-sqrt(sigma*t/D)/k), c=sqrt(1+sqrt(sigma*t/D)/k). The dimensionless whole-line fundamental solution is
\[
F(s)=\frac{e^{-a|s|}/(2a)-e^{-c|s|}/(2c)}{c^2-a^2}.
\]
Add the four homogeneous exponentials exp(-az), exp(-cz), exp(-a(W-z)), exp(-c(W-z)), determining their coefficients by the four natural boundary equations. Divide by D k³ for the displacement per Fourier line-force density. At a source on an edge use the one-sided interior limit; the third derivative jump is the unit load. Interval Gaussian elimination rejects a pivot containing zero. The independent reciprocal entries must overlap, without symmetrizing. At target sigma0+d the first-harmonic complementary matrix is the full Green matrix plus phi(Y)phi(Y)^T/d; the negative free projection has been removed. The affine zero harmonic is treated exactly: on the balanced difference of the two observation pairs the compliance is Rzero=(o epsilon²-4 epsilon³/3)/D by integrating the squared piecewise-linear moment diagram.

For clarity, the tail estimate used here is not the leading asymptotic alone. At zero stress the dimensionless interior diagonal is 1/4, from (1+|s|)exp(-|s|)/4. The free-edge diagonal is A=2/[(1-nu)(3+nu)] from the half-line kernel A[1+(1-nu)z/2]exp(-z), where z is distance from the edge. For delta=k epsilon>=30, the four observation positions are separated by at least delta, and the three non-edge positions are at least delta from both free ends. Use homogeneous correction columns exp(-z), z exp(-z), exp(-(W-z)), (W-z)exp(-(W-z)). The local moment and shear block at either end, with the outward derivative convention, is
\[
\begin{pmatrix}1-\nu&-2\\1-\nu&1+\nu\end{pmatrix}.
\]
For nu=0.3 its inverse infinity norm is at most 1/(1-nu). Substitution in the boundary operators gives a remote-block row sum at most 10(W+4)exp(-W). Check its product with 1/(1-nu) is <1/2. The inverse of the coupled boundary matrix is then bounded by 2/(1-nu) by a Neumann series. The boundary residual of each interior or half-line edge kernel is bounded by 20(delta+4)exp(-delta), using |z^j exp(-z)| for the displayed linear-exponential kernels and their derivatives up to order three; coefficients of the correction are bounded by 40(delta+4)exp(-delta)/(1-nu). Evaluating the columns (sum of absolute values <= 2 for W>=2) and including the decaying off-diagonal kernel values gives the conservative entry error 1000(delta+4)exp(-delta). The four-by-four spectral norm error is at most four times the entry error; the least dimensionless diagonal is 1/4. Thus the relative Loewner error g=16000(delta+4)exp(-delta) suffices. This establishes the unloaded sandwich against
\[
R_m^0=\operatorname{diag}(1/4,1/4,1/4,A)/(D q^3 |m|^3).
\]
For positive stress use (1-a_m)B_m <= Q_m <= B_m, with a_m=sigma*t/[D(1-nu²)k²]. Inverting on positive forms gives, for every m>M,
\[
(1-g_*)R_m^0\preceq R_m\preceq
\frac{1+g_*}{1-a_{M+1}}R_m^0
\]
where g_* is evaluated at M+1. The monotone tail factors and positivity are checked. Diagonal contractions for the row and edge vectors below are Cc=1/(2Dq³), Ch=(1/4+A)/(Dq³), times |m|^-3. The diagonal surrogate has zero mixed contraction. Cauchy–Schwarz applied to the positive difference between the actual matrix and lower diagonal bound controls the summed mixed tail by (plus-minus)sqrt(tc th), where tc and th sum the diagonal tails. No uncontrolled off-diagonal tail is discarded.

Every arithmetic progression sum of inverse cubes is bounded after 32 exact rational terms. If a is the next positive index and n the step, the remaining sum is between 1/(2na²)+1/(2a³) and 2/[n(2a-n)²], by convex trapezoid and midpoint integral inequalities, respectively. The same construction after the first 1000 terms encloses zeta(3). This is also the error control in H_I=zeta(3)/(16pi³).

## 3. Independent evaluation of J

In Appendix C notation, at m=1 compute the load p=(-Delta0,-Deltae/2,Deltae/2,Delta0) on Y. For eta=10^-20 evaluate U(eta)=p^T R_1(sigma0-eta)p, then subtract Bfr²/(4eta), the exact pole work from the normalized eigenfunction. The resulting positive J1_eta bounds the reduced work J1:
\[
J_{1,\eta}\le J_1\le (1+\eta/(g_1-\sigma_0))J_{1,\eta}.
\]
This follows term by term in the positive complementary spectral expansion. For m>=2 use
\[
(1-d/(g_m-\sigma_0))R_m(\sigma_0+d)
\preceq R_m(\sigma_0)\preceq R_m(\sigma_0+d).
\]
With h_m=(1,0,0,(-1)^m), the exact C4 expression is
\[
J=2[\Delta_0^2 Rzero+2J_1+2\Delta_0^2\sum_{m\ge2}h_m^T R_m(\sigma_0)h_m].
\]
The factor 2 outside counts sheets and the factors 2 inside count conjugate harmonics. Apply section 2 to the infinite tail. The tightest executed bracket (d=3e-8, M=1200) is J in [3.425935044965975,3.425935065170714]; J/Bfr³ in [30652.523880270,30652.524061047]. No critical budget from a fitted expansion enters this evaluation.

## 4. Full cone: independent upper and lower certificates at finite target

The sheet-exchange/reflection/half-period involution preserves the cone of nonnegative overlap gaps and the two-row energy, for the continuous rows and for aligned even n grids. The even projection of a feasible field is feasible, and the two sectors are energy orthogonal. The odd sector is tested without contact, by the bilateral Schur condition d<Lambda Sigmae²/(1+Lambda Rodd). Its only negative free carrier is m=1; Rodd is the complementary observation compliance in that carrier, including its aliases for the grid. The stable complements and relative affine degrees of freedom are retained. The common rigid affine gauge does not affect the gap. In the even sector the only negative free carrier has arbitrary phase; after homogeneous normalization the first-sheet positive m=1 coefficient is phi/2. The free negative energy divided by L is -d. If the carrier is zero, the energy is nonnegative by the free spectral gap. No symmetry constraint is imposed on the original admissible cone.

Write c_m=(0,1,(-1)^m,0), h_m as above, and Rcc=c_m^T R_m c_m, Rhh=h_m^T R_m h_m, Rhc=h_m^T R_m c_m. Let cb=-Deltae/2. In the even sector relax the full contact inequality to the one nonnegative opening at the free carrier's negative extreme, plus its symmetry copy. Eliminate the stable modes and the free relative affine constant. The exact relaxed minimum for continuous rows is
\[
E_u=-d+\frac{4\Lambda cb^2}{1+\Lambda Rcc_1},\quad
g_u=-\Delta_0-\frac{2\Lambda cb Rhc_1}{1+\Lambda Rcc_1},
\]
\[
S=\Lambda^{-1}+Rzero+2\sum_{m\ge1}
\left(Rhh_m-\frac{\Lambda Rhc_m^2}{1+\Lambda Rcc_m}\right),
\qquad E_{\rm rel}=E_u+\frac{2g_u^2}{S}\quad(g_u<0).
\]
These are Schur elimination of the springs followed by minimization with a single inequality; its multiplier is p=-g_u/S. The positive complement and the affine penalty make the relaxed quadratic coercive, so the minimum is attained. For arbitrary phase continuous rows are translation invariant. For grid rows, label residues r in [-n/2,n/2), m=r+ln, m!=0, and put Z_r=sum Rcc_m, D_r(x)=sum Rhc_m exp(ilx), x=n times the phase (here D_r(x) is a mixed sum, not Dr flexural rigidity). Then
\[
S=\Lambda^{-1}+Rzero+\sum_{m\ne0}Rhh_m+Z_0-2\Re D_0(x)
-\sum_{r\ne0}\frac{\Lambda |D_r(x)|^2}{1+\Lambda Z_r},
\]
\[
E_u=-d+4\Lambda cb^2/(1+\Lambda Z_1),\qquad
g_u=-\Delta_0-2\Lambda cb\Re D_1(x)/(1+\Lambda Z_1).
\]
The zero residue contains the free affine constant, hence its different Schur expression. All sums count both signs. The identity for Erel holds also here. In force dual form the minimized relaxed energy is a supremum of expressions containing the negative quadratic Green work. Thus increasing compliance in Loewner order decreases Erel. The upper diagonal tail surrogate gives a lower bound on the exact relaxed energy; the lower surrogate gives an upper bound. Positivity of the lower bound at every phase, with the odd-sector check, proves full-cone stability at the upper stiffness endpoint. This does not assume the true pressure is concentrated at a point.

### All-phase certification

S is positive (in fact >=1/Lambda), and gu<0 is checked uniformly using the mixed-sum bound. For the upper surrogate the sign of Erel equals the sign of the real cosine polynomial P=Eu S+2 gu². Use coefficients through |m|<=min(M,800) for mixed sums and keep all diagonal terms. If T_r bounds the total absolute mixed sum through M and O_r bounds its omitted part, set a=2 Lambda cb/(1+Lambda Z1). The uniform error of the polynomial is bounded by
\[
4(\Delta_0+|a|T_1)|a|O_1
+|E_u|\left(2O_0+\sum_{r\ne0}\frac{2\Lambda T_r O_r}{1+\Lambda Z_r}\right).
\]
This follows from the triangle inequality and the difference of two squared moduli. If the first cosine coefficient exceeds the sum of k² times the absolute higher coefficients, the truncated polynomial has its minimum at pi: |cos(kx)-(-1)^k|<=k²(1+cos x). The opposite-sign case gives minimum at zero by the analogous inequality. Otherwise use the constant coefficient minus the absolute sum of the others, or a separate triangle bound on Erel. Subtract the uniform error before testing the sign. No sampled phases are used for the upper certificate; testing the two symmetric phases for candidate endpoints does not assume the true minimizer's phase.

### Repair to prove full-contact instability at the lower budget

A negative relaxed minimum alone does NOT prove instability in the original cone. At a symmetric phase (x=0 or pi), consider the actual point-relaxed minimizer, not the diagonal surrogate. It has real cosine coefficients. Its contact multiplier and row load coefficients obey
\[
p\le\Lambda(\Delta_0+2\Lambda|cb|Dmax),\quad
|t_m|\le \max(p,\Lambda(|cb|+pDmax)),
\]
where Dmax includes the mixed-tail bound. For nonzero m the complementary load is p h_m-t_m c_m, with energy bounded by (p sqrt(Rhh)+|t_m| sqrt(Rcc))². In scaled coordinate ky, set ell=min(1,kb), alpha=1 except at m=1 where alpha=1-sigma/g1. Define c0=1-nu²-sigma*t/(D k²), c1=2(1-nu) for m>=2, and c0=alpha(1-nu²), c1=alpha*2(1-nu) for m=1. Completing the energy square and applying the one-dimensional H1 trace inequality on a length-ell interval yields
\[
A_m^2=2/(\ell c0)+2\ell/c1,\quad
B_m^2=2/(\ell c1)+4\ell/\alpha+4\ell\nu^2/c0.
\]
A field of harmonic energy Q_m then obeys |w|<=A_m sqrt(Q_m/(D k³)), |w'|<=k B_m sqrt(Q_m/(D k³)). In the balanced zero mode fix the affine gauge by zero mean and first moment; the derivative has a zero by integration against a positive quadratic weight, giving |w0'|<=sqrt(b)||w0''|| and |w0|<=b^(3/2)||w0''||. The affine relative constant is restored by the point condition. Above M the point and slope series are bounded by inverse cubes and squares, using the scaled coercive trace estimate for the load (TV at most 2(p+tmax)). The implementation checks total opening deviation <Delta0/2 and slope deviation <phi'(55). Consequently, where |cos theta|<=1/2 the gap is positive; elsewhere its transverse derivative has the sign of the free carrier's derivative, so the minimum is at an overlap edge.

At the relaxed contact edge the gap is zero at theta=0. Its correction Fourier coefficients have magnitudes bounded by p Rhh_m+tmax |Rhc_m| through M, and C/m³ above M, with C=plus(p Ch+tmax sqrt(Ch Cc)). Use |1-cos(m theta)|<=m²(1-cos theta) through H=10^8 and the bound sum_{M<m<=H}1/m<=log(H/M). The code verifies Delta0/2 exceeds the resulting weighted correction bound. Above H the remaining possible negative gap is at most 2C/H². Add a uniform relative affine opening of that amount. This repaired trial satisfies full contact everywhere, including the symmetry-related edge, with no change in bending/geometric energy; spring energy increases by at most 4p*repair+2Lambda*repair², since the net mean spring reaction equals the point multiplier. Strictly negative upper bound on Erel plus this increase certifies full-cone instability at the lower budget. This is a sufficient repaired trial, not a solution for the exact pressure patch.

Monotonicity of the original quadratic form in Lambda makes the two strict signs a valid critical-budget bracket. Bisection is a search for candidates, not a fit to the paper's law. The output K=2L Lambda is enclosed at both endpoints before any comparison to the theoretical coefficient.

## 5. Quantitative global continuous placement certificate

This step is distinct from merely solving two prescribed rows. Let dmax=10^-6 MPa and Lambda_max be the certified upper critical line stiffness there. For any 0<d'<=dmax the continuous-row critical threshold is no greater than Lambda_max by monotonicity in target stress. The free feasible base trial yields Lambda(d')>=d'/Bfr. The odd-sector positivity is uniform because Sigmae²>Bfr(1+Lambda_max Rodd(sigma0+dmax)), checked in the code. At criticality normalize the nonzero even carrier by G[u0]=L as in the manuscript. The free complement has nonnegative energy, hence Lambda T/L<=d'. The positive contact multiplier measure follows from the cone variational inequality: the residual is nonnegative on nonnegative gaps, annihilates the kernel of the gap map, and is bounded in the uniform gap norm by testing a constant opening. It is supported on the zero gap. Relative affine equilibrium gives its total mass/L=Lambda times the sum of the row mean gaps. Thus the net sheet load (spring minus contact) has total variation per length at most
\[
V=2\sqrt{2\Lambda_{\max}d_{\max}}.
\]
Every Fourier load has TV <= V. The balanced zero mode is supported in the overlap; its moment diagram has magnitude <= V o. Choose the affine reference vanishing at the start of this load band (the relative affine constant is retained separately). The gap corrections have bounds e0=2V o³/D, e0'=2V o²/D. The m=1 correction bounds are e1=2V A1²/(Dq³), e1'=2V A1 B1 q/(Dq³); for m>=2 use A,B evaluated with m=2 coercivity and ell=1, so corrections are bounded by E/m³ and E'/m² with E=2V A²/(Dq³), E'=2V ABq/(Dq³). These bounds are for the actual critical fields, not the point-relaxed trial. The row mean opening is at most sqrt(Bfr/2) by symmetry and the energy bound, so the mean gap on the allowed strip is at most sqrt(Bfr/2)+o e0'.

In overlap coordinates F(y)=phi(y+55)-phi(75-y). On [5,15], |F|<=Deltae and F' lies between 2phi'(65) and phi'(60)+phi'(70) by convexity of phi' on the positive half. Parseval for psi(y)=mean_x g² gives psi'=2g0 g0'+4 sum Re(conj(g_m)g_m'). Consequently the error from the derivative of psi0=Delta0²+F²/2 satisfies
\[
|\psi'-\psi_0'|\le
2(\sqrt{Bfr/2}+o e0')e0'
+4(\Deltae\,e1'/2+F'_{\max}e1/2+e1 e1')
+4 EE'(3/64).
\]
Here sum_{m>=2}m^-5<=3/64. Integrating from the nearer extreme gives base deficit >= Deltae F'_min dist/2. The interval error upper bound is 0.000200668311370 and the resulting exposure margin lower bound is 0.000333602111860. The normalized minimum row gap is bounded below by Delta0-Deltae-2(e0+2e1+E/2), using nonpenetration at the carrier's adverse edge and sum_{m>=2}m^-3<=1/4. The certified lower bound is 0.039658650359728. Both margins hold uniformly over the stated d' range.

Translation averaging of the critical-field test now certifies that no continuous stiffness measure in the entire permitted strip can use less budget than the two extreme uniform rows: the phase-averaged square gap is maximal exactly there. Thus Kinf*=Kinf_rows in this range. Positive row gap and uniform derivative bounds give contact-free bands around the rows. The manuscript's fixed-positive-clearance contact-discreteness argument (including the separated-support Green estimates and the stable complementary correction) therefore applies at every fixed d' in this interval. No explicit finite-N asymptotic remainder or minimum practical connector count is asserted.

## 6. Recorded numerical results and interpretation

At d=10^-6:
Kinf* in [0.0415815093539472460031587,0.0415815093539472640377098] N/mm (M=2000).
A_th=16L^4 Lambda_*² H_I/Dr in [0.0005422065726882747051,0.0005422065726884238205] N/mm.
The raw logs give the complete individual Kgrid brackets. The derived ratio R=N³(Kgrid-Kinf*)/A_th uses outward interval subtraction and division. In the M=1200 small-count run the separately computed Kinf bracket is slightly wider.

| Total N | R lower | R upper |
|---:|---:|---:|
|8|11.904874341|11.904874342|
|16|8.841207529|8.841207532|
|32|5.700822949|5.700822961|
|64|3.018066514|3.018066539|
|128|1.577178758|1.577179006|
|256|1.091954058|1.091955177|
|512|1.002664330|1.002673270|
|1024|0.999758017|1.000035627|

The approach to 1 is a check of the fixed-target asymptotic theorem, not a proof that its finite-N remainder is zero. In particular the small counts disagree substantially with the leading approximation; the N=1024 bracket contains 1 but does not certify which side of 1 the exact ratio lies on. No data were altered to force convergence. The independent onset-first diagnostic (grid_onset.py) takes d->0 first, then increases count; that different order of limits is separately labeled and not a replacement for the fixed-target result.

The independent continuous budget solves also give the quotient (Lambda_*-d/Bfr)/d²:
| d (MPa) | Lower | Upper |
|---:|---:|---:|
|1e-6|30673.934303746|30673.934303756|
|3e-7|30658.950872147|30658.950872232|
|1e-7|30654.666602770|30654.666603138|
|3e-8|30653.166763537|30653.166767462|

Compare with the independently computed J/Bfr³ bracket in section 3. These results support the predicted second-order limit, not exact equality at positive d or a uniform bound on the third-order remainder.

## 7. Bilateral independent comparison

Remove contact, set the relative affine opening to its energy-minimizing value and solve the two-row Schur condition directly. In the continuous case Lambda_b=d/(Deltae²-d Rcc_1), in the aligned even grid Lambda_b,N=d/(Deltae²-d Z1). The odd-sector condition is checked as above. For global continuous placement use Sigmae²>Deltae²(1+Lambda_b,max Rodd), the load bound sqrt(2 Lambda_b,max dmax), and the same m=1 trace inequalities (there are no contact forces or zero-harmonic correction). This gives positive exposure margin >=0.000232443972413. The bilateral module reuses the interval Green functions, not the unilateral solution or asymptotic coefficient to compute its budgets.

At d=10^-6, Kinf,b in [0.3742558898416477938173315,0.3742558898416477938173316], A_b in [0.0439239679699015248815,0.0439239679699135665560]. The fixed-target ratio Kinf*/Kinf,b is [0.111104488887378,0.111104488887379] and the sharp coefficient ratio is [0.012344207450925,0.012344207450926]. In the sequential onset limit the respective ratios are [0.110945919743360,0.110945919743361] and [0.012308997107700,0.012308997107701]. The unilateral enclosure and J bracket embedded in bilateral_comparison.py are used only in the final comparison and not in the bilateral solve. The full bilateral N sequence is in its own log; R_b at N=512 is [1.000086416,1.000086543] and at N=1024 [1.000021506,1.000021704].

## 8. Remaining independent numerical and physical validation

This is a mathematical/numerical certificate for the specified ideal model, not shell/solid FE validation or experimental evidence. The model imposes fixed prestress, scalar point springs and a unilateral no-penetration cone. No exact pressure-patch geometry or actual screw contact, slip, hole deformation, initial imperfection, material scatter, finite-member boundary condition, or postbuckling strength has been measured or verified here.

For an independent FE study: (i) establish the free plate eigenvalue and normalized mode for the same periodic/free boundaries; (ii) use prescribed pre-buckling membrane force and full unilateral constraints, not a conventional linear BUCKLE calculation with frozen contact status; (iii) calibrate the line and discrete opening stiffness in consistent units, and bracket stable/unstable targets with a full-cone constrained tangent Rayleigh minimization; (iv) refine plate mesh, contact enforcement and spring representation independently, compare the two-row continuous and aligned grids to the interval budgets, report signed energy residuals and convergence, then test alternative placements separately. Discretization can restrict admissible fields and produce a falsely stable result; mesh convergence alone is not a rigorous continuum lower bound.

A physical experiment needs real specimens, measured E,t,nu, actual prestress and boundary characterization, independently calibrated connector stiffness and uncertainty, measured initial gaps/imperfections, and a load/displacement protocol. No specimen, calibration or measured data are available here. The extremely small stiffness difference of this particular near-onset benchmark makes it especially unsuitable for direct laboratory measurement of the sharp asymptotic coefficient: at N=512 the excess is about 4.05e-12 N/mm and at N=1024 about 5.05e-13 N/mm, against budgets near 0.04158 N/mm. If each budget has relative uncertainty eps, the difference uncertainty can be eps(Kgrid+Kinf); resolving 1% of the excess requires eps roughly below 4.9e-13 and 6.1e-14 respectively, before material or contact uncertainty. The N=1024 row pitch is 1.953125 mm in an ideal point model. Real fastener pitch/footprint constraints can exclude this sequence. A different, experimentally observable configuration needs its own onset/exposure/footprint analysis. Do not claim physical validation or numerical precision of real measured parameters from the interval widths.

## 9. Independent finite-strip follow-up

[FINITE_STRIP.md](FINITE_STRIP.md) now supplies an independent conforming Hermite/Fourier element-energy trial solver and twelve rational full-overlap instability certificates. This is not a second two-sided continuum certification: the stability enclosure in the present document remains necessary. The earlier section 8 statement that no FE was executed refers to the original certificate continuation; transverse finite-strip FE is now executed, but no general shell/solid FE or experiments. The manuscript §8.4 reports both methods and the observed truncation sensitivity.


## Extended overlap verification

The archived runs above describe the original aligned reference case. [EXTENDED_CHECKS](EXTENDED_CHECKS.md) gives the derivation for odd per-row half-pitch grids, integer-mm overlap inputs within the transverse-slope assumptions, their separate directed results, and the all-phase interpolation and one-sided upper-endpoint search.
