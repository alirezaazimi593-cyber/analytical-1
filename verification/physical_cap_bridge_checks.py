"""Exact algebraic checks of G522-G527; not a continuum solver."""
import sympy as s

# Young absorption of the lower-order repair work, with positive remainder.
R, r, E, c, t = s.symbols('R r E c t', positive=True)
assert s.expand(t*E**2+c**2*R**2/(4*t)-c*R*E-(s.sqrt(t)*E-c*R/(2*s.sqrt(t)))**2)==0
assert s.expand((r**2/R**2+R**2)/2-r-(r/R-R)**2/2)==0
# Normal optimization and inverse exponents.
eta, A, k = s.symbols('eta A k', positive=True)
beta=2*eta/(2+eta)
assert s.simplify(beta/(2-beta)-eta/2)==0
for be in (s.Rational(1,3),s.Rational(2,3),s.Rational(4,5)):
    q=(A*be/(2*k))**(1/(2-be))
    assert s.simplify(A*q**be-k*q*q-A*(1-be/2)*q**be)==0
alpha=eta/2
assert s.simplify(2*alpha/(1-alpha)-2*eta/(2-eta))==0
# Two independent hard-critical blocks, different reference corrections.
# Physical matrices B=[[2,-c],[-c,a]], G=diag(1,0), R0=diag(r0,0).
coeff_index=[]; coeff_load=[]
for ci, ai, ri in ((1,2,0),(2,3,10)):
    B=s.Matrix([[2,-ci],[-ci,ai]])
    assert B.det()>0
    R0=s.diag(ri,0); G=s.diag(1,0); K=s.diag(0,k)
    D=R0+2*G; E0=B+R0
    idx=s.trace((E0+K).inv()*D)
    lam=2-ci**2/(k+ai)
    assert (B+K-lam*G).det().simplify()==0
    P=s.limit(k*(idx-1),k,s.oo)
    g=s.Rational(1,2+ri)
    Q=s.limit(k*(2-lam),k,s.oo)
    assert P/g==Q
    coeff_index.append(P); coeff_load.append(Q)
assert coeff_index==[s.Rational(1,2),s.Rational(1,3)]
assert coeff_load==[1,4]
# Optimal force-radius upper bound for a uniform power tail.
for al in (s.Rational(1,4),s.Rational(1,2),s.Rational(3,4)):
    L=(R**2/(al*A))**(1/(1-al))
    val=A*L**(-al)-R**2/L
    ref=(1-al)*A*(al*A)**(al/(1-al))*R**(-2*al/(1-al))
    assert s.simplify(val-ref)==0
print('G522-G527: Young absorption, normal exponent, dual transform and different index/load mode selection passed.')
