"""Algebraic enclosures for the two F13 certificates. Run with assertions."""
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
def certificate(o,e,d,du):
    assert (o,e) in ((20,5),(40,10))
    w=o-2*e
    d0=phi(75,True)-phi(75-o,False)
    de=phi(75-e,True)-phi(75-o+e,False)
    beta=2*d0**2+de**2
    b0=w*deriv(75-o//2)
    alpha=1-(sh+d)/s1
    c=2*(1-nu)
    assert alpha>0 and 1-nu-(sh+d)*t/(4*D*ql**2)>0
    a=1-nu**2
    kl=root(c*ql**2/a)
    kh=root(c*qh**2/a,True)
    # Neumann kernel of the derivative evaluation metric
    def K(x,y):
        return out(hyp(kh*x,0,True)*hyp(kh*(b-y),0,True)/
                   (alpha*D*a*kl*hyp(kl*b,1)),True)
    Bsq=max(K(b-o//2,b-o//2),
            (K(b-o+e,b-o+e)+2*K(b-o+e,b-e)+K(b-e,b-e))/4)
    a2=w*w*Bsq
    gamma=D*(1-nu**2)*4*ql**2/t-sh
    assert d<du<gamma and 2*du<gamma and s1>gamma+sh
    # 1/(1+d*(1-du/gamma)/(du-d)) <= 1-(1-du/gamma)*d/du
    tau=(1-du/gamma)/du
    co=1-nu**2/(1-(sh+d)*t/(4*D*ql**2))
    C=root(beta*w**3/(3*D*co),True)
    peak=min(d,1/(2*tau))
    margin=b0*b0-a2*d-C*root(peak*(1-tau*peak),True)/2
    print(o,e,"d",d,"b",int(b0*10**6),"a2",int(a2*10**6)+1,"C",int(C*10**6)+1,
          "margin floor (1e-9)",int(margin*10**9))
    assert margin>0
    return margin

if __name__=="__main__":
    assert certificate(20,5,F(".01635"),F(".03565"))>F(1,10**6)
    assert certificate(40,10,F(".01065"),F(".04433"))>F(1,10**6)
