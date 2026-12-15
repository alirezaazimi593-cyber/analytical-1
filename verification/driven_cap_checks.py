"""Exact checks for G517-G521; not a continuum contact solver."""
import sympy as s

# Scalar driven support with one port: J(k)=b^2/(1+k).
k,b=s.symbols('k b', positive=True)
f=k*b/(1+k)
assert s.simplify((b-f)**2+f*f/k-b*b/(1+k))==0
assert s.limit(k*b*b/(1+k),k,s.oo)==b*b
# Reciprocal power transform: coefficients in both directions.
a,p=s.symbols('a p', positive=True)
alpha=p/(p+2)
assert s.simplify(2*alpha/(1-alpha)-p)==0
# Check optimum by direct substitution for several exact exponents.
for pp in (1,2,4):
    rr=(pp*a*k/2)**s.Rational(1,pp+2)
    val=a*rr**(-pp)+rr**2/k
    cc=a*(1+s.Rational(pp,2))*(pp*a/2)**(-s.Rational(pp,pp+2))
    assert s.simplify(val-cc*k**(-s.Rational(pp,pp+2)))==0
    al=s.Rational(pp,pp+2)
    assert s.simplify((1-al)*cc*(al*cc)**(al/(1-al))-a)==0
# Exact two-channel shear bound, with a nonorthogonal lift.
J=s.Matrix([[1,2],[0,1],[1,0]])
K=s.diag(5,7); R=s.Matrix([2,-1]); P=K+J.T*J
v=P.inv()*R
assert s.simplify(2*R.dot(v)-v.dot(P*v)-R.dot(P.inv()*R))==0
assert all((K.inv()-P.inv())[:i,:i].det()>0 for i in (1,2))
assert s.simplify(2*R.dot(K.inv()*R)-(K.inv()*R).dot(K*K.inv()*R)-R.dot(K.inv()*R))==0
# Coupled cone: y^2<=a^2*x1*x2, optimal port cost on the transition.
A=s.symbols('A', positive=True); K1=s.symbols('K1', positive=True)
K2=A**4/(4*K1)
x1=s.sqrt(s.sqrt(K2/K1)/A**2); x2=1/(A**2*x1)
assert s.simplify(K1*x1*x1+K2*x2*x2-1)==0
assert s.simplify(x1*x2-1/A**2)==0
# At tolerance 1/16 the exact log-coverage roots have product 1/4.
e=s.Rational(1,16); T=1/(s.Rational(1,2)-e)-1
lo=(T-s.sqrt(T*T-1))/2; hi=(T+s.sqrt(T*T-1))/2
assert s.simplify(lo*hi-s.Rational(1,4))==0
assert s.simplify(lo+hi-T)==0
assert lo>0 and hi>lo
print('G517-G521: scalar dual, reciprocal powers, shear shorting, coupled-cone transition and coverage roots passed.')
