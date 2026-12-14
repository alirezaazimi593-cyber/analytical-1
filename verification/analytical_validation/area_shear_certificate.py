"""Exact checks for paper 1, Appendix X. No plate solve or fitted parameters."""
from fractions import Fraction as F
from math import comb

if not __debug__:
    raise RuntimeError("Enable assertions")


def competing_states(d, a, t, factor):
    """Verify matching primal and dual bounds with one common weighting."""
    power = 4 - d
    A, B = F(1), F(64)
    # Primal allocation equalizes the two state costs.
    assert A / a**power == B / (1 - a)**power == factor
    # Its mixture is stationary at a, hence minimizes the strictly convex cost.
    assert t * A / a**(power + 1) == (1 - t) * B / (1 - a)**(power + 1)
    # Holder equality for integrated (row) or per-area budgets.
    assert t * A == factor * a**(power + 1)
    assert (1 - t) * B == factor * (1 - a)**(power + 1)


competing_states(1, F(1, 5), F(1, 5), F(125))
competing_states(2, F(1, 9), F(1, 9), F(81))
assert (1 + 4)**3 == 125 > 81

# One critical orbit. Two bands with areas 2,3, densities 4,8,
# normal fractions 1/2,1. The integrated cube-root terms are 4 and 12.
areas, densities, p = (2, 3), (4, 8), (F(1, 2), F(1))
u = (F(1, 4), F(3, 4))
b = [v**3 * r**2 * w for v, r, w in zip(areas, densities, p)]
assert all(x / y**3 == 16**3 for x, y in zip(b, u))
assert sum(x / y**2 for x, y in zip(b, u)) == 16**3

# A tensor product of Boole rules illustrates positive moments through
# degree four even on a translated and scaled square. This is not claimed
# to be the sharp rotated template of X.4.
weights = [F(w, 90) for w in (7, 32, 12, 32, 7)]
assert sum(weights) == 1 and min(weights) > 0
for left, side in ((0, 1), (F(-3, 5), F(7, 13))):
    pts = [left + side * F(i, 4) for i in range(5)]
    for i in range(5):
        for j in range(5 - i):
            sample = sum(a * b * x**i * y**j for x, a in zip(pts, weights)
                         for y, b in zip(pts, weights))
            def mean(k):
                return sum(F(comb(k, m), m + 1) * left**(k-m) * side**m
                           for m in range(k + 1))
            assert sample == mean(i) * mean(j)

# The second distributional derivative of two centered box averages
# gives shifts -2c, 0, 2c with coefficients (1,-2,1)/(4c^2).
for c in (F(1, 7), F(3, 2)):
    def box(k):
        return c**k / (k + 1) if k % 2 == 0 else F(0)
    for k in range(13):
        lhs = ((-2*c)**k - 2*F(0)**k + (2*c)**k) / (4*c**2)
        rhs = k*(k-1)*sum(comb(k-2, i)*box(i)*box(k-2-i) for i in range(k-1))
        assert lhs == rhs

print("X.7 and X.15: box shifts, positive moments, two saddle points and unequal areas passed.")
