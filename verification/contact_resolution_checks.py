"""Exact algebraic checks for G502-G506; not a continuum or FE solver."""
import sympy as s

# Radial compact H2 bump phi=(1-r^2)^3 on the unit disk, zero outside.
r, R, q = s.symbols('r R q', positive=True)
phi = (1-r*r)**3
assert phi.subs(r, 0) == 1 and phi.subs(r, 1) == 0
assert s.diff(phi, r).subs(r, 1) == 0
E = s.integrate(2*s.pi*r*(s.diff(phi,r,2)**2+(s.diff(phi,r)/r)**2),(r,0,1))
assert s.simplify(E- s.Rational(96,5)*s.pi)==0
# Amplitude q, radius R: H2-seminorm squared scales as q^2/R^2.
x=s.symbols('x', positive=True)
scaled=q*phi.subs(r,x/R)
Es=s.integrate(2*s.pi*x*(s.diff(scaled,x,2)**2+(s.diff(scaled,x)/x)**2),(x,0,R))
assert s.simplify(Es-E*q*q/R**2)==0
# Young's inequality exact remainder for reducing normal stiffness.
k, e = s.symbols('k e', positive=True)
a, b = s.symbols('a b', real=True)
kp=k*(1-e)
assert s.simplify(k*a*a+kp*b*b/e-kp*(a+b)**2-k/e*(e*a-(1-e)*b)**2)==0
# Optimal cap and relative-resolution exponents.
alpha=s.symbols('alpha', positive=True)
p=2*alpha/(1+alpha)
assert s.simplify(1-(1-alpha)/(1+alpha)-p)==0
assert s.simplify(p*(1+alpha)/2-alpha)==0
# An affine gap is reproduced by the barycentric interpolation.
u,v=s.symbols('u v'); c0,c1,c2=s.symbols('c0 c1 c2')
assert s.expand((1-u-v)*c0+u*(c0+c1)+v*(c0+c2)-(c0+c1*u+c2*v))==0
print('G502-G506: exact radial capacity, scale, Young square, cap exponents and affine interpolation checks passed.')
