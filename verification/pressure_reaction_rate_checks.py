"""Small exact checks for G423–G425; not continuum validation."""
import sympy as s
kn,kt,a,b=s.symbols('kn kt a b',positive=True)
x=a/kn;y=b/kt
D=kn*x*x+kt*y*y
assert s.simplify((a*x+b*y)**2/D-(a*a/kn+b*b/kt))==0
F,m=s.symbols('F m',real=True)
assert s.expand((m-F)+F-m)==0
k,A,alpha=s.symbols('k A alpha',positive=True)
assert s.simplify(-s.diff(A*k**(-alpha),k)-alpha*A*k**(-alpha-1))==0
x=s.symbols('x',real=True)
energy=(x-1)**2+1+k*x*x
xmin=1/(1+k)
assert s.simplify(s.diff(energy,x).subs(x,xmin))==0
assert s.simplify(2-energy.subs(x,xmin)-1/(1+k))==0
assert s.simplify(-s.diff(1/(1+k),k)-xmin**2)==0
print('PASS: weighted directional optimum, signed balance, power derivative, exact cone reaction example')
