# Regression verification — 2026-12-11

Executed locally with Python, NumPy and pytest on exact copies of the two committed source blobs; Git blob hashes matched the repository tree.

Command:

    python -m pytest -q verification

Result:

    .... [100%]
    4 passed in 0.06s

| file | Git blob SHA |
|---|---|
| verification/green_reference.py | d4726da3477b41d43061b9af9595010dff000e23 |
| verification/test_green_reference.py | 4c2ca515fc394d0dfc9ec8fb1b538f8175c923b5 |

Checks: raw reflection and reciprocity; independent homogeneous boundary-force BVP at q=.04,.08,1; stable PSD; reproduced erroneous left edge and verified unchanged interior block; near-edge continuity; high-frequency interior and edge principal symbols.

Scope: small reference regressions only. The original benchmark.py remains unavailable and was not patched or rerun during this archive. No complete eigenvalue simulation, physical validation or new FEM was performed. Low-q, q=0, coalescing/complex roots and spectral poles remain outside this reference implementation.
