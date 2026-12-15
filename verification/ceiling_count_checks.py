import sympy as s
# Heat kernel representation of the point-evaluation Gram at zero.
t,r,h=s.symbols('t r h',positive=True)
assert s.integrate(r*s.exp(-t*r*r),(r,0,s.oo))==1/(2*t)
assert s.integrate(s.exp(-t),(t,0,s.oo))/(4*s.pi)==1/(4*s.pi)
# Bessel kernel integral, independent symbolic check of the representation.
F=h*s.besselk(1,h)
assert s.simplify(s.diff(F,h,2)-s.diff(F,h)/h-F)==0
v=s.symbols("v",real=True)
assert s.simplify((h*s.exp(v)/2+h*s.exp(-v)/2)-h*s.cosh(v)).rewrite(s.exp).simplify()==0
# Exact independent scalar relaxation and gain.
a,y,x,w=s.symbols('a y x w',positive=True)
E=(y-a*x)**2+w*y*y
assert s.simplify(E.subs(y,a*x/(1+w))-a*a*x*x*w/(1+w))==0
# Two active weights: water filling and equal derivatives.
a1,a2,b1,b2=s.symbols('a1 a2 b1 b2',positive=True)
# b_i is sqrt(s_i), H is reciprocal sqrt(multiplier).
H=(1+1/b1**2+1/b2**2)/(a1/b1+a2/b2)
w1=H*a1/b1-1/b1**2
w2=H*a2/b2-1/b2**2
assert s.simplify(w1+w2-1)==0
assert s.simplify(a1*a1*b1*b1/(1+b1*b1*w1)**2-1/H**2)==0
assert s.simplify(a2*a2*b2*b2/(1+b2*b2*w2)**2-1/H**2)==0
# Packing exponent: h=N^(-1/d), energy N h^-2.
N,d=s.symbols('N d',positive=True)
assert s.simplify(1/(N*(N**(-1/d))**-2)-N**(-1-2/d))==0
# Finite-budget trial amplitude and stratified variance formula.
q,b=s.symbols('q b',positive=True)
assert s.simplify(2*q*(q/b)-b*(q/b)**2-q*q/b)==0
p,z1,z2=s.symbols('p z1 z2',real=True)
mu=p*z1+(1-p)*z2
assert s.expand(p*(z1-mu)**2+(1-p)*(z2-mu)**2-p*(1-p)*(z1-z2)**2)==0
print('Bessel kernel, scalar relaxation, allocation, packing and variance identities: PASS')
