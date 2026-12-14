"""Theorem 12. Directed reflected-pair exclusion and exact identities."""
from fractions import Fraction as Q
from io import StringIO
from itertools import product
from contextlib import redirect_stdout
from slip_count_certificate import evaluate

if not __debug__:
    raise RuntimeError("Enable assertions")


def screen(o, avg, H, T, rho, e, f, S, X, U, Y, V):
    if avg:
        return
    p, s, chi = f/H, S/T, (H/T)**2
    assert (1-s**2).hi < ((1-p)**2).lo
    loss = (1-p)**2
    ratio = 1/((1+chi)*loss)
    assert 0 < p.lo < p.hi < s.lo < s.hi < 1
    results[o] = [z.printed(8) for z in (p,s,chi,loss,ratio)]


results = {}
with redirect_stdout(StringIO()):
    evaluate(screen)
print(results)
assert results[20][-1] == '[3.99313145, 3.99313146]'
assert results[40][-1] == '[3.97294724, 3.97294725]'

# Compute both observed slip vectors by direct component operations.
# Rational phases parametrize a quadrant, including its endpoints.
def dot(x,y):
    return sum(a*b for a,b in zip(x,y))


def combine(c,a,d,b):
    return tuple(c*i+d*j for i,j in zip(a,b))


nchecks = 0
for i in range(21):
    t = Q(i,20)
    u,v = 2*t/(1+t*t), (1-t*t)/(1+t*t)
    assert u*u+v*v == 1
    for l in range(11):
        lam, ratio = Q(l,3), Q(1,87)
        a,b = (0,-1), (-lam*ratio,0)
        X,U,Y,V = Q(17,2), Q(3,4), Q(1,4), Q(7,3)
        p,s = Q(1,2), Q(99,100)
        def trace(sign):
            n,rot = (v,sign*u),(sign*u,-v)
            return (dot(combine(X,a,sign*U,b),rot),
                    -dot(combine(sign*Y,a,V,b),n),
                    dot(combine(sign*p,a,s/ratio,b),n))
        assert trace(1) == trace(-1)
        assert trace(1)[2] == -p*u-lam*s*v
        assert (p*u+lam*s*v)**2 <= 1+lam**2
        # Euclidean triangle bound with radicals removed by squaring.
        assert 1-s*s+s*s*u*u <= ((1-u)+u)**2
        assert 1-s*s+s*s*u*u-(1-u)**2*(1-s*s)-u*u == 2*u*(1-u)*(1-s*s)
        nchecks += 1
print(nchecks, "reflected phase and gap checks passed")

# Exact separation on two sites for a pair of competing fields.
def game(a,b,c,d):
    candidates = [Q(0),Q(1)]
    if a-b != c-d:
        q = Q(d-b, a-b-c+d)
        if 0 <= q <= 1:
            candidates.append(q)
    return max(min(q*a+(1-q)*b,q*c+(1-q)*d) for q in candidates)


for a,b,c,d in product(range(5),repeat=4):
    assert game(a,b,c,d) == -game(-a,-c,-b,-d)
print("625 rational primal and dual site tests passed")

# Z.29 and Z.35 use Cauchy-Schwarz and monotonic stress transforms.
for i in range(1,51):
    x,y,A,B = Q(i,17),Q(53-i,21),Q(2*i,7),Q(13,i)
    assert (1+A*A)*(x*x+y*y)-(x+A*y)**2 == (A*x-y)**2
    for r in (1,2):
        assert (x/(1+A+B*x))**r < ((x+y)/(1+A+B*(x+y)))**r
print("Projection and lower-bound identities passed")
