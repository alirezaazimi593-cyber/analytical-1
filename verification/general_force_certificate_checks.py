"""Exact algebra checks for G439-G443; not a continuum benchmark."""
import sympy as s

# Full-space force reduction and cone complementarity: one active constraint,
# then two strictly positive displacement coordinates, with coupled ports.
C = s.Matrix([[1, 1], [0, 1]])
for b, K, u in [
    (s.Matrix([3, 1]), s.diag(2, 3), s.Matrix([1, 0])),
    (s.Matrix([4, 6]), s.diag(1, 2), s.Matrix([s.Rational(10, 7), s.Rational(8, 7)])),
]:
    f = K*C*u
    w = b-C.T*f
    projection = w.applyfunc(lambda a: max(a, 0))
    assert projection == u
    assert (u.T*(w-u))[0] == 0
    primal = (2*b.T*u-u.T*u-(C*u).T*K*C*u)[0]
    dual = (u.T*u+f.T*K.inv()*f)[0]
    assert s.simplify(primal-dual) == 0

# The static force radius is sharp to first order in this bilateral example.
k = s.symbols('k', positive=True)
B = s.Matrix([[1, -1], [-1, 2]])
G = s.diag(0, 1)
A = B+s.diag(k, 0)
lam = s.simplify(1/(A.inv()[1, 1]))
assert s.simplify(lam-(2-1/(1+k))) == 0
eta = s.simplify(2/lam-1)
assert s.simplify(eta-1/(2*k+1)) == 0
assert s.limit(k*eta, k, s.oo) == s.Rational(1, 2)
assert s.limit(k*(2-lam), k, s.oo) == 1

# Exact exponent conversion between elastic deficit, linear force radius,
# and a quadratic spring multiplier.
a = s.symbols('alpha', positive=True)
beta = 2*a/(1+a)
p = (1-beta)/beta
assert s.simplify(beta/(2-beta)-a) == 0
assert s.simplify(1/(1+2*p)-a) == 0
assert s.simplify(p-(1-a)/(2*a)) == 0

# Explicit moving-hard-layout obstruction to uniform contact approximation.
j = s.symbols('j', integer=True, positive=True)
q = 1/(2*j)
k_j = 4*j**2
# gamma=1/2; exact cone y=0; hard observation y-q*x.
assert s.simplify(1/(1+k_j*q*q)-s.Rational(1, 2)) == 0
trial = 1/(1+q*q)
assert s.limit(trial-s.Rational(1, 2), j, s.oo) == s.Rational(1, 2)
print('force duality, load/index, exponent conversion, moving-layout obstruction: PASS')
