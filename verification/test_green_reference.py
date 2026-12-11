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


def test_repeated_root_and_tiny_compression():
    from verification.green_reference import _parameters

    _, _, _, _, kernel, _ = _parameters(.04, 0., 150., 1.5, 200000., .3)
    for distance in [0., .125, 3.]:
        expected = (1 + distance) * np.exp(-distance) / 4
        np.testing.assert_allclose(kernel(distance, 0., 0), expected, rtol=1e-14)
    np.testing.assert_allclose(kernel(0., 0., 3, 1) - kernel(0., 0., 3, -1), 1)
    unloaded = green_matrix(.04, 0., P)
    np.testing.assert_allclose(unloaded, unloaded.T, atol=1e-13)
    for edge, column in [("left", 0), ("right", -1)]:
        np.testing.assert_allclose(unloaded[:, column], boundary_force_response(.04, 0., P, edge), atol=1e-13)
    for stress in [1e-40, 1e-25, 1e-15]:
        np.testing.assert_allclose(green_matrix(.04, stress, P), unloaded, rtol=1e-12, atol=1e-14)


def test_input_domains_match_for_matrix_and_edge_response():
    import pytest

    for q, stress, points, options in [
        (0., 1., P, {}), (.04, -1., P, {}), (.04, 0., P, {"nu": 1.}),
        (.04, float("nan"), P, {}), (.04, 0., [151.], {}), (.04, 0., [np.nan], {}),
        (.04, 0., P, {"b": np.inf}), (.001, 1., P, {})
    ]:
        with pytest.raises(ValueError):
            green_matrix(q, stress, points, **options)
        with pytest.raises(ValueError):
            boundary_force_response(q, stress, points, "left", **options)
