import sympy as s
# G473: two-ray stationarity and strict off-diagonal obstruction.
a,t=s.symbols('a t', positive=True)
b=1+a; sig=1-a
G=(s.cos(sig*(s.pi-t))/sig+s.cos(b*(s.pi-t))/b)/(8*a*s.sin(s.pi*a))
assert s.trigsimp(s.expand_trig(s.diff(G,t)-s.sin(t)*s.cos(a*(s.pi-t))/(4*a*s.sin(s.pi*a))))==0
# G474: alternating chain eigenvectors, exact rational/algebraic cases.
for m in (2,3,4,6):
    L=s.zeros(m-1,m)
    for i in range(m-1): L[i,i]=1; L[i,i+1]=-1
    S=L*L.T; C=s.eye(m-1)-S/2
    f=s.Matrix([s.sin(s.pi*(i+1)/m) for i in range(m-1)])
    assert all(s.simplify(s.trigsimp(s.expand_trig(x)))==0 for x in C*f-s.cos(s.pi/m)*f)
    # exact recurrence identity below does not depend on these sample sizes
x,h=s.symbols('x h',real=True)
assert s.trigsimp(s.sin(x-h)+s.sin(x+h)-2*s.cos(h)*s.sin(x))==0
# Closed two-color profile relation, derivative and chain exponents.
H=(s.sin(sig*t)/sig-s.sin(b*t)/b)/(8*a)
assert s.trigsimp(s.expand_trig(s.diff(H,t)-s.sin(t)*s.sin(a*t)/(4*a)))==0
m,k=s.symbols('m k',positive=True)
be=2-1/m; R=k**(-s.Rational(1,2))
assert s.simplify(R**(2*be-2)-k**(-1+1/m))==0
# G475-477: Young absorption and identical powers at R=k^-1/2.
z,r,q,C,c=s.symbols('z r q C c',positive=True)
assert s.expand(k*(r-C*R**(-z)/k)**2/2 + C*r*R**(-z)-k*r*r/2-C*C*R**(-2*z)/(2*k))==0
assert s.simplify(R**(-2*z)/k-k**(z-1))==0
assert s.simplify(R**(2*(1-z))-k**(z-1))==0
assert s.simplify(R**((2-z)-z)-k**(z-1))==0
assert s.expand(c*(q-C*R**(1-z)/(2*c))**2 + C*q*R**(1-z)-c*q*q-C*C*R**(2*(1-z))/(4*c))==0
print('angular derivative, chain recurrence, two-color positivity and global absorption identities: PASS')
