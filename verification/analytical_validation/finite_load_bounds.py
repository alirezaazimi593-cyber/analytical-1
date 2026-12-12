"""Uniform finite-load sufficient bounds; not a solver for the first transition.
Prior certified J upper endpoints from the repository are inputs, rounded up.
All other numerical quantities are evaluated with outward intervals.
"""
from fractions import Fraction as F
from mpmath import iv

if not __debug__:
    raise RuntimeError('Run with assertions enabled')
iv.dps = 65
I = iv.mpf

def rat(x):
    x = F(x)
    return I(x.numerator)/x.denominator

def lower(x):
    return x.a

def upper(x):
    return x.b

def dec(x, places=16):
    def frac(v):
        s,m,e,_ = v
        return F((-1 if s else 1)*m)*F(2)**e
    a,b = map(frac,x._mpi_)
    p = 10**places
    def fmt(n):
        sign = '-' if n < 0 else ''
        n = abs(n)
        return f'{sign}{n//p}.{n%p:0{places}d}'
    return '['+fmt((a*p).__floor__())+', '+fmt((b*p).__ceil__())+']'

def cosh(x): return (iv.exp(x)+iv.exp(-x))/2

def sinh(x): return (iv.exp(x)-iv.exp(-x))/2

E,t,nu,b,L = map(rat,['200000','1.5','.3','150','1000'])
D = E*t**3/(12*(1-nu**2)); q = 2*iv.pi/L
s1 = (D*(1-nu**2)*q*q+2*D*(1-nu)*(iv.pi/b)**2)/t
s2 = D*(1-nu**2)*(2*q)**2/t

def mode():
    def rates(eta):
        r=q*iv.sqrt(1-eta); s=q*iv.sqrt(1+eta)
        A=(eta+nu-1)*cosh(r*b/2)/((1+eta-nu)*cosh(s*b/2))
        return r,s,A
    def shear(eta):
        r,s,A=rates(eta)
        return r*(r*r-(2-nu)*q*q)*sinh(r*b/2)+A*s*(s*s-(2-nu)*q*q)*sinh(s*b/2)
    lo,hi=F(95,100),F(999,1000); f=shear(rat(lo))
    assert f*shear(rat(hi))<0
    for _ in range(160):
        m=(lo+hi)/2; z=shear(rat(m)); assert z>0 or z<0
        if f*z>0: lo=m
        else: hi=m
    eta=I([rat(lo).a,rat(hi).b]); sig=D*q*q*eta**2/t
    assert sig<D*q*q/t and s1>D*q*q/t and s2>D*q*q/t
    r,s,A=rates(eta); a=b/2
    integ=lambda k:sinh(k*a)/k
    norm=iv.sqrt(t*q*q*(a+integ(2*r)+2*A*(integ(r+s)+integ(s-r))+A*A*(a+integ(2*s))))
    def phi(y,j=0):
        f=sinh if j%2 else cosh
        return (r**j*f(r*y)+A*s**j*f(s*y))/norm
    return sig,phi

sigma,phi=mode()

def bounds(d,overlap,clearance,Jupper,M=64):
    """Evaluate at the upper stress increment d; all sufficient margins are
    uniform for 0<d'<=d. No search over a contact set or connector positions.
    """
    d,o,e,J=map(rat,[d,overlap,clearance,Jupper]); w=o-2*e; a=b/2
    assert d>0 and e>0 and w>0 and o<b and 2*q*b>1 and M>=2
    D0=phi(a)-phi(a-o); De=phi(a-e)-phi(a-o+e)
    Se=phi(a-e)+phi(a-o+e); Bfr=2*D0**2+De**2
    assert (1-2*e/o)*(phi(a)+phi(a-o))>D0 and Se**2>Bfr
    sig=sigma+d; gap=min(s1.a,s2.a)-sigma
    assert d<gap
    Jd=J/(1-d/gap)
    den=Bfr**2-d*Jd
    assert den>0
    Lam=d*Bfr/den; X=Lam*iv.sqrt(Jd)
    al=1-sig/s1; c1=2*(1-nu)
    assert al>0
    A1sq=b/(al*D*c1*q*q)
    odd=Se**2-Bfr-4*d*A1sq
    assert odd>0
    B1=iv.sqrt(1/(b*al*D*c1*q*q)+b/(3*al*D*(1-nu)))
    C0=iv.sqrt(o/(2*D))
    def ab(m):
        k=m*q; c0=1-nu-sig*t/(D*k*k)
        assert c0>0
        A=iv.sqrt((1/c0+1/(3*c1))/(D*k**3))
        B=iv.sqrt((1/c1+1/(3*(1-nu)))/(D*k))
        return A,B
    A2,B2=ab(2); Fmin=2*phi((b-o)/2,1); Fmax=phi(a-e,1)+phi(a-o+e,1)
    Clinear=iv.sqrt(2*Bfr*C0**2+((2*De+Fmax*w)*B1)**2)
    Cquad=max((2*o*C0**2).b,(2*w*B1**2).b,(4*A2*B2).b)
    exposure=De*Fmin/2-Clinear*X-Cquad*X**2
    H=I(0)
    for m in range(2,M+1):
        A,B=ab(m)
        # Odd harmonic gap is a difference of two reflected sheet values.
        gr=min((2*A).b,(w*B).b) if m%2 else (2*A).b
        ge=min((2*A).b,(o*B).b) if m%2 else (2*A).b
        H+=(gr+ge)**2
    # all omitted harmonics: (gr+ge)^2 <= 16 A_m^2
    c0=1-nu-sig*t/(D*(2*q)**2)
    H+=16*(1/c0+1/(3*c1))/(D*q**3)/(2*M*M)
    phase=De-w*B1*X
    rowgap=D0-De-iv.sqrt((e*C0)**2+(2*e*B1)**2+H)*X
    return dict(Lambda_upper_formula=Lam, X_upper_formula=X,
                odd_margin=odd, exposure_margin=exposure,
                fundamental_sign_margin=phase, row_gap_margin=rowgap)

def ceiling_trial(overlap):
    """Minimum Rayleigh quotient in a two-parameter compatible subspace.
    Constant on overlap, quadratic on each wing; NOT the full ceiling.
    """
    ell=b-rat(overlap)
    m00,m01,m11=b,ell/3,ell/5
    p01=-2*nu*q*q/ell
    p11=4/ell**3+(8*(1-nu)-4*nu)*q*q/(3*ell)
    det=m00*m11-m01*m01; S=m00*p11-2*m01*p01
    assert det>0 and S>0
    shift=-2*p01*p01/(S+iv.sqrt(S*S+4*det*p01*p01))
    stress=D*(q**4+shift)/(t*q*q)
    assert stress<D*q*q/t and stress>sigma
    return stress,stress-sigma

if __name__=='__main__':
    print('sigma0',dec(sigma,30),'gap lower inputs',dec(s1),dec(s2))
    cases=[('20','5','3.426','0.00027',False),
           ('20','5','3.426','0.000085',True),
           ('40','10','9.707','0.00054',False),
           ('40','10','9.707','0.00024',True)]
    for o,e,J,d,need_row in cases:
        out=bounds(d,o,e,J)
        print('o eps Jupper d',o,e,J,d)
        for k,v in out.items(): print(k,dec(v))
        assert out['exposure_margin']>0
        if need_row:
            assert out['fundamental_sign_margin']>0 and out['row_gap_margin']>0
        print('CERTIFIED', 'placement and contact-free rows' if need_row else 'placement only')
    for o in ['20','40']:
        s,d=ceiling_trial(o)
        print('compatible trial o',o,'stress',dec(s),'increment',dec(d))
