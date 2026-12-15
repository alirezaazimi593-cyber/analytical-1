"""Small exact checks for G402/G405/G406; not a physical validation."""
import sympy as s
kn, ks = s.symbols("kn ks", positive=True)
D = s.diag(kn, ks)
M = s.Matrix([[2,1],[1,3]])
R = s.Matrix([[1,2]])
assert s.simplify((R*D.inv()*R.T)[0]-(1/kn+4/ks)) == 0
D0 = D.subs({kn:10,ks:100})
c = s.Rational(4,10)
assert ((D0+M)-(1-c)*D0).is_positive_semidefinite
assert ((1+c)*D0-(D0+M)).is_positive_semidefinite
x, y, k = s.symbols("x y k", positive=True)
for p in (2,3,4,7):
    kp = (1-y)/(p*y**(2*p-1))-1
    deficit = 2*y-y*y-(1+kp)*y**(2*p)
    assert s.simplify(deficit-((2-s.Rational(1,p))*y-(1-s.Rational(1,p))*y*y)) == 0
    assert s.simplify(s.diff(2-2*x+x*x+(1+k)*x**(2*p),x).subs({x:y,k:kp})) == 0
a, r = s.symbols("a r", positive=True)
assert s.simplify((a*r-k*r*r).subs(r,a/(2*k))-a*a/(4*k)) == 0
print("G402/G405/G406: anisotropic sandwich, power-cone stationary identity, linear envelope passed")
