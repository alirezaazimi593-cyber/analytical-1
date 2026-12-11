"""Small algebra checks for RECTANGULAR_MIXED §§4–8, not a continuum proof."""
import numpy as np


def _sqrt(H):
    w, U = np.linalg.eigh(H)
    return (U * np.sqrt(w)) @ U.T


def _alias(N, j, gamma):
    # Truncated positive/negative alias series; s>=4 makes its tail tiny.
    l = np.arange(1., 4001.)
    powers = np.array([[4., 5.], [5., 6.]])
    plus = ((l*N+j)[:, None, None] ** -powers).sum(axis=0)
    minus = ((l*N-j)[:, None, None] ** -powers).sum(axis=0)
    return gamma*plus + gamma.conj()*minus


def test_coupled_fast_active_polarization_non_diagonal_shape():
    Hs = _sqrt(np.array([[2., .4], [.4, 1.3]]))
    z = np.linalg.solve(Hs, [0., 1.])
    z /= np.linalg.norm(z)
    v = np.array([-z[1], z[0]])
    U = np.column_stack((v, z))
    # S=I+vv^T; z is its sole active force in whitened coordinates.
    gamma = np.array([[2., .9+.4j], [.9-.4j, 1.4]])
    assert np.linalg.eigvalsh(gamma).min() > 0
    target = 2*np.pi**6/945 * gamma[1, 1].real * (Hs @ z)[1]**2
    for N in (32, 128, 512):
        A = U.T @ Hs @ _alias(N, 1, gamma) @ Hs @ U
        gap = 1-A[0, 0].real+A[1, 1].real
        # Cancellation-free loss of the smallest eigenvalue of diag(2,1)-A.
        loss = A[1, 1].real + 2*abs(A[0, 1])**2/(gap+np.hypot(gap, 2*abs(A[0, 1])))
        np.testing.assert_allclose(N**6*loss, target, rtol=23/N**2)
    # Nonzero mixed block survives at finite N; a local Schur coefficient
    # would subtract a strictly positive amount from gamma_nn incorrectly.
    assert abs(_alias(32, 1, gamma)[0, 1]) > 0
    assert gamma[1, 1].real-abs(gamma[0, 1])**2/gamma[0, 0].real < gamma[1, 1].real


def test_rectangular_continuous_force_defect_identity():
    rng = np.random.default_rng(37)
    bstar = np.array([1.3, 2.1])
    b = np.array([1.7, 2.6])
    X = np.diag(1/np.repeat(bstar, 2))
    L = rng.normal(size=(4, 4))+1j*rng.normal(size=(4, 4))
    R = L.conj().T @ L
    T = rng.normal(size=4)+1j*rng.normal(size=4)
    zstar = np.linalg.solve(X+R, T)
    g = X @ zstar
    D = np.vdot(T, zstar).real
    # Arbitrary redundant carrier perturbation in ker T*.
    w = rng.normal(size=4)+1j*rng.normal(size=4)
    z = zstar+w-T*np.vdot(T, w)/np.vdot(T, T)
    np.testing.assert_allclose(np.vdot(T, z), D)
    p = rng.normal(size=(2, 5, 2))+1j*rng.normal(size=(2, 5, 2))
    phase = np.exp(1j*rng.uniform(0, 2*np.pi, size=(2, 5)))
    k = b[:, None]*rng.dirichlet(np.ones(5), size=2)
    p += phase[..., None]*(z.reshape(2, 2)-np.sum(p*phase.conj()[..., None], axis=1))[:, None, :]/5
    np.testing.assert_allclose(np.sum(p*phase.conj()[..., None], axis=1).ravel(), z)
    work = np.sum(abs(p)**2/k[..., None])+np.vdot(z, R@z).real
    defect = np.sum(abs(p-k[..., None]*phase[..., None]*g.reshape(2, 1, 2))**2/k[..., None])
    carrier = np.vdot(z-zstar, R@(z-zstar)).real
    slack = np.sum((b-bstar)*np.sum(abs(g.reshape(2, 2))**2, axis=1))
    np.testing.assert_allclose(defect+carrier, work-D+slack, rtol=1e-13)


def test_nonunique_multiplier_minimax_and_mellin_obstruction():
    # Two critical mechanisms with same row mass but swapped polarizations.
    # KKT multipliers give coefficient vectors (4,1) and (1,4) at endpoints.
    a = np.linspace(.02, .98, 481)
    worst = np.maximum(4/a**4+1/(1-a)**4, 1/a**4+4/(1-a)**4)
    np.testing.assert_allclose(worst.min(), 80.)
    t = np.linspace(0., 1., 481)
    c1, c2 = 1+3*t, 4-3*t
    dual = (c1**.2+c2**.2)**5
    np.testing.assert_allclose(dual.max(), 80.)
    assert (4**.2+1)**5 < 80.
    # Positive scaled principal matrix does not imply PSD Mellin density.
    G = np.array([[1., .95], [.95, 1.]])
    assert np.linalg.det(G) > 0
    assert np.linalg.det(G/np.array([[6., 24.], [24., 120.]])) < 0


def test_sign_odd_uniform_polarization_crossover():
    gamma = np.array([[2., .8j], [-.8j, 1.4]])
    u = .7
    target = 2*np.pi**4/90*2*u*u + 2*np.pi**6/945*1.4
    for N in (32, 128, 512):
        d = u/N
        c = np.sqrt(1-d*d)
        U = np.array([[c, 1j*d], [1j*d, c]])
        # Active physical tangent component is i*u/N, not exactly zero.
        A = U.conj().T @ _alias(N, 1, gamma) @ U
        gap = 1-A[0, 0].real+A[1, 1].real
        loss = A[1, 1].real + 2*abs(A[0, 1])**2/(gap+np.hypot(gap, 2*abs(A[0, 1])))
        np.testing.assert_allclose(N**6*loss, target, rtol=3/N)
