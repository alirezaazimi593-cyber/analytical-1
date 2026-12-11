import numpy as np
from verification.green_reference import green_matrix, boundary_force_response

P = [0., 15., 75., 135., 150.]
SIG = 1.51


def test_reflection_reciprocity_and_boundary_bvp():
    for q in [.04,.08,1.]:
        G = green_matrix(q,SIG,P)
        np.testing.assert_allclose(G,G[::-1,::-1],rtol=1e-9,atol=1e-12)
        np.testing.assert_allclose(G,G.T,rtol=1e-9,atol=1e-12)
        np.testing.assert_allclose(G[:,0],boundary_force_response(q,SIG,P,"left"),rtol=1e-9,atol=1e-12)
        np.testing.assert_allclose(G[:,-1],boundary_force_response(q,SIG,P,"right"),rtol=1e-9,atol=1e-12)
        assert np.linalg.eigvalsh(G).min() > 0


def test_historical_defect_and_interior_invariance():
    G = green_matrix(.04,SIG,P)
    old = green_matrix(.04,SIG,P,reproduce_old_bug=True)
    assert abs(old[0,0]) < 1e-12
    assert G[0,0] > .2
    assert abs(old[0,-1]-old[-1,0]) > 1e-8
    np.testing.assert_allclose(old[1:-1,1:-1],G[1:-1,1:-1],rtol=1e-12,atol=1e-14)
    np.testing.assert_allclose(G[0,0],.221995887514,rtol=1e-9)


def test_continuity():
    base = green_matrix(.04,SIG,[0.,150.]).diagonal()
    for eps in [1e-4,1e-6]:
        near = green_matrix(.04,SIG,[eps,150.-eps]).diagonal()
        np.testing.assert_allclose(near,base,rtol=1e-5,atol=1e-10)


def test_high_q_symbols():
    q=1.
    D=200000*1.5**3/(12*(1-.3**2))
    G=green_matrix(q,SIG,P)
    np.testing.assert_allclose(4*D*q**3*G[2,2],1,rtol=1e-3)
    np.testing.assert_allclose(D*(1-.3)*(3+.3)*q**3*G[0,0]/2,1,rtol=1e-3)
