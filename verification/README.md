# Checking the analytical formulas

Run the repository regressions with Python, NumPy and pytest:

    python -B -m pytest -q -p no:cacheprovider verification

The public `green_matrix` and `boundary_force_response` functions use mm–N units by default. The first returns an unsymmetrized matrix and the second a vector. They accept positive strip dimensions, a nonzero signed longitudinal wave number, nonnegative compression and evaluation stations on the closed strip. The well-conditioned real-decay branch uses four homogeneous functions. Long waves, nonpositive squared decay rates or a poorly conditioned boundary matrix trigger the entire transfer formula. The historical wrong left-edge sign is available only on the fast branch for a regression.

For rigorous entry enclosures use the following from the repository root:

    from verification.green_enclosure import green_enclosure
    bounds = green_enclosure("1e-7", 0, [0, 75, 150], digits=35)
    lower, upper = bounds[0][1]

Each bound is an exact Python Fraction. Pass decimal strings or Fractions to specify input exactly. Optional sources give rectangular evaluation-by-source arrays. The bound on the radius of an entry is 10 to the power minus digits times the larger of one and the absolute midpoint in the chosen units. The power-series order is increased up to max_order. The method can raise UnresolvedGreenError at a pole, when the requested order is insufficient, or in the binary64 matrix wrapper when rounding cannot certify stable quadratic work. With explicit rational bounds a small self-equilibrated load can be tested before converting to float. A single unit-load inverse is undefined at zero wave number. [Strip formula, static limits and rounding proof](../docs/STRIP_RESOLVENT.md)

The periodic-design and finite-dimensional pair tests check selected algebraic consequences. The pair-bound regression now obtains its uniform constant from the two load endpoints. [Test record](TEST_RESULTS.md)

## Clustered observations and explicit certified mode

Use green_matrix(q, sigma, points, certified=True) to request rational entry enclosures before binary64 conversion, or green_enclosure directly when the conversion is refused. The normal fast path screens the observation spacing and quadratic-form conditioning in addition to the boundary matrix; that screen is heuristic and is not an interval certificate. A duplicate station is a genuine observation null direction; the certified wrapper reduces to unique stations before reconstructing repeated rows. The two new tests cover the clustered balanced load, refusal, agreement with the resolved decay branch and duplicate rows.

The four additional checks in test_mixed_order.py exercise the coupled mixed-power theorems. They use only NumPy and pytest. The finite alias series used for the checks is truncated, not an interval certificate. See [RECTANGULAR_MIXED](../docs/RECTANGULAR_MIXED.md) for the analytical results and their assumptions.

The new test_singular_designs.py adds seven small independent algebra/symbol checks. The disk Bessel integral comparison uses SciPy if installed (otherwise that single test is skipped); other new checks require only NumPy and pytest. No FE or full continuum solve is performed. The seven tests were run independently of the unchanged previous suite.

Five further small checks are in test_higher_order.py: mixed-shape count dilation, exact fractional compression, feasible fractional recovery (stable Schur evaluation), quadratic-exposure high-frequency transport, and retained-soft-mode visibility threshold. They require NumPy and pytest. They were run together with test_singular_designs.py (12 passes); no full FE or large discrete optimization was run.

Six further tests are in test_mechanical_realization.py, requiring mpmath and SciPy (skip if unavailable). They evaluate the exact reference first root and disk multiplier, parity and sufficient exposure radius, slope injectivity, full six-channel fixed-target disk transfer with two quadrature orders, fractional curvature in direct budget coordinates, and rectangular analytic Hessian. They were run together with test_singular_designs.py and test_higher_order.py (18 passed). The small transfer regression is not interval arithmetic, a shell FE run or an exhaustive discrete optimization.

The new test_inverse_mechanical.py contains two tests: closed scalar inverse transfer and fractional coefficient with two quadrature orders, and inverse derivative/Hessian/lever identities. test_mechanical_realization.py now uses the actual prestressed tangent symbol. Both require mpmath and SciPy. These and the two recent test files were run together (20 passes); no full FE or complete discrete optimization was performed.

Six new checks in test_fractional_detuning.py cover synthetic joint feasible recovery and slack sextic absorption, continuous detuning primal/dual scaling, full-transfer implicit stress derivative, flat compatible ceiling and origin invariance, full-width compatible boundary work/characteristic determinant, and constrained count KKT allocation. They require mpmath and SciPy (via test_inverse_mechanical). They were run with the four recent test files (26 passes). The synthetic detuning test varies the scalar demand with fixed compliance, not the entire physical stress family; the exact transfer derivative is tested separately.

Six further tests: test_inner_detuning.py (five checks of effective inner recovery, shifted oscillatory residue sum, unequal-centroid full transfer, fold work conjugacy, and full shifted-lap transfer) and test_compatible_enclosure.py (one exact rational determinant/root screen). compatible_enclosure.py uses only the standard library, integer outward rounding and explicit Taylor tails; it is not an FE solver. The six tests and 26 recent tests passed together. The 19 oldest tests were not rerun.


## Scalar unilateral-contact manuscript

See [analytical_validation/CERTIFIED.md](analytical_validation/CERTIFIED.md) for the directed-interval scripts, mathematical derivation, reproduction commands, full raw output and limitations. The earlier floating scripts and onset-first diagnostic are distinct from the new fixed-target certificates. Use Python without -O. No FE/physical validation.

[FINITE_STRIP.md](analytical_validation/FINITE_STRIP.md) describes the new conforming Hermite/Fourier solver, separate mesh/cutoff output, and twelve rational full-cone trial certificates. Run without -O. These are necessary instability bounds, not independently certified stable-side FE optima. No full shell/solid FE or experimental validation.


## Extended overlap verification

The [extended checks](analytical_validation/EXTENDED_CHECKS.md) include the phase-interpolation bound, independent arbitrary-offset bilateral residue test, second geometry, finite-space upper and lower budget tests, and independent real-space plate FE comparison.

The [finite-load continuation](../docs/FINITE_LOAD_PLACEMENT.md) includes four executed interval sufficient-range checks and two closed Rayleigh ceiling upper bounds. Run analytical_validation/finite_load_bounds.py without -O; it uses the previously certified J bounds and the analytic free-mode formula. This does not compute the actual first transition.

[ALL_LOAD_PLACEMENT.md](../docs/ALL_LOAD_PLACEMENT.md) records the derived exact budget-limit construction and the executed scalar interval screen and ceiling bounds; run analytical_validation/all_range_screen.py without -O. No full Gram-matrix sequence or actual transition solve was executed.

[EDGE_CLEARANCE_TRANSITION.md](../docs/EDGE_CLEARANCE_TRANSITION.md) records the strict singular-clearance counterexample and executed interval checks. Run analytical_validation/edge_clearance_transition.py without -O. It bounds a compatible subspace, constructs a full-domain admissible trial and a feasible trimmed area competitor; it does not solve the full contact branch or actual positive-clearance ceiling.

[SINGULAR_CLEARANCE_LAW.md](../docs/SINGULAR_CLEARANCE_LAW.md) gives the sharp singular limit proof and executed interval coefficient bounds. Run analytical_validation/slope_limit.py without -O; it computes the analytical two-slope bilateral Schur matrix and unilateral trial lower endpoint. It does not solve the limiting pressure or the finite-clearance transition.

## Finite rectangular panel Green continuation

Run `python verification/finite_panel_series_checks.py` with SymPy and assertions enabled for five exact small checks of reflection, redundant frame identity, residual identity, pole border and cutoff. [G395–G400](../docs/GENERAL_NORMAL_SHEAR_SATURATION.md) derives the nonperiodic Green series and residual enclosures; these checks are not a physical Green evaluation, proof audit or full regression.

## Contact-dependent hardening continuation

Run `python verification/hardening_modulus_checks.py` with SymPy and assertions enabled for the small exact anisotropic sandwich, power-cone stationary/deficit and linear-envelope checks. G401–G406 proofs are in [the normal–shear note](../docs/GENERAL_NORMAL_SHEAR_SATURATION.md). No continuum contact or physical Green evaluation is implied.

## Physical point-contact repair continuation

Run `python verification/point_contact_repair_checks.py` with SymPy and assertions enabled for weighted gap algebra, preserved mean and gap, cutoff endpoints, logarithmic integral and shear square completion. [G407–G411](../docs/GENERAL_NORMAL_SHEAR_SATURATION.md) contains the actual analytic estimates; these small tests do not verify the functional estimates or compute physical rates.

## Whole-field contraction and shear relaxation

Run `python verification/continuum_contact_hardening_checks.py` with SymPy and assertions enabled for the cutoff, convex energy identity, angular Hessian algebra and finite shear elimination/reaction checks. These were executed in the development session. [G412–G416](../docs/GENERAL_NORMAL_SHEAR_SATURATION.md) contains the functional proofs; the script does not independently validate them or evaluate a physical normal rate.

## Critical-field energy decay continuation

Run `python verification/critical_field_decay_checks.py` with SymPy and assertions enabled for the small exact exponent transfer, slip exponent, recurrence sums and two-dimensional bending scaling checks executed during development. [G417–G420](../docs/GENERAL_NORMAL_SHEAR_SATURATION.md) contains the functional proofs; the script neither validates them independently nor evaluates the physical constants.

## Pressure and reaction-rate continuation

Run `python verification/pressure_reaction_rate_checks.py` with SymPy and assertions enabled for weighted directional quotient, signed balance, power derivative and exact scalar cone example. These checks were executed during development. [G421–G425](../docs/GENERAL_NORMAL_SHEAR_SATURATION.md) contains the functional proofs; no physical pressure evaluation or independent continuum proof audit is implied.

## Local Green and joint selection continuation

Run `python verification/green_joint_checks.py` with SymPy and assertions enabled for the small exact biharmonic flux/sign, resolvent error and competing-branch envelope checks executed during development. [G426–G429](../docs/GENERAL_NORMAL_SHEAR_SATURATION.md) gives the analytic proofs; no physical pressure or rate evaluation is implied.

## Mechanical crack-contact continuation

Run `python verification/crack_contact_checks.py` with SymPy and assertions enabled for the small exact angular solution, pressure jump, bending and bump integrals, Green Gram, scaling, explicit bound algebra and pressure-tail optimization checks executed during development. [G430–G433](../docs/GENERAL_NORMAL_SHEAR_SATURATION.md) gives the analytic proofs. This does not evaluate the sharp local coefficient or independently validate any global buckling model.

## G492–G496 vector-pressure identities

Run from repository root: `python verification/vector_pressure_checks.py` (SymPy, assertions enabled). Checks the radial algebra, extremum identity, a rational strict coupling example and the cone-force square/atom defect. Does not solve contact equilibrium or verify individual pressure finiteness.

## G497–G501 inverse saturation identities

Run from repository root: `python verification/saturation_inverse_checks.py` (SymPy, assertions enabled). Checks exponent identities, anisotropic Euler work, exact stationary release, positive elasticity and hard normal/shear residual. No continuum contact or full regression is performed.

## G502–G506 contact-resolution identities

Run from repository root: `python verification/contact_resolution_checks.py` (SymPy, assertions enabled). Checks the exact radial Hessian work, its scaling, the stiffness-relaxation Young square, cap and relative exponents, and affine reproduction. It does not solve contact equilibrium, establish a numerical mesh error constant, or run FE/full regression.

## G507–G511 primal-polar certificates

Run `python verification/dual_cover_checks.py` (SymPy, assertions enabled). Checks the exact residual square, halfspace formula, Woodbury inversion with redundant ports, hard force suppression, relative index margin and nonclosed polar sum example coefficient. This is not a continuum solver or an independent proof of the finite-cover hypotheses.

## G512–G516 constructive-cover identities

Run `python verification/constructive_cover_checks.py` (SymPy, assertions enabled). Checks ordered objective changes, quadratic tolerance, scale rounding, redundant active-set Gram, nested projection identity and explicit scalar level nodes. Does not solve actual continuum contact, evaluate a driven cap or certify a physical specimen.

## G517–G521 driven-cap identities

Run `python verification/driven_cap_checks.py` (SymPy, assertions enabled). Checks scalar dual coefficient, reciprocal power transforms, two-channel shear square, exact coupled-cone transition and log-coverage roots. Not a continuum contact solver, numerical complexity benchmark or physical validation.

## G522–G527 physical-cap and load-bridge identities

Run `python verification/physical_cap_bridge_checks.py` (SymPy, assertions enabled). Checks Young absorption, normal scalar optimum/exponent, reciprocal force-radius coefficient, and exact two-block index and physical load selection. Not a continuum contact solver, numerical physical specimen evaluation or independent proof of the local repair hypotheses.

## G528–G532 critical-projection checks

Run `python verification/critical_projection_checks.py` (SymPy, assertions enabled). Checks exact scalar critical-forcing sandwich, redundant orthant multiplier minimum, radial maximum formula and numerical evaluation of the unique scalar root. No continuum contact solve, pressure-finiteness verification or physical benchmark.

## G533–G536 pressure-tail equivalence checks

Run `python verification/pressure_tail_equivalence_checks.py` (SymPy). Checks exact radial bump bending energy, pressure layer integral, Young squares, rate exponents and scalar trial maximum. Does not solve the continuum contact problem or determine the actual reference pressure tail.

## G537–G540 truncated-pressure identities

Run `python verification/truncated_pressure_checks.py` (SymPy, assertions enabled). Checks exact square completion, redundant orthant projection, coupled quadratic trial maximum and logarithmically shifted scale limits. Not a continuum solve or proof of pressure occurrence/profile convergence.

## G541–G544 power-cell identities

Run `python verification/power_cell_checks.py` (SymPy, assertions enabled). Checks radial biharmonic equation, free-circle trace and jump, point coefficient balance, derivative sign formula and exact energy/dilation identities. Does not compute the unrestricted cell or independently validate continuum recovery or reference blow-up hypotheses.
