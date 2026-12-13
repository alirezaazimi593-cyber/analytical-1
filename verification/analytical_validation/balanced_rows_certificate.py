"""F32-F35. Interval contraction and support bounds, inherited F24 bracket."""


from mpmath import iv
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


import sympy as sp
from mpmath import mp
mp.dps=65
W,C,X,Y,T,R,P,S,G=sp.symbols('W C X Y T R P S G')
H=sp.Rational(1,2)
B=H**2-G*R
A=B+S**2*C
E=B+S**2*(1-C)
system=[A*X-H*(2*W-1)-P*S*C,
        E*Y+H*(2*W-1)+P*S*(2*W-1-C),
        T*H*X-(1-T)*(H+P*S)*Y,
        T*(P-S*X)**2-(1-T)*(P+S*Y)**2,
        1+C*P**2-A*X**2-R,
        1+(1-C)*P**2-E*Y**2-R]
def enclose(eq,variables,seed,data):
    args=list(variables)+[P,S,G]
    fun=sp.lambdify(args,eq,'math')
    jac=sp.lambdify(args,sp.Matrix(eq).jacobian(variables).tolist(),'math')
    mid=[mp.mpf(v.mid) for v in data]
    root=mp.findroot(lambda *u:fun(*u,*mid),tuple(mp.mpf(i) for i in seed))
    m=list(root)
    pre=mp.matrix(jac(*m,*mid))**-1
    # The rounded numbers define the fixed map. All verification uses intervals.
    center=iv.matrix([I(str(i)) for i in m])
    pre=iv.matrix([[I(str(pre[i,j])) for j in range(len(m))] for i in range(len(m))])
    rad=I('1e-18')
    box=[v+I([-1,1])*rad for v in center]
    residual=pre*iv.matrix(fun(*center,*data))
    err=iv.eye(len(m))-pre*iv.matrix(jac(*box,*data))
    for i in range(len(m)):
        assert abs(residual[i])+rad*sum(abs(err[i,j]) for j in range(len(m)))<rad
    return box

for o in (20,40):
    a=b/2
    delta=phi(a)-phi(a-o)
    total=phi(a)+phi(a-o)
    shape=lambda v:phi(a-o/2+o*v/2)
    shapeP=lambda v:(shape(v)-shape(-v))/delta
    shapeS=lambda v:(shape(v)+shape(-v))/total
    h=I('.5')
    p,s,g=shapeP(h),shapeS(h),(delta/total)**2
    assert I('.49')<p<h and I('.99')<s<1 and 0<g<I('.001')
    # P' is smallest at zero. S' and S'' are largest at h.
    u=a-o/2
    deriv=lambda l:(r*sinh(r*l)+c*z*sinh(z*l))/norm
    second=lambda l:(r*r*cosh(r*l)+c*z*z*cosh(z*l))/norm
    assert (o*z/2)**2*h<I('.02')
    assert o*deriv(u)/delta>I('.98')
    assert o*(deriv(u+o/4)-deriv(u-o/4))/(2*total)<I('.01')
    assert (o/2)**2*(second(u+o/4)+second(u-o/4))/total<I('.01')
    assert I('.5')*(I('0.98')-I('.01'))**2>I('.02')
    x4,r4=enclose([system[i].subs({W:H,C:H}) for i in (0,4)],
                  [X,R],['.33','1.04'],[p,s,g])
    w,k,x,y,l,r5=enclose(system,[W,C,X,Y,T,R],
                        ['.42','.31','.13','.33','.84','1.067'],[p,s,g])
    assert 0<k<w<1 and 0<x<1 and 0<y<1 and 0<l<1 and 0<x4<1
    assert I('1.04')<r4<r5 and r5<I('1.07')
    # F46: strict separation from the median-box certificates.
    limit5=I('1.06727' if o==20 else '1.06698')
    assert r5>limit5 and w<I('.6') and p>s*x
    assert 1+p*p/2>r5
    assert (r5-limit5)*delta**2>1512*I('1.3e-10' if o==20 else '5.4e-10')
    assert shapeS(I(0))**2/2>g
    assert h*h>g*r5
    # Same half, phase-averaged trial, endpoint checks.
    t=I('.15')
    for v in [I(0),h]:
        assert (1-t*v)**2+(v*v+t*t)/2<r4
    # Four-site interior test and endpoint support values.
    d=I('.17')
    assert 1+d*d<r4
    assert 1+d*d*x4*x4+(shapeP(d)-shapeS(d)*x4)**2/2<r4*(1+g*x4*x4)
    assert 1+x4*x4*h*h+(p-s*x4)**2/2-r4*(1+g*x4*x4) in I(['-1e-14','1e-14'])
    # Five-site dual tests at zero.
    limit=r5*(1+g*(l*x*x+(1-l)*y*y))
    assert 1+l*x*x<limit and 1+(1-l)*y*y<limit
    # Five identical screws in two balanced extreme rows.
    assert I('.96')+I('.3')*(p-I('.4')*s)**2<I('.964')
    trace=I(378)
    assert I('.036')*delta**2/(4*trace)>I('5e-7' if o==20 else '1.4e-6')
    print(o, *(iv.nstr(i,13) for i in [r4,r5,w,k,x,y,l]))

# F35 diagonal dominance for all smaller deficits.
gap=I('.002')
p0=I('.49')
s0=I('.99')
assert 2/p0<I('4.1') and 1/p0**2<I('4.17')
assert I('1.5')*(I('4.1')+I('4.17')*I('1.01'))<13
bound=I('.875')*iv.sqrt(gap)+13*gap
mass=(1-2*bound)/2
m1=(2*bound/s0+I('5.1')*gap/p0)/2
m2=(4*bound/(p0*s0)+6*gap/p0**2)/2
assert mass>2*m1 and mass>m1+m2
print("F35 minimum margins",iv.nstr(mass-2*m1,10),iv.nstr(mass-m1-m2,10))

# Appendix G: second variation of the two-site test and F46 equality cases.
tau,grad,zz,imb,shift,rr,pp,ss,xx,yy=sp.symbols(
    'tau grad z imbalance shift r p s x y')
for sign in (-1,1):
    a=sign*tau*zz+shift
    cross=sign*grad*zz*shift
    # grad=P'(0)/B0. Extract total degree two after a common dilation.
    u=sp.symbols('u')
    test=sum((1+i*u*imb)*(1+i*u*a+u**2*cross)**2/2 for i in (-1,1))
    D1=tau+grad
    q2=sp.expand(test).coeff(u,2).subs(shift,-imb-sign*D1*zz)
    assert sp.expand(q2-((tau**2-D1**2)*zz**2-imb**2-2*sign*grad*zz*imb))==0
    assert sp.expand(D1**2-tau**2-grad**2-2*tau*grad)==0
rot=sp.Matrix([[(1+rr*i)*(pp+ss*i),(1-rr*i)*(-pp+ss*i)] for i in (-xx,yy)])
assert sp.expand(rot.det()-2*(ss+rr*pp)*(xx+yy)*(pp+rr*ss*xx*yy))==0
print("F46 determinant and Appendix G variations passed")
