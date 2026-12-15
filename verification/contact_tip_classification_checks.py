import sympy as s
m,w,t=s.symbols('m w t', real=True)
b=m+1
p=s.cos(b*t)-s.cos((b-2)*t)
q=s.sin(b*t)-b/(b-2)*s.sin((b-2)*t)
det=(p*s.diff(q,t)-q*s.diff(p,t)).subs(t,w)
expected=4/(m-1)*(m**2*s.sin(w)**2-s.sin(m*w)**2)
assert s.trigsimp(s.expand_trig((m-1)*(det-expected)),method='fu')==0
f=3*s.sin(t/2)-s.sin(3*t/2)
assert s.trigsimp(f-4*s.sin(t/2)**3,method='fu')==0
assert s.simplify(s.diff(f,t,2).subs(t,0))==0
assert s.simplify(s.diff(f,t,2).subs(t,2*s.pi))==0
lap=s.simplify(s.diff(f,t,2)+s.Rational(9,4)*f)
assert s.simplify(lap-6*s.sin(t/2))==0
assert s.simplify(s.diff(lap,t).subs(t,0)-s.diff(lap,t).subs(t,2*s.pi))==6
assert s.simplify(s.diff(p,t,2).subs({m:s.Rational(1,2),t:0})-s.diff(p,t,2).subs({m:s.Rational(1,2),t:2*s.pi}))==-4
# Exact exponent and dimensional transfer of the rescaled trial.
beta=s.symbols('beta', positive=True)
k,a,D=s.symbols('k a D', positive=True)
R=s.sqrt(D/(k*a))
assert s.simplify(k*a*R**(2*beta)/(D*R**(2*beta-2)))==1
assert s.simplify(D*R**(2*beta-2)-D**beta*(k*a)**(1-beta))==0
# Exact joint reaction example: two independent modes, no additive coefficient.
x,z,kn,kt=s.symbols('x z kn kt', positive=True)
E=(x-z)**2+z**2+kn*x**2
assert s.simplify(E.subs(x,z/(1+kn))-z**2*(2-1/(1+kn)))==0
print('contact-tip determinant, seam, jump, scaling and reaction identities: PASS')
