# Research roadmap and publication plan

## Immediate work — mathematical consolidation before stage 55
- Recover exact Paper 1 source package and earlier stages, not guessed transcripts. Fix original G_high using explicit one-sided limits; audit G_low, switch, pole treatment, both edges and orientation. Use independent boundary-force solve; rerun small reference checks.
- Write complete operator theorem set with assumptions and proof ledger; independently audit arbitrary-layout N^-3 lower bound and contact matching upper bound. Do not claim proof if a uniform estimate is missing.
- Finish rigorous full-field folded four-component model (membrane, bending, corners, orientation, eccentricity, finite footprint, relative mechanisms). Distinguish numerical verification from physical validation; defer full numerical studies until approved.
- Stage 55 candidate: establish inner pressure problem and connected support; determine whether rescaled arcsine distribution holds and whether W=L C0 exp(-C/d)(1+o(1)) is valid or has algebraic factor. Determine d_c and fixed-target contact solution at 1.51 MPa. Do not assume results from the logarithmic width law.
- Establish uniform joint N,K,d limits, finite-footprint vector global design and generalized exponent/capacity classification.
- Independent literature review, then FE/experimental verification when explicitly authorized.

## Candidate manuscripts (not accepted or guaranteed Q1)
| Paper | Focus | Candidate venues |
|---|---|---|
| 1: A General Spectral Controllability Theory for Buckling of Multi-Component Thin-Walled Structures with Discrete Connections | visibility, capacity, inverse spectral condition and ceilings; demonstrate genuinely new mechanical consequences | IJSS; JMPS only with substantial fundamental novelty |
| 2: Sharp Asymptotic Limits of Buckling Controllability in Thin-Walled Structures with Discrete Connections and Unilateral Contact | joint stiffness/count, boundary layer and noncommuting limits | IJMS, Thin-Walled Structures |
| 3: Globally Optimal Connector Placement and Stiffness Allocation for Multimodal Buckling Suppression in Built-Up Thin-Walled Structures | global witness, sharp N^-3 coefficient, arbitrary arrangements | Thin-Walled Structures, Structural and Multidisciplinary Optimization |
| 4: A Finite-Footprint and Capacity-Based Theory of Discrete Connections in Thin-Walled Structures | capacity, local compliance and vector renormalization | IJMS, IJSS |
| 5: Topological and Spectral Control of Local–Distortional–Global Buckling in Multi-Component Thin-Walled Members | full realistic folded section, graph and mechanism interactions | Thin-Walled Structures, Engineering Structures |
| 6 (potential): Sharp Free-Boundary Asymptotics and Exponentially Localized Contact in Buckling of Overlapping Thin Plates | onset contact budget and pressure scale; separate from Paper 3 | determine after rigorous proof and physical relevance review |

Do not split overlapping results artificially. Paper 1 has the most established mathematical tools but must distinguish contribution from known Schur/inertia/control theory; Paper 3 has a potentially strong central new result if the global sharp proof is completed.

## Prior literature identified in chat (bibliography to verify before submission)
- Rasmussen, Khezri, Schafer and Zhang (2020), The mechanics of built-up cold-formed steel members, https://doi.org/10.1016/j.tws.2020.106756
- Basaglia, Camotim and Gonçalves (2025), GBT-based buckling analysis of cold-formed steel built-up section columns, https://doi.org/10.1016/j.tws.2025.113509
- Elastic buckling analysis of cold-formed steel built-up sections with discrete fasteners using the compound strip method, https://www.sciencedirect.com/science/article/pii/S0263823117308418
- Optimal positioning of internal point-supports in Levy-type plates for buckling load maximisation (complete bibliographic details pending)
- Bucur, Buttazzo and Velichkov, Spectral Optimization Problems for Potentials and Measures (verify bibliographic details)
- Chakhkiev, periodic optimal quadrature (verify exact theorem and bibliographic details)
- Figueiredo, Simões and Pinto da Costa (2024), Unilateral buckling of thin plates by complementarity eigenvalue analyses (verify metadata)
- Hu and Li (2026), New buckling analysis of plate assemblies: Analytical solutions (verify metadata)

These prior works show that discrete fasteners, adjustable stiffness, full-field plate solutions, spectral measure optimization and complementarity are not themselves sufficient novelty. Focus on sharp limits, rigorous global coefficients and predictive design laws. No fresh systematic literature search is claimed for this archival turn.
