"""Exact finite-dimensional algebra checks for G537-G540; no continuum solve."""
import sympy as s
k,l,r,t,e,f,g,x=s.symbols('k l r t e f g x', real=True)
# Complete squares with truncated residual and two port reactions.
assert s.expand(e**2+f**2/k+g**2/l-(2*f*r+2*g*t-2*e*x-x*x-k*r*r-l*t*t)-(x+e)**2-k*(r-f/k)**2-l*(t-g/l)**2)==0
# A redundant normal observation and an active orthant component.
N=s.Matrix([[1,0],[1,1],[0,1]]); W=N.T*N
c=s.Matrix([2,1]); q=s.Matrix([1,0]); F=N*q
assert all(z>=0 for z in W*q-c) and q.dot(W*q-c)==0
assert 2*c.dot(q)-q.dot(W*q)==F.dot(F)
# Lower trial: positive normal amplitude, exact linear shear amplitude.
a,b,m=s.symbols('a b m', positive=True)
A=s.Matrix([[k*a+m, b],[b,l+m]]); p=s.Matrix([f,g]); y=A.inv()*p
assert s.simplify(2*p.dot(y)-y.dot(A*y)-p.dot(A.inv()*p))==0
# Logarithmic shifts preserve the normalized leading pressure mass.
L=s.symbols('L',positive=True)
for pp in (s.Rational(1,2),s.Integer(1),s.Integer(3)):
    assert s.limit(((L/2+2*s.log(L))/(L/2))**pp,L,s.oo)==1
    assert s.limit(((L/2-s.log(L))/(L/2))**pp,L,s.oo)==1
# Exact force defect square in the scalar log-scaled bound.
assert s.expand(f*f/k-(2*f*r-k*r*r)-k*(r-f/k)**2)==0
print('G537-G540: residual squares, redundant normal projection, joint trial and logarithmic scales passed.')
