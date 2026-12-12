"""Directed enclosure of the fully compatible buckling root and a strict
zero-clearance row-invisible counterexample. Does not solve d_c or area budget.
"""
from fractions import Fraction as F
from math import factorial
from mpmath import iv
from finite_load_bounds import rat, dec, D, t, nu, b, L, q, sigma, phi

if not __debug__:
    raise RuntimeError('Run with assertions enabled')
I=iv.mpf
k=q*b

def mat(rows):return iv.matrix(rows)
def eye(n):return iv.eye(n)
def norm_inf(M):return max(sum(abs(M[i,j]) for j in range(M.cols)).b for i in range(M.rows))

def transfer(A, x, n=96):
    Z=A*x; R=norm_inf(Z); P=eye(A.rows); S=P.copy()
    for j in range(1,n+1):
        P=P*Z/j; S=S+P
    e=(iv.exp(R)*R**(n+1)/factorial(n+1)).b
    for i in range(S.rows):
        for j in range(S.cols):S[i,j]+=I([-e,e])
    return S

def generator(s):
    return mat([[0,1,0,0],[0,0,1,0],[0,0,0,1],[(s*t/(D*q*q)-1)*k**4,0,2*k*k,0]])
J=mat([[1,0,0,0],[0,1,0,0],[-nu*k*k,0,2,0],[0,-(2-nu)*k*k,0,2]])
U=mat([[1,0],[0,0],[0,1],[0,0]])
BC=mat([[-nu*k*k,0,1,0],[0,-(2-nu)*k*k,0,1]])

def char(s,o):
    A=generator(s)
    M=BC*transfer(A,(b-o)/b)*J*transfer(A,o/(2*b))*U
    return M, M[0,0]*M[1,1]-M[0,1]*M[1,0]

def root(o):
    lo=F('1.49');hi=F('1.60');_,v=char(rat(lo),o);_,w=char(rat(hi),o)
    assert v*w<0
    # weighted mean-zero Poincare + high longitudinal harmonic exclusion.
    g1=D/t*((1-nu**2)*q*q+(1-nu)*(iv.pi/(2*b-o))**2)
    g2=D/t*(1-nu**2)*(2*q)**2
    assert rat(hi)<min(g1.a,g2.a) and rat(hi)<D*q*q/t
    for _ in range(60):
        mid=(lo+hi)/2;_,z=char(rat(mid),o);assert z>0 or z<0
        if z*v>0:lo=mid
        else:hi=mid
    s=I([rat(lo).a,rat(hi).b]); M,_=char(s,o)
    assert abs(M[0,1])>0
    v=U*mat([[1],[-M[0,0]/M[0,1]]]); A=generator(s); ve=transfer(A,o/(2*b))*v
    mom=D/b**2*(ve[2]-nu*k*k*ve[0])
    return s,A,v,ve,mom

def sup_displacement(A,v,length,n=96):
    # For x in [0,length], use the absolute coefficient sum of Taylor series
    # in x/length plus a matrix exponential norm remainder.
    Z=A*length; R=norm_inf(Z); w=v.copy(); S=abs(w[0])
    for j in range(1,n+1):
        w=Z*w/j; S+=abs(w[0])
    e=iv.exp(R)*R**(n+1)/factorial(n+1)*max(abs(v[i]).b for i in range(4))
    return (S+e).b

def area_upper(overlap, sig_lower, sig_plus):
    """Explicit sufficient full-area bilateral density via H² trace lift.
    The compatible stress lower bound is sig_lower > sig_plus.
    """
    ell=b-overlap; delta=iv.sqrt(sig_lower)-iv.sqrt(sig_plus)
    assert delta>0
    B0=iv.sqrt(D*((1+nu)*(12/ell**3+q**4*13*ell/35)+2*(1-nu)*q*q*6/(5*ell)))
    B1=iv.sqrt(D*((1+nu)*(4/ell+q**4*ell**3/105)+2*(1-nu)*q*q*2*ell/15))
    G0=iv.sqrt(t*q*q*13*ell/35); G1=iv.sqrt(t*q*q*ell**3/105)
    C0=B0+iv.sqrt(sig_lower)*G0; C1=B1+iv.sqrt(sig_lower)*G1
    Z=iv.sqrt(2*sig_plus/(D*(1-nu)))
    h=min((overlap/2).a,((iv.sqrt(3)*delta/(8*Z*C0))**rat(F(2,3))).a,((delta/(8*Z*C1))**2).a)
    rr=min((delta/(4*(2*C0/iv.sqrt(h)+iv.sqrt(12)*C1/h**rat(F(3,2))))).a,iv.sqrt(delta/(2*t*q*q*iv.sqrt(sig_lower))).a)
    kap=(sig_plus/rr**2).b
    # Check the actual chosen values, including any rounding at endpoints.
    R=iv.sqrt(sig_plus/kap)
    a=2*R/iv.sqrt(h)+h**rat(F(3,2))*Z/iv.sqrt(3)
    slope=iv.sqrt(12)*R/h**rat(F(3,2))+iv.sqrt(h)*Z
    assert t*q*q*R**2/2<1
    assert C0*a+C1*slope+iv.sqrt(sig_lower)*t*q*q*R**2/2<delta
    return kap

if __name__=='__main__':
    for ov,st in [('20','1.514995'),('40',None)]:
        o=rat(ov);s,A,v,ve,mom=root(o)
        print('overlap',ov,'sigma_C',dec(s,18),'edge moment',dec(mom,16))
        assert mom<0 and s>sigma
        h=o/2
        # f(y)=y(1-y/h)^2, exact integrals f², f'², f''², f''f.
        F0=h**3/105;F1=2*h/15;F2=4/h;Fc=-F1
        Qv=L*(D*F2+(D*(F2-2*nu*q*q*Fc+2*(1-nu)*q*q*F1+q**4*F0)-s*t*q*q*F0)/2)
        cross=L*mom/2
        assert Qv>0 and cross<0
        # Rational step; any positive step with 2s*cross+s²Qv<0 is sufficient.
        step=rat('0.000001')
        E=2*step*cross+step**2*Qv
        assert E<0
        sup=max(sup_displacement(A,v,h/b),sup_displacement(A,J*ve,(b-o)/b))
        Gup=(t*q*q*L*b*(sup+step*h)**2).b
        # Q_C(u_T)<0 certifies sigma_T<sigma_C without evaluating G exactly.
        delta_lower=(-E.b/Gup).a
        print('Q_C trial',dec(E,18),'G trial upper',dec(Gup,16))
        print('sigma_C-sigma_trial lower',dec(delta_lower,18))
        # For the first geometry certify an explicit target below sigma_C and
        # above the trial, giving row budget >= const/eps² at small eps.
        if st is not None:
            target=rat(st);assert sigma<target and target<s
            Qup=(E+(s-target)*Gup).b;assert Qup<0
            coeff=(-4*Qup/(3*step**2)).a
            print('target',st,'trial Q_target upper',dec(Qup,18))
            print('row budget lower coefficient (K_R >= coeff/eps²)',dec(coeff,8))
            sig_low=rat('1.514999285718673950'); sig_plus=rat('1.514997')
            assert sig_low<s and sig_plus<sig_low
            kap=area_upper(o,sig_low,sig_plus)
            theta=(sig_plus-target)/(2*sig_plus); margin=(sig_plus-target)/2
            CB=4*b/((1-nu)*D*q*q); CG=8/(b*t*q*q)
            ec=min((o/4).a,(theta/(2*kap*CB)).a,(margin/(2*kap*CG)).a,iv.sqrt(coeff/(2*kap*L*o)).a)
            # Use a readable, strictly smaller positive decimal clearance.
            eps0=rat('1e-67')
            assert eps0<ec
            assert kap*eps0*CB<theta and kap*eps0*CG<margin
            assert coeff/eps0**2>kap*L*o
            D0=phi(b/2)-phi(b/2-o); S0=phi(b/2)+phi(b/2-o)
            Smin=2*phi((b-o)/2)
            assert S0/2>D0 and Smin**2>3*D0**2
            s1=D/t*((1-nu**2)*q*q+2*(1-nu)*(iv.pi/b)**2)
            dU=s-sigma; A1=b/((1-s/s1)*D*2*(1-nu)*q*q)
            odd=Smin**2-3*D0**2-4*dU*A1
            assert odd>0
            print('uniform area density sufficient upper choice',iv.nstr(kap,12))
            print('clearance sufficient threshold',iv.nstr(ec,12),'mm')
            print('explicit all epsilon in (0,1e-67] strict placement loss; odd screen',dec(odd,12))
