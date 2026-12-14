"""Interval checks of paper 1, (15a)-(15d) and (V.7).

No new eigenvalue solve. The archived free-mode interval and
slip_count_certificate module specify the common analytical inputs.
"""
from contextlib import redirect_stdout
from fractions import Fraction as F
from io import StringIO

from slip_count_certificate import I, evaluate

if not __debug__:
    raise RuntimeError("Run with assertions enabled")


def enclosed(x, midpoint, digits):
    r = F(1, 2*10**digits)
    return F(midpoint)-r < x.lo <= x.hi < F(midpoint)+r


def residual(r, slope):
    # A relative error of 5% in C3, normalized by the coupled value.
    return (1+r*slope)**3 - F(21, 20)


def compare(o, avg, H, T, rho, e, f, S, X, U, Y, V):
    if avg:
        return
    A0 = H**2+f**2/2
    # Certify the strict separation condition throughout a rectangle,
    # including the full comparison from zero to unit shear in both axes.
    for rx in (0, 2):
        for ry in (0, 2):
            A = A0+(rx*X**2+ry*Y**2)/2
            B = (S**2+rx*U**2+ry*V**2)/2
            assert (B-A).lo > 0
    slope = (X**2+Y**2)/(2*A0)
    theta = 1/(1+slope)
    # Compute chi independently from the three mean work contributions.
    chi = (2*H**2+f**2)/(2*H**2+f**2+X**2+Y**2)
    assert (chi-theta).lo <= 0 <= (chi-theta).hi
    cubic = theta**2*chi
    expected = {20: ("0.824568", "0.560633", "0.07707"),
                40: ("0.930287", "0.805102", "0.21880")}[o]
    assert enclosed(theta, expected[0], 6)
    assert enclosed(cubic, expected[1], 6)
    lo, hi = F(0), F(1)
    for _ in range(32):
        y = (lo+hi)/2
        v = residual(y, slope)
        if v.hi < 0:
            lo = y
        else:
            assert v.lo > 0
            hi = y
    assert residual(lo, slope).hi < 0 < residual(hi, slope).lo
    threshold = I(lo, hi)
    assert enclosed(threshold, expected[2], 5)
    # The leading count price contains an additional normal work factor.
    assert 0 < cubic.lo <= cubic.hi < (theta**2).lo < theta.lo < 1
    reports.append((o, theta.printed(), cubic.printed(), threshold.printed(9)))


if __name__ == "__main__":
    reports = []
    with redirect_stdout(StringIO()):
        evaluate(compare)
    assert [x[0] for x in reports] == [20, 40]
    for o, theta, cost, threshold in reports:
        print("Overlap", o, "K1/K0", theta, "C3(1)/C3(0)", cost)
        print("5% limiting shear ratio", threshold)
    print("Passed onset ratios, rounding and the anisotropic mode screen.")
