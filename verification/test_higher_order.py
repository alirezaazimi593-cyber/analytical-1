"""Small checks of higher-order spectral-design identities (not continuum FE)."""
import numpy as np


def test_count_dilation_mixed_non_diagonal_shape():
    Hs = np.array([[1.4, .2], [.2, .9]])
    s = np.array([4., 6.])
    c = np.array([2., 3.])
    eps = .08

    def W(n):
        return Hs @ np.diag(c*n**(-s)) @ Hs

    for n in (7., 120., 3000.):
        lo = W(n*(1-eps)**(-1/s.min()))
        hi = (1+eps)*W(n*(1+eps)**(1/s.min()))
        for difference in ((1-eps)*W(n)-lo, W(n)-hi):
            assert np.linalg.eigvalsh(difference).min() >= -1e-14*np.linalg.norm(W(n))


def test_fractional_tangency_exact_compression():
    u = np.ones(3)/np.sqrt(3)
    v = np.array([1., -1., 0.])/np.sqrt(2)
    w = np.array([1., 1., -2.])/np.sqrt(6)
    P = np.column_stack((u, v, w))
    A, B, C = .001, .006, .04
    d = np.array([C+np.sqrt(6)*B/2, C-np.sqrt(6)*B/2, 3*A-2*C])
    M = np.diag([0., 0., 1.])+P.T @ np.diag(d) @ P
    exact = np.array([[A, B, np.sqrt(2)*(C-A)],
                      [B, C, B/np.sqrt(2)],
                      [np.sqrt(2)*(C-A), B/np.sqrt(2), 1+2*A-C]])
    np.testing.assert_allclose(M, exact, atol=1e-15)
    omega = np.array([.5, 1/6, 1/3])
    np.testing.assert_allclose(omega @ d, A+B/np.sqrt(6), atol=1e-15)


def test_fractional_sixteen_thirds_feasible_recovery():
    s, t = 4., 6.
    omega = np.array([.5, 1/6, 1/3])
    alpha = omega**(1/(s+1)); alpha /= alpha.sum()
    kappa = 1/np.sqrt(6)
    D = np.sum(omega/alpha**s)
    q = D/kappa
    exact = 9*q**(4/3)
    c = q**(2/3)/2
    u = np.ones(3)/np.sqrt(3)
    v = np.array([1., -1., 0.])/np.sqrt(2)
    w = np.array([1., 1., -2.])/np.sqrt(6)
    P = np.column_stack((u, v, w))
    r = np.sqrt(omega)
    # Orthogonal basis of the slow carrier's stable complement.
    _, _, vh = np.linalg.svd(r[None, :])
    F = vh[1:].T
    errors = []
    for N in (4096., 16384., 65536.):
        n = alpha*N
        slow = n**(-s)
        fast = n**(-t)
        dN = omega @ slow
        C = c*N**(-2*s/3)
        B = dN/kappa+5000*N**(-4*s/3)
        A = 2*C*C+B*B/C+5*N**(-4*s/3)
        d = np.array([C+np.sqrt(6)*B/2, C-np.sqrt(6)*B/2, 3*A-2*C])
        assert np.all(1-d > 0)
        # Evaluate the small eigenvalue constraints by stable Schur complements.
        M = np.diag([0., 0., 1.])+P.T @ np.diag(d-fast) @ P
        S = M[:2, :2]-np.outer(M[:2, 2], M[2, :2])/M[2, 2]
        assert S[1, 1] > 0 and S[0, 0]-S[0, 1]**2/S[1, 1] > 0
        V = np.diag(d-slow)
        off = F.T @ V @ r
        schur = A+kappa*B-dN-off @ np.linalg.solve(np.eye(2)+F.T @ V @ F, off)
        assert schur > 0
        # Avoid subtraction of almost equal total budgets.
        scaled = N**(4*s/3)*(3*A+np.sum(d*d/(1-d)))
        errors.append(abs(scaled-exact)/exact)
        assert scaled > exact
    assert errors[2] < errors[1] < errors[0]
    assert errors[-1] < .003


def test_quadratic_exposure_transport_high_tail():
    # In an l2 dual norm, a port evaluation family with Fourier coefficients
    # m^-2 exp(i*m*y) is C1 and its derivative tail tends to zero uniformly.
    m = np.arange(1., 20001.)
    for M in (10, 100, 1000):
        tail = m[M:]
        derivative_tail = np.linalg.norm(1/tail)
        assert derivative_tail <= 1/np.sqrt(M)
        for d in (1e-4, .03, .2):
            moved = np.linalg.norm(np.expm1(1j*tail*d)/tail**2)
            assert moved <= d*derivative_tail*(1+1e-12)


def test_retained_soft_mode_visibility_threshold():
    T = np.ones((2, 2))
    for d, e in ((.01, .02), (.001, .001001), (.1, .3)):
        threshold = d*e/(e-d)
        Q = np.diag([-d, e])
        for factor in (.99, 1.01):
            u = factor*threshold
            eig = np.linalg.eigvalsh(Q+u*T)[0]
            assert (eig > 0) == (factor > 1)
    for e in (.005, .01):
        Q = np.diag([-.01, e])
        for u in (.01, 1., 100.):
            assert np.linalg.eigvalsh(Q+u*T)[0] < 0
