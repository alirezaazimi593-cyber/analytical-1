"""Rational box proof of U56. All boxes are closed. Python 3, assertions on."""
from fractions import Fraction as F
from functools import lru_cache
from math import factorial
if not __debug__:
    raise RuntimeError("assertions required")
def exp_low(x):
    return sum(x**j/factorial(j) for j in range(18))
def log_low(x):
    # 2 atanh(t), with the absolute geometric tail subtracted
    t=(x-1)/(x+1)
    return 2*(sum(t**(2*j+1)/(2*j+1) for j in range(6))
              -abs(t)**13/(13*(1-t*t)))
def down(x):
    return F((x*10**8)//1,10**8)
def up(x):
    return -down(-x)
@lru_cache(None)
def logs(x):
    return down(log_low(x)),-down(log_low(1/x))
@lru_cache(None)
def R(c):
    return up(48/exp_low(3+2*c))
for c in (F('.20'),F(2,5)):
    assert R(c)+9*c-(16*c+9)/3+2*c/3<0
assert F('.28')*exp_low(F('1.28'))>1
assert logs(F('.75'))[0]>F('-.29')
assert logs(F('1.11'))[0]>F('.10')
# Upper bounds on P in w boxes, plus w. P decreases beyond .28.
W=[]
for i in range(56,250):
    a,h=F(i,200),F(i+1,200)
    p=F('.28') if i==56 else min(F('.28'),up(-a*logs(a)[0]/(1+a)))
    W.append((p,h))
# First interval [0,.28] is covered by the first box upper values.
assert W[0][0]==F('.28')
@lru_cache(None)
def L(t):
    return max([F(0)]+[z*(p-t) for p,z in W if p>t])
def D(y):
    return y*y-3+2/y
leaves=0
def verify(c,C,x,X,u,U,n):
    global leaves
    a=c+logs(x)[0]
    # P <= .28, hence no loss at all here
    if a+F('1.28')*u>=F('.28'):
        leaves+=1
        return
    Y=min(F('.92'),4*X*U)
    dx=max(0,1-X,x-1)
    xterm=8*(c*(1+2/X)+1+1/X)*dx**2
    cross=(1-Y**2)*(1/X-1) if X<=1 else 1/X-1
    xx=max(x,min(F(1),X))
    s=xterm+c*D(Y)+cross+8*x*x*max(0,logs(xx)[0]-1+1/xx)
    price=R(c)+48*X*X*max(0,C+logs(X)[1])*U*(1-U)
    if s>price:
        leaves+=1
        return
    lower=F(((a+u)*1000/(1-u))//1,1000)
    err=48*X*X*(1-u)**2*L(lower)
    if s>err:
        leaves+=1
        return
    assert n<36,(c,C,x,X,u,U,s,price)
    if C-c>=X-x and C-c>=U-u:
        v=(c+C)/2
        verify(c,v,x,X,u,U,n+1)
        verify(v,C,x,X,u,U,n+1)
    elif X-x>=U-u:
        v=(x+X)/2
        verify(c,C,x,v,u,U,n+1)
        verify(c,C,v,X,u,U,n+1)
    else:
        v=(u+U)/2
        verify(c,C,x,X,u,v,n+1)
        verify(c,C,x,X,v,U,n+1)
verify(F('.20'),F(2,5),F('.75'),F('1.11'),F(0),F('.31'),0)
print("U56 passed on",leaves,"closed rational boxes.")

assert leaves==2150
# U57 signs using rational enclosures for log(2), sqrt(2).
lo,hi=logs(F(2))
assert F('.693')<lo<=hi<F('.694')
assert F('1.414')**2<2<F('1.415')**2
assert F('7.5')-F('4.5')*lo-4/hi<0
assert F('17.5')-12*hi-4/lo>0
assert 3*lo+20-24*hi>0
assert (2-F('1.414'))*(4*lo-F('3.5'))/8+lo/8>0
assert 4*hi<F('3.5')
print("U57 tangent signs passed.")

# U60. Retain a Gaussian test of the quadratic remainder.
for c in (F('.10'),F(2,5)):
    assert R(c)+9*c-(16*c+9)/3+2*c/3<0
assert F('.28')*exp_low(F('1.28'))>1
assert logs(F('.75'))[0]>F('-.29')
assert logs(F('1.21'))[0]>F('.18')
# Upper bounds on P in w boxes, plus w. P decreases beyond .28.
W=[]
for i in range(56,300):
    a,h=F(i,200),F(i+1,200)
    p=F('.28') if i==56 else min(F('.28'),up(-a*logs(a)[0]/(1+a)))
    W.append((p,h))
# First interval [0,.28] is covered by the first box upper values.
assert W[0][0]==F('.28')
@lru_cache(None)
def L(t):
    return max([F(0)]+[z*(p-t) for p,z in W if p>t])
def D(y):
    return y*y-3+2/y
assert L(F('-.19'))<F('.33')
def coef(v):
    return (1+v/2+v*v/6)/(1+v+v*v/2+v**3/6)
grid=[(p,z,coef(z*(1+z))) for p,z in W]
@lru_cache(None)
def refined(t):
    def bound(q):
        return max([F(0)]+[z*(p-t-q*fac) for p,z,fac in grid if p>t])+F(11,10)*q*q/4
    return min(bound(F(i,100)) for i in (6,10,14,18,22,26,30,34,38,42))
leaves=0
def verify(c,C,x,X,u,U,n):
    global leaves
    a=c+logs(x)[0]
    # P <= .28, hence no loss at all here
    if a+F('1.28')*u>=F('.28'):
        leaves+=1
        return
    Y=4*X*U
    dx=max(0,1-X,x-1)
    xterm=8*(c*(1+2/X)+1+1/X)*dx**2
    cross=min(1/X-1,(1-Y**2)*(1/x-1),(1-Y**2)*(1/X-1))
    xx=max(x,min(F(1),X))
    s=xterm+c*D(min(F(1),Y))+cross+8*x*x*max(0,logs(xx)[0]-1+1/xx)
    price=R(c)+48*X*X*max(0,C+logs(X)[1])*U*(1-U)
    if s>price:
        leaves+=1
        return
    lower=F(((a+u)*1000/(1-u))//1,1000)
    err=48*X*X*(1-u)**2*L(lower)
    if s>err or s>48*X*X*(1-u)**2*refined(lower):
        leaves+=1
        return
    assert n<36,(c,C,x,X,u,U,s,price)
    if C-c>=X-x and C-c>=U-u:
        v=(c+C)/2
        verify(c,v,x,X,u,U,n+1)
        verify(v,C,x,X,u,U,n+1)
    elif X-x>=U-u:
        v=(x+X)/2
        verify(c,C,x,v,u,U,n+1)
        verify(c,C,v,X,u,U,n+1)
    else:
        v=(u+U)/2
        verify(c,C,x,X,u,v,n+1)
        verify(c,C,x,X,v,U,n+1)
verify(F('.10'),F(2,5),F('.75'),F('1.21'),F(0),F('.37'),0)
print("U60 passed on",leaves,"closed rational boxes.")

assert leaves==379

# U63. Asymmetric Gaussian on the unit gap.
for c in (F('.08'),F(2,5)):
    assert R(c)+9*c-(16*c+9)/3+2*c/3<0
assert F('.28')*exp_low(F('1.28'))>1
assert logs(F('.75'))[0]>F('-.29')
assert logs(F('1.24'))[0]>F('.21')
# Upper bounds on P in w boxes, plus w. P decreases beyond .28.
W=[]
for i in range(0,340):
    a,h=F(i,200),F(i+1,200)
    p=(min(F('.28'),up(-h*logs(h)[0]/(1+h))) if i<55 else
       F('.28') if i<=56 else min(F('.28'),up(-a*logs(a)[0]/(1+a))))
    W.append((p,h))
assert -logs(F('.275'))[1]>F('1.275')
def D(y):
    return y*y-3+2/y
assert 1-1/exp_low(F(1))>F('.632')
def coef(v):
    return (1+v/2+v*v/6)/(1+v+v*v/2+v**3/6)
grid=[(p,z,down((F('.632')+max(F(0),z-F('.005'))*coef(z*z))/(1+z)))
      for p,z in W]
@lru_cache(None)
def options(t):
    def bound(q):
        a=max([F(0)]+[z*(p-t-q*fac) for p,z,fac in grid if p>t])
        return (a+F(16,100)*q*q, a+F('.633')*q)
    return [bound(F(i,100)) for i in range(0,61,2)]
def refined(t,cap):
    return min([v for v,r in options(t) if r<=cap], default=None)
leaves=0
def verify(c,C,x,X,u,U,n):
    global leaves
    a=c+logs(x)[0]
    # P <= .28, hence no loss at all here
    if a+F('1.28')*u>=F('.28'):
        leaves+=1
        return
    Y=4*X*U
    dx=max(0,1-X,x-1)
    xterm=8*(c*(1+2/X)+1+1/X)*dx**2
    cross=min(1/X-1,(1-Y**2)*(1/x-1),(1-Y**2)*(1/X-1))
    xx=max(x,min(F(1),X))
    s=xterm+c*D(min(F(1),Y))+cross+8*x*x*max(0,logs(xx)[0]-1+1/xx)
    price=R(c)+48*X*X*max(0,C+logs(X)[1])*U*(1-U)
    if s>price:
        leaves+=1
        return
    lower=F(((a+u)*1000/(1-u))//1,1000)
    cap=F(((a+1-F('1.28')*U)*100)//1,100)
    best=refined(lower,cap)
    if best is not None and s>48*X*X*(1-u)**2*best:
        leaves+=1
        return
    assert n<36,(c,C,x,X,u,U,s,price)
    if C-c>=X-x and C-c>=U-u:
        v=(c+C)/2
        verify(c,v,x,X,u,U,n+1)
        verify(v,C,x,X,u,U,n+1)
    elif X-x>=U-u:
        v=(x+X)/2
        verify(c,C,x,v,u,U,n+1)
        verify(c,C,v,X,u,U,n+1)
    else:
        v=(u+U)/2
        verify(c,C,x,X,u,v,n+1)
        verify(c,C,x,X,v,U,n+1)
verify(F('.08'),F(2,5),F('.75'),F('1.24'),F(0),F('.4'),0)
print("U63 passed on",leaves,"closed rational boxes.")



# U65. Gaussian with first derivative and sharper chord deficit.
for c in (F('.06'),F(2,5)):
    assert R(c)+9*c-(16*c+9)/3+2*c/3<0
assert F('.28')*exp_low(F('1.28'))>1
assert logs(F('.75'))[0]>F('-.29')
assert logs(F('1.26'))[0]>F('.23')
# Upper bounds on P in w boxes, plus w. P decreases beyond .28.
W=[]
for i in range(0,340):
    a,h=F(i,200),F(i+1,200)
    p=(min(F('.28'),up(-h*logs(h)[0]/(1+h))) if i<55 else
       F('.28') if i<=56 else min(F('.28'),up(-a*logs(a)[0]/(1+a))))
    W.append((p,h))
assert -logs(F('.275'))[1]>F('1.275')
def D(y):
    return y*y-3+2/y
assert 1-F('1.4')/exp_low(F(1))>F('.484')
assert exp_low(F(1))+F(2,factorial(18))<F('2.719') and 1-F('1.4')/F('2.719')<F('.486')
def coef(v):
    return (1+v/2+v*v/6)/(1+v+v*v/2+v**3/6)
grid=[(p,z,down((F('.484')+max(F(0),z-F('.005'))*coef(z*z)+F('.4')*max(0,1-z*z))/(1+z)))
      for p,z in W]
Q=10**10
lines=[]
for i in range(0,61,2):
    q=F(i,100)
    lines.append((q,[(int(200*z),-int(-Q*(p-q*fac)//1),int(Q*(z-F('.005'))/(2+z))) for p,z,fac in grid]))
@lru_cache(None)
def refined(t,cap,v):
    m=int(Q*t)
    res=[]
    for q,line in lines:
        a=F(max(0,max(z*(p-m-(v*w)//1000) for z,p,w in line)),200*Q)
        if a+F('.486')*q<=cap:
            res.append(a+F('.1856')*q*q)
    return min(res,default=None)
leaves=0
def verify(c,C,x,X,u,U,n):
    global leaves
    a=c+logs(x)[0]
    # P <= .28, hence no loss at all here
    if a+F('1.28')*u>=F('.28'):
        leaves+=1
        return
    Y=4*X*U
    dx=max(0,1-X,x-1)
    xterm=8*(c*(1+2/X)+1+1/X)*dx**2
    cross=min(1/X-1,(1-Y**2)*(1/x-1),(1-Y**2)*(1/X-1))
    xx=max(x,min(F(1),X))
    s=xterm+c*D(min(F(1),Y))+cross+8*x*x*max(0,logs(xx)[0]-1+1/xx)
    price=R(c)+48*X*X*max(0,C+logs(X)[1])*U*(1-U)
    if s>price:
        leaves+=1
        return
    lower=F(((a+u)*1000/(1-u))//1,1000)
    cap=F(((a+1-F('1.28')*U)*100)//1,100)
    best=refined(lower,cap,int(1000*u/(1-u)))
    if best is not None and s>48*X*X*(1-u)**2*best:
        leaves+=1
        return
    assert n<47,(c,C,x,X,u,U,s,price)
    if C-c>=X-x and C-c>=U-u:
        v=(c+C)/2
        verify(c,v,x,X,u,U,n+1)
        verify(v,C,x,X,u,U,n+1)
    elif X-x>=U-u:
        v=(x+X)/2
        verify(c,C,x,v,u,U,n+1)
        verify(c,C,v,X,u,U,n+1)
    else:
        v=(u+U)/2
        verify(c,C,x,X,u,v,n+1)
        verify(c,C,x,X,v,U,n+1)
verify(F('.06'),F(2,5),F('.75'),F('1.26'),F(0),F('.41'),0)
print("U65 passed on",leaves,"closed rational boxes.")
assert leaves==918

# U66. A three-atom test in the exact logarithmic kernel norm.
assert logs(F('.60'))[1]<-F(1,2)<logs(F('.61'))[0]
assert 2*F('.184')*exp_low(F(1))>1
# Strict no-loss test for x<1<y, z=1/x. Here y<=2/z.
c=F('.05')
for i in range(100):
    z,Z=1+F(i,300),1+F(i+1,300)
    for j in range(200):
        y,Y=1+F(j,200),1+F(j+1,200)
        if z*y>2:
            continue
        coeff=8*(1+z+c*(1+2*z))+4/Z+z*y*y/2
        assert 4*c*coeff*(1+2/Y)>(Z*(1+Y))**2
for c in (F('.05'),F(2,5)):
    assert R(c)+9*c-(16*c+9)/3+2*c/3<0
assert F('.28')*exp_low(F('1.28'))>1
assert logs(F('.75'))[0]>F('-.29')
assert logs(F('1.26'))[0]>F('.23')
# Upper bounds on P in w boxes, plus w. P decreases beyond .28.
W=[]
for i in range(0,340):
    a,h=F(i,200),F(i+1,200)
    p=(min(F('.28'),up(-h*logs(h)[0]/(1+h))) if i<55 else
       F('.28') if i<=56 else min(F('.28'),up(-a*logs(a)[0]/(1+a))))
    W.append((p,h))
assert -logs(F('.275'))[1]>F('1.275')
def D(y):
    return y*y-3+2/y
A=F('.28')
def K(x,low):
    return 0 if x==0 else x*x*logs(abs(x))[0 if low else 1]
d=K(1+A,False)-K(A,True)
cost=-(1+A)*K(A,True)+A*K(1+A,False)
def left(z):
    l=z-F('.005')
    # lower bound K(w-A) from global minimum or monotonicity
    a=max(0,l-A,A-z)
    b=max(abs(l-A),abs(z-A))
    def lo(a,b):
        return K(b,True) if b<=F('.60') else K(a,True) if a>=F('.61') else F('-.184')
    return max(0,lo(a,b)-(1+A)*max(K(l,False),K(z,False))+A*K(1+l,True)-(1+l)*K(A,False)+l*K(1+A,True))
grid=[(p,z,down(left(z)/(z*(1+z)))) for p,z in W]
Q=10**10
lines=[]
for i in range(0,61,2):
    q=F(i,100)
    lines.append((q,[(int(200*z),-int(-Q*(p-q*fac)//1),int(Q*(z-F('.005'))/(2+z))) for p,z,fac in grid]))
@lru_cache(None)
def refined(t,cap,v):
    m=int(Q*t)
    res=[]
    for q,line in lines:
        a=F(max(0,max(z*(p-m-(v*w)//1000) for z,p,w in line)),200*Q)
        if a+d*q<=cap:
            res.append(a+cost*q*q)
    return min(res,default=None)
leaves=0
def verify(c,C,x,X,u,U,n):
    global leaves
    a=c+logs(x)[0]
    # P <= .28, hence no loss at all here
    if a+F('1.28')*u>=F('.28'):
        leaves+=1
        return
    Y=4*X*U
    dx=max(0,1-X,x-1)
    xterm=8*(c*(1+2/X)+1+1/X)*dx**2
    cross=min(1/X-1,(1-Y**2)*(1/x-1),(1-Y**2)*(1/X-1))
    xx=max(x,min(F(1),X))
    s=xterm+c*D(min(F(1),Y))+cross+8*x*x*max(0,logs(xx)[0]-1+1/xx)
    price=R(c)+48*X*X*max(0,C+logs(X)[1])*U*(1-U)
    if s>price:
        leaves+=1
        return
    lower=F(((a+u)*1000/(1-u))//1,1000)
    cap=F(((a+1-F('1.28')*U)*100)//1,100)
    best=refined(lower,cap,int(1000*u/(1-u)))
    if best is not None and s>48*X*X*(1-u)**2*best:
        leaves+=1
        return
    assert n<47,(c,C,x,X,u,U)
    if C-c>=X-x and C-c>=U-u:
        v=(c+C)/2
        verify(c,v,x,X,u,U,n+1)
        verify(v,C,x,X,u,U,n+1)
    elif X-x>=U-u:
        v=(x+X)/2
        verify(c,C,x,v,u,U,n+1)
        verify(c,C,v,X,u,U,n+1)
    else:
        v=(u+U)/2
        verify(c,C,x,X,u,v,n+1)
        verify(c,C,x,X,v,U,n+1)
verify(F('.05'),F(2,5),F('.75'),F('1.26'),F(0),F('.41'),0)
print("U66 passed on",leaves,"closed rational boxes.")
assert leaves==371
