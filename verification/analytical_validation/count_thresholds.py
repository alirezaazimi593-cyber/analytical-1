"""Rational scalar checks for Appendices H-K and P. Python 3, no external packages.
The spectrum bracket is the input from article_bounds.py. The first routines
replicate free_sites_certificate.py to keep this check independently runnable.
This does not check the functional-analytic arguments.
"""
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

def uniform():
    pi=F(22,7)
    z2=2*pi**2*F('.042')**2
    assert z2<F('.19')**2 and hyp(F('.19'),0,True)*F('.98')<1
    assert hyp(F('.72'),0,True)<2 and 2*pi**2*F('.16')**2<F('.72')**2
    assert 3*F(1,4)*F(7,3)/2>F('.82')
    upper=F(1,2)*4*pi**2*F('.16')**2/8
    assert upper<F('.064') and upper/(2-upper)<F('.034')
    d=z2/6
    assert d<F('.01') and d<F(1,22)
    a=F('.82')
    assert (1-a*a)/(2*(root(1+a*a,True)+a))>F('.07')>(1+a)*z2/2
    assert 10/root(1+100*F('.04')**2,True)>1+F(16,3)
    r=F('.8')
    assert r/F('.98')<a and r/F('.98')/F('.99')<F('.83')
    assert (1/F('.99')-1)/root(1-F('.83')**2)<F('.019')
    T=F('.01021')*r
    assert F('.01')/F('.98')<F('.01021')
    assert (F('.019')*T)**2+F('.999')**2<1
    assert T<F('.0082') and F('2.62')*F('.0082')<F('.022')
    assert F('.98')*F('.999')*F('.52')-F('.48')>F('.022')
    assert F('.98')*F('.52')-F('.48')>F('.022')
    assert F('.98')*F('.999')*F('.48')-F('.75')*F('.52')>F('.022')
    assert 3*(F('1.5')-F('.75')**2*T)>2+r
    assert T*(T+7*r)<F('.046')
    assert F('.98')-F(7,3)*F('.01021')/F('.99')>F('.95')
    assert F('.95')**2*F('.48')>F('2.62')**2*F('.046')
    assert r*r/F('.98')<a*a
    assert 1+(1+z2/2+r*z2)/2<F('1.53')
    for N,lo in ((11,F('.04')),(7,F('.5'))):
        NE=N*(lo**2+F('.98')**2/2-F('.04')**2*(1+r*r/2))
        assert NE>2*F('1.53')**2/F('.99')**2
        assert F('1.5')*r/NE<F('.26') and F('1.5')/NE<F('.99')
    print("uniform H and K inequalities passed")

def reference():
    alpha=1-(sh+F('.022'))/s1
    c0=1-nu-(sh+F('.022'))*t/(4*D*ql**2)
    c1=2*(1-nu)
    assert min(alpha,c0)>0 and 2*ql*b>1
    C2=2*(b**3/(3*D)+2*b/(alpha*D*c1*ql**2)+(1/c0+1/(3*c1))/(2*D*ql**3))
    assert 4*C2<1512
    print('F26 denominator correction per MPa below',float(4*C2))
    r=F(1,2)
    for o,d4,d6,R5hi in [(20,'5.8e-7','8e-7','1.06729'),(40,'1.6e-6','2.2e-6','1.06700')]:
        e=o//4
        dl=phi(75,False)-phi(75-o,True)
        dh=phi(75,True)-phi(75-o,False)
        tl=phi(75,False)+phi(75-o,False)
        th=phi(75,True)+phi(75-o,True)
        pl=(phi(75-e,False)-phi(75-o+e,True))/dh
        ph=(phi(75-e,True)-phi(75-o+e,False))/dl
        sloc=(phi(75-e,False)+phi(75-o+e,False))/th
        shoc=(phi(75-e,True)+phi(75-o+e,True))/tl
        Al,Ah=1+pl**2/2,1+ph**2/2
        xl,xh=(dl/th)**2,(dh/tl)**2
        Bl,Bh=r*r+sloc**2/2,r*r+shoc**2/2
        El,Eh=Bl-xh*Ah,Bh-xl*Al
        Cl,Ch=r+pl*sloc/2,r+ph*shoc/2
        assert 0<pl<ph and 0<sloc<shoc and El>0
        R4lo=F('1.04145')
        assert Al>R4lo and (Al-R4lo)*(Bl-xh*R4lo)>(ph*shoc)**2/4
        # Appendix P.  The smaller root is below Ah.
        low=pl*sloc/(2*Bh)
        high=ph*shoc/(2*El)
        assert F('.4983')<pl<ph<F('.4996')
        assert F('.9983')<sloc<shoc<F('.9996')
        assert F('.332')<low<high<F('.335') and xh<F('.00014')
        umin,umax=pl-high*shoc,ph-low*sloc
        vmin,vmax=pl+low*sloc,ph+high*shoc
        assert umin>0 and vmin>umax and (vmax**2-umin**2)/2<F('.36')
        assert (1-r*low)*umax<F('.15')
        assert r*umin+sloc*(1-r*high)>F('.8') and (1+r*low)*vmin>F('.95')
        assert (1-r*low)**2+umax**2<(1+r*low)**2
        assert Bh<F('.76') and F('.36')/2<(F('.8')*F('.95')/F('.15'))**2/(8*F('.76'))
        print(o,"P4 signs and free tilt enclosure passed")
        assert 1512*F(d4)<dl*dl*(R4lo-1)
        # F34 and the five-site certificate supply the R5 upper inputs.
        assert 1512*F(d6)<dl*dl*(Al-F(R5hi))
        lo,hi=Cl**2/(Ah*Eh),Ch**2/(Al*El)
        m=10**8
        print(o, 'odd coefficient x 10^8 in', (int(m*lo),int(m*hi)+1))
        for N in (7,9,11,13,21,101):
            # Stable expression for A-R from (K2).
            left=2*Cl**2/N**2/(Eh+root(Eh**2+4*xh*Ch**2/N**2,True))
            right=2*Ch**2/N**2/(El+root(El**2+4*xl*Cl**2/N**2))
            assert 0<left<right<Al-1
            if N==7:
                assert dl**2*left>1512*F('2.1e-7' if o==20 else '6e-7')
                assert F('.0135')<left/Ah<right/Al<F('.0137')
            print(N,'R x 10^8 in',(int(m*(Al-right)),int(m*(Ah-left))+1))

if __name__=='__main__':
    uniform()
    reference()
