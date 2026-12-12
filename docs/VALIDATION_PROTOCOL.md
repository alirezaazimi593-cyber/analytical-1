# Verification protocol and unresolved source inputs

## Separate the three mechanical experiments

1. Co-located two periodic overlapping strips: width 150 mm each, overlap 20 mm, t=1.5 mm, L=1000 mm, E=200000 MPa, nu=.3. Free longitudinal edges, fixed axial prestress, scalar opening springs strictly internal. The idealized scalar model excludes membrane/shear transfer and the parallel-axis increment.
2. Periodic four-angle compatible model of STAGES_24_28: co-located and separated-mid-surface versions require different membrane/bending/rotary geometric work and exact eccentric displacement/force maps. Do not use a two-strip load or the clamped-cover theorem as its certificate.
3. Clamped folded four-piece isolation example of TWO_MECHANISMS: a different admissible space and end conditions. Its analytical pair isolation is not a four-angle continuum numerical certificate.

## Four-angle certificate input and acceptance

Before a new numerical claim, recover the exact wall lengths/orientation, thickness/material, period, reference axial stress and its geometric-work terms, 8-state unloaded and prestressed wall matrices, eccentric and corner compatibility maps (including inverse-transpose work transport), sector convention and all high-harmonic screening constants. Record the original source or clearly specify a new benchmark. Existing historical summaries do not uniquely determine all these inputs. A search of accessible resources did not recover the original interval program or complete facet data. No substitute four-channel box is used.

For each retained m and chi in {1,-1,i,-i}, evaluate the unloaded trace kernels and the moment enclosures in SPECTRAL_CERTIFICATES and THREE_EXTENSIONS. Supply the lower and upper load bounds, positive spectral/trace-class assumptions, arithmetic tolerances, and the excluded-harmonic lower bound. For the historical co-located interval (65.34439913,65.34439914) MPa and separated interval (92.994687,92.994688) MPa, require upper bounds below the high endpoint in at least one retained sector, lower bounds above the low endpoint in every retained sector, and a certified high-mode screen above the low endpoint. If a denominator interval contains zero, refine or report unresolved. No such endpoint table exists yet; neither historical decimal interval is upgraded.

## Physical validation (not run)

The analytical conclusions are statements about the specified conservative elastic model. An independent shell model should first match that mathematical model before adding physical complexity:
- Use periodic constraints with the same prestress and free edges; compare the unloaded free load and the co-located full-compatibility and rigid-line limits. Verify geometric energy normalization, phase multiplicity, affine modes and reflection before comparing finite connectors.
- Use the same spring work (normal scalar first, then independently calibrated vector footprint). Compare two internal rows with three distinct phases per row, a deliberately rank-deficient single row, and unequal weights/staggered locations at the same total budget. Report errors in the load increment, not just total load.
- At fixed target and fixed clearance, increase N and compare N^3(K_N-K_*) against the analytical coefficient, with uncertainty in the optimization and discretization reported separately. Do not fit a slope and call it proof of global optimality. The fixed target must lie within a verified onset regime.
- For unilateral contact use an initially touching frictionless interface with zero initial pressure, no artificial tie on the overlap, and retain relative opening and tilt. Verify that the unconstrained elastic perturbation calculation uses the correct contact cone; a conventional linear perturbation eigenanalysis that freezes an arbitrary active set is not sufficient. Compare integrated edge forces and active support, not just peak pressure. Below thickness/roughness scales use a physically appropriate 3D/contact model rather than claiming a plate asymptotic is experimentally resolved.
- In the four-angle models validate the coincident and actual centroid variants separately, including rotation of force maps, shear/membrane work and eccentricity. Test modal identity and spectral gaps as well as first loads.

Experiment requires material modulus/thickness and geometric imperfections, connector load-slip and opening/rotation characterization, fixture/end conditions, preload/contact/friction and uncertainty in onset identification. Measure the elastic onset and mode separately from nonlinear peak strength. Use independent calibration specimens and repeat tests; no measured data are available in this repository. The full FE study, calibration and experiment have not been executed in this continuation. The 15 small source regressions test algebra and Green response only.
## New analytical preparation and validation boundaries

SPECTRAL_CERTIFICATES now contains an explicit eight-state Hamiltonian transfer for isotropic segments with translational and rotary axial prestress, a work-preserving eccentric neutral-surface map, and an independent high-harmonic screen. This is a specified analytical variant; verify the original source used exactly that geometric work before comparing its historical decimal intervals. The four-angle input and sector acceptance table are still missing. The global vector/contact theorem requires an exposed dual on the entire allowable domain and a contact-free region containing the complete transfer footprints; an actual screw model with hole bearing, contact inside footprints or minimum spacing needs its own validation. No full FE or experiment has been run.

## Fifth continuation: distinct vector benchmark

The new MECHANICAL_REALIZATION benchmark is fully specified but idealized: fixed positive interior disk radius 2 mm, identical shifted periodic plates, isotropic three-displacement transfer stiffness, e=0 or signed opposite face offsets, bilateral translational-only prescribed prestress. The derived free-location law at a fixed tiny positive target and 60-digit complementary response can be independently compared against a shell model only if it uses the identical work and observation definition. Physical hole/contact, rotary initial stress, real screw stiffness anisotropy and finite spacing need separate validation. The joint variable-lever-arm 16/3 law is not evidence of a fixed physical section with that power. No full FE or experimental work was performed.

## Sixth continuation: hybrid inverse model

INVERSE_MECHANICAL supplies an exact fixed hybrid continuum benchmark, with an ideal rigid reaction frame, permanent weighted distributed lever beds, prescribed distinct uniform prestresses, and compound two-output stations. To validate it using FE one must reproduce these work-conjugate kinematics and count/cost definitions; replacing the beds or frame by ordinary screws is a different model. No full FE or experimental verification has been performed. PRESTRESSED_DISK_SYMBOL corrects the principal membrane coefficient for the full translational initial-stress model; numerical data use multiprecision with Gauss quadrature, not interval arithmetic.

## Eighth continuation: compatible root enclosure

The shifted reference with physical opposite face offsets has a rigorous rational first-root certificate on the fully compatible invisible subspace. To compare with a numerical model, the single-sheet/overlap/ single-sheet geometry, translational-only individual prestress work, actual face translations, induced overlap stress moment and work-conjugate shifts must all be reproduced. The certificate is not a finite-screw target guarantee. No FE was run. The exact grid inner-detuning law is mathematical for overlapping distributed observations; physical minimum pitch is not waived.


## Certified scalar-contact reference

The [executed interval benchmark](../verification/analytical_validation/CERTIFIED.md) encloses finite-target continuous and grid budgets in the complete cone, with a quantitative continuous placement margin and separate bilateral calculation. Use these as reference data for an independent constrained FE study, not frozen-contact linear buckling. Section 8 records FE/physical verification requirements and the severe observability limitation of the tiny fixed-target excess. No physical measurements or FE validation are available.

## Independent finite-strip check and full-cone witness

The executed Hermite-Fourier finite-strip implementation and exact rational trial checks are in verification/analytical_validation/FINITE_STRIP.md. These are independent element-energy computations and one-sided negative-energy certificates, not a two-sided full FE continuum eigenvalue enclosure. The all-phase continuum upper stability bound is provided separately by CERTIFIED.md. At a high count the continuous-budget approximation error can exceed the excess, even if the ratio converges numerically. Retain separate transverse mesh and axial cutoff convergence. A shell/solid model must also independently verify both stable and unstable sides, contact compatibility throughout the overlap and consistent relative affine freedoms. A physical test needs actual samples/calibration and independent measurements; no such evidence is available. Geometric similarity alone leaves the excess-to-budget ratio unchanged.


## Extended overlap verification

The [analytical and field supplement](../verification/analytical_validation/EXTENDED_CHECKS.md) records completed two-dimensional plate FE runs, a larger-target prescribed-row study and finite-site stiffness optimization. The two-sided continuum certificates cover the stated small target, geometry and symmetry-compatible layouts. Physical validation still requires independent measurements.
