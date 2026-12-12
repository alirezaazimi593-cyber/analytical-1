"""Exact bilateral prescribed-row/grid Schur checks; shared interval Green only."""
from certified_contact import *

def row_bilateral(d):
    den=De**2-d.d*d.cc[0];assert den>0
    lam=d.d/den;assert lam*Se**2/(1+lam*d.co[0])>d.d
    return lam

def grid_bilateral(d,n,offset_in_pitches=0):
    assert n>=4 and offset_in_pitches==F(n%2,2)
    z=I(0);zo=I(0)
    for m in range(-d.M,d.M+1):
        if m and m%n==1:
            z+=d.cc[abs(m)-1];zo+=d.co[abs(m)-1]
    a=d.M+1;w=d.Cc*(tail3(a+(1-a)%n,n)+tail3(a+(-1-a)%n,n))
    z+=hull(d.minus*w,d.plus*w);zo+=d.plus*w
    den=De**2-d.d*z;assert den>0
    lam=d.d/den;assert lam*Se**2/(1+lam*zo)>d.d
    return lam

def exposed(d,lam):
    # Uniform over 0<d'<=d, from the exact continuous Schur root and
    # monotonicity of stable compliance. No contact pressure and only m=+-1.
    Lmax=lam.b;assert Se**2>De**2*(1+Lmax*d.co[0])
    TV=iv.sqrt(2*Lmax*d.d);ell=mn([I(1),q*b]);aa=1-d.sig/GAP
    c0=aa*(1-nu**2);c1=aa*2*(1-nu)
    A=iv.sqrt(2/ell/c0+2*ell/c1);B=iv.sqrt(2/ell/c1+4*ell/aa+4*ell*nu**2/c0)
    e=2*TV*A*A/Q;ep=2*TV*A*B*q/Q
    err=4*(De/2*ep+(phi(60,1)+phi(70,1))/2*e+e*ep)
    margin=De*phi(65,1)-err;assert margin>0
    return margin

if __name__=='__main__':
    d=Data(M=2000);lam=row_bilateral(d);Kb=2*L*lam
    zeta=sum(rat(F(1,m**3)) for m in range(1,1001))+tail3(1001);H=zeta/(16*iv.pi**3)
    Ab=4*L**2*H*Kb**2/(D/2)
    print('bilateral Kinf',dec(Kb,25),'A',dec(Ab,22),'exposure margin',dec(exposed(d,lam),15),flush=True)
    for N in (8,16,32,64,128,256,512,1024):
        Kg=2*L*grid_bilateral(d,N//2)
        print('N',N,'bilateral Kgrid',dec(Kg,25),'Rbil',dec(N**3*(Kg-Kb)/Ab,9),flush=True)
    # Compare only AFTER both solves. The input enclosure is the executed
    # certified_contact_results_high.txt, not a target for the bilateral solve.
    Kc=hull(rat('0.0415815093539472460031587'),rat('0.0415815093539472640377098'))
    print('contact/bilateral budgets at fixed d',dec(Kc/Kb,15),'coefficient ratio',dec((Kc/Kb)**2,15))
    print('onset budget ratio',dec(De**2/Bfr,15),'coefficient ratio',dec((De**2/Bfr)**2,15))
    # J enclosure independently obtained from the smallest-d run, not fitted.
    J=hull(rat('3.425935044965975'),rat('3.425935065170714'))
    print('analytic second-order coefficient J/bfrak^3',dec(J/Bfr**3,9))
