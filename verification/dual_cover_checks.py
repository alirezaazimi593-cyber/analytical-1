"""Exact algebraic checks for G507-G511; no continuum contact solve."""
import sympy as s

A = s.Matrix([[3, 1], [1, 2]])
b = s.Matrix([2, -1]); u = s.Matrix([1, 0]); p = s.Matrix([0, -2])
x, y = s.symbols('x y', real=True)
w = s.Matrix([x, y]); v = w-u
r = b-A*u-p
Q = lambda z: (z.T*A*z)[0]
L = 2*b.dot(u)-Q(u)
upper = L-2*p.dot(u)+(r.T*A.inv()*r)[0]
assert s.expand(upper-(2*b.dot(w)-Q(w))-(v-A.inv()*r).dot(A*(v-A.inv()*r))+2*p.dot(w)) == 0
# Halfspace exact support: p.w<=0 with positive unconstrained violation.
p = s.Matrix([0, 1]); b = s.Matrix([1, 3]); inv = A.inv()
a = p.dot(inv*b); c = p.dot(inv*p)
assert a > 0 and c > 0
w0 = inv*(b-p*a/c)
assert p.dot(w0) == 0
assert s.simplify(2*b.dot(w0)-Q(w0)-b.dot(inv*b)+a*a/c) == 0
# Hard-force suppression and exact finite-rank inverse for redundant rows.
k = s.symbols('k', positive=True)
C = s.Matrix([[1, 0], [2, 0]])
Ak = s.eye(2)+k*C.T*C
W = s.eye(2)/k+C*C.T
assert (Ak.inv()-(s.eye(2)-C.T*W.inv()*C)).applyfunc(s.simplify)==s.zeros(2)
f = s.Matrix([1, 2])
assert s.simplify(f.dot(f)/k-(C.T*f).dot(Ak.inv()*C.T*f))==5/(k*(1+5*k))
# Lower trial index: optimizing nonnegative scale gives a squared quotient.
a, d, q = s.symbols('a d q', positive=True)
assert s.expand(d*d/a-(2*d-a)-(d-a)**2/a)==0
# Relative stable-load certificate with gamma margin.
gamma, eps, lam = s.symbols('gamma eps lam', positive=True)
assert s.simplify((1-eps/gamma)+(eps/gamma)*(1-gamma)-(1-eps))==0
# Nonclosed polar sum example: optimal leading coefficient in the virtual support.
M, K, X, Z = s.symbols('M K X Z', positive=True)
assert s.expand(M*X**2-X*Z+Z**2/(4*M)-(s.sqrt(M)*X-Z/(2*s.sqrt(M)))**2)==0
M0=(K/4)**s.Rational(1,3)
y0=(1/(2*K))**s.Rational(1,3)
assert s.simplify(1/(2*M0)+M0**2/K-(2*y0-K*y0**4))==0
print('G507-G511: primal-polar residual square, halfspace support, redundant-port inverse, hard-force suppression, relative index checks passed.')
