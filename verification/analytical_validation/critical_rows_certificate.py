"""Exact algebra checks for paper 1, (15e)-(15g) and Appendix W.8.

These synthetic work constraints test the reduction, not plate realizability.
Run under Python 3.10+ with assertions.
"""
from fractions import Fraction as F

if not __debug__:
    raise RuntimeError("Run with assertions enabled")


def allocation(t, a, extra):
    """Certify the two saddle inequalities by a matching primal purchase.

    Work has been divided by c_*. First row fraction a, state weight t.
    """
    b = (1, 8)
    p = (t, 1-t)
    fractions = (a, 1-a)
    assert 0 < a < 1 and 0 < t < 1 and extra*(1-t) <= 1
    # Equality in Holder, fourth powers form the exact algebraic test.
    k = [w*w*x/y**4 for w, x, y in zip(b, p, fractions)]
    assert k[0] == k[1]
    cost = k[0]
    h = [w*w/y**3 for w, y in zip(b, fractions)]
    assert sum(x*y for x, y in zip(p, h)) == cost
    # The tangent plane to the concave fourth-root sum is maximal at
    # our dual weights iff the linear pairing is maximal there.
    low = 1-F(1, extra) if extra else F(0)
    for s in (low, F(1)):
        assert s*h[0]+(1-s)*h[1] <= cost
    on = h[0]
    off = cost-on
    assert off >= 0 and (extra or off == 0)
    assert on+extra*off == h[1]
    return cost, on, off


def derivative_switch():
    def price(x):
        return max(1/(1+3*x), 2/(7+x))

    r = F(1)
    K = price(r)
    assert K == F(1, 4)
    left, right = -3/(1+3*r)**2, -2/(7+r)**2
    assert 1+r*left/K == F(1, 4)
    assert 1+r*right/K == F(7, 8)
    for e in (F(1, 2), F(1, 8), F(1, 1024)):
        assert price(r-e) == 1/(1+3*(r-e))
        assert price(r+e) == 2/(7+r+e)
        assert (K-price(r-e))/e < left < right < (price(r+e)-K)/e


def reductions():
    # Reflection puts equal weight on the two swapped copies of the
    # most demanding orbit. Check the work normalization explicitly.
    for b in (F(1, 7), F(5), F(20, 3)):
        orbits = ((1, 2, 1, 0), (2, 5, 1, 4), (4, 3, 4, 1))
        best = max(F(p+q, x+y) for x, y, p, q in orbits)
        for x, y, p, q in orbits:
            weight = F(1, x+y)
            assert x*weight+y*weight == 1
            normal = p*weight+q*weight
            cost = sum(b*b*normal/a**3 for a in (F(1, 2), F(1, 2)))
            assert cost <= 4*(2*b)**2*best
            assert (cost == 4*(2*b)**2*best) == (normal == best)
    # Scalar rows with square budgets.
    for roots in ((1,), (1, 2), (1, 2, 4), (2, 3, 5, 7)):
        a = [F(x, sum(roots)) for x in roots]
        assert sum(x**4/y**3 for x, y in zip(roots, a)) == sum(roots)**4


if __name__ == "__main__":
    assert allocation(F(1, 5), F(1, 5), 0) == (125, 125, 0)
    assert allocation(F(4, 5), F(1, 3), 5) == (F(324, 5), 27, F(189, 5))
    derivative_switch()
    reductions()
    print("Passed common weights, off-row correction, right derivative and scalar reductions.")
