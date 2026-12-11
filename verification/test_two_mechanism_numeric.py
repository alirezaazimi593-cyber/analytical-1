"""Finite-dimensional checks for TWO_MECHANISMS.md and THEORY.md section 8.

Pure NumPy. They test the algebra of the proofs on small random pencils; they are not
a plate or finite-element computation and do not replace the analytical argument.
"""
import numpy as np


def _geig(A, M):
    """Eigenpairs of A u = lambda M u, M SPD; vectors are M-orthonormal."""
    L = np.linalg.cholesky(M)
    S = np.linalg.solve(L, np.linalg.solve(L, A).T).T
    w, y = np.linalg.eigh((S + S.T) / 2)
    return w, np.linalg.solve(L.T, y)


def _inv_sqrt(S):
    w, v = np.linalg.eigh(S)
    return (v / np.sqrt(w)) @ v.T


def _pencil(delta, seed, nx=12, m=3):
    """B, G SPD on R^(nx+m); rigid pencil on ker C has first loads 1, 1+delta, >=3."""
    rng = np.random.default_rng(seed)
    n = nx + m
    Lg = rng.normal(size=(n, n))
    G = Lg @ Lg.T / n + np.eye(n)
    w, v = np.linalg.eigh(G[:nx, :nx])
    Gh = (v * np.sqrt(w)) @ v.T
    d = np.r_[1., 1. + delta, 3. + 2 * rng.random(nx - 2)]
    Q, _ = np.linalg.qr(rng.normal(size=(nx, nx)))
    Bx = Gh @ (Q * d) @ Q.T @ Gh
    Bxz = .3 * rng.normal(size=(nx, m))
    Bzz = Bxz.T @ np.linalg.solve(Bx, Bxz) + np.eye(m) + .5 * np.diag(rng.random(m))
    B = np.block([[Bx, Bxz], [Bxz.T, Bzz]])
    C = np.c_[np.zeros((m, nx)), np.eye(m)]
    Lk = rng.normal(size=(m, m))
    K = Lk @ Lk.T / m + .5 * np.eye(m)
    return B, G, C, K


def _verify_theorem(B, G, C, K, ts):
    """Return the number of stiffness scalings t whose hypotheses hold and whose
    conclusions were checked."""
    m, n = C.shape
    X = np.linalg.svd(C)[2][m:].T
    d, W = _geig(X.T @ B @ X, X.T @ G @ X)
    U, F = X @ W[:, :2], X @ W[:, 2:]
    D0 = np.diag(d[:2])
    J0 = np.linalg.pinv(C)
    J = J0 - U @ (U.T @ G @ J0)
    np.testing.assert_allclose(C @ J, np.eye(m), atol=1e-12)
    np.testing.assert_allclose(U.T @ G @ J, 0, atol=1e-12)
    g = np.c_[(B - d[0] * G) @ U[:, 0], (B - d[1] * G) @ U[:, 1]]
    R = np.linalg.lstsq(C.T, g, rcond=None)[0]
    np.testing.assert_allclose(C.T @ R, g, atol=1e-9)  # Q_{d_i}(u_i, .) factors through C
    Kh = _inv_sqrt(K)
    A = Kh @ R
    h = (d[1] + d[2]) / 2

    def M_of(s):
        Q = B - s * G
        T, L = F.T @ Q @ F, F.T @ Q @ J
        return J.T @ Q @ J - L.T @ np.linalg.solve(T, L)

    v = max(np.max(np.abs(np.linalg.eigvalsh(Kh @ M_of(s) @ Kh)))
            for s in np.linspace(0, h, 161))
    a = np.linalg.norm(A, 2)
    checked = 0
    for t in ts:
        if t <= v:
            continue
        H = D0 - A.T @ A / t
        lam = np.linalg.eigvalsh(H)
        eps = a * a * v / (t * (t - v))
        if not (lam[0] - eps > 0 and lam[1] + eps < h):
            continue
        s_all, _ = _geig(B + t * C.T @ K @ C, G)
        assert np.all(np.abs(s_all[:2] - lam) <= eps + 1e-9)
        assert s_all[2] > h  # only two loads in I
        for s in s_all[:2]:  # reduced form is singular at each load
            Vs = Kh @ M_of(s) @ Kh
            P = D0 - s * np.eye(2) - A.T @ np.linalg.solve(t * np.eye(m) + Vs, A)
            assert np.min(np.abs(np.linalg.eigvalsh(P))) < 1e-7
        p = R.T @ np.linalg.solve(K, R)
        h1, h2 = d[0] - p[0, 0] / t, d[1] - p[1, 1] / t
        mid, rad = (h1 + h2) / 2, np.hypot((h1 - h2) / 2, p[0, 1] / t)
        np.testing.assert_allclose(lam, [mid - rad, mid + rad], atol=1e-12)
        checked += 1
    return checked


def test_two_mechanism_error_bound_random_pencils():
    ts = (30., 100., 300., 1000., 3000., 10000.)
    for delta in (.3, .01, 0.):  # separated, nearly crossing, crossing
        for seed in range(6):
            assert _verify_theorem(*_pencil(delta, seed), ts) >= 1


def test_geometric_kernel_bound_shifted_asymmetric_carrier():
    """Carriers {1,-1}, symbol r_m = rho**|m-1| (not even in m): the bound for j=1 still holds,
    with equality for equal weights on an equispaced grid."""
    rng = np.random.default_rng(5)
    rho, K = .55, 2.5
    for n in (3, 5, 8):
        bound = 1 / K + 1 + 2 * rho**n / (1 - rho**n)
        for trial in range(25):
            equi = trial == 0
            theta = 2 * np.pi * (np.arange(n) / n if equi else rng.random(n))
            k = np.full(n, K / n) if equi else K * rng.dirichlet(np.ones(n))
            x = theta[:, None] - theta[None, :]
            Rm = np.exp(1j * x) * (1 - rho**2) / (1 - 2 * rho * np.cos(x) + rho**2)
            Cm = np.exp(1j * np.outer(theta, [1, -1]))
            M = np.diag(1 / k) + Rm
            val = np.linalg.inv(Cm.conj().T @ np.linalg.solve(M, Cm))[0, 0].real
            assert val >= bound - 1e-11
            if equi and n >= 3:
                np.testing.assert_allclose(val, bound, atol=1e-11, rtol=0)
