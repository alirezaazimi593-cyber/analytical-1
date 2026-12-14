"""Rational enclosures for docs/SLIP_AND_COUNT.md, conditional on the
archived free eigenvalue interval. Python 3.10+, standard library only.
No quadrature, optimizer, finite elements or fitted connector data.
"""
from fractions import Fraction as F
from math import factorial, isqrt
from pathlib import Path
import re

if not __debug__:
    raise RuntimeError("Run with assertions enabled")

SCALE = 10**38


def box(x):
    return x if isinstance(x, I) else I(x)


class I:
    """Every arithmetic operation rounds out to a rational fixed-point grid."""
    def __init__(self, a, b=None):
        x, y = F(a), F(b if b is not None else a)
        assert x <= y
        self.lo = F((x*SCALE)//1, SCALE)
        self.hi = F(-((-y*SCALE)//1), SCALE)

    def __add__(self, y):
        y = box(y)
        return I(self.lo+y.lo, self.hi+y.hi)

    __radd__ = __add__

    def __neg__(self):
        return I(-self.hi, -self.lo)

    def __sub__(self, y):
        return self + (-box(y))

    def __rsub__(self, y):
        return box(y) + (-self)

    def __mul__(self, y):
        y = box(y)
        p = [a*b for a in (self.lo, self.hi) for b in (y.lo, y.hi)]
        return I(min(p), max(p))

    __rmul__ = __mul__

    def __truediv__(self, y):
        y = box(y)
        assert y.lo*y.hi > 0
        return self * I(1/y.hi, 1/y.lo)

    def __rtruediv__(self, y):
        return box(y) / self

    def __pow__(self, n):
        assert type(n) is int and n >= 0
        z = I(1)
        for _ in range(n):
            z = z*self
        return z

    def sqrt(self):
        assert self.lo >= 0
        return I(F(isqrt((self.lo*SCALE**2)//1), SCALE),
                 F(isqrt((self.hi*SCALE**2)//1)+1, SCALE))

    def printed(self, digits=11):
        # Endpoint checks are rational. The printed endpoints are outward.
        m = 10**digits
        def fmt(n):
            return ('-' if n < 0 else '') + str(abs(n)//m) + '.' + str(abs(n)%m).zfill(digits)
        return '[' + fmt((self.lo*m)//1) + ', ' + fmt(-((-self.hi*m)//1)) + ']'


def atan_inv(n):
    s = sum(F((-1)**j, (2*j+1)*n**(2*j+1)) for j in range(36))
    return I(s, s+F(1, 73*n**73))


def series(x, offset=0, sign=1):
    """cosh, sinh(x)/x or sin(x)/x. All arguments have |x| <= 2."""
    assert -2 <= x.lo and x.hi <= 2
    assert offset in (0, 1) and sign in (-1, 1)
    z = x*x*sign
    top = 24
    v = I(0)
    for j in reversed(range(top)):
        v = v*z + F(1, factorial(2*j+offset))
    # First omitted absolute term <= 2^48/48!, successive ratio < 1/2.
    tail = F(2**49, factorial(48))
    return v + I(-tail, tail)


def sh(x):
    return series(x, 1)


def inputs():
    log = Path(__file__).resolve().parent / "paper1_checks" / "intervals.txt"
    rows = re.findall(r"^sigma0 \[([^,]+), (.*?)\] bfrak \[([^,]+), (.*?)\]",
                      log.read_text(encoding="utf-8"), re.M)
    assert len(rows) == 2 and rows[0][:2] == rows[1][:2]
    return I(*rows[0][:2]), [I(*r[2:]) for r in rows]


def evaluate(check=None, endpoint=None, midpoint=None):
    sig, baseline = inputs()
    pi = 16*atan_inv(5)-4*atan_inv(239)
    E, t, nu, a, L = 200000, I("1.5"), I(".3"), 75, 1000
    h = c = 2
    q, e = 2*pi/L, t/2
    Ds = E*t**3/(12*(1-nu**2))
    eta = (sig*t/(Ds*q*q)).sqrt()
    l, u = q*(1-eta).sqrt(), q*(1+eta).sqrt()
    ratio = (l*l*((2-nu)*q*q-l*l)*sh(l*a) /
             (u*u*(u*u-(2-nu)*q*q)*sh(u*a)))
    moment = (l*l-nu*q*q)*series(l*a)+ratio*(u*u-nu*q*q)*series(u*a)
    assert moment.lo <= 0 <= moment.hi
    modes = ((l, I(1)), (u, ratio))
    norm = (t*q*q*a*sum(A*B*(sh((p-r)*a)+sh((p+r)*a))
                        for p, A in modes for r, B in modes)).sqrt()

    def phi(y, avg=False, prime=False):
        return sum(A*(p*p*y*sh(p*y) if prime else series(p*y)) *
                   (sh(p*c)*series(q*h, 1, -1) if avg else 1)
                   for p, A in modes)/norm

    for o, ref in zip((20, 40), baseline):
        eps, rho = o//4, I(".5")
        assert c < eps and 2*h < L
        H, T = phi(a)-phi(a-o), phi(a)+phi(a-o)
        if midpoint is not None:
            z = a-o//2
            midpoint(o, H, T, 2*e*q*phi(z, True), 2*e*phi(z, True, True))
        if endpoint is not None:
            endpoint(o, phi(a), phi(a-o), phi(a, False, True), phi(a-o, False, True))
        v, w = a-eps, a-o+eps
        X = e*q*(phi(v, True)+phi(w, True))
        U = e*q*(phi(v, True)-phi(w, True))
        Y = e*(phi(v, True, True)-phi(w, True, True))
        V = e*(phi(v, True, True)+phi(w, True, True))
        assert min(X.lo, U.lo, Y.lo, V.lo, (X**2-Y**2).lo) > 0
        for avg in (False, True):
            f = phi(v, avg)-phi(w, avg)
            S = phi(v, avg)+phi(w, avg)
            A0 = H**2+f**2/2
            if not avg:
                assert (2*A0-ref).lo <= 0 <= (2*A0-ref).hi
            assert H.lo > f.hi and f.lo > 0
            if check is not None:
                check(o, avg, H, T, rho, e, f, S, X, U, Y, V)
            tuned = f**2/(X**2-Y**2)
            print('overlap', o, 'normal', 'average' if avg else 'point')
            print('r_star', tuned.printed(), 'A0', A0.printed())
            # On this whole interval C, B-A and rho^2 T^2-A are positive.
            assert 0 < tuned.lo <= tuned.hi < 2
            # For the illustrative five-percent tolerance, V11 is linear on each side.
            # Use the screens verified below only within [0,2].
            eta4 = I(1)/21
            lo = (f**2-2*eta4*A0)/(X**2-Y**2+eta4*(X**2+Y**2))
            hi = (f**2+2*eta4*A0)/(X**2-Y**2-eta4*(X**2+Y**2))
            assert 0 < lo.lo <= lo.hi < tuned.lo <= tuned.hi < hi.lo
            if o == 20:
                assert hi.hi < 1
            else:
                assert lo.hi < 1 < hi.lo
            if not avg:
                if o == 20:
                    assert lo.hi < F(".28417") and F(".78268") < hi.lo < hi.hi < F(".78269")
                else:
                    assert F(".80085") < lo.lo < lo.hi < F(".80086") and hi.lo > 2
            print('5% interval endpoints before restriction', lo.printed(), hi.printed())
            print('per-axis break-even price', ((X**2+Y**2)/(4*A0)).printed())
            for r in (I(0, 2), I(1), tuned):
                A = A0+r*(X**2+Y**2)/2
                B = (S**2+r*(U**2+V**2))/2
                D = f**2+r*(Y**2-X**2)
                C = f*S+r*(Y*V-X*U)
                assert min(C.lo, (B-A).lo, (rho**2*T**2-A).lo) > 0
                if r is tuned:
                    # Exact cancellation is algebraic by substitution.
                    assert D.lo <= 0 <= D.hi
                elif r.lo == r.hi == 1:
                    assert D.lo*D.hi > 0
                    absD = D if D.lo > 0 else -D
                    four = absD/(2*A-absD)
                    assert four.lo > 0
                    assert (four.hi < F(".05")) == (o == 40)
                    # Independently compare the two directions of the aligned grid.
                    smaller = min((r*X**2, f**2+r*Y**2), key=lambda z: z.lo)
                    direct = A/(H**2+smaller)-1
                    assert (four-direct).lo <= 0 <= (four-direct).hi
                    print('aligned four relative penalty', four.printed())
                    print('D(1)', D.printed(), 'K/d limit', (L/A).printed(6))
                    print('slope ratio', (A0/A).printed())
                    if not avg:
                        print('cubic coefficient ratio', ((A0/A)**3).printed())


if __name__ == '__main__':
    evaluate()
