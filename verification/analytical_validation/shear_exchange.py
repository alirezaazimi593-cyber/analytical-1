"""Theorem 10. Arithmetic tests conditional on the archived free root."""
from contextlib import redirect_stdout
from fractions import Fraction as F
from io import StringIO
from itertools import combinations
from slip_count_certificate import evaluate

if not __debug__:
    raise RuntimeError("Enable assertions")


def midpoint(o, H, S, X, V):
    assert X.lo > V.hi > V.lo > 0
    results[o] = [(1000/(4*(H**2+S**2))).printed(8),
                  (2000/V**2).printed(8)]


results = {}
with redirect_stdout(StringIO()):
    evaluate(midpoint=midpoint)
assert set(results) == {20, 40}
print("K2/d lower coefficient and midpoint J3/d limit", results)

# Unit circle test of the rank remaining after constant translation.
points = [((1-t*t)/(1+t*t), 2*t/(1+t*t))
          for t in (F(k, 3) for k in range(-6, 7))] + [(F(-1), F(0))]
count = 0
for (x, y), (u, v), (a, b) in combinations(points, 3):
    det = (u-x)*(b-y)-(v-y)*(a-x)
    assert det != 0
    assert 4*det**2 == ((u-x)**2+(v-y)**2)*((a-x)**2+(b-y)**2)*((a-u)**2+(b-v)**2)
    count += 1
# Equilateral points stored as (cos, sin/sqrt(3)).
tri = [(F(1), F(0)), (-F(1, 2), F(1, 2)), (-F(1, 2), -F(1, 2))]
assert sum(x for x,y in tri) == sum(y for x,y in tri) == 0
assert sum(x*y for x,y in tri) == 0
assert sum(x*x for x,y in tri) == 3*sum(y*y for x,y in tri) == F(3, 2)
print(count, "phase triples and equilateral second moments passed")

# Exact finite work models for all three behaviours of the scaled price.
# One weight, target deficit d, works P and T. For the boundary example
# use all constraints k*(1+r*x*x)>=2*x for x>=0, giving k=1/sqrt(r).
for n in range(1, 31):
    r, s = F(n*n), F((n+1)**2)
    for p,t in [(1, 2), (3, 0), (0, 5)]:
        kr, ks = 1/(p+r*t), 1/(p+s*t)
        assert r*kr <= s*ks and ks <= kr
        if t:
            assert 1/F(t)-r*kr == p*kr/t
    for j in range(31):
        x = F(j, n)
        assert (1+r*x*x)/n-2*x == (1-n*x)**2/n
print("Scaling inequalities and zero-price boundary identity passed")

# Compare (Z.17) with the eigenvalue count in (15af) without numerical roots.
def det(a, b, c):
    return a*c-b*b


def psd(a, b, c):
    return a >= 0 and c >= 0 and det(a,b,c) >= 0


cases = 0
for m in (1, 2):
    for i in range(-3, 4):
        for l in range(-3, 4):
            f, g = (F(i), F(1)), (F(1), F(l)) if m == 2 else (F(0), F(0))
            h, w = F(l, 2), F(i, 3)
            for z in (F(1, 4), F(1), F(2), F(4)):
                a, b, c = z+h*h, h*w, z+w*w
                def gram(x,y):
                    return (c*x[0]*y[0]-b*(x[0]*y[1]+x[1]*y[0])+a*x[1]*y[1])/det(a,b,c)
                A, B, C = f[0]**2+g[0]**2-a, f[0]*f[1]+g[0]*g[1]-b, f[1]**2+g[1]**2-c
                if m == 1:
                    assert (gram(f,f) >= 1) == (det(A,B,C) <= 0)
                else:
                    assert psd(gram(f,f)-1,gram(f,g),gram(g,g)-1) == psd(A,B,C)
                cases += 1
# A neutral observation parallel to the only unstable observation removes it.
assert F(3)**2 - (F(3)*2)**2/F(2)**2 == 0
print(cases, "signed compliance tests and neutral projection passed")
