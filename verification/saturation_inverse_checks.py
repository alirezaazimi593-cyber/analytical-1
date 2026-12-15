"""Exact algebraic checks for G497-G501; not a continuum solver."""
import sympy as s

A, alpha, k, r, a, p, K = s.symbols('A alpha k r a p K', positive=True)
beta = 2*alpha/(1+alpha)
# At the supporting observation r(k), F=Delta+k*r(k)^2.
assert s.simplify(beta*(alpha+1)-2*alpha)==0
assert s.simplify((1-beta/2)*(1+alpha)-1)==0
# Joint scaling: the Euler relation for A(b)=c_n*b_n^-delta+c_t*b_t^-delta/a_t.
bn, bt, an, at, delta, cn, ct = s.symbols('bn bt an at delta cn ct', positive=True)
P=cn*bn**(-delta/an)+ct*bt**(-delta/at)
assert s.simplify(an*bn*s.diff(P,bn)+at*bt*s.diff(P,bt)+delta*P)==0
# Exact stationary curvature-release example, valid for real p>1, r>0.
D=(a*r-K*r**p)/(1+r)
a_star=K*(p*r**(p-1)+(p-1)*r**p)
assert s.simplify(s.diff(D,r).subs(a,a_star))==0
assert s.simplify(D.subs(a,a_star)-(p-1)*K*r**p)==0
# Elastic matrix and hard residual: ordering (x,y,z,shear).
B=s.Matrix([[1,0,0,0],[0,1,0,0],[0,0,2,-1],[0,0,-1,1]])
G=s.diag(0,1,1,0); z=s.Matrix([0,0,1,0])
assert (B-2*G)*z==s.Matrix([0,0,0,-1])
assert all(B[:i,:i].det()>0 for i in range(1,5))
# Exact rational stationary examples at p=2,3,4 (choose K from a_star).
for pp in (2,3,4):
    rr=s.Rational(1,10); aa=s.Rational(3,4)
    KK=aa/(pp*rr**(pp-1)+(pp-1)*rr**pp)
    assert KK>1
    assert s.simplify(D.subs({p:pp,a:aa,K:KK,r:rr})-(pp-1)*KK*rr**pp)==0
print('G497–G501: scalar exponent, anisotropic Euler, stationary release, positive elasticity and hard reaction identities passed.')
