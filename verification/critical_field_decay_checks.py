"""Small exact checks for G417–G419; not a continuum proof audit."""
import sympy as s
e=s.symbols('e',positive=True)
beta=2*e/(2+e)
assert s.simplify(beta/(2-beta)-e/2)==0
assert s.simplify(1/(2-beta)-(2+e)/4)==0
for j in range(1,8):
    Q=s.Rational(1,2); T=s.Rational(1,4)
    lhs=sum(Q**(j-1-i)*T**(-2*i) for i in range(j))
    rhs=T**(-2*(j-1))*(1-(Q*T*T)**j)/(1-Q*T*T)
    assert lhs==rhs
x,y,R=s.symbols('x y R', positive=True)
f=s.Function('f')
assert s.simplify(s.diff(f(R*x,R*y)/R,x,2)-R*s.Subs(s.diff(f(x,y),x,2),(x,y),(R*x,R*y)).doit())==0
print('PASS: exponent transfer, slip exponent, seven recurrence sums, 2D bending scaling')
