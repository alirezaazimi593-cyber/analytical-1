"""Checks for docs/BOLT_CELL.md. Run with Python >=3.10 and assertions.
All decisions use rational outward intervals, conditional on the archived
free spectral enclosure used by slip_count_certificate.py.
"""
from fractions import Fraction as F
from contextlib import redirect_stdout
from io import StringIO
import sys

from slip_count_certificate import I, evaluate, atan_inv

if not __debug__:
    raise RuntimeError("Run with assertions enabled")


def zero(x):
    assert x.lo <= 0 <= x.hi


def component_checks():
    # Compliance moments of a non-symmetric stepped shank, plus two seats.
    segments = [(-1, 0, 3), (0, 2, 5)]
    seats = [(-1, F(1, 7)), (2, F(1, 11))]
    J = [sum(F(b**(m+1)-a**(m+1), (m+1)*ei) for a, b, ei in segments)
         + sum(j*z**m for z, j in seats) for m in range(3)]
    j0, j1, j2 = J
    ct = j2 + F(5, 6)
    assert j0*j2 > j1*j1 and j1 != 0
    for force, moment in [(1, 0), (0, 1), (2, -5)]:
        slip = ct*force-j1*moment
        tilt = j0*moment-j1*force
        w = force*slip+moment*tilt
        for a in [0, F(2, 5), F(-3, 2)]:
            y = j1-a*j0
            c = ct-2*a*j1+a*a*j0
            assert w == (slip+a*tilt+y*tilt/j0)**2/(c-y*y/j0)+tilt**2/j0
    # Annulus basis at the inner boundary. Bound log(2) by atanh(1/3).
    n = 45
    s = sum(F(2, (2*j+1)*3**(2*j+1)) for j in range(n))
    for power in (1, 2, 3):
        x = I(F(1, 2**power))
        l = power*I(s, s+F(9, 4*(2*n+1)*3**(2*n+1)))
        p = 1-x*x
        c = 2*p/(p*p-4*x*x*l*l)
        a = -c*(2*x*x*l+p)/(2*p)
        m = 1/(2*((1+x*x)*l-p))
        h = -2*(1+x*x)*m
        zero(a*(-p+2*l)+c*p*l-1)
        zero(-2*p*a-c*(2*x*x*l+p))
        zero(m*p*p/x+h*(-x*l+p/(2*x))-x)
        zero(m*(3*x*x-2-1/(x*x))+h*(-l+F(1, 2)-1/(2*x*x))-1)
        assert c.lo > 0 and h.hi < 0
        zero(8*c*(p*p-4*x*x*l*l)/(16*p)-1)
        zero(-h*((1+x*x)*l-p)/(1+x*x)-1)
    # Central zero-clearance bearing and direct B1/B7 vs B13.
    pi = 16*atan_inv(5)-4*atan_inv(239)
    E, t, kappa, nu = 200000, I("1.5"), I(".9"), I(".3")
    G = E/(2*(1+nu))
    for d in (I("1.6"), I(2), I(3)):
        A, B = pi*d**2/4, pi*d**4/64
        Aw, Bw = 3*A, 15*B
        cn = 3/(E*A)+2*t/(E*Aw)
        j = t/(E*Bw)
        j0 = t/(E*B)+2*j
        for alpha in (F(1, 4), F(3, 10)):
            radial = (d/2)*t*E/(alpha*d)
            ct = 4/(pi*radial)+t/(kappa*G*A)+t**3/(12*E*B)+t*t*j/2
            z = d*d
            zero(cn*pi*E*z-16)
            zero(j0*pi*E*z*z-I("108.8"))
            zero(ct*pi*E*z*z-(8*alpha/t*z*z+F(52, 3)*z+I("25.2")))
            if d.lo == 2 and alpha == F(1, 4):
                print("d=2: kn kt ktheta", *(x.printed(6) for x in (1/cn, 1/ct, 1/j0)))


def check(o, avg, H, T, rho, e, f, S, X, U, Y, V):
    out = lambda *args: print(*args, file=sys.stderr)
    delta = X**2-Y**2
    r0, gamma = f**2/delta, (V**2-U**2)/(e**2*delta)
    assert min(delta.lo, gamma.lo) > 0
    out("B11", o, "average" if avg else "point", r0.printed(), gamma.printed())
    N, D, B, J = I(16), I(F(52, 3)), I("25.2"), I("108.8")
    m = gamma*N/J

    def polynomial(C, z):
        return (r0+m*z)*(C*z*z+D*z+B)-N*z

    def minimum(C):
        a, b, c = m*C, r0*C+m*D, r0*D+m*B-N
        assert c.hi < 0
        t = -c/(b+(b*b-3*a*c).sqrt())
        assert t.lo > 0
        zero(3*a*t*t+2*b*t+c)
        return polynomial(C, t)

    # Bound both ratios on 0 < d <= 5, for every alpha >= 1/4.
    C = I(F(4, 3))
    assert (N/(D+2*(B*C).sqrt())).hi < F(".554")
    r, lam = I(0, ".554"), I(0, "3.68")
    assert (25*N/J).hi < lam.hi
    ax, ay = r*X**2+lam*(U/e)**2, f**2+r*Y**2+lam*(V/e)**2
    A = H**2+(ax+ay)/2
    mixed = f*S+r*(Y*V-X*U)+lam*(V*Y-U*X)/(e*e)
    assert min((rho*rho*T*T-A).lo, mixed.lo) > 0
    z = I(4)
    r2, l2 = N*z/(C*z**2+D*z+B), N*z/J
    ax2, ay2 = r2*X**2+l2*(U/e)**2, f**2+r2*Y**2+l2*(V/e)**2
    diff = ay2-ax2
    assert diff.lo*diff.hi > 0
    excess = (diff if diff.lo > 0 else -diff)/(2*(H**2+(ax2 if diff.lo > 0 else ay2)))
    out("d=2: r, Lambda, eta", r2.printed(), l2.printed(), excess.printed())
    if o == 40:
        assert (V**2-U**2-(V**2+U**2)/21).lo > 0
        low = (f**2-(2*H**2+f**2)/21)/(delta+(X**2+Y**2)/21)
        assert low.lo > F(".8") and excess.lo > F(".05")
        assert (N/D).hi < r0.lo  # independent of alpha >= 0
        return
    assert excess.hi < F(".05")
    assert minimum(C).hi < 0
    assert minimum(I("1.6")).lo > 0
    assert (N/(D+2*(B*I("1.6")).sqrt())-r0).lo > 0
    # Omitting the rotational term predicts two roots in the tested domain.
    C2 = I("1.6")
    z_peak = (B/C2).sqrt()
    assert z_peak.hi < 25 and (r0*(625*C2+25*D+B)-25*N).lo > 0
    brackets = []
    for start, stop, sign in [(1, 2, 1), (2, 4, -1)]:
        l, h = F(start), F(stop)
        def test(d):
            return sign*polynomial(C, I(d*d))
        assert test(l).lo > 0 and test(h).hi < 0
        for _ in range(38):
            mid = (l+h)/2
            value = test(mid)
            if value.lo > 0:
                l = mid
            else:
                assert value.hi < 0
                h = mid
        root = I(l, h)
        # B17 and B12 checked at both diameter enclosures.
        z = root*root
        R = C*z*z+D*z+B
        tx = (H**2+(U/e)**2*N*z/J)*R+X**2*N*z
        ty = (H**2+f**2+(V/e)**2*N*z/J)*R+Y**2*N*z
        zero(tx-ty)
        zero(N/z/(r0+m*z)-(D/z+B/(z*z))-C)
        brackets.append(root.printed(9))
    out("two positive diameters", *brackets)
    l, h = F(1, 4), F(3, 10)
    for _ in range(38):
        mid = (l+h)/2
        v = minimum(I(F(16, 3)*mid))
        if v.lo > 0:
            h = mid
        else:
            assert v.hi < 0
            l = mid
    alpha = I(l, h)
    Cstar = alpha*F(16, 3)
    a, b, c = m*Cstar, r0*Cstar+m*D, r0*D+m*B-N
    z = -c/(b+(b*b-3*a*c).sqrt())
    zero((D*z+2*B)*(r0+m*z)**2-N*z*(r0+2*m*z))
    zero(N/(z*(r0+m*z))-D/z-B/z**2-Cstar)
    out("double-root alpha", alpha.printed(9))


if __name__ == "__main__":
    component_checks()
    with redirect_stdout(StringIO()):
        evaluate(check)
    print("All bolt-cell checks passed.")
