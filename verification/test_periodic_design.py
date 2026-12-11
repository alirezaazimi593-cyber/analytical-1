"""Small algebraic regressions; no plate/FE solve or asymptotic proof by fitting."""
import numpy as np


def _compliance(theta, stiffness, carriers, R):
    C = np.exp(1j * np.outer(theta, carriers))
    M = np.diag(1 / stiffness) + R
    return np.linalg.inv(C.conj().T @ np.linalg.solve(M, C))


def test_geometric_kernel_sharp_arbitrary_nodes():
    rng = np.random.default_rng(14)
    r, K = .61, 3.0
    for n in (2, 3, 5, 8):
        exact = 1/K + 2*r**n/(1-r**n)
        for trial in range(25):
            theta = 2*np.pi*(np.arange(n)/n if trial == 0 else rng.random(n))
            k = np.full(n,K/n) if trial == 0 else K*rng.dirichlet(np.ones(n))
            d = theta[:,None]-theta[None,:]
            R = (1-r*r)/(1-2*r*np.cos(d)+r*r)-1
            val = _compliance(theta,k,[0],R)[0,0].real
            assert val >= exact-2e-12
            if trial == 0:
                np.testing.assert_allclose(val, exact, atol=2e-12, rtol=0)


def test_shifted_carrier_alias_and_low_modes():
    # Finite Fourier complement: exact finite-model alias identity only.
    m = np.arange(-600,601)
    r = .2/(1+abs(m))**3
    r[m==0] *= .001
    carriers = [-2,2]
    for n in (5,9,17,31):
        theta = 2*np.pi*np.arange(n)/n
        k = np.full(n,2/n)
        V = np.exp(1j*np.outer(theta,m))
        R = (V*r)@V.conj().T
        target = np.diag([.5+r[(m-j)%n==0].sum() for j in carriers])
        np.testing.assert_allclose(_compliance(theta,k,carriers,R),target,atol=3e-14,rtol=0)


def test_maximal_crossing_inertia():
    rng = np.random.default_rng(91)
    for r in (1,2,3):
        H = np.diag(np.r_[-np.arange(1,r+1),np.arange(1,5)])
        C = np.c_[np.eye(r),.07*rng.normal(size=(r,4))]
        N = -C@np.linalg.solve(H,C.T)
        K = np.linalg.inv(N)
        eig = np.linalg.eigvalsh(H+C.T@K@C)
        assert np.min(np.linalg.eigvalsh(K))>0
        assert np.max(np.abs(eig[:r]))<2e-14
        assert eig[r]>.5
