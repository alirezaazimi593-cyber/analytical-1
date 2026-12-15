#!/usr/bin/env python3
"""Exact symbolic checks for G455-G460; algebraic checks, not a continuum solver."""
import sympy as sp

# Positive orthotropic quartic and its Hessian energy tensor.
xi, eta = sp.symbols("xi eta", real=True)
P = sp.expand((xi**2 + eta**2) * (xi**2 + 4*eta**2))
assert P == xi**4 + 5*xi**2*eta**2 + 4*eta**4
D = sp.diag(1, sp.Rational(5, 2), 4)
vxi = sp.Matrix([xi**2, sp.sqrt(2)*xi*eta, eta**2])
assert sp.simplify((vxi.T * D * vxi)[0] - P) == 0
assert all(e > 0 for e in D.diagonal())

# Complex factor roots and one-ray coefficient constraints.
l1, l2 = sp.I, sp.I/2
A, B = -sp.I/2, sp.I
assert sp.simplify(sp.re(A + B)) == 0
assert sp.simplify(sp.re(A*l1 + B*l2)) == 0
assert sp.simplify(sp.re(A*l1**2 + B*l2**2)) == 0

beta = sp.Rational(3, 2)
T3 = sp.simplify(A*l1**3 + B*l2**3)
assert T3 == -sp.Rational(3, 8)
hyyy_plus = sp.simplify(beta*(beta-1)*(beta-2)*T3)
assert hyyy_plus == sp.Rational(9, 64)
pressure = sp.simplify(P.subs({xi: 0, eta: 1}) * 2*hyyy_plus)
assert pressure == sp.Rational(9, 8)

# Exact positivity identity for F(t)=Im(x+i*t*y)^(3/2).
g = sp.symbols("g", real=True)
positivity_identity = sp.simplify(
    sp.Rational(3, 2)*sp.sin(g)*sp.cos(g/2)
    - sp.sin(3*g/2) - sp.sin(g/2)**3
)
assert positivity_identity == 0

# Compensated pressure applied to the standard radial bump.
s = sp.symbols("s", positive=True)
W_ray = (1-s**2)**2
bump_trace_integral = sp.simplify(
    sp.integrate((W_ray-1)*s**sp.Rational(-3, 2), (s, 0, 1))
    + sp.integrate(-s**sp.Rational(-3, 2), (s, 1, sp.oo))
)
assert bump_trace_integral == -sp.Rational(64, 21)
T_bump = sp.Rational(9, 8)*bump_trace_integral
assert T_bump == -sp.Rational(24, 7)

# Bending energy of W=(1-r^2)^2_+ for P(D)=d_xxxx+5d_xxyy+4d_yyyy.
x, y, r, th = sp.symbols("x y r th", real=True, positive=True)
W = (1-x**2-y**2)**2
Wxx = sp.diff(W, x, 2)
Wxy = sp.diff(W, x, y)
Wyy = sp.diff(W, y, 2)
energy_density = sp.expand(Wxx**2 + 5*Wxy**2 + 4*Wyy**2)
polar_density = sp.expand(
    energy_density.subs({x: r*sp.cos(th), y: r*sp.sin(th)}) * r
)
bump_energy = sp.simplify(
    sp.integrate(sp.integrate(polar_density, (r, 0, 1)), (th, 0, 2*sp.pi))
)
assert bump_energy == sp.Rational(160, 3)*sp.pi

# Exact two-plate graph Schur complement.
d1, d2 = sp.symbols("d1 d2", positive=True)
L = sp.Matrix([[1, -1]])
D2 = sp.diag(d1, d2)
Deff = sp.simplify((L*D2.inv()*L.T).inv()[0, 0])
assert sp.simplify(Deff - d1*d2/(d1+d2)) == 0

print("anisotropic symbol/tensor, tip boundary moments, positive reaction, positivity identity, compensated bump, cell energy and graph Schur complement: PASS")
