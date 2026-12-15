"""Small exact algebra checks for G395–G400; not a continuum or FE validation."""
import sympy as s

x = s.symbols("x")
a, b = s.symbols("a b")
f = a + b*x
assert s.expand(3*f.subs(x,-x)-2*f.subs(x,-2*x)-f) == 0
assert -3+4 == 1 and 3-2 == 1

R = s.Matrix([[1,0,1],[0,1,1]])
E = s.Matrix([[3,1],[1,2]])
f = s.Matrix([2,-1])
A = R.T*E*R
assert R*A.pinv()*R.T*f == E.inv()*f

V = s.Matrix([[1],[0]])
u = V*(V.T*E*V).inv()*V.T*f
r = f-E*u
assert (f.T*E.inv()*f-f.T*u)[0] == (r.T*E.inv()*r)[0]

L = s.diag(0,0,2)
W = s.Matrix([[1,0,1]])
Z, Q = s.eye(3)[:,:2], s.eye(3)[:,2:]
H = W*Q*(Q.T*L*Q).inv()*Q.T*W.T
Wz = W*Z
J = s.zeros(2).row_join(Wz.T).col_join((-Wz).row_join(s.eye(1)+H))
assert len(J.nullspace()) == len((L+W.T*W).nullspace()) == 1

chi = 1-3*x*x+2*x**3
assert [chi.subs(x,0),chi.subs(x,1),s.diff(chi,x).subs(x,0),s.diff(chi,x).subs(x,1)] == [1,0,0,0]
print("5 symbolic groups passed: reflection, redundant frame, residual, pole, cutoff")
