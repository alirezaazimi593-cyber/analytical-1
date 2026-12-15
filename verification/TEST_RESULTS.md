# Regression evidence

The independent audit supplied by the researcher reports **11/11** tests passing together on revision `f583bff`, in 0.18 s in that environment. Six exercised the free-strip reference, three the periodic design and target multiplicity, and two the reduced pair and geometric-kernel bounds. This is a historical reviewer result.

The revised suite was executed locally under Python 3.14 with NumPy and pytest. **13 tests passed**. Run:

    python -B -m pytest -q -p no:cacheprovider verification

| Component | Checks |
|---|---|
| Free strip (8) | Reflection, reciprocity, independent boundary-force solve on the decay branch, stable quadratic work, historical endpoint defect, continuity, principal symbols, repeated root, input validation, certified balanced-load work at long wavelength, binary64 refusal, oscillatory roots and a known pole |
| Periodic design (3) | Arbitrary-node geometric kernel, shifted-carrier aliases and target multiplicity |
| Two-mechanism tests (2) | Error enclosure on finite-dimensional pencils and a geometric kernel with asymmetric weights in frequency |

The long-wave and pole regressions exercise a rational enclosure of an analytical formula. They do not compute a new structural buckling benchmark. The proof of the sharp free-placement coefficient and the global contact-minimum results are in the research documents. No FE, physical calibration, four-angle interval run or experiment was performed in this revision.

## Second-audit regression (7e27e3e)

All five Python files were transferred from the GitHub connector and their Git blob SHA values verified locally:
- green_enclosure.py: 01d4c55aeb5c122b49d9511dc95c1659f65f2be4
- green_reference.py: 39e72307e32e3af2c1e658d46075d43ec6ea217c
- test_green_reference.py: b34f5634b86bdf6f613e463f7651029b04e14734
- test_periodic_design.py: 9507230a0026356cb2a49643459f005a43affadd
- test_two_mechanism_numeric.py: fea097b8798a2118c08c67c5ddad4fafbb9c747d

Executed OPENBLAS_NUM_THREADS=1 python -B -m pytest -q -p no:cacheprovider verification. Result: **15 passed in 0.31s** (10 strip, 3 design and 2 pair checks). This is a small regression run, not a complete continuum or FE benchmark. The clustered example gives certified positive work ~1.0785185247381519e-20, interval width ~7.458588570854772e-56; both matrix paths correctly refuse conversion. The certified and fast resolved .04/mm examples agree to absolute max difference 2.7755575615628914e-17 in the tested entries. No four-angle numerical certificate, full FE or experiment was run.

## Coupled mixed-order continuation

The six Python files (five unchanged prior sources plus test_mixed_order.py) were checked locally. The five previous Git blob hashes match the list above; the new regression file has Git blob SHA b425dd87f86da00e52279d5d0dff0feb5bc525aa. Command: OPENBLAS_NUM_THREADS=1 python -B -m pytest -q -p no:cacheprovider verification. **19 passed in 0.31s.** The four new tests exercise (i) pure-fast active force with non-diagonal H and genuinely coupled principal symbol, (ii) exact redundant carrier work defect, (iii) minimax allocation and the failure of an unqualified matrix Mellin minorant, and (iv) sign-odd mixed-tail crossover. In (iv) the limiting scaled loss is 4.9699141116302865 and the 4000-alias approximations for N=32,128,512 are 4.687668117466607, 4.8855972223598965, 4.947955131282937. No continuum structure, FE or experiment was run. The analytical proof and its assumptions are in RECTANGULAR_MIXED §§4–9; the regressions do not replace it.

## Third continuation: independent new tests

New file verification/test_singular_designs.py, Git blob SHA e52d69f6e75e731637b8e307fbae1147fdc5420b, matched the locally executed source. Command: OPENBLAS_NUM_THREADS=1 python -B -m pytest -q -p no:cacheprovider /tmp/analytical_checks/test_singular_designs.py. **7 passed in 0.85s** (NumPy 2.3.5, SciPy 1.17.0). Tests: boundary-budget derivative, curvature-induced scale, off-row tangent correction, closing carrier cluster radical, Hamiltonian work preservation including eccentric map, nonparallel projector rank, and Bessel alias series vs nonoverlap closed disk formula. The previous six Python sources are unchanged; the previous 19-pass result remains historical and was not rerun here. Hence the repository has 26 collected tests by file count, not a newly executed 26-pass full-suite result. The Bessel quadrature uses 64 aliases and floating-point tolerances, not directed rounding. No four-angle numerical endpoint enclosure, FE or experiment was run.

## Fourth continuation: five new regressions

The exact locally run test_higher_order.py Git blob SHA is cc4e75b8c3a833858f204b86e2669d9ec9433d75. The previously run test_singular_designs.py SHA e52d69f6e75e731637b8e307fbae1147fdc5420b also matched. Command: OPENBLAS_NUM_THREADS=1 python -B -m pytest -q -p no:cacheprovider /tmp/analytical_checks/test_singular_designs.py /tmp/higher_order_checks/test_higher_order.py. **12 passed in 0.79s**. Five new tests plus seven previously executed tests. The new recovery test initially failed at N=256 and 1024 because the selected asymptotic margin did not dominate the finite fast alias; stable Schur computations confirmed positivity for the final tested N=4096,16384,65536. This is a finite effective-matrix example, not a large physical simulation. Its scaled values are documented in BENCHMARKS. The six oldest Python files are unchanged and their 19-pass result is historical; they were not rerun. There are now 31 tests in the repository by prior and new test counts, not a newly run 31-pass suite.

## Fifth continuation: six new mechanical and derivative regressions

New test_mechanical_realization.py Git blob SHA 84eceb0cbb1b8c5f899552d927d86263cadff34b; exact local source hash matched the committed blob. The two rerun previous test files retained SHA e52d69f6e75e731637b8e307fbae1147fdc5420b and cc4e75b8c3a833858f204b86e2669d9ec9433d75. Command: OPENBLAS_NUM_THREADS=1 python -B -m pytest -q -p no:cacheprovider /tmp/physical_realization/test_mechanical_realization.py /tmp/analytical_checks/test_singular_designs.py /tmp/higher_order_checks/test_higher_order.py. **18 passed in 2.12s** (mpmath 1.3.0, SciPy 1.17.0, NumPy 2.3.5). The four initial new tests included a first-run failure only from ordering an mpc with exactly zero imaginary part against zero. This was corrected by checking the imaginary part and then comparing the real part; two derivative tests were added afterward. At fixed d=10^-9 MPa the full transfer and negative pole subtraction use 60 decimal digits; Gauss nodes are binary64 for the bounded particular triangle only. The two quadrature orders, raw reciprocity and positive-work numerical diagnostic pass. No directed rounding and no FE. The oldest six Python sources remain unchanged and their historical 19-pass record was not rerun. The repository now has 37 tests by recorded counts, not a newly executed 37-pass full suite.

## Sixth continuation: inverse continuum and symbol correction

New verification/test_inverse_mechanical.py blob SHA ce587fa047d670dc5b4b8a15f3bc0289172adcd9; corrected verification/test_mechanical_realization.py SHA 19375ba6c55aaca1c150c89f726aef7ffac4a731. Both matched the locally executed files. Command: OPENBLAS_NUM_THREADS=1 python -B -m pytest -q -p no:cacheprovider /tmp/physical_realization/test_mechanical_realization.py /tmp/analytical_checks/test_singular_designs.py /tmp/higher_order_checks/test_higher_order.py /tmp/inverse_mechanical/test_inverse_mechanical.py. **20 passed in 5.54s** (two new and eighteen recent). The new inverse model uses 48-digit arithmetic, 12/24 Gauss nodes and exact homogeneous disk multiplier, and compares the corrected axial arctangent integral to direct quadrature. Oldest 19 tests were not rerun; total by recorded counts now 39, not a newly executed 39-pass suite. No FE or interval certificate. The previous mechanical test blob and C4 are historical; the corrected C4 uses translational membrane prestress in the principal symbol.

## Seventh continuation: six detuning and compatible-ceiling regressions

New verification/test_fractional_detuning.py Git blob SHA dca919417141df3af9076e0c9b0e4523ed88435f; local hash matched. Previous four test sources retained their verified hashes ce587fa047d670dc5b4b8a15f3bc0289172adcd9, 19375ba6c55aaca1c150c89f726aef7ffac4a731, e52d69f6e75e731637b8e307fbae1147fdc5420b, cc4e75b8c3a833858f204b86e2669d9ec9433d75. Command: OPENBLAS_NUM_THREADS=1 python -B -m pytest -q -p no:cacheprovider /tmp/inverse_mechanical/test_fractional_detuning.py /tmp/inverse_mechanical/test_inverse_mechanical.py /tmp/physical_realization/test_mechanical_realization.py /tmp/analytical_checks/test_singular_designs.py /tmp/higher_order_checks/test_higher_order.py. **26 passed in 8.24s** (six new, twenty recent). The initial joint recovery test failed at N=4096 with a small .1 charged-diagonal margin; the final margin 3 restores finite-matrix positivity, and the comparison includes its cost 9. This does not change the limiting analytical coefficient, where the margin tends to zero after the count limit. Synthetic effective constraints keep the scalar slow compliance fixed for algebraic verification; the actual stress derivative is computed with the full transfer separately. Oldest 19 tests were not rerun; total by recorded counts now 45, not a newly executed 45-pass suite. No FE, interval certificate, or full discrete optimization.

## Eighth continuation: six new regressions and directed rational certificate

New local/Git blob hashes: verification/test_inner_detuning.py b09e270d197569f0022434ad28948ff41afe989b; verification/compatible_enclosure.py 657d208eae124336fb125d3fcecc7fd69a44906b; verification/test_compatible_enclosure.py 33337aab94fae6f5e5c198c7e2db02b3ebc43860. The five rerun test files match their existing Git blobs dca919417141df3af9076e0c9b0e4523ed88435f, ce587fa047d670dc5b4b8a15f3bc0289172adcd9, 19375ba6c55aaca1c150c89f726aef7ffac4a731, e52d69f6e75e731637b8e307fbae1147fdc5420b and cc4e75b8c3a833858f204b86e2669d9ec9433d75. Command: OPENBLAS_NUM_THREADS=1 PYTHONPATH=/tmp/inverse_mechanical:/tmp/inner_boundary:/tmp/compatible_cert python -B -m pytest -q -p no:cacheprovider /tmp/compatible_cert/test_compatible_enclosure.py /tmp/inner_boundary/test_inner_detuning.py /tmp/inverse_mechanical/test_fractional_detuning.py /tmp/inverse_mechanical/test_inverse_mechanical.py /tmp/physical_realization/test_mechanical_realization.py /tmp/analytical_checks/test_singular_designs.py /tmp/higher_order_checks/test_higher_order.py. **32 passed in 10.03s**. Six new and 26 recent; total recorded tests now 51, oldest 19 not rerun. No failed new regression in this execution. The rational determinant certificate signs are checked exactly, interval widths <5.13e-55; the full-width numerical Rayleigh diagnostic uses Gauss quadrature. No full FE or experiments.


## Scalar contact directed-interval runs

Executed six certified_contact.py commands (four target increments, eight fixed-target aligned-grid counts, three groups) and one bilateral_comparison.py command. All sign/positivity assertions passed in the final runs. See [commands and raw log inventory](analytical_validation/CERTIFIED.md). An earlier combined run was stopped by the runtime limit; the bounded-polynomial implementation and grouped runs completed. The earlier 51-test suite was not rerun. No FE or physical experiment.

## Independent scalar-contact finite-strip continuation

Three joint refinement commands, seven separate mesh/cutoff configurations, and twelve directed rational admissible trial checks completed, with raw refinement/certificate logs and commands in verification/analytical_validation/FINITE_STRIP.md. Source blobs ec51c0a6700441cee6262dec809ce37f9465bbc9 (finite_strip.py) and 4e4f78d46c057edd6111edecb1d6f595a7fb4388 (certify_strip_trial.py) match local executed files. All twelve accepted trial certificates passed strict negative energy and three positive cone margins. This is not a new pytest suite: older 51 tests were not rerun. A preliminary unconditioned nodal calculation was inaccurate; corrected curvature coordinates were executed. Fine trial run timed out after five cases; final N=1024 case completed separately. The finite-strip computations do not prove the stable side or high-count excess to the continuum interval precision. No FE shell/solid or physical experiment.


## Extended overlap verification

The original 51 tests passed. Both additional overlap-field regressions passed. Seven directed continuum jobs reproduced the archived text outputs. The six coarse and six fine polynomial trial certificates were independently regenerated with strictly negative energy and positive cone margins. Last-place differences in trial budgets are possible because the field finder uses floating point. Full commands and extensions are in [EXTENDED_CHECKS](analytical_validation/EXTENDED_CHECKS.md).

## Homogeneous contact-tip continuation (G434–G438)

Executed python verification/contact_tip_classification_checks.py (SymPy) on the same script contents added in this revision. Output: contact-tip determinant, seam, jump, scaling and reaction identities: PASS. The checks are exact symbolic algebra, not a numerical solution of the free-edge reference or a proof of global blow-up existence. No full regression suite, FE or experiment was run.

## General force-certificate continuation (G439–G443)

Executed python general_force_certificate_checks.py with SymPy on the exact script added in this revision (Git blob SHA a13649f73d7f77a61891ace6c68d917ca708a359). Output: force duality, load/index, exponent conversion, moving-layout obstruction: PASS. Checks cover two coupled-port complementarity cases, an exact bilateral load and index, the rational exponent identities and the moving-port counterexample. These are not continuum proof verification or a physical benchmark. No full regression, FE or experiments.

## Joint transport-budget continuation (G444–G448)

Executed python /tmp/transport_budget_checks.py with SymPy, on exactly the contents of verification/transport_budget_checks.py (Git blob SHA 005bd5ce100aeaead2fd02e0381213404cb43d72). Initial symbolic assertion for a positive-base power identity failed to simplify; after applying positive-base power denesting the final output was: transport square, scalar balance, mixed budget, Fourier integral: PASS. Checks are algebra only, not a continuum proof audit or physical benchmark. No full regression, FE or experiment.

## Ceiling-count continuation (G449–G454)

Executed python /tmp/ceiling_checks.py with SymPy on exactly the script contents added as verification/ceiling_count_checks.py (Git blob SHA d9b4c67cae56c86a3078162a2e739db170b348af). The initial direct integral-to-Bessel simplification assertion failed to simplify; replaced by exact substitution and Bessel differential identities. Final output: Bessel kernel, scalar relaxation, allocation, packing and variance identities: PASS. No complete regression, FE, physical benchmark or independent continuum audit. These checks are algebraic only; the integral representation and all continuum arguments are proved separately in the text.

## Anisotropic contact pencil (G455–G460)

Executed `verification/anisotropic_contact_pencil.py` with SymPy. PASS: orthotropic quartic expansion; positive Hessian-coordinate tensor; one-ray boundary moments; third-normal jump and reaction coefficient 9/8; exact positivity identity for the complex-power profile; compensated bump trace integral -64/21; anisotropic bump energy 160π/3; two-plate graph Schur complement; blow-up scaling exponents. These are symbolic/algebraic checks only. No FE, experiment, full regression or independent continuum audit.

## Matrix one-ray contact theorem (G461–G466)

Executed python /tmp/vector_tip_checks.py with SymPy; exact Git blob 0080151376b6696b52dd5b40949db6967351a7c7. Output: Hessian incompatibility, repeated-root projector, line compliance, coupled reactions, monodromy and weighted rigid elimination: PASS. Tests are symbolic identities, not an independent continuum proof or global reference benchmark. No full regression, FE or experiments.

## Angular measure and opposite-ray contact (G467–G472)

Executed python /tmp/multiray_tip_checks.py with SymPy; Git blob f768aa8e09cf5eee3f2e75b5a4e4f03fb7ba6b84. Output: periodic kernel, jump, positive gap, chain correlation, compensation, scaling and lift: PASS. Checks are exact symbolic identities, not an independent continuum proof, actual global eigenfield validation or complete regression. No FE or experiments.

## Plate-chain and matching global power checks (G473–G477)

Executed python /tmp/chain_global_checks.py with SymPy; Git blob bf434dd79c06fa9bb57dd1b45732e104503146be. Output: angular derivative, chain recurrence, two-color positivity and global absorption identities: PASS. Preliminary numerical fallback for sample chain sizes was removed; final checks are exact for m=2,3,4,6 and symbolic for the general sine recurrence and scaling/absorption. These checks do not prove the continuum arguments or validate actual hard-field hypotheses. No full regression, FE or experiments.

## Pressure-tail and local replacement checks (G478–G482)

Executed python /tmp/pressure_replacement_checks.py with SymPy; Git blob e8fa79e0c10738439893fdd356a2a7e40a99d322. Output: target shear Schur, fundamental normalization, dyadic and pressure-rate identities: PASS. Checks are symbolic algebra/normalization identities, not an independent proof of distributional/continuum estimates, validation of actual hard replacement tails, or full regression. No FE or experiments.

## Mixed principal and finite-pressure checks (G483–G486)

Executed python /tmp/mixed_pressure_checks.py with SymPy; Git blob 859a2889a0d18350831648fa5b1d5739af5a2f1d. Output: mixed Schur, log normalization, cone force, mode competition and pressure scaling: PASS. These checks cover exact algebraic identities and illustrative finite examples, not independent validation of the continuum regularity or no-concentration hypotheses. No full regression, FE or experiments.

## Radial pressure and force convergence checks (G487–G491)

Executed python /tmp/radial_pressure_checks.py with SymPy; Git blob 9067bef2b558b415e15828ce5685aaaee67a87a3. Output: radial logarithmic defect, contraction constant, Fourier cancellation and force square: PASS. Initial log simplification and structural comparison assertions failed; corrected exact positive-variable and expanded-difference identities passed without numerical fallback. Tests cover algebra, not independent continuum proof validation or actual pressure finiteness. No FE, full regression or experiments.
