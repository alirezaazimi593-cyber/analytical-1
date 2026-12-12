"""Exact elementary arithmetic for the separated-gap and band-boundary results.
Does not verify the continuum limit arguments or solve the reference contact branch.
"""
from fractions import Fraction as F
from math import factorial, sqrt, isclose

def mul(a,b):
    c=[F(0)]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b): c[i+j]+=x*y
    return c

def derivative(a): return [i*a[i] for i in range(1,len(a))]
def integral(a,lo=F(0),hi=F(1)):
    return sum(x*(hi**(i+1)-lo**(i+1))/(i+1) for i,x in enumerate(a))
f=list(map(F,[0,0,1,-2,1])); p=f
norm=[]
for i in range(3):
    norm.append(integral(mul(p,p))); p=derivative(p)
assert norm==[F(1,630),F(2,105),F(4,5)] and integral(f)==F(1,30)
# G_1(s)=exp(-s) for s>=0; G_1(-s)=(1+2s)exp(-s).
# Integrate polynomial squared times exp(-2s), s>=0. Derivatives in -s
# have identical squared norm to derivatives in s.
ps=[F(1)]; ms=[F(1),F(2)]
def deriv_exp(p):
    d=derivative(p)+[F(0)]
    return [x-y for x,y in zip(d,p)]
def eint(p): return sum(x*F(factorial(i),2**(i+1)) for i,x in enumerate(p))
vals=[]
for i in range(3):
    vals.append(eint(mul(ps,ps))+eint(mul(ms,ms)))
    ps,ms=deriv_exp(ps),deriv_exp(ms)
assert vals==[F(3),F(1),F(3)]
k=F(7); B=k/210+4/(105*k)+12/(5*k**3)
assert B==F(157,3430)
assert 1/(900*B)==F(343,14130)>5*F(539,130784)
kopt=sqrt(4+2*sqrt(382)); Bopt=kopt/210+4/(105*kopt)+12/(5*kopt**3)
assert isclose(kopt**4-8*kopt**2-1512,0,abs_tol=1e-10)
print('Capacity: rational bound k=7:',F(343,14130))
print('Optimized elementary bound (display only):',format(1/(900*Bopt),'.14f'))
# Midpoint error second primitive at unit spacing: -s^2/2 + (s-1/2)_+.
primitive=[F(0),F(0),F(-1,2)]
assert integral(primitive,hi=F(1,2))+integral([F(-1,2),F(1),F(-1,2)],F(1,2))==-F(1,24)
assert integral([F(1,24),0,F(-1,2)],hi=F(1,2))+integral([F(1,24)-F(1,2),1,F(-1,2)],F(1,2))==0
# First and last shifts by +/-1/24 preserve the first moment.
for n in [2,4,8]:
    y=[F(2*i+1,2) for i in range(n)]
    y[0]-=F(1,24);y[-1]+=F(1,24)
    assert sum(y)==F(n*n,2) and 0<y[0]<y[-1]<n
# Allocation at stationarity 3A/(1-gamma)^4=2B/gamma^3.
for gamma in [F(1,4),F(1,2),F(3,4)]:
    A=F(2); B=3*A*gamma**3/(2*(1-gamma)**4)
    assert 3*A/(1-gamma)**4==2*B/gamma**3
    assert A/(1-gamma)**3+B/gamma**2==A*(1+gamma/2)/(1-gamma)**4
print('Exact energy integrals, boundary moments, and allocation identities passed.')
