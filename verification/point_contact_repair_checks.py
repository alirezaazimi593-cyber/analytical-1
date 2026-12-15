"""Small exact checks for G407–G410, not a continuum or physical validation."""
import sympy as s
q1,q2,a,b,t=s.symbols('q1 q2 a b t', positive=True)
mean=(a*q1+b*q2)/(a+b)
gap=q1-q2
assert s.simplify(a*q1**2+b*q2**2-(a+b)*mean**2-a*b/(a+b)*gap**2)==0
w1=q1-b/(a+b)*t*gap
w2=q2+a/(a+b)*t*gap
assert s.simplify(a*w1+b*w2-a*q1-b*q2)==0
assert s.simplify(w1-w2-(1-t)*gap)==0
z=s.symbols('z')
chi=3*z*z-2*z**3
assert [chi.subs(z,0),chi.subs(z,1),s.diff(chi,z).subs(z,0),s.diff(chi,z).subs(z,1)]==[0,1,0,0]
T,L=s.symbols('T L',positive=True)
assert s.integrate(1/z,(z,T,L))==s.log(L)-s.log(T)
A,k,x=s.symbols('A k x',positive=True)
assert s.simplify((A*x-k*x*x).subs(x,A/(2*k))-A*A/(4*k))==0
print('weighted gap identity, mean preservation, cutoff endpoints, logarithmic integral, shear square completion passed')
