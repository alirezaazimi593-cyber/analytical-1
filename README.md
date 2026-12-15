# Spectral control of buckling in connected thin-walled members

## Four or six bolts at onset

[Theorem 13](manuscripts/paper-1-journal/article.md#817-how-many-bolts-recover-the-continuous-slope) gives two distinct four-site cancellations with linear shear. At all other isotropic ratios in the reference examples the minimum count recovering the continuous slope is six. Every fixed finite count has a positive excess at a fixed strictly attainable target above onset for positive diagonal shear or the scalar model. [G54](docs/GENERAL_SPECTRAL_CONTROL.md#22-a-finite-count-for-the-initial-slope-with-arbitrary-modal-multiplicity) gives a sufficient count for general members.

## Locations for a prescribed number of bolts

[Theorem 12](manuscripts/paper-1-journal/article.md#816-locating-a-finite-number-of-bolts) and [G53](docs/GENERAL_SPECTRAL_CONTROL.md#21-exact-location-sets-at-fixed-count) give the location criterion. For two individual bolts, one on each extreme cut costs more than 3.97 times the normal stiffness of a specified midpoint pair sufficiently near onset in both examples. The continuous two-row result addresses a different design class.

## Combined opening, shear and unilateral contact

[Theorem 11](manuscripts/paper-1-journal/article.md#815-a-spectral-price-for-opening-and-shear-together) gives the prescribed-stress price and the allocation of stiffness over fixed sites. [G52](docs/GENERAL_SPECTRAL_CONTROL.md#20-direct-price-on-a-convex-contact-cone-with-vector-connectors) extends the force test to general closed convex cones.

## How much normal stiffness can shear replace?

[Section 8.14](manuscripts/paper-1-journal/article.md#814-how-much-normal-stiffness-can-shear-replace) gives the large-ratio limits, the minimum site count for a shear-only gain at onset, and a signed compliance test for a fixed pattern at arbitrary target stress.

## Shear bounds for arbitrary layouts

[Theorem 9](manuscripts/paper-1-journal/article.md#813-a-bound-at-arbitrary-stress-and-the-mixed-wave-at-onset) bounds the gain from shear at any prescribed stress. [Z.6](manuscripts/paper-1-journal/supplement.md#z6-a-certified-series-for-the-mixed-free-wave) gives a separate convergent series for the onset coefficient when the two wave components coexist.

## Row placement through changes of the free wave

[Theorem 8](manuscripts/paper-1-journal/article.md#812-row-placement-through-a-change-of-critical-mode) gives the near-onset pair for each fixed shear ratio under the isolated fundamental hypothesis. The two wave thresholds separate equal, mixed and opposite amplitude regimes in the free limit. The high-stress problem remains separate.

## Can stiffness be saved by moving it off the two rows?

[Section 8.11](manuscripts/paper-1-journal/article.md#811-how-much-stiffness-must-leave-the-proposed-rows) and [Appendix Z](manuscripts/paper-1-journal/supplement.md#appendix-z-testing-prescribed-rows-by-redistribution) give a global test using the critical fields of the equal pair at a target strictly feasible on the cuts. The fraction test also applies when only the strip is strictly feasible.

## Identifying the support of a continuous connection

[Theorem 6](manuscripts/paper-1-journal/article.md#810-identifying-the-occupied-levels-from-work) · [Proof](manuscripts/paper-1-journal/supplement.md#appendix-y-recovering-the-transverse-stiffness-from-admissible-fields) · [Rational checks](verification/analytical_validation/support_moments.py)

For the fixed rectangular slip average, dual critical work identifies the unique transverse stiffness measure. Separate tests characterize finite row support, positive area mass and the normal contribution to the area coefficient. Only the near-onset screen uses a single input inequality.

## Paper 1 – distributed connections with linear shear

[Section 8.9](manuscripts/paper-1-journal/article.md#89-a-strip-with-distributed-stiffness) · [Appendix X](manuscripts/paper-1-journal/supplement.md#appendix-x-the-area-law-with-linear-shear-transfer) · [Exact checks](verification/analytical_validation/area_shear_certificate.py)

Theorem 5 gives the inverse-square contribution at a strict fixed stress, with point opening and slip averaged over a fixed rectangle. It allows mixed stiffness measures and competing critical fields. The limiting site density is proportional to the two-thirds power of the area stiffness density times the cube root of the normal fraction under one common supporting mixture. A positive coefficient requires area stiffness carrying normal work in such a mixture. The result does not establish area formation in the two examples.

## Paper 1 – optimal counts with competing critical fields

[Section 8.8](manuscripts/paper-1-journal/article.md#88-a-fixed-target-with-several-critical-fields) · [Appendix W](manuscripts/paper-1-journal/supplement.md#appendix-w-a-fixed-target-law-for-finitely-many-occupied-rows) · [Allocation checks](verification/analytical_validation/critical_rows_certificate.py)

Linear resistance to slip averaged over a fixed rectangle suffices for the fixed-target extension. For two prescribed reflected rows, the largest critical normal work fraction determines the cubic coefficient. With more levels, a common weighting of the critical fields determines the optimal fractions. Theorem 4 covers every strict target for a finite set of permitted levels and also a strip if a continuous optimum has finitely many occupied levels. It makes no two-row or area exclusion claim for a general strip.

## Paper 1 – when shear changes the inverse-cube penalty

[Energy and exact separation](manuscripts/paper-1-journal/article.md#23-when-shear-transfer-enters-the-stability-problem) · [Theorem 3](manuscripts/paper-1-journal/article.md#87-how-shear-transfer-changes-the-stiffness-penalty) · [Proof in Appendix V](manuscripts/paper-1-journal/supplement.md#appendix-v-proof-of-the-shear-transfer-result) · [Interval check](verification/analytical_validation/shear_penalty_certificate.py)

At zero offset the membrane variables separate exactly for every design. With eccentric transfer and a fixed slip footprint the normal work fraction corrects the cubic coefficient under the stated mode condition. The normal-only continuous field gives a sufficient tolerance test. Sections 2.3, 8.7 and 8.8 give the shear treatment in the journal paper. The component and small-count studies below are separate research notes.

## Related study – elastic contact at a supported hole

[Elasticity and contact proofs E1–E20](docs/ELASTIC_CONTACT.md) · [Rational checks](verification/analytical_validation/elastic_contact_certificate.py)

For a clamped elastic ring, support alone can remove two candidate diameters even at zero clearance. A compliant pin surface can do the same. Positive clearance gives logarithmic engagement in this model. Separate solutions address interference, full seating under preload and shank rotation. The count comparison retains the bilateral seats and zero axial preforce.

## Related study – when a bolt diameter can match the continuous slope

[Component model and proofs B1–B17](docs/BOLT_CELL.md) · [Reproducible checks](verification/analytical_validation/bolt_cell_certificate.py)

A symmetric shank and two seats transmit tension, shear and a couple. Including the couple changes the condition for four aligned sites. A specified zero-clearance family leads to a cubic in the squared diameter. Two diameters, a double root or no diameter can satisfy the onset condition. These are elastic component-model results. Actual bearing, rotational restraint and the transfer footprint need independent identification.

## Related study – when face slip changes the minimum count

[Model, proofs and scope](docs/SLIP_AND_COUNT.md) · [Rational check](verification/analytical_validation/slip_count_certificate.py)

With a fixed tangential-to-normal stiffness ratio, two aligned antipodal pairs can recover the continuous initial slope at a specific cancellation ratio. Outside this cancellation six sites are necessary under the stated screens. The two reference overlaps have disjoint 5% tolerance intervals for the aligned four-site prescription with point opening. These are theoretical comparisons for elastic incremental stiffness.

## Paper 1 – discrete row positions at small positive loads

[Updated article](manuscripts/paper-1-review/article.md) · [Offset guide, coefficient intervals and reproduction](docs/SIX_OFFSET.md)

The new small-count results resolve the six-site relative rotation in both references. With identical springs the optimal eight-site squares are staggered while the ten-site pentagons align. At five identical sites at least three transverse levels are required near onset.

## Paper 1 – how the connector count changes stiffness demand

[Review manuscript](manuscripts/paper-1-review/article.md) · [Count thresholds and seven-site design](docs/COUNT_TRANSITIONS.md) · [Verification](verification/analytical_validation/count_thresholds.py)

For overlapping plates near free buckling, the manuscript connects small counts to the uniform inverse-cube law. Requiring exactly an odd number of identical springs introduces an allocation cost of a different order. The stated geometry range and the distinction between fixed and selectable strengths are essential.

Which buckling mechanisms can screws restrain, what critical load remains attainable with rigid screws, and how much stiffness is needed to approach it? This project treats all admissible plate fields through their elastic energy, geometric stiffness and relative displacement at the connections. The baseline uses prescribed prestress. A separate formulation couples pre-buckling equilibrium to the installed stiffness.

**مقالهٔ محوری** قضیهٔ یکنواخت دو مکانیزم، خطای پیش‌بینی دو بار کمانش نزدیک به هم را از روی واکنش اتصال‌های صلب کران می‌زند. برای یک خانواده از مقاطع چهارقطعه‌ای با اتصال‌هایی به مساحت مثبت، جدایی این دو بار از بقیهٔ طیف با نامساوی هندسی قابل بررسی است. [قضیه و اثبات](docs/TWO_MECHANISMS.md) · [راهنمای فارسی](docs/SUMMARY_FA.md)

## Load localization and the price of an unavailable installation strip

[Manuscript §§8.42–8.44](manuscripts/optimal-connector-placement.md) give the latest reference results. All stresses below are increments in MPa above free buckling.

| Overlap and clearance in mm | Certified unique extreme rows | Strict enclosure of the rigid increment |
|---|---:|---:|
| $(20,5)$ | $0<d\le0.019639$ | $(0.020833,0.021055)$ |
| $(40,10)$ | $0<d\le0.013909$ | $(0.015688,0.016048)$ |

- [F14–F17](docs/FINITE_LOAD_PLACEMENT.md) and [C21](docs/AREA_CERTIFICATES.md) bound the remaining search for an area band in stress and total stiffness. Its existence in the residual intervals is undecided.
- [A35–A38](docs/AREA_FORMATION.md) recover the surface density on positive bands from the fifth-order cost of excluding a narrow strip. For an interior row with the A38 hypotheses the leading cost is quadratic or cubic in the half-width according to the curvature of the exposure.
- [U56–U58](docs/FINITE_PITCH_CONTACT.md) extend the elementary interval to $8e^{-17/10}$ and show where pitch mixing strictly improves uniform staggering.
- [G47–G51](docs/GENERAL_SPECTRAL_CONTROL.md) treat hard continuum Coulomb steps with measure reactions and a continuous-time vector limit under a separate compliance condition.

## Earlier analytical results

- [Manuscript §§8.39–8.41](manuscripts/optimal-connector-placement.md) and [F13](docs/FINITE_LOAD_PLACEMENT.md) certify a pure pair of extreme rows for $0<\sigma-\sigma_0\le0.01635$ MPa at $(o,e)=(20,5)$ mm and through $0.01065$ MPa at $(40,10)$ mm. Both are sufficient intervals. The sign of the whole-load area statistic outside them remains open.
- [U43–U48, U51–U55](docs/FINITE_PITCH_CONTACT.md) include the odd-mode correction in the sparse limit, extend the elementary staggered optimum through $8\exp(-19/10)$ and specify an absolutely convergent series with finite terms and error bounds at every positive ratio.
- [U49–U50](docs/ALL_TARGET_DISCRETENESS.md) give the fixed-target reaction equivalent under A1 and an explicit coefficient for square-integrable line pressures. [G45–G46](docs/GENERAL_SPECTRAL_CONTROL.md) prove that even fixed negative dimension does not select a universal exponent.
- [G39–G44 and §16.5](docs/GENERAL_SPECTRAL_CONTROL.md) treat pressure-dependent friction in specified histories, including switches, an exact scalar continuous-time law and a continuum obstruction. The distinction between a residual singularity and a conservative buckling load matters.

[Verification record](docs/BENCHMARKS.md) · [Assumptions and unresolved issues](docs/AUDIT.md)

## Free boundaries, feedback and moving pressure

- [H18–H22](docs/UNIFORM_GRAPH_PLATES.md) give four analytic switches between five optimal supports for a small-contrast bilateral two-sheet family under uniform compression. The inputs include an open set and an equal-material example with unequal thicknesses. The two positive-area regimes have an inverse-square cost. The other three have an inverse-cube cost.
- [G17–G20](docs/GENERAL_SPECTRAL_CONTROL.md) treat finite catalogues without lower bounds on the budget fractions. G21–G24 give the local second-order price of changing contact, including an explicit rotational term for a moving line and a prescribed-threshold slip law.
- [C18–C19](docs/AREA_CERTIFICATES.md) and [manuscript §8.31](manuscripts/optimal-connector-placement.md) improve the area test and joint continuity for the original staggered unilateral pair. Its all-load sign is still open.

## One-sided rigid modes and contact resolution

[General price G25–G34](docs/GENERAL_SPECTRAL_CONTROL.md) · [Plate estimates A24–A27](docs/AREA_FORMATION.md) · [Strict curvature A28–A31](docs/ALL_LOAD_PLACEMENT.md) · [Contact checks U15–U17](docs/ALL_TARGET_DISCRETENESS.md) · [Manuscript §§8.32–8.34](manuscripts/optimal-connector-placement.md)

For finite homogeneous linear contact constraints and a finite connector catalogue, the destabilizing sign of the rigid reactions determines the endpoint and the sharp inverse price even when rigid modes cannot be reversed. A continuous contact set can instead require cubic or other powers with just one spring. In the staggered plate model every finite set of pointwise nonpenetration checks raises the optimal budget when the full displacement space is retained. The original reference cases have a strictly ordered exposure parameter and a stronger [joint continuity estimate](docs/AREA_CERTIFICATES.md). Actual occurrence of a positive band over their whole load interval remains unresolved.

## Further analytical results

| Question | Result and scope |
|---|---|
| Can an optimal row drift slightly away from a cut near the ceiling? | [A21–A23](docs/AREA_FORMATION.md) force actual endpoint atoms and exclude other support through every fixed multiple of the layer width. [C16–C17](docs/AREA_CERTIFICATES.md) bound the diffuse part over a whole load interval. |
| What if the transmitting graph splits? | [H10–H11](docs/GRAPH_PLATE_DESIGN.md) give the sharp coefficient and count split for every H1 input. The complete bipartite lower formula is sharp exactly when both group sizes reduced by their gcd are Eisenstein norms. |
| Can uniform axial compression yield area support? | [H12–H16](docs/UNIFORM_GRAPH_PLATES.md) construct free-edge sheets with positive Poisson ratios and compulsory area **and** rows. [H17](docs/UNIFORM_GRAPH_PLATES.md) allows prescribed Poisson ratios with a shaped axial resultant. |
| Can stiffness change the stress field? | [G11–G14](docs/GENERAL_SPECTRAL_CONTROL.md) give the coupled state dual, finite limits and signed rigid correction. Larger stiffness can lower the first load. |
| What changes for folded walls? | [G15–G16 and §10](docs/GENERAL_SPECTRAL_CONTROL.md) treat compatible line traces, normal nonpenetration, elastic slip over finite footprints, and conditional reaction and pressure tests. |

The two unilateral reference examples have no area part over their certified near-onset increments. The existence of a band elsewhere in their attainable intervals remains open. The analytic results have not undergone independent peer review.

## General target theorem and multicomponent plate application

[Reachability, duality, reactions and spectral counts G1–G10](docs/GENERAL_SPECTRAL_CONTROL.md) · [Plate graphs, cycles and sharp count constants H1–H9](docs/GRAPH_PLATE_DESIGN.md)

With prescribed prestress and a compact family of bounded connector observations, any strict subceiling target admits a finite design under G1's gauge hypothesis. For a bilateral rigid first cluster the least measure dominating its squared reactions gives the exact limit of $(d-s)K(s)$. A zero value permits finite endpoint attainment. An infinite value rules out a finite inverse-first-power coefficient. The finite-port formula also counts multiple modes at poles.

The plate example uses a tailored prestress and free longitudinal edges. The summed optimal stiffness is forced to occupy the interior band. For two equal classes of $m$ sheets with every cross connection allowed, equal rigidity $D_s$, band area $A$ and total continuous cost $K$, H9 gives
$$
 K_N-K\sim\frac{2m\mathcal Q_2 A K^2}{D_s N^2}.
$$
These assumptions differ from the unilateral overlapping-sheet benchmark. Its reference-case band occurrence remains undecided.

| Research question | Derivation or record |
|---|---|
| How much stiffness does allowing only N screws cost when their positions are free across the lap? | [Sharp free-placement theorem near bilateral onset](docs/FREE_PLACEMENT.md) · [Matrix proof and affine observability](docs/MULTIROW.md) |
| Which global contact minima exist and where can they touch? | [Affine correction, orbit selection and edge pressures](docs/CONTACT_AFFINE.md) |
| How are first loads and long-wavelength Green responses identified? | [Spectral certificates](docs/SPECTRAL_CERTIFICATES.md) · [Closed-form strip resolvent with enclosures](docs/STRIP_RESOLVENT.md) |
| How do finite screws split a close pair of modes? Which folded section satisfies the hypotheses? | [Uniform two-mechanism theorem and four-piece isolation proof](docs/TWO_MECHANISMS.md) |
| Which modes are invisible, what ceilings follow, and which stiffness designs meet a given target? | [Energy spaces, observation, inverse design and discreteness](docs/THEORY.md) |
| What changes when overlapping angle mid-surfaces are separated? Where does the count–stiffness crossover enter? | [Four-angle derivations, source pages and bounds for stages 24–28](docs/STAGES_24_28.md) |
| How do the intermediate cell, full-field spectral and finite-footprint derivations connect? | [Stages 29–30, 39–44](docs/STAGES_29_44.md) · [Stages 31–38](docs/STAGES_31_38.md) · [Stages 45–46](docs/STAGES_45_46.md) |
| How does unilateral contact alter stiffness demand, patch width and cumulative pressure? | [Contact budget and onset](docs/CONTACT.md) · [Inner pressure and two-dimensional confinement](docs/CONTACT_PATCH.md) |
| Which loads were reported, which checks were run, and which claims remain conditional? | [Benchmark ledger](docs/BENCHMARKS.md) · [Claim audit](docs/AUDIT.md) · [Verification record](verification/TEST_RESULTS.md) |

The free-edge Green function is available as a short [reference implementation](verification/green_reference.py) with [derivation and edge conventions](docs/GREEN_FUNCTION.md) and [regression instructions](verification/README.md). It evaluates a closed-form strip response. The research uses separate boundary conditions for the periodic overlapping plates, the periodic four-angle section and the clamped four-piece isolation example.

For the history, see the [research record](docs/RESEARCH_RECORD.md), [source inventory](docs/PROVENANCE.md), [open mathematical questions](docs/ROADMAP.md) and [project instructions](AGENTS.md).

[Vector screw cost, edge-force imbalance and four-angle moment certificates](docs/THREE_EXTENSIONS.md)

[Five analytical steps, including the global contact mass and width under an odd-sector gap](docs/FIVE_STEPS.md)

## Latest analytical completion

- [Sharp free-placement cost with active unilateral surface contact](docs/CONTACT_DISCRETENESS.md): matching arbitrary-layout lower bound and feasible grid upper bound at fixed positive clearance near onset.
- [Explicit bilateral onset certificate](docs/FREE_PLACEMENT.md#4-a-quantitative-sufficient-bilateral-onset-radius), [rectangular carrier and mixed-power results](docs/RECTANGULAR_MIXED.md), and the full periodic cell limit in [Stages 29–44](docs/STAGES_29_44.md).
- [Validation and sector certificate requirements](docs/VALIDATION_PROTOCOL.md): four-angle source geometry and physical data remain incomplete; these are not claims of new FE/experimental validation.

[Coupled mixed-order vector theorem, rectangular carriers, minimax row allocation and uniform polarization crossover](docs/RECTANGULAR_MIXED.md) (sections 4–9). The sharp result covers prescribed rows and arbitrary longitudinal station layouts in the specified bilateral elastic model; it does not yet establish free transverse vector placement.

## Free vector placement and singular design continuation
- [VECTOR_FREE_CONTACT](docs/VECTOR_FREE_CONTACT.md): global free transverse/longitudinal vector theorem on an exposed continuous design, including homogeneous contact cones and auxiliary correction measures. Faster active powers under quantitative growth.
- [SINGULAR_DESIGNS](docs/SINGULAR_DESIGNS.md): nonunique/boundary continuous budgets, exact curvature-induced next exponent in a model pencil, and uniform closing carrier-gap matrix law.
- [FOOTPRINT_TRANSITION](docs/FOOTPRINT_TRANSITION.md): explicit Bessel-integral count-radius grid transition and conditional folded interior symbol; nonparallel normals may eliminate the fast physical port.
- [SPECTRAL_CERTIFICATES](docs/SPECTRAL_CERTIFICATES.md): new eight-state work-conjugate wall transfer and independent high-harmonic screen. Historical four-angle decimal roots and physical validation remain unverified.

## All-leading-order spectral design
[HIGHER_ORDER_DESIGN](docs/HIGHER_ORDER_DESIGN.md) proves an arbitrary-longitudinal-layout count-dilation equivalence to a finite effective matrix optimization for prescribed vector rows. With rational symbol powers and the paired-sign positivity hypotheses, a rational first nonzero exponent and positive coefficient follow, even with nonunique/boundary continuous optima and vanishing first-order sensitivity. It contains a sharp synthetic 16/3 example with port powers 4 and 6, and a retained-soft-mode extension. [VECTOR_FREE_CONTACT §7](docs/VECTOR_FREE_CONTACT.md) now also covers quadratic transverse exposure under operator-norm differentiability and paired-sign block assumptions. These statements concern leading excess, not a complete Puiseux series of the original continuum design.

## Mechanical realization, exclusion and eccentricity crossover
[MECHANICAL_REALIZATION](docs/MECHANICAL_REALIZATION.md) gives a necessary active-space criterion for fractional powers, a fully specified vector two-strip benchmark with global free longitudinal/transverse placement, exact disk-averaged complementary transfer and a conservative onset radius. At fixed geometry its leading exponent is 6 without eccentricity and 4 with opposite face offsets; a uniform small-eccentricity/count crossover and an explicit derivative-level sufficient criterion for a fixed-section fractional 4s/3 law are proved separately. A 16/3 power in the joint lever-arm limit is not a fixed-section realization. The actual fixed physical fractional geometry remains open.

## Fixed continuum inverse realization and symbol correction

[INVERSE_MECHANICAL](docs/INVERSE_MECHANICAL.md) constructs a fixed six-strip hybrid continuum with the exact 16/3 leading law and explicit coefficient, using passive distributed lever beds, a rigid reaction frame and compound common-budget two-output stations. It proves a no-go result for the corresponding ordinary pairwise identical-copy coupling architecture; a conventional unsupported screw-only section remains open. [PRESTRESSED_DISK_SYMBOL](docs/PRESTRESSED_DISK_SYMBOL.md) corrects the membrane principal symbol when translational membrane initial-stress work is included, with elementary arctangent integrals and updated two-strip coefficients.

## Sharp fractional detuning and self-equilibrated compatibility
[FRACTIONAL_DETUNING](docs/FRACTIONAL_DETUNING.md) proves the joint slow-load/count crossover, fixed detuning powers 6 or 4, the small-positive-detuning quartic coefficient and a constrained sextic allocation on the strictly slack side. [SELF_EQUILIBRATED_CEILING](docs/SELF_EQUILIBRATED_CEILING.md) derives connector-independent compatible-field ceilings for ordinary aligned face translations, including an explicit two-by-two certificate and a full transverse characteristic determinant for coincident elastic/stress centroids. A conventional screw-only fractional geometry is still not constructed. The new quantitative scale illustrates the fragility of the tuned hybrid example.

## Inner detuning and certified compatible ceiling
[INNER_DETUNING](docs/INNER_DETUNING.md) resolves the previously singular boundary on the finer N^-9/2 detuning scale. The actual disk has an oscillatory |m|^-9/2 slow compliance term, producing a residue-dependent sharp grid law. On the exact boundary path and a larger specified interval the grid upper and arbitrary-layout lower bounds match at exponent 6. [SELF_EQUILIBRATED_CEILING §§6–8](docs/SELF_EQUILIBRATED_CEILING.md) derives unequal-centroid coupled transfer, work-conjugate folded junction maps and an exact compatible-subspace spectrum for the physical-offset shifted lap. The first compatible stress is enclosed by directed rational arithmetic in (2.7635332369185689, 2.7635332369185690) MPa. This is a connector-independent upper bound, not the finite-stiffness optimum or a proof of target attainability.

[Analytical manuscript: Optimal Connector Placement for Buckling of Overlapping Plates with Unilateral Contact](manuscripts/optimal-connector-placement.md)


[Directed-interval scalar contact verification](verification/analytical_validation/CERTIFIED.md): fixed-target continuous and aligned-grid budgets, analytic Fourier tail bounds, global continuous placement certificate for the reference geometry and independent bilateral comparison. This is not FE or experimental validation.

[Independent finite-strip validation](verification/analytical_validation/FINITE_STRIP.md) adds conforming transverse cubic Hermite/Fourier energy assembly, curvature conditioning, separate mesh and harmonic refinements, and twelve exact one-sided full-contact trial certificates. The manuscript §8.4 reports both the full-continuum directed bounds and the independent finite-strip diagnostics, including truncation errors. No shell/solid FE or physical test is claimed.


## Extended overlap verification

The [extended verification](verification/analytical_validation/EXTENDED_CHECKS.md) adds a second full-continuum overlap geometry, symmetry-compatible staggered contact grids, an offset-dependent bilateral formula and independent full-field plate FE checks. Manuscript sections 8.5–8.6 report the results.

[Finite-load global placement continuation](docs/FINITE_LOAD_PLACEMENT.md): exact critical-exposure mixture criterion, closed budget and stable-energy bounds, directed sufficient intervals through 2.7e-4/5.4e-4 MPa for continuous placement, smaller contact-free intervals for the sharp discrete law, and identical invisible ceilings with closed Rayleigh upper bounds. No sharp first interior placement transition claimed.

[All-load placement and inverse design](docs/ALL_LOAD_PLACEMENT.md): uniform symmetry screen for arbitrary symmetric stiffness measures, exact design-variable elimination and Green-matrix budget limits, common ceiling root and divergence lower bound, and constructive exact first-transition criterion. The two reference geometries pass the all-range odd screen; the actual first transition for the two reference clearances is unresolved. The universal claim fails in the singular-clearance class below.

[Singular-clearance placement counterexample](docs/EDGE_CLEARANCE_TRANSITION.md): the universal all-load extreme-pair claim is false. Nonzero compatible interface moment produces a full-domain admissible trial and strictly better feasible interior area design for sufficiently small positive clearance. General long-wave proof and explicit directed example; practical clearances and exact transition remain unresolved.

[Sharp singular-clearance law](docs/SINGULAR_CLEARANCE_LAW.md): rigorous full-cone rotational line limit, complete stiffness-clearance crossover, exact inverse-square row budget coefficient for every fixed target between the ceilings, global budget convergence and sharp relative inefficiency. Includes executed bilateral Schur/one-sided trial bounds; fixed practical clearance transition remains open.

### First loss of two-row optimality and joint connector limits

For strictly separated edge and compatibility ceilings the first loss stays strictly below the edge-ceiling increment as clearance vanishes. The proof gives both a finite-clearance stress bound and a positive separation in terms of geometry and stress certificates. [First-transition theorem](docs/FIRST_LOSS_BEFORE_EDGE_CEILING.md).

For two extreme rows the sharp continuous inverse-square coefficient survives along the joint count/clearance paths (J1); other paths are infeasible even with rigid springs. The unrestricted-strip budget has a finite path-independent limit at the same target. [Joint count and clearance](docs/JOINT_COUNT_CLEARANCE.md).

[Logarithmic minimum count and critical-regime bounds](docs/LOGARITHMIC_COUNT_CAPACITY.md): arbitrary-layout supercritical collapse, Theta(log(L/epsilon)) least feasible extreme-row count, and explicit two-sided equal-grid series-compliance bounds. The following continuation sharpens both bounds.

### Sharp extreme-row design law

[Critical capacity and optimal count](docs/SHARP_CRITICAL_CAPACITY.md) · [Compatible moment expansion](docs/ROTATIONAL_CEILING.md) · [Manuscript §§8.14–8.15](manuscripts/optimal-connector-placement.md)

For a fixed target strictly between the edge and compatibility ceilings, the least feasible number of point connectors on the two approaching rows satisfies
$$
 N_{\min}\sim\frac{2L A\kappa_\star}{\pi D_s}\log(L/\epsilon),
 \qquad A=\frac14+\frac6{12-(1+\nu)^2}.
$$
Equal grids attain the limiting optimum against arbitrary two-row layouts. The proof also gives the additional compliance at finite critical ratio, and the compatible moment determines the leading coefficient as the target subsequently approaches the upper ceiling. The macroscopic input at a general target is the root of S2. Finite feasibility exactly at the logarithmic threshold and the first placement transition at the reference clearances remain open.

### Fixed clearance, target approaching the rigid ceiling

[Full proof and density variants](docs/FIXED_CLEARANCE_CEILING.md) · [Point-count proof](docs/FIXED_CLEARANCE_COUNT.md) · [Manuscript §§8.16–8.18](manuscripts/optimal-connector-placement.md)

Keep $0<e<o/2$ fixed. With $I(e)$ the rigid ceiling, $S=-I'_+(e)>0$, $\Delta=I(e)-\sigma_\star$ and $D_r=D_s/2$,
$$
 K_R^\star\sim K_\infty^\star\sim\frac{3LD_r S^3}{2\Delta^3},
 \qquad K_N^\star/K_\infty^\star\to1
 \ \Longleftrightarrow\ N\Delta/(LS)\to\infty .
$$
The inverse cube holds with free transverse placement and also with two continuous extreme rows. Uniform area distribution instead costs an inverse fourth power. The rigid input admits a volume formula and a convergent matrix construction. The following continuation treats a finite positive count-to-layer ratio. Clearance stays fixed throughout it.

### Universal count transition and zeta correction

[Finite-ratio capacity](docs/FINITE_RATIO_CAPACITY.md) · [Explicit bounds and exponential refinement](docs/DENSE_CEILING_CORRECTION.md) · [Manuscript §§8.19–8.20](manuscripts/optimal-connector-placement.md)

With nominal spacing $d=2L/N$ and scaled budget $w=Kd^3/(2LD_r)$, the optimal stress deficit divided by $Sd$ tends to a universal function $C_Y(w)$. Separate functions cover unrestricted sites and the extreme pair. M3 gives the least feasible count prefactor and inverse law by ordered finite-matrix limits. At the dense end, with $c=(3/4)^{1/3}$,
$$
 (C_Y(w)/c)^3=w^{-1}+\zeta(3)/(16\pi^3)
 +O\!\left(w^{-2/3}e^{-\pi w^{-1/3}/16}\right).
$$
The coefficient matches the near-onset theorem in an iterated high-target limit. No equality of the two placement classes for general finite ratio, elementary best pattern or uniform moving-clearance error is claimed.

### Fixed targets throughout the attainable interval

[Main proof and design sensitivities](docs/ALL_TARGET_DISCRETENESS.md) · [Regularity at contact and optimal support](docs/CONTACT_TRACE_REGULARITY.md) · [Manuscript §§8.21–8.23](manuscripts/optimal-connector-placement.md)

At fixed positive clearance and any fixed stress strictly between free buckling and the rigid ceiling, the scalar optimum is unique. If its transverse distribution consists of rows with total stiffnesses $b_i$, including countably many rows, then
$$
 \lim_{N\to\infty}N^3(K_N^\star-K_\infty^\star)
 =\frac{\zeta(3)L^2}{16\pi^3D_r}\left(\sum_i\sqrt{b_i}\right)^4.
$$
The square-root fractions give the limiting count allocation. A nonzero area density has the sharp inverse-square law below. The proof permits contact at a row and imposes no separation on competing points. The continuous support must still be determined for the target in question. U12 gives a convergent finite-LP evaluation rule and U14 treats load and clearance sensitivity at ties.

### Formation of area bands and their sharp cost

[Formation test and persistence](docs/AREA_FORMATION.md) · [Cost and count proof](docs/SHARP_AREA_DISCRETENESS.md) · [Planar factor](docs/PLANAR_CUBATURE_CONSTANT.md) · [Input certificates](docs/AREA_CERTIFICATES.md) · [Manuscript §§8.24–8.26](manuscripts/optimal-connector-placement.md)

At a fixed attainable target, two distinct exposure maxima in the same positive component of the normalized residual (A15) are necessary and sufficient for nonzero area mass. With optimal area density $\rho=f/L$ and $J=\int_{\mathcal P}\rho^{2/3}$,
$$
 \lim_{N\to\infty} N^2(K_N^\star-K_\infty^\star)=
 \frac{\mathcal Q_2}{D_r}J^3,\qquad
 0.003517<\mathcal Q_2<0.003712 .
$$
For $J>0$ the normalized count distribution converges to $\rho^{2/3}/J$ per unit area, even if some of the stiffness remains on rows. P7 gives a series with certified tails for the planar factor. C15 separately encloses the structural input. The following evaluation uses an additional external theorem.

## Exact triangular factor and local connector design

[Planar proof P8–P12](docs/PLANAR_CUBATURE_CONSTANT.md) · [Plate transfer D7–D8](docs/SHARP_AREA_DISCRETENESS.md) · [Manuscript §§8.26–8.28](manuscripts/optimal-connector-placement.md)

Using the cited sharp Gaussian minorant theorem with a comparison cell of area $\sum a_i^2$ for unit total mass gives
$$
 \mathcal Q_2=\frac{3L(2,\chi_{-3})}{64\pi^2}
 =0.0037107414964353046\ldots .
$$
At a fixed target with a positive area component, almost all sites by count in a leading-order optimal sequence have locally triangular patches up to rotation. The individual stiffness scales as $J\rho^{1/3}/N$ and the nearest pitch as $\sqrt{2J/(\sqrt3 N\rho^{2/3})}$. Identical springs incur a strict leading penalty for mixed support or nonconstant positive density. These statements leave occurrence at the two reference geometries and exact finite layouts undecided.

## How many points must check contact?

At fixed positive clearance and fixed load in the strict edge-contact onset regime, [the joint count theorem](docs/SHARP_CONTACT_SAMPLING.md) gives an additive check cost $C_Z\log(m)/m^3$ alongside the physical spring cost $C_N/N^3$. Keeping the spring coefficient unchanged requires and suffices that $m/[N(\log N)^{1/3}]\to\infty$. The [pressure inversion](docs/CONTACT_PATCH.md) gives the tip factors with a convergent series. This concerns constraints sampled on the full displacement space, with no springs on free edges.

## Simultaneous onset and count limits

At fixed clearance on the symmetric stable onset branch the governing count ratio is $r=mW/L$. [U24–U28](docs/SHARP_CONTACT_SAMPLING.md) give a uniform two-sided estimate through $r=1$. When $r\to\infty$, the leading check term uses $\log r$ in place of $\log m$. When $d\log m\to0$, it is of order $d/m^2$ in fixed units. [Manuscript §8.36](manuscripts/optimal-connector-placement.md) states the resulting necessary and sufficient count condition and a closed formula for the edge gap outside a shrinking patch.

## Finite-pitch coefficient and spectral coverage

[Manuscript §§8.37–8.38](manuscripts/optimal-connector-placement.md) now separate three results.

- [U29–U39 and U56](docs/FINITE_PITCH_CONTACT.md) give the joint coefficient for every positive finite limit of $r=mW/L$. For $r\le8\exp(-17/10)$ the coefficient is $r^2/8+(3/2)(\log(8/r)-3/2)$ and staggered checks attain it after aligning patch centers. U54 solves the staggered pressure problem through $16\exp(-3/2)$. U55 rules out continuing that elementary global formula above $8\sqrt{2}\exp(-3/2)$.
- [U40–U42](docs/ALL_TARGET_DISCRETENESS.md) characterize convergence for prescribed checks at every fixed strict A1 target. [G35–G38](docs/GENERAL_SPECTRAL_CONTROL.md) give the spectral coverage criterion and a finite matrix test for general assemblies.
- [A32–A34](docs/AREA_FORMATION.md) reduce the positive-band residual to second derivatives and a conserved transverse quantity. The actual signs for the two reference geometries remain open.

[Finite-count and mixed-support continuation](docs/FINITE_COUNT_CLOSURE.md): F18 improves the two reference strict row intervals to increments 0.019662 and 0.013938 MPa; X1–X2 give compact-target uniform mixed-order bounds, X3–X5 a fixed-level equal-strength arithmetic law and sharp commensurate recovery, X6–X9 explicit finite-count spatial errors and exact closed limits. H8/M3 equality-limit paths can have opposite feasibility. Remaining reference area signs and sharp crossover/cell optimizers are explicitly not resolved.

[Further finite-pitch comparison U59](docs/FINITE_PITCH_CONTACT.md#16-a-further-elementary-interval-by-retaining-the-full-exterior-logarithm-u59): elementary optimum through r<=8 exp(-1.69), with the exact-logarithm deficit bound and executed rational box certificate; remaining endpoint and optimizer not determined.

[Capacity and separated crossover continuation](docs/SEPARATED_CROSSOVER.md): M5 strengthens the universal rigid lower bound; A39–A40 give support stability and onset screening; T8 and X10 give a sharp algebraic separated-profile crossover; D9 gives equal-strength recovery for a uniform pure band. The actual reference area signs, concentrating/attached crossovers and exact cell optimizers remain open.

[Free-location equal-strength arithmetic](docs/FINITE_COUNT_CLOSURE.md): X11–X13 establish that moving sites freely does not remove count rounding for fixed finite pure-row optima; odd exact counts in the certified two-row reference intervals have inverse-square excess, even or at-most counts recover the inverse-cube law. Sharp odd prefactor and mixed/variable area recovery are open.

[Direct segment and contact-grid certificates F19–F21](docs/FINITE_LOAD_PLACEMENT.md): strict reference two-row increments through 0.019720 and 0.014020 MPa; effective full-cone contact-grid Green error and budget-root enclosures. [Bias-subtracted odd-count law X14–X16](docs/FINITE_COUNT_CLOSURE.md): the residual after the exact continuous imbalance price has the symmetric sharp inverse-cube coefficient, and nearest integer counts are necessary even with free site positions. Actual remaining reference signs and bias quadratic prefactor are not evaluated.


**Continuation F22, D10–D13 and X17–X21 (supersedes the corresponding open-status statements above).** [F22](docs/FINITE_LOAD_PLACEMENT.md) extends the certified strict extreme-pair increments to 0.019770 and 0.014090 MPa with actual directed interval checks and necessary remaining budget floors 13389 and 1702 N/mm. [D10–D13](docs/SHARP_AREA_DISCRETENESS.md) give matching equal-strength area recovery for finitely many separated bands with continuous density bounded away from zero, allowing finitely many additional row atoms and at-most counts; the triangular sharp equality uses input G. [X17–X21](docs/FINITE_COUNT_CLOSURE.md) give a general critical-cone bracket, an exact odd-count quadratic coefficient for regular edge contact or finite isolated points, a curvature-corrected coefficient for nondegenerate interior curves, and a closed free-mode formula for the actual near-onset reference edge branch. These do not settle the full-load reference area sign, general degenerate contact, concentrating/attached crossover, infinite or vanishing-density support, or the remaining exact cell optimizers. The external Gaussian-minorant theorem statement and its actual Lean solution entry point have been checked against a pinned source, without an independent proof/build audit.

## First paper, §§8.57–8.59

- [F23](docs/FINITE_LOAD_PLACEMENT.md) and [C22](docs/AREA_CERTIFICATES.md) certify the extreme pair through increments 0.019790 and 0.014120 MPa for $(20,5)$ and $(40,10)$ mm. The two remaining high-load strips still need an actual exposure sign.
- [U60](docs/FINITE_PITCH_CONTACT.md) proves the elementary staggered coefficient through $8\exp(-8/5)$ by retaining a Gaussian test of quadratic work.
- [D14–D19](docs/SHARP_AREA_DISCRETENESS.md) treat finite connected components with attached rows and specified vanishing densities. Subject to the scalar equality input G, a fixed allowance of $B$ unused equal springs suffices to attain the area coefficient at all large counts exactly when the component fractions have a common denominator at most $B+1$. See [the manuscript](manuscripts/optimal-connector-placement.md) for the fixed-target assumptions.

## First paper, §§8.60–8.61

[The count coefficient](docs/SHARP_AREA_DISCRETENESS.md) uses the projected complementary energy of the full sheets. For regular contact and no spare maximizing levels, D20–D24 give the integer penalty for free rows or finitely many connected components under the stated density assumptions. A Schur complement eliminates the redistribution variables for linear critical spaces. The sharp area equality retains input G. [F24](docs/FINITE_LOAD_PLACEMENT.md) extends the reference row-only certificates to 0.019810 and 0.014138 MPa. [U63](docs/FINITE_PITCH_CONTACT.md) proves the elementary staggered coefficient up to $8\exp(-79/50)$. See [the manuscript](manuscripts/optimal-connector-placement.md) and [current limitations](docs/ROADMAP.md).

## Two screws versus two continuous rows

[Manuscript §§8.62–8.63](manuscripts/optimal-connector-placement.md) give a fixed-count counterexample in both benchmarks. Near onset two equal screws half a period apart on the midline beat every two-screw arrangement on the extreme rows. Six screws are needed to match the continuous initial slope. For **continuous** placement [F31](docs/FINITE_LOAD_PLACEMENT.md) extends unique extreme-pair optimality through increments of 0.019945 and 0.014330 MPa. The sign closer to the rigid ceiling remains [open](docs/ROADMAP.md).

## Small balanced layouts and continuous placement

[Sections 8.64–8.65](manuscripts/optimal-connector-placement.md) determine initial slopes for three to five sites when each occupied row has zero first Fourier moment. At five identical sites the regular middle pentagon beats the balanced extreme split near onset. [F35–F36](docs/FINITE_LOAD_PLACEMENT.md) give an unrestricted small-count deficit and extend continuous row optimality through 0.020055 and 0.014470 MPa. See [the roadmap](docs/ROADMAP.md) for scope.

## First paper updates

[Sections 8.66–8.68](manuscripts/optimal-connector-placement.md) and [F37–F42](docs/FINITE_LOAD_PLACEMENT.md) solve the unrestricted three- and four-site leading problems. Five identical screws in a shifted triangle and an extreme pair beat both all-middle and all-extreme layouts. The five-site optimum with variable strengths is exact outside a central median strip. See [C26](docs/AREA_CERTIFICATES.md), [D25–D26](docs/SHARP_AREA_DISCRETENESS.md), [U65](docs/FINITE_PITCH_CONTACT.md) and the [current scope](docs/ROADMAP.md) for the continuous, equal-count and pitch results.


## General theory continuation: recovered stages through 501

The analytical continuation beyond G54 is indexed in [the general theory](docs/GENERAL_SPECTRAL_CONTROL.md#23-research-continuation-through-stage-501). It contains:
- [G55–G178](docs/GENERAL_SPECTRAL_CONTROL_EARLY_CONTINUATION.md): onset Schur reduction, second-order count costs, dual and directional tests, full-strip Green matrices, force aliasing, and conic contact cells (reconstructed from the retained record).
- [G225–G292](docs/GENERAL_SPECTRAL_CONTROL_CONTINUATION.md): global stiffness repair, dimension/order law, sharp scalar localization, directional shear reduction, contact compatibility, and exact finite-count reciprocal price.
- [G293–G304](docs/GENERAL_NORMAL_SHEAR_SATURATION.md): exact membrane elimination, spectral saturation, graph rank, algebraic price and necessary/sufficient finite-price test.

The exact source sequence G179–G224 was not recovered. These are research documents, not unconditionally proved extensions of the published-paper scope. See [audit](docs/AUDIT.md), [provenance](docs/PROVENANCE.md) and [roadmap](docs/ROADMAP.md) for hypotheses, corrections and open problems. The planar constant uses the existing pinned external Gaussian theorem; the fixed-layout shear result does not depend on it.

## Joint connector count and shear stiffness (G305–G311)

The [normal–shear continuation, §§8–12](docs/GENERAL_NORMAL_SHEAR_SATURATION.md) proves the strict-target joint hard-shear optimal-value limit, uniform compliance spectral tails and weighted saturation criteria, with an exact abstract counterexample to a universal additive two-parameter rate. Physical plate-specific rates and finite-load optimal positions remain open.

## Common-space and physical row shear (G312–G319)

[Normal–shear §§13–19](docs/GENERAL_NORMAL_SHEAR_SATURATION.md) gives an exact common-space resolvent, general joint energy bound, physical free-edge periodic row compliance and alias formulas, arithmetic-dependent upper rates, a sharp fixed-harmonic correction and a conditional target-price enclosure. No universal optimized sharp rate is claimed.

## Stable-slice transfer and hard-field regularity (G320–G328)

[Normal–shear §§20–25](docs/GENERAL_NORMAL_SHEAR_SATURATION.md) gives a general stable-slice price bound without full-space uniform shear convergence, and a derived contact-driven Fourier decay and joint upper rate on the physical single permitted periodic row. Rational footprint: O(N^-3+tau^-3/4); arbitrary width: explicit convergent modulus. Sharp global full-overlap rates remain open.

## Two-sided hard-price bounds and force recovery (G329–G336)

[Normal–shear §§26–32](docs/GENERAL_NORMAL_SHEAR_SATURATION.md) establishes a hard dual and exact excess identity, unrestricted-overlap periodic count lower bound, finite-shear residual lower bound and general finite-site hard-force recovery with optimal certificate weights. No membrane lift or full-support hard optimum required for recovery; sharp physical joint coefficients remain open.

## Hard optimum uniqueness and intrinsic row/area structure (G337–G342)

[Normal–shear §§33–37](docs/GENERAL_NORMAL_SHEAR_SATURATION.md) proves unique hard normal measure under the shear-invisible multiplier variation, and an exposure-based row/area decomposition without singular continuous transverse mass for the scalar-decoupling periodic parallel-plate class. Positive area mass gives an unrestricted-placement N^-2 lower bound. Actual support and sharp upper rates remain open.

## Finite shear, network compatibility and intrinsic onset structure (G343–G348)

[Normal–shear §§38–43](docs/GENERAL_NORMAL_SHEAR_SATURATION.md) gives finite-shear normal-weighted identification, exact pointwise co-oriented network multiplier compatibility, transverse sign diagnostics, the general hard onset derivative and a conditional finite-row theorem near onset. Actual benchmark sign/curvature and sharp joint rates remain open.

## Joint mechanical sensitivity and structural transitions (G349–G355)

G349–G355: exact continuous-price finite increments and joint directional sensitivities, hard-limit dual exposure convergence, O(price excess) TV diameter of soft optima under multiplier identification, full-load weak design stability, area-mass upper semicontinuity and necessary degenerate exposure for row-to-area transitions. [Full derivations](docs/GENERAL_NORMAL_SHEAR_SATURATION.md). No universal transition load or finite-count sharp rate claimed.

## Force identification and exact exposure obstacle reconstruction (G356–G363)

G356–G363: exact finite-shear force identification and continuous uniqueness (nonperiodic and irrational rectangular periodic; invariant optimum for every width), unequal-plate finite-shear gap reconstruction, removal of hard proportional-prestress restriction, exact exposure obstacle Green certificate, necessary/sufficient positive-residual area test, and elementary symmetric constant-residual transition cell. [Full derivations](docs/GENERAL_NORMAL_SHEAR_SATURATION.md). Actual physical transition and sharp joint law remain open.

## Hard distributed reaction and network effective rigidity (G364–G369)

G364–G369: exact hard distributed reaction without proportional eccentricity, corrected-moment regularity and weak exposure reconstruction, closed effective rigidity and slip-divergence criterion, coupled co-oriented network matrix elimination, and strong quadratic dual convergence. [Full derivations](docs/GENERAL_NORMAL_SHEAR_SATURATION.md). Original averaged hard slip regularity and sharp physical transition/count laws remain open.

## Exact averaged-slip phase reduction and coupled optimal measure structure (G370–G375)

G370–G375: exact rectangular hard-slip nullspace, periodized force equilibrium, closed positive phase-coupled flexibility and local transverse exposure regularity, exclusion of singular continuous normal mass for arbitrary eccentricities in the bilateral class, explicit unilateral cross-contact obstruction, coupled density/jump recovery and common-footprint forest extension. [Full derivations](docs/GENERAL_NORMAL_SHEAR_SATURATION.md). The arbitrary-eccentricity unilateral structure and sharp physical count/shear laws remain open.

## Contact transfer, seam atoms and cyclic compatible flexibility (G376–G381)

G376–G381: diffuse/contact reconstruction and singular-mass domination, unilateral one-copy no-singular-continuous result, global corrected-flux seam atoms, cyclic quotient phase equilibrium, compatibility coercivity and bilateral cyclic row/area structure for invariant optima. [Full derivations](docs/GENERAL_NORMAL_SHEAR_SATURATION.md). General unilateral multi-copy contact and sharp joint rates remain open.

## Objective spatial ports and positive-reference spectral certificates (G382–G388)

G382–G388: sharpened singular-contact transfer, objective spatial normal–shear ports, exact rigid cycle rank, positive-reference full-cone spectral criterion, uniform compact spectral tail and exact finite-contact Gram reduction, two-sided continuum/hard convergence, and certified optimal-price brackets. [Full derivations](docs/GENERAL_NORMAL_SHEAR_SATURATION.md). The physical Green/tail evaluation and general unilateral structure remain open.

## Explicit periodic reference Green and certified tails (G389–G394)

G389–G394: compact positive reference, explicit material/geometry spectral tails, exact eight-state periodic panel Green transfer and folded assembly, certified membrane/bending Fourier tails, and Loewner-safe Green Gram spectral certificates. [Full derivations](docs/GENERAL_NORMAL_SHEAR_SATURATION.md). General nonperiodic kernels and certified benchmark evaluation remain open.

## Nonperiodic full-panel Green series and spectral certificates (G395–G400)

G395–G400 (stage 744): explicit finite rectangular extension/coercivity, exact redundant Fourier Green series without physical periodicity, residual-based Green Gram enclosure for normal points and averaged shear, non-diagonal support/fold elimination, pole-free bilateral characteristic and full-cone spectral certification. [Full derivations](docs/GENERAL_NORMAL_SHEAR_SATURATION.md). Actual physical Green benchmarks, sharp joint laws, general contact regularity and independent review remain open.

## Full-cone saturation modulus and anisotropic hardening (G401–G406)

G401–G406 (stage 779): exact scalar/two-channel deficit envelopes and endpoint regions, modulus-to-rate coefficient, contact metric regularity, finite-contact exact face selector and saturation dichotomy, fixed-layout bilateral uniform relative normal/shear reaction asymptote, and slower-power/logarithmic abstract cone counterexamples. [Proofs](docs/GENERAL_NORMAL_SHEAR_SATURATION.md). Actual continuum contact modulus and count-uniform rates remain open.

## Physical continuum-contact repair and uniform shear hardening (G407–G411)

G407–G411 (stage 806): general lineality/range shear lift, inverse shear upper rate uniform in normal stiffness, two-dimensional borderline estimates, contact-preserving point repair with one-sided bending control, conservative physical two-sheet joint saturation upper bound, and hard-field reaction lower tests. [Proofs](docs/GENERAL_NORMAL_SHEAR_SATURATION.md). Sharp normal rate and general folded contact remain open.

## Exact shear relaxation and stronger physical contact repair (G412–G416)

G412–G416 (stage 811): contact-preserving exact finite shear relaxation, uniform shear reaction control, local pressure balance, weighted Hardy/strain contraction and stronger physical point-normal repair bounds. Nonproportional and coupled parallel panels admit an inverse squared double-log upper bound; the proportional pair admits an inverse squared log upper bound. [Derivations](docs/GENERAL_NORMAL_SHEAR_SATURATION.md). Sharp physical normal rates and general inclined contact remain open.

## Critical-field decay and positive-power normal hardening (G417–G420)

G417–G420 (stage 815): scale-invariant affine contact repair, minimizing-field local energy contraction, positive-power normal upper rate uniform in shear for compatible coupled parallel panels, improved weighted normal slip/reaction bound, differentiability at hard sites and a punctured two-sheet pressure moment. [Proofs](docs/GENERAL_NORMAL_SHEAR_SATURATION.md). Exponent conservative and not numerically evaluated; sharp rates and arbitrary inclined contact remain open.

## Hard-point pressure and load-force saturation criterion (G421–G425)

G421–G425 (stage 820): compensated hard-point pressure distribution, infinite-pressure obstruction, exact finite-pressure directional normal/shear coefficient, soft pressure concentration and general load-force integral with iff inverse-rate criterion. [Proofs](docs/GENERAL_NORMAL_SHEAR_SATURATION.md). Finite physical pressure, bounded normal forces and matching upper coefficient remain open.

## Local Green singularity and uniform joint shear selection (G426–G429)

G426–G429 (stage 824): exact local logarithmic point-force expansion for finite pressure and isotropic interior disks, hard force sign/contact isolation, no atoms at finite stiffness, conditional no-concentration, and general uniform joint shear correction relative to the exact normal deficit, with bounded competition profile. [Proofs](docs/GENERAL_NORMAL_SHEAR_SATURATION.md). Finite hard pressure and sharp normal saturation remain open.

## Mechanical infinite-pressure example and quantitative spectral obstruction (G430–G433)

G430–G433 (stage 828): exact local 2D crack-contact gap and infinite pressure, unique hard gap minimizer on a clamped-trace two-sheet patch with linear shear included, exact local energy square-root and reaction fourth-root rates with explicit coefficient bounds, and a quantitative global critical-pressure tail obstruction. [Proofs](docs/GENERAL_NORMAL_SHEAR_SATURATION.md). Local patch is not a global eigenmode or a reference benchmark; sharp global rate remains open.

## Contact-tip classification and joint residual saturation (G434–G438)

G434–G438 (stage 833): a single-ray, 3/2 classification for all nonzero homogeneous subquadratic isotropic scalar contact tips; conditional transfer to actual global blow-ups and full contact-cell spectral lower coefficient, with multiple sites of the same field; general projected weak contact-residual characterization of power rates and a uniform joint inverse-rate test without a shear lift. [Derivations](docs/GENERAL_NORMAL_SHEAR_SATURATION.md). Actual reference blow-up, matching global upper law and count-uniform rates remain open.

## General force-space certificates and hard-contact refinement (G439–G443)

G439–G443 (stage 838): exact force-coordinate cone stability, static approximate force-radius and separate normal/shear saturation order equivalences, family-uniform criteria, uniform contact/spectral refinement over all stiffnesses for a fixed layout and an exact moving-layout obstruction. [Proofs](docs/GENERAL_NORMAL_SHEAR_SATURATION.md). Actual physical static modulus, sharp global mixed coefficient and layout/count uniformity remain open.

## Optimized joint budgets and constructive count recovery (G444–G448)

G444–G448 (stage 843): common-weight optimized normal/shear budget dual, static mixture rate equivalence, quadratic transport error, explicit count/budget recovery bounds and arbitrary-speed joint ceiling limit, plus closed normal-point and averaged-shear observation moduli. [Proofs](docs/GENERAL_NORMAL_SHEAR_SATURATION.md). Sharp physical mixture powers and joint coefficients remain open.

## Sharp reference moduli, count lower bounds and rate obstruction (G449–G454)

G449–G454 (stage 849): exact standard point and averaged shear observation increments, deterministic stratified count recovery, general hard-work load lower bound, conditional physical row/area count and normal budget lower bounds, and an exact finite-ceiling Lipschitz example without positive universal count/budget powers. [Proofs](docs/GENERAL_NORMAL_SHEAR_SATURATION.md). Physical hard reaction sign and sharp matching rates remain open.

## Anisotropic multicomponent contact-tip continuation (G455–G460)

G455–G460 (stage 855): pointwise graph Hessian relaxation for anisotropic/coupled plate bending (corrected by G461); two linear averaged shear channels per screw with exact membrane shorting; lower-order shear in subquadratic blow-ups; cone-valued reaction measures and a matrix Mellin angular pencil; scalar anisotropic one-ray 3/2 classification; an exact positive orthotropic tip with infinite compensated reaction; and a local square-root hardening law with conditional global spectral transfer. [Derivations](docs/GENERAL_NORMAL_SHEAR_SATURATION.md). Actual global blow-up existence and matching global coefficients remain open.

## General matrix contact-tip theorem (G461–G466)

Stage 861: compatible Fourier principal Schur reduction (corrects G455), weighted rigid/shear shorting (corrects G456), repeated-root matrix slit formula, exact one-reaction-ray exponent 3/2 from positive line compliance and complementarity, coupled two-gap example, and general square-root local cell. [Proofs](docs/GENERAL_NORMAL_SHEAR_SATURATION.md). Global homogeneous blow-up existence and general reaction topology remain open.

## General angular contact and interacting-gap exponents (G467–G472)

Stage 867: exact homogeneous angular Green representation for arbitrary finite angular reaction measures, acute-metric restriction, closed two-opposite-ray law, uncoupled three-plate local exponent 5/3, exact fixed-port linear shear compatibility and general local normal-hardening exponent beta-1. [Proofs](docs/GENERAL_NORMAL_SHEAR_SATURATION.md). Actual global eigenfield blow-up and sharp global coefficients remain open.

## Plate-chain exponents and conditional matching global powers (G473–G477)

Stage 872: two-gap reaction-direction necessity in the one-atom class; bipartite compliance theorem and exact identical m-sheet local exponent 2-1/m; hard-field growth and pressure-tail residual control; quantitative second-order spectral criterion for the full hard critical set; conditional matching joint normal/shear powers. [Proofs](docs/GENERAL_NORMAL_SHEAR_SATURATION.md). Actual hard-field regularity and the secant gap for the reference, global sharp coefficients and general contact selection remain open.

## Pressure-tail theory without global secant gap (G478–G482)

Stage 877: exact load-dependent shear shorting without G-null lift, normalized matrix fundamental kernel, pressure-tail to Hessian-growth implication, local hard replacement comparison and conditional matching global normal/shear powers without an assumed homogeneous tangent. [Proofs](docs/GENERAL_NORMAL_SHEAR_SATURATION.md). Actual uniform replacement pressure tails and global hard lower tails remain to be established.

## Mixed principal and finite-force spectral theory (G483–G486)

Stage 881: proved conservative replacement pressure tails, compatible mixed membrane-bending Fourier Schur symbol and strain kernels, anisotropic finite-pressure sign and isolation test, and conditional sharp joint first-order normal/shear coefficient over the full hard critical set. [Proofs](docs/GENERAL_NORMAL_SHEAR_SATURATION.md). The sharp actual pressure regime and count/placement laws remain open.

## Scalar radial pressure contraction and sharp force convergence (G487–G491)

Stage 886: strict logarithmic-kernel radial bound, automatic uniform mass and nonconcentration of individually finite pinned pressures, scalar anisotropic criterion, conditional sharp joint coefficient without a separate concentration assumption, and actual normal/shear force convergence with mode selection. [Proofs](docs/GENERAL_NORMAL_SHEAR_SATURATION.md). Individual finite pressure in the reference and general vector contact remain open.

## Sharp radial constant and coupled vector contact (G492–G496)

Stages 887–891: sharp exterior radial defect e/2-1, common elliptic metric, sufficient signed coupling spectral-radius criterion for finite vector pressure nonconcentration, a three-sheet material threshold, conditional sharp full-domain normal/shear saturation and actual force limits with a vector contact atom defect. [Proofs](docs/GENERAL_NORMAL_SHEAR_SATURATION.md#205-sharp-radial-contraction-and-a-common-elliptic-metric-g492-stage-887) · [Exact identity checks](verification/vector_pressure_checks.py). Individual finite pressure of actual replacements and unrestricted coupled vector contact remain open.

## Sharp inverse saturation and curvature-driven release (G497–G501)

Stages 892–896: sharp raw scalar modulus converse and limsup coefficient; general multichannel force sensitivity and anisotropic hardening profiles; inverse scaled release surfaces at exposed directions; exact zero-hard-normal-reaction counterexample with active linear shear; second-order geometric criterion. [Proofs](docs/GENERAL_NORMAL_SHEAR_SATURATION.md#211-sharp-converse-and-upper-coefficient-of-the-general-saturation-law-g497-stage-892) · [Exact checks](verification/saturation_inverse_checks.py). No unconditional physical exponent or reference finite-pressure assertion.

## Physical metric obstruction and uniform contact resolution (G502–G506)

Stages 897–901: a physical plate-gap example with vanishing pin opening but nonvanishing energy-distance to hard contact; sharp affine-cancelled O(h) sampling modulus; pressure-independent stiffness relaxation and cap; uniform contact-load rate h^min(1,2alpha/(1+alpha)) from an established normal-tail power; sufficient relative resolution schedule. [Proofs](docs/GENERAL_NORMAL_SHEAR_SATURATION.md#217-sharp-scale-obstruction-to-energy-norm-contact-repair-g502-stage-897) · [Exact checks](verification/contact_resolution_checks.py). Fixed layout and a shear-invisible uniform opening direction are required for the quantitative load estimates. Contact-test count is not screw count.

## General primal-polar certificates and uniform relative spectral brackets (G507–G511)

Stages 902–906: exact residual square on arbitrary hard slices; approximate polar decomposition at hard channels; finite uniform full-domain certificate list without an opening direction, pressure or rate assumption; explicit relative buckling brackets; sharp nonattainment example with active linear shear. [Proofs](docs/GENERAL_NORMAL_SHEAR_SATURATION.md#223-exact-primal-polar-residual-certificate-on-every-hard-slice-g507-stage-902) · [Exact checks](verification/dual_cover_checks.py). Driven solutions and polar tests still need to be constructed; no universal list-length or physical sharp exponent claim.

## Constructive spectral certificate counts and Green series (G512–G516)

Stages 907–911: ordered stiffness cells with quadratic forcing-net error; explicit full-orthant list count using the driven stiffness cap and compact spectral tail; finite Green active-set solves and full energy-convergent series; cap-free one-parameter count; certified cell checks and load envelopes. [Proofs](docs/GENERAL_NORMAL_SHEAR_SATURATION.md#229-ordered-stiffness-cells-and-quadratic-forcing-error-g512-stage-907) · [Exact checks](verification/constructive_cover_checks.py). Finite outer fields are not presumed feasible; effective cap and series rates remain unresolved in arbitrary contact.

## Exact driven cap laws and multi-parameter field-count obstruction (G517–G521)

Stages 912–916: exact hard multiplier inverse coefficient, reciprocal force-radius law, sharp uniform mixed-slice cap coefficient and limsup transform, relative shear shorting and cap separation, and a lower bound proving that universal cap-free multi-parameter true-field counts cannot depend only on spectral rank/radius and tolerance. [Proofs](docs/GENERAL_NORMAL_SHEAR_SATURATION.md#235-exact-driven-inverse-saturation-coefficient-and-multiplier-selection-g517-stage-912) · [Exact checks](verification/driven_cap_checks.py). Physical sharp normal cap and geometry-dependent counts remain open.

## Physical driven cap and sharp spectral-to-load conversion (G522–G527)

Stages 917–922: physical driven-field energy contraction and positive normal cap rate, explicit joint cap/count and dual defect bound, general near-active moving-forcing load conversion, sharp uniform-profile coefficient, and a competing-mode example showing different index and physical load selectors. [Proofs](docs/GENERAL_NORMAL_SHEAR_SATURATION.md#241-physical-driven-field-energy-contraction-under-lower-order-forcing-g522-stage-917) · [Exact checks](verification/physical_cap_bridge_checks.py). Fixed compatible parallel disks and a checked linear shear lift are required for the physical cap; the conversion is general. Sharp physical profile remains open.

## Actual-critical projections, exact pressure multipliers and sharp coupled kernel (G528–G532)

Stages 923–927: exact critical-forcing load sandwiches without uniform profile convergence; necessary and sufficient local finite pressure for hard multiplier attainment in compatible patches; sharp full-plane radial defect and improved coupled threshold; conditional sharp joint load coefficient via actual-critical-forcing hard projections; separate reaction convergence via mixed normal-hard projections. [Proofs](docs/GENERAL_NORMAL_SHEAR_SATURATION.md#248-exact-critical-forcing-sandwich-without-uniform-profile-convergence-g528-stage-923) · [Checks](verification/critical_projection_checks.py). Individual physical pressure finiteness remains open.

## Physical pressure-tail / driven-cap equivalence (G533–G536)

Stages 928–931: scale-resolved pressure lower tests, global hard-driven projection upper moduli, necessary and sufficient uniform pressure-tail / driven-cap upper powers (including the finite-mass endpoint), and physical load order bounds through actual-critical-forcing projections with simple shear. [Proofs](docs/GENERAL_NORMAL_SHEAR_SATURATION.md#254-scale-resolved-lower-bound-for-a-driven-hard-pressure-g533-stage-928) · [Checks](verification/pressure_tail_equivalence_checks.py). Compatible local disks and stated source bounds are required; actual reference exponent remains open.

## Truncated pressure certificates and sharp logarithmic branch (G537–G540)

Stages 932–935: true polar certificates with compensated-pressure norm defect, compatible finite matrix lower certificates, sharp conditional logarithmic driven deficit and force selection, and physical load/mode transfer with arbitrary independent linear shear. [Proofs](docs/GENERAL_NORMAL_SHEAR_SATURATION.md#259-truncated-pressure-polar-certificates-with-a-norm-controlled-defect-g537-stage-932) · [Checks](verification/truncated_pressure_checks.py). No actual reference logarithmic pressure occurrence is asserted.

## Sharp power-cell transfer and exact radial subcell (G541–G544)

Stages 936–939: exact radial cell 128/sqrt(3pi), strict nonradial improvement, whole-plane finite-Hessian completion and attainment, matching conditional sharp power-cell upper/lower transfer, and joint physical coefficient with arbitrary independent linear shear and competing modes. [Proofs](docs/GENERAL_NORMAL_SHEAR_SATURATION.md#264-exact-radial-obstacle-cell-optimum-and-strict-nonradial-improvement-g541-stage-936) · [Checks](verification/power_cell_checks.py). The unrestricted constant remains variational; actual reference blow-up and projection convergence remain open.
