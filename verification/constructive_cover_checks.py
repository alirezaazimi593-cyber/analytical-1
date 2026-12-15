"""Exact algebraic checks for G512-G516; no continuum contact solve."""
import sympy as s

# Ordered stiffnesses: objective change and affine forcing perturbation.
x,y,b,d,k,l=s.symbols('x y b d k l', real=True)
assert s.expand((2*(b+d)*x-k*x*x)-(2*(b+d)*y-k*y*y)-((2*b*x-k*x*x)-(2*b*y-l*y*y)+2*d*(x-y)-(l-k)*y*y))==0
# Completing the error square and the choice of tolerances.
g,t=s.symbols('g t', nonnegative=True)
assert s.expand(g*g+2*g*t+t*t-(g+t)**2)==0
e=s.symbols('e', positive=True)
assert s.simplify((s.sqrt(e/4)+s.sqrt(e/4))**2-e)==0
# Finite relative stiffness rounding: scalar homogeneity identity.
q,a,b=s.symbols('q a b', positive=True)
assert s.simplify(2*b*(b/(q*a))-q*a*(b/(q*a))**2-b*b/(q*a))==0
# Active-set reconstruction with dependent polar tests, exactly in the full Gram.
A=s.Matrix([[3,1],[1,2]])
L=s.Matrix([[0,1],[0,2]])
b=s.Matrix([1,3]); inv=A.inv(); K=L*inv*L.T; d=L*inv*b
mu=K.pinv()*d
v=inv*(b-L.T*mu)
assert all(m>=0 for m in mu)
assert L*v==s.zeros(2,1)
assert A*v+L.T*mu==b
assert s.simplify(2*b.dot(v)-v.dot(A*v)-(b.dot(inv*b)-d.dot(K.pinv()*d)))==0
# Nested projection identity: H1 is y<=0, H2 also x<=0.
b=s.Matrix([2,1]); v1=s.Matrix([2,0]); v2=s.zeros(2,1)
J=lambda v:2*b.dot(v)-v.dot(v)
assert J(v1)-J(v2)==(v1-v2).dot(v1-v2)
# Scalar support level nodes for J(k)=1/(1+k), including infinity.
for m in (2,4,8):
    levels=[s.Rational(i,2*m) for i in range(m,0,-1)]+[s.S.Zero]
    nodes=[1/t-1 if t else s.oo for t in levels]
    assert nodes[0]==1 and nodes[-1]==s.oo
    assert all(levels[i]-levels[i+1]==s.Rational(1,2*m) for i in range(m))
print('G512-G516: objective identity, quadratic tolerances, rounding, redundant active Gram, nested projection, scalar levels passed.')
