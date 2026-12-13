"""Two-harmonic rigid upper trial F42. Run with Python 3 and assertions enabled."""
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
def trial(o,e,du,coef):
    from math import comb
    l=b-o
    s=o//2
    h=s-e
    A,B,C,E,J,K,R,S=coef[:8]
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

    # Constant coefficient plus second harmonic
    beta=F(1,4)
    alpha=beta+1/(8*beta)
    sumq=mass=0
    for n in (1,2):
        k=n*qh
        def part(i,j):
            if n==1: return term(i,j)
            outer=[C*e*e,2*C*e]+list(coef[8:])
            return beta**2*(2*integrate([0,0,C],[0,0,C],e,i,j)+integrate(outer,outer,l,i,j))
        m=part(0,0)
        a=2*((1-nu)*part(1,1)-nu*part(0,2))
        sumq+=part(2,2)+max((n*ql)**2*a,k*k*a)+k**4*m
        mass+=t*(n*ql)**2*m
    assert C>0 and mass>0
    return D*(sumq+16*C*C*e*alpha**2)-(sl+du)*mass

cases=[
 (20,5,F(".021014"),F(".020055"),[47872319832461899876,271325345253340,
 5116923172836551554,-11210377579100207404,-561910445054782,-71272650048960,
 11696416620,639561145,-506230665380631346,3190573050018678,-10456130095869,17908519442]),
 (40,10,F(".015981"),F(".014470"),[48566521684954385833,274024196550855,
 4605547230028484719,-10110486997616853899,-914431374704981,-61847634164565,
 58277835848,673690338,-844543714740365901,5618614199167204,-18688389893807,36399087882])]
for o,e,du,ds,coef in cases:
    assert trial(o,e,du,[F(x,10**25) for x in coef])<0
    d0=phi(75,True)-phi(75-o,False)
    de=phi(75-e,True)-phi(75-o+e,False)
    beta=2*d0**2+de**2
    gam=min(s1,4*D*(1-nu**2)*ql**2/t)-sh
    assert gam>du>ds
    Kmin=2000/beta*(ds+ds*ds*(1-du/gam)/(du-ds))
    assert int(Kmin)>=(18163 if o==20 else 2256)
    assert int(10000*ds/du)>=(9543 if o==20 else 9054)
    print(o, "K >",int(Kmin),"coverage floor in basis points",int(10000*ds/du))
