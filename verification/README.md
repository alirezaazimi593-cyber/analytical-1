# Independent high-wave-number reference

This is new reference code derived from the analytical equations, not the original missing benchmark.py. It handles positive compression with separated real roots in the high-q regime only. It does not implement q=0, critical poles, complex or repeated roots, or low-q switching.

Install numpy and pytest; run from repository root:

    python -m pytest -q verification

The tests check raw (not symmetrized) reflection, reciprocity, boundary continuity, independent homogeneous boundary BVP, high-q symbol, stable PSD and reproduction of the historical defect. Only small regression tests are intended, not full simulations. Test execution status is documented in this repository separately if performed.
