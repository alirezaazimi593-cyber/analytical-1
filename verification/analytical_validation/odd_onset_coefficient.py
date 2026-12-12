"""X21: directed evaluation of the iterated small-load odd-count coefficient.
Inherits the certified free-mode root bracket; not a finite-load contact solve.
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

for ov,cl in [(20,5),(40,10)]:
    o,e=I(ov),I(cl); rho=1-2*e/o
    D0=phi(b/2)-phi(b/2-o); S0=phi(b/2)+phi(b/2-o)
    De=phi(b/2-e)-phi(b/2-o+e); Se=phi(b/2-e)+phi(b/2-o+e)
    beta=2*D0**2+De**2
    J0=2*rho*D0*S0+De*Se
    hstar=2*rho**2*S0**2+Se**2-beta
    assert hstar>0 and Se**2>beta
    value=2*L*J0**2/(beta**2*hstar)
    lo=int(float(value.a)*10**6)-1; hi=int(float(value.b)*10**6)+2
    assert I(lo)/10**6<value.a and value.b<I(hi)/10**6
    print(ov,cl,'Codd/d bracket x10^6',lo,hi)
