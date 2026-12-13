# Paper 1 · Editorial review and reading guide

[Read the revised manuscript](optimal-connector-placement.md) · [Full research manuscript](../optimal-connector-placement.md) · [Proof audit](../../docs/AUDIT.md)

## Editorial decision

The full manuscript is most useful as a research record. Its eighth section contains 70 numbered subsections. Its opening abstract still presents the three- and four-site results under row balance, although §8.66 later removes that assumption. The original title points to the cost of discreteness, while the abstract also asks the reader to assess finite-count placement, area formation, integer rounding and conditional planar crystallization.

The revised paper follows one quantity throughout, the additional stiffness required by a count constraint at a fixed prescribed stress. It states the theorem before the proof and distinguishes the placement argument, the universal lower bound and the attaining construction. The count-allocation formula and the one-third split example follow directly from (12) and (14). The numerical section uses the ratio for a specified grid. Its small-count entries are included because they show where the asymptotic approximation is poor.

## Scope of the supporting material

| Research question | Where it is treated | Why it is separate |
|---|---|---|
| Which layouts win with a few screws near onset? | [F25–F43](../../docs/FINITE_LOAD_PLACEMENT.md) | The count stays fixed while the stress increment tends to zero. F43 rules out balance for five identical screws but does not determine all optimal sites. |
| Can the optimal support contain an area band? | [C26 and earlier criteria](../../docs/AREA_CERTIFICATES.md) | The full load range requires a support classification beyond the small-increment theorem. |
| How does an area density change the leading cost? | [Area and count analysis](../../docs/SHARP_AREA_DISCRETENESS.md) | The planar constant and equal-strength recovery involve additional assumptions. |
| How finely must contact be checked? | [Finite-pitch analysis](../../docs/FINITE_PITCH_CONTACT.md) | The physical springs and the points enforcing nonpenetration play different roles. |

## Before journal submission

1. Extend the three inherited references with a targeted literature review of optimal elastic restraints, plate contact and quadrature error in energy norms. Verify bibliographic details and priority claims against primary sources. This editorial revision did not conduct that external review.
2. Obtain an independent mathematical check of the uniform separated-source estimate in Section 7 and the pole subtraction in Appendix C. The calculation in Section 5 now spells out the positive pressure functional and the phase-uniform test radius.
3. Retain the [continuum intervals](../../verification/analytical_validation/CERTIFIED.md) separately from the [finite-strip checks](../../verification/analytical_validation/FINITE_STRIP.md). The table was checked against the stored interval report. No simulations were rerun and no physical validation is claimed.
4. Supply author affiliations, declarations, data availability wording and formatting for the selected journal. The present file is an English manuscript draft.

## Version

The technical source is [revision 8285e2b](https://github.com/alirezaazimi593-cyber/analytical-1/tree/8285e2b4c678721bb043dabcbca6a556758508c7). Equations (1)–(18) and Appendices A–C retain the numbering of that source. The full manuscript and original verification files are unchanged.
