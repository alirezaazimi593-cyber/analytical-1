# Evidence and provenance

## Four-or-six rule

Base 3a8211e9339479d7655b57039a799f8b341d6bde. [count_transition.py](../verification/analytical_validation/count_transition.py) uses the point-opening callback and the archived free root of slip_count_certificate.py. Interval sign tests classify both reference geometries. The 1020 rational vector examples and the box multiplier residue checks test identities rather than simulate a plate. V6 in SLIP_AND_COUNT.md already gives the first cancellation under additional conditions.

## Finite site recovery and exclusion

Base 7f50ab84a88d1ba2c3d7164356127f18a8994131. [layout_certificate.py](../verification/analytical_validation/layout_certificate.py) uses the point-opening branch of slip_count_certificate.py and its archived free root. The 231 rational phase cases test parity and the 625 games test separation. The location hierarchy and the full coupled finite-stress optimum were not evaluated numerically.

## Combined spectral price

Base 03a6817c01d6051cfaecb95423072e9281881ce1. [combined_cone_price.py](../verification/analytical_validation/combined_cone_price.py) uses rationally parameterized two-channel threshold examples, asymmetric contact signs, exact enumeration of pressure rules through eight draws, and common-allocation identities. The plate Green sums and global pressure extrema are not evaluated in this check.

## Exchange of stiffness budgets

Base f3784e8774a02bedbed0fe04ebedf55b708a7c74. [shear_exchange.py](../verification/analytical_validation/shear_exchange.py) uses the existing archived free eigenvalue input via the new midpoint callback. Rational unit-circle, scaling, neutral projection and signed compliance examples are algebraic checks. No finite-stress compliance matrix of a reference plate has been truncated or fitted.

## Finite-load shear bound and mixed wave

Base bf9f0c4f8fab7aa65f7425105e91d1014c0a1ee3. [shear_comparison.py](../verification/analytical_validation/shear_comparison.py) obtains the normalized endpoint values and derivatives from slip_count_certificate.py using the archived free root. The E7 margin uses conservative rational bounds from [the edge calculation](../verification/analytical_validation/edge_clearance_transition_results.txt), regenerated with identical output. Projection checks use rational sample constraints and do not evaluate the entire series for a material specimen.

## Reflected work at onset

Base 6e6096c9fed7f5371fc7ff1abbc48b696a9a287d. [onset_modes.py](../verification/analytical_validation/onset_modes.py) reuses the point-opening branch and archived root interval through slip_count_certificate.py. It checks both line slopes by interval arithmetic, endpoint identities and reflection cancellation on rational vectors. The samples do not certify convergence of the plate fields.

## Critical work and redistribution

Base f6e291341fc9a83edae84669e0a56ec532d6307d. [Rational checks](../verification/analytical_validation/redistribution.py) compare the direct and mixture formulations at 121 allowances per game, using the affine examples in Z.3. No plate data or fitted parameters enter this check.

## Transverse moments under the rectangular slip observation

Source d4accb8c8d81ef5efbe358aeb18d5fdd14432b13. [The support checks](../verification/analytical_validation/support_moments.py) reuse the point-opening branch of slip_count_certificate.py and its free-mode input. The moment examples are algebraic measures. They are not fitted or computed plate optima.

## [Paper 1, Sections 8.8–8.9 and Appendix U](../manuscripts/paper-1-review/article.md)

Source 4630f86a5acd5572502f6ce90a3c8da3622f7981. The directed contact runs, identity tests and 320- and 448-bit ledgers matched the archived outputs. The manuscript checker compares Markdown and LaTeX for Tables 1–5 and recomputes six endpoint brackets. The Ritz and translation LP diagnostics reuse the archived solves.

## [Extended two-row certificate](PAIR_RECHECK.md)

The Ritz analysis at 65e565e420e8cff646009738f98618fd217ae98c supplied candidates. Two Arb checks at 320 and 448 bits verified the same 56 cells without using solver accuracy. The previous A1, F36 and rigid-square checks were rerun.

## [Paper 1 verification](../verification/analytical_validation/paper1_checks/README.md)

Source 849b10108d8723cc40805180c2699352aeff16d9. The archived outputs include directed calculations, two floating Fourier resolutions, free-end transfer comparisons, 160 Ritz solves, signed force trials and eight translation LPs. The comparison reuses the free Green routine for the force work. The displacement solver assembles its own energy matrices.

## Manuscript extensions from eeabf96cceb66de42ec1a8587e2a6bc7a124534d

[Paper 1](../manuscripts/paper-1-review/article.md), Section 8.8 and Appendices S–T, incorporates [the target guide](TARGET_BUDGET.md), U1–U3, D1–D2 and A15–A18. The local estimates S4–S9 use the comparison in R, field continuity from A29 and trace regularity from T6 of the contact supplement. The smaller array in article T3 follows by exact equispaced integration after smoothing. Article T6 concerns reciprocal budgets. The earlier arithmetic checks do not validate the new transition proofs or solve the finite cones.

## Review of the prescribed-target results

Source revision 82807229e5e18c962fc2cd593aa36eec47e16dd5. The [target guide](TARGET_BUDGET.md) combines Appendix Q (signed force normalization), R (pair comparison), U1–U3 (row measure and allocation), D1–D2 (area coefficient and counting measure), A15–A18 (formation), F36 and C26 (coverage). The quantitative area lower bound follows by integrating the positive residual on a single plateau. T1 and T2 use the autocorrelation of the triangular weights and the negative sign of stable contributions to the reciprocal. The conic construction is a derived representation. No optimization run is used to claim new coverage.

The [rational regression script](../verification/analytical_validation/reciprocal_score.py) uses the free-stress bracket in the reference checks. The projected chord and rigid square certificates were rerun at the source revision. The original edge result uses a different clearance. No commercial connection dimensions or experimental inputs were inferred from it.

## From the residual five-site box to all fixed counts

Base e7abfcf074c9a7f2cc4e4dc6279fa18f6d2050d7. Equations (E3) and the persistence theorem use the same isolated mode as (E1). The interior point is reused to constrain a single-site carrier. The positive-load argument transports the stable part by a local change of variables. [F46](FINITE_LOAD_PLACEMENT.md) combines F29, F33, F34 and F37 with the remaining five-site test.

Small linear programs with phase and amplitude trial lists suggested the [integer witnesses](../verification/analytical_validation/five_witnesses.json). They are supplied as part of the proof. The optimization output is not used as a bound. The [standalone verifier](../verification/analytical_validation/five_global.py) uses the shape functions of certified_contact.py, integer square roots, explicit arcs and exact fractions. It is independent of the search and its tolerances. The other required shape and branch checks are listed in the article directory. The positive-load series in §27 uses only §25 and compactness. No finite-element validation or experimental data were added.

## Full contact and the two-site limit

Base 46b79525a700ff6e4fe031858e083d7459f29491. The [whole-overlap calculation](../verification/analytical_validation/whole_overlap.py) calls the isolated fundamental and shape normalization in certified_contact.py. It differentiates the two hyperbolic sums in the scaled coordinate, encloses the scalar root by 90 dyadic sign tests and reads the exact integer witness arrays of free_sites_certificate.py. The [proof ledger](AUDIT.md) records the independent checks of the two bounds in the sense of mathematical rederivation within this project. F44–F45 use Fourier truncation, cubic interpolation of the retained coefficients and a constant feasibility lift. No finite-element run or global numerical search is used.

## Paper 1 calculations and scope of the correction

[Appendix D](../manuscripts/paper-1-review/article.md) combines the rigid square trial of F42 with the pole-subtracted fundamental Green matrix. The [evaluation script](../verification/analytical_validation/article_bounds.py) imports the shape, units and directed arithmetic of certified_contact.py. The rigid trial quotients are checked separately by rigid_square_certificate.py. The two-site test uses the same shape and the stable trace constant in sparse_onset_certificate.py. The [reproduction commands](../manuscripts/paper-1-review/README.md) distinguish these runs from the archived finite-strip estimates.

Earlier records quoting exact F27 values are superseded by [the full-overlap test](FINITE_LOAD_PLACEMENT.md). The historical derivations are retained to identify dependencies.

| Source | Material used here | Limit of the record |
|---|---|---|
| Persian PDF supplied for this revision, 19 pages, SHA-256 `28e29eeeaaf2ac138e7908e746a1089b18ef1be0d0609171f2f4366adf29a45f` | Stages 24 (pp. 1–4), 25 (4–8), 26 (8–12), 27 (12–16), 28 (16–19). See the [model-by-model transcription and derivations](STAGES_24_28.md). | The printed interval results include root brackets. Original interval code and certificates are unavailable here. Private navigation and chat links have been omitted. |
| Earlier repository revision `2769315a7c740f99844e18d99eaf1a6f9bd3d312` | General theory, earlier thematic chronology, stages 53–54, historical benchmark values, original four strip regression tests | Earlier-stage summaries have different evidential status from full source pages. |
| User-supplied Persian text in this research exchange | Stages 55–58 on the two-plate contact branch, including symbol, width, force balance, harmonic cancellation and confinement | Requires the outer-branch and model assumptions stated in [the derivation](CONTACT_PATCH.md). |
| Present analytical synthesis | Reduction of the bilateral pencil onto an isolated load pair, a geometric isolation certificate and an independent repeated-root strip formula | The isolated clamped four-piece family and the periodic four-angle benchmark describe different physical experiments. |

The original historical Paper 1 package, its 22-page manuscript, original benchmark.py, ritz_check.py and interval-arithmetic program are not included. The reference evaluator has its own source and tests. A historical computation is identified as such in the [benchmark ledger](BENCHMARKS.md). The full individual texts of the other early stages are unavailable here. Physical validation, priority in the literature and journal acceptance remain outside the evidence in this repository.

## Intermediate-stage archival addition (2026-12-11)

Base revision: `3d4c024e0a96ff7f79abd3bd1ff87eed1c0f5ffa`. The retained detailed record of the research conversation supplies formulas, stage associations, model conventions, proof routes and historical numerical results for stages 29–46. A search for original messages or files did not recover their full texts; the available pasted stage-28 text is already covered by STAGES_24_28.md. The new files [STAGES_29_44.md](STAGES_29_44.md), [STAGES_31_38.md](STAGES_31_38.md), [STAGES_45_46.md](STAGES_45_46.md) are English analytical reconstructions, not literal translations, newly executed computations or recovered original artifacts. Stage 17 and the exact individual texts of 1–16, 18–23, 47–48 remain unavailable; the existing thematic records are preserved. Original Paper 1 and interval code remain missing. The current repository is public; only scientific material is recorded, not private chat navigation, account information or unrelated files.

## Targeted analytical continuation (2026-12-11)

Reviewed main revision 68fd864c6efa66e0aeaae8b900435a4fe97557e7. New proof of fixed-target scalar-row sharp budget uses the archived stage-41 Hardy inequality, the inverse-target Schur formula, and a truncated positive moment minorant developed for this continuation. The multiplicity result is transferred from the overlapping research chat, with hypotheses explicit. No original missing transcripts have been reconstructed or invented. New regression code checks geometric kernel bounds, shifted-carrier aliasing and off-pole maximal multiplicity; no actual plate eigenvalues or original benchmark code were recovered or recomputed.

## Independent scientific audit and subsequent proofs

The researcher supplied an independent Persian audit of the 23-file tree at `f583bff458de38f3838bfd672e985fadd456faf4`. Its 11-test result, high-precision two-strip loads and footprint comparisons are attributed to that audit. The affine projection, multirow force proof, free-placement comparison, global contact-minimum argument and rational strip enclosure in this revision have their derivations in the repository. These are new analytical developments and carry no historical stage numbers. A search of the available research documents and downloads did not identify the original Paper 1 package or the four-angle interval program. A later script with the generic name benchmark.py studies overlap/contact and cannot establish provenance for the original program.

## Second audit continuation

Base revision 566c835. The sharp active-contact band proof, quantitative bilateral onset certificate, rectangular-carrier extension, fixed-disk mixed-power symbol and nonmultiple cell-limit proof are new analytical developments, not recovered historical messages. The exact five Python file contents at 7e27e3e were copied through the GitHub connector to a temporary local environment; each Git blob SHA matched and all 15 tests passed. High-precision reference-radius evaluations and symbolic cell polynomial integrations are new supporting calculations. A search of available project/library resources returned an earlier connector-invariance manuscript and stage-28 text, not the missing original four-angle interval program or its full facet data; no different model was substituted. No original Paper 1 source, FE run, physical test or novelty certification is asserted.

## Coupled vector analytical continuation

Starting from 7db84aa, the force-defect sampling lemma, sharp mixed-order active-force law, minimax row allocation, rectangular carrier extension, fixed-interior-disk symbol transfer and uniform sign-odd polarization crossover were newly derived in RECTANGULAR_MIXED §§4–9. These are not recovered historical stage texts. Four small independent NumPy regressions were added; all 19 tests passed locally, with unchanged source blob hashes and the new blob SHA checked against the repository. The synthetic examples are not calibrated screws or physical load calculations. No external priority claim or new FE/experimental result is made.

## Third analytical continuation

Base 1fc57f92d69115883d7e2b3caa40bdfec8674021. VECTOR_FREE_CONTACT, SINGULAR_DESIGNS, FOOTPRINT_TRANSITION and the new eight-state wall derivation are original developments in this continuation, not recovered transcript stages. Seven small tests were executed on the exact new test source locally, with its Git blob hash checked after tree creation. The six prior Python blobs were not edited. SciPy was available for the optional Bessel integral check. A targeted search of available library resources for the four-angle decimal brackets returned four-flat-sheet/other model material, not the missing source corner and interval data; the other accessible analytical repository tree did not yield a matching four-angle certificate filename. No incompatible model was substituted. No new structural FE solve, experiment, or priority claim.

## Fourth analytical continuation

Base a7049904f9b226fca48eb0adda5b20de5d90ec1e. HIGHER_ORDER_DESIGN contains new force-defect/count-dilation proofs, an algebraic-Puiseux leading exponent theorem using standard real algebraic geometry (reference in §2.4), a sharp fractional-exponent synthetic construction, and a retained-soft-mode comparison. VECTOR_FREE_CONTACT §7 contains a new high-frequency transport argument for quadratic exposure. These are original developments in this continuation, not recovered transcript stages. Five new small tests and seven preceding tests were run together locally, matching both Git blob hashes. The earlier 19 tests were not rerun. No physical section realizing the fractional example was computed, no FE or experiments run, and no publication priority is certified.

## Fifth analytical continuation

Base 0a7f314d646466be933b214a8bfa3c932afb1e78. MECHANICAL_REALIZATION is a new derivation, not a recovered stage. The exclusion criterion, free-location vector shifted-strip solution, uniform lever-arm/count law, signed slope screening and derivative fractional criterion were developed from the preceding framework. The reference dimensions/material are unchanged; a fixed 2 mm disk, identity three-channel shape, e=0 or t/2 and a deliberately small d=10^-9 MPa were newly specified. No calibration or full FE was run. The explicit eight-state disk transfer was evaluated at 60-digit precision with double-precision Gauss nodes for the bounded triangular term; 20 and 40 rules were compared. This is not interval certification. Six new and twelve prior small tests were executed together and passed, with local and Git blob hashes checked. The oldest 19 tests were not rerun. No fixed fractional physical section or new four-angle decimal certificate is asserted.

## Sixth analytical continuation

Base 30a434fafde825ee6a72b16ce1324d9822c540cc. INVERSE_MECHANICAL is an original fixed hybrid continuum construction: six strips, specified passive distributed lever beds, rigid reaction frame, common-budget compound stations and exact scalar inverse stress tuning. No ordinary screw-only realization is asserted. PRESTRESSED_DISK_SYMBOL corrects the earlier unloaded membrane principal coefficient used with full translational initial-stress work. The two-strip C4 and its regression were updated; the exact carrier transfers and C6 were unchanged. Two new and eighteen recent tests ran together locally; Git hashes of new and corrected sources verified. Transfer calculation used 48 digits and two Gauss orders, not outward rounding. No full FE, physical measurements or priority claim.

## Seventh analytical continuation

Base fd4f507e909b2072bbfc0ed418065f6ecd739f50. FRACTIONAL_DETUNING and SELF_EQUILIBRATED_CEILING are original derivations on the existing hybrid model and a separate compatible aligned-stack class. The former defines a single slow-load detuning by an exact scalar critical-budget root, proves its continuous, joint count, strictly slack and fixed-sign laws, and evaluates the implicit stress derivative. The latter derives connector-independent ceilings from actual face kinematics. No arbitrary geometry perturbation or ordinary screw-only fractional construction is claimed. Six new and twenty recent tests ran locally and passed; the new file hash matches the Git blob. Synthetic effective matrices isolate the detuning algebra, while the physical stress derivative uses the previous full transfer. A first recovery test with too small a finite-N fast stability margin failed and was corrected; no fitting of the asymptotic proof to those tests. No FE, physical measurements, interval arithmetic, or priority claim.

## Eighth analytical continuation

Base 5c91e3dbcff2e42dfd961a0702db89ec89e2711d. INNER_DETUNING is a new proof of the inner pure-power boundary, a second stationary-phase disk term, refined exact-grid necessary/sufficient comparisons and a matched arbitrary-layout region. The compatible ceiling document is extended to unequal stress/elastic centroids, explicit rigid-fold work maps, and the three-region physical-offset shifted lap. The latter root is independently enclosed with rational fixed-point interval arithmetic, including a Machin pi enclosure, matrix exponential series remainder and exact high-mode/mean-zero screens; its scope is the specified invisible subspace only. The separate two-layer unequal-centroid numerical example uses the printed stresses as exact decimal input data, not the tuned hybrid stress equations. Six new and 26 previous small tests ran together, all passed; new and prior test blobs matched local sources. The oldest 19 were not rerun. No physical test, FE, ordinary screw-only fractional construction or novelty claim.

## Overlapping-plate manuscript equation review

The analytical appendices of manuscripts/optimal-connector-placement.md were derived from the energy, row work and contact cone of the manuscript at 83be619. Markdown is the equation source for the accompanying Word document. No benchmark or measurement is used in the new derivations.


## Scalar contact manuscript independent verification

Reference manuscript commit 44bc2fb784a0d9391e3072d03393bf09530a83f3. Historical floating diagnostics are preserved separately. SHA-matched interval code and six raw logs were added at 8bf15d1bdc3f477615713f29428704ed24c33ef7; independent bilateral code/log at fdaa540289f794077de383a920ee6aa1a84d5847; original onset-first diagnostic at d18399f74b15418024527ff230d7daa7e309461d. [Derivation, commands and scope](../verification/analytical_validation/CERTIFIED.md). No numerical result fitted to the manuscript asymptotic prediction; no physical test or FE run.

## Independent finite-strip continuation

Base 6d2540ec540b95ab1a3d0ca476266bba33deb1e8; source manuscript 44bc2fb. New local/Git matched blobs finite_strip.py ec51c0a6700441cee6262dec809ce37f9465bbc9 and certify_strip_trial.py 4e4f78d46c057edd6111edecb1d6f595a7fb4388, committed at c6aad4c03ba8fe1835bf4fd5654ea33fe284fdef. Raw mesh/cutoff outputs and twelve trial certificate outputs at 2e73fda4bfddcbd7b6d44ebfa9a25e8a4a5f78f1. The independent solver uses element energy matrices, not Green data; the interval checker imports only exact model/free-mode data and certifies the actual rationalized field, including its nonzero fundamental cross term. One ill-conditioned preliminary nodal run was superseded; a fine multi-case checker run timed out and its last case was completed separately. No older 51-test suite or full-continuum certificate jobs rerun. No shell/solid FE or physical experiment. Manuscript adds a numerical verification subsection, not a change to the analytical theorem.


## Extended overlap verification

The baseline is 67834cf. Earlier directed logs and finite-strip witnesses remain in verification/analytical_validation. The new geometry/registry evidence derives from the parameterized continuum certificate and the independent residue and exponent checks. The Fourier/Hermite, longitudinal spline and real-space plate FE implementations, fixed-site design cuts, full raw field results and figure sources are included under verification. The exact analytical free mode supplies comparison data and a phase reference in the direct method. No measured fastener or specimen data were used.

## Finite-load scalar placement continuation

Baseline 95613f0c97a99028d6182d2e20e58ed825c7685e. New closed finite-load estimates and exact exposure-mixture optimality criterion are derived in FINITE_LOAD_PLACEMENT.md; use only the original scalar unilateral model. Executed finite_load_bounds.py and raw finite_load_bounds_results.txt are in commit a84536f226048810cfc5a611cc091921969f4068, with Git blobs d1545f0505e209aaa876e59d632e999edf83f459 and 2685a09d9e9adf1e1ecbc677fa31242e87298d61 matching the local executed source/output. Four directed interval checks completed; previous J upper enclosures are inputs rounded upward, not recalculated. Two closed optimized Rayleigh upper values evaluated. No pressure solve, exact transition, older tests, full FE or experimental run.

## All-load scalar inverse-design continuation

Base eacbdc1686e10ce533829acb7416c78818e25374. ALL_LOAD_PLACEMENT.md derives the all-design symmetry screen, exact convex inverse-design elimination, monotone Green-matrix budget limits, ceiling nonattainment and divergence lower bound, and general polynomial LP/closed-limit transition characterization. Source and raw directed output committed at 20d424a4cad6ffb7d51095aa1692f02bfa89f7de: all_range_screen.py blob 1d166ff63a054174878306bb563c642fe11c6e87 and all_range_screen_results.txt blob 3123507dc9161afc0a892fbfb26f1740b9997d30 match local executed files. Both geometry screens pass; earlier J upper inputs retained. No full Gram continuation, actual transition, older tests, contact pressure, new FE or experiment executed. A local positive parabola is only a counterexample to a local fourth-order maximum principle, not to the coupled placement theorem.

## Singular-clearance placement continuation

Base 88d6dee4b6d5a9d255646f0d00cbaa83249a6820. EDGE_CLEARANCE_TRANSITION.md derives the exact compatible transfer root, nonzero long-wave moment, full-domain admissible endpoint-invisible trial, explicit trace-lift area density and trimmed competitor, strict positive-clearance placement loss and noncommuting limits. Executed source/output committed c964674360c67782de229d8ec301a64242df54fd, blobs 5b80442ad1c09f811ba7f1dc71286e092a7d082e and f0428a254cd46eaa3a4f97d279e2610e01a905ec match local executed files. Initial high root endpoint 1.63 failed the constant-trial screen and was reduced to 1.60; clearance candidate 1e-60 failed the conservative bound, 1e-67 passes. Previous free-mode interval functions reused; no full pressure/branch solve, old regression suite, FE or experiments. The universal claim is disproved, not a determination at epsilon=5/10 mm.

## Sharp scalar singular-clearance continuation

Baseline 997a2a9c04fb7f7ae87fb47ea6a4d252caa2d8bc. SINGULAR_CLEARANCE_LAW.md derives the rotational limit, exact inverse-square coefficient and full stiffness/clearance crossover; no additional connector physics assumed. New source and raw output committed at 61a761c641063e06c3ea8b48985a94b0a2e4171c, blobs 84266b6cfa85e8768a797f2527f3ef2f555cf428 and bc1888fc370134698c2a69903f3894c50b0c5b9e match executed files. Both slope Schur systems pass directed reciprocity and positivity checks; the unilateral lower trial uses the previous compatible moment and exact polynomial work. The earlier edge_clearance_transition.py output reran with unchanged hash f0428a254cd46eaa3a4f97d279e2610e01a905ec. No contact-branch computation, finite-clearance error estimate, full test suite, FE or experiment.

## First loss below the ceiling and joint count/clearance

Derived from the energies, rigid relative translation and stress certificates at baseline 4b5c5c9e877c7c66f28572f958b5ec63a1548839. Equations (T1)–(T6) use longitudinal averaging, full-area feasibility and the one-dimensional Dirichlet Green kernel. Equations (J1)–(J4) use sampling of positive-clearance differences and a local logarithmic cutoff. Both supplements are analytical. The illustrative input stress brackets come from the earlier (S10) checks; no new computed transition stress or FE case is reported.

## Logarithmic count and critical-regime continuation

Base 8ceaeea42e19bd04e7785b257237f291244194f4. Derived from J1–J4, the fixed-clearance scalar unilateral model, and the researcher-supplied multiscale proposal. LOGARITHMIC_COUNT_CAPACITY.md gives the explicit union-mollifier proof, count theorem, high-frequency elastic slope compliance and admissible logarithmic recovery bounds. SymPy directly evaluated the half-line energy, inverse slope entry, angular integrals and minimizing split; the reproducible equivalent assertions are included. No previous scripts or numerical transition solves rerun. The sharp contact cell coefficient and cubic divergence conjecture remain open.

## Critical compliance and compatible moment

Baseline de6463dd6b23c187f79864b13b0d56b15b4ffdbf. Analytical continuation of C1–C12 and S1–S7 using the original full plate forms, periodic Poisson kernel, polar Hessians, grouped projected gaps, and the compatible transfer system E1–E3. [Sharp critical capacity](SHARP_CRITICAL_CAPACITY.md) includes the exact standard-library rational check executed for the dual minimum and the angular split. A preliminary auxiliary normalization check was corrected to c/pi = alpha/(8 A) before the passing rerun. [Rotational ceiling](ROTATIONAL_CEILING.md) derives the finite generalized eigenvalue from interface work. No change to material or geometric inputs. No numerical spectra, external datasets, FE, physical validation or repository regression suite used for this continuation.

## Fixed-clearance inverse law and discrete recovery

Baseline 794c77c7575368dede3ca35bfcac323f0d46712a. [Fixed-clearance ceiling](FIXED_CLEARANCE_CEILING.md) and [Discrete ceiling limit](FIXED_CLEARANCE_COUNT.md) start from the full manuscript energies and fixed positive clearance. New analytical ingredients include the comparison identity, averaged curvature trace, domain reparametrization, finite unilateral layer, weighted Volterra solution and empty-interval variations. No external stress values or contact-pressure data were used. The elementary identities recorded in [BENCHMARKS](BENCHMARKS.md) were checked with exact standard-library arithmetic. These checks do not verify the functional-analytic proof mechanically. No FE, full regression suite, simulation, calibration or physical experiment was performed.

## Universal capacity and dense correction

Baseline ac21a69891deabfa02de1f6d76a4fdef736e42a6. [Finite-ratio theorem](FINITE_RATIO_CAPACITY.md) derives the rescaled contact problem from FZ1–FZ10 and the periodic sampling estimate in FC1–FC3. [Dense expansion](DENSE_CEILING_CORRECTION.md) uses a primal interpolation built from the finite Blaschke product mechanism of manuscript (11), the decaying whole-line plate kernel and the nonnegative FZ9 trial. The embedded standard-library assertions were executed using exact rational arithmetic. No external stress data, numerical contact solver, finite element runs, physical tests or full repository regression suite were used. The checks address normalization and algebra, not the full functional-analytic proof.

## Fixed target and contact at the observation sites

Baseline 25a827027ab32a4d0605f2fa8cbf935b09fde490. [Fixed-target count law](ALL_TARGET_DISCRETENESS.md) uses the original plate forms, the rigid ceiling of FZ1, the critical mixture of F1–F2 and the finite Blaschke interpolation of Z3. New steps are the oblique average, the support-sensitive coefficient, a countably supported recovery and two-parameter sensitivity. [Contact trace and support](CONTACT_TRACE_REGULARITY.md) derives the local estimates from the two-dimensional biharmonic potential and the transverse Fourier resolvent. Exact arithmetic checks of normalization, cubic Hermite boundary identities, allocation and rate bookkeeping are recorded in [BENCHMARKS](BENCHMARKS.md). No article priority claim, new external data, FE, contact simulation or full regression run.

## Sharp area continuation

Baseline 8c1b7d31c21fe5e11dd7d467e681832227c3106f. [Formation and persistence](AREA_FORMATION.md) follows from T1–T7 and the optimal-measure compactness in U14. [Sharp area coefficient](SHARP_AREA_DISCRETENESS.md) uses U5–U11 with a clamped local quadrature norm and smooth periodic rules. [Planar constant](PLANAR_CUBATURE_CONSTANT.md) proves the local matching by dilution, a smooth correction of the weak bias and positive centroid quadrature. Its §6 includes the executed rational enclosures using the Gaussian Fourier identity, an exponential tail inequality and a triangular reciprocal comparison. [Input certificates](AREA_CERTIFICATES.md) uses the U §9 finite trial list, moment bounds and a Fourier/Hermite exclusion argument. This work introduces no external datasets, fitted physical parameters, FE results or literature priority claim.

## Weighted planar evaluation

Baseline 800b66bc71e3a803ea240a0ebf8421dcb476bddb. External input for [P8](PLANAR_CUBATURE_CONSTANT.md) is [OpenAI, An atomic certificate for triangular-lattice universal optimality, Theorem 1.2, 26 September 2026](https://github.com/openai/math/tree/main/preprints/An-atomic-certificate-for-triangular-lattice-universal-optimality-September-26-2026), checked against the [formal scope description](https://github.com/openai/math/blob/main/lean/docs/090.md). No external proof code was run. The weighted scaling, Mellin integration, periodic shell argument, clamped transfer and plate localization are derived in P8–P12 and [D7–D8](SHARP_AREA_DISCRETENESS.md). See [benchmark record](BENCHMARKS.md) for arithmetic checks. No novelty or publication status is assumed.

## General control and graph-plate continuation

Parent c8243c5e9c22c24b9d19063389309c59e201db7d. [G1–G10](GENERAL_SPECTRAL_CONTROL.md) develop the form model of [Theory](THEORY.md) and the lift in [Two mechanisms](TWO_MECHANISMS.md) using separation, compactness, Hilbert-space congruence and continuous-function duality. [H1–H9](GRAPH_PLATE_DESIGN.md) specify a new analytical family, using the scalar clamped construction P2–P7, Gaussian-based P9–P11 and the full-field estimates D3–D5 as starting points. The coupled graph cell and the membrane profile are derived here. No source geometry or stress measurements are inferred. The external theorem dependency is recorded under Weighted planar evaluation. [Benchmarks](BENCHMARKS.md) reproduce the executed identities. No FE runs, fitted coefficients or claims of publication priority.

## State feedback, uniform compression and endpoint support

Base commit 20f4f396b62efc5a963684a02f0da184d11ba59c. The research brief restated G1–G10 and H1–H9 and asked for the remaining generalizations. [H10–H11](GRAPH_PLATE_DESIGN.md) use the H2 optimal flow polytope, H8 clamped cell and the P11 shell theorem. [H12–H17](UNIFORM_GRAPH_PLATES.md) derive a new analytic family by free-edge transfer, signed reactions and phase tests. [G11–G16](GENERAL_SPECTRAL_CONTROL.md) develop the fixed-state separation and cluster arguments with full compatible fields. The fold kinematics distinguish the models in [Stages 24–28](STAGES_24_28.md). [A21–A23](AREA_FORMATION.md) use the FZ unilateral layer and U supporting mixtures. [C16–C17](AREA_CERTIFICATES.md) use the previous LP bounds. Geometry-specific onset statements reuse manuscript §§8.4–8.5.

The [external Gaussian minorant scope](https://github.com/openai/math/blob/main/lean/docs/090.md) was checked again for the conditional special-value and shell steps. No external formal proof was rerun. The new rational checks and repeated H/G and P10 arithmetic are recorded in [Benchmarks](BENCHMARKS.md). No additional FE, parameter survey, experimental data, priority assessment or independent peer review is reported.

## Free boundaries, changing rank and incremental pressure

Baseline a9f9455cdf46a7adf0d46610bff5237f51544833 and the supplied summary of G11–G16, H10–H17, A21–A23 and C16–C17. [H18–H22](UNIFORM_GRAPH_PLATES.md) derive divided free-boundary transfers from H13–H16 and use the interior interpolation and high-frequency estimates U7–U9. Their scalar area special value inherits P8's external dependency. [C18–C19](AREA_CERTIFICATES.md) use the contact trace Hermite weights, U6 and U14.

[G17–G24](GENERAL_SPECTRAL_CONTROL.md) use the G11–G14 model and the globally subanalytic one-variable expansion recalled in [Rémi Soufflet, Bull. Braz. Math. Soc. 33 (2002), pp. 125–126](https://www.maths.tcd.ie/EMIS/journals/em/docs/boletim/vol331/v33-1-a6-2002.pdf). The line-pressure and slip calculations concern the displayed local model. No full member simulation, parameter sweep or independent mathematical review was performed.

## One-sided continuation from 8bb03273a43a26154fba73c033fb02ed84d4a6b4

[General control](GENERAL_SPECTRAL_CONTROL.md) extends the reaction argument G16 by a finite conic splitting, a copositive quadratic error bound and the G18 preparation input already cited there. The contact sampling model G32–G34 is an analytical example introduced here. [Interior estimates](AREA_FORMATION.md) use the relative-gap variation, FZ ceiling and A21. [Price curvature](ALL_LOAD_PLACEMENT.md) uses the A1 screen and U4/U14. [Contact sampling](ALL_TARGET_DISCRETENESS.md) uses the U7 cylinder interpolant and a global modal estimate on the physical sheets. [Benchmarks](BENCHMARKS.md) record rational checks only. No new FE, parameter survey or independent external review.

## Fixed-load pressure and check counts

Base b9df6020c94496b725dd9a6aa8834f175193637c. [P18–P20](CONTACT_PATCH.md) derive the angular inversion from the local strip symbol and logarithmic moments. [U18–U23](SHARP_CONTACT_SAMPLING.md) combine Z3, U6–U9, the free and interior edge traces and a positive centroid correction. [Benchmarks](BENCHMARKS.md) record exact rational checks. No measured pressures, FE data or fitted constants enter these derivations.

## Moving-load count law

Base 88f76878e34af9d99cae9e1bf5c38d04afb3a45f. [U24–U28](SHARP_CONTACT_SAMPLING.md) use manuscript (3)–(6), Five steps, P18, U7, U9 and U18–U23. U26a integrates the arcsine logarithmic potential difference twice. The independent power series arithmetic in [Benchmarks](BENCHMARKS.md) checks its primitive. No calibration or numerical branch tracking.

## Finite-pitch and spectral coverage derivations

Base e8f0069121835af5440096ad67ea3e85746b20b2. [Finite pitch](FINITE_PITCH_CONTACT.md) uses P18, U24–U28, the free and continuing trace lifts and a new logarithmic moment cancellation. [U40–U42](ALL_TARGET_DISCRETENESS.md) use A1, A29 and U6. [General spectral coverage](GENERAL_SPECTRAL_CONTROL.md) uses dual separation and positive-block minimization. [A32–A34](AREA_FORMATION.md) follow from compact transverse transport of the full relative gap. The rational checks in [Benchmarks](BENCHMARKS.md) are local algebra checks. No numerical C17 evaluation, FE study or independent validation was used.

## Continuation from the finite-pitch and coverage results

Base 68a5a8e7f3271811ca5ec93b79c3f15549223c43. The [sparse limit and finite series](FINITE_PITCH_CONTACT.md) use U24–U39, the explicit free carrier normalization of [Five steps](FIVE_STEPS.md), separated Green transfers and a paired midpoint lower test. [U49–U50](ALL_TARGET_DISCRETENESS.md) use A1, U7, U22 and U40 with an independent slack estimate. [F13](FINITE_LOAD_PLACEMENT.md) uses F11, A9, the original free mode bracket and the full transverse derivative metric. The two rational scripts and output scope are recorded in [Benchmarks](BENCHMARKS.md).

[G39–G46](GENERAL_SPECTRAL_CONTROL.md) specify constitutive laws for this continuation, derive their projection and isolation tests and give abstract spectral counterexamples and a local covering reduction. The force signs use resisting shear, as specified in G39. No Coulomb parameters or actual pressure histories of the four-angle member were supplied or inferred. No external empirical data, fitted constants, independent formal verification or priority claims were introduced.

The [U53–U55 continuation](FINITE_PITCH_CONTACT.md) uses the zero-moment quadratic identity U33, the length-weighted midpoint sum U38 and the exterior potential in §8. The rational checks accompany the analytical proofs of the extended interval and the failure of elementary continuation at large ratios.

## Continuation after 4cdd3db034b17b7fe7549c0738394d7112732c31

[A35–A37](AREA_FORMATION.md) use U4–U6, T1–T3 and A16 on the original overlap after removing only a placement interval. The scalar cell and reverse comparison use different roles for the same four sites. [F14–F17](FINITE_LOAD_PLACEMENT.md) use the free mode bracket and A1 from the earlier reference checks. Fixed polynomial witnesses replace the F11 ceiling estimate for C21. The new script verifies them by exact integration. [U56–U58](FINITE_PITCH_CONTACT.md) use U33, U38, U48 and U54. [G47–G51](GENERAL_SPECTRAL_CONTROL.md) use a specified force sign and step law, without assigning friction coefficients to actual members. The [benchmark record](BENCHMARKS.md) separates exact inequalities from regression examples. No FE load history, experimental data or fitted physical constants were used.

The interior row comparison [A38](AREA_FORMATION.md) combines the localized lower test, the U6 negative norm estimate and the two one-sided third derivatives in A16.

## F18 and X1–X9 continuation

Baseline 3c0130e41243c534131eaab6a5997b2ee87a8944. FINITE_COUNT_CLOSURE.md derives a new stable slope variance bound, compact-target mixed-order estimates, equal-strength fixed-level arithmetic law, finite-count Fourier rounding bound and two-sided stress/extended-real budget representations; establishes equality-limit path dependence from existing H8/M3. The directed F18 script and raw output were actually executed at 65 digits, blobs 39fc5c7b4fa15aaef217d8cdf9129abd8acbd680 and 6b20588ee9c53ca3ecf0dd897bb72959cd7fc62e. The inherited F16 convexity/free-root/ceiling certificates are reused, not rerun. The actual reference signs, sharp uniform crossover, general identical-strength recovery, finite-ratio and finite-pitch optimizer remain open. No growing Green programs, older full regressions, external proof review, FE or experiment run.

U59 continuation after 8bc2e8d27576b9d4f6c1e7f83791378f040a2377: exact rational pitch_margin_extension.py was executed, with raw output, blobs 3101bf51d909a410a4561003abc0f3d92f02b846 and 89948642b6cc41dc06c6e992ff14ef1b95426547. Inherited U56 and U54 certificates were not rerun. No additional physical solution or independent external theorem review.

## M5/A39–A40/T8/X10/D9 continuation

Base e0013f1af95058c180f87a2556cb51be7aaad7d7. SEPARATED_CROSSOVER.md derives the projected-gap capacity bound, topology stability, integrated alias estimate, separated-profile sharp crossover and identical-strength pure-band recovery. The new elementary arithmetic script and its actual output were executed locally, blobs 31f3bb065af52c5e473e4547e863858d84eafc79 and 0bc8c6862de7dff1737545a85593e52f2ccd3a22. Inherits M4, FZ9, U1–U11, D1–D5, A29 and the external P8 input as stated; no independent proof of P8, growing Green optimization, full older regression, FE or experiment. Reference C17 and F18 intervals unchanged.

X11–X13 continuation after cdc7ae497278b9bc0b876c5735ca944356c2ba78: use U6, U2/D8, X3–X5 and elementary count arithmetic to remove fixed-location restriction for finite pure-row optima. Odd reference counts have a coefficient bracket from U5 and U8. The small executed script/output blobs are 3a87f067d8a0cc37a918e4ea53ccab74acf23a24 and fe259abe9854808949261066b13ce194ff17c716. No new field solution, independent proof review or full FE/physical validation.

## F19–F21 and X14–X16 continuation

Base 33ac3c9628dac14f01420ef288762a065d3a854e. FINITE_LOAD_PLACEMENT adds direct slope-segment averaging, joint opening screen and effective contact-grid error/root certificates; FINITE_COUNT_CLOSURE adds exact bias-subtracted sharp odd-count residual, bias sensitivity and nearest-count necessity. segment_joint_certificate.py and output were executed locally; the initial segment-only script/output blobs 505a002c0f4e393ac181e2db32e064c64b9a5d33 and 33bbc29646f474cc60c31e6c6d40a2f8b5ea3caa were recorded at 16a3154109e68523767f31c50366f315e7130e94, and the final script including budget floors was executed with blobs 6555d8712c34aaa12e48f8e626d6a9ccc8b556cd and 6abccb92d9dd3297a97905c26b72c0a9843cc560. The inherited A1, free-root and F17 ceiling checks were not rerun. No full branch, growing Green program, quadratic bias coefficient, external theorem review, full regression or FE/physical validation. Reference C17 and exact cell optimizers remain open.


## F22, D10–D13 and X17–X21 continuation

Base 30684aa1aa38868ddea3bf81d304e51007c68e3d. F22 commit f10ece51eb448b5b628c04cece6eb94174037d2a adds the exact joint maximization/positivity screen and directed 65-digit certificate. Executed script/output blobs f5a24f594a5322c7f22453aaa96c15c737dc7424 and d8155ad2b4f2f509d1b5b54fcb03fc0f771ace86. The inherited A1/F17/free-root checks were not rerun. D10–D13 proof in 32db57615f2ea964936ddae569d4247c906f509b. X17–X20 in 03e6e4263f13627caf3cccc05a2d2fb5d4498d3f; near-onset complete zero-set argument in 065c2b41212c695aa076b7e410938202b18fecd4. X21 and verification checks in ab7ab753de97ac17a4dde503e781bd4638e6b0ca. The executed odd_onset_coefficient.py/results blobs are dd13240f2db3d2fd1ecd38e2bc96f251ec8a3b0b and 04543bdf84382d3bf83f408bf6e078cbfe6cc1f7; equal_band_moment_checks.py/results blobs 5ab134886643ec835c2371ddf3c83c6dd791b24f and 1cc352647d022b228f6667637157ba71d92eac2c. Git tree hashes were compared with the executed local files. External statement/solution-source inspection pinned to openai/math 0a7d702ba75db81ba09de7600adeefcd637588c1; not an independent Lean verification. No growing Green sequence, actual reference C17 above F22, finite-load bias coefficient computation, full regression, FE or experiment. Current remaining tasks in ROADMAP.

## First-paper continuation from a0912c98d3dd430aba8d6babc727076721a7ca63

[F23](FINITE_LOAD_PLACEMENT.md) uses F19–F22 with separate real-domain stationary bounds and the inherited free root, A1 and ceiling brackets. [U60–U62](FINITE_PITCH_CONTACT.md) combine U33 and U59 with a Gaussian trace test. [D14–D19](SHARP_AREA_DISCRETENESS.md) use D3, D8–D11, T5, U5–U9 and connected component rounding. The conditional use of G is unchanged. The calculations are recorded in [Benchmarks](BENCHMARKS.md). Only the reference interval and pitch enclosures and small count identities were run for these additions. No physical parameters were fitted, no full branch or FE solve performed and no external proof build claimed.

## First-paper continuation from a6d295b6fd222f9f7806d5c555f922325a197fc4

[D20–D24](SHARP_AREA_DISCRETENESS.md) use the X17–X20 second-order contact arguments and the U5–U9, D3, D8 and D14 constructions. [F24](FINITE_LOAD_PLACEMENT.md) retains F23 assumptions and uses clipped harmonic stationary points. [U63–U64](FINITE_PITCH_CONTACT.md) test the signed pressure difference using an asymmetric Gaussian and its affine correction. [Benchmarks](BENCHMARKS.md) distinguish arithmetic examples from verified interval inequalities. No external data, branch survey, physical calibration or full-regression run was used.

## Fixed-count tests and rigid projection from 4da7562dd51193ba759d476e831ce543565b2be5

[F25–F29](FINITE_LOAD_PLACEMENT.md) use manuscript (3)–(5), the signed free variation in the finite-pitch proof and the stable trace estimates in the same supplement. F30–F31 use the normalized A8 field, F19 transfer and F24 endpoints. [Benchmarks](BENCHMARKS.md) record both new directed checks and the F24 replay. No fitted quantities or external physical data enter.

## Balanced rows and joint projection from e7cc0482a644c58c0e758f2041042e0ed7655427

[F32–F35](FINITE_LOAD_PLACEMENT.md) use the F25 free cone, F26 trace remainder and a rank test from F29. The four- and five-site algebraic branches use the benchmark shape bracket. F36 combines the F19 segment functionals and the F30 ceiling field. [Benchmarks](BENCHMARKS.md) record the directed checks. No experimental inputs or parameter fit were used.

## First paper after F37–F42

The derivations use §§17–20 of [finite placement](FINITE_LOAD_PLACEMENT.md), including the fixed-prestress free cone, and the shape and stress enclosure used by the earlier rational F17 script. The integer trial lists were found by small linear programs on trial fields. They and the polynomial wing coefficients are reproducible witnesses, with their signs verified independently of the search algorithm by [rational checks](BENCHMARKS.md). D25–D26 use the D18 tree and T5. U65 uses the U33 norm and U38 redistribution. No fitted, experimental or FE data enter the bounds.

## From 040eb5162031d60d5a7b511e25b6c968cb0eb43a

A small constrained eigenvalue search suggested the F43 rational witness. The proof uses only the stated rational coordinates, directed shape evaluations and positive pivots, independently of search convergence. The upper bound uses F41. D27–D29 modify the D18 tree. U66 uses the U33 quadratic kernel and U65 ray estimates. See [benchmarks](BENCHMARKS.md) for the runs. No measurements or FE data were introduced.


## Research conversation integration through stage 501

Base commit 83917fdd177d8d6a74265a2aa3339c7c43a6299f (the G54 / journal Theorem 13 baseline). Source is the retained project conversation “تکمیل نظریه عمومی”, repeated requests to keep shear linear and derive general analytical/closed-form results. [Early G55–G178](GENERAL_SPECTRAL_CONTROL_EARLY_CONTINUATION.md) is a thematic reconstruction using retained formulas and summaries, not original verbatim text. A targeted retrieval did not recover G179–G224 or their exact proofs. [Later G225–G292](GENERAL_SPECTRAL_CONTROL_CONTINUATION.md) and [G293–G304](GENERAL_NORMAL_SHEAR_SATURATION.md) consolidate the accessible detailed messages, including hypotheses and open problems. The supplied G54 text corroborates the baseline but does not fill the gap. Conversation identifiers remain distinct from journal theorem numbers. Existing P8–P12 are the source of the externally conditional triangular constant. No new third-party proof verification, FE, measurements or fitted data were used. See the claim ledger for explicit scope corrections.

## Joint count/shear continuation from 92d7100242b91c6da8f5d76910b283b446ab5ec6

G305–G311 derive from G1, G2, G293 and the exact new hard-space construction, finite-rank trace comparison and scalar concave allocation in [normal–shear §§8–12](GENERAL_NORMAL_SHEAR_SATURATION.md). The standard Tikhonov filter connection is noted with an external reference; the derivations do not depend on that source or on the triangular-lattice input. No fitted data or physical validation. The example's series and crossover follow from integral bounds on sums of powers.

## Common-space and strip shear continuation from c2d5caa6b5ac077b13afbb1043447aa508d29cfa

G312–G319 derive from G293, G305–G309, the existing strip free-edge membrane inverse, Hilbert-space resolvent order, compact observation covariance and Fourier aliasing. Classical source conditions are background only (DOI 10.1080/01630563.2021.2007948); all mechanical comparison formulas are derived in [normal–shear §§13–19](GENERAL_NORMAL_SHEAR_SATURATION.md). No new material parameters, experimental measurements or simulation results.

## Stable-slice and reaction continuation from 50b29a5b56d6c709998e1ef5cba1e897ca3ca0df

G320–G328 derive from G293, G305, G312–G319, positive-form Cauchy–Schwarz, stable-slice minimization, a positive extension of the slice reaction functional, rescaled weighted free-edge Kirchhoff form and Fourier quadrature. The standard plate H² formulation is background (DOI 10.1093/imanum/drab062); the kernel estimate and rates are derived in [normal–shear §§20–25](GENERAL_NORMAL_SHEAR_SATURATION.md), not attributed to that source. No fitted data, experimental validation or full computation.

## Hard dual and force recovery from 4dbad6f33370045a4dc6d9a34af2afeb0dfc6488

G329–G336 derive from G1/G2/G52, G305/G306 and G328, weak compactness, shear-invisible product variations, smooth occupied-cell masks, quadratic line tests, bipolar separation and convex perspective minimax. Background references are explicitly distinguished from the derived results. No new fitted data, numerical simulations, experiments or external validation. [Full derivations](GENERAL_NORMAL_SHEAR_SATURATION.md).

## Hard-measure uniqueness and structure from d11e623f06b03e9246f0ddbbd80c91341d2d3357

G337–G342 use G329–G331, hard contact reaction extension, exact shear-invisible gap variations, local biharmonic measure regularity, exposure product identity and standard BV diffuse level-set locality (Ambrosio–Fusco–Pallara Prop. 3.92). Fundamental solution background DOI 10.1007/s10231-021-01178-3. New mechanical identities and uniqueness proof are given in [normal–shear §§33–37](GENERAL_NORMAL_SHEAR_SATURATION.md). No measured or fitted parameters, FE or independent verification.

## Finite shear, network and onset continuation from 99f46d9e036ab9759f007beade0a3137b56f096b

G343–G348 derive from G1/G329/G330/G338–G342, two-sided critical-field stationarity, finite-dimensional incidence/cycle projections, the transverse measure equation tested by a clamped exposure defect, Rolle/concavity, and weak compactness of parametric hard duals with the existing local measure regularity. The support-sign proof is self-contained and does not import a beam Green theorem. [Full derivations](GENERAL_NORMAL_SHEAR_SATURATION.md). No new measurements, fitted parameters, FE or independent validation.

## Joint sensitivity and transition continuation from 740fd0699e99f3cada88a3d6b37d3205093b424b

G349–G355 derive from G329/G338/G341/G343/G346–G348, the saddle inequalities, weak compactness, minimax, normalized dual representatives, the hard excess identity and local measure-load regularity. General parametric saddle-envelope background: https://www.sciencedirect.com/science/article/abs/pii/S0022053121001265 ; the mechanical derivative proof is self-contained. No fitted data, FE, experiments or independent review. [Derivations](GENERAL_NORMAL_SHEAR_SATURATION.md).

## Force identification and exposure obstacle continuation from 7a2fc554ac7df87a8562346c807c1494c75bec44

G356–G363 derive from G329/G337–G345/G353–G355, two-sided membrane stationarity, Fourier uniqueness of finite measures, exact plate virtual work with BV footprints, local measure regularity and a scalar clamped-energy obstacle certificate. The explicit Green function was derived from cubic pieces and verified with SymPy (jumps [0,0,0,1], zero endpoint value and slope). The constant-residual cell follows from quartic polynomials and reaction jumps. No external positivity result needed, fitted data or physical validation. [Derivations](GENERAL_NORMAL_SHEAR_SATURATION.md).

## Hard reaction and network continuation from cfb04b3ecc00c7bdef4e4582ceeb62e87e8cb08f

G364–G369 derive from G329/G337–G344/G352/G359–G360, exact pointwise shear-invisible virtual work, isotropic membrane divergence, logarithmic measure potentials, weak product identities, finite-dimensional incidence projections, Sherman–Morrison/Woodbury, and the dual energy equality with compact geometric work. SymPy returned zero for the single-edge inverse-matrix agreement and 1D product-rule difference; positive denominator factored explicitly. No FE, fitted data or independent validation. [Derivations](GENERAL_NORMAL_SHEAR_SATURATION.md).

## Averaged-slip phase reduction from 9e3abcaf59427ef968b025c80158080f4df785c6

G370–G375 derive from G338/G341/G344/G364–G369, moving-average differentiation, compactly supported reaction periodization, orthogonal projections, local biharmonic measure potentials and the standard BV diffuse level-set locality (Ambrosio–Fusco–Pallara Prop. 3.92, chapter DOI 10.1093/oso/9780198502456.003.0003). The coupled Gram positivity argument is derived explicitly in [normal–shear §§64–69](GENERAL_NORMAL_SHEAR_SATURATION.md). No new empirical data, FE or independent validation.

## Contact transfer and cyclic continuation from 7cbca15cb3a0caef2203f97be72c1181d843adaf

G376–G381 derive from G338/G341/G366/G368/G370–G375, diffuse BV level-set locality (AFP Prop. 3.92, chapter DOI 10.1093/oso/9780198502456.003.0003), exact corrected-moment differentiation, hard-compatible periodized virtual work and constant-matrix range/kernel identities. The cyclic positive-load bound is derived by projecting actual gaps and applying Cauchy–Schwarz; no external network theorem or empirical input. [Derivations](GENERAL_NORMAL_SHEAR_SATURATION.md). No FE, full numerical execution, experiments or independent audit.

## Spatial ports and positive-reference spectral continuation from f659a3a91ec83595744323b50da90aff19f5d46c

G382–G388 derive from G1/G15/G52/G329/G377, direct simplex optimization, Kirchhoff–Love linear offset kinematics, cycle-space compatibility, positive-metric cone projection, Woodbury, compact spectral truncation, Gram pseudoinverse projection, finite active-face Rayleigh stationarity and weak compactness. Cone-constrained eigenvalue background: https://www.sciencedirect.com/science/article/pii/S0024379503005536 ; shell kinematics background https://pmc.ncbi.nlm.nih.gov/articles/PMC7248779/ . The mechanical derivations are explicit in the note. No measured data, FE, fits or independent validation. [Derivations](GENERAL_NORMAL_SHEAR_SATURATION.md).

## Reference Green and explicit spectral-tail continuation from 8f5bbe94ce03214d97c3d832797a5047225ae0b2

G389–G394 derive from G1/G383–G388, compact mean correction, weighted cell orthogonal projections and rectangular cosine Poincare inequality (background https://link.springer.com/article/10.1007/s13324-024-00900-7), constrained first-order virtual work, exact matrix exponential, endpoint energy identity, explicit transverse polynomial test of membrane strain, Parseval and support functions of Gram ellipsoids. SymPy returned integrals 1,6/(5h),12/h^3 for phi,phi²,(phi')² and zero for the signed bending traction identity. [Derivations](GENERAL_NORMAL_SHEAR_SATURATION.md). No physical numerical Green benchmark, FE or independent validation.

## Finite panel continuation from ad25c39728f122135c234a128a5d47d34fbd0a2b

G395–G400 derive from G383–G394, explicit two-reflection Sobolev extensions and cutoff, periodic Korn Fourier inequality on the auxiliary extension only, one-dimensional integration by parts, bounded restriction/right-inverse operator algebra, geometric Neumann series, Riesz orthogonality and Parseval residual estimates, nested projection, compact selfadjoint spectral product and finite kernel/complement elimination. Five exact SymPy groups passed (reflection, redundant frame, residual, pole, cutoff), reproduced by [finite_panel_series_checks.py](../verification/finite_panel_series_checks.py). No empirical input, physical numerical benchmark, FE or independent validation. [Derivations](GENERAL_NORMAL_SHEAR_SATURATION.md).

## Contact-dependent hardening continuation from 6de91e7a413368f800f132d38b2555da6d5e1156

G401–G406 use the existing G6–G9 reaction reduction, G383/G400 full-field model, weak compactness, scalar power maximization, concave majorants, polyhedral distance via finite active generators, exact face PSD test, inverse Loewner order and convex perspective counterexamples. Executed small SymPy checks for anisotropic sandwich, power-cone stationary/deficit identities (p=2,3,4,7) and linear envelope coefficient; [script](../verification/hardening_modulus_checks.py). Also actually reran the five G395–G400 symbolic groups, all passed. No empirical input, physical numerical benchmark, FE or independent validation. [Proofs](GENERAL_NORMAL_SHEAR_SATURATION.md).

## Physical contact repair continuation from 555b4560e32f66f4163e674825803371dbcb1b52

G407–G411 derive from G383/G400/G401–G406 and earlier G25–G27, lineality and finite-range inverse, quadratic normalization/square completion, auxiliary Fourier Cauchy–Schwarz with square-shell counting, double-log radial cutoff, weighted mean/gap polarization, local commutator estimates and feasible hard-field trial quotients. Executed SymPy checks for weighted gap identity, preserved mean/gap, cubic cutoff endpoints, logarithmic integral and shear square completion; [script](../verification/point_contact_repair_checks.py). Prior G395–G400 and G402/G405/G406 algebra was independently reproduced in this session. No empirical input, physical numerical benchmark, FE or independent continuum validation. [Proofs](GENERAL_NORMAL_SHEAR_SATURATION.md).

## Whole-field contraction continuation from 8686891d0a298b31e7b5c9fa063d292e5cf12e7c

G412–G416 derive from G401/G407–G411, finite-dimensional square completion and weak compactness, two-sided stationarity, positivity of distributions, polar-coordinate integration by parts/Jensen, convexity of positive quadratic strain energy, polynomial cutoff and angular Fourier Hessian identities. Executed [continuum_contact_hardening_checks.py](../verification/continuum_contact_hardening_checks.py) with SymPy: cutoff derivatives, energy contraction algebra, angular Hessian identity and finite shear elimination/reaction all passed. No empirical input, physical numerical benchmark, full FE, full regression or independent continuum audit. [Derivations](GENERAL_NORMAL_SHEAR_SATURATION.md).

## Critical-field power-rate continuation from d6be49a66796566430ece99bc8b022a86dce5538

G417–G420 derive from G401/G403/G407/G413–G416, two-dimensional scaling, fixed-domain Korn/Poincare and point continuity, finite polyhedral affine-target projection, weighted Hardy contraction, actual cone minimization and geometric iteration, scalar penalty optimization, dyadic gradient averages and positive punctured distributions. Executed small SymPy checks for exponent transfer, slip exponent, seven recurrence sums and bending scaling in [critical_field_decay_checks.py](../verification/critical_field_decay_checks.py). No empirical input, physical numerical benchmark, full FE, full regression or independent continuum audit. [Proofs](GENERAL_NORMAL_SHEAR_SATURATION.md).

## Hard-point pressure and reaction-rate continuation from a8baceec01b4ac1fdb9fb4078cce98daf91daeb6

G421–G425 derive from G401/G408/G411/G413/G420, compensated positive measures with weighted moments, bounded shrinking test sequences, one-sided hard critical variations and weighted Cauchy–Schwarz, weak convergence of positive distributions, concave value-function difference quotients and integration. Executed exact SymPy checks for weighted directional optimum, signed balance, power derivative and scalar cone reaction example; [script](../verification/pressure_reaction_rate_checks.py). No empirical input, physical numerical benchmark, full FE, full regression or independent continuum audit. [Proofs](GENERAL_NORMAL_SHEAR_SATURATION.md).

## Local Green and joint selection continuation from 5af4fbd98c67a717da969461f28cb1b7e8acb622

G426–G429 derive from G401/G412/G421–G425, two-dimensional biharmonic fundamental solution (flux checked explicitly), local Taylor remainders for finite atomless measures and L² divergence sources, positivity and complementarity, finite resolvent bounds, weak compactness and scalar constrained-profile maximization. Executed [green_joint_checks.py](../verification/green_joint_checks.py) with SymPy: biharmonic flux and sign, resolvent error and competing-branch envelope all passed. No empirical input, physical numerical benchmark, full FE, full regression or independent continuum audit. [Proofs](GENERAL_NORMAL_SHEAR_SATURATION.md).

## Mechanical crack-contact continuation from c44a843539fb33d721957b922f4c29d768c84dc3

G430–G433 derive directly from G293/G401/G411/G420–G426, explicit polar biharmonic calculation, inner-boundary compensation, convex clamped-trace minimization, homogeneous rescaling, moment-annihilating Green Gram, Jensen and scalar optimization, and layer-cake integration of the actual pressure tail. Executed [crack_contact_checks.py](../verification/crack_contact_checks.py) with SymPy: angular solution, Laplacian, pressure jump, bending and bump integrals, Green Gram, scaling and bound algebra, pressure-tail optimum and specialization all passed. No empirical input, physical numerical benchmark, full FE, full regression or independent continuum audit. No priority/novelty claim for the classical local angular solution. [Proofs](GENERAL_NORMAL_SHEAR_SATURATION.md).

## Homogeneous contact-tip and weak-residual continuation from 1c2a253516911304a64eba04b4b756298de2ca38

G434–G438 derive from G401/G425/G426/G428/G430–G433, the angular biharmonic ODE, strict sine concavity, positive-measure interface jump restriction, weak H² rescaling and compact embedding, full-field Rayleigh trials with exact shear repair, Riesz/finite-range inversion, cone first variation and stiffness monotonicity. Executed [contact_tip_classification_checks.py](../verification/contact_tip_classification_checks.py) with SymPy: determinant, seam, jump, scaling and reaction algebra all passed. No empirical input, independent priority claim, complete regression, physical benchmark or external continuum proof review. [Derivations](GENERAL_NORMAL_SHEAR_SATURATION.md).

## General force-space continuation from 3c1f78158324815c9fe68f9c7b568a7730d567d5

G439–G443 derive from G385–G387, G401–G406, G425 and G437–G438, with direct quadratic support completion, Hilbert cone projection/polar decomposition, weakly closed convex sum separation, explicit scalar power maximization, compactified parameter continuity, nested-cone compactness and an explicit moving-port example. Executed [general_force_certificate_checks.py](../verification/general_force_certificate_checks.py) with SymPy; exact force/complementarity, load/index, exponent conversion and moving-layout identities passed. No empirical input, physical numerical benchmark, independent priority claim, complete regression, FE or independent continuum review. [Derivations](GENERAL_NORMAL_SHEAR_SATURATION.md).

## Joint budget and count recovery continuation from bda472ea8994d53f1505df2efc5572bcc46e1e63

G444–G448 derive directly from G1–G3, G30, G385, G401, G441 and the G443 limitation, using compact convex separation, finite-list concatenation, separate power optimization, L² Minkowski transport, exact scalar square completion, finite rigid-kernel observability, and unitary Fourier Cauchy-Schwarz with explicit radial integration. Executed [transport_budget_checks.py](../verification/transport_budget_checks.py) with SymPy; final transport square, scalar balance, mixed budget and Fourier integral assertions passed. Initial symbolic simplification of one power identity failed before positive-base denesting; no mathematical claim was changed. No empirical input, priority claim, complete regression, physical benchmark, FE or independent continuum review. [Derivations](GENERAL_NORMAL_SHEAR_SATURATION.md).

## Observation and ceiling-count continuation from 767eae554b0ec2fbd16e4218d858fe2ab3b00295

G449–G454 derive directly from G385, G425, G444–G448, the Gaussian/Laplace representation of the Sobolev kernel, Fourier Plancherel, Hilbert-space variance and deterministic sequential selection, Rayleigh quotient on a feasible ray, physical compact-support shear lift and packing, and exact scalar minimization and concavity-based budget allocation. Executed [ceiling_count_checks.py](../verification/ceiling_count_checks.py) with SymPy: Gaussian normalization, Bessel ODE and substitution, scalar relaxation, allocation, packing and variance identities passed. Initial direct integral simplification was inconclusive, replaced by exact identities; analytic kernel proof is independent. No empirical input, priority claim, complete regression, FE, physical benchmark or independent continuum review. [Derivations](GENERAL_NORMAL_SHEAR_SATURATION.md).

## Anisotropic graph/contact-tip continuation from 0e5e9045175199bb44ac23c4f62fc142a3b3153d

G455–G460 use the finite-dimensional constrained quadratic minimization (H^T\mathbb D H) subject to ((L\otimes I_3)H=H(g)), the exact G293 membrane parallel-sum identity, positivity of distributions and the Riesz/Schwartz theorem for positive distributions, polar homogeneous differentiation, real factorization of positive binary quartics into elliptic quadratic factors, complex-power solutions on the slit plane, conormal jump cancellation, and the exact local obstacle scaling. For G459 the orthotropic symbol expands to (\xi_x^4+5\xi_x^2\xi_y^2+4\xi_y^4); the Hessian matrix is diag(1,5/2,4); the one-ray moment conditions, pressure coefficient 9/8, positivity identity, compensated bump integral -64/21, and bump energy 160π/3 were checked symbolically. The two-plate Schur complement reduces to (D_1D_2/(D_1+D_2)). Executed [anisotropic_contact_pencil.py](../verification/anisotropic_contact_pencil.py): all exact symbolic checks passed. These are algebraic checks, not independent continuum validation. No FE, experiment, full regression or independent review was performed. [Derivations](GENERAL_NORMAL_SHEAR_SATURATION.md).

## Compatible matrix contact continuation from 8e50b402a3ada716f930417015a42216a8c32292

G461–G466 use Fourier constrained quadratic minimization, weighted rigid least squares and G293, finite companion spectral projections/holomorphic Jordan functions, angular ODE uniqueness, distribution jump identities, positive line Fourier compliance, cone complementarity, G430/G459 congruence, and G431/G436 scaling. Background complex variable bending methods: https://www.sciencedirect.com/science/article/pii/0022509694900698 and https://academic.oup.com/jom/article/doi/10.1093/jom/ufac031/6808330 (not a novelty or priority claim). Executed [vector_tip_checks.py](../verification/vector_tip_checks.py), blob 0080151376b6696b52dd5b40949db6967351a7c7: all listed symbolic checks passed. G455/G456 scope corrected explicitly; no new empirical data, independent continuum review or full regression.

## Angular reaction continuation from 28c4d380c04cff001380ccfdebd2976e1766e0e8

G467–G472 derive from G431/G433, G461–G466, polar homogeneous measures, rotated finite companion holomorphic functions, elliptic uniqueness for noninteger homogeneous fields, elementary periodic Green functions and Fourier series, complementary trace equations and a direct trigonometric sign proof, signed incidence compliance, finite-range factorization, and exact homogeneous cell scaling. Executed python /tmp/multiray_tip_checks.py (same Git blob f768aa8e09cf5eee3f2e75b5a4e4f03fb7ba6b84 as [multiray_tip_checks.py](../verification/multiray_tip_checks.py)): periodic kernel, jump, positive gap, chain correlation, compensation, scaling and lift checks passed. No empirical data, priority claim, complete regression, physical benchmark, FE or independent continuum review. [Derivations](GENERAL_NORMAL_SHEAR_SATURATION.md).

## Plate-chain and matching conditional global power continuation from f854727897f0b7e90b42f0a2090dd385824d9b57

G473–G477 follow from G468–G472, derivative and determinant restrictions, the positive eigenvector of a symmetric nonnegative connected matrix, the sine recurrence for the chain, G420–G421 compensated pressure and scaled affine Poincare, a nearest-critical-set weak secant compactness argument, and completion of squares with the G428 exact linear shear envelope. Executed python /tmp/chain_global_checks.py (same Git blob bf434dd79c06fa9bb57dd1b45732e104503146be as [chain_global_checks.py](../verification/chain_global_checks.py)): angular derivative, chain recurrence, two-color positivity and global absorption identities passed. Preliminary sample-size checks permitted a numerical fallback; the committed exact-only checks use m=2,3,4,6 and a general sine identity. No external novelty claim, independent continuum proof review, full regression, FE or experiment. [Derivations](GENERAL_NORMAL_SHEAR_SATURATION.md).

## Pressure-tail and load-dependent shear continuation from dedf42d2ab1ce94bd4ebf816f9627476bad3d369

G478–G482 follow from G401/G407/G412/G428 target square completion and compactness, the Fourier transform of logarithmic ridge functions with explicit normalization, dyadic compensated kernel estimates and constant-coefficient elliptic regularity, G420–G421/G475 local cone stationarity and affine Poincare, coercive affine clamped replacement minimization, and G451/G433 virtual-work testing. Executed python /tmp/pressure_replacement_checks.py (same Git blob e8fa79e0c10738439893fdd356a2a7e40a99d322 as [pressure_replacement_checks.py](../verification/pressure_replacement_checks.py)): target shear Schur, fundamental normalization, dyadic and pressure-rate identities passed. No empirical data, priority claim, complete regression, FE or independent continuum review. [Derivations](GENERAL_NORMAL_SHEAR_SATURATION.md).

## Mixed principal and finite-force continuation from 6b06104956f214a01a9ae3e484c69c6437c98ae4

G483–G486 use G417–G421 scale contraction and local hard replacement minimality, G461/G479 compatible Fourier reduction and logarithmic ridge kernels, mixed-block inverse and elliptic polynomial adjugate, G426 Taylor remainder estimates, local coercive comparison, cone projection and G478 load-dependent shear shorting. Executed python /tmp/mixed_pressure_checks.py; exact Git blob 859a2889a0d18350831648fa5b1d5739af5a2f1d matches [mixed_pressure_checks.py](../verification/mixed_pressure_checks.py). Mixed Schur, log normalization, cone force, mode competition and pressure scaling checks passed. No external novelty claim, independent continuum proof review, full regression, FE or experiment. [Derivations](GENERAL_NORMAL_SHEAR_SATURATION.md).

## Scalar radial pressure continuation from d76cda8cba60a329b555ead1f5eeab6f52508cfa

G487–G491 use G421/G426/G485 compensated pressure and finite-force logarithmic expansion, a radial Taylor-defect identity and elementary log inequalities, cancellation of quadratic terms in lower-order Fourier potentials, nearest-contact minimality, G483/G486 local coercive replacement comparison at the actual target, G478 exact shear shorting and G422 infinite-pressure obstruction. Executed python /tmp/radial_pressure_checks.py; exact Git blob 9067bef2b558b415e15828ce5685aaaee67a87a3 matches [radial_pressure_checks.py](../verification/radial_pressure_checks.py). Radial logarithmic defect, contraction constant, Fourier cancellation and force square passed. Initial log and structural equality checks were corrected to positive variables and expanded differences; no numerical fallback. No external novelty claim, independent continuum proof review, FE, full regression or experiment. [Derivations](GENERAL_NORMAL_SHEAR_SATURATION.md).

## Sharp radial and vector pressure continuation from 92fa37917c83a54b71fd4a15e432356253ade695

G492–G496 follow from G487's explicit radial identity, elementary log/sinh inequalities, a common elliptic coordinate change, a weighted nonnegative-matrix spectral-radius test, positive component pressure compactness and nearest-contact testing, G483/G486/G490 actual-target local comparison, G478 shear shorting, finite quadratic cone projection and G491's separate reaction argument. Executed the new [vector_pressure_checks.py](../verification/vector_pressure_checks.py) locally with SymPy: radial identities, strict coupling example and cone-force square passed. No numerical fallback, new empirical data, novelty/priority claim, full regression, FE or independent continuum audit. [Derivations](GENERAL_NORMAL_SHEAR_SATURATION.md).

## Inverse saturation and curvature release from 4fdb4dd047177d5eec888bcca913d6cde5e03c20

G497–G501 use G401/G402/G425 monotone modulus and concave secants, finite-dimensional convex subgradient and hypograph separation, anisotropic rescaling and fixed positive exposed-direction trial bounds, exact convex perspective cone and shear square completion, and hard-set compactness with a quadratic secant estimate. Executed locally python /tmp/saturation_inverse_checks.py, expected Git blob 6b98464293ff08fd48c74331b95ababa3100dc71, matching [saturation_inverse_checks.py](../verification/saturation_inverse_checks.py): scalar exponent, anisotropic Euler, stationary release, positive elasticity and hard reaction identities passed. Also replayed prior vector_pressure_checks.py, exact Git blob 59588e134f1f4443866852245d08e4ec2aa0c309; passed. These are algebraic identity checks, not continuum validation. No external priority claim, full regression, FE, experiment or independent continuum audit. [Derivations](GENERAL_NORMAL_SHEAR_SATURATION.md).

## Physical repair obstruction and contact refinement from 6312f8f44b9ccf8d05846efe41d744c21ea37801

G502–G506 use a compact radial polynomial bump, scaled affine Poincare and H² point evaluation, affine interpolation on shape-regular reference triangles, finite-rank coercivity contradiction, a fixed shear-invisible opening direction, exact Young square completion at a relaxed normal stiffness, concave load secants, the uniform normal-tail bound G419 (or general G442 compactified convergence), and stiffness-cap optimization. Executed locally python /tmp/contact_resolution_checks.py; Git blob ffa5e1c14f51a5e9bfb9f339a6ab78b6d3b35fad matches [contact_resolution_checks.py](../verification/contact_resolution_checks.py). Exact radial Hessian integral, scaling, Young square, cap exponents and affine reproduction passed. No external priority claim, physical benchmark, full regression, FE, experiment or independent continuum audit. [Derivations](GENERAL_NORMAL_SHEAR_SATURATION.md).

## Primal-polar finite-certificate continuation from 74e5cd859cc39bf6452c69e09da459973c07c0d8

G507–G511 use the G385/G439 positive-reference support representation, quadratic completion and Woodbury inversion, the closed convex cone bipolar identity, approximate hard-force suppression, compact finite-subcover argument, target interpolation under joint coercivity, and a rotated second-order cone example with matching scalar upper/lower powers. Executed python /tmp/dual_cover_checks.py locally; exact Git blob a6b1a812d36fa82380f59b625993611dc73abcc0 matches [dual_cover_checks.py](../verification/dual_cover_checks.py). Residual square, halfspace support, redundant-port inverse, hard-force suppression, relative index and nonclosed-polar example coefficient identities passed. No claim of independent continuum proof review, full regression, FE, experiment or external novelty priority. [Derivations](GENERAL_NORMAL_SHEAR_SATURATION.md).

## Constructive ordered-cell continuation from 5cf33b6b1ac3f0cbe27512c2fee0b780107dd921

G512–G516 use G507's residual square, ordered stiffness monotonicity and strong concavity, the compact D_S ellipsoid and finite-dimensional volume packing, G507b/G386 positive-reference Green Gram and finite active-normal cone separation, nested projection convergence, monotone scalar support levels and G510's relative interpolation. Executed python /tmp/constructive_cover_checks.py locally with SymPy; Git blob a981182676962b39a5e7f8a12e013efb8b3d5429 matches [constructive_cover_checks.py](../verification/constructive_cover_checks.py). Exact objective identity, quadratic tolerances, rounding identity, redundant active Gram, nested projection and scalar level checks passed. No external novelty claim, full regression, FE, experiments or independent continuum audit. [Derivations](GENERAL_NORMAL_SHEAR_SATURATION.md).

## Exact driven cap continuation from 25ccc2f65d502ba5da3c2a90a4c63d22209d2fcc

G517–G521 use the G439 force square on a compressed positive metric, Tikhonov minimum-norm selection and convex squared-radius conjugacy, mixed-slice monotonicity and commutation of suprema, exact contact-lineality shear square completion, and a rotated PSD cone with an explicit AM-GM transition and logarithmic field-coverage lower bound. Executed locally python /tmp/driven_cap_checks.py; Git blob 21900a50ca898aec3d2856294faabbe9c41f8b02 matches [driven_cap_checks.py](../verification/driven_cap_checks.py). Scalar dual, reciprocal powers, shear shorting, coupled-cone transition and coverage roots passed. No external novelty priority claim, full regression, FE, experiments or independent continuum audit. [Derivations](GENERAL_NORMAL_SHEAR_SATURATION.md).

## Physical cap and spectral-to-load continuation from 6e29727a73cf8dd0f7a6ac559825ac1040368efc

G522–G527 use G417's scaled affine/Korn repair and double-log strain contraction, lower-order reference moments and forcing Cauchy–Schwarz, Young absorption and geometric energy iteration, scalar normal optimization, G520 shear cap and G519 dual transform, a product square-root factorization of D_s, strongly concave driven projection sensitivity and weak compactness of the active forcing set. Executed locally python /tmp/physical_cap_bridge_checks.py with SymPy; Git blob ff1f87eb9e9aa28e02418b306302de15ce51140b matches [physical_cap_bridge_checks.py](../verification/physical_cap_bridge_checks.py). Young identities, power coefficients, exact two-block index/load selectors and reciprocal transform passed. No external priority claim, full regression, FE, experiments or independent continuum audit. [Derivations](GENERAL_NORMAL_SHEAR_SATURATION.md).

## Critical projection continuation from cfc5cd1610ee56fb9fd869e896ae59a6764e2970

G528–G532 use the exact support Cauchy–Schwarz identity at critical forcing, local cutoff compatibility and point-supported H^-2 distribution classification, finite-dimensional minimum-norm orthant multiplier projection, sharp radial-kernel maximization, G488/G493 finite-pressure compactness, and G517 force selection. Executed python /tmp/critical_projection_checks.py locally with SymPy; Git blob fb7119544555f95b986277dd4f801cfa41d9ad92 matches [critical_projection_checks.py](../verification/critical_projection_checks.py). Critical-forcing sandwich, redundant multiplier projection, radial maximum and numerical scalar root checks passed. No independent continuum audit, full regression, external priority claim, FE or experiment. [Derivations](GENERAL_NORMAL_SHEAR_SATURATION.md).

## Pressure-tail equivalence continuation from b2d9a603569cf469ba75f1daa3643b09a2dcb518

G533–G536 derive from compensated pressure G421/G475, scalar bump optimization and positivity G433/G481, affine Poincare residual G475, constant-principal pressure-growth G479, global positive driven square G507/G517, shear shorting G520 and critical forcing sandwich G528. Executed python /tmp/pressure_tail_equivalence_checks.py locally; Git blob 375cc05f8c8ecab84c3c06b133d7bea5a5c056c0 matches [pressure_tail_equivalence_checks.py](../verification/pressure_tail_equivalence_checks.py). Exact bump energy, layer integral, Young squares, rate exponents and scalar trial checks passed. No external priority claim, full regression, FE, experiment or independent continuum audit. [Derivations](GENERAL_NORMAL_SHEAR_SATURATION.md).

## Truncated pressure continuation from 9a927989aeb983c3942aa8383db06b8cb7fe92cb

G537–G540 use G421/G475 compensated pressure and compatible cutoff repair, G408 logarithmic H² point continuity, G529 finite orthant minimum-norm projection, exact driven square completion and G528 critical forcing sandwich. Two logarithmically separated radii match the upper and lower coefficient without dropping the H² logarithmic defect. Executed python /tmp/truncated_pressure_checks.py locally with SymPy; Git blob 4980dfb44edca7fef5a54e92b67f8fc120734ce0 matches [truncated_pressure_checks.py](../verification/truncated_pressure_checks.py). Residual squares, redundant normal projection, joint trial algebra, logarithmic scales and force-defect square passed. No continuum pressure computation, external priority claim, full regression, FE, experiment or independent continuum audit. [Derivations](GENERAL_NORMAL_SHEAR_SATURATION.md).

## Sharp power-cell continuation from 708efa0ced126b6c06568dd9b57db50a9b964a7d

G541–G544 use G430–G431 compensated crack pressure, exact radial biharmonic/free-interface/point equilibrium, dyadic affine Poincare and logarithmic cutoff recovery, finite-Hessian cell compactness, G534 pressure-tail bounds, G479 growth, rescaled punctured measure convergence and positive elastic liminf, G520 shear shorting and G528 critical-forcing sandwiches. Executed python /tmp/power_cell_checks.py locally with SymPy; Git blob d4973ce6fee656eea76fb6837ae09c474f3ae1e6 matches [power_cell_checks.py](../verification/power_cell_checks.py). Exact radial PDE, boundary and pin balance, energy and dilation identities passed; radial value 128/sqrt(3pi)=41.69408101571583. No external priority claim, full regression, FE, experiment or independent continuum audit. [Derivations](GENERAL_NORMAL_SHEAR_SATURATION.md).
