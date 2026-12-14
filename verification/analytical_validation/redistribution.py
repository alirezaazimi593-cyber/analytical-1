"""Exact finite games for Section 8.11. No plate fields are simulated."""
from fractions import Fraction as Q

if not __debug__:
    raise RuntimeError("Run with assertions enabled")


def candidates(lines, end):
    """Endpoints and all crossings of two affine functions on [0,end]."""
    yield Q(0)
    yield end
    (a, b), (c, d) = lines
    if b != d:
        x = (c-a)/(b-d)
        if 0 <= x <= end:
            yield x


def verify(data, plateau, gamma, threshold):
    lines = [(Q(a), Q(b)) for a, b in data]
    (a, b), (c, d) = lines
    # Mixtures evaluated at the cuts and at midspan.
    dual = [(c, a-c), (c+d, a+b-c-d)]
    bounds = []
    for p in candidates(dual, Q(1)):
        cut, centre = [x+y*p for x, y in dual]
        peak = max(cut, centre)
        bounds.append((cut, peak-cut))
        assert peak >= plateau
    assert max([Q(0)] + [(plateau-x)/s for x, s in bounds if s]) == threshold
    assert min(1+s for x, s in bounds if x == 1) == gamma
    for n in range(121):
        t = Q(n, 120)
        primal = max(min(x+s*m for x, s in lines) for m in candidates(lines, t))
        envelope = min(x+s*t for x, s in bounds)
        assert primal == envelope == min(1+(gamma-1)*t, plateau)
    print("H(1), Gamma, required fraction:", plateau, gamma, threshold)


verify([(1, 2), (2, -1)], Q(5, 3), 3, Q(1, 3))
verify([(1, 1), (1, -Q(1, 2))], Q(1), 1, Q(0))
# A loose feasible price 2/3 gives a strictly weaker exclusion bound.
assert (1/Q(2, 3)-1)/2 == Q(1, 4) < Q(1, 3)
