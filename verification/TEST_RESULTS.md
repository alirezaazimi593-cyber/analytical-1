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
