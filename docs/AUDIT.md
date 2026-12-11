# Mathematical audit and claim ledger (after stage 54)

The previous conversation audited principal equations and re-executed the Paper 1 benchmark and Rayleigh–Ritz code. It did not have an uninterrupted independent proof of all 54 stages. The following statuses are deliberately conservative. A reproduced coefficient only verifies evaluation of a formula, not its theorem or novelty.

| Claim | Status | Required assumptions / action |
|---|---|---|
| Energy pencil; fixed-G monotonicity; nested ceilings | Established mathematical core | B/G domains, remove only gauges, fixed prestress |
| Dark eigenspaces, rank visibility | Established core | Self-adjoint spectral framework; dark invariant ≠ arbitrary ker C |
| Exact Schur criterion | Established core (bilateral) | Coercive F, no pole, finite E, affine kernels handled |
| Minimum trace matrix design | Conditional established core | Inertia match, fixed observation metric, unrestricted PSD matrix |
| Global witness sufficiency | Established core | Feasible primal, critical admissible fields, correct normalization and support |
| One-dimensional equal-spacing optimum | Established model result | Periodicity and below cell pole |
| H1 point capacity zero; H2 value bounded | Established core | Lipschitz domain, correct observation order |
| Interior/free-edge principal symbol | Analytical check | Half-plane conditions and normalization |
| Periodic alias coefficient | Model-specific | Fixed rows and appropriate asymptotic limit |
| Global N^-3 coefficient | Pending full independent proof | Uniform arbitrary-layout lower bound, localization, cutoff, clustered nodes, vanishing weights |
| K^-1/3, N^-1 and crossover | Regime-specific | Nonzero leading moment reaction, accessible boundary, ordering, dimensional scales |
| General scaling exponent | Conjectural | Capacity and logarithmic cases; geometry and footprint |
| Contact slope and ratio | Model-specific derived result | Initially touching, relative affine freedom, simple/gapped onset, geometric inequality |
| Contact A2 and two-row persistence | Conditional pending proof audit | Matching bounds, compactness, C1 convergence, uniqueness, support certificate |
| Sharp global contact N^-3 | Conditional | Same plus contact-constrained relaxation; verify all conditions in actual geometry |
| Exponential contact width | Promising conditional result | Edge localization, pressure mass/regularity, logarithmic kernel and derivative integration |
| Arcsine pressure and constant prefactor | Open | Inner problem, connected support, matching; possible algebraic prefactor |
| Real four-component folded members | Open | Full membrane-bending field, corners, connector orientation, prestress, validation |
| Novelty / Q1 acceptance | Not established | Literature and independent review |

## Important corrections
- If G depends on connector design, monotonicity can fail: scalar example \(\sigma(K)=(1+K)/(1+2K)\) decreases. Recompute prestress.
- Fixed clearance can imply an irreducible ceiling deficit. If a compatible mode e_A has nonzero cross work Q_A(e_A,v) on an unobserved strip variation v, a signed small perturbation lowers Rayleigh quotient below σ_A.
- The ratio 1/3 is a budget slope, not a strength multiplier. 1/9 is a sequential conditional discreteness coefficient ratio, not a screw-count ratio.
- A₂≥0 follows from complementary compliance; numerically reproducing it is not proof of global optimality. For d=1.51−σ0, A₂d/A₁≈13.76 or 23.89, so the truncated near-onset series is not valid. In fact extrapolated contact budget can exceed the bilateral upper bound.
- Actual connectors may never be placed at y=0 or b in the reference geometry. Boundary forces from contact are distinct from connector locations. Treat ε→0 as limiting design; clearance-to-mesh ratio affects principal constant.
- The original G_high bug is real and documented separately; do not infer that every previous number is wrong. Independent right-edge/reflection evaluations and interior-only benchmark avoid that specific code path.
- Geometry of point observations and finite footprint needs rigor; a nominal spring can be different from effective local stiffness. H1 point springs are not bounded energy perturbations.
- The reported 1.42% controllability ceiling increase in the two-plate model is small; this is a benchmark with periodic q=2π/L, not a physical end-supported column. The separate four-component value σ_A≈92.9946875 MPa has not been independently reproduced.
- Contact tangent cone assumes zero initial pressure and appropriate initial gap; prestressed contact needs the critical cone. A stationary cone eigenmode is not automatically the global first mode.
- The exponential law may predict contact widths below atomic scales, which is a limit of the model, not a physically measurable prediction.

## Proof checklist before submission
1. Re-establish all functional spaces, compactness/coercivity, affine gauges, units and sign conventions.
2. Prove unrestricted matrix optimum with inertia and dimensions; structured diagonal design separately.
3. Write the arbitrary-layout sharp lower bound in one independent manuscript, including localization near rows with uniform constants.
4. Prove constrained-contact complementarity Fourier cancellation and uniform cross residual bound, not merely a formal Fourier truncation.
5. Prove existence, compactness, uniqueness if asserted, and quantitative persistence interval for optimal row support.
6. Prove non-atomic pressure and width law with explicit regularity and pressure measures; derive inner shape separately.
7. Establish limits in stated order; do not equate fixed clearance, closure infimum, and joint limit.
8. Validate a realistic folded section, not just the two-plate model. No new full FEM or experiment was run for the prior audit.
