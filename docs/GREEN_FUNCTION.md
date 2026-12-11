# Green-function defect report and correction

## Identification
Previous audit of original Paper 1 benchmark.py found the G_high branch returned nearly zero for a force exactly at the local left free edge y=z=0; the right free edge y=z=b responded correctly. This is a one-sided derivative convention error, not a failure of Kirchhoff–Love theory. Original code is not currently recovered; the patch is recorded, not silently applied to an absent file.

For $0<z<b$, $L_qG=\delta_z$, $G,G',G''$ continuous and $G'''(z^+)-G'''(z^-)=1/D$. Define $\mathcal S(W)=D[W'''-(2-\nu)q^2 W']$. Integration by parts gives a unit boundary force at y=0 via S(0+)=+1, and at y=b via S(b−)=−1, with moment zero and other edge unloaded. The response in the open interior satisfies the homogeneous differential equation for a boundary force.

The infinite-line kernel
$$ G_\infty(y,z)=\frac{e^{-r_-|y-z|}/(2r_-)-e^{-r_+|y-z|}/(2r_+)}{D(r_+^2-r_-^2)} $$
plus four homogeneous functions enforces free-edge conditions for an interior source. For a source tending to left edge, the boundary evaluation y=0 has y−z<0 up to the limit: choose the **left** limit of G∞ derivatives there. At right edge choose right limit. These are limits of the infinite-line kernel used in the correction, NOT the physical interior derivative of the final solution.

## Minimal historical patch
Old: sg = 1 if d >= 0 else -1, d = y-z.
Proposed for the old zero-based domain: sg = 1 if (d > 0 or (d == 0 and z != 0)) else -1.
This fixes the left-edge equality in the specific algorithm; not a general coordinate-independent API. For a general implementation request an explicit one-sided derivative at equality: left boundary correction uses side=-1, right uses side=+1. At derivative order ≤2 the value is continuous; the third derivative needs the one-sided limit. Do not use an indiscriminate floating-point tolerance to snap interior loads to edges.
A robust alternative is direct homogeneous BVP with nonhomogeneous boundary shear for edge forces. Compare both methods. Never symmetrize before checking reciprocity.

## Reported prior numerical evidence (not new execution here)
For b=150, t=1.5, E=200000, ν=.3, σ=1.51:
| q (1/mm) | left old | left corrected | right |
|---|---:|---:|---:|
| .04 | -7.016e-17 | .221995887514 | .221995887514 |
| .08 | 7.016e-18 | .027453030550 | .027453030550 |
| 1 | 1.042e-19 | .000014007048 | .000014007048 |

At q=.04, G(1e-6,1e-6)=.221995876041; old endpoint discontinuity is artificial. Prior unsymmetrized reciprocity error ~.222 before and ~1.1e-16 after patch. Analytic free-edge/interior single-plate high-q ratio =8/[(1−ν)(3+ν)]≈3.4632. Corrected edge response tends to the half-plane value $2/[D(1-\nu)(3+\nu)|q|^3]$.

## Impact by calculation
- Free plate eigenvalue and interior original screw positions 135/145 mm global (local 135/145 and 5/15): this defect not triggered.
- Limit rows at overlap boundaries 130 and 150 mm: one is a local left edge on plate 2. Direct calculations with old G_high may break reflection, underestimate compliance and misallocate stiffness.
- The theoretical H_I, H_F and c_F derive independently; they are not invalidated. If a free-edge contribution is deleted, relative symbol changes from c_F≈.5579004 to 1/8, about 77.6% underprediction of this local compliance, not a demonstrated 77.6% error in the global coefficient.
- For scalar Λ_eff=(Λ^-1+R_alias)^-1, underpredicted R overpredicts effective stiffness and can underestimate needed connector budget. Matrix errors have no general sign absent a Loewner comparison.
- Contact reactions act exactly on overlap edges even with internal connectors. Stage 54 J coefficients used right-edge/reflection symmetry and explicit one-sided limits; numbers reproduced previously. Recompute directly for both plates once original code is recovered.
- Contact width $W\sim_{\log}Le^{-C/d}$, C∝1/c_F. A coefficient error ΔC affects leading width ratio by exp(−ΔC/d); may be enormous.
- Multi-component orientation: reflection y→b−y with correct transformations of vector components must leave physical response/spectrum unchanged. A wrongly selected derivative limit may introduce artificial asymmetry or incorrect modal coupling.

## Regression requirements
Test both branches of original code when recovered, both boundary-force cases and interior cases, raw reciprocity, reflection, near-edge continuity, high-q symbols, energy positivity ONLY in stable regimes, characteristic pole handling, low/high switch and independent boundary-load BVP. Test coordinate reversal for real folded assemblies. Do not claim original code fixed until the actual repository/file is available and patched. The historical decay branch is an independent reference, not the missing original solver. Subsequent rational transfer additions extend its domain to nonzero long waves and oscillatory roots, subject to pole resolution.

## Coalescing decays at zero compressive stress

For $q\ne0$, $d=|q||y-z|$, $\chi=\sqrt{\sigma t/D}/|q|$, let $a=\sqrt{1-\chi}, c=\sqrt{1+\chi}$. When $\sigma$ vanishes the two decays coincide. Substituting them directly in the simple-root Green expression divides zero by zero. Even with positive stress, rounding can produce the same two roots. Instead compute $\delta=2\chi/(a+c)$. Replace the second homogeneous exponential on each side by the divided difference
$$
 (e^{-ad}-e^{-cd})/\delta=e^{-ad}[-\operatorname{expm1}(-\delta d)]/\delta
 \ \longrightarrow\ d e^{-d}.
$$
For derivatives split $(a^n-c^n)/\delta$ analytically before evaluating exponential differences. For $n\ge1$ this quotient is $-\sum_{j=0}^{n-1}c^{n-1-j}a^j$; for $n=-1$ it is $1/(ac)$. The infinite-line kernel in units $1/(D|q|^3)$ becomes $(1+d)e^{-d}/4$ at $\chi=0$, and its dimensionless third-derivative jump is one. The independent strip evaluator now uses this continuation for $0\le\chi<1$, with the same edge shear convention on both branches. It requires a nonsingular boundary matrix; evaluations close to a spectral pole or in a nearly rigid long-wave regime can be ill-conditioned.

## Long-wave and general-root correction after the independent audit

The audit of f583bff found spurious negative eigenvalues at zero stress for q=1e-7 and 1e-8 per mm on stations 0, 75 and 150 mm. The repeated-root decay basis fixes a different cancellation and cannot by itself resolve the affine soft modes. The current fallback uses rational bounds for the closed-form transfer matrix and explicitly checks loss of stable modes on binary64 conversion. The enclosure API handles oscillatory transverse solutions and exposes a determinant test. [Derivation and bounds](STRIP_RESOLVENT.md) · [Evaluator](../verification/green_enclosure.py)

## Clustered-station correction

Even a moderately conditioned boundary matrix can produce a dense sampled compliance with unresolved tiny work on balanced forces when stations coalesce. The new fast-path guard uses minimum station spacing and the interpolation-energy lower bound from STRIP_RESOLVENT, plus a Cholesky diagnostic of the symmetric quadratic form. It does not symmetrize the returned entries or certify a floating-point error by itself. If the guard is inconclusive the rational entry enclosure is used; certified=True requests it directly. The binary64 conversion rejects the sample when its rigorous sufficient positive-work condition fails. Use green_enclosure for exact rational work on such loads.
