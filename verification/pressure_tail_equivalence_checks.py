"""Algebraic checks of pressure-tail/support estimates; no continuum solve."""
import sympy as s
x=s.symbols('x', nonnegative=True)
psi=(1-x*x)**2
assert s.integrate(2*s.pi*x*(s.diff(psi,x,2)+s.diff(psi,x)/x)**2,(x,0,1))==64*s.pi/3
sigma=s.Rational(1,2)
assert s.integrate(-s.diff(psi,x)*x**(-sigma),(x,0,1))==8/((2-sigma)*(4-sigma))
# Young absorption, with simultaneous normal and shear penalty.
a,b,c,r,h,t,k,l=s.symbols('a b c r h t k l',positive=True)
expr=a*r+b*h+2*c*t-h*h-k*r*r-l*t*t
bound=a*a/(4*k)+b*b/4+c*c/l
assert s.expand(bound-expr-k*(r-a/(2*k))**2-(h-b/2)**2-l*(t-c/l)**2)==0
# Radius scaling in the pressure tail estimate and the dual exponent.
R=s.symbols('R',positive=True)
for sig in (s.Rational(1,4),s.Rational(1,2),s.Rational(3,4)):
    al=1-sig
    assert s.simplify((R**2*R**(-2*sig)).subs(R,k**(-s.Rational(1,2)))-k**(-al))==0
    assert s.simplify(2*al/(1-al)-2*(1-sig)/sig)==0
# A finite-cutoff exact quadratic gain with a strictly positive denominator.
F,A=s.symbols('F A',positive=True)
q=F/A
assert s.simplify(2*F*q-A*q*q-F*F/A)==0
print('Pressure-tail equivalence: bump energy, layer integral, Young squares, rate exponents and scalar trial passed.')
