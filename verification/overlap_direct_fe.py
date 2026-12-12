"""Independent real-space tensor-product FE assembly and contact search.

No Fourier reduction, Green tensor, sector solver, or supplied active sites.
The inverse run tracks individual prescribed common-wave orientations.
"""
import json
import numpy as np
from numpy.polynomial.legendre import leggauss
from scipy import sparse as sp
from scipy.sparse.linalg import splu
from scipy.optimize import minimize
from verification.overlap_field import B,L,T,D,NU,Q
from verification.overlap_run import OUT,closed


def spline(x,n,der=0):
    x=np.atleast_1d(x)
    s=(x%L)*n/L
    i=np.floor(s).astype(int)
    u=s-i
    if der==0: v=[(1-u)**3,4-6*u**2+3*u**3,1+3*u+3*u**2-3*u**3,u**3]
    elif der==1: v=[-3*(1-u)**2,-12*u+9*u*u,3+6*u-9*u*u,3*u*u]
    else: v=[6-6*u,-12+18*u,6-18*u,6*u]
    return sp.coo_matrix((np.array(v).T.ravel()*(n/L)**der/6,
               (np.repeat(np.arange(len(x)),4),((i[:,None]+np.arange(-1,3))%n).ravel())),shape=(len(x),n)).tocsr()


def transverse(y,ne,der=0):
    y=np.atleast_1d(y)
    h=B/ne
    i=np.clip(np.floor(y/h).astype(int),0,ne-1)
    s=y/h-i
    if der==0: v=[1-3*s*s+2*s**3,h*s*(1-s)**2,s*s*(3-2*s),h*s*s*(s-1)]
    elif der==1: v=[6*s*(s-1)/h,1-4*s+3*s*s,6*s*(1-s)/h,3*s*s-2*s]
    else: v=[(12*s-6)/h**2,(6*s-4)/h,(6-12*s)/h**2,(6*s-2)/h]
    return sp.coo_matrix((np.array(v).T.ravel(),(np.repeat(np.arange(len(y)),4),
                        (2*i[:,None]+np.arange(4)).ravel())),shape=(len(y),2*ne+2)).tocsr()


def grams(n,length,shape):
    z,w=leggauss(4)
    x=(np.arange(n)[:,None]+(1+z)/2).ravel()*length/n
    W=sp.diags(np.tile(w,n)*length/(2*n))
    v,d,k=[shape(x,n,i) for i in range(3)]
    return v.T@W@v,d.T@W@d,k.T@W@k,k.T@W@v


class Direct:
    def __init__(self,nx,ne,stress,N):
        self.nx,self.ne,self.o=nx,ne,20.
        mx,dx,kx,_=grams(nx,L,spline)
        my,dy,ky,cy=grams(ne,B,transverse)
        kron=sp.kron
        ks=D/L*(kron(kx,my)+kron(mx,ky)+kron(dx,2*(1-NU)*dy-NU*(cy+cy.T)))
        gs=T/L*kron(dx,my)
        self.k=sp.block_diag([ks-stress*gs]*2,format='csc')
        self.g=sp.block_diag([gs]*2,format='csc')
        if N:
            rows=[self.trace(x,y) for y in [5.,15.] for x in np.arange(N//2)*L/(N//2)]
            c=sp.vstack(rows)
            self.spring=c.T@c/(N//2)
        else:
            rr=[self.row(y) for y in [5.,15.]]
            R=sum((r.T@r for r in rr))
            # Unknown order is sheet, x, transverse.
            nd=2*ne+2
            self.spring=sp.bmat([[kron(mx/L,R[i*nd:(i+1)*nd,j*nd:(j+1)*nd])
                                  for j in range(2)] for i in range(2)],format='csc')
        # Two common affine gauges on sheet 1 and two independent wave
        # projections. The latter define phase and amplitude only.
        n=self.k.shape[0]//2
        avg=sp.csr_matrix(np.ones((1,nx))/nx)
        gauges=sp.hstack([kron(avg,transverse([0,B],ne)),sp.csr_matrix((2,n))])
        # Exact free shape sampled in the displacement and slope degrees.
        eta=np.sqrt(closed(20,5,3)['sigma0']*T/(D*Q**2))
        rates=Q*np.sqrt([1-eta,1+eta])
        v=rates*(rates**2-(2-NU)*Q**2)*np.sinh(rates*B/2)
        coeff=np.array([1,-v[0]/v[1]])
        y=np.linspace(-B/2,B/2,ne+1)
        shape=np.column_stack((np.cosh(y[:,None]*rates)@coeff,np.sinh(y[:,None]*rates)@(coeff*rates))).ravel()
        wave=np.arange(nx)*2*np.pi/nx
        ref=np.array([np.tile(np.kron(z,shape),2) for z in (np.cos(wave),np.sin(wave))])
        ref/=np.sqrt(np.sum((self.g@ref.T).T*ref,axis=1))[:,None]
        self.constraints=sp.vstack([gauges,sp.csr_matrix((self.g@ref.T).T)],format='csc')
        xs=np.arange(4*nx)*L/(4*nx)
        ys=np.linspace(0,self.o,17)
        self.xx,self.yy=xs,ys
        self.search=sp.vstack([self.trace(xs,y) for y in ys],format='csr')
        z,w=leggauss(4)
        self.xquad=[spline((np.arange(nx)[:,None]+(1+z)/2).ravel()*L/nx,nx,j) for j in range(3)]
        self.yquad=[transverse((np.arange(ne)[:,None]+(1+z)/2).ravel()*B/ne,ne,j) for j in range(3)]
        self.quadw=np.outer(np.tile(w,nx)/(2*nx),np.tile(w,ne)*B/(2*ne))
        self.stress=stress


    def row(self,y):
        return sp.hstack([transverse(self.o-y,self.ne),-transverse(y,self.ne)],format='csr')

    def trace(self,x,y):
        a=spline(x,self.nx)
        return sp.hstack([sp.kron(a,transverse(self.o-y,self.ne)),
                          -sp.kron(a,transverse(y,self.ne))],format='csr')

    def solve(self,lam,angle):
        A=self.k+lam*self.spring
        C=self.constraints
        K=sp.bmat([[A,C.T],[C,None]],format='csc')
        lu=splu(K)
        n=A.shape[0]
        rhs=np.zeros(n+4)
        rhs[-2:]=[np.cos(angle),np.sin(angle)]
        free=lu.solve(rhs)
        sol=free.copy()
        active=[]; loads=[]
        iterations=0
        for iterations in range(18):
            gap=(self.search@sol[:n]).reshape(len(self.yy),len(self.xx))
            iy,ix=np.unravel_index(gap.argmin(),gap.shape)
            start=[self.xx[ix],self.yy[iy]]
            def value(xy):
                return float((self.trace(xy[0],xy[1])@sol[:n])[0])
            res=minimize(value,start,method='Nelder-Mead',bounds=[(start[0]-L/self.nx,start[0]+L/self.nx),(0,self.o)],
                         options={'xatol':1e-8,'fatol':1e-13})
            pt=res.x
            if res.fun>=-2e-8: break
            active.append(pt)
            while True:
                rows=sp.vstack([self.trace(*p) for p in active],format='csr')
                pad=np.vstack((rows.T.toarray(),np.zeros((4,len(active)))))
                H=lu.solve(pad)
                loads=np.linalg.solve(rows@H[:n],-rows@free[:n])
                if loads.min()>=0: break
                active.pop(int(loads.argmin()))
            sol=free+H@loads
        if res.fun < -2e-8 or len(active)==0: raise ValueError('inactive or unconverged surface solve')
        # From KKT, constrained target energy is minus gauge/amplitude work.
        reaction_energy=-rhs[-4:]@sol[-4:]
        Trow=sol[:n]@(self.spring@sol[:n])
        energy=lam*Trow
        X,Y=self.xquad,self.yquad
        for u in sol[:n].reshape(2,self.nx,-1):
            wx=X[1]@u@Y[0].T
            xx=X[2]@u@Y[0].T
            yy=X[0]@u@Y[2].T
            xy=X[1]@u@Y[1].T
            density=D*(xx**2+yy**2+2*NU*xx*yy+2*(1-NU)*xy**2)-self.stress*T*wx**2
            energy+=np.sum(self.quadw*density,dtype=np.longdouble)
        energy=float(energy)
        equilibrium=A@sol[:n]+C.T@sol[-4:]-rows.T@loads
        return energy,Trow,dict(iterations=iterations,contact_points=np.array(active).tolist(),
                  pressure_per_length=np.asarray(loads).tolist(),minimum_searched_gap=res.fun,
                  reaction_minus_work=reaction_energy-energy,residual_inf=max(abs(equilibrium)),complementarity=abs(loads@(rows@sol[:n])))

def run():
    out=[]
    d=3e-5
    target=closed(20,5,4)['sigma0']+d
    for nx,ne in [(64,30),(128,30)]:
        for N in [0,16,32]:
            case=Direct(nx,ne,target,N)
            for theta in ([0.] if N==0 else [0.,2*np.pi/N]):
                density=6e-4
                for i in range(6):
                    energy,work,diag=case.solve(density,theta)
                    if abs(energy)<5e-13: break
                    density-=energy/work
                else: raise ValueError('fixed-phase inverse did not converge')
                out.append(dict(nx=nx,ne=ne,N=N,phase=theta,K=2*L*density,
                                target_energy=energy,**diag))
                print(nx,ne,N,theta,2*L*density,flush=True)
    OUT.mkdir(exist_ok=True)
    # Compare after the direct solve, on the identical spline/Hermite mesh.
    from verification.overlap_field import Axis,Sheet,Field,grid
    from verification.overlap_cone import Cone
    for v in out:
        ax=Axis(v['nx']//2,True)
        sh=Sheet(20,5,B/v['ne'])
        fld=Field(sh,ax,target-sh.free(ax.symbol[:,1])[0])
        c=Cone(fld,None if v['N']==0 else grid(v['N']//2,v['N']//2))
        from scipy.optimize import brentq
        center=v['phase']/Q
        direction=np.array([np.cos(v['phase']),np.sin(v['phase'])])
        def cond(lam):
            c.set_density(lam)
            _,H=c.face(np.array([center]))
            return direction@H[0]@direction
        val=2*L*brentq(cond,.0005,.0008,xtol=1e-15)
        v['condensed_fixed_phase']=val
        v['relative_difference']=(v['K']-val)/val
    (OUT/'direct.json').write_text(json.dumps(out,indent=2,default=float)+'\n')
if __name__=='__main__': run()
