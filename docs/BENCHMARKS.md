# Numerical reference ledger

## Initial count cancellations for point opening

With e = 0.75 mm and h = c = 2 mm, the two ratios in (15aw) are enclosed by [0.5215545153, 0.5215545154] and [63414.8980336777, 63414.8980336778] for 20 mm, and [1.4748674177, 1.4748674178] and [62687.6533997087, 62687.6533997088] for 40 mm. The second cancellation requires perpendicular diameters in the angular coordinate. Rounded values are not exact cancellation inputs. These are onset count identities, not empirical stiffness ratios.

## Reflected two-bolt exclusion

With one bolt on each extreme cut the conservative right side in (15ar) lies in [3.99313145, 3.99313146] for 20 mm and [3.97294724, 3.97294725] for 40 mm. The figures enclose a lower bound for the onset liminf relative to the specified midpoint pair. The bound does not compare two continuous rows with two discrete bolts.

## Combined algebraic checks

For cost vectors (4,0) and (0,1) the common allocation is (4/5,1/5), cost 5. Reoptimizing independently by direction would give 4. The reduced tests of Z.14 have no assigned plate geometry or experimental interpretation.

## Two-site lower bound and three-site shear-only slope

For e = t/2, h = c = 2 mm and isotropic unit reference shear, the coefficients of d in (15ad) are in [0.54124601, 0.54124602] and [0.54621517, 0.54621518] mm. The limits of the midpoint triple shear-only cost divided by d in (15ae) after multiplication by L are [16641466.51136348, 16641466.51136349] and [23861786.50676522, 23861786.50676523] mm, in 20 and 40 mm order. Neither is a finite-load optimum for the combined problem.

## Contact check for the mixed wave

The normalized left side of (Z.10) lies in [-0.0034184784, -0.0034184783] and [-0.0233593900, -0.0233593899] for 20 and 40 mm. These signs concern the reduced free problem. The distinct finite-load exclusion in Z.5 uses 20 mm, stress 1.514995 MPa, clearance at most 1e-67 mm and positive e/t at most 1/2000.

## Free wave changes with isotropic bolt shear

At e = 0.75 mm and h = c = 2 mm, the two onset boundaries of (15v) are enclosed by [68362.83021309, 68362.83021310] and [136772.69945863, 136772.69945864] for the 20 mm overlap. For 40 mm the brackets are [68160.60483200, 68160.60483201] and [136495.12207419, 136495.12207420]. These dimensionless ratios classify limiting waves only.

## Redistribution identities

In the two abstract work games of Z.3 the triples (unrestricted reciprocal cost, peak ratio, required outside fraction) are (5/3, 3, 1/3) and (1, 1, 0). These dimensionless regression data describe no particular plate geometry.

## Shear selection at onset

For the two journal geometries with h = c = 2 mm and e = 0.75 mm, the isotropic equality thresholds in (15l) are enclosed by [45560.59757744, 45560.59757745] and [45385.42508450, 45385.42508451]. These are bounds for the strict sufficient modal test only. No finite-load transition or material calibration is inferred.

## [Paper 1, Sections 8.8–8.9 and Appendix U](../manuscripts/paper-1-review/article.md)

Table 1 now gives both geometries. Tables 3 and 4 use the 56-cell certificate. Table 5 reports joint Ritz refinements for eight targets. The old F36 endpoints appear as the start of the extension.

## [Extended two-row certificate](PAIR_RECHECK.md)

For (20,5) and (40,10) the new inclusive increments are 0.020858 and 0.015760 MPa. The certified coverage floors are 99.25% and 98.61% of the attainable increment. The earlier floating-point comparison alone did not establish these claims.

## [Paper 1 verification](../verification/analytical_validation/paper1_checks/README.md)

All eight Table 1 intervals reproduced. At 1024 aligned sites the directed ratios were [0.999758017,1.000035627] and [0.999852607,1.000116000]. The Ritz strip and cut pair were numerically close at the two terminal probes. The displacement and force work spreads preclude a new equality claim.

## Scope of Section 8.8 and Appendices S–T

The [article](../manuscripts/paper-1-review/article.md) uses the existing F36 and C26 data. The conservative coverage floors are 95.43% and 90.54% of the attainable increment. The gains over free stress at the certified endpoints are about 1.34% and 0.97%. No new benchmark solve, fitted coefficient, transition location or extension of these intervals is claimed.

## Interpreting the target ranges

[Target guide](TARGET_BUDGET.md). The projected chord check reproduced the endpoint increments 0.020055 and 0.014470 MPa (9675 and 8911 accepted boxes). The rigid square check returned coverage floors 9543 and 9054 basis points. In the same order the ratios to the upper bounds on the ceiling increment round to 95.44% and 90.55%, and the increases over free stress round to 1.34% and 0.97%. Use 95.43% and 90.54% for conservative lower percentages. There is no new determination of the ceiling or the sign above the endpoints.

The reciprocal regression checks orders 2 through 128, the lag-one factor and sign of a synthetic stable tail, the sampling bound, 11 zero-mode and 75 scalar inverse cases. It also checks the allocation and ratio identities. It does not evaluate either benchmark's full reciprocal list.

## Offset and persistence checks

The [small-count table](SIX_OFFSET.md) gives the units, intervals and reproduction commands. In the order 20 and 40 mm, the lower bounds times one billion on the angular margin pairs are (3503544, 172315), (4099390, 251981) at six, (1519491, 95270), (1435080, 96173) at eight and (32101, 52826), (31981, 42673) at ten. The second spatial harmonic agrees by interval intersection in four response entries per geometry using the direct transfer exponential and reflected strip solutions.

For Appendix N the one-against-four upper bound times one billion is below 1021838260. The large and small bisector bounds are below 1021114571 and 1021678993 in the same scaling. All are below 1.02185 before scaling. The existing three-level witness has free work above 1.022 in the same normalization.

## Count thresholds and prescribed identical strengths

Run [count_thresholds.py](../verification/analytical_validation/count_thresholds.py) with ordinary Python 3 and assertions enabled. It checks the scalar bounds in H and K, computes a rational upper enclosure below 1512 for the denominator correction in F26 and verifies the stated finite comparisons. It uses the free-level bracket of article_bounds.py and the two upper bounds from the earlier variable-strength five-site certificates as inputs. It does not recompute those input proofs. The integers printed for the odd coefficient and the six odd counts are outward endpoints in units of one hundred-millionth. See the [tabulated results](COUNT_TRANSITIONS.md).

For the 20 and 40 mm overlaps respectively, the relative odd-count coefficient in (K1) lies in (0.66665585, 0.66665586) and (0.66655075, 0.66655076). These are joint-limit coefficients, distinct from an error interval at a specified finite count.

## Fixed-count verification after F46

For the two geometries in order, the directed one-site normalized values are [0.0000004069740452, 0.0000004069740453] and [0.0000062275300841, 0.0000062275300842]. The slopes in N/(mm MPa) are [114753024673.0573, 114753024673.0574] and [2670351692.5009, 2670351692.5010]. The growth of this slope makes extrapolation to a prescribed positive increment especially sensitive.

| Overlap in mm | Fifth semicircle | Leaves | Largest vertex ratio, rounded for display | Strict comparison |
|---:|---|---:|---:|---:|
| 20 | lower | 22 | 1.0672298971 | 1.06727 |
| 20 | upper | 6 | 1.0669734763 | 1.06727 |
| 40 | lower | 22 | 1.0669320823 | 1.06698 |
| 40 | upper | 6 | 1.0666914988 | 1.06698 |

The rational comparisons are against the last column. The global five-site values are approximately 1.067279536238 and 1.066993701331. The interval test in balanced_rows_certificate.py compares the actual root boxes directly against the last column. The [reproduction commands](../manuscripts/paper-1-review/README.md) include the integer verifier. F47 excludes the residual median box through 1.3e-10 and 5.4e-10 MPa. These sufficient bounds apply only to that box.

## Two-site limit with interior contact

The [directed check](../verification/analytical_validation/whole_overlap.py) gives the following outward enclosures. The value is the maximum of J divided by the squared free edge difference. Slope means total stiffness divided by the stress increment in the limit, in N/(mm MPa).

| Overlap (mm) | Root of (E1) | Tilt | Value | Slope |
|---:|---|---|---|---|
| 20 | [0.75637436011014, 0.75637436011015] | [0.99993379465216, 0.99993379465217] | [0.99995364822741, 0.99995364822742] | [46703.667448043, 46703.667448044] |
| 40 | [0.74964166077790, 0.74964166077791] | [0.99972131171179, 0.99972131171180] | [0.99986869012502, 0.99986869012503] | [16631.879430446, 16631.879430447] |

The same check covers 12 NEAR, 10 FAR and 36 FIVE boxes. Replaying the projected chord tests gave 9675 and 8911 terminal boxes through 0.020055 and 0.014470 MPa respectively. Those tests concern the continuous optimum.

## Paper 1 interval checks

The [reproduction commands](../manuscripts/paper-1-review/README.md) give eight grid ratios for the 20 mm overlap with cutoff 2000 and three for the 40 mm overlap with cutoff 1200. At 64 sites the respective intervals are [3.018066514, 3.018066539] and [1.576234608, 1.576235124]. At 512 sites they are [1.002664330, 1.002673270] and [0.999981295, 1.000041332]. The increment is 0.000001 MPa.

At 0.014 MPa, the two total stiffness bounds in N/mm are [1736.02, 8070.17] and [1665.42, 9601.98]. The [article](../manuscripts/paper-1-review/article.md) lists the other three increments in Table 2.

The normalized defect $S+P-1-v$ at $y=1$ mm lies in [0.0000820673, 0.0000820674] and [0.0001953759, 0.0001953760], respectively. Both signs invalidate the former endpoint-only trial. Entries below for exact middle-site values are superseded by the strict lower bounds of F27.

The historical reference tables reproduce earlier records. For those tables, no new complete numerical verification, FEM, or experiment is claimed. The high-q reference tests are a separate small verification task.

## Reference geometry
b=150 mm, overlap o=20 mm, thickness t=1.5 mm, L=1000 mm, E=200000 MPa, ν=0.3, D=61813.1868131868 N mm, D_r=D/2. Plate intervals [0,150] and [130,280], free longitudinal edges, periodic x. Original internal rows 135/145 mm. q=2π/L.

| quantity | value (MPa) |
|---|---:|
| free onset σ0 | 1.493833022071262 |
| 40 discrete finite stiffness (reported full calculation) | 1.513354483 |
| rigid same discrete layout | 1.514094248 |
| rigid continuous internal rows | 1.514558421 |
| full overlap compatibility σ_A | 1.514999285719 |
| Green M=10 | 1.513357100282 |
| Rayleigh–Ritz M=10, p=32 | 1.513357100567 |

Ritz p=2,4,8,12,20,32 values: 1.513400755747, 1.513370566207, 1.513359132388, 1.513357579590, 1.513357119719, 1.513357100567. Previous code rerun absolute difference 2.8452e-10 MPa for final comparison. Same model/Fourier truncation, not physical validation.
σ_A−σ0 relative gain ~1.417%. Separate four-component σ_A≈92.9946875 MPa not independently reproduced.

## Stage 51 bilateral fixed target 1.51 MPa
| quantity | ε=5 mm | ε→0 limiting |
|---|---:|---:|
| Λ_star | 13.7487760862 | 3.3089870760 |
| K_infty=2LΛ | 27497.5521725 | 6617.9741521 |
| A_star | 237111352.6765 | 30650043.9476 |

H_I≈0.00242301122518; H_F≈0.00540719604581 (rounding from historical record; use exact formula in computation).

## Stages 53–54 near-onset contact
Normalized φ(55)=10.672482167, φ(60)=10.704486508, φ(70)=10.777590509, φ(75)=10.818812572. Δ0=.146330404378615, Δ5=.073104001271258. d measured in MPa, total K in N/mm, line Λ in N/mm².

| quantity | ε→0 limiting | ε=5 mm |
|---|---:|---:|
| bfrak | .064237762 | .048169369 |
| lambda1 | 15.567168 | 20.760081 |
| J0 | 0 | .0497650945 |
| J1 | 11.9304913014 | 11.9413500898 |
| sum J_m, m≥2 | 200.8289485512 | 357.1619550341 |
| mathcal J | 851037.76 | 1476512.75 |
| A1 contact | 31134.3351002 | 41520.1614853 |
| A2 contact | 26496494.7844 | 61305047.8436 |
| A1 bilateral | 93403.005301 | 374237.841116 |
| contact/bilateral slope ratio | .3333333333 | .110945919743 |
| sequential cost coefficient ratio | .1111111111 | .012308997108 |
| A1/A2 (MPa) | .00117504 | .00067727 |
| C_contact (MPa) | .0004413615032 | .0003309596217 |

Prior calculation used 65-digit pole subtraction, harmonics 2–1000 and Hurwitz-zeta tail; no interval certification. High harmonics contribute ~94.39% and ~96.76% to A2. These are evaluations of the proposed formulas, not independent proofs of global optimality. At σ_target=1.51, d≈.01616698, second-order/first-order ratio ~13.76 or 23.89, so do not extrapolate.

## Recovered four-angle benchmarks

| Model and quantity | Reported stress (MPa) | Interpretation |
|---|---:|---|
| Four co-located angles, optimized restricted trial | 65.361256 | Rayleigh upper bound |
| Four co-located angles, all compatible modes | 65.34439913–65.34439914 | Source-reported first-load enclosure |
| Separated mid-surfaces, nominal segment lengths | 92.956526 | Different kinematics and geometry |
| Separated mid-surfaces, corrected segment lengths | 92.994687–92.994688 | Source-reported first-load enclosure |

The [stage-by-stage record](STAGES_24_28.md) identifies the source pages, geometric stiffness assumptions, root screens and limits of the interval evidence. None of these four entries belongs to the two-plate benchmark at the top of this ledger.

## Intermediate-stage historical constants (not newly recomputed)

| Stage/model | Quantity | Historical value |
|---|---|---|
| 29, two-point unit cell | rigid limit lower and upper bounds | .00900316, .15946956 |
| 30, flexible two-point cell | A, B in A rho^-1/3+B rho^2/3 | 1.144714243, .000746945815 |
| 30, four-angle normalized phase model | S, J | 83.372395584, 61.574340357 |
| 30, conditional structural asymptotic | C_K, C_D | 416.927102015, 4500.871739302 |
| 40, invisible gap trial | c_gap | .0013870731 |
| 41–44, edge/interior row counts | optimal edge fraction | .5500022777 |
| 43, uniform-count cell | B_inf | .005636765972091 |
| 44, optimized sequential four-angle coefficient | C_D | 4245.68290974 |
| 46, parallel eccentric finite footprint | c_t, mm/N | 3.310422816e-6 |
| 46, parallel noneccentric footprint | c_t, mm/N | 1.862112834e-6 |

These numbers belong to the particular units and normalizations in [STAGES_29_44.md](STAGES_29_44.md) and [STAGES_45_46.md](STAGES_45_46.md). The two four-angle C_K values in stages 27 and 30 are historical approximations, not newly certified different physical results. The optimized C_D is a conditional sequential-limit prediction. Do not substitute any of these coefficients into the two-plate fixed-target benchmark.

## Independent reviewer evidence at f583bff

These figures were supplied with the audit. Its 55-decimal transfer calculation was not rerun here. [Analytical mode screens and first-load identification](SPECTRAL_CERTIFICATES.md)

| Quantity | Reviewer value, MPa | Repository comparison, MPa |
|---|---:|---:|
| Free periodic plate | 1.493833022071 | 1.493833022071 |
| Fully compatible co-located overlapping plates | 1.514999285719 | 1.514999285719 |
| Two continuous rigid internal rows | 1.514558420539 | 1.514558421 to displayed precision |
| All longitudinal harmonics with absolute index at least two, lower bound | 5.92176264 | Energy screen |
| Second transverse load at the fundamental, free / compatible strips | 26.787119 / 5.111820 | Codimension-one estimates |

The reviewer's independent full-plane disk Fourier–Bessel checks give normal coefficients 0.001862620410, 0.000787478920 and 0.000174186925 at radius/pitch 0.10, 0.25 and 0.40 respectively, and reported tangential discrepancies below $4.1\,10^{-9}$. Its near-onset contact budget ratios are the slope ratios in the table above. These checks concern formula evaluation. The four-angle decimal enclosures and the full second-order contact solution were outside that reproduction.

## Second audit analytical checks

- For q=.002/mm, zero compression and stations 74.99999,75,75.00001 mm, the exact rational interval for work of (1,-2,1) has midpoint approximately 1.0785185247381519e-20 and width 7.458588570854772e-56. The dense binary64 wrapper refuses this example with and without certified=True. The enclosure comparison at q=.04/mm differs from the resolved decay path by at most 2.77555756e-17 in the tested entries. These are independent tests of the current reference code, not structural load evaluations.
- The new root-dependent sufficient bilateral radius at epsilon=5 mm is approximately 2.83644468e-6 MPa; the conservative root-free expression is approximately 9.57638e-8 MPa. The formulas, not these rounded decimals, specify the certificate.
- The local sign-average and robust count-only bounds at nu=.3 are .001624702911467 and .002144607843137, respectively, from direct symbolic integration of the compact polynomial trials. They are not the sharp rigid coefficients.
- No new four-angle endpoint enclosures or finite-target pressure numbers were produced. The active-contact coefficient theorem holds in an onset neighborhood, not automatically at sigma=1.51 MPa.

## Third continuation: independent algebraic checks

For the tangent-correction LP with old work (1,1), new work (2,0), and required correction (4,1), the exact optimum is 2.5 (old-row-only cost 4); primal correction (1,1.5) and global dual (.5,.5) attain equality. These are synthetic tangent data illustrating why auxiliary locations can change the coefficient, not a physical assembly.

For the normalized disk integral at delta=.25, A0=1.2, B0=-.4, Bn=.9, L=1, the archived closed formula gives T diagonal approximately (.03518987,.04474560) and N=.0007087310278124135. Independent SciPy Bessel quadrature of 64 aliases satisfies the stated tolerances in test_singular_designs.py. This is a check of the analytic transition and normalization, not a global moving-footprint optimization.

For a cluster with D=diag(0,.7), V=[[.5,.3],[.3,1.8]], the exact leading scaled reciprocal loss is 1.2242640687119286; the finite 3x3 Schur examples approach it. The curvature test checks the cancellation-free excess 3delta²/[(1-delta)(1+2delta)]. All seven new tests passed; earlier suite unchanged and not rerun. No new four-angle root enclosure.

## Fourth continuation: synthetic fractional law

In HIGHER_ORDER_DESIGN §6 take s=4,t=6,c_s=1, and c_f=1 for the recovery checks. The exact optimal count fractions are approximately (0.36699275,0.29460033,0.33840692), D(alpha)=75.10737501169619 and the limiting scaled excess at N^(16/3) is 9417.163731471563. A feasible asymptotic recovery in the real-count effective problem, with the fixed strict margin eps=5 in the A coordinate and L0=5000, gives scaled costs 9437.371748091648, 9432.983812804856, 9432.29288296653 at N=4096,16384,65536. These are feasible recovery costs above the exact limiting coefficient, not finite-N optima. The margin contributes 15 at the limiting scaled cost and can be sent to zero after N grows. At 256 and 1024 this chosen small margin did not dominate the fast alias; no finite-N claim is made there. The relative count comparison is an analytical proof, not inferred from fitting these values.

## Fifth continuation: concrete vector reference with finite disk

Newly specified bilateral vector model: same two free-edge periodic sheets as the original reference; 2 mm radius uniform disk observation/traction, allowed centers [135,145] mm, isotropic equal 3-displacement spring metric, translational-only prescribed prestress. Co-located e=0 and face-offset e=t/2 are different from scalar point opening. Independently recovered sigma0=1.49383302207126220752824 MPa. At d=1e-9 MPa fixed:

| e (mm) | approximate d_cert (MPa) | K_* (N/mm) | C4 (N/mm) | C6 crossover (N/mm) |
|---:|---:|---:|---:|---:|
| 0 | 4.51500130e-9 | .000374227573379907 | 0 | .129556022592319 |
| .75 | 4.51802784e-9 | .000128264313564661 | 9.28396236787e-8 | .00521636279181729 |

The full six-by-six complementary harmonic response uses exact matrix disk multipliers, 60-digit transfer and negative pole subtraction, and 20/40 Gauss rules in the bounded same-disk triangle. Reciprocity and positive work checked. The leading cost for the e=0 model is C6 N^-6, for e=.75 is C4 N^-4; C6 there is only part of the relative crossover bracket, not an independently certified second term. Both count fractions tend to one half. These are high-precision numerical evaluations of an analytical idealization, not interval or experimental results. The tiny target increment is selected to satisfy the conservative sufficient radius, not a practical strengthening target. See MECHANICAL_REALIZATION §6.

## Sixth continuation: fixed hybrid fractional realization

INVERSE_MECHANICAL specifies six identical strips, permanent positive lever beds (rho_f=rho_s=1 N/mm³), a rigid reaction frame, and three prescribed rows of compound normal/axial stations with b0=1 N/mm each. Exact scalar tuning sets sigma_f≈1.604218396814 MPa, sigma_s≈1.493835473731 MPa. Full-domain transfer gives R_f^c≈2.23582829721277e-5 mm/N and the prestressed axial disk alias V_s≈.5366285751159376 mm/N. The exact law is K_N-3 b0 ~ C N^-16/3, C≈91.82298963714274 N/mm, count fractions (.36699275,.29460033,.33840692). These are numerical evaluations of exact expressions, not FE, interval or fabrication data. The purchased unit has two outputs; the permanent frame and lever bed are outside the station budget. A conventional screw-only geometry remains unproved.

Correction to fifth-continuation two-strip model: its full translational geometric work gives principal membrane stress dependence. V_t at e=0 is (.3902773197487583,.7073830157504294), and at e=.75 mm is (1.073257150226739,.8781279733699245) mm/N. C4 at e=.75,d=1e-9 is 9.2839623678722994e-8 N/mm, replacing 9.283935278629252e-8 computed with the unloaded membrane symbol. All continuous budgets, C6, and exponents are unchanged. See PRESTRESSED_DISK_SYMBOL.

## Seventh continuation: detuning and compatible ceilings

For the fixed hybrid data, the budget-unit curvature k≈4.471556618097346e-5 mm/N, J≈.664471345512168 (mm/N)^(1/3), D0≈40.30476363322491 N/mm, D(equal)≈43.46691458439095 N/mm, F0≈31612209.29640939 N/mm, and sigma_s'(0)≈2.451657947396804e-6 MPa/(N/mm). The exact joint law is given in FRACTIONAL_DETUNING. On the strictly slack side ell=-42 N/mm, numerical evaluation of the exact count KKT equations gives alpha≈(.34304343341710,.32337389912224,.33358266746066) and sextic coefficient ≈32000835.37770314 N/mm. With only aligned normal difference springs replacing all ideal reaction elements, the common-field ceiling for the six previously tuned stress levels is ≈0.964368654964 <1. These evaluations are not interval-certified physical data. The earlier hybrid coefficient is unchanged.

## Eighth continuation: inner scale and compatible certificates

INNER_DETUNING: d_s≈3.1179680532733 mm/N, F*=37651695.6950271 N/mm. On the actual disk grid the residue series minimum is numerically at r=28 modulo 250, P≈-1.03248882479009, H*≈-836.475589812045 N/mm. Its exact definition is the finite minimum of the absolutely convergent series; H*<0 proved independently at r=0. For delta_N=-D0 N^-4+h N^-9/2+o(N^-9/2), the exact-grid sextic coefficient is F*+J((h+H*)_+)^(4/3), and arbitrary-layout equality with F* holds for h<=-H*. The residue decimals are not interval certificates.

SELF_EQUILIBRATED_CEILING: two aligned layers with equal E,t,nu, z=(-.75,.75) mm and prescribed decimal stresses (1.604218396814,1.493835473731) MPa have compatible first load multiplier approximately 3.85738851170034341. The actual shifted-lap reference, [0,150] and [130,280] mm, opposite face offsets, common uniform stress, fully interior matching vector ports, has first compatible stress rigorously enclosed by 2.7635332369185689 < sigma_comp < 2.7635332369185690 MPa. Directed rational determinant and full spectral screen verified; independently integrated full-field quotient. This is the exact first load of the specified invisible subspace only, not the actual discrete optimum, and not the old scalar opening-only or four-angle benchmark.

## Analytical reference limits for the two-row scalar model

[Sharp critical capacity](SHARP_CRITICAL_CAPACITY.md) gives the dimensionless compliance A = 1/4 + 6/[12 − (1 + nu)²] and least-count coefficient 2 L A kappa_star/(pi D_s). Check against H4–H5 with D_s the rigidity of one sheet and n the count per equal row. [Rotational ceiling](ROTATIONAL_CEILING.md) gives the iterated high-target coefficient in R6. These are symbolic benchmarks. No fitted constants, solved example stresses or changes to historical numerical records.

## Fixed-clearance analytical checks

[Fixed-clearance ceiling](FIXED_CLEARANCE_CEILING.md) · [Discrete ceiling limit](FIXED_CLEARANCE_COUNT.md). In FZ9 use x = r/a, a³ = 6. For any monomial V = x^j the scaled pairing is the integral of (1−x)V″ plus V(0) + V′(0), equal to V(1). For FZ12 the derivative-basis check is in z before multiplying by −1/√2 to differentiate in r. The final assertion checks the FZ7 rise integral. These exact arithmetic assertions were executed successfully.

~~~python
from fractions import Fraction as Q
# x = r/a ; H_m = (m/a)(1-x)^3 ; a^3=6.
# For V=x^j the bilinear stationarity identity times a/m is
# int (1-x)V'' dx + V(0) + V'(0) = V(1).
for j in range(21):
    integral = Q(j*(j-1))*(Q(1,j-1)-Q(1,j)) if j>=2 else 0
    assert integral + (j==0) + (j==1) == 1
assert Q(1,3)+Q(1,6)-1 == -Q(1,2)
assert Q(2*6,8)==Q(3,2)
# With z=(A-r)/sqrt(2), basis ch*sin, sh*cos, ch*cos, sh*sin.
# Normalize U by sqrt(2). Differentiate in z.
def dz(v):
    a,b,c,d = v
    return (-c+d,c+d,a+b,a-b)
w=(1,-1,0,0)
assert dz(w)==(0,0,0,2)
assert dz(dz(w))==(2,2,0,0)
assert dz(dz(dz(w)))==(0,0,4,0)
assert dz(dz(dz(dz(w))))==tuple(-4*x for x in w)
# Across the cut the local stationarity identity uses 3 chi'+2r chi''.
# Check the integral for a polynomial rise 3x^2-2x^3.
assert 3*(Q(6,2)-Q(6,3))+2*(Q(6,2)-Q(12,3))==1
print("Exact cell, density, inverse and flux identities passed.")
~~~

They test algebra and normalization only. No stress, limiting error tolerance or practical count was computed.

## Finite-ratio reference identities

[Finite-ratio theorem](FINITE_RATIO_CAPACITY.md) §8 records reproducible exact arithmetic. The positive polynomial trial at transverse scale 3/8 has separated Hessian factors 4096/5775, 4096/33075 and 256/3675. Their scaled sum is 32696/121275 and the optimized lower release is 539/130784. The full-line mode costs four times the cubed wave number per squared amplitude. [Dense expansion](DENSE_CEILING_CORRECTION.md) uses the exact cutoff bounds 409600 and 6016, the latter dominated by the reciprocal truncated Fourier weight. These are symbolic bounds, not fitted capacity values. The scaled budget uses the total count through d = 2L/N.

## Fixed-target theorem checks

[Fixed-target count law](ALL_TARGET_DISCRETENESS.md) · [Contact trace and support](CONTACT_TRACE_REGULARITY.md). The following standard-library checks were executed. They test exact algebra in U7, U9, U10–U11 and the endpoint identities in the support argument. They are not a machine proof of the functional estimates.

~~~python
from fractions import Fraction as F
from math import factorial
# Coefficients of pi or zeta removed. Integral of (1+t^2)^-2 is pi/2.
assert 2*F(1,2)==1 and 4*F(1,2)==2
assert 16*2*F(1,2)==16
# 2*zeta(3) times the whole-line row coefficient
assert 2*F(1,32)==F(1,16)
# Hermite boundary identity on monomials through degree 16
L=[1,0,-3,2]
R=[0,0,3,-2]
for n in range(17):
    def deriv(j,x):
        return F(factorial(n),factorial(n-j))*x**(n-j) if j<=n else F(0)
    for v in [L,R]:
        boundary=F(0)
        for x in (0,1):
            def dv(k):
                return sum(F(v[j]*factorial(j),factorial(j-k))*x**(j-k) for j in range(k,4))
            boundary+=(2*x-1)*sum((-1)**k*dv(k)*deriv(3-k,x) for k in range(4))
        integ=F(0) if n<4 else deriv(4,1)*sum(F(v[j],j+n-3) for j in range(4))
        assert boundary==integ
# Sharp count allocation for perfect-square test masses
for roots in [[1,1],[1,2,4],[3,5,7,9]]:
    A=sum(roots)
    assert sum(F(x**4)/F(x,A)**3 for x in roots)==A**4
assert F(2**4,2**2)==4
# y-moment and x-sampling exponents, m~sqrt(N)
for atom in [False,True]:
    p=F(-1) if atom else F(-1,2)
    mass=F(-1,2) if atom else F(0)
    target=-3 if atom else -2
    assert p-2<=target and p+mass-F(3,2)<=target and mass-F(5,2)<=target
print("Exact normalization, Hermite, allocation and counting checks passed.")
~~~

## Area coefficient and universal planar factor

The rational checks in [Planar constant](PLANAR_CUBATURE_CONSTANT.md) §6 were executed successfully. They verify $0.003517<\mathcal Q_2<0.003712$; the upper-to-lower ratio is below 1.056. The triangular sum is bounded by integer upward rounding on a square of radius 256 plus the analytic shell tail, with rational bounds on $\pi$. The lower value uses a rational exponential partial sum with the proved monotonicity. These bounds enclose the universal scalar for arbitrary positive weights, not the stress error of any particular finite layout. [Sharp area coefficient](SHARP_AREA_DISCRETENESS.md) D6 supplies the separate normalization by $L/D_r$ and the cube of the transverse integral. No full P7 search or geometry-specific area decision was run.

Additional exact checks of the single-mode residual, allocation and heat minorant passed. Here the test densities in the allocation identity are the cubes of the listed integers.

~~~python
from fractions import Fraction as F
from math import comb
# For one real mode z(y), g_yyyy= (2 k^2)g_yy+(tau k^2-k^4)g - b*g.
# Test the averaged fourth derivative including the negative spring term.
for k in range(5):
    for i in range(1,12):
        z,s,h,t=[F(i**j+2*k,j+3) for j in range(4)]
        tau,b=F(4,9),F(i,5)
        a=[z,s,h,t,2*k*k*h+(tau*k*k-k**4-b)*z]
        lhs=sum(comb(4,j)*a[j]*a[4-j] for j in range(5))
        rhs=6*h*h+8*s*t+4*k*k*z*h-2*k**4*z*z+2*tau*k*k*z*z-2*b*z*z
        assert lhs==rhs
# For positive areas and cubed densities, Z_i=(V_i^2 B_i)^(1/3)
# B_i=V_i*r_i^2. The mass allocation gives exactly Z^3.
V=[F(1,5),F(2,7),F(9,11)]
r=[2,3,5]
Z=sum(v*x*x for v,x in zip(V,r))
p=[v*x*x/Z for v,x in zip(V,r)]
assert sum(v**3*x**6/u**2 for v,x,u in zip(V,r,p))==Z**3
# Heat minorant minimum z=1 and the optimized time cutoff
for z in [F(1,4),F(1),F(2),F(9)]:
    assert 2*z*(1+z)*(1/(1+z)+F(3,2)-2/z)==(z-1)*(3*z+4)
for B in (F(8), F(9), F(10)):
    u=(1+2*B/5)/(1+2*B)
    assert u-u*u/2+B*u*u*(2/(5*u)-1)==(1+2*B/5)**2/(2*(1+2*B))
print("Residual, density allocation and heat-minorant identities passed.")
~~~

## Exact planar value

The standalone Python blocks in [the planar note](PLANAR_CUBATURE_CONSTANT.md) §§6 and 8 were run with rational arithmetic. Both passed, as did the preceding residual and density allocation check. With input G the §8 bounds are
$$
 0.0037107414964353046<\mathcal Q_2<0.0037107414964353047 .
$$
The check uses 120 terms of the integrated positive geometric expansion and Machin bounds. It tests the special value, independently of evaluating a two-dimensional lattice cutoff. It does not verify the minorant theorem, prove convergence of physical layouts or solve either reference design.

## General inverse and graph identities

The following standalone Python check passed. It checks the pole congruence, reaction expansion in one mode, graph balances, signed energy, triangular norm multiplication and count factors. It is not a numerical proof of a continuum limit.

~~~python
from fractions import Fraction as F
from itertools import product

def form(A,x):
    return sum(x[i]*a*x[j] for i,row in enumerate(A) for j,a in enumerate(row))

# G6, G9: rigid stiffness d, coupling r, port block m-s*g.
d,r,m,g=F(7),F(5,3),F(-2),F(1,4)
for delta in (F(1,4),F(1,8),F(1,32)):
    s=d-delta
    k=r*r/delta-m+s*g
    assert k-r*r/delta == -m+d*g-delta*g
    assert delta*(m-s*g+k)==r*r
    for x,z in product(range(-2,3),repeat=2):
        assert form([[delta,r],[r,m-s*g+k]],[x,z])==delta*(x+r*z/delta)**2

# G10: one coupled null vector, two ports. Congruence removes
# both the port diagonal a and the off-diagonal b.
for c in (-4,0,7):
    a,b,r=F(2),F(-3),F(5,2)
    for x,y,z in product(range(-2,3),repeat=3):
        assert form([[0,r,0],[r,a,b],[0,b,c]],[x,y,z])==2*r*(x+a*y/(2*r)+b*z/r)*y+c*z*z

# H1-H2 full edge balances, signed incidence, ground-state identity.
def tree(a,edges):
    n=len(a)
    L=[[F(0) for j in range(n)] for i in range(n)]
    for i,j,k in edges:
        assert a[i]-a[j]==1
        L[i][i]+=k
        L[j][j]+=k
        L[i][j]-=k
        L[j][i]-=k
    d=[-sum(u*v for u,v in zip(row,a))/a[i] for i,row in enumerate(L)]
    assert sum(d)==sum(k/(a[i]*a[j]) for i,j,k in edges)>0
    assert -sum(x*x*y for x,y in zip(a,d))==sum(k for i,j,k in edges)
    for x in product((-1,0,2),repeat=n):
        assert form(L,x)+sum(t*t*y for t,y in zip(x,d))==sum(
            k*a[i]*a[j]*(x[i]/a[i]-x[j]/a[j])**2 for i,j,k in edges)
    return d
k=F(1,7)
assert tree(list(map(F,[2,1,1,1])),[(0,j,k) for j in (1,2,3)])==[-3*k/2,k,k,k]
assert tree(list(map(F,[3,2,1])),[(0,1,k),(1,2,k)])==[-k/3,0,k]
tree(list(map(F,[3,2,1,3,2])),[(0,1,k),(1,2,2*k),(3,1,3*k),(3,4,4*k)])

# H6: columns of multiplication by u+v exp(i*pi/3)
norm=lambda x,y:x*x+x*y+y*y
for u,v,x,y in product(range(-3,4),repeat=4):
    assert u*(u+v)+v*v==norm(u,v)
    assert norm(u*x-v*y,v*x+(u+v)*y)==norm(u,v)*norm(x,y)
assert 3**3+3**2==4*3**2==36
assert 2*2**2==8
assert 2 not in {norm(u,v) for u,v in product(range(3),repeat=2)} # mod 3 check below
assert 2 not in {norm(u,v)%3 for u,v in product(range(3),repeat=2)}
# H8-H9: four-cycle, positive flow and a flow with zero edges.
for z in [F(0),F(1,4),F(1,2)]:
    flow=[[z,F(1,2)-z],[F(1,2)-z,z]]
    assert [sum(row) for row in flow]==[F(1,2)]*2
    assert [sum(col) for col in zip(*flow)]==[F(1,2)]*2
for p,r in [(1,3),(2,2),(3,4),(6,8)]:
    n=p*r*11
    for m in [p,r]:
        assert n*n*m*(F(1,m)/(n//m))**2==m
print("G6/G9/G10 and H1/H2/H6-H9 identities passed.")
for g in [F(3,2),F(2),F(3),F(8)]:
    beta=(1+3/g)/2
    assert F(1,2)<beta<2 and 3/(2*beta-1)==g
assert (F(1)-F(1,3))*2**3==F(16,3)
print("power inversion passed")
~~~

## Additional exact checks for the coupled extensions

The standalone block below passed with Python 3.14.8 and standard-library rational arithmetic. The preceding G/H block and the P10 enclosure in [Planar constant](PLANAR_CUBATURE_CONSTANT.md) were also rerun successfully. The checks cover these identities and examples only. The continuous estimates and the two signs in C17 have not been verified by a finite computation.

~~~python
from fractions import Fraction as F
from itertools import product

# G11, G12, G14. Direct response, sensitivity, and signed feedback.
for k in map(F,[0,F(1,5),F(1,3),F(1,2),1,4,16]):
    x=1/(1+k)
    assert x == 1-k/(1+k)
    assert ((1+k)/(3-2*x) >= F(9,10)) == (k<=F(1,5) or k>=F(1,2))
    for l in map(F,[0,1,5]):
        assert abs(x-1/(1+l)) <= abs(k-l)
    if k:
        assert 1/(2-x)-F(1,2)-1/(4*k) == -1/(4*k*(1+2*k))
# G15, exact minimizer in the free coordinate
for x,y in product(range(-4,5),repeat=2):
    assert 5*x*x-4*x*y+3*y*y == F(11,3)*x*x+3*(y-F(2,3)*x)**2

# H10, H11. Bridge and separate optimal count split for u:v=1:8.
a=[2,1,2,1]
d=[F(-1,2),1,-4,8]
f=[-r*s for r,s in zip(a,d)]
assert f==[1,-1,8,-8] and f[0]+f[1]==0
assert 2/F(1,5)**2+2*8**2/F(4,5)**2==2*(1+4)**3
# H13. Arbitrary connected unit-jump graph, including a cycle.
a=[3,2,1,2]
D=[2,3,5,7]
edges=[(0,1,2),(1,2,3),(0,3,5),(3,2,7)]
f=[0]*4
for i,j,k in edges:
    assert a[i]-a[j]==1
    f[i]+=k
    f[j]-=k
lam=[-F(z,w*r) for z,w,r in zip(f,D,a)]
B,T=F(2,3),F(5,7)
jump=[T*r*l for r,l in zip(a,lam)]
assert sum(w*j for w,j in zip(D,jump))==0
assert [-w*j for w,j in zip(D,jump)]==[T*z for z in f]
assert sum(r*z for r,z in zip(a,f))==sum(k for i,j,k in edges)
for rhs in product((-1,0,2),repeat=4):
    R=-F(sum(w*y for w,y in zip(D,rhs)),sum(D))/(B+T)
    inc=[0,0,0,F(sum(D),D[-1]*a[-1])*R]
    j=[y+B*R+T*r*v for y,r,v in zip(rhs,a,inc)]
    assert sum(w*t for w,t in zip(D,j))==0
    assert [t-B*R-T*r*v for t,r,v in zip(j,a,inc)]==list(rhs)

# H15. Check the pointwise integrand before integrating the derivative.
for U,P,Q,z,r,s in product((-2,0,1,3),repeat=6):
    nu=F(3,10)
    u=U*z
    up=P*z+U*r
    upp=Q*z+2*P*r+U*s
    v=U*z*z
    vp=P*z*z+2*U*z*r
    vpp=Q*z*z+4*P*z*r+2*U*(r*r+z*s)
    lhs=upp**2-Q*vpp+2*(up**2-P*vp)-nu*(2*u*upp-U*vpp-Q*v)-2*nu*(up**2-P*vp)
    derivative=2*(P*P+U*Q)*r*r+4*U*P*r*s
    assert lhs==U*U*s*s+2*(U*U+P*P-2*U*Q)*r*r+derivative
    assert (U*z-P*r)**2-(U-P)*(U*z*z-P*r*r)==U*P*(z-r)**2
    assert (1-nu)*(U**4+2*U*U*P*P+P**4)+nu*(U*U+P*P)**2==(U*U+P*P)**2

# A22-A23. Laurent monomials c*a^n reduced by a^3=6.
def red(coef,n):
    d,r=divmod(n,3)
    return (F(coef)*F(6)**d,r)
# H(0)=a^2/6, H'(0)=-a/2 and (H^2)'/H^2 at zero
assert red(F(1,6),2)==red(1,-1)
assert red(-F(1,2),1)==red(-F(3,6),1)
assert red(-1,2)==red(-6,-1)
# set L=D=S=1 and use K=2/ell^3, M=ell^4/(2*a^2)
for ell in map(F,[F(1,7),F(1,10),F(1,36)]):
    K=2/ell**3
    Mc=ell**4/2
    Dc=ell/2
    assert red(Dc/(3*K*Mc),1+2)==red(1,0)
    assert red(6*K*Mc/ell,-1-2)==red(1,0)
# H17, tip derivatives after multiplying shear by t^3
for nu in (F(0),F(1,5),F(3,10),F(49,100)):
    t2=6/(2-nu)
    c=nu/(4-3*nu)
    assert 12*c/t2==nu*(1+c)
    assert 24*c==(2-nu)*4*c*t2
    assert 1+24*c/t2**2<4*(1-nu**2)
# C16 and C17
assert F(1,2)-2*F(1,5)==F(1,10)
assert F(2,3)*F(1,10)==F(1,15)
for x in map(F,[0,1,2,3,5,9]):
    assert 4*(1+x)**3-27*x*x==(x-2)**2*(4*x+1)
print("Feedback, bridge, transfer, Hessian, and area identities passed.")
~~~

## Free-boundary, reaction and feedback identities

The following standalone Python block passed using rational bounds. It brackets the leading detachment distance in H18 for the equal-material example, checks coefficient identities and the elementary G20, G23 and H22 factors. It does not compute the nonlinear finite-contrast branch or either reference geometry.

~~~python
from fractions import Fraction as F
from math import factorial as fac
from itertools import product

# All Taylor sums have positive coefficients. For 0<x<=1.01
# each tail ratio after index 18 is <1/2.
def bounds(x,shift):
    assert 0<x<=F(101,100)
    def term(n):
        return 2**n*x**(2*n+shift)/fac(2*n+shift)
    lo=sum(term(n) for n in range(18))
    assert term(19)*2<term(18)
    return lo,lo+2*term(18)
T=F(1,100)
def CS(x):
    l,h=bounds(x,0)
    return ((l-1)/2,(h-1)/2),bounds(x,1)
def phi(x):
    (a,b),(c,d)=CS(x)
    (e,f),(g,h)=CS(x+T)
    _,(i,j)=CS(T)
    lo=(a-x*x/2)/(d-x)
    hi=(b-x*x/2)/(c-x)
    assert 0<lo<=hi<x
    return e-hi*h-(T+x-lo)*j,f-lo*g-(T+x-hi)*i
assert phi(F(1,5))[1]<F(1,100)<phi(F(201,1000))[0]
assert F(258,1000)<phi(F(1))[0]<phi(F(1))[1]<F(259,1000)
# Exact formal coefficient identities through degree 20.
def poly(shift):
    return [F(2**((n-shift)//2),fac(n)) if n>=shift and (n-shift)%2==0 else F(0)
            for n in range(21)]
Z,S=poly(0),poly(1)
C=[(x-(n==0))/2 for n,x in enumerate(Z)]
V=[(x-(n==1))/2 for n,x in enumerate(S)]
W=[(x-F(n==2,2))/2 for n,x in enumerate(C)]
def mul(a,b,n):
    return sum(a[i]*b[n-i] for i in range(n+1))
for n in range(21):
    assert mul(C,C,n)-mul(S,V,n)==((2*S[n-1] if n else 0)-4*C[n])/4
    assert mul(C,S,n)-mul(V,Z,n)==((Z[n-1] if n else 0)-S[n])/2
    if n<20:
        assert (n+1)*W[n+1]==V[n]
        assert (n+1)*V[n+1]==C[n]
assert W[4]/V[3]==F(1,4)
for y in map(F,[0,1,2,10]):
    assert 2/(1+2*y)-1/(1+y)==1/((1+y)*(1+2*y))
    assert 4/(1+2*y)**2-1/(1+y)**2==(3+4*y)/((1+y)**2*(1+2*y)**2)
for a,b,p,t in product([F(1,3),F(2)],[-3,0,4],[F(2,7),F(5)],[F(1,8),F(1,17)]):
    y=-t*b/a
    lift=-(a*y*y/2+t*b*y)
    assert 2*p*lift/t**2==p*b*b/a
for d1,d2 in product([F(2),F(7)],repeat=2):
    z=1/d1+1/d2
    assert d1*(1/d1/z)**2+d2*(1/d2/z)**2==1/z
print("H18-H22 transfer and enclosure, G20 and G23 checks passed.")
~~~

## One-sided price, moving gap and interior cutoff checks

The following Python block passed with rational arithmetic. It checks the modal curvature identity, the shell constant, the fourth-root normalization, the sign-restricted square, the exact supporting point for a quadratic gap, and the U15 weight bound. These are algebraic checks, not confirmation of the functional limits.

~~~python
from fractions import Fraction as F
from itertools import product
# A24 at one Fourier frequency. a,b,c,d are the first four jets.
for k,i in product(range(5),range(1,8)):
    a,b,c,d=[F(i**j+2*k,j+3) for j in range(4)]
    lam,spring=F(3,4),F(7,5)
    fourth=2*k*k*c+(lam*k*k-k**4-spring)*a
    z2=2*(c*c+b*d)-(c*c+2*b*d+a*fourth)+2*k*k*(b*b+a*c)
    assert z2==c*c+2*k*k*b*b+(k**4-lam*k*k+spring)*a*a
# A26 integration, A31 conjugate power
assert 128*(F(49,5)-F(14,3)+1)==F(11776,15)
assert 2/(1-F(1,8))==F(16,7)
assert (F(4,3)**4)*3==F(4**4,3**3)
# G27 one-sided test and G32-G34, m=2
for a,b,c,x,y,z in product([F(1),F(3)],repeat=6):
    delta=F(1,7)
    k=a*a/delta-c
    assert delta*x*x-2*a*x*y+2*b*x*z+(c+k)*y*y == (
        delta*(x-a*y/delta)**2+2*b*x*z)
for n in range(8,40):
    y=F(1,n)
    opt=2*y
    delta=(3*opt-opt**2)/2
    T=(2*opt-opt**2-delta)/y**4
    assert 2-2*opt==2*T*y*(opt*y-y*y)
    for j in range(50):
        b=F(j,25)
        assert 2*b-b*b-delta-T*(b*y-y*y)**2==-(1+T*y*y)*(b-opt)**2
    assert max(opt*j*y-(j*y)**2 for j in range(n+1))==y*y
    assert max(opt*F(j,n+1)-F(j,n+1)**2 for j in range(n+2))<y*y
assert (2*F(2,3)-1)/(F(1,4)*F(2,3)**2)**2==27
# U15: sampled values and average quadratic coefficient of the interpolated test
for h,M,z in product([F(1,2),F(1)],[F(1),F(2)],[F(0),F(1,3),F(1)]):
    a=z*h/M
    assert 0<=1-2*a*h+a*a*M<=1
    assert h-a*M==(1-z)*h
print("A24/A26/A31, G27/G32-G34 and U15 identities passed.")
~~~

## Pressure and check coefficients

Python 3, standard library. The half-line profile is $(1+cr)e^{-r}$. The integral uses the first three moments of $e^{-2r}$. This checks profile energies, compliance addition, allocation and scalar factors only. It does not test the contact branch or convergence.

~~~python
from fractions import Fraction as F
# Integrate q(r) exp(-2r) on the positive half-line for q quadratic
def pair(a,b):
    return a[0]*b[0]/2+(a[1]*b[0]+a[0]*b[1]+a[1]*b[1])/4
def bend(c,nu):
    w=(F(1),c)
    v=(c-1,-c)
    z=(1-2*c,c)
    return pair(z,z)+pair(w,w)-2*nu*pair(z,w)+2*(1-nu)*pair(v,v)
for j in range(1,50):
    nu=F(j,100)
    c=(1-nu)/2
    assert 1-2*c==nu
    k=bend(c,nu)
    assert k==(1-nu)*(3+nu)/2
    assert 2*bend(F(1),nu)==4
    a=1/k
    b=F(1,4)
    assert (k*a*a+4*b*b)/(a+b)**2==1/(a+b)
for roots in [(1,1),(1,3),(2,3,5)]:
    r=[F(x,sum(roots)) for x in roots]
    assert sum(x**4/y**3 for x,y in zip(roots,r))==sum(roots)**4
assert F(12,3)==4
assert 2**4*2==32
# Chebyshev log moments give cosine coefficient -2nF_n
for n in range(1,40):
    moment=F(1,3*n)
    assert -2*n*(-moment/n)/2==moment
print("P18 and U18-U23 coefficient checks passed")
~~~

## Moving-load edge opening

Python 3 standard library. Expand the closed primitive of U26a in half-integer powers and compare with termwise double integration of twice the inverse hyperbolic sine of the square root. The checks concern algebraic factors only.

~~~python
from fractions import Fraction as F
from math import comb
# Coefficients of 2 asinh(sqrt(t)) at t^(k+1/2)
a=[2*F((-1)**k*comb(2*k,k),4**k*(2*k+1)) for k in range(18)]
# sqrt(1+t) by binomial recurrence
b=[F(1)]
for k in range(1,18):
    b.append(b[-1]*(F(3,2)-k)/k)
def at(v,k):
    return v[k] if k>=0 else F(0)
for k in range(18):
    term=(3*a[k]+8*at(a,k-1)+8*at(a,k-2)
          -6*b[k]-12*at(b,k-1))/16
    expected=at(a,k-2)/((k-F(1,2))*(k+F(1,2)))
    assert term==expected
    if k==2:
        assert term==F(8,15)
# Ratio of resolved check term to A_F*P^2*h^2*log(r)/(M*r)
# with common factor zeta(3)/pi^5 removed
assert 32*F(2,2**3)==8
for j in range(1,50):
    tau=F(j+1,j)
    assert (tau-1)/tau==F(1,j+1)
print("U26a series, U25 normalization and U28 ratio passed")
~~~

## Staggering, transverse transport and finite positive-block reduction

Python 3 with rational arithmetic. The checks cover the tangent rearrangement and sampled rational inequalities, the simultaneous midpoint factor, the algebra eliminating the third derivative, and a rank-one instance of the trace minimization. They do not establish any limiting argument.

~~~python
from fractions import Fraction as F
from itertools import product
def D(z): return z*z-3+2/z
for i in range(1,30):
    z=F(i,7)
    assert D(z)==(z-1)**2*(1+2/z)
    v=F(i,30)
    assert v*(2-v)+(v+1)*(1-v)==1+2*v-2*v*v
    assert F(3,2)-(1+2*v-2*v*v)==2*(v-F(1,2))**2
    for j in range(1,2*i+1):
        x,y=z,F(j,7)
        if x>=F(1,2):
            c=F(2)
            left=(8*x*x+y*y)*(c+1-1/x)
            tangent=9*c+(16*c+9)*(1-1/x)+2*c*(1-1/y)
            assert left-tangent==c*(8*D(x)+D(y))+(8*x*x+y*y-9)*(1-1/x)
            assert left>=tangent
for U,T,V,J,Q in product([F(-2,3),F(0),F(7,5)],repeat=5):
    A2=2*U+2*Q
    H=3*U+2*T-V-A2
    assert 6*U+8*Q-4*J-2*V==10*U+8*T-6*V-4*J-4*H
# Positive block condensation, L = 1/2 + 1/3
for v in [F(-3,2),F(0),F(5,3)]:
    y=F(7,5)
    a,b=F(3,5)*y,F(2,5)*y
    assert 2*(a+v)**2+3*(b-v)**2==y*y/F(5,6)+5*v*v
print("U37-U39, A32-A34 and G37 identities passed")
~~~

## Chord bound, reaction coefficients and pressure-dependent histories

Run from the repository root with Python 3 and assertions enabled.

~~~sh
python verification/analytical_validation/chord_certificate.py
python verification/analytical_validation/contact_extension_checks.py
~~~

The standalone [chord certificate](../verification/analytical_validation/chord_certificate.py) uses fractions, integer square roots with denominator $10^{24}$, the alternating Machin expansion for $\pi$ and degree-34 positive hyperbolic series with twice the first omitted exponential majorant. Its inputs include the previous free stress bracket in [finite load bounds](../verification/analytical_validation/finite_load_bounds_results.txt) and rounded-up F11 limits. For the odd isolation use the existing [all-range screen](../verification/analytical_validation/all_range_screen_results.txt). The resulting lower integer bounds in units $10^{-9}$ for F13 are **14607** and **67791**. These refer to the normalized algebraic margin, not a stress increment.

The [identity checks](../verification/analytical_validation/contact_extension_checks.py) cover clipped staggered probabilities and second moments, the two-compliance split, Jensen factors, U47 tangent algebra, the chord square identity, count allocation, Coulomb projection histories and a geometric reaction tail. Both standalone checks passed. The earlier U37–U39, A32–A34 and G37 block was rerun and passed. No full finite-element calculation, optimization over trial contact patterns or empirical fit was used.

The additional U53–U55 blocks in the identity checks passed. The U53 tables use the first thirteen positive exponential terms to bound the cutoffs and fractions for both deficit estimates. The U54 checks set $\log 2$ to one after homogeneous scaling of $a,b$, and check the contact weights, potential inequalities on the three sites, phase extrema and U55 subtraction on rational test cases. The proof for all sites and all phases is in [§§11–12](FINITE_PITCH_CONTACT.md).

## Excluded-strip constant, stable inverse and transition inequalities

The new checks use standard Python with assertions enabled.

~~~sh
python verification/analytical_validation/stable_slope_certificate.py
python verification/analytical_validation/pitch_margin_certificate.py
python verification/analytical_validation/contact_extension_checks.py
~~~

- [Stable inverse](../verification/analytical_validation/stable_slope_certificate.py) passed F14–F17 and C21. The two squared margins in units of $10^{-25}$ had integer lower bounds 378024047109250 and 25105964275862003. The integer budget floors were 6035 and 769 N/mm. Direct off-diagonal responses in both orders were enclosed separately and the direct four-entry mean agreed with F16 within interval widths. The code does not average the responses to create reciprocity. The inputs include the earlier free-stress bracket and A1 as explained in F17.
- [Pitch certificate](../verification/analytical_validation/pitch_margin_certificate.py) passed U56 with 2150 closed boxes and proved the endpoint signs in U57 by rational bounds on logarithms and square roots. No evaluation of a trial grid of physical loads enters these proofs.
- [Identity checks](../verification/analytical_validation/contact_extension_checks.py) passed the A35 polynomial identity for the squared curvature integral modulo $a^3+3a^2-9a-3$ and enclosed $0.07223425316<c_5<0.07223425317$. G50 checks polar membership and orthogonality for rational examples of the cone projection. The preceding contact and history checks in the same file passed again.

The A38 block in the contact identity checks passed the triangular work and cubic jump factors and tested the two-ray affine support including zero on either side.

## F23, U60 and connected equal counts

Run from the repository root with Python 3 and assertions enabled. The first script uses mpmath 1.3.0 with 65-digit interval arithmetic. The other two use the standard library.

~~~sh
python verification/analytical_validation/positivity_joint_certificate.py
python verification/analytical_validation/pitch_margin_certificate.py
python verification/analytical_validation/connected_counts_check.py
~~~

The [load output](../verification/analytical_validation/positivity_joint_certificate_results.txt) reproduces 4104 and 3282 boxes for F22 and adds 7611 and 8761 boxes for F23. The minimum certified margins multiplied by ten to the fourteenth and rounded down are 98 and 9792 on the new strips. The [pitch check](../verification/analytical_validation/pitch_margin_certificate.py) reproduced the 2150-box U56 result and U57 signs, then passed 379 terminal rational boxes for U60. The [count checks](../verification/analytical_validation/connected_counts_check.py) passed for rational periods 1, 2 and 12, four list sizes and three quantile powers. They test the integer bookkeeping and transfer examples only.

## First-paper coefficient and interval checks

The same three Python commands above were rerun with assertions enabled. The [load certificate](../verification/analytical_validation/positivity_joint_certificate.py) reproduced F22–F23 and added 26669 and 22619 terminal boxes for F24. The [output](../verification/analytical_validation/positivity_joint_certificate_results.txt) gives the lower margins and budget floors. The calculation used mpmath 1.3.0 at 65 decimal digits. The [rational pitch certificate](../verification/analytical_validation/pitch_margin_certificate.py) retained the U56, U57 and U60 checks and completed U63 with 540 terminal boxes. A trial at $c=.07$ reached a depth guard, so no assertion is made from it. The [connected-count checks](../verification/analytical_validation/connected_counts_check.py) add exact arithmetic for a Schur elimination, two-component residue costs, parity and a metric where largest-remainder rounding is suboptimal. This metric is an algebra example, not a computed sheet compliance.

## F25–F31 directed checks

Run with Python 3 and mpmath, assertions enabled, from verification/analytical_validation. The original positivity_joint_certificate.py replay reproduced the F22–F24 endpoints, including 26669 and 22619 F24 boxes with respective margin floors 203 and 3457 in units of $10^{-14}$.

- [sparse_onset_certificate.py](../verification/analytical_validation/sparse_onset_certificate.py) gives $C^2$ about 377.724801256 and F28 cutoff increments about 0.00000532703861677 and 0.0000149587558274 MPa. The asserted smaller bounds are used in the article.
- [projected_chord_certificate.py](../verification/analytical_validation/projected_chord_certificate.py) covers 32 closed subintervals per extension. Of 3341 and 3067 terminal boxes, 96 and 64 were infeasible. The remaining boxes gave margin floors 3151 and 40904 in units of $10^{-14}$, with A9 stiffness floors 15637 and 1973 N/mm. See [F31](FINITE_LOAD_PLACEMENT.md) for the inequalities.

These are local checks using the inherited free-root bracket. No full regression or FE study was run.

## F32–F36 checks

Run with Python 3, mpmath and SymPy with assertions enabled. [Balanced rows](../verification/analytical_validation/balanced_rows_certificate.py) verifies the two algebraic branches with interval boxes of radius $10^{-18}$, the axial tests, the equal-count comparison and F35. The two strict Gram margins exceed 0.2824 and 0.0651 respectively. The [sparse check](../verification/analytical_validation/sparse_onset_certificate.py) reproduced $C^2<378$.

[Projected chord](../verification/analytical_validation/projected_chord_certificate.py) reproduced F31 and verified F36 over ten closed load subdivisions with 32 fixed segment intervals each. The terminal totals were 9675 and 8911, including 1074 and 704 infeasible boxes. The retained product margins times $10^{14}$ exceeded 2251 and 22802, respectively. The A9 floors were 17452 and 2169 N/mm. These are sufficient inequalities. No FE calculations or full regression were run.

## F37–F42, C26, D25–D26 and U65

Run with Python 3 and assertions enabled from the repository root.

```sh
python verification/analytical_validation/free_sites_certificate.py
python verification/analytical_validation/rigid_square_certificate.py
python verification/analytical_validation/pitch_margin_certificate.py
```

The first two scripts use only the standard library and the same free-stress bracket as F17. The first checks the algebraic roots by contraction in radius $10^{-15}$ boxes, the tilted squares and the full angular and height covers. It gives the following strict outward bounds.

| Quantity | Bound |
|---|---:|
| Near four-site cover, 12 boxes | $<1.03991$ |
| Corrected four-site cover, 10 boxes | $<1.04108$ |
| Five-site cover for median at least .045 and $k\ge.065$ | $<1.06513$ |
| Five-site cover for median at least zero and $k\ge.065$ | $<1.07151$ |

For F42 the exact polynomial forms are negative at increments .021014 and .015981 MPa. With the F36 lower thresholds, integer floors for necessary stiffness are 18163 and 2256 N/mm. The third script reproduces U56, U57, U60, U63 and U65 with respective subdivision counts 2150, a direct tangent check, 379, 540 and 918. D25–D26 are analytical estimates. None of the certificates tests whether area occurs at a particular terminal load.

## F43 and U66 replay

Run the existing free_sites_certificate.py and pitch_margin_certificate.py in verification/analytical_validation with assertions enabled. Both were replayed through their new final blocks. F43 uses the earlier free-load bracket. The smallest directed lower pivots among the six in each example exceed .001506 and .001375 respectively. The F26 comparisons passed at 4e-8 and 1.2e-7 MPa. The pitch run passed U56 (2150 boxes), U57 (tangents), U60 (379), U63 (540), U65 (918) and U66 (371). The U66 no-loss check also encloses the feasible part of a 100 by 200 rectangle partition. D27–D29 are analytical estimates.
