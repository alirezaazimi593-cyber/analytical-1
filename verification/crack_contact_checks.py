"""Exact local crack-contact algebra; not a global buckling validation."""
import sympy as s
r,theta,R,t=s.symbols('r theta R t', positive=True)
f=3*s.sin(theta/2)-s.sin(3*theta/2)
assert s.trigsimp(f-4*s.sin(theta/2)**3)==0 or s.simplify(s.expand_trig(f-4*s.sin(theta/2)**3))==0
lap=lambda u:s.simplify(s.diff(u,r,2)+s.diff(u,r)/r+s.diff(u,theta,2)/r**2)
g=r**s.Rational(3,2)*f
h=lap(g)
assert s.simplify(h-6*r**(-s.Rational(1,2))*s.sin(theta/2))==0
assert s.simplify(lap(h))==0
assert s.simplify((s.diff(h,theta).subs(theta,0)-s.diff(h,theta).subs(theta,2*s.pi))/r-6*r**(-s.Rational(3,2)))==0
assert s.simplify(s.integrate(h**2*r,(theta,0,2*s.pi),(r,0,R))-36*s.pi*R)==0
# Exact ray finite-part work and bending energy of a C1 radial trial.
q=(1-r**2)**2
T=6*(s.integrate((q-1)*r**(-s.Rational(3,2)),(r,0,1))-2)
E=s.integrate(lap(q)**2*2*s.pi*r,(r,0,1))
assert T==-s.Rational(128,7)
assert E==64*s.pi/3
lower=s.simplify(T**2/(2*s.sqrt(E)))
assert s.simplify(lower-s.Rational(1024,49)*s.sqrt(3/s.pi))==0
# Collinear point second-difference Green Gram; logarithmic scale cancels.
P=lambda x:x*x*s.log(x)/(8*s.pi)
expr=-2*(1-t)*P(t*R)-2*t*P((1-t)*R)+2*t*(1-t)*P(R)
H=-t*s.log(t)-(1-t)*s.log(1-t)
assert s.simplify(s.expand_log(expr-R**2*t*(1-t)*H/(4*s.pi),force=True))==0
# Explicit norm upper bound and scaling.
c=s.sqrt(3/s.pi)
y=s.symbols('y',nonnegative=True)
assert s.simplify((48*s.sqrt(c)*y-2*y*y).subs(y,12*s.sqrt(c))-288*c)==0
k,a,D=s.symbols('k a D',positive=True)
L=s.sqrt(D/(k*a))
assert s.simplify(k*a*L**3-D*L)==0
sig=s.symbols('sig',positive=True)
assert s.simplify((k**(sig/2))**2/k-k**(sig-1))==0
print('PASS: homogeneous gap, Laplacian, pressure jump, bending energy, radial trial, Green Gram, scaling and explicit bounds')
# Optimized physical lower bound from a power pressure tail.
sig=s.symbols('sig',positive=True)
x,a,b=s.symbols('x a b',positive=True)
fun=x**(1-sig)/(a*x+b)
xstar=(1-sig)*b/(sig*a)
assert s.simplify(s.diff(fun,x).subs(x,xstar))==0
assert s.simplify(4*(1/(2-sig)-1/(4-sig))-8/((2-sig)*(4-sig)))==0
assert s.simplify((12*D*8/((2-sig)*(4-sig))).subs(sig,s.Rational(1,2))-128*D/7)==0
print('PASS: pressure-tail trial optimum and crack specialization')
