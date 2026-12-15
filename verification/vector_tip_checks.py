import sympy as s
# Hessian relaxation need not be compatible with a Fourier displacement.
v=s.Matrix([1,s.sqrt(2),1]); D1=s.eye(3); D2=s.diag(2,1,1)
p1=(v.T*D1*v)[0]; p2=(v.T*D2*v)[0]
assert p1*p2/(p1+p2)==s.Rational(20,9)
assert (v.T*(D1.inv()+D2.inv()).inv()*v)[0]==s.Rational(13,6)
# Companion projector including repeated roots, isotropic scalar P=(1+t^2)^2.
t=s.symbols('t'); M=s.Matrix([[0,1,0,0],[0,0,1,0],[0,0,0,1],[-1,0,-2,0]])
a=s.symbols('a:4'); p=sum(a[j]*t**j for j in range(4))
sol=s.solve([p.subs(t,s.I)-1,s.diff(p,t).subs(t,s.I),p.subs(t,-s.I),s.diff(p,t).subs(t,-s.I)],a)
J=sum((sol[a[j]]*M**j for j in range(4)),s.zeros(4)); J=s.simplify(J)
assert J*J==J and J+s.conjugate(J)==s.eye(4)
d3=s.symbols('d3',real=True); d=2*J*s.Matrix([0,0,0,d3]); assert s.simplify(s.re(d)-s.Matrix([0,0,0,d3]))==s.zeros(4,1)
S=s.integrate(1/(1+t**2)**2,(t,-s.oo,s.oo))/(2*s.pi)
assert S==s.Rational(1,4) and s.simplify(d[0]+2*s.I*S*d3)==0
# Exact line compliance for the distinct orthotropic factors.
assert s.integrate(1/((1+t**2)*(1+4*t**2)),(t,-s.oo,s.oo))/(2*s.pi)==s.Rational(1,6)
# Coupled two-gap system via congruence, positive reaction on both gaps.
T=s.Matrix([[1,1],[1,2]]); x,y=s.symbols('x y',real=True)
P1=(x*x+y*y)**2; P2=(x*x+y*y)*(x*x+4*y*y)
P=T.inv().T*s.diag(P1,P2)*T.inv()
assert s.simplify(T.T*P*T-s.diag(P1,P2))==s.zeros(2)
assert T.inv().T*s.Matrix([6,9])==s.Matrix([3,3])
# Monodromy and reaction normalization.
b=s.Rational(3,2); fall=b*(b-1)*(b-2)
assert fall==-s.Rational(3,8) and s.exp(2*s.pi*s.I*b)==-1
# Weighted rigid projection must whiten before projecting.
K=s.diag(1,4); U=s.Matrix([1,1]); Q=K-K*U*(U.T*K*U).inv()*U.T*K
assert Q==s.Matrix([[s.Rational(4,5),-s.Rational(4,5)],[-s.Rational(4,5),s.Rational(4,5)]])
print('Hessian incompatibility, repeated-root projector, line compliance, coupled reactions, monodromy and weighted rigid elimination: PASS')
