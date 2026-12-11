"""Independent small checks for the new analytic identities (not FE)."""
import math
import numpy as np
import pytest


def test_boundary_budget_derivative():
    R = np.array([[2., .3], [.3, 1.]])
    T = np.array([[1., 2.], [3., -1.]])
    b = np.array([1., 0.])

    def U(b):
        K = np.diag(b)
        return np.linalg.solve(np.eye(2) + K @ R, K)

    Z = U(b) @ T
    G = T - R @ Z
    np.testing.assert_allclose(Z, np.diag(b) @ G, atol=1e-14)
    for i in range(2):
        h = np.zeros(2)
        h[i] = 1e-7
        derivative = T.T @ (U(b+h)-U(b)) @ T / h[i]
        np.testing.assert_allclose(derivative, np.outer(G[i], G[i]), rtol=1e-6, atol=1e-8)


def test_curvature_induced_power():
    # Exact continuous boundary with forced slow-row inverse-budget loss.
    # t>2s, so fast alias losses can be asymptotically smaller.
    s, c = 2., 3.
    for n in (16, 64, 256):
        d = c/n**s
        x = np.array([1-d, 2-1/(1+d)])
        np.testing.assert_allclose((2-x[0])*(2-x[1]), 1.)
        stable_excess = 3*d*d/((1-d)*(1+2*d))
        np.testing.assert_allclose(n**(2*s)*stable_excess, 3*c*c, rtol=4*d)
        np.testing.assert_allclose(np.sum(1/x)-2, stable_excess, atol=1e-15)


def test_free_location_tangent_correction():
    # Two critical constraints at one old row; the second position is
    # exposed by lambda=(0,1), but permits a better O(N^-s) correction.
    q_old = np.array([1., 1.])
    q_new = np.array([2., 0.])
    J = np.array([4., 1.])
    h = np.array([1., 1.5])
    dual = np.array([.5, .5])
    np.testing.assert_allclose(h[0]*q_old+h[1]*q_new, J)
    np.testing.assert_allclose(dual @ q_old, 1.)
    np.testing.assert_allclose(dual @ q_new, 1.)
    np.testing.assert_allclose(h.sum(), dual @ J)
    assert h.sum() < J.max()


def test_closing_gap_cluster_radical():
    D = np.diag([0., .7])
    V = np.array([[.5, .3], [.3, 1.8]])
    M = V-D
    expected = (np.trace(M)+np.hypot(M[0, 0]-M[1, 1], 2*M[0, 1]))/2
    np.testing.assert_allclose(np.linalg.eigvalsh(M)[-1], expected)
    # Off-cluster coupling is of order N^-4 and its correction N^-8.
    for n in (8, 16, 32):
        h = n**-4.
        S = np.diag([1., 1.+.7*h, 2.])
        A = h*np.array([[.5, .3, .1], [.3, 1.8, .2], [.1, .2, 1.]])
        loss = (1-np.linalg.eigvalsh(S-A)[0])/h
        np.testing.assert_allclose(loss, expected, atol=h, rtol=0)


def test_wall_state_preserves_work():
    q, nu, C, mu, D, A, I, sigma = .13, .3, 5., 2., 1.4, .8, .1, .2
    B = np.zeros((4, 4))
    B[0, 1], B[1, 0], B[2, 3], B[3, 2] = 1., nu*q*q, -q, nu*q
    K = np.diag([0., 1/D, 1/mu, 1/C])
    L = np.diag([D*(1-nu*nu)*q**4-sigma*(A*q*q+I*q**4),
                 (2*D*(1-nu)-sigma*I)*q*q,
                 (C*(1-nu*nu)-sigma*A)*q*q, -sigma*A*q*q])
    M = np.block([[B, K], [L, -B.T]])
    W = np.block([[np.zeros((4, 4)), np.eye(4)], [-np.eye(4), np.zeros((4, 4))]])
    np.testing.assert_allclose(M.T @ W + W @ M, 0., atol=1e-15)
    z = .2
    J = np.eye(4)
    J[2, 0], J[3, 1] = -z*q, -z
    T = np.block([[J, np.zeros((4, 4))], [np.zeros((4, 4)), np.linalg.inv(J).T]])
    np.testing.assert_allclose(T.T @ W @ T, W, atol=1e-15)


def test_nonparallel_tangent_rank():
    n1 = np.array([0., 0., 1.])
    for theta in (.01, .1, .7):
        n2 = np.array([np.sin(theta), 0., np.cos(theta)])
        P = 2*np.eye(3)-np.outer(n1, n1)-np.outer(n2, n2)
        np.testing.assert_allclose(np.linalg.eigvalsh(P), [1-np.cos(theta), 1+np.cos(theta), 2.], atol=1e-14)


def test_disk_transition_against_nonoverlap_closed_formula():
    integrate = pytest.importorskip("scipy.integrate")
    special = pytest.importorskip("scipy.special")
    delta = .25
    eta = 2*np.pi*delta
    A0, B0, Bn = 1.2, -.4, .9
    tangent = np.zeros(2)
    normal = 0.
    for ell in range(1, 65):
        def f2(t):
            arg = eta*ell/np.cos(t)
            return (2*special.j1(arg)/arg)**2
        vals = [integrate.quad(lambda t: f2(t)*weight(t), 0, np.pi/2,
                               epsabs=2e-9, limit=300)[0]/np.pi
                for weight in (lambda t: A0+B0*np.cos(t)**2,
                               lambda t: A0+B0*np.sin(t)**2,
                               lambda t: Bn*np.cos(t)**2)]
        tangent += np.array(vals[:2])/(np.pi*ell)
        normal += vals[2]/(4*np.pi**3*ell**3)
    A1 = -B0
    ct, dt = (2*A0-A1)/(4*np.pi), A1/(4*np.pi)
    M1, M3 = 256/(45*np.pi**2), 8192/(1575*np.pi**2)
    J = np.array([1., -1.])
    tangent_exact = (ct*(np.log(1/eta)+.25) - dt/2*J
                     + M1*delta/2*(A0-A1*np.array([0., 1.]))
                     - np.pi*A1*delta**2/24*J)
    normal_exact = Bn*(special.zeta(3)/(16*np.pi**3)
                       + delta**2/(8*np.pi)*(np.log(eta)-5/6)-M3/12*delta**3)
    np.testing.assert_allclose(tangent, tangent_exact, atol=1e-7, rtol=2e-5)
    np.testing.assert_allclose(normal, normal_exact, atol=1e-9, rtol=1e-6)
