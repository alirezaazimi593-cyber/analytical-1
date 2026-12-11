"""Small algebra/transfer checks for detuning and compatible ceilings, not FE."""
import pytest
mp = pytest.importorskip('mpmath')
from test_inverse_mechanical import Cell


class Effective:
    """Synthetic scalar-compliance blocks with exact tuned slow budget demand.

    The physical stress path also varies R_s; this test keeps R_s fixed to
    isolate the normalized carrier equations and the leading-scale proof.
    """
    def __init__(self):
        self.u = u = mp.matrix([1, 1, 1])/mp.sqrt(3)
        self.v = v = mp.matrix([1, -1, 0])/mp.sqrt(2)
        w = mp.matrix([1, 1, -2])/mp.sqrt(6)
        self.P = P = mp.matrix([[u[i], v[i]] for i in range(3)])
        self.omega = om = [mp.mpf(1)/2, mp.mpf(1)/6, mp.mpf(1)/3]
        self.r = r = mp.matrix([mp.sqrt(x) for x in om])
        self.rf, self.rc, self.rs, self.rsc = map(mp.mpf, ['.4','.12','.3','.2'])
        self.Rf = self.rf*(mp.eye(3)-w*w.T)+self.rc*w*w.T
        self.Rs = self.rs*r*r.T+self.rsc*(mp.eye(3)-r*r.T)
        self.gf2 = (1+self.rf)**-2
        self.gs2 = (1+self.rs)**-2
        self.k = 2*self.rc/(1+self.rc)
        self.kap = 1/mp.sqrt(6)
        self.J = 9*2**(-mp.mpf(2)/3)*self.k**(mp.mpf(1)/3)*self.kap**(-mp.mpf(4)/3)
        self.Vs, self.Vf = mp.mpf('.7'), mp.mpf('.2')
        S = mp.fsum(x**(mp.mpf(1)/5) for x in om)
        self.alpha = [x**(mp.mpf(1)/5)/S for x in om]
        self.D0 = self.Vs*S**5
        self.dirs = [mp.diag([0,0,3]), mp.diag([mp.sqrt(6)/2,-mp.sqrt(6)/2,0]), mp.diag([1,1,-2])]

    def budgets(self,a,b,c):
        return [1+c+mp.sqrt(6)*b/2,1+c-mp.sqrt(6)*b/2,1+3*a-2*c]

    def constraints(self,a,b,c,delta,n=None,derivatives=False):
        K=mp.diag(self.budgets(a,b,c))
        Rf,Rs=self.Rf,self.Rs
        if n is not None:
            Rf=Rf+mp.diag([self.Vf/x**6 for x in n])
            Rs=Rs+mp.diag([self.Vs/x**4 for x in n])
        Gf=(mp.eye(3)+Rf*K)**-1*self.P
        Gs=(mp.eye(3)+Rs*K)**-1*self.r
        F=(self.P.T*K*Gf-mp.eye(2)/(1+self.rf))/self.gf2
        S=((self.r.T*K*Gs)[0]-(1+delta)/(1+(1+delta)*self.rs))/self.gs2
        if derivatives:
            return F,S,[Gf.T*H*Gf/self.gf2 for H in self.dirs],[(Gs.T*H*Gs)[0]/self.gs2 for H in self.dirs]
        return F,S


def test_joint_recovery_and_slack_sextic():
    with mp.workdps(65):
        m=Effective()
        for ell in (0, -m.D0/2, m.D0):
            target=m.J*(ell+m.D0)**(mp.mpf(4)/3)
            errs=[]
            for N in map(mp.mpf,[4096,65536,1048576]):
                n=[x*N for x in m.alpha]
                B=(ell+m.D0)/m.kap
                b=B*N**-4+100000*N**(-mp.mpf(16)/3)
                c=(B*B/(2*m.k))**(mp.mpf(1)/3)*N**(-mp.mpf(8)/3)
                a=m.k*c*c+b*b/c+mp.mpf('3')*N**(-mp.mpf(16)/3)
                F,S=m.constraints(a,b,c,ell*N**-4,n)
                assert F[1,1]>0 and F[0,0]-F[0,1]**2/F[1,1]>0 and S>0
                scaled=3*a*N**(mp.mpf(16)/3)
                errs.append(abs(scaled-(target+mp.mpf('9')))/target)
            assert errs[-1]<errs[0] and errs[-1]<mp.mpf('.002')
        N=mp.mpf(2000);n=[N/3]*3
        bs=1/(1-m.Vf*n[0]**-6)
        ell=-2*m.Vs*81
        F,S=m.constraints(bs-1,0,bs-1,ell*N**-4,n)
        assert mp.norm(F)<mp.mpf('1e-60') and S>0
        assert abs(3*(bs-1)*N**6/(m.Vf*3**7)-1)<mp.mpf('1e-14')


def test_continuous_detuning_dual_scaling():
    with mp.workdps(75):
        m=Effective();errors=[]
        B0=1/m.kap;C0=(B0**2/(2*m.k))**(mp.mpf(1)/3);A0=m.J/3
        for delta in map(mp.mpf,['1e-6','1e-9','1e-12']):
            aa=delta**(mp.mpf(4)/3);bb=delta;cc=delta**(mp.mpf(2)/3)
            def data(A,B,C):
                F,S,Fp,Sp=m.constraints(A*aa,B*bb,C*cc,delta,derivatives=True)
                adj=mp.matrix([[F[1,1],-F[0,1]],[-F[1,0],F[0,0]]])
                detp=[sum((adj*X)[i,i] for i in range(2)) for X in Fp]
                return F,S,detp,Sp,Fp
            def eq(A,B,C):
                F,S,p,q,_=data(A,B,C)
                return mp.det(F)/(delta**2),S/delta,(p[1]*q[2]-p[2]*q[1])/aa
            A,B,C=mp.findroot(eq,(A0,B0,C0),tol=mp.mpf('1e-48'))
            F,S,p,q,Fp=data(A,B,C)
            v=mp.matrix([1,-F[0,1]/F[1,1]]);v/=mp.norm(v)
            g=[(v.T*X*v)[0] for X in Fp]
            Y,y=mp.lu_solve(mp.matrix([[g[0],q[0]],[g[1],q[1]]]),mp.matrix([3,0]))
            assert Y>0 and y>0 and F[1,1]>0
            assert abs(Y*g[2]+y*q[2])<mp.mpf('1e-45')
            assert mp.norm(F*v)<mp.mpf('1e-45') and abs(S)<mp.mpf('1e-45')
            errors.append(abs(y/((mp.mpf(4)/3)*m.J*delta**(mp.mpf(1)/3))-1))
            assert abs(3*A/m.J-1)<mp.mpf('.1')
        assert errors[-1]<errors[0] and errors[-1]<mp.mpf('.002')


def test_stress_detuning_derivative():
    with mp.workdps(48):
        cell=Cell(16);d,_,_,g=cell.tuned(True);sigma=cell.sigma0+d
        slope=1/mp.diff(lambda s:cell.green(s,0,True),sigma)
        assert abs(slope-mp.mpf('2.45165794739680385029e-6'))<mp.mpf('1e-21')
        assert slope>0 and abs(g*g/slope-1)<mp.mpf('1e-12')
        # Independent implicit root at a perturbed uniform purchased budget.
        delta=mp.mpf('1e-5')
        d2,_,_,_=cell.tuned(True,1+delta)
        assert abs((d2-d)/delta/slope-1)<mp.mpf('1e-8')


def test_flat_compatible_ceiling():
    with mp.workdps(48):
        C,D,S=map(mp.matrix, [[10,13,8],[2,3,4],[.4,.6,.2]])
        q=mp.mpf('.7')
        def build(z):
            M=mp.matrix([[mp.fsum(D)+mp.fsum(C[i]*z[i]**2 for i in range(3)), -mp.fsum(C[i]*z[i] for i in range(3))],[-mp.fsum(C[i]*z[i] for i in range(3)),mp.fsum(C)]])
            H=mp.matrix([[mp.fsum(S)+q*q*mp.fsum(S[i]*z[i]**2 for i in range(3)),-q*q*mp.fsum(S[i]*z[i] for i in range(3))],[-q*q*mp.fsum(S[i]*z[i] for i in range(3)),q*q*mp.fsum(S)]])
            t=M[0,0]*H[1,1]+M[1,1]*H[0,0]-2*M[0,1]*H[0,1]
            m,h=mp.det(M),mp.det(H)
            v=q*q*2*m/(t+mp.sqrt(t*t-4*m*h))
            return v,M,H
        z=mp.matrix([-1,2,3]);v,M,H=build(z)
        eig=mp.eig(H**-1*M,left=False,right=False)
        assert abs(v-q*q*min(mp.re(x) for x in eig))<mp.mpf('1e-43')
        assert abs(v-build(z+mp.matrix([11,11,11]))[0])<mp.mpf('1e-43')
        w,a=mp.mpf('.8'),mp.mpf('1.1');x=mp.matrix([w,a])
        B=q**4*mp.fsum(D[i]*w*w+C[i]*(a-z[i]*w)**2 for i in range(3))
        G=q**2*mp.fsum(S[i]*(w*w+q*q*(a-z[i]*w)**2) for i in range(3))
        assert abs(B/G-q*q*(x.T*M*x)[0]/(x.T*H*x)[0])<mp.mpf('1e-43')
        assert B/G>=v


def test_compatible_full_bending_boundary_work():
    with mp.workdps(48):
        D,S,J,q,nu,width=map(mp.mpf,['3','2','.3','1','.3','1.2'])
        def rates(lam):
            p=2*q*q-lam*J*q*q/D
            c=q**4-lam*q*q*S/D-lam*J*q**4/D
            r1=mp.sqrt((p-mp.sqrt(p*p-4*c))/2);r2=mp.sqrt((p+mp.sqrt(p*p-4*c))/2)
            m=lambda r:(r*r-nu*q*q)*mp.cosh(r*width/2)
            k=-m(r1)/m(r2)
            return r1,r2,k
        def shear(lam):
            r1,r2,k=rates(lam)
            return mp.fsum(coef*r*(D*(r*r-(2-nu)*q*q)+lam*J*q*q)*mp.sinh(r*width/2) for r,coef in [(r1,1),(r2,k)])
        lam=mp.findroot(shear,(mp.mpf('1.18'),mp.mpf('1.28')))
        r1,r2,k=rates(lam)
        def f(y,j=0):
            fun=mp.cosh if j%2==0 else mp.sinh
            return r1**j*fun(r1*y)+k*r2**j*fun(r2*y)
        B=D*mp.quad(lambda y:f(y,2)**2+q**4*f(y)**2-2*nu*q*q*f(y,2)*f(y)+2*(1-nu)*q*q*f(y,1)**2,[-width/2,width/2])
        G=q*q*mp.quad(lambda y:(S+J*q*q)*f(y)**2+J*f(y,1)**2,[-width/2,width/2])
        assert abs(B/G-lam)<mp.mpf('1e-42')
        A=mp.matrix([[0,1,0,0],[0,0,1,0],[0,0,0,1],[-q**4+lam*q*q*S/D+lam*J*q**4/D,0,2*q*q-lam*J*q*q/D,0]])
        L=mp.matrix([[-nu*q*q,0,1,0],[0,-D*(2-nu)*q*q+lam*J*q*q,0,D]])
        assert abs(mp.det(mp.matrix([list(L[i,:]) for i in range(2)]+[list((L*mp.expm(width*A))[i,:]) for i in range(2)])))<mp.mpf('1e-42')
        assert lam<D*q*q/(S+J*q*q)


def test_constrained_sextic_count_allocation():
    with mp.workdps(48):
        V=mp.mpf('.5366285751159376');Vf=mp.mpf('14454.59958683557')
        w=[mp.mpf(1)/2,mp.mpf(1)/6,mp.mpf(1)/3]
        def eq(a,b,c,mu,nu):
            x=[a,b,c]
            return (*[(6*z**-7+4*mu*V*wi*z**-5-nu)/10000 for z,wi in zip(x,w)],
                    sum(x)-1,(V*sum(wi*z**-4 for z,wi in zip(x,w))-42)/40)
        sol=mp.findroot(eq,tuple(map(mp.mpf,['.35','.31','.34','50','20000'])))
        alpha=list(sol[:3]);mu=sol[3]
        assert mu>0 and min(alpha)>0
        F=Vf*sum(z**-6 for z in alpha)
        assert abs(F-mp.mpf('32000835.37770314'))<mp.mpf('1e-6')
        # Convexity gives sufficiency of the exact first-order conditions.
        S=sum(wi**(mp.mpf(1)/5) for wi in w)
        a0=[wi**(mp.mpf(1)/5)/S for wi in w]
        assert Vf*3**7<F<Vf*sum(z**-6 for z in a0)
