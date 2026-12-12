"""Independent conforming Hermite-Fourier finite-strip check (not interval FE).
No Green function, previous budget, or asymptotic coefficient is input.
"""
import argparse
import numpy as np
from scipy.sparse import coo_matrix, bmat, csc_matrix
from scipy.sparse.linalg import splu
from scipy.linalg import eigh, cho_factor, cho_solve
from scipy.optimize import brentq
from numpy.polynomial.legendre import leggauss

E,t,nu,b,o,L,eps=200000.,1.5,.3,150.,20.,1000.,5.
D=E*t**3/(12*(1-nu**2)); q=2*np.pi/L

def mode():
    def rates(eta):
        r=q*np.sqrt(1-eta); s=q*np.sqrt(1+eta)
        a=(eta+nu-1)*np.cosh(r*b/2)/((1+eta-nu)*np.cosh(s*b/2))
        return r,s,a
    def shear(eta):
        r,s,a=rates(eta)
        return r*(r*r-(2-nu)*q*q)*np.sinh(r*b/2)+a*s*(s*s-(2-nu)*q*q)*np.sinh(s*b/2)
    eta=brentq(shear,.95,.999,xtol=5e-15);r,s,a=rates(eta)
    x,w=leggauss(20); norm=np.sqrt(t*q*q*b/2*np.dot(w,(np.cosh(r*x*b/2)+a*np.cosh(s*x*b/2))**2))
    def phi(y):return (np.cosh(r*(y-b/2))+a*np.cosh(s*(y-b/2)))/norm
    def dphi(y):return (r*np.sinh(r*(y-b/2))+a*s*np.sinh(s*(y-b/2)))/norm
    return D*q*q*eta**2/t,phi,dphi

sigma0,phi,dphi=mode(); Delta0=phi(150)-phi(130); De=phi(145)-phi(135); cb=-De/2

class Strip:
    def __init__(self,ne):
        self.ne=ne;self.h=h=b/ne;self.nd=nd=2*(ne+1)
        x,w=leggauss(6);x=(x+1)/2;w=w/2
        P=np.array([1-3*x*x+2*x**3,x-2*x*x+x**3,3*x*x-2*x**3,-x*x+x**3]).T
        P1=np.array([-6*x+6*x*x,1-4*x+3*x*x,6*x-6*x*x,-2*x+3*x*x]).T/h
        P2=np.array([-6+12*x,-4+6*x,6-12*x,-2+6*x]).T/h**2
        ix=2*np.arange(ne)[:,None]+np.arange(4);self.ix=ix
        row=np.repeat(ix,4,axis=1).ravel();col=np.tile(ix,(1,4)).ravel()
        def mat(a):return coo_matrix((np.tile(a.ravel(),ne),(row,col)),shape=(nd,nd)).tocsc()
        self.M=mat(h*P.T@(w[:,None]*P));self.K1=mat(h*P1.T@(w[:,None]*P1));self.K2=mat(h*P2.T@(w[:,None]*P2));self.C=mat(h*(P2.T@(w[:,None]*P)+P.T@(w[:,None]*P2)))
        self.P,self.P1,self.P2,self.w=P,P1,P2,w
        self.obs=np.zeros((nd,4))
        for j,y in enumerate((130,135,145,150)):
            n=round(y/h);assert abs(n*h-y)<1e-9;self.obs[2*n,j]=1
        # Enrich the fundamental by the exact free field; retain the entire
        # Hermite complement subject to G-orthogonality, not a pole subtraction.
        g=np.zeros(nd)
        for j,ids in enumerate(ix):g[ids]+=h*P.T@(w*phi(h*(j+x)))
        self.g=g/np.linalg.norm(g)
        self.init_curvature(x,w)
    def init_curvature(self,x,w):
        # Dimensionless y/b, independent elementwise linear curvature.
        # Same C1 cubic space, but no cancellation of large assembled
        # nodal stiffness entries in soft long-wave directions.
        h=1/self.ne; left=h*np.arange(self.ne); root=np.sqrt(h)
        def basis(y):
            X=y[:,None]-left; Z=np.clip(X,0,h); R=np.maximum(X-h,0)
            V=np.zeros((len(y),self.nd)); W=V.copy(); H=V.copy()
            V[:,0]=1;V[:,1]=y;W[:,1]=1
            V[:,2::2]=(Z*Z/2+h*R)/root
            V[:,3::2]=np.sqrt(3)/root*(Z**3/(3*h)-Z*Z/2)
            W[:,2::2]=Z/root;W[:,3::2]=np.sqrt(3)/root*(Z*Z/h-Z)
            active=(X>0)&(X<h)
            H[:,2::2]=active/root;H[:,3::2]=active*np.sqrt(3)/root*(2*Z/h-1)
            return V,W,H
        y=(np.arange(self.ne)[:,None]+x).ravel()*h
        V,W,H=basis(y); ww=np.tile(w*h,self.ne)
        self.V=V;self.W=W;self.H=H;self.ww=ww
        self.mass=V.T@(ww[:,None]*V)
        self.cg=V.T@(ww*phi(b*y));self.T=np.empty((self.nd,self.nd))
        X,Y,_=basis(np.linspace(0,1,self.ne+1));self.T[::2]=X;self.T[1::2]=h*Y
        self.cobs=self.T.T@self.obs; self.cache={}
    def cform(self,m,sigma):
        k=m*q*b; V,W,H,ww=self.V,self.W,self.H,self.ww
        U=H-nu*k*k*V
        return D/b**3*(U.T@(ww[:,None]*U)+2*(1-nu)*k*k*(W.T@(ww[:,None]*W))+(1-nu**2)*k**4*self.mass)-sigma*t*(m*q)**2*b*self.mass
    def free_eigenvalue(self):
        B=self.cform(1,0.)
        return 1/float(eigh(t*q*q*b*self.mass,B,subset_by_index=[self.nd-1,self.nd-1],eigvals_only=True)[0])
    def low_response(self,m,sigma):
        key=(m,sigma)
        if key not in self.cache:
            A=self.cform(m,sigma);C=self.cobs
            if m==1:
                # Eliminate the constant to impose integral(phi*f)=0.
                Z=np.vstack((-self.cg[1:]/self.cg[0],np.eye(self.nd-1)))
                X=Z@cho_solve(cho_factor(Z.T@A@Z),Z.T@C)
            else:X=cho_solve(cho_factor(A),C)
            self.cache[key]=self.T@X
        return self.cache[key]
    def energy(self,v,m,sigma):
        k=m*q; a=v[self.ix];w=a@self.P.T;wy=a@self.P1.T;wyy=a@self.P2.T
        B=D*((wyy-nu*k*k*w)**2+2*(1-nu)*k*k*wy**2+(1-nu**2)*k**4*w**2)
        return self.h*np.sum((B-sigma*t*k*k*w*w)*self.w)
    def factor(self,m,sigma):
        k=m*q; A=D*(self.K2+2*(1-nu)*k*k*self.K1-nu*k*k*self.C+k**4*self.M)-sigma*t*k*k*self.M
        if m==1:
            g=csc_matrix(self.g[:,None]); A=bmat([[A,g],[g.T,None]],format='csc')
        return splu(A)
    def solve(self,m,sigma,p):
        if m<=8:return self.low_response(m,sigma)@p
        rhs=self.obs@p
        if m==1:rhs=np.r_[rhs,0.]
        return self.factor(m,sigma).solve(rhs)[:self.nd]
    def compliance(self,m,sigma):
        if m<=8:return self.obs.T@self.low_response(m,sigma)
        rhs=self.obs if m!=1 else np.vstack((self.obs,np.zeros((1,4))))
        R=self.obs.T@self.factor(m,sigma).solve(rhs)[:self.nd]
        return R
    def sup(self,v):
        # Bezier convex-hull bound for a piecewise cubic and its derivative.
        a=v[self.ix]; p=np.column_stack((a[:,0],a[:,0]+a[:,1]/3,a[:,2]-a[:,3]/3,a[:,2]))
        p=p[round(130/self.h):];return np.max(np.abs(p)),3/self.h*np.max(np.abs(np.diff(p,axis=1)))

class Data:
    def __init__(self,ne,M,d):
        self.strip=Strip(ne);self.M=M;self.d=d;self.sig=sigma0+d
        self.m=np.arange(-M,M+1); self.m=self.m[self.m!=0]
        self.c=np.array([[0,1,(-1.)**m,0] for m in self.m]);self.h=np.array([[1,0,0,(-1.)**m] for m in self.m])
        self.cc=np.empty(2*M);self.hh=self.cc.copy();self.hc=self.cc.copy();self.rec=0.
        for m in range(1,M+1):
            R=self.strip.compliance(m,self.sig);self.rec=max(self.rec,np.max(np.abs(R-R.T))/max(np.max(np.abs(R)),1e-300))
            i=M+m-1;j=M-m;c=self.c[i];h=self.h[i]
            self.cc[[i,j]]=c@R@c;self.hh[[i,j]]=h@R@h;self.hc[[i,j]]=h@R@c
        self.R0=(o*eps**2-4*eps**3/3)/D
        assert min(self.cc)>0 and min(self.hh)>0
    def solve(self,n=None,phase=0.,field=False,export=False):
        m=self.m; M=self.M
        if n is None:
            r=np.arange(len(m)); z=-1; l=np.zeros(len(m),int);nr=len(m)
        else:
            assert n%2==0 and n>=4
            r=(m+n//2)%n; z=n//2; l=(m-(r-z))//n;nr=n
        phasefac=np.exp(1j*l*phase)
        Z=np.bincount(r,weights=self.cc,minlength=nr)
        H=np.bincount(r,weights=(self.hc*phasefac).real,minlength=nr)+1j*np.bincount(r,weights=(self.hc*phasefac).imag,minlength=nr)
        i1=r[M];im1=r[M-1]; assert i1!=im1 and i1!=z
        def energy(Lam,details=False):
            den=1+Lam*Z
            Eu=-self.d+4*Lam*cb**2/den[i1]
            gu=-Delta0-2*Lam*cb*H[i1].real/den[i1]
            S=1/Lam+self.R0+self.hh.sum()-np.sum(Lam*abs(H)**2/den)
            if z>=0:S+=Z[z]-2*H[z].real+Lam*abs(H[z])**2/den[z]
            p=max(-gu,0)/S
            return (Eu+2*p*p*S,p,den) if details else Eu+2*p*p*S
        Lam=brentq(energy,self.d/(100*(2*Delta0**2+De**2)),self.d*100/(2*Delta0**2+De**2),xtol=1e-20,rtol=1e-14)
        if not field:return 2*L*Lam
        # Finite-strip trial at the symmetric phase, tested below the computed
        # root so the energy sign is strict. No exact-contact pressure assumed.
        Lam*=1-1e-10
        energy0,p,den=energy(Lam,True)
        C=p*H;C[i1]+=cb;C[im1]+=cb; tr=Lam*C/den
        tm=tr[r]*phasefac.conj()
        if z>=0:tm[r==z]=p*phasefac[r==z].conj()
        assert np.max(np.abs(tm.imag))<1e-12
        # balanced zero harmonic: moment triangle from h0-c0. Set w=w'=0
        # to left of overlap, integrate twice (exact piecewise cubic).
        y=np.arange(self.strip.ne+1)*self.strip.h
        def plus(a):return np.maximum(y-a,0.)
        w0=p/(6*D)*(plus(130)**3-plus(135)**3-plus(145)**3+plus(150)**3)
        v0=p/(2*D)*(plus(130)**2-plus(135)**2-plus(145)**2+plus(150)**2)
        v=np.column_stack((w0,v0*self.strip.h)).ravel(); vbound,dbound=self.strip.sup(v)
        val=2*vbound; der=2*dbound;curv=0.; edge0=float(np.array([1,0,0,1])@self.strip.obs.T@v)
        direct=2*self.strip.energy(v,0,self.sig)
        fields=[v.copy()] if export else None
        edges=edge0
        rowzero=float(np.array([0,1,1,0])@self.strip.obs.T@v)
        rowcoeff=[]
        for mm in range(1,M+1):
            i=M+mm-1; load=p*self.h[i]-tm[i].real*self.c[i]
            v=self.strip.solve(mm,self.sig,load); obs=self.strip.obs.T@v
            if export:fields.append(v.copy())
            vv,dd=self.strip.sup(v);val+=4*vv;der+=4*dd
            edge=self.h[i]@obs;edges+=2*edge;curv+=2*mm*mm*abs(edge)
            direct+=4*self.strip.energy(v,mm,self.sig)
            rowcoeff.append(self.c[i]@obs+(cb if mm==1 else 0))
        # Restore affine opening so the adverse edge at x=0 is at zero.
        a=Delta0-edges; rowmean=a+rowzero
        # Direct spring energy, independent of the Schur energy evaluation.
        if n is None: spring=2*Lam*(rowmean**2+2*np.dot(rowcoeff,rowcoeff))
        else:
            theta=(2*np.pi*np.arange(n)+phase)/n
            samples=rowmean+2*np.cos(theta[:,None]*np.arange(1,M+1))@rowcoeff
            spring=2*Lam*np.mean(samples**2)
        full=-self.d+direct+spring
        # Full-overlap contact test for the finite Fourier polynomial:
        # where |cos|<=1/2, base gap is positive. Else slope has base sign.
        # On adverse edge, 1-cos(m theta)<=m²(1-cos theta).
        margins=(Delta0/2-(abs(a-Delta0)+val),dphi(130)-der,Delta0-curv)
        return (Lam,fields) if export else (2*L*Lam,full,energy0,margins)

if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('--ne',type=int,default=240);ap.add_argument('--M',type=int,default=256);ap.add_argument('--d',type=float,default=1e-6);ap.add_argument('--counts',nargs='*',type=int,default=[8,16,32,64,128]);a=ap.parse_args()
    if any(N<8 or N%4 for N in a.counts): ap.error('aligned trial count must be a multiple of four, at least eight')
    d=Data(a.ne,a.M,a.d); print('ne M d sigma0 FE_free reciprocity',a.ne,a.M,a.d,sigma0,d.strip.free_eigenvalue(),d.rec,flush=True)
    k=d.solve();trial=d.solve(field=True); assert trial[1]<0 and min(trial[3])>0
    print('continuous relaxed',format(k,'.17g'),'trial',trial,flush=True)
    for N in a.counts:
        n=N//2; vals=[d.solve(n,phase) for phase in (0.,np.pi)];phase=(0.,np.pi)[int(vals[1]>vals[0])];K=max(vals)
        # Compare with the other phases numerically (not a global certificate).
        phases=np.linspace(0,np.pi,33);maxsample=max(d.solve(n,x) for x in phases)
        trial=d.solve(n,phase,True);assert trial[1]<0 and min(trial[3])>0
        print('N',N,'K',format(K,'.17g'),'excess',format(K-k,'.12g'),'phase',phase,'sample_max',format(maxsample,'.17g'),'trial',trial,flush=True)
