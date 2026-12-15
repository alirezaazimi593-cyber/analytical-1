"""Small exact G426–G429 algebra checks, not a continuum proof audit."""
import sympy as s
r,D,k,m=s.symbols('r D k m', positive=True)
F=s.symbols('F',real=True)
phi=r**2*s.log(r)/(8*s.pi)
lap=lambda u:s.simplify(s.diff(u,r,2)+s.diff(u,r)/r)
assert s.simplify(lap(phi)-(s.log(r)+1)/(2*s.pi))==0
assert lap(lap(phi))==0
assert s.simplify(2*s.pi*r*s.diff(lap(phi),r))==1
assert s.simplify(-F*phi/D-F*r**2*s.log(1/r)/(8*s.pi*D))==0
assert s.simplify(1/k-1/(k+m)-m/(k*(k+m)))==0
# Exact independent two-branch envelope: joint is not the sum of separate maxima.
a=s.Rational(3,10); b=s.Rational(2,5)
normal=[a,0]; shear=[0,b]
assert max(x+y for x,y in zip(normal,shear))==b
assert max(normal)+max(shear)==s.Rational(7,10)
print('PASS: biharmonic flux and sign, resolvent error, competing-branch envelope')
