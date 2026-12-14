"""Section 8.13. Rational checks and directed endpoint enclosures."""
from contextlib import redirect_stdout
from fractions import Fraction as F
from io import StringIO
from slip_count_certificate import evaluate

if not __debug__:
    raise RuntimeError("Enable assertions")


def affine_cost(points, rho):
    """Z.6 with rational (xi, wave norm) pairs, including both ends."""
    assert 0 < rho < 1 and points[0][0] == -1 and points[-1][0] == 1
    rows = [(F(x)/rho, F(r)) for x, r in points]
    candidates = [(F(0), F(0))]
    for i, (x, r) in enumerate(rows):
        H = r/(1+x*x)
        candidates.append((H, H*x))
        for y, s in rows[:i]:
            v = (r-s)/(x-y)
            candidates.append((r-x*v, v))
    return min(H*H+v*v for H, v in candidates
               if all(H+v*x >= r for x, r in rows))


def endpoint(o, A, B, Ap, Bp):
    delta = A**2-B**2-o*(A*Bp+B*Ap)
    assert delta.hi < 0
    results[o] = delta.printed(10)


results = {}
with redirect_stdout(StringIO()):
    evaluate(endpoint=endpoint)
assert results == {20: '[-0.0034184784, -0.0034184783]',
                   40: '[-0.0233593900, -0.0233593899]'}
print("Z.10", results)

for n in range(1, 11):
    rho = F(n, 11)
    for k in range(11):
        T = F(k, 10)
        grid = [(F(l, n), 1+T*F(l, n)) for l in range(-n, n+1)]
        assert affine_cost(grid, rho) == 1+rho**2*T*T
    assert affine_cost([(-1, 0), (0, 2), (1, 1)], rho) == 4
    assert affine_cost([(-1, 0), (1, 0)], rho) == 0
    # Single active interior constraint with slack endpoints
    assert affine_cost([(-1, 0), (rho*rho/2, 1), (1, 0)], rho) == 1/(1+rho*rho/4)

for n in range(1, 51):
    P, T, J, k = F(2, n), F(n, 3), F(1, 5), F(n, 7)
    a = k*T/(k*T+J)
    shear = k*T*J/(k*T+J)
    assert a*a*J+(1-a)**2*k*T == shear
    d = k*P+shear
    b = J*(P+T)-d*T
    assert (2*P*T*k+b)**2 == b*b+4*P*T*d*J and 2*P*T*k+b > 0
    assert shear*J/(T*(J-shear)) == k
    t, e, E, nu = F(3, 2), F(n, 7), 200000, F(3, 10)
    D = E*t**3/(12*(1-nu**2))
    assert E*t*e**2/(1-nu**2) == 12*(e/t)**2*D

# Conservative outward simplifications of edge_clearance_transition_results.txt
assert F('1.514995')*F('10.426') < F('15.8')
assert F('0.00005765')-12*F(1, 2000)**2*F('15.8') > F('1e-5')
assert 4*F('1e-5')/(3*F('1e-6')**2) > 10**7
assert 10**7/F('1e-67')**2 > F('2.425e57')*1000*20
print("140 affine projections, 50 shear identities and the E7 margin passed.")
