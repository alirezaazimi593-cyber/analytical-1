"""Small exact algebra checks for G412–G416; not continuum validation."""
import sympy as s
x = s.symbols('x', real=True)
chi = 35*x**4-84*x**5+70*x**6-20*x**7
assert s.factor(s.diff(chi,x)) == 140*x**3*(x-1)**3*(-1)
for j in range(1,4):
    assert s.diff(chi,x,j).subs(x,0)==s.diff(chi,x,j).subs(x,1)==0
assert chi.subs(x,0)==0 and chi.subs(x,1)==1
for j in (1,2):
    assert s.limit(s.diff(chi,x,j)**2/chi,x,0).is_finite
A,E,c = s.symbols('A E c', real=True)
assert s.expand(c*((1-c)*A*A+E*E/c-((1-c)*A+E)**2)-(1-c)*(c*A-E)**2)==0
n,r,g,gr=s.symbols('n r g gr', nonzero=True)
M=gr/r-g/r**2; T=gr/r-n**2*g/r**2
assert s.simplify(M-T-(n*n-1)*g/r**2)==0
k=s.symbols('k',positive=True)
M=s.Matrix([[3,1],[1,2]]); R=s.Matrix([2,-1]); I=s.eye(2)
p=-(k*I+M).inv()*R
assert s.simplify((2*R.T*p+p.T*(k*I+M)*p+R.T*(k*I+M).inv()*R)[0])==0
assert s.simplify(k*p+R+M*p)==s.zeros(2,1)
print('PASS: cutoff endpoints and weighted derivatives, energy contraction, angular Hessian identity, exact shear elimination and reaction')
