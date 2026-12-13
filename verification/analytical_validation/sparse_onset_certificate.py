"""Directed bounds for F25-F28. Reuse the free eigenvalue bracket of F24."""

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

upper=I('0.022')
s1=D*((1-nu**2)*q*q+2*(1-nu)*(iv.pi/b)**2)/t
s2=4*D*(1-nu**2)*q*q/t
alpha=1-(sig+upper)/s1
c0=1-nu-(sig+upper)*t/(4*D*q*q)
c1=2*(1-nu)
assert s1>sig+upper and s2>sig+upper and c0>0 and 2*q*b>1
C2=2*(b**3/(3*D)+2*b/(alpha*D*c1*q*q)+(1/c0+1/(3*c1))/(2*D*q**3))
for o in (20,40):
    a=b/2
    e=I(o)/4
    delta=phi(a)-phi(a-o)
    total=phi(a)+phi(a-o)
    de=phi(a-e)-phi(a-o+e)
    se=phi(a-e)+phi(a-o+e)
    mid=2*phi(a-o/2)/total
    m2=delta**2/(1+(delta/total)**2)
    assert 0<de<delta and total/2>delta and se**2>2*delta**2+de**2
    assert se/total+de/delta>I('1.4') and 0<se/total-de/delta<I('.55')
    assert I('.5')+I('.51')*I('.55')<I('.79') and I('1.5')-I('.51')*I('1.4')<I('.79')
    assert I(".5")<mid<1 and o<=b/2
    cutoff=(1-I('.79')**2)*m2/(4*C2)
    assert cutoff>I('0.0000053' if o==20 else '0.0000149')
    print(o, 'C^2',iv.nstr(C2,12),'m^2',iv.nstr(m2,12),'d cutoff',iv.nstr((1-I('.79')**2)*m2/(4*C2),12),'single',iv.nstr(m2*(1-mid)**2,12))
