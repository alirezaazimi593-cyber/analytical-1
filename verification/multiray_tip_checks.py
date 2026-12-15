import sympy as s
from fractions import Fraction
# Periodic scalar kernel: second-order Green derivative jump and two factors.
a,t=s.symbols('a t', positive=True)
b=1+a; sig=1-a
G=(s.cos(sig*(s.pi-t))/sig+s.cos(b*(s.pi-t))/b)/(8*a*s.sin(s.pi*a))
Gpi=(1/sig+1/b)/(8*a*s.sin(s.pi*a))
G0=s.simplify(s.trigsimp(G.subs(t,0)))
assert s.trigsimp(G0+s.cos(s.pi*a)*Gpi)==0
assert s.simplify(s.trigsimp(s.diff(G,t).subs(t,0)))==0
assert s.simplify(s.trigsimp(2*s.diff(G,t,3).subs(t,0)))==1
# Paired force gap shape and positivity derivative identity.
H=(s.sin(sig*t)/sig-s.sin(b*t)/b)/(8*a)
assert s.trigsimp(s.expand_trig(s.diff(H,t)-s.sin(t)*s.sin(a*t)/(4*a)))==0
# Exact opposite-ray correlation in the identical three-sheet chain.
L=s.Matrix([[1,-1,0],[0,1,-1]])
S=L*L.T
assert S==s.Matrix([[2,-1],[-1,2]])
assert s.cos(2*s.pi/3)==S[0,1]/2
assert 1+s.Rational(2,3)==s.Rational(5,3)
# Compensation integral for a radial clamped bump and optimized scale.
z=s.symbols('z',positive=True)
assert s.factor(2/(2-z)-1/(4-z)+1/z-8/(z*(2-z)*(4-z)))==0
A,B,J,l=s.symbols('A B J l',positive=True)
f=J**2*l**(2-2*z)/(A+B*l*l)
assert s.simplify(s.diff(f,l)/f-((2-2*z)/l-2*B*l/(A+B*l*l)))==0
assert s.simplify((2-2*z)*(A+B*l*l)-2*B*l*l).subs(l*l,(1-z)*A/(z*B)).simplify()==0
# Elastic and penalty scaling: R=k^-1/2, beta=2-sigma.
beta,k=s.symbols('beta k',positive=True)
R=k**(-s.Rational(1,2))
assert s.simplify(k*R**(2*beta)-R**(2*beta-2))==0
# Weighted projection lift criterion, elementary graph incidence right inverse.
Jr=L.T*(L*L.T).inv()
assert L*Jr==s.eye(2)
print('periodic kernel, jump, positive gap, chain correlation, compensation, scaling and lift: PASS')
