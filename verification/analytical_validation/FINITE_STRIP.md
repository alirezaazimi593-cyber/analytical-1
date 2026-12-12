# Independent conforming Hermite–Fourier finite-strip verification

## 1. Scope

This continuation concerns the scalar opening-only, initially touching, frictionless periodic two-plate manuscript at 44bc2fb784a0d9391e3072d03393bf09530a83f3. Use the identical exact parameters in CERTIFIED.md (b=150, o=20, epsilon=5, t=1.5, L=1000 mm, E=200000 MPa, nu=0.3). The stress target is sigma0+10^-6 MPa, with sigma0 determined anew by the first free transverse mode. No previous stiffness, Green response or asymptotic coefficient is supplied to the finite-strip solver. This is a conforming FE discretization in the transverse direction and Fourier representation in the longitudinal direction, with analytic fundamental enrichment. It is not a general shell/solid FE model or a laboratory experiment. The earlier full-continuum directed interval certificates remain the reference for the *stable* side.

## 2. Independent energy assembly and long-wave conditioning

On each transverse interval of length h, write the conforming cubic displacement as
$$
 W_e(s)=(1-3s^2+2s^3)d_0+(s-2s^2+s^3)h\theta_0
 +(3s^2-2s^3)d_1+(-s^2+s^3)h\theta_1,\quad 0\le s\le1.
$$
The element dofs are shared displacement and physical slope (stored multiplied by h). Thus the finite-strip fields are C^1 across elements and belong to the original H^2 space, not merely an approximation with discontinuous normal rotations. At each longitudinal index m, k=m q, assemble the actual full-width bending and geometric forms
$$
 Q_m=D_s\int[W''^2-2\nu k^2 W''W+
 2(1-\nu)k^2W'^2+k^4 W^2]\,dy-\sigma t k^2\int W^2\,dy.
$$
For the polynomial element contributions six Gauss points integrate all terms exactly in mathematical arithmetic; the initial trial finder uses binary64, not interval arithmetic. Both transverse edges are free natural boundaries, with no essential nodal constraint there. The four observation positions 130,135,145,150 mm are actual nodes at each tested mesh. Each harmonic matrix is assembled directly, and its four-load nodal response is computed independently of the analytic strip Green functions. No symmetrization of computed response is performed; raw reciprocity is logged.

The preliminary sparse nodal solve suffered cancellation in the soft low-frequency directions: the unconditioned free stress at 480 elements was 1.4935418065379358 MPa, a serious error relative to d. We do not use it in the final calculation. Use the same cubic space in dimensionless y/b, represented instead by affine coordinates and two independent piecewise linear curvature coefficients per element. For element [a,a+hbar] with x=y/b-a, define z=clamp(x,0,hbar), r=max(x-hbar,0). Twice integrate the orthonormal curvature functions 1/sqrt(hbar) and sqrt(3/hbar)(2x/hbar-1) supported on the element:
$$
 V_0=(z^2/2+\bar h r)/\sqrt{\bar h},\qquad
 V_1=\sqrt{3/\bar h}(z^3/(3\bar h)-z^2/2).
$$
Together with 1,y/b these span exactly the same nodal Hermite space. Compute energies from the completed square in this basis, without multiplying the ill-conditioned nodal stiffness matrix by an inverse difference operator. Use the curvature basis for m<=8 and sparse nodal assembly for m>=9. The free eigenvalue uses the largest eigenvalue of the mass form relative to the positive elastic form, rather than inverting the poorly scaled curvature-basis mass. Numerical free FE values:
| transverse elements | h (mm) | free FE stress (MPa) |
|---:|---:|---:|
|120|1.25|1.4938330220731166|
|240|0.625|1.4938330220713794|
|480|0.3125|1.4938330220712714|
The independently enclosed analytical root in CERTIFIED.md is 1.493833022071262207528240241235–1.493833022071262207528240241236 MPa. These FE values are diagnostics in floating arithmetic, not directed eigenvalue brackets. The fine mesh is not trusted based on number of printed digits alone.

## 3. Full-field trial construction at finite target

Enrich the m=1 finite-strip space with the actual normalized analytic free mode phi and impose integral(phi*f)=0 on the complementary Hermite field by eliminating the constant coordinate in the curvature basis. Thus the small negative free energy is represented exactly in the mathematics, without subtracting large nearly singular resolvents. The cross term from approximate orthogonality is included in the subsequent exact trial check. The zero harmonic retains the relative affine opening and uses the balanced cubic moment field; all other harmonics use the assembled FE matrices. Use sheet reflection and the half-period symmetry to build trial fields; this restriction is permitted for a necessary instability test. It is not used as an unproved restriction for stability of the original problem.

Find candidate continuous and grid budgets by the single-point relaxation and residue-class spring Schur equations in CERTIFIED.md §4, replacing every nonzero-harmonic compliance by the assembled Hermite compliance and truncating at |m|<=M. For aligned grids with even n=N/2, both spring rows have equal work by the reflection/half-period symmetry; the two rows' alias sums differ by the parity of the residue only. Candidate phase 0 or pi (grid origin shift of 0 or half a pitch in carrier coordinates) is selected by the larger relaxed threshold. Sample 33 phases for a diagnostic only; no all-phase minimum is certified by these samples. Use 1-10^-10 times the candidate critical stiffness as a trial, reconstruct all nodal coefficients from the approximate force, and integrate actual full-field energy. This is not the global FE optimization, and in particular the positive result of a restricted FE calculation is not proof of continuum stability.

## 4. Exact work and full-cone test of each reconstructed field

The separate checker certify_strip_trial.py uses only the analytic free mode enclosure, material and geometry constants from certified_contact.py; it does not use its Green response, certified budget or asymptotic coefficient. Replace every computed nodal dof by a rational integer multiple of 10^-30. These integers define a specific actual admissible-space trial, irrespective of solver error. Check it afresh.

For a polynomial p(s)=sum_{i=0}^3 a_i s^i on [0,1], evaluate each work moment exactly by
$$
 \int_0^1 p(s)r(s)ds=\sum_{i,j}a_i b_j/(i+j+1).
$$
The integer arithmetic common denominators are 420 for int p², 60 for int (p')² and int p''p, and 6 for int (p'')². Convert those rational sums into outward intervals for q, sigma and material factors. For m=1 the total normalized fundamental energy of two sheets and conjugate harmonics is
$$
 -d+4Q_1[f]-4d\,t q^2\int\phi f\,dy.
$$
Use the exact eigenmode identity to obtain this expression; do not set the last integral to zero just because the numerical solver used a projected basis. Compute the integral by element polynomial moments and the degree-eight Taylor series of the analytic mode at the left endpoint. The ninth derivative magnitude at the outer free edge bounds the remainder on the entire strip, since phi is a positive sum of coshes. Thus the error is bounded by sum_e max|phi^(9)| h^10 sum_i |a_i|/9!. The zero harmonic has multiplier 2 and each other positive harmonic multiplier 4 in the full energy divided by L. This handles all factors of two explicitly.

The gap on the overlap has the form a+F(y)cos(theta)+g_corr(theta,y), with finite piecewise polynomial/Fourier correction. Set a=Delta0-g_corr(0,0) exactly, so the adverse edge gap is zero at theta=0. The four Bernstein controls of a cubic are (d0,d0+h theta0/3,d1-h theta1/3,d1); three times their successive differences divided by h bound its physical derivative. Convex hull gives sup norms for every interval, with no sampling of the gap. Write e_m for the correction Fourier coefficient of the adverse edge. The sufficient checks are
$$
 |g_{\rm corr}(0,0)|+\|g_{\rm corr}\|_\infty<\Delta_0/2,\quad
 \|\partial_y g_{\rm corr}\|_\infty<\phi'(55),\quad
 2\sum_{m=1}^M m^2|e_m|<\Delta_0.
$$
For |cos(theta)|<=1/2 the first gives positive gap. Otherwise F'(y)>=2phi'(55) gives monotonicity in the transverse direction with the carrier sign, so the minimum occurs at one of the edges. At the adverse edge the gap equals Delta0(1-cos theta)+2 sum e_m(cos m theta-1); use 1-cos(m theta)<=m²(1-cos theta). The other edge follows by the exact half-period symmetry. This proves nonpenetration everywhere on the closed overlap, including between nodes and between phase samples. It does not impose any unknown true active set or pressure patch. No Fourier tail is omitted from the *trial*: its coefficients above M are exactly zero by construction.

Compute continuous spring work by Parseval; for discrete spring work use exact residue sums with sign (-1)^ell at the half-pitch shift, with no floating trigonometry. The final interval test is Q_target/L+S/L<0. Because this is one admissible full-space field, each strict negative result certifies an exact *necessary* budget (lower bound for the critical budget) of the specified design family. It is not a proof of the accuracy of the FE minimizer, or of stability for any larger budget. The reported budget enclosure itself is just the chosen decimal stiffness, not a two-sided enclosure of its optimum. For continuous rows the earlier exposure certificate in CERTIFIED.md also identifies the row optimum with the global continuous optimum in this geometry/target range.

## 5. Reproducible numerical results

The raw output of separate mesh and harmonic-cutoff refinement is in independent_mesh_cutoff.txt. The analytical coefficient is computed from the independently computed finite-strip continuous budget only in post-processing. Selected normalized ratios:
| ne | M | N=64 | N=128 | N=256 | N=512 | N=1024 |
|---:|---:|---:|---:|---:|---:|---:|
|120|512|3.0161111|1.5696478|1.0640064|0.9048801|0.6959654|
|240|128|2.9961553|1.5016024|0.9209338|0|0|
|240|512|3.0164829|1.5711609|1.0701326|0.9292295|0.7700443|
|480|512|3.0165252|1.5713365|1.0708759|0.9325068|0.7843902|
|240|1024|3.0175684|1.5752243|1.0844312|0.9746769|0.9021387|
|480|1024|3.0176602|1.5755953|1.0859374|0.9808432|0.9265568|
|480|2048|3.0179408|1.5766807|1.0900005|0.9951410|0.9720128|
| full continuum earlier directed bounds | -- |3.018066514–3.018066539|1.577178758–1.577179006|1.091954058–1.091955177|1.002664330–1.002673270|0.999758017–1.000035627|

The zero values are real truncation artifacts (no aliased carrier in the truncated model) and are not removed. At fixed transverse mesh the longitudinal cutoff remains a decisive source of error. The independent approximate finite-strip ratio at N=512 is within about 0.75% of the full continuum midpoint, and at N=1024 differs by about 2.8%; neither discrepancy was corrected by fitting. Absolute critical-budget errors are much larger than the high-count excess. For example at ne=480,M=2048 the computed continuous budget 0.041581509339850484 is below the earlier rigorous lower endpoint 0.0415815093539472460031587 by about 1.41e-11 N/mm. That error exceeds the actual N=512 excess, and the approximate finite-strip *difference* benefits from correlated error cancellation. Do not infer two-sided FE precision from agreement of ratios. See the independent full-continuum interval solve for the actual certified ratios.

Twelve rational trial checks completed: six at ne=120,M=128 (continuous and N=8,16,32,64,128), six at ne=480,M=1024 (continuous and N=64,128,256,512,1024). The fine run initially timed out after five completed cases; the N=1024 trial was then executed separately. All accepted trials have negative interval energy with magnitude near 10^-16 in the stated G[u0]=L normalization and strictly positive full-cone margins. Raw files: certified_trials_coarse.txt, certified_trials_fine.txt (five completed cases), certified_trial_1024.txt. These are new one-sided certificates independent of the Green response. They do NOT give an independent FE certificate of the difference of two optima at N=512 or 1024: subtracting two lower bounds is not a lower bound on their difference.

Reproduction, from this directory (run without -O):
~~~sh
OPENBLAS_NUM_THREADS=1 python -B finite_strip.py --ne 120 --M 128 --counts 8 16 32 64 128 256 512
OPENBLAS_NUM_THREADS=1 python -B finite_strip.py --ne 240 --M 512 --counts 8 16 32 64 128 256 512
OPENBLAS_NUM_THREADS=1 python -B finite_strip.py --ne 480 --M 1024 --counts 8 16 32 64 128 256 512 1024
OPENBLAS_NUM_THREADS=1 python -B certify_strip_trial.py --ne 120 --M 128 --counts 8 16 32 64 128
OPENBLAS_NUM_THREADS=1 python -B certify_strip_trial.py --ne 480 --M 1024 --counts 64 128 256 512
~~~
For the separately completed fine N=1024 check:
~~~python
from finite_strip import Data
from certify_strip_trial import certify
import numpy as np
x=Data(480,1024,1e-6); n=512
phase=int(x.solve(n,np.pi)>x.solve(n,0.))
lam,fields=x.solve(n,phase*np.pi,True,True)
print(certify('1e-6',n,phase,lam,fields,480))
~~~
For the mesh and cutoff log:
~~~python
from finite_strip import Data,sigma0,D,L,Delta0,De
from scipy.special import zeta
import numpy as np
for ne,M in [(120,512),(240,128),(240,512),(480,512),(240,1024),(480,1024),(480,2048)]:
    x=Data(ne,M,1e-6); k=x.solve()
    A=16*L**4*(k/(2*L))**2*zeta(3)/(16*np.pi**3)/(D/2)
    print('ne M free Kinf',ne,M,format(x.strip.free_eigenvalue(),'.17g'),format(k,'.17g'))
    for N in [8,64,128,256,512,1024]:
        K=max(x.solve(N//2,0.),x.solve(N//2,np.pi))
        print('N K excess R',N,format(K,'.17g'),format(K-k,'.12g'),format(N**3*(K-k)/A,'.12g'))
~~~
The numerical checks use NumPy/SciPy, plus mpmath.iv for the exact trial checker; see requirements-certified.txt. The source Git blobs match the locally executed files. The old 51-test suite and earlier seven full-continuum certificate jobs were not rerun in this continuation. No experimental data, shell/solid FE or Abaqus analysis was fabricated.

## 6. Limits and practical validation

Mathematical verification now has (a) two-sided full-continuum directed bounds for the fixed ideal scalar model in CERTIFIED.md, (b) independent element-energy finite-strip computations, and (c) separate full-field, rounding-controlled necessary budget certificates. The independent finite-strip approach does not supply a second complete continuum stability certificate; to do so would require complementary residual/error bounds for the discarded modes and all phases, or a certified independent discretization with a dual relaxation. Testing arbitrary irregular finite layouts, new geometries, a larger quantitative target range, actual screw transfer, full 2D shell/contact FE and experiments remains outside these executed results.

An experiment cannot verify the sharp cubic coefficient for this numerical example simply by scaling every length. Under geometric similarity by factor s at fixed material, fixed stress increment and fixed N, B/G stress is unchanged, relative stiffness budget scales as K -> s K, and 4 L² H_I K²/D_r -> s times its original value. The ratio of excess to budget is unchanged. For independent relative budget uncertainty eps and desired fractional accuracy tau on the excess, a sufficient worst-case uncertainty condition is eps(K_N+Kinf)<=tau(K_N-Kinf). At the sharp asymptote this requires eps approximately <=2 tau L² H_I Kinf/(D_r N³). For the present d and N it is on the order of 10^-13 for percent precision, beyond what is established by any supplied experiment. Material scatter, initial gaps and connector contact/slip transfer make the physical problem different still. Do not present the model's interval width as the accuracy of actual stiffness measurements. Actual physical validation requires specimens and measured calibration data, neither of which is present. These limitations should accompany any numerical section added to the manuscript.


## Extended overlap verification

Additional periodic tensor-element and independent real-space plate FE results and evidence for fixed irregular sites are recorded in [EXTENDED_CHECKS](EXTENDED_CHECKS.md). The twelve original trial cases have also been regenerated. The rational checker now rejects non-nodal source stations and unsupported aligned grid counts.
