"""F22, F23 and F24: positivity and exact joint opening screen (continuation of F19).
Inherits the A1 and F17 ceiling certificates;
does not solve the full contact branch.
"""
from mpmath import iv
from math import factorial
if not __debug__:
    raise RuntimeError("assertions required")
iv.dps=65
I=iv.mpf
b=I(150); L=I(1000); t=I(3)/2; nu=I(3)/10
D=I(200000)*t**3/(12*(1-nu**2)); q=2*iv.pi/L
sig=I(['1.493833022071262207528240241235','1.493833022071262207528240241236'])
eta=iv.sqrt(sig*t/(D*q*q)); r=q*iv.sqrt(1-eta); z=q*iv.sqrt(1+eta)
cosh=lambda x:(iv.exp(x)+iv.exp(-x))/2
sinh=lambda x:(iv.exp(x)-iv.exp(-x))/2
c=(eta+nu-1)*cosh(75*r)/((1+eta-nu)*cosh(75*z))
J=lambda k:sinh(75*k)/k
norm=iv.sqrt(t*q*q*(75+J(2*r)+2*c*(J(z+r)+J(z-r))+c*c*(75+J(2*z))))
phi=lambda x:(cosh(r*x)+c*cosh(z*x))/norm
der=lambda x:(r*sinh(r*x)+c*z*sinh(z*x))/norm

def transfer(A,v):
    assert all(sum(abs(A[i,j]).b for j in range(4))<=3 for i in range(4))
    assert abs(v).b<=1
    S=iv.eye(4); P=iv.eye(4)
    for n in range(1,39):
        P=(P*A)*v/n; S+=P
    rem=I(2)*3**39/factorial(39)
    for i in range(4):
        for j in range(4): S[i,j]+=I([-rem.b,rem.b])
    return S

def inv2(A):
    a,b,c,d=A[0,0],A[0,1],A[1,0],A[1,1]; den=a*d-b*c
    assert den>0 or den<0
    return iv.matrix([[d,-b],[-c,a]])/den

from fractions import Fraction as F

def add(a,b):
    return [(a[i] if i<len(a) else I(0))+(b[i] if i<len(b) else I(0)) for i in range(max(len(a),len(b)))]
def mul(a,b):
    c=[I(0)]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b): c[i+j]+=x*y
    return c
def scale(a,x): return [x*v for v in a]
def val(a,x):
    y=I(0)
    for c in reversed(a): y=y*x+c
    return y
def frac(x): return I(x.numerator)/x.denominator
def box(a,b): return I([frac(a).a,frac(b).b])
def linfty(A): return max(sum(abs(A[i,j]).b for j in range(A.cols)) for i in range(A.rows))

for ov,cl,du,dold,dnew in [(20,5,'0.021055','0.019720','0.019770'),(40,10,'0.016048','0.014020','0.014090'),(20,5,'0.021055','0.019770','0.019790'),(40,10,'0.016048','0.014090','0.014120'),
    (20,5,'0.021055','0.019790','0.019810'),(40,10,'0.016048','0.014120','0.014138')]:
    clipped=dnew in ('0.019810','0.014138')
    o,e,dU,dl,dh=I(ov),I(cl),I(du),I(dold),I(dnew); w=o-2*e; H=w/(2*b); x=b/2-o/2; tau=1-o/(2*b)
    xi=q*q*b*b; su=sig+dU
    A=iv.matrix([[0,1,0,0],[0,0,1,0],[0,0,0,1],[su*t*xi*b*b/D-xi*xi,0,2*xi,0]])
    U=iv.matrix([[1,0],[0,1],[nu*xi,0],[0,(2-nu)*xi]])
    B=iv.matrix([[-nu*xi,0,1,0],[0,-(2-nu)*xi,0,1]])
    assert linfty(A)<=3 and 0<r*b<z*b<3 and 0<c
    T=lambda v:transfer(A,I(v)); Z=U*inv2(B*T(1)*U)*B
    row=iv.matrix([[T(tau)[1,j] for j in range(4)]])
    right=iv.matrix([[T(1-tau)[j,2]] for j in range(4)])
    powers=[iv.eye(4)]
    for i in range(1,9): powers.append(powers[-1]*A*A*H*H/(2*i*(2*i-1)))
    ms=[(r*sinh(r*x)*(r*b*H)**(2*i)+c*z*sinh(z*x)*(z*b*H)**(2*i))/(norm*factorial(2*i)) for i in range(9)]
    moments=[[I((-1)**j)/(2*i+1) for j in range(2*i+1)] for i in range(9)]
    mpoly=[I(0)]; spoly=[I(0)]
    # Cancel the negative free pole at the coefficient level before interval evaluation.
    for i,P in enumerate(powers):
        mpoly=add(mpoly,scale(moments[i],ms[i]))
        for j,Q in enumerate(powers):
            s=b/D*(row*P*Z*Q*right)[0]+ms[i]*ms[j]/dU
            spoly=add(spoly,scale(mul(moments[i],moments[j]),s))
    rem=2*(3*H)**18/factorial(18)
    err=2*iv.exp(3*H)*rem*(b/D*linfty(row)*linfty(Z)*linfty(right)+ms[0]**2/dU)
    assert err< I('1e-12')
    beta=2*(phi(b/2)-phi(b/2-o))**2+(phi(b/2-e)-phi(b/2-o+e))**2
    co=1-nu**2/(1-su*t/(4*D*q*q)); Cf=iv.sqrt(beta*w**3/(3*D*co))
    s1=D*((1-nu**2)*q*q+2*(1-nu)*(iv.pi/b)**2)/t
    gam=min(s1.a,(4*D*(1-nu**2)*q*q/t).a)-sig
    # All load subintervals are covered, not just the terminal load.
    rb=iv.sqrt(beta/2)
    def seg(s,positive):
        causal=I(1)/3-s/6
        if positive: causal+=2*s**3/(3*(1+s)**2)
        b0=(w*val(mpoly,s)).a
        a0=(w*iv.sqrt((val(spoly,s)+err-b/D*H*causal).b)).b
        return b0,a0
    bf,af=seg(I(1),True)
    leaves=0; excluded=0; min_margin=None
    def verify(s0,s1,t0,t1,depth):
        global leaves,excluded,min_margin
        zz=box(s0,s1); vv=box(t0,t1); v0=vv.a; v1=vv.b
        ss=(1-v0**2).b; j=( (1-dlo/dU)/(1-dlo/gam) ).b
        f0=max(I(0),(bf-af*iv.sqrt(dhi)*v1).a)
        # Nonnegative gap: |first real cosine amplitude| <= rms gap.
        hmin=max((f0/rb).a,(f0**2/(rb**2*j)).a)
        if hmin>ss:
            leaves+=1;excluded+=1;return
        rmax=(rb*min(ss,iv.sqrt(j*ss).b)).b
        fac=I(1)
        if f0>0 and rmax>0:
            rad=max(I(0),(1-f0**2/(2*rmax**2)).b)
            fac=((1+iv.sqrt(rad))/2).b
        # Exact maximum in h, with h>=hmin. The three pieces join continuously.
        if j>=2*ss/3: hs=2*ss/3
        elif j<=ss/2: hs=ss/2
        elif j>ss/2 and j<2*ss/3: hs=j
        else: hs=None
        if hs is None:
            joint=min((2*ss*iv.sqrt(ss)/(3*iv.sqrt(3))).b,(ss*iv.sqrt(j)/2).b)
        else:
            hh=max(hmin,hs.a)
            # hs interval is enclosed, so account for rounding by bounding h from both sides.
            hhhi=max(hmin,hs.b)
            joint=(iv.sqrt(max(I(0),(ss-hh).b))*min(hhhi,iv.sqrt(j*hhhi).b)).b
        loss=(f0*f0/(2*rb**2)).a
        ha=(4*ss-iv.sqrt(4*ss**2-3*loss))/3
        hb=ss**2/(2*ss-loss/j)
        def cost(h,a):
            return (iv.sqrt(max(I(0),(ss-h).b))*(iv.sqrt(a)+iv.sqrt(max(I(0),(a-loss).b)))/2).b
        if not clipped:
            top=fac*joint
            if dnew in ('0.019790','0.014120'):
                top=min(top,cost(ha,ha**2),cost(hb,j*hb))
        # Full piecewise maximum, clipping each branch before evaluation.
        hl=I([min(j,ha.a),min(j,ha.b)])
        left=cost(hl,hl**2)
        right=I(0)
        if j<=ss:
            hr=I([max(j,hb.a),max(j,hb.b)])
            right=cost(hr,j*hr)
        if clipped:
            top=min(fac*joint,cost(ha,ha**2),cost(hb,j*hb),max(left,right))
        rhs=(Cf*iv.sqrt(dhi)*top).b
        b1,a1=seg(zz,True); b2,a2=seg(-zz,False)
        f1=b1-a1*iv.sqrt(dhi)*vv; f2=b2-a2*iv.sqrt(dhi)*vv
        if f1>0 and f2>0 and (f1*f2).a>rhs:
            margin=((f1*f2).a-rhs).a
            min_margin=margin if min_margin is None else min(min_margin,margin)
            leaves+=1;return
        assert depth<33,(ov,dlo,dhi,s0,s1,t0,t1,f1,f2,rhs)
        if (s1-s0)/40 > t1-t0:
            mid=(s0+s1)/2;verify(s0,mid,t0,t1,depth+1);verify(mid,s1,t0,t1,depth+1)
        else:
            mid=(t0+t1)/2;verify(s0,s1,t0,mid,depth+1);verify(s0,s1,mid,t1,depth+1)
    dlr=F(dold);dhr=F(dnew)
    pieces=16 if clipped else 8
    for kk in range(pieces):
        dlo=frac(dlr+(dhr-dlr)*F(kk,pieces));dhi=frac(dlr+(dhr-dlr)*F(kk+1,pieces))
        verify(F(0),F(1),F(0),F(1),0)
    print(ov,cl,'strict endpoint MPa',dnew,'accepted boxes',leaves,'infeasible energy boxes',excluded,'positive margin floor x10^14',int((min_margin*10**14).a),flush=True)
    Kmin=2*L/beta*(dh+dh*dh*(1-dU/gam)/(dU-dh))
    print('Necessary budget floor N/mm',int(Kmin.a),flush=True)
