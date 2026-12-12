"""F18: directed evaluation of the improved F15 segment comparison.
Inherits the F16 convexity and trial ceiling certificates from F14-F17;
this standalone check evaluates only the new margin and budget floors.
"""
from mpmath import iv
from math import factorial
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

for ov,cl,du,ds in [(20,5,'0.021055','0.019662'),(40,10,'0.016048','0.013938')]:
    o,e,dU,d=I(ov),I(cl),I(du),I(ds); w=o-2*e; H=w/(2*b); x=b/2-o/2; tau=1-o/(2*b)
    xi=q*q*b*b; su=sig+dU
    A=iv.matrix([[0,1,0,0],[0,0,1,0],[0,0,0,1],[su*t*xi*b*b/D-xi*xi,0,2*xi,0]])
    U=iv.matrix([[1,0],[0,1],[nu*xi,0],[0,(2-nu)*xi]])
    B=iv.matrix([[-nu*xi,0,1,0],[0,-(2-nu)*xi,0,1]])
    T=lambda v:transfer(A,I(v)); Z=U*inv2(B*T(1)*U)*B
    row=iv.matrix([[T(tau)[1,j] for j in range(4)]])
    right=iv.matrix([[T(1-tau)[j,2]] for j in range(4)])
    def P(v):
        C=(T(v)+T(-v))/2
        m=(der(x-b*v)+der(x+b*v))/2
        return b/D*((row*C*Z*C*right)[0]-T(2*v)[1,2]/4)+m*m/dU
    p0,pe=P(I(0)),P(H)
    assert pe<p0
    # Jensen variance improvement: dimensionless segment parameter s.
    cc=2*(1-nu)*xi+xi*xi
    gain=b*H/(8*D*(2+cc*H))
    # These are positive weighted endpoint upper bounds, not a subtraction of independent endpoint errors.
    a2=w*w*max(((p0+pe)/2).b,((2-iv.sqrt(2))*p0+(iv.sqrt(2)-1)*pe-gain).b)
    m2=(r**3*sinh(r*x)+c*z**3*sinh(z*x))*b*b/norm
    B0=w*(der(x)+m2*H*H/8)
    beta=2*(phi(b/2)-phi(b/2-o))**2+(phi(b/2-e)-phi(b/2-o+e))**2
    co=1-nu**2/(1-su*t/(4*D*q*q)); Cf2=beta*w**3/(3*D*co)
    ar=iv.sqrt(a2*d); assert ar<B0
    k=ar/B0; zz=4*k/(3+iv.sqrt(9-8*k*k))
    margin=27*(B0-ar*zz)**4-4*Cf2*d*(1-zz*zz)**3
    assert margin>0
    s1=D*((1-nu**2)*q*q+2*(1-nu)*(iv.pi/b)**2)/t
    gam=min(s1.a,(4*D*(1-nu**2)*q*q/t).a)-sig
    Kmin=2*L/beta*(d+d*d*(1-dU/gam)/(dU-d))
    assert Kmin>(6100 if ov==20 else 780)
    # Print conservative decimals as integer floors, not rounded-to-nearest.
    print(ov,cl,'new strict row endpoint MPa',ds,'margin floor x10^25',int((margin.a*10**25).a),'K floor N/mm',int(Kmin.a))
