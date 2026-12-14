"""Exact algebra for Theorem 11. No plate discretization."""
from fractions import Fraction as Q
from itertools import product

if not __debug__:
    raise RuntimeError("Enable assertions")


def dot(x, y):
    return sum(a*b for a, b in zip(x, y))


# Gap variable z >= max(A*x,-B*x), observation (z,c*x+y).
# At unit direction, the opening is t=A or B. Choose t,c so that
# the critical price is rational, by parameterizing the two channels.
checks = 0
for i, j in product(range(1, 11), repeat=2):
    r = Q(j, 11)
    # t^2 k + c^2 k/(1+k) = 1. Use a rational square for 1+k.
    w = Q(i, 11)
    root = 2*w/(1-w*w)
    k = root**2
    t = (1-r*r)/((1+r*r)*root)
    c = 2*r*(1+w*w)/((1+r*r)*(1-w*w)*root)
    y = -k*c/(1+k)
    assert y*y+k*(t*t+(c+y)**2) == 1
    # The reciprocal score is the largest eigenvalue, eigenforce h.
    lam = 1/k
    h = (k*t, k*(c+y))
    assert t*h[0]+c*h[1] == 1
    assert h[1]**2+dot(h, h)/k == 1
    assert lam*h[0] == t and lam*h[1] == c-h[1]
    assert (lam-t*t)*(lam+1-c*c) == (t*c)**2
    assert lam >= t*t and lam >= c*c-1
    # Larger opening on the opposite branch cannot be governing.
    assert k*(2*t)**2+k*c*c/(1+k) > 1
    checks += 1
print(checks, "mixed opening/slip identities passed")

# Missing positive part would incorrectly assign score one to both signs.
assert max(max(0, -Q(i, 10))**2 for i in range(11)) == 0
assert max(max(0, Q(i, 10))**2 for i in range(11)) == 1

# Two barycentric pressure rules with identical neutral mass and moment.
# Exact expectation over all strings, with no random draws.
points = [Q(-1), Q(0), Q(1)]
rules = [(Q(1, 2), Q(0), Q(1, 2)), (Q(0), Q(1), Q(0))]
assert all(sum(p) == 1 and dot(points, p) == 0 for p in rules)
stable = [Q(1), Q(-1), Q(1)]
negative = [Q(-2), Q(1), Q(-2)]
for n in range(1, 9):
    second = loss = 0
    for seq in product(rules, repeat=n):
        p = [sum(a)/n for a in zip(*seq)]
        second += dot(stable, p)**2
        score = max(0, -dot(negative, p))**2-dot(stable, p)**2
        loss += Q(1,4)-score
    assert second/2**n == Q(1,n)
    assert loss/2**n <= Q(1,n)
print("One-sided signs and exact pressure variance through order eight passed")

for i,j in product(range(1, 11), repeat=2):
    a, b = Q(i*i), Q(j*j)
    mix = a/(a+b)
    assert (a*mix)/(b*(1-mix)) == (mix/(1-mix))**2
    assert a/mix == b/(1-mix) == a+b
    for n in range(1,20):
        x = Q(n,20)
        assert max(a/x,b/(1-x)) >= a+b
print("100 common allocation identities and 1900 comparison prices passed")
