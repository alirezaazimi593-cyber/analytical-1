"""Independent F14-F17 bounds. Run with Python 3 and assertions enabled."""
from fractions import Fraction as F
from math import factorial, isqrt
if not __debug__:
    raise RuntimeError("assertions required")

def root(x,up=False):
    m=10**24
    n=isqrt(int(x*m*m))
    return F(n+int(up),m)

def atan(k):
    a=sum(F((-1)**j,(2*j+1)*k**(2*j+1)) for j in range(24))
    return a,a+F(1,49*k**49)
p,q=atan(5)
u,v=atan(239)
ql,qh=(16*p-4*v)/500,(16*q-4*u)/500
sl,sh=F("1.493833022071262207528240241235"),F("1.493833022071262207528240241236")
nu,t,b=F(3,10),F(3,2),150
D=200000*t**3/(12*(1-nu**2))
al,ah=root(sl*t/(D*qh**2)),root(sh*t/(D*ql**2),True)
rl,rh=ql*root(1-ah),qh*root(1-al,True)
zl,zh=ql*root(1+al),qh*root(1+ah,True)
assert 1-nu<al<ah<1 and 0<rl<rh<zl<zh and 150*zh<2

# Taylor enclosures for cosh and sinh. The discarded tail from degree
# 35 on is bounded by twice the first exponential majorant there.
def hyp(x,s=0,up=False):
    assert 0<=x<=2
    a=sum(x**j/factorial(j) for j in range(s,35,2))
    return a+(2*x**35/factorial(35) if up else 0)
def out(x,up=False):
    m=10**22
    return F((x*m).__floor__()+int(up),m)

cl=out((al+nu-1)*hyp(75*rl)/((1+ah-nu)*hyp(75*zh,0,True)))
ch=out((ah+nu-1)*hyp(75*rh,0,True)/((1+al-nu)*hyp(75*zl)),True)
def norm(r,z,c,q,up):
    def I(k): return out(hyp(75*k,1,up)/k,up)
    # sinh(75 k)/k increases for positive k
    diff=zh-rl if up else zl-rh
    return root(t*q*q*(75+I(2*r)+2*c*(I(z+r)+I(diff))+c*c*(75+I(2*z))),up)
nl,nh=norm(rl,zl,cl,ql,False),norm(rh,zh,ch,qh,True)
def phi(x,up):
    r,z,c,n=(rh,zh,ch,nl) if up else (rl,zl,cl,nh)
    return out((hyp(r*x,0,up)+c*hyp(z*x,0,up))/n,up)
def deriv(x):
    return out((rl*hyp(rl*x,1)+cl*zl*hyp(zl*x,1))/nh)
s1=D*((1-nu**2)*ql**2+2*(1-nu)*(500*ql/b)**2)/t


def integrate(P,Q,l,m,n):
    def fac(i,k): return factorial(i)//factorial(i-k)
    return sum(F(P[i]*Q[j]*fac(i,m)*fac(j,n)*l**(1+i+j-m-n),1+i+j-m-n)
               for i in range(m,len(P)) for j in range(n,len(Q)))
def trial(o,e,coef):
    from math import comb
    l=b-o
    s=o//2
    h=s-e
    A,B,C,E,J,K,R,S=coef
    assert o%2==0 and h>0
    def W(z):
        return [int(i==0)+sum(amp*comb(n,i)*z**(n-i)
                   for n,amp in ((2,A),(4,B)) if n>=i) for i in range(5)]
    f=W(h)
    fw=W(s)+[0,0]
    fw[0]-=C*e*e
    fw[1]-=2*e*C
    fw[2:]=[v+x for v,x in zip(fw[2:],(E,J,K,R,S))]
    term=lambda i,j: (integrate(fw,fw,l,i,j)+2*integrate(W(0),W(0),h,i,j)
                 +2*integrate(f,f,e,i,j)+2*integrate([0,0,C],[0,0,C],e,i,j))
    m=term(0,0)
    a=2*((1-nu)*term(1,1)-nu*term(0,2))
    y=term(2,2)+16*C*C*e
    assert C>=0 and m>0
    return D*(y+max(ql**2*a,qh**2*a)+qh**4*m)/(t*ql**2*m)-sl


# Closed rational intervals, with directed rounding to a fixed denominator
scale=10**24
def ceildiv(x,y): return -((-x)//y)
class I:
    def __init__(self,x,y=None):
        if isinstance(x,I):
            self.l,self.h=x.l,x.h
            return
        if y is None: y=x
        self.l=int(F(x*scale)//1)
        self.h=int(-((-F(y*scale))//1))
        assert self.l<=self.h
    @staticmethod
    def pair(x,y):
        assert x<=y
        z=object.__new__(I)
        z.l,z.h=x,y
        return z
    def __neg__(self): return I.pair(-self.h,-self.l)
    def __add__(self,v):
        v=I(v)
        return I.pair(self.l+v.l,self.h+v.h)
    __radd__=__add__
    def __sub__(self,v): return self+-I(v)
    def __rsub__(self,v): return -self+v
    def __mul__(self,v):
        v=I(v)
        h=[x*y for x in (self.l,self.h) for y in (v.l,v.h)]
        return I.pair(min(h)//scale,ceildiv(max(h),scale))
    __rmul__=__mul__
    def __truediv__(self,v):
        v=I(v)
        assert v.l*v.h>0
        return self*I.pair(scale*scale//v.h,ceildiv(scale*scale,v.l))
    def high(self): return F(self.h,scale)
    def low(self): return F(self.l,scale)
def col(*v): return [[I(x)] for x in v]
def mul(A,B):
    assert len(A[0])==len(B)
    return [[sum(x*y for x,y in zip(row,cc)) for cc in zip(*B)] for row in A]
def inverse(T):
    (a,b),(c,d)=T
    det=a*d-b*c
    return [[d/det,-b/det],[-c/det,a/det]]
def propagator(A):
    assert all(sum(max(abs(v.l),abs(v.h)) for v in row)<=3*scale for row in A)
    powers=[[[I(int(i==j)) for j in range(4)] for i in range(4)]]
    for n in range(1,39):
        powers.append([[v/n for v in row] for row in mul(powers[-1],A)])
    rem=F(2*3**39,factorial(39))
    def T(x,even=False):
        assert 0<=x.low()<=x.high()<=1
        z=x*x if even else x
        ans=[]
        for i in range(4):
            row=[]
            for j in range(4):
                v=I(0)
                for M in powers[::-2 if even else -1]:
                    v=v*z+M[i][j]
                row.append(v+I(-rem,rem))
            ans.append(row)
        return ans
    return T
def slope_kernel(o,d):
    q=I(ql,qh)
    sig=I(sl,sh)+d
    k=q*q*b*b
    A=[list(map(I,r)) for r in ((0,1,0,0),(0,0,1,0),(0,0,0,1),
       (sig*t*k*b*b/D-k*k,0,2*k,0))]
    U=[[I(1),I(0)],[I(0),I(1)],[nu*k,I(0)],[I(0),(2-nu)*k]]
    B=[[-nu*k,I(0),I(1),I(0)],[I(0),-(2-nu)*k,I(0),I(1)]]
    T=propagator(A)
    H=inverse(mul(B,mul(T(I(1)),U)))
    yc=F(2*b-o,2*b)
    Z=mul(mul(U,H),B)
    row=[T(I(yc))[1]]
    right=mul(T(I(1-yc)),col(0,0,1,0))

    def slope(v):
        a=mul(mul(row,T(v,True)),mul(Z,mul(T(v,True),right)))[0][0]
        kernel=(a-T(2*v)[1][2]/4)*b/D
        x=75-o//2
        def piece(r0,r1):
            z=I(r0,r1)
            val=I(hyp(r0*x,1),hyp(r1*x,1,True))
            fac=I(hyp(r0*b*v.low()),hyp(r1*b*v.high(),0,True))
            return z*val*fac
        m=(piece(rl,rh)+I(cl,ch)*piece(zl,zh))/I(nl,nh)
        return kernel+m*m/d
    def convex(v):
        C=T(v,True)
        E=T(v)
        S=[[x-y for x,y in zip(r,s)] for r,s in zip(E,C)]
        C1=mul(A,S)
        C2=mul(A,mul(A,C))
        def term(P,Q):
            return mul(mul(row,P),mul(Z,mul(Q,right)))[0][0]
        diff=term(C2,C)+2*term(C1,C1)+term(C,C2)-mul(A,mul(A,T(2*v)))[1][2]
        x=75-o//2
        # m(v)>=m(0), m''(v)>=m''(0)
        m2=(rl**3*hyp(rl*x,1)+cl*zl**3*hyp(zl*x,1))*b*b/nh
        return diff*b/D+I(2*deriv(x)*m2/d)
    # Independent reciprocity and averaging check at the two cuts.
    def direct(s,z):
        v=mul([T(I(s))[1]],mul(Z,mul(T(I(1-z)),col(0,0,1,0))))[0][0]
        if s>z:
            v-=T(I(s-z))[1][2]
        return v*b/D
    def contains_zero(v):
        return v.l<=0<=v.h
    cut=F(o,4*b)
    j,k0=yc-cut,yc+cut
    assert contains_zero(direct(j,k0)-direct(k0,j))
    avg=(direct(j,j)+direct(j,k0)+direct(k0,j)+direct(k0,k0))/4
    def der_bound(x):
        high=(rh*hyp(rh*x,1,True)+ch*zh*hyp(zh*x,1,True))/nl
        return I(deriv(x),high)
    m=(der_bound(b*j-75)+der_bound(b*k0-75))/2
    assert contains_zero(avg+m*m/d-slope(I(cut)))
    return slope,convex


cases=[
 (20,5,F(".021055"),[47856791671066679,270339138619,3742127959453355,
 -11226128130475169,-408265883904,-70409850658,12078605,639598]),
 (40,10,F(".016048"),[48541216438730205,273297850976,3377379400965872,
 -10136314277127896,-636160038886,-61344970095,59047776,673704])]


for o,e,du,coef in cases:
    assert trial(o,e,[F(i,10**22) for i in coef])<du
    assert sh+du<D*ql**2/t and sh+du<s1
    f,c=slope_kernel(o,du)
    w=o-2*e
    u=F(w,2*b)
    assert all(c(I(u*i/4,u*(i+1)/4)).low()>0 for i in range(4))
    m0=f(I(0)).high()
    me=f(I(u)).high()
    assert me<m0
    a2=out(w*w*(m0-(m0-me)*(root(F(2))-1)),True)
    x=75-o//2
    m2=(rl**3*hyp(rl*x,1)+cl*zl**3*hyp(zl*x,1))*b*b/nh
    b0=out(w*(deriv(x)+m2*u*u/8))
    rigid=out((deriv(x)+m2*u*u/2)**2/me)
    d0=phi(75,True)-phi(75-o,False)
    de=phi(75-e,True)-phi(75-o+e,False)
    beta=2*d0**2+de**2
    co=1-nu**2/(1-(sh+du)*t/(4*D*ql**2))
    C=root(beta*w**3/(3*D*co),True)

    # Compare the exact stationary minimum to the deficit constant
    ds=F('.019639') if o==20 else F('.013909')
    alimit=root(a2*ds,True)
    assert 0<alimit<b0
    k=alimit/b0
    zlo=4*k/(3+root(9-8*k*k,True))
    zhi=4*k/(3+root(9-8*k*k))
    assert 0<zlo<zhi<1
    # Square the positive margin before multiplication by 27.
    margin=27*(b0-alimit*zhi)**4-4*C*C*ds*(1-zlo*zlo)**3
    assert margin>0
    lower=F('.020833') if o==20 else F('.015688')
    assert ds<lower<rigid<du
    assert beta>0 and co>0 and 1-(sh+du)*t/(4*D*ql**2)>0
    # A9 with an upper bound on d_inv and lower bound on Gamma
    gam=min(s1,4*D*(1-nu**2)*ql**2/t)-sh
    assert gam>du
    Kmin=1000/beta*(ds+ds*ds*(1-du/gam)/(du-ds))
    assert Kmin>(6035 if o==20 else 769)
    assert ds/du>(F(93,100) if o==20 else F(86,100))
    print(o,e,"row",ds,"ceiling",lower,du,"K floor",int(Kmin),
          "margin floor x 10^25",int(margin*10**25))
