# Independent analytical verification of the unilateral scalar lap manuscript

Source: `manuscripts/optimal-connector-placement.md` at Git commit `44bc2fb784a0d9391e3072d03393bf09530a83f3` of `alirezaazimi593-cyber/analytical-1`.

No published numerical result is used as a calibration or stopping target. Inputs: E=200000 MPa, nu=0.3, t=1.5 mm, L=1000 mm, b=150 mm, overlap=20 mm, clearance=5 mm. The calculation concerns coincident midsurfaces, point/line scalar opening springs, full frictionless unilateral contact, fixed translational bending prestress, and periodic x. It retains relative affine modes. No FE is used. Decimal bounds below are evaluations of analytical inequalities, **not interval-certified floating-point enclosures**. They do not validate actual hardware, pressure distribution, finite-count global optimality, or a universal onset radius.

## Run

Requires Python 3, NumPy, SciPy and mpmath. From this directory:

```
OPENBLAS_NUM_THREADS=1 python validate.py
OPENBLAS_NUM_THREADS=1 python grid_onset.py
OPENBLAS_NUM_THREADS=1 python continuous_contact.py
OPENBLAS_NUM_THREADS=1 python discrete_contact.py
OPENBLAS_NUM_THREADS=1 python refined_contact.py
```

Corresponding raw logs are included. The last script supersedes the more conservative truncation of the preceding two scripts for fixed-d comparisons. `independent_refinement.txt` is the output of the second evaluation with M=3000 and P=16384 phase samples (primary run M=2000, P=8192); see reproduction command below. The Legendre method is an independent Ritz diagnostic, not a lower eigenvalue bound. `grid_onset.py` checks a **different order of limits** (d->0 at fixed grid, then N->infinity), and is not used to infer the fixed-d ratios.

## Derivation of independent finite-target brackets

Use the sheet-exchange/half-period involution of the manuscript. For uniform rows and aligned equal grids with even n>=4 per row this is an exact symmetry of the cone and the energy. In the even sector use one plate Fourier field W_m on local [0,b], the second is -(-1)^m times its transverse reflection. Set c_m=delta_135+(-1)^m delta_145, h_m=delta_130+(-1)^m delta_150. Thus c_m is the row trace and h_m the gap on the left overlap edge. Normalize the negative fundamental coefficient W_1=W_-1=phi/2+f_1, after choosing the critical longitudinal phase; the remaining fields are stable or affine. The zero-harmonic variable c_0 is retained as an independent relative opening. Its other load h_0-c_0 annihilates the single-sheet affine kernel; its compliance Rzero=(o eps^2-4 eps^3/3)/D is obtained from the balanced moment diagram. R_m for nonzero m is the free target Green matrix on the stable complement (m=1 with its exact pole removed). The raw negative energy per period is -d. Set cbase=-Delta_eps/2 and hbase=-Delta_0/2.

For continuous rows, define Rcc=c R c*, Rhh=h R h*, Rhc=h R c*. Completing the full quadratic on the stable part, initially allowing penetration, gives normalized minimum Eunc=-d+4 Lambda cbase^2/(1+Lambda Rcc_1) and point gap gunc=2(hbase-Lambda cbase Rhc_1/(1+Lambda Rcc_1)). Relax surface contact to the single point inequality g(0,0)>=0 (its reflected copy follows from symmetry). If gunc<0, the relaxed minimum is

Erel=Eunc+2*gunc^2/S,

S=1/Lambda+Rzero+2 sum_{m>=1} (Rhh_m-Lambda Rhc_m^2/(1+Lambda Rcc_m)).

The factor 2 follows from the two sheets and paired complex harmonics. This is a relaxation, not a presumption that the true pressure is a point mass. Its pressure parameter is p=-gunc/S; the derivative of Erel with respect to adding a constant relative opening is 4p. In the odd sector the row trace for m=1 is the sum of the two mode values; Schur elimination gives the sufficient and necessary positivity test d<=Lambda Sigma_eps^2/(1+Lambda Rcc_odd). All other harmonics have nonnegative free energy; the affine coordinates are included. The even sector with zero fundamental also has nonnegative free energy. Thus positivity of the relaxed minimum and the odd-sector test certify the full cone in exact arithmetic, not merely a selected stationary branch.

For n even equal aligned stations per row, let x=n*tau be grid phase relative to the normalized first wave. For each signed residue r of m modulo n, put l=(m-r)/n, Z_r=sum Rcc_m, D_r(x)=sum Rhc_m exp(i*l*x), a_r=cbase for r=+/-1 and zero otherwise. The zero harmonic is excluded from these sums and handled through c_0. The exact formulas are

Eunc=-d+4 Lambda cbase^2/(1+Lambda Z_1),

gunc=-Delta_0-2 Lambda cbase Re(D_1)/(1+Lambda Z_1),

S=1/Lambda+Rzero+sum Rhh_m+Z_0-2 Re(D_0) - sum_{r!=0} Lambda |D_r|^2/(1+Lambda Z_r).

All sums here use signed nonzero m. The residue-zero formula follows by eliminating c_0, not fixing it. The complete pressure relaxation is Erel as above. These equations follow by rank-one inversion in each Fourier residue; they do not use the predicted cubic coefficient or the continuous optimal budget. All phases are covered in the upper-budget test using the derivative bounds |D_r'|<=sum |l Rhc_m| and |D_r|<=sum |Rhc_m|, with the nearest phase sample distance pi/P. The odd-sector test replaces the row observation by delta_135-(-1)^m delta_145 and sums its compliance on the carrier residue. For a necessary budget, use a trial at x=0 or pi (real coefficients after demodulation), whichever produces the stronger lower bound. These tests concern the specified grid with common equal line density only, not the global discrete optimum.

### Tail and surface feasibility

The coarse evaluator uses the trace bound from the scaled free energy (point evaluation <=2 times the unit-interval H1 squared norm), the positive complement at m=1, and integral bounds on sums m^-3. The refined evaluator additionally encloses the high Green matrices. For m>M the four physical locations 130,135,145,150 are separated by >=5 mm; three are interior and one is the right free edge. In dimensionless coordinates s=|k|y, the unloaded diagonal principal coefficients are 1/4 for the interior and 2/[(1-nu)(3+nu)] at a free edge, in units 1/(D|k|^3). The unloaded interior kernel is (1+|s-z|) exp(-|s-z|)/4; the edge kernel is 2/[(1-nu)(3+nu)]*(1+(1-nu)s/2)exp(-s) measured inward. Correct the boundary residuals using e^-s, s e^-s and their right-edge reflections. The local moment/shear block is [[1-nu,-2],[1-nu,1+nu]] at the left edge (shear sign reversed at the right); its inverse infinity norm is at most 1/(1-nu) for nu=.3. The opposite-boundary block norm is <=10(W+4)e^-W, W=|k|b. The Neumann bound for the entire boundary inverse is <=2/(1-nu) in the specified high range. The two boundary residuals of the uncorrected kernel are bounded by 20(delta+4)e^-delta with delta=5|k|, using the elementary derivative bounds through order 3. The correction to each entry plus off-diagonal uncorrected values is bounded by 1000(delta+4)e^-delta (dimensionless). Thus the relative Loewner deviation from the diagonal matrix is <=16000(delta+4)e^-delta. Under fixed compression B-sigma G lies between (1-a)B and B, a=sigma*t/[D*(1-nu^2)*k^2], so the inverse lies between the unloaded inverse and its (1-a)^-1 multiple. Take both error bounds at m=M+1, where they dominate all subsequent indices. This is an exact analytical sandwich; no fitting of the tail is used. The actual floating-point evaluation of the very small geometric error may round its factors to one, which is one reason it is not a directed-rounding certificate.

The high tail is now a diagonal model with scalar lower/upper factors, summed analytically via Hurwitz zeta on each residue. For each pressure and row-force dual variable the stable Green matrix occurs as a subtracted positive quadratic form. Maximizing the dual preserves monotonicity (larger Green gives lower relaxed energy). Consequently the tail majorant bounds the relaxed energy below and the tail minorant bounds it above. In the refined tail model Rhc is zero because the h and c supports are disjoint. The actual cross-compliance tail is bounded by the relative Loewner error times the geometric mean of the diagonal h/c tail works.

To construct an admissible trial from the exact point-relaxed minimizer, retain all Fourier modes analytically. At the two symmetric phase choices the coefficients are real. At each mode the complementary force is of the form p h_m - t_m c_m, with p<=Lambda |gunc| and |t_m| bounded by max(p,Lambda(|cbase|+p max_r |D_r|)), including the zero residue. Apply the elementary scaled H1 point and derivative inequalities to the complementary fields, using their energy bound (p sqrt(Rhh)+|t_m| sqrt(Rcc))^2. For the fundamental use the mean-zero min-max gap to bound the stable target form by a positive fraction of its bending work. At m=0 the affine-free field satisfies ||f0'||_infty<=sqrt(b)||f0''||_2 and ||f0||_infty<=b^(3/2)||f0''||_2. The resulting uniform correction to the gap is less than Delta_0/2, and the transverse derivative correction is less than min F'/2. Thus away from |cos|>=1/2 the gap is positive, and in the remaining phase intervals the transverse minimum is at an overlap edge.

The edge gap of the point-relaxed field is 2 sum h_m(cos(m theta)-1). The fundamental coefficient is -Delta_0/2 plus a bounded correction. Use |cos(m theta)-1|<=m^2(1-cos theta) up to Mbig=10^8, bounding the high coefficients by C m^-3 and the sum m^-1 by log(Mbig/M). The resulting strictly positive margin is checked in the code. Beyond Mbig the possible negative gap is at most 2 C/Mbig^2 by the integral test and |cos-1|<=2. Adding this constant relative opening makes the whole field feasible, without imposing a pressure atom on the true contact solution. Its normalized energy increases by <=4 p*repair+2 Lambda*repair^2. A strict negative upper energy after repair proves the lower budget test. Thus the exact pressure or active interval is not needed for these energy brackets. Contact pressure equilibrium and its detailed patch shape are not independently recovered here.

## Additional refinement run

```
from refined_contact import *
for d in ['1e-6','3e-7','1e-7','3e-8']:
    c=Continuum(d,3000);ta=Tail(c);lo,hi,rep=solve_cont(c,ta)
    x=float(c.d/Bfr); KL=2*float(L)*lo;KU=2*float(L)*hi
    print('d',d,'M',c.M,'Lambda',lo,hi,'J/d correction ratio',(lo-x)/float(c.d)**2,(hi-x)/float(c.d)**2)
    if d=='1e-6':
        Alo=float(16*L**4*H/Dr)*lo**2; Ahi=float(16*L**4*H/Dr)*hi**2
        for n in [32,64,128,256]:
            gl,gu,idx,rep=Refined(c,n,ta,P=16384).solve_refined(); N=2*n
            print('N',N,'K',gl,gu,'R',N**3*(gl-KU)/Ahi,N**3*(gu-KL)/Alo)
```

The theoretical A is computed *only after* the independent continuous and discrete budgets. No fixed-d ratio is forced to 1. The intervals expand at N=1024 owing to subtracting two nearly equal budgets and the numerical padding. The bounds do not include a directed-rounding estimate of all finite Green solves, FFT, root and zeta arithmetic; in particular the printed digits of individual budgets must not be treated as certified. No proof of a practical d-range, other geometries, nonaligned or irregular finite layouts, actual pressure fields or FE validation is implied.


## Superseding directed-interval results

The fixed-target results in the floating diagnostics above are superseded by [CERTIFIED.md](CERTIFIED.md), which contains the analytic proof, exact commands, limitations, and links to the new code and logs. The archived preliminary scripts and selected raw logs remain available for comparison; not every historical intermediate stdout file is archived. No physical or FE run has been performed.

## Independent element-energy follow-up

[FINITE_STRIP.md](FINITE_STRIP.md) gives conforming transverse cubic Hermite/Fourier numerical checks and twelve independently verified rational full-cone trials. The earlier no-FE statement refers to the original spectral certificate; no shell/solid FE or physical test has been performed. The one-sided trial certificates must not be used to subtract two lower bounds and infer a certified discrete excess.


## Extended overlap verification

See [EXTENDED_CHECKS](EXTENDED_CHECKS.md) for the completed analytical extensions and plate-field checks. Commands and recorded outputs distinguish directed continuum enclosures from finite-space floating-point results.
