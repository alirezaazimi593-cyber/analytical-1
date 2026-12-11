"""Rational enclosures of the closed-form free strip transfer operator.

Inputs are interpreted as their decimal strings (or exact Fraction values).
Each returned entry is a (lower, upper) pair of Fractions in physical units.
"""
from fractions import Fraction
from functools import lru_cache
from math import factorial


class UnresolvedGreenError(ArithmeticError):
    """A pole or insufficient expansion order prevents a certified response."""


class _Ball:
    def __init__(self, mid, rad=0):
        self.mid = Fraction(mid)
        self.rad = Fraction(rad)

    def __add__(self, other):
        return _Ball(self.mid + other.mid, self.rad + other.rad)

    def __sub__(self, other):
        return _Ball(self.mid - other.mid, self.rad + other.rad)

    def __mul__(self, other):
        return _Ball(self.mid * other.mid,
                     abs(self.mid) * other.rad + abs(other.mid) * self.rad + self.rad * other.rad)

    def __truediv__(self, other):
        margin = abs(other.mid) - other.rad
        if margin <= 0:
            raise UnresolvedGreenError("Boundary determinant enclosure contains zero")
        mid = self.mid / other.mid
        return _Ball(mid, (self.rad + abs(mid) * other.rad) / margin)


def _fraction(value):
    return Fraction(str(value))


def green_enclosure(q, sigma, points, b=150., t=1.5, E=200000., nu=.3,
                    *, sources=None, digits=24, max_order=512):
    """Enclose the meromorphic strip kernel for q != 0 at requested stations.

    Rows are evaluation points, columns are sources. At a pole there is no
    inverse. If the budget cannot separate a pole or bound every entry, raise.
    """
    q, sigma, b, t, E, nu = map(_fraction, (q, sigma, b, t, E, nu))
    if not (q and b > 0 and t > 0 and E > 0 and -1 < nu < Fraction(1, 2) and sigma >= 0):
        raise ValueError("Invalid strip, material, wave number or compression")
    if not isinstance(digits, int) or digits < 1 or not isinstance(max_order, int) or max_order < 1:
        raise ValueError("digits and max_order must be positive integers")
    ys = [_fraction(y) / b for y in points]
    zs = ys if sources is None else [_fraction(z) / b for z in sources]
    if any(not 0 <= x <= 1 for x in ys + zs):
        raise ValueError("Stations must lie in the closed strip")
    if not ys or not zs:
        return [[] for _ in ys]

    D = E * t**3 / (12 * (1 - nu**2))
    k2 = (q * b)**2
    load_term = sigma * t * q**2 * b**4 / D - k2**2
    if nu == 0 and load_term == 0:
        raise UnresolvedGreenError("Exact free-strip pole: constant transverse mode")

    scale = 1
    while scale**2 < k2 or scale**4 < abs(load_term):
        scale *= 2
    # State (w, w'/scale, w''/scale^2, w'''/scale^3), derivatives in y/b.
    bottom0 = load_term / scale**3
    bottom2 = 2 * k2 / scale
    norm = max(scale, abs(bottom0) + abs(bottom2))
    moment = nu * k2 / scale**2
    shear = (2 - nu) * k2 / scale**2
    first = (1, 0, moment, 0)
    second = (0, 1, 0, shear)
    jump = (0, 0, 0, b**3 / (D * scale**3))
    tolerance = Fraction(1, 10**digits)

    def evaluate(order):
        @lru_cache(maxsize=None)
        def propagate(x, initial):
            term = initial
            total = list(initial)
            for n in range(1, order + 1):
                step = x / n
                term = (step * scale * term[1], step * scale * term[2],
                        step * scale * term[3], step * (bottom0 * term[0] + bottom2 * term[2]))
                total = [a + v for a, v in zip(total, term)]
            # Geometric majorant for the omitted exponential series.
            ratio = x * norm / (order + 2)
            if ratio >= 1:
                raise UnresolvedGreenError("Increase max_order for this wave number")
            error = (max(map(abs, initial)) * (x * norm)**(order + 1)
                     / factorial(order + 1) / (1 - ratio))
            return tuple(_Ball(a, error) for a in total)

        def right_boundary(v):
            return v[2] - _Ball(moment) * v[0], v[3] - _Ball(shear) * v[1]

        one = Fraction(1)
        a, c = right_boundary(propagate(one, first))
        bcol, d = right_boundary(propagate(one, second))
        det = a * d - bcol * c
        result = [[] for _ in ys]
        for z in zs:
            m, v = right_boundary(propagate(one - z, jump))
            u0 = (bcol * v - d * m) / det
            u1 = (c * m - a * v) / det
            for row, y in zip(result, ys):
                g = propagate(y, first)[0] * u0 + propagate(y, second)[0] * u1
                if y >= z:
                    g = g + propagate(y - z, jump)[0]
                if g.rad > tolerance * max(1, abs(g.mid)):
                    raise UnresolvedGreenError("Requested entry enclosure has not converged")
                row.append((g.mid - g.rad, g.mid + g.rad))
        return result

    order = min(24, max_order)
    while True:
        try:
            return evaluate(order)
        except UnresolvedGreenError:
            if order == max_order:
                raise
            order = min(2 * order, max_order)


def float_response(q, sigma, points, b, t, E, nu, *, sources=None):
    """Round certified entries. Protect stable, distinct-station matrix inertia."""
    import numpy as np

    q, sigma, b, t, E, nu = map(_fraction, (q, sigma, b, t, E, nu))
    points = list(map(_fraction, points))
    if sources is None:
        unique = sorted(set(points))
        indices = {p: i for i, p in enumerate(unique)}
        evaluation = unique
    else:
        evaluation = points
    if sources is not None:
        sources = list(sources)
    bounds = green_enclosure(q, sigma, evaluation, b, t, E, nu, sources=sources)
    width = len(evaluation) if sources is None else len(sources)
    result = np.empty((len(evaluation), width))
    max_error = Fraction(0)
    for i, row in enumerate(bounds):
        for j, (lo, hi) in enumerate(row):
            value = float((lo + hi) / 2)
            if not np.isfinite(value):
                raise UnresolvedGreenError("Binary64 overflow; use green_enclosure")
            stored = Fraction.from_float(value)
            max_error = max(max_error, abs(stored - lo), abs(stored - hi))
            result[i, j] = value

    if sources is not None:
        return result
    D = E * t**3 / (12 * (1 - nu**2))
    if sigma * t < D * (1 - nu**2) * q**2 and unique:
        h = min([b] + [(y-x)/2 for x, y in zip(unique, unique[1:])])
        bump_energy = D * ((1 + abs(nu)) * (24/h**3 + q**4 * h * 26/35)
                           + 2 * (1-nu) * q**2 * 12/(5*h))
        if len(unique) * max_error * bump_energy >= 1:
            raise UnresolvedGreenError("Binary64 cannot certify all modes here; use green_enclosure")
    order = [indices[p] for p in points]
    return result[np.ix_(order, order)]
