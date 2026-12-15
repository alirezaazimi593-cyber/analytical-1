"""Exact algebra checks for G444-G448; not a continuum benchmark."""
import sympy as s
import hashlib
from pathlib import Path
q,t,x,y=s.symbols('q t x y', positive=True)
assert s.simplify(q*x*x+t*q/(q-t)*y*y-t*(x+y)**2-((q-t)*x-t*y)**2/(q-t))==0
alpha,A,W=s.symbols('alpha A W', positive=True)
T=(alpha*A/W)**(1/(1+alpha))
assert s.simplify(W*T**(alpha+1)-alpha*A)==0
beta=alpha/(1+alpha)
assert s.simplify(beta/(1-beta)-alpha)==0
# Exact independent versus shared budget dual: two discrete modes, two sites,
# group n sees mode 1 only at p1, group t sees mode 2 only at p2.
K,L=s.symbols('K L', positive=True)
a=L/(K+L)
assert s.simplify(K*a-L*(1-a))==0
assert s.simplify(K*a-K*L/(K+L))==0
# Half-group lower bound for shared optimum: harmonic value >= min(K,L)/2.
assert s.simplify(2*K*L/(K+L)-K-K*(L-K)/(K+L))==0
# Fourier integral for the normal point increment on R^2.
r,h=s.symbols('r h', positive=True)
primitive=(s.log(1+r*r)+1/(1+r*r))/2
assert s.simplify(s.diff(primitive,r)-r**3/(1+r*r)**2)==0
assert s.simplify(s.integrate(4*r/(1+r*r)**2,(r,1/h,s.oo))-2/(1+h**-2))==0
# Explicit scalar maximum for the squared visibility envelope.
a0,k,b=s.symbols('a0 k b', positive=True)
rstar=(a0*b/k)**(1/(1-b))
assert s.simplify(s.powdenest(k*rstar**(1-b),force=True)-a0*b)==0
print('transport square, scalar balance, mixed budget, Fourier integral: PASS')
