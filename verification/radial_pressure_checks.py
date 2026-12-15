import sympy as s
import hashlib
# Radial Taylor defect of the isotropic logarithmic fundamental solution.
a,b=s.symbols('a b', positive=True)
u=(1+a-b)/2
D=(1-u)*(s.log(b)+1)-b*s.log(b)+a*s.log(a)-u*(s.log(a)+1)
assert s.simplify(s.expand_log(D-((a+b-1)*s.log(a/b)/2+b-a), force=True))==0
# For b>=a, b<= (sqrt(a)+1)^2, ratio <=3/5 for sqrt(a)>=1.
t=s.symbols('t', positive=True)
assert s.expand(3*(2*t*t+2*t+1)-5*(2*t+1)-2*(t-1)*(3*t+1))==0
# log scaling is quadratic and is annihilated by the radial Taylor defect.
r,A,B,C=s.symbols('r A B C',real=True)
f=A+B*r+C*r*r
assert s.expand(r*(s.diff(f,r)-B)-2*(f-A-B*r))==0
# Fourier defect kills constant, linear and quadratic terms.
z=s.symbols('z',real=True)
H=(s.I*z-2)*s.exp(s.I*z)+2+s.I*z
assert all(s.diff(H,z,j).subs(z,0)==0 for j in range(3))
assert s.diff(H,z,3).subs(z,0)==-s.I
# Weighted point force square, actual local energy comparison.
k,F,q=s.symbols('k F q',positive=True)
assert s.expand(k*(q-F/k)**2-(k*q*q-2*F*q+F*F/k))==0
print('radial logarithmic defect, contraction constant, Fourier cancellation and force square: PASS')
