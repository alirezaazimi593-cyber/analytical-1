"""Directed rational extension of the U56 margin test to c in [.19,.20]."""
from fractions import Fraction as F
from functools import lru_cache
from math import factorial
if not __debug__:
    raise RuntimeError('assertions required')
def exp_low(x):
    return sum(x**j/factorial(j) for j in range(18))
def log_low(x):
    t=(x-1)/(x+1)
    return 2*(sum(t**(2*j+1)/(2*j+1) for j in range(6))
              -abs(t)**13/(13*(1-t*t)))
def down(x): return F((x*10**8)//1,10**8)
def up(x): return -down(-x)
@lru_cache(None)
def logs(x): return down(log_low(x)),-down(log_low(1/x))
@lru_cache(None)
def R(c): return up(48/exp_low(3+2*c))
cl,cu=F('.19'),F('.20')
for c in (cl,cu):
    assert R(c)+9*c-(16*c+9)/3+2*c/3<0
assert F('.28')*exp_low(F('1.28'))>1
assert logs(F('.75'))[0]>F('-.29')
assert logs(F('1.13'))[0]>F('.12')
assert cl+logs(F('.75'))[0]>F('-.13')
assert (F('1.3')-1)/(F('1.3')+1)>F('.13')
assert F('.28')-cl+F('.29')<F('1.28')*F('.321')
assert F(3)*F('.41')/F('1.28')<F('.962')
assert F('16')*cl*(1+cl)>F(25,9)
assert F('.354')<1-F('.13')-F('1.28')*F('.321')
assert F(1,2)/exp_low(F(1))+F('1.3')*F('.13')<F('.354')
assert logs(F('.275'))[1]+1+F('.275')<0
assert logs(F('.28'))[0]+1+F('.28')>0
W=[]
for i in range(260):
    a,h=F(i,200),F(i+1,200)
    if h<=F('.275'):
        p=up(-h*logs(h)[0]/(1+h))
    elif a>=F('.28'):
        p=up(-a*logs(a)[0]/(1+a))
    else:
        p=F('.28')
    rr=F(1) if a==0 else max(F(1), (1+a)*logs(1+a)[0]/a)
    W.append((p,h,rr))
@lru_cache(None)
def L(t,v): return max([F(0)]+[z*(p-t-v*(rr-1)) for p,z,rr in W if p>t+v*(rr-1)])
def D(y): return y*y-3+2/y
leaves=0
def verify(c,C,x,X,u,U,n):
    global leaves
    a=c+logs(x)[0]
    if a+F('1.28')*u>=F('.28'):
        leaves+=1; return
    Y=min(F('.962'),4*X*U)
    dx=max(0,1-X,x-1)
    xterm=8*(c*(1+2/X)+1+1/X)*dx**2
    cross=(1-Y**2)*(1/X-1) if X<=1 else 1/X-1
    xx=max(x,min(F(1),X))
    lx=max(0,logs(xx)[0]-1+1/xx)
    s=xterm+c*D(Y)+cross+8*x*x*lx
    if X<=1:
        # combined y dependence decreases for y<=1 since a<=c
        s+=Y*Y*lx
    price=R(c)+48*X*X*max(0,C+logs(X)[1])*U*(1-U)
    if s>price:
        leaves+=1; return
    lower=F(((a+u)*1000/(1-u))//1,1000)
    vv=F((u*1000/(1-u))//1,1000)
    err=48*X*X*(1-u)**2*L(lower,vv)
    if s>err:
        leaves+=1; return
    assert n<36,(c,C,x,X,u,U,s,price,err)
    if C-c>=X-x and C-c>=U-u:
        v=(c+C)/2
        verify(c,v,x,X,u,U,n+1); verify(v,C,x,X,u,U,n+1)
    elif X-x>=U-u:
        v=(x+X)/2
        verify(c,C,x,v,u,U,n+1); verify(c,C,v,X,u,U,n+1)
    else:
        v=(u+U)/2
        verify(c,C,x,X,u,v,n+1); verify(c,C,x,X,v,U,n+1)
verify(cl,cu,F('.75'),F('1.13'),F(0),F('.321'),0)
print('Extended U56 passed on',leaves,'closed rational boxes.')
