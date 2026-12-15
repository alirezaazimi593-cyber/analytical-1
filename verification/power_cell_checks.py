"""Symbolic checks for the radial cell and scaling; not a continuum audit."""
import sympy as s
x=s.symbols('x',positive=True)
F=s.Rational(1,16)-x**s.Rational(3,2)+s.Rational(15,16)*x*x-s.Rational(3,8)*x*x*s.log(x)
L=lambda u:s.diff(u,x,2)+s.diff(u,x)/x
assert all(s.simplify(v.subs(x,1))==0 for v in (F,s.diff(F,x),L(F)))
assert s.simplify(L(L(F))+s.Rational(9,16)*x**(-s.Rational(5,2)))==0
assert s.simplify(s.diff(L(F),x).subs(x,1)+s.Rational(3,8))==0
assert s.simplify(s.diff(F,x)-s.Rational(3,2)*s.sqrt(x)*(-1+s.sqrt(x)*(1-s.log(x)/2)))==0
A=16/(3*s.pi); R=s.sqrt(48*s.pi); q=A*R**s.Rational(3,2)/16; C=-3*A/(8*s.sqrt(R))
assert s.simplify(q+8*s.pi*C)==0
H2=s.simplify(2*s.pi*A*A*R*s.integrate(x*L(F)**2,(x,0,1)))
T=s.simplify(6*A*R*(s.integrate((F-s.Rational(1,16))*x**(-s.Rational(3,2)),(x,0,1))-s.Rational(1,8)))
assert s.simplify(-2*T-H2-q*q-2*q*q)==0
print('Radial optimum:',s.simplify(2*q*q),'=',float(2*q*q))
print('G541-G544: radial PDE, boundary and point reactions, energy and dilation identities passed.')
