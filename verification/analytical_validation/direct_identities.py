"""Free-edge matching, pole subtraction and independent tests of paper 1 identities."""
import mpmath as mp
import sympy as s
import numpy as np
import validate as ref
if not __debug__: raise RuntimeError("assertions required")
mp.mp.dps=95
D,b,t,q,nu=ref.D,ref.b,ref.t,ref.q,ref.nu

def direct(m,z,stress):
    # Initial-value basis on both sides, using exact free initial data.
    k=q*m
    A=mp.matrix([[0,1,0,0],[0,0,1,0],[0,0,0,1],
                 [stress*t*k*k/D-k**4,0,2*k*k,0]])
    H=mp.matrix([[1,0],[0,1],[nu*k*k,0],[0,(2-nu)*k*k]])
    X=mp.expm(A*z)*H
    Y=mp.expm(A*(z-b))*H
    r=mp.matrix([0,0,0,1/D])
    u=mp.lu_solve(mp.matrix([[-X[i,0],-X[i,1],Y[i,0],Y[i,1]] for i in range(4)]),r)
    left,right=H*u[:2,:],H*u[2:,:]
    for end in [left,right]:
        assert abs(end[2]-nu*k*k*end[0])+abs(end[3]-(2-nu)*k*k*end[1])<mp.mpf('1e-72')
    assert mp.norm(Y*u[2:,:]-X*u[:2,:]-r)<mp.mpf('1e-70')
    def value(y):
        return (mp.expm(A*y)*left if y<=z else mp.expm(A*(y-b))*right)[0]
    return value

for o in (20,40):
    nodes=[mp.mpf(x) for x in (150-o,150-o*3//4,150-o//4,150)]
    phi=mp.matrix([ref.phi(y-75) for y in nodes])
    for m in (1,2,5,12,24):
        stress=ref.sigma+mp.mpf('.000001')
        cols=[direct(m,z,stress) for z in nodes]
        R=mp.matrix([[f(y) for f in cols] for y in nodes])
        G=ref.green(m,nodes,nodes,stress,True)
        err=mp.norm(R-G)/mp.norm(R)
        asym=mp.norm(R-R.T)/mp.norm(R)
        assert max(err,asym)<mp.mpf('1e-48')
        if m==1:R+=phi*phi.T/mp.mpf('.000001')
        eig=mp.eigsy(R,eigvals_only=True)
        assert eig[0]>0
        print('overlap mode error reciprocity min_stable',o,m,*[mp.nstr(x,7) for x in (err,asym,eig[0])])
    stable=[]
    for delta in ['1e-5','1e-8','1e-11']:
        h=mp.mpf(delta)
        z=nodes[1]
        stable.append(direct(1,z,ref.sigma+h)(z)+phi[1]**2/h)
    print('pole removed',o,*[mp.nstr(x,16) for x in stable])
    assert abs(stable[2]-stable[1])<mp.mpf('.002')*abs(stable[1]-stable[0])

x,k,L,Dr,K,zeta=s.symbols('x k L Dr K zeta',positive=True)
symbol=s.integrate((k*k+x*x)**-2,(x,-s.oo,s.oo))/(2*s.pi)
gamma=s.simplify(symbol.subs(k,2*s.pi/L)/L/Dr)
assert s.simplify(32*zeta*gamma*(K/2)**2-zeta*L**2*K**2/(4*s.pi**3*Dr))==0
A,B,C,c,P,r,H,D0,M,m,h,v,a=s.symbols('A B C c P r H D0 M m h v a', positive=True)
# S6 elimination, S8 square completion, S9 tangent bound.
assert s.expand((1+C*r)*B-(1-c*r)*A-(B-A+r*(C*B+c*A)))==0
assert s.simplify(H*m-M**2*m**2/D0-(D0*H**2/(4*M**2)-M**2/D0*(m-D0*H/(2*M**2))**2))==0
assert s.simplify(v*h-a*h**2/2-v**2/(2*a)+a*(h-v/a)**2/2)==0
print('symbol, count coefficient and S6/S8/S9 algebra passed')
rng=np.random.default_rng(523)
for n in range(1,21):
    for trial in range(12):
        u=rng.random(n)*2*np.pi
        f=rng.standard_normal(n)+1j*rng.standard_normal(n)
        if trial==0:u=2*np.pi*np.arange(n)/n;f=np.ones(n)
        for sign in (-1,1):
            z=.85*np.exp(sign*1j*(u[:,None]-u[None,:]))
            lhs=(f@(z/(1-z))@f.conj()).real
            rhs=abs(f.sum())**2*.85**n/(1-.85**n)
            assert lhs>=rhs-1e-9
            if not trial:assert abs(lhs-rhs)<1e-9
for n in range(2,51):
    M=2*(n-1);J=2*M+2
    v=n-abs(np.arange(1-n,n))
    lam=np.correlate(v,v,'full')/(v@v)
    F=np.exp(2j*np.pi*np.outer(np.arange(J),np.arange(-M,M+1))/J)
    H=((F*lam)@F.conj().T/J).real
    assert H.min()>-1e-12 and np.max(abs(H.sum(axis=1)-1))<1e-12
    a=rng.random(J)
    assert np.linalg.norm(H@a)<=np.linalg.norm(a)+1e-12
    assert np.max(abs((F.conj().T@(H@(H@a)))-lam**2*(F.conj().T@a)))<1e-10
print('480 signed moment and 49 T3 synthesis tests passed')
