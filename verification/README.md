# Strip Green evaluator

From the repository root, with Python, NumPy and pytest installed, run

    python -m pytest -q verification

`green_matrix(q, sigma, points)` returns the unsymmetrized response at physical transverse stations. For the default mm–N units, q is in inverse mm and sigma and E are in MPa. Both functions accept finite points in the closed strip and nonzero signed q. The decay formula supports compression with $0\le\sqrt{\sigma t/D}/|q|<1$, including zero stress. The boundary matrix must be invertible. Close to a pole or at very long wavelengths conditioning limits floating-point accuracy.

`boundary_force_response(q, sigma, points, edge)` independently imposes a unit force through the boundary shear equation. The historical left-edge defect is available only through the explicit regression flag on the matrix evaluator. [Analytical conventions](../docs/GREEN_FUNCTION.md) · [Test results](TEST_RESULTS.md)

The independent test_periodic_design.py adds three small algebraic regressions for THEORY.md §§8–9: arbitrary-node geometric-kernel bound, shifted-carrier finite Fourier alias identity, and maximal target multiplicity. These do not test a physical plate eigenproblem or replace the analytical proof.

The test_two_mechanism_numeric.py file adds two further finite-dimensional checks: the error bound of the uniform two-mechanism theorem on random pencils, including a crossing pair, and the geometric-kernel lower bound for a shifted carrier with an asymmetric symbol.
