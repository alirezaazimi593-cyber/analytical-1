# Mathematical claim ledger

The status column identifies the evidence available in this repository. In particular the two four-piece sections have different boundary conditions, admissible fields and prestress models.

| Claim | Evidence and status | Hypothesis or outstanding issue |
|---|---|---|
| Rigid and compatible ceilings, invisible eigendirections | Min–max and nullspace identities in [Theory](THEORY.md) | Fixed prestress. Remove only common gauges. A compatible trial gives an upper bound. |
| Exact target and minimum unrestricted matrix trace | Complement elimination and negative-subspace proof in [Theory](THEORY.md) | Bilateral, invertible target, inertia match, fixed coordinate metric. Independent screws impose a further stiffness structure. |
| Two nearby rigid loads with finite screws | [Uniform two-mechanism proof](TWO_MECHANISMS.md) including error and mode reconstruction | Complement coercive, bounded lifting and finite positive stiffness on observed range. Constants can deteriorate when a third load approaches. |
| Physical four-piece isolation | Two trial fields and two codimension constraints in [the four-piece proof](TWO_MECHANISMS.md) | Clamped covers and folded channels, tied (bilateral) laps with no unilateral contact constraint, prescribed plate prestress, positive footprints in end zones. The proof gives a sufficient open family. |
| Periodic four-angle compatible ceiling | Source-reported enclosures in [stages 24–28](STAGES_24_28.md) | Full root count and verified arithmetic needed to certify quoted digits independently. Stage 24 trial bounds cannot supply this count. |
| Global witness and 1D placement | Sufficient witness and periodic cell formula in [Theory](THEORY.md) | All admissible fields must satisfy stability. Cell below its Dirichlet pole. |
| Finite-footprint observations and high-frequency compliance | Energy-space boundedness and local strip derivation | Point membrane displacement and point slope require regularization. |
| Near-ceiling count/budget crossover | Source-specific order estimate in [stage 28](STAGES_24_28.md) | Accessible edge layer, nonzero moment, admissible costs. Sharp transition function and sharp rigid-count coefficient open. |
| Sharp global plate discreteness coefficient | Conditional global claim; periodic principal coefficient available | Uniform localization for arbitrary layouts, clustered points and vanishing weights still required. |
| General exponent from dimensions and derivative orders | Scaling hypothesis | Capacity threshold, logarithms, boundary conditions and footprint scaling can change the result. |
| Contact budget coefficients and support-optimal rows | Reduced onset calculation in [Contact](CONTACT.md) | Uniform remainder and matching global design lower bound require independent proof. |
| Connected support, arcsine force, width prefactor, surface confinement | Conditional derivations in [Contact patch](CONTACT_PATCH.md) | Reduced branch, mass and regularity, uniform Green remainder, and outer expansion for constant prefactor. Weak measure limit only. |
| Physical validation and publication priority | Open | The historical numerical tables and the small evaluator tests address different questions. |

## Corrections that affect use of the formulas

- If prestress changes with the connector design, the geometric stiffness must be recomputed. The scalar quotient `(1+K)/(1+2K)` decreases although its numerator increases.
- Actual screws in the two-sheet model remain strictly inside the overlap. Fixed positive clearance can leave an irreducible deficit if an unobserved strip permits nonzero cross work with a compatible mode. Boundary contact reactions can act on the actual free edges.
- The limiting ratios 1/3 and 1/9 concern, respectively, the leading budget and a sequential conditional discreteness coefficient. The near-onset expansion gives a second-to-first term ratio above 13 at 1.51 MPa in the examples; using it there is unjustified.
- The roughly 1.42% two-sheet ceiling increase is a periodic benchmark. The 65 and 93 MPa results use four angles. Reported reference loads carry no experimental strength interpretation.
- The endpoint shear sign and the merging of strip decay roots are distinct issues. The [strip report](GREEN_FUNCTION.md) gives their analytical corrections. The accessible implementation is an independent reference.
- Positive pressure preload changes the critical cone. A contact equilibrium needs a separate minimum argument to identify the global first mode. Patch widths below the thickness call for a physical length-scale assessment of the plate idealization.

## Intermediate-stage additions: evidence status

| Result | Status after archival reconstruction | Remaining dependency |
|---|---|---|
| Cell Fourier kernel and cubic trial bounds (29–30) | Explicit formulation, bounds and historical asymptotics recorded | Unbounded-domain duality, sharp optimizing-layout remainder and robust/average distinction |
| Observation Gramian and exact cone deficit (31–38) | Direct energy-space identities under stated coercivity and lineality | Uniform moving-layout coercivity; original Krylov implementation not recovered |
| Periodic homogenization and global tests (39–40) | Detailed proof route and trial coefficients recorded | Uniform sampling/cutoff, compactness, phase and complement estimates |
| Sharp circular quadrature and projected interior microproblem (41–43) | Direct analytical proofs of the stated abstract inequalities | Identifying the microproblem as the actual cell limit and transferring to arbitrary structural layouts |
| Uniform-count cell correction (44) | Witness construction and sequential global candidate documented | Uniform localization, padding, sign-average versus robust objective, nonmultiple counts, no simultaneous-limit claim |
| Vector/footprint theory (45–46) | Principal symbols and explicit disk formulas recorded | Independent regression, actual finite strip/edge footprints, prestress effects and physical validation |

The new archival record does not upgrade earlier conditional global claims to theorems. In particular distinguish the fixed-target N^-3 budget law from the near-ceiling sequential correction K^(2/3)/N³. See the three intermediate-stage documents for assumptions and normalization.

## New analytical completions (2026-12-11)

| Claim | Status | Remaining scope |
|---|---|---|
| Same-depth relative strip quadrature at any fixed Z | Proved positive-moment representation in STAGES_29_44.md, stage 41 | Variable depths, contact and structural localization remain open |
| Sharp fixed-target N^-s budget on one prescribed periodic scalar row | Proved in THEORY.md §8 for finite visible carrier set, positive complement, positive two-sided power tail; lower bound uniform over positions and positive weights | Full two-plate/four-angle admissible set, multiple rows, relative affine modes and actual complement hypotheses not certified; no general finite-N claim |
| Maximal critical multiplicity and independent spring orthogonality | Exact off-pole inertia criterion and minimal-row constructions, THEORY.md §9 | Directional springs not isotropic bolts; full contact/nonlinear behavior not proved |

Three small independent algebraic regression tests were executed for this update. No full FE or structural continuum solve was executed. These proofs do not upgrade the arbitrary-layout global plate N^-3 claim or the conditional contact/joint-limit claims above.
