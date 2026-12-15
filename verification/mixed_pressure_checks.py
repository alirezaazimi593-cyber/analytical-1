import sympy as s
# Compatible mixed-order principal Schur identity, including imaginary odd coupling.
a,b,c,x,y=s.symbols('a b c x y', real=True, nonzero=True)
A=a*x**2; B=s.I*b*x**3; C=c*x**4
P=s.Matrix([[A,B],[s.conjugate(B),C]])
S=s.factor(C-s.conjugate(B)*B/A)
assert S==(c-b**2/a)*x**4 or s.simplify(S-(c-b**2/a)*x**4)==0
assert s.simplify(P.inv()[1,1]-1/S)==0
assert s.simplify(P.inv()[0,1]+B/(A*S))==0
# Log ridge normalization and quadratic cancellation in the fundamental kernel.
t=s.symbols('t',real=True)
assert s.integrate(s.cos(t)**2,(t,0,2*s.pi))==s.pi
assert s.simplify((x-y)**2-x**2-y**2+2*x*y)==0
# Exact weighted cone point-force square for an orthant example.
N=s.diag(2,3); F=s.Matrix([4,-6]); q=s.Matrix([1,0])
assert 2*(F.T*q)[0]-(N*q).dot(N*q)==4
assert (N.T*N).inv()*F==s.Matrix([1,-s.Rational(2,3)])
# Distinct modes need a common maximizer, not the sum of separate maxima.
assert max(4+1,1+4)==5 and max(4,1)+max(1,4)==8
# Positive-power transfer from the pressure exponent.
eta=s.symbols('eta',positive=True); k=s.symbols('k',positive=True)
sigma=1-eta/2; R=k**(-s.Rational(1,2))
assert s.simplify(R**(2-2*sigma)-k**(-eta/2))==0
print('mixed Schur, log normalization, cone force, mode competition and pressure scaling: PASS')
