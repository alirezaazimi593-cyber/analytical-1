"""Algebraic checks for critical-projection and pressure multiplier theorems."""
import sympy as s

# Exact critical-forcing sandwich for a scalar bilaterally coupled model.
k=s.symbols('k', positive=True)
B=s.Matrix([[2,-1],[-1,2]]); G=s.diag(1,0); C=s.Matrix([[0,1]])
lam=2-1/(k+2); u=s.Matrix([1,1/(k+2)])
A=B+k*C.T*C; D=lam*G
assert (A*u-D*u).applyfunc(s.simplify)==s.zeros(2,1)
b=D*u/s.sqrt(lam)
h=s.Matrix([s.sqrt(lam)/2,0])
Jinf=s.simplify((h.T*B*h)[0]); gap=1-Jinf
assert s.simplify(gap-(2-lam)/2)==0
assert s.simplify(Jinf*gap/(h.T*G*h)[0]-(2-lam))==0
# Vector multiplier projection: redundant N, W positive, one inactive gap.
N=s.Matrix([[1,0],[1,1],[0,1]]); W=N.T*N
F=s.Matrix([2,-1]); q=s.Matrix([1,0]); f=N*q
assert all(x>=0 for x in W*q-F)
assert q.dot(W*q-F)==0
assert N.T*f==W*q
assert s.simplify(2*F.dot(q)-q.dot(W*q)-f.dot(f))==0
# Global radial kernel: maximum along the collinear segment.
t=s.symbols('t', positive=True)
a=1/(1+t)**2; bb=t*t*a
J=(a+bb-1)*s.log(a/bb)/2+bb-a
assert s.simplify(J-((t-1)/(t+1)+2*t*s.log(t)/(t+1)**2))==0
x=s.symbols('x', positive=True)
H=s.tanh(x)+x/s.cosh(x)**2
assert s.simplify(s.diff(H,x)-2*(1-x*s.tanh(x))/s.cosh(x)**2)==0
root=s.nsolve(x*s.tanh(x)-1,1.2)
assert abs(float(H.subs(x,root)-root))<1e-13
threshold=(1+root)/(2-s.E/2)-1
print('sharp global radial constant:',root,'; improved three-sheet sufficient threshold:',threshold.evalf())
print('G528-G532: critical forcing, multiplier projection and sharp radial kernel identities passed.')
