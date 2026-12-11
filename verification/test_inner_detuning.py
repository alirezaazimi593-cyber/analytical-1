"""Small checks of the inner boundary, oscillatory alias and compatible transfer."""
import math
import pytest
mp = pytest.importorskip('mpmath')
from test_fractional_detuning import Effective


def test_inner_boundary_effective_recovery():
    with mp.workdps(90):
        m=Effective()
        Fstar=m.Vf*sum(x**-6 for x in m.alpha)
        for h in map(mp.mpf, ['-2','0','2']):
            eps=mp.mpf('.01')
            B=(max(h,0)+eps)/m.kap
            C=(B*B/(2*m.k))**(mp.mpf(1)/3)
            A=Fstar/3+m.k*C*C+B*B/C+eps
            for N in map(mp.mpf,[10**6,10**8]):
                delta=-m.D0*N**-4+h*N**(-mp.mpf(9)/2)
                a,b,c=A*N**-6,B*N**(-mp.mpf(9)/2),C*N**-3
                F,S=m.constraints(a,b,c,delta,[x*N for x in m.alpha])
                assert F[1,1]>0 and F[0,0]-F[0,1]**2/F[1,1]>0 and S>0
                assert abs(3*a*N**6-(Fstar+m.J*(max(h,0)+eps)**(mp.mpf(4)/3)+3*eps))<mp.mpf('1e-75')


def test_shifted_oscillatory_alias_and_residues():
    np=pytest.importorskip('numpy')
    theta=2*np.pi/250; k=np.arange(1.,2001.)
    p=np.sum(np.cos(theta*np.arange(250)[:,None]*k-5*np.pi/4)/k**4.5,axis=1)
    assert np.argmin(p)==28 and p[0]<0
    assert abs(p[28]+1.03248882479009)<1e-11
    # Directly sum the shifted model symbol, subtract the NONOSCILLATING
    # finite truncated sum to avoid cancellation and the finite tail bias.
    for n in (2528,25028,250028):
        a,b=k*n+1,k*n-1
        actual=np.sum((n/a)**4.5*np.cos(theta*a-5*np.pi/4)+(n/b)**4.5*np.cos(theta*b-5*np.pi/4))
        assert abs(actual-2*np.cos(theta)*p[28])<20/n
    # Analytic tail bound for the residue series (not interval arithmetic).
    tail=2000**(-3.5)/3.5
    assert np.sort(p)[1]-np.min(p)>2*tail+1e-10


def compatible_data():
    E,t,nu=map(mp.mpf,['200000','1.5','.3'])
    C=2*E*t/(1-nu**2);mu=2*E*t/(2*(1+nu));D=2*E*t**3/(12*(1-nu**2))+C*mp.mpf('.75')**2
    z=[mp.mpf('-.75'),mp.mpf('.75')]
    S=[t*mp.mpf('1.604218396814'),t*mp.mpf('1.493835473731')]
    S0=sum(S);S1=sum(s*x for s,x in zip(S,z));S2=sum(s*x*x for s,x in zip(S,z))
    return C,mu,D,nu,S0,S1,S2,2*mp.pi/1000,mp.mpf(150)


def hamiltonian(data,lam):
    C,mu,D,nu,S0,S1,S2,q,b=data
    A=mp.zeros(4); A[0,1]=1;A[1,0]=nu*q*q;A[2,3]=-q;A[3,2]=nu*q
    K=mp.diag([0,1/D,1/mu,1/C])
    V=mp.diag([D*(1-nu**2)*q**4-lam*q*q*(S0+S2*q*q),
               (2*D*(1-nu)-lam*S2)*q*q,(C*(1-nu**2)-lam*S0)*q*q,-lam*S0*q*q])
    V[0,2]=V[2,0]=lam*S1*q**3
    V[1,3]=V[3,1]=lam*S1*q*q
    H=mp.zeros(8);H[:4,:4]=A;H[:4,4:]=K;H[4:,:4]=V;H[4:,4:]=-A.T
    return H


def test_unequal_centroid_transfer_and_rayleigh():
    with mp.workdps(45):
        data=compatible_data();C,mu,D,nu,S0,S1,S2,q,b=data
        def block(lam):return mp.expm(b*hamiltonian(data,lam))[4:,:4]
        lam=mp.findroot(lambda x:mp.det(block(x)),(mp.mpf('3.8'),mp.mpf('4.2')))
        assert 3.8<lam<4.2
        B=block(lam)
        # Obtain a nonzero null vector by setting w(0)=1 and solving the
        # remaining three rows. Check all four traction residuals independently.
        x=mp.matrix([1,0,0,0]);x[1:]=mp.lu_solve(B[1:,1:],-B[1:,0])
        assert mp.norm(B*x)<mp.mpf('1e-32')
        z=mp.matrix(list(x)+[0]*4); H=hamiltonian(data,lam)
        # Integrate the actual displacement and derivative work using Gauss
        # quadrature on the full width. No assumed transverse trial mode.
        from scipy.special import roots_legendre
        nodes,weights=roots_legendre(24);elastic=mp.mpf(0);geo=mp.mpf(0)
        for node,weight in zip(nodes,weights):
            state=mp.expm(H*b*(1+mp.mpf(float(node)))/2)*z
            w,th,u,v=state[:4];dw,ddw,du,dv=(H*state)[:4]
            B0=D*((ddw-nu*q*q*w)**2+(1-nu**2)*q**4*w*w+2*(1-nu)*q*q*th*th)+C*(q*q*u*u+dv*dv-2*nu*q*u*dv)+mu*(du+q*v)**2
            G0=q*q*(S0*(w*w+u*u+v*v)-2*S1*(q*w*u+th*v)+S2*(q*q*w*w+th*th))
            elastic+=mp.mpf(float(weight))*B0;geo+=mp.mpf(float(weight))*G0
        assert abs(elastic/geo-lam)<mp.mpf('1e-12')
        # Independent tail and codimension-one screens at a safe upper 4.21.
        L=mp.mpf('4.21');g=min(C*(1-nu),mu)/mp.mpf('18.2')-L*S0
        a=D*(1-nu**2)-L*S2-L**2*S1**2/g
        c=2*D*(1-nu)-L*S2-L**2*S1**2/g
        assert g>0 and c>0 and a*(2*q)**2>L*S0
        assert a*q*q-L*S0+c*(mp.pi/b)**2>0
        print('compatible first root',mp.nstr(lam,18))


def test_fold_work_conjugacy():
    with mp.workdps(40):
        q=mp.mpf('.3');theta=mp.mpf('.7');z1,z2=mp.mpf('.5'),mp.mpf('-.4')
        def shift(z):
            S=mp.eye(4);S[2,0]=-z*q;S[3,1]=-z;return S
        # x=(w,theta,u,v). Local-to-global transverse vectors rotate.
        R=mp.eye(4);R[0,0]=R[3,3]=mp.cos(theta);R[0,3]=-mp.sin(theta);R[3,0]=mp.sin(theta)
        J=shift(z2)**-1*R*shift(z1)
        x=mp.matrix([1,2,3,4]);f=mp.matrix([5,6,7,8]);xp=J*x;fp=J.T**-1*f
        assert abs((xp.T*fp-x.T*f)[0])<mp.mpf('1e-35')
        assert mp.norm(shift(z2)*xp-R*shift(z1)*x)<mp.mpf('1e-35')


def test_shifted_lap_compatible_full_domain():
    with mp.workdps(48):
        E,t,nu=map(mp.mpf,['200000','1.5','.3']);q=2*mp.pi/1000
        C=E*t/(1-nu**2);mu=E*t/(2*(1+nu));D=E*t**3/(12*(1-nu**2))
        single=(C,mu,D,nu,t,0,0,q,mp.mpf(130))
        lap=(2*C,2*mu,8*D,nu,2*t,0,2*t*(t/2)**2,q,mp.mpf(20))
        S=mp.eye(4);S[2,0]=-(t/2)*q;S[3,1]=-t/2
        J=mp.zeros(8);J[:4,:4]=S;J[4:,4:]=S.T**-1
        def transfers(sigma):
            return [mp.expm(d[-1]*hamiltonian(d,sigma)) for d in (single,lap,single)]
        def block(sigma):
            a,b,c=transfers(sigma);return (c*J*b*J*a)[4:,:4]
        sigma=mp.findroot(lambda s:mp.det(block(s)),(mp.mpf('2.7'),mp.mpf('2.8')))
        assert abs(sigma-mp.mpf('2.7635332369187'))<mp.mpf('1e-12')
        B=block(sigma);x=mp.matrix([1,0,0,0]);x[1:]=mp.lu_solve(B[1:,1:],-B[1:,0])
        assert mp.norm(B*x)<mp.mpf('1e-35')
        state=mp.matrix(list(x)+[0]*4)
        from scipy.special import roots_legendre
        nodes,weights=roots_legendre(24);elastic=mp.mpf(0);geo=mp.mpf(0)
        for i,data in enumerate((single,lap,single)):
            Cj,muj,Dj,_,S0,S1,S2,_,b=data;H=hamiltonian(data,sigma)
            for node,weight in zip(nodes,weights):
                X=mp.expm(H*b*(1+mp.mpf(float(node)))/2)*state
                w,th,u,v=X[:4];dw,ddw,du,dv=(H*X)[:4]
                fac=b/2*mp.mpf(float(weight))
                elastic+=fac*(Dj*((ddw-nu*q*q*w)**2+(1-nu**2)*q**4*w*w+2*(1-nu)*q*q*th*th)+Cj*(q*q*u*u+dv*dv-2*nu*q*u*dv)+muj*(du+q*v)**2)
                geo+=fac*q*q*(S0*(w*w+u*u+v*v)+S2*(q*q*w*w+th*th))
            state=mp.expm(H*b)*state
            if i<2: state=J*state
        assert mp.norm(state[4:])<mp.mpf('1e-33')
        assert abs(elastic/geo-sigma)<mp.mpf('1e-12')
        # Isolate the first nonzero harmonic and transverse level, using
        # energy bounds before applying junction constraints.
        target=mp.mpf('2.8');amin=mp.inf;cmin=mp.inf
        for Cj,muj,Dj,_,S0,S1,S2,_,b in (single,lap):
            Jb=1+(q*b)**2+mp.mpf('1.2')+12/(q*b)**2
            assert min(Cj*(1-nu),muj)/max(Jb,mp.mpf('18.2'))>target*S0
            a=Dj*(1-nu**2)-target*S2;c=2*Dj*(1-nu)-target*S2
            assert a*(2*q)**2>target*S0 and c>0
            amin=min(amin,a);cmin=min(cmin,c)
        assert amin*q*q-target*2*t+cmin*(mp.pi/280)**2>0
        print('shifted lap first compatible root',mp.nstr(sigma,22))
