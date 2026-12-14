"""Elastic hole, tilted seat and tensioned shank checks in ELASTIC_CONTACT.md.
Python 3.10+, assertions on. Algebra and rational enclosures only.
"""
from fractions import Fraction as F
from contextlib import redirect_stdout
from io import StringIO
from slip_count_certificate import I, atan_inv, evaluate, series

if not __debug__:
    raise RuntimeError("Run with assertions enabled")

nu = F(3, 10)
pi = 16*atan_inv(5)-4*atan_inv(239)


def log_ratio(b):
    z = (b-1)/(b+1)
    assert 0 < z < 1
    k = 45
    low = 2*sum(z**(2*i+1)/(2*i+1) for i in range(k))
    return I(low, low+2*z**(2*k+1)/((2*k+1)*(1-z*z)))


def apply(A, x):
    return [sum(a*b for a, b in zip(row, x)) for row in A]


def symbol(n, b, pin=False):
    # Exact spectral projectors. Only n=1 needs a logarithm enclosure.
    assert isinstance(b, F) and b > 1
    if pin:
        b = 1/b
    sign = -1 if pin else 1
    if n == 0:
        return I(sign*(1-nu**2)*(b*b-1)/(1+nu+(1-nu)*b*b))
    A = [[-nu, -n*nu, 1-nu**2, 0], [n, 1, 0, 2*(1+nu)],
         [1, n, nu, -n], [n, n*n, n*nu, -1]]
    def column(k):
        v = [F(i == k) for i in range(4)]
        w = apply(A, apply(A, v))
        result = [F(0)]*4
        for p, q in ((n-1, n+1), (n+1, n-1)):
            y = [(wi-q*q*vi)/(p*p-q*q) for wi, vi in zip(w, v)]
            assert apply(A, apply(A, y)) == [p*p*z for z in y]
            ch = (b**p+b**(-p))/2
            sh = (b**p-b**(-p))/(2*p) if p else (-log_ratio(1/b) if pin else log_ratio(b))
            for i, dy in enumerate(apply(A, y)):
                result[i] += ch*y[i]+sh*dy
        return result
    x, y, z = map(column, range(3))
    value = sign*(z[0]*y[1]-z[1]*y[0])/(x[0]*y[1]-x[1]*y[0])
    if n >= 2:
        assert 0 < value < (2*n+sign*(1-nu))/(n*n-1)
        if not pin and n >= 4 and b >= F(17, 10):
            assert 1/value < F(13, 10)*n
        return I(value)
    assert value.lo > 0
    return value


def price(b, cutoff=64):
    assert F(17, 10) <= b <= 2 and cutoff >= 8 and cutoff % 2 == 0
    s0, s1 = symbol(0, b), symbol(1, b)
    upper = s1+8*s0/pi**2
    dual = 2/(pi**2*s0)+1/(4*s1)
    for n in range(2, cutoff+1, 2):
        s = symbol(n, b)
        c = 2/(pi*(n*n-1))
        upper += 4*s*c**2
        dual += c**2/s
    # |c_n| <= 1/n^2, s_n <= 3/n and 1/s_n <= 1.3 n.
    upper += F(3, cutoff**4)
    dual += F(13, 20*cutoff**2)
    q = I((1/dual).lo, upper.hi)
    return q*F(4, 3)


def check_components():
    # Full-seat pressure resultant and incipient lift, with both signs.
    ri, ro, P = F(1), F(2), F(120)
    area, inertia = ro**2-ri**2, (ro**4-ri**4)/4  # divide by pi
    Mlim = P*inertia/(area*ro)
    assert Mlim == P*(ro**2+ri**2)/(4*ro)
    assert P/area-Mlim*ro/inertia == 0
    # Tensioned beam. Compare unreduced beam, bearing and both seats with
    # the condensed quadratic form, including common rigid slope.
    B, S, L, T = I(7), I(9), I(3), I(2)
    j, br = I(".1"), I(".2")
    q = S/(S+T)
    k = (T*q/B).sqrt()
    x = k*L/2
    ch, sh = series(x), series(x, 1)
    g = q*L*sh/ch
    c = (L-g)/T
    kr = B/L*ch/sh
    km = 2/j
    gb = km*g/(km+T*g)
    cb = br+c+g*g/(km+T*g)
    kb = 1/(1/kr+2*j)
    assert 0 < gb.lo < gb.hi < g.lo < g.hi < L.lo and c.lo > 0
    for delta, alpha, theta in ((1, 0, 1), (2, 1, -2), (0, 3, 0)):
        force = (delta-gb*alpha)/cb
        beta = (km*alpha+g*force)/(km+T*g)
        eta = kb*theta/kr
        direct = ((delta-br*force-g*beta)**2/c+T*g*beta**2+kr*eta**2
                  +br*force**2+km*(beta-alpha)**2+(eta-theta)**2/(2*j))
        reduced = (delta-gb*alpha)**2/cb+T*gb*alpha**2+kb*theta**2
        for v in (direct-reduced, force*c-(delta-br*force-g*beta),
                  (beta-alpha)/j-gb*(force-T*alpha)/2, (theta-eta)/(2*j)-kb*theta):
            assert v.lo <= 0 <= v.hi


def plate(o, avg, H, T, rho, e, f, S, X, U, Y, V):
    delta = X**2-Y**2
    r0 = f**2/delta
    m = (V**2-U**2)/(e**2*delta)*F(16, 1)/I("108.8")
    assert m.lo > 0
    N, D, B = I(16), I(F(52, 3)), I("25.2")
    # Tilt and mixed moment throughout d_b <= 5, including small ratios.
    lam, r = I(0, "3.68"), I(0, F(12, 13))
    ax = r*X**2+lam*(U/e)**2
    ay = f**2+r*Y**2+lam*(V/e)**2
    cm = f*S+r*(Y*V-X*U)+lam*(V*Y-U*X)/e**2
    assert cm.lo > 0 and (rho**2*T**2-H**2-(ax+ay)/2).lo > 0
    if o == 40:
        assert (r0-N/D).lo > 0
        return
    def poly(z, C):
        return (r0+m*z)*(C*z*z+D*z+B)-N*z
    for ratio, C in list(table.items())+[(None, elastic_lower)]:
        c = r0*D+m*B-N
        assert c.hi < 0
        if ratio is not None and ratio <= F("1.8439"):
            # A single negative witness suffices.
            assert poly(I("3.78"), C).hi < 0
            assert poly(I(25), C).lo > 0
        else:
            # Monotonicity in C, minimize at the lower end.
            t = I(C.lo)
            a, b = m*t, r0*t+m*D
            zc = -c/(b+(b*b-3*a*c).sqrt())
            assert poly(zc, t).lo > 0


if __name__ == "__main__":
    check_components()
    table = {}
    for value in ("1.7", "1.8", "1.8439", "1.846", "2"):
        b = F(value)
        table[b] = price(b)
        print("b/a", value, "C", table[b].printed(7))
    # Elastic pin, a / inner radius = 5/4. Only s1 is needed for
    # the rigorous exclusion. Check signs and exterior limits as well.
    pin_modes = [symbol(n, F(5, 4), True) for n in range(17)]
    ds = pin_modes[1]
    assert F(".18785") < ds.lo <= ds.hi < F(".18786")
    elastic_lower = I(table[F("1.8")].lo)+F(4, 3)*ds
    print("Pin s1", ds.printed(8), "lower bound on C", elastic_lower.printed(7))
    assert elastic_lower.lo > F("1.777")
    with redirect_stdout(StringIO()):
        evaluate(plate)
    print("Elastic contact checks passed for both overlaps and both normal ports.")
