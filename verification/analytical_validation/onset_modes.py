"""Section 8.12. Interval checks conditional on the archived free root."""
from contextlib import redirect_stdout
from fractions import Fraction as Q
from io import StringIO
from slip_count_certificate import evaluate

if not __debug__:
    raise RuntimeError("Enable assertions")


def bounds(o, avg, H, T, rho, e, f, S, X, U, Y, V):
    if avg:
        return
    D = X**2-U**2-(V**2-Y**2)
    assert D.lo > 0 and H.lo > 0 and T.lo > H.hi
    old = (S**2-f**2-2*H**2)/D
    left = old + 2*rho**2*T**2/D
    right = old + 2*(T**2+(1-rho**2)*H**2)/D
    assert old.hi < left.lo < left.hi < right.lo
    for r in (left, right):
        gap = (S**2+r*(U**2+V**2)-f**2-r*(X**2+Y**2))/2-H**2
        slope = gap + (rho**2*T**2 if r is left else T**2+(1-rho**2)*H**2)
        assert slope.lo <= 0 <= slope.hi
    report[o] = [v.printed(8) for v in (old, left, right)]


report = {}
with redirect_stdout(StringIO()):
    evaluate(bounds)
for key, row in report.items():
    print(key, *row)

# The printed brackets are rounded outward, independently of the regression
# tolerance below. Reconstruct the slope identities at both ends of x.
expected = {
    20: ("68362.83021309", "136772.69945863"),
    40: ("68160.60483200", "136495.12207419"),
}
assert report.keys() == expected.keys()
for key, (left, right) in expected.items():
    for val, output in zip((left, right), report[key][1:]):
        lo, hi = map(Q, output.strip("[]").split(","))
        assert lo == Q(val) and hi == lo + Q(1, 10**8)

# Rational unit vectors, both signs of the correlation and nonzero tilt.
def norm2(v):
    return sum(z*z for z in v)


def wave(a, b, f, g):
    return norm2([f*i+g*j for i, j in zip(a, b)])


checks = 0
for n in range(11):
    s = Q(n, 10)
    A, B = (1-s*s)/(1+s*s), 2*s/(1+s*s)
    for i, j in [(1, 0), (-1, 0), (0, 1), (Q(3, 5), Q(4, 5))]:
        a, b = (A, 0), (i*B, j*B)
        x = norm2(b)
        assert norm2(a)+x == 1
        h, k, rho = 2*A, 5*B, Q(2, 3)
        # Rational endpoint majorants for the aligned cases.
        if i == 1:
            H, T = max(h, k), min(h, k)
            assert (H-T)**2 == wave(a, b, -2, 5)
            assert (H+T)**2 == wave(a, b, 2, 5)
            cost = H**2+rho**2*T**2
            assert cost == max(h*h+rho**2*k*k, k*k+rho**2*h*h)
            for D in (rho**2*25, 25+(1-rho**2)*4, Q(16)):
                assert cost+(D-4)*(1-x) == max(
                    D+(rho**2*25-D)*x, 25+(D-25-(1-rho**2)*4)*(1-x))
        for f, g in [(2, 7), (3, 5), (4, 11)]:
            assert (wave(a,b,f,g)+wave(a,b,-f,g))/2 == (1-x)*f*f+x*g*g
            assert (wave(a,b,f,g)+wave(a,b,f,-g))/2 == (1-x)*f*f+x*g*g
            checks += 1
print("Reflected wave pairs checked:", checks)
