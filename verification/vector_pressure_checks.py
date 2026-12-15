"""Exact identities supporting G492–G496; not a continuum solver."""
import sympy as s

a, b, t = s.symbols('a b t', positive=True)
J = (a+b-1)*s.log(a/b)/2+b-a
assert s.simplify(J+J.xreplace({a:b,b:a})) == 0
# Fixed t=b/a: slope nonpositive for t>=1 by log(t)>=2(t-1)/(t+1).
assert s.expand_log(J.subs(b,a*t), force=True).expand().coeff(a) == t-1-(1+t)*s.log(t)/2 or s.simplify(s.diff(J.subs(b,a*t),a)-(t-1-(1+t)*s.log(t)/2)) == 0
p=t-1-t*s.log(t)/2
assert s.simplify(s.diff(p,t)-(1-s.log(t))/2)==0
assert s.simplify(p.subs(t,s.E)-(s.E/2-1))==0
# Exact conservative rational margin: e<3, theta=e/2-1<1/2.
M=s.Matrix([[1,-s.Rational(1,10)],[-s.Rational(1,10),1]])
assert all(M[i,i]/2-3*sum(abs(M[i,j]) for j in range(2) if j!=i)>0 for i in range(2))
# Cone projection may generate an atom even with finite hard forces.
W=s.Matrix([[2,1],[1,2]]); F=s.Matrix([1,0]); q=s.Matrix([s.Rational(1,2),0]); h=W*q-F
assert h==s.Matrix([0,s.Rational(1,2)]) and q.dot(h)==0
x,y=s.symbols('x y', nonnegative=True); v=s.Matrix([x,y]); d=v-q
assert s.expand((2*F.dot(q)-q.dot(W*q))-(2*F.dot(v)-v.dot(W*v))-d.dot(W*d)-2*h.dot(v))==0
print('G492–G496: radial identities, strict coupling example and cone-force square passed.')
