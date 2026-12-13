# Paper 1 | Review edition

[Read the article](article.md) · [LaTeX source](article.tex) · [Geometry](figures/geometry.svg) · [Cost curves](figures/cost.svg)

This edition develops the [earlier journal draft](../journal-draft/optimal-connector-placement.md) at [fc5d66c](https://github.com/alirezaazimi593-cyber/analytical-1/tree/fc5d66cb3e53a4f1c14011a63cc01392ef67d904). The [research manuscript](../optimal-connector-placement.md) retains the larger set of results. Only this directory is part of the revision.

## Scientific scope

The result is a sharp **excess-stiffness** law for a particular order of limits. The two uniform lines solve the relaxed problem near onset. The discrete competitor can use positive weights and arbitrary sites throughout the permitted strip. The fixed target must be sufficiently close to free buckling. Clearance remains positive as the count grows. Neither a universal finite-count layout nor a statement about the collapse strength of a fabricated column follows.

The introduction places the question alongside optimization of point supports [4,5], distributed support under a resource constraint [6], periodic quadrature [7] and lower bounds for integration [8]. The paper's specific claim combines transverse localization, an arbitrary-site lower bound and a recovery design in the unilateral two-sheet problem. The targeted literature check does not establish priority. Reference numbers refer to the article.

## Technical review

| Point to check | Argument in this edition | Remaining dependency |
|---|---|---|
| Sign of pressure | Section 5 bounds the residual by the uniform gap norm using positive opening. Zero work on the minimizer localizes pressure to the zero set. | The admissible cone includes constant relative openings. |
| High-frequency transfer | Section 7.1 uses a weighted energy estimate and a cutoff to compare the strip with the line. The constants are independent of the phase family on the compact neighborhood. | Positive spatial separation must hold uniformly. The proof does not apply as the bands shrink with the grid pitch. |
| Local symbol | Each sheet contributes inverse compliance denominator four times sheet rigidity times the cubed wave number. Summing compliances and converting density to moments gives (9). | Fourier normalization is recorded in Appendix B. |
| Leading constant | At equal allocation, (12) gives 32 times the product of zeta(3), gamma and the squared single-row budget. Inserting (9) and twice the single-row budget gives (7). | Holding the target fixed is essential. |
| Pole removal | In (C2) the two endpoint terms give the squared outer amplitude, and the two row terms give half the squared cut amplitude. Both sheets have the same pairing. Squaring before summing signed harmonics gives the subtraction in (C4). | The first transverse eigenvalue is simple. |
| Evidence | Figure 2A uses the allocation formula. Figure 2B uses the eight interval midpoints in Section 8.4. Grid pitch is twice the period divided by total count. | The [directed intervals](../../verification/analytical_validation/CERTIFIED.md) and [finite-strip results](../../verification/analytical_validation/FINITE_STRIP.md) are inherited. No new FE run or experiment was performed. |

## Files and production checks

The LaTeX source contains both figures as TikZ and its own bibliography. No SVG import, external plotting program or shell escape is required. With a full current TeX installation, run the following twice in this directory.

```sh
pdflatex -interaction=nonstopmode -halt-on-error article.tex
```

Local Tectonic could not load its resource bundle. The source has had structural checks only. Inspect a compiled proof for equation widths, figure placement and references before submission. The SVGs are separate vector versions for reading on GitHub. Counts and interval endpoints were checked against the stored continuum report. The mathematics has not undergone external peer review.

## Submission decisions

No journal was specified. The source uses a journal-neutral single-column article class. Add verified author names, affiliations, funding and conflict disclosures, a data and code statement and the selected journal's formatting. Resolve permissions and archival identifiers for the supporting files before replacing repository links. Retain the distinction between a convergent characterization of the continuous budget and an explicit formula for the asymptotic coefficient.
