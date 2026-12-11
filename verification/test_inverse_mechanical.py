"""Compound six-strip fixed-geometry realization: small closed-transfer tests."""
import pytest
mp = pytest.importorskip('mpmath')
roots_legendre = pytest.importorskip('scipy.special').roots_legendre


class Cell:
    def __init__(self, n=16):
        self.E, self.t, self.nu, self.b, self.L, self.a, self.e = map(
            mp.mpf, ['200000','1.5','.3','150','1000','2','.75'])
        self.q = q = 2*mp.pi/self.L
        self.D = D = self.E*self.t**3/(12*(1-self.nu**2))
        self.C = self.E*self.t/(1-self.nu**2)
        self.mu = self.E*self.t/(2*(1+self.nu))
        nu, b, a = self.nu, self.b, self.a
        def rates(chi):
            rm, rp = q*mp.sqrt(1-chi), q*mp.sqrt(1+chi)
            c = (chi+nu-1)*mp.cosh(rm*b/2)/((1+chi-nu)*mp.cosh(rp*b/2))
            return rm,rp,c
        def shear(chi):
            rm,rp,c = rates(chi)
            return rm*(rm**2-(2-nu)*q*q)*mp.sinh(rm*b/2)+c*rp*(rp**2-(2-nu)*q*q)*mp.sinh(rp*b/2)
        chi = mp.findroot(shear, (mp.mpf('.955'),mp.mpf('.98')))
        self.sigma0 = D*q*q*chi**2/self.t
        rm,rp,c = rates(chi)
        f = lambda y: mp.cosh(rm*y)+c*mp.cosh(rp*y)
        norm = mp.sqrt(self.L*self.t*q*q*mp.quad(lambda y:f(y)**2,[-b/2,b/2]))
        self.tau = mp.re((self.M(rm)+c*self.M(rp))/norm)
        nodes, weights = roots_legendre(n)
        h = mp.pi/2
        def weight(t): return 2*mp.sin(q*a*mp.cos(t))*mp.cos(t)/(mp.pi*a*q)
        self.triangle=[]
        for xx,wx in zip(nodes,weights):
            t,wt=h*mp.mpf(float(xx)),h*mp.mpf(float(wx))
            ht,ct=(t+h)/2,(t-h)/2
            for yy,wy in zip(nodes,weights):
                v=ct+ht*mp.mpf(float(yy))
                self.triangle.append((a*(mp.sin(t)-mp.sin(v)), wt*ht*mp.mpf(float(wy))*weight(t)*weight(v)))

    def M(self,r):
        z=self.a*mp.sqrt(r*r-self.q*self.q)
        return 2*mp.besseli(1,z)/z if z else mp.mpf(1)

    def green(self,sigma,rho,slow):
        q,D,C,mu,nu,t,b=self.q,self.D,self.C,self.mu,self.nu,self.t,self.b
        B=mp.zeros(4)
        B[0,1],B[1,0],B[2,3],B[3,2]=1,nu*q*q,-q,nu*q
        K=mp.diag([0,1/D,1/mu,1/C])
        V=mp.diag([D*(1-nu**2)*q**4-sigma*t*q*q+rho,2*D*(1-nu)*q*q,
                   (C*(1-nu**2)-sigma*t)*q*q,-sigma*t*q*q])
        A=mp.zeros(8)
        A[:4,:4],A[:4,4:],A[4:,:4],A[4:,4:]=B,K,V,-B.T
        ev,X=mp.eig(A)
        assert mp.norm(A*X-X*mp.diag(ev))<mp.mpf('1e-35')
        Xi=X**-1
        def mf(f):return X*mp.diag([f(r) for r in ev])*Xi
        def prop(y):return mf(lambda r:mp.exp(y*r))
        P=mp.matrix([[-self.e*q,0,1,0] if slow else [1,0,0,0]])
        J=mp.zeros(8,1);J[4:,:]=P.T
        O=mp.zeros(1,8);O[:,:4]=P
        M=mf(self.M); EM=prop(b/2)*M
        Tri=mf(lambda r:mp.fsum(w*mp.exp(r*z) for z,w in self.triangle))
        val=((O*EM)[:,:4]*prop(b)[4:,:4]**-1*(EM*J)[4:,:]-O*Tri*J)[0]/self.L
        assert abs(mp.im(val))<mp.mpf('1e-30')
        return mp.re(val)

    def tuned(self,slow,b0=1):
        tau=self.tau*(-self.e*self.q if slow else 1)
        hi=b0*tau*tau
        def f(d):return 1+b0*self.green(self.sigma0+d,0,slow)
        d=mp.findroot(f,(hi*mp.mpf('.8'),hi),tol=mp.mpf('1e-32'))
        assert 0<d<=hi and abs(f(d))<mp.mpf('1e-25')
        R0=self.green(self.sigma0+d,0,slow)+tau*tau/d
        Rc=self.green(self.sigma0+d,1,slow)
        assert R0>0 and Rc>0
        g=tau/(1+b0*R0)
        return d,R0,Rc,g

    def slow_alias(self, sigma):
        S=sigma*self.t
        def I(M):
            i0=2*mp.atan(mp.sqrt(S/(M-S)))/mp.sqrt(S*(M-S))
            i1=2/S-(M-S)/S*i0
            i2=mp.mpf(2)/(3*S)-(M-S)/S*i1
            return i0,i1,i2
        m0,m1,m2=I(self.mu);c0,c1,c2=I(self.C)
        J=m1-m2+c0-2*c1+c2+16*self.e**2/(15*self.D)
        direct=mp.quad(lambda u:u*u*(1-u*u)/(self.mu-S*(1-u*u))
                      +(1-u*u)**2/(self.C-S*(1-u*u))
                      +self.e**2/self.D*(1-u*u)**2,[-1,1])
        assert abs(J-direct)<mp.mpf('1e-35')
        return self.L**3/(360*mp.pi**2*self.a**3)*J


def design_data(cell):
    df,rf,rc,gf=cell.tuned(False)
    ds,rs,rsc,gs=cell.tuned(True)
    omega=[mp.mpf(1)/2,mp.mpf(1)/6,mp.mpf(1)/3]
    S=mp.fsum(x**(mp.mpf(1)/5) for x in omega)
    V=cell.slow_alias(cell.sigma0+ds)
    coefficient=9*(18*rc/(1+rc))**(mp.mpf(1)/3)*(V*S**5)**(mp.mpf(4)/3)
    return [df,ds,rf,rc,rs,rsc,gf,gs,V,coefficient]


def test_exact_tuned_transfer_and_coefficient():
    with mp.workdps(48):
        lo=Cell(12);hi=Cell(24)
        a,b=design_data(lo),design_data(hi)
        for x,y in zip(a,b):
            assert abs(x-y)<mp.mpf('1e-12')*max(abs(y),mp.mpf('1e-10'))
        assert hi.sigma0+a[0]<2 and hi.sigma0+a[1]<2
        assert a[-1]>0
        print('data',*[mp.nstr(x,16) for x in b])
        print('sigma',mp.nstr(hi.sigma0,20))


def test_exact_inverse_derivative_and_curvature():
    with mp.workdps(48):
        u=mp.matrix([1,1,1])/mp.sqrt(3);v=mp.matrix([1,-1,0])/mp.sqrt(2)
        w=mp.matrix([1,1,-2])/mp.sqrt(6);P=mp.matrix([[u[i],v[i]] for i in range(3)])
        r=mp.matrix([mp.sqrt(mp.mpf(1)/2),mp.sqrt(mp.mpf(1)/6),mp.sqrt(mp.mpf(1)/3)])
        rf,rc,tau=mp.mpf('.4'),mp.mpf('.12'),mp.mpf('.8')
        R=rf*(mp.eye(3)-w*w.T)+rc*w*w.T;T=tau*P
        g=tau/(1+rf);hc=mp.diag([1/g**2,1/g**2,-2/g**2])
        F=lambda x:T.T*(mp.eye(3)+(mp.eye(3)+x*hc)*R)**-1*(mp.eye(3)+x*hc)*T
        assert abs(mp.diff(lambda x:F(x)[0,0],0,2)/(-2)-2*rc/(g*g*(1+rc)))<mp.mpf('1e-40')
        J=mp.matrix([[g*g*u[i]**2 for i in range(3)],[g*g*u[i]*v[i] for i in range(3)],[g*g*v[i]**2 for i in range(3)]])
        assert abs(mp.det(J))>0
        assert mp.norm(J*mp.matrix([hc[i,i] for i in range(3)])-mp.matrix([0,0,1]))<mp.mpf('1e-40')
        assert mp.norm(mp.matrix([[r[i]**2 for i in range(3)]])-mp.matrix([[1,1/mp.sqrt(6),0]])*J/(g*g))<mp.mpf('1e-40')
        # Slow positive projector is a sum of positive rank-one lever works.
        Q=mp.zeros(3)
        for i in range(3):
            for j in range(i+1,3):
                a=mp.zeros(3,1);a[i]=r[j];a[j]=-r[i];Q+=a*a.T
        assert mp.norm(Q-(mp.eye(3)-r*r.T))<mp.mpf('1e-40')
