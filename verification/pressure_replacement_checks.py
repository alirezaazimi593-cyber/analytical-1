import sympy as s
# Exact target-form shorting including nonzero geometric work of the lift.
a,b,c,g,h,j,k,z,x,p=s.symbols('a b c g h j k z x p',real=True)
M=c-z*j; R=(b-z*h)*x
Q=(a-z*g)*x*x+2*R*p+(k+M)*p*p
assert s.cancel(Q-((a-z*g)*x*x-R*R/(k+M)+(k+M)*(p+R/(k+M))**2))==0
# Exact resolvent difference, valid even when M is indefinite if k+M>0.
assert s.cancel(1/(k+M)-1/k+M/(k*(k+M)))==0
# Ridge fundamental normalization and logarithmic Hessian scaling.
t=s.symbols('t',positive=True)
f=t*t*s.log(t)
assert s.diff(f,t,2)==2*s.log(t)+3
assert s.integrate(s.cos(z)**2,(z,0,2*s.pi))==s.pi
assert s.simplify(s.pi/(8*s.pi**2)-1/(8*s.pi))==0
# Near/far dyadic summations for 0<sigma<gamma<1.
r=s.symbols('r',positive=True)
assert s.simplify(1/(1-r)+r/(1-r)**2-1/(1-r)**2)==0
# Pressure-only power and optimization identities.
sig,k,C,H,n,R,c=s.symbols('sig k C H n R c',positive=True)
assert s.expand(k*(n-2*C*R**(-sig)/k)**2/2 +2*C*n*R**(-sig)-k*n*n/2-2*C*C*R**(-2*sig)/k)==0
assert s.expand(c*(H-C*R**(1-sig)/c)**2+2*C*H*R**(1-sig)-c*H*H-C*C*R**(2-2*sig)/c)==0
rr=k**(-s.Rational(1,2))
assert s.simplify(rr**(-2*sig)/k-k**(sig-1))==0
assert s.simplify(rr**(2-2*sig)-k**(sig-1))==0
# Lower virtual-work trial: exact numerator at t=q/A.
q,A,d=s.symbols('q A d',positive=True)
assert s.simplify((2*q*t-A*t*t).subs(t,q/A)-q*q/A)==0
print('target shear Schur, fundamental normalization, dyadic and pressure-rate identities: PASS')
