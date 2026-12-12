"""Target-stress inverse bounds by complementary elimination and sector coverage."""
import numpy as np
from scipy.linalg import solve, lu_factor, lu_solve
from verification.overlap_field import L,Q,grid

def waves(axis, x):
    v=axis.basis(x)[1]
    return np.column_stack((v.real,v.imag))


def sector_min(mats, theta, half):
    def energy(a):
        cs=np.column_stack((np.cos(a),np.sin(a)))
        return np.einsum('ti,tij,tj->t',cs,mats,cs)
    amin=.5*np.arctan2(2*mats[:,0,1],mats[:,0,0]-mats[:,1,1])+np.pi/2
    diff=(amin-theta+np.pi/2)%np.pi-np.pi/2
    value=np.minimum(energy(theta-half),energy(theta+half))
    return np.where(abs(diff)<=half,np.minimum(value,energy(amin)),value)


class Cone:
    def __init__(self, field, layout=None):
        self.f,self.ax,self.layout=field,field.ax,layout
        self.shape=field.free[1][field.sheet.portids]
        self.F=self.shape[::-1]-self.shape
        self.Z=np.column_stack((1-field.sheet.ports/field.sheet.o,field.sheet.ports/field.sheet.o))
        self.R=field.R.copy()
        self.R[1]+=np.outer(self.F,self.F)/(2*field.d)
        self.Ebase=-field.d*np.eye(2)
        if layout is not None:
            self.x,row,w=layout
            self.root=np.sqrt(w)
            self.row=row+1
            self.Zs=self.root[:,None]*self.Z[self.row]
            self.X=self.ax.basis(self.x)
            self.Sa= self.root[:,None]*self.F[self.row,None]*waves(self.ax,self.x)
            n=len(row)
            self.Rss=np.empty((n,n))
            for i in np.unique(self.row):
                for j in np.unique(self.row):
                    a,b=self.row==i,self.row==j
                    self.Rss[np.ix_(a,b)]=(self.X[:,a].T @ ((self.ax.weights*self.R[:,i,j])[:,None]*self.X[:,b].conj())).real
            self.Rss*=self.root[:,None]*self.root
        self.face_cache = {}

    def set_density(self, lam):
        self.lam=lam
        if self.layout is None:
            rho=self.ax.symbol[0]
            rows=self.R[:,1:3,1:3]
            inv=np.linalg.inv(np.eye(2)[None,:,:]/lam+rho[:,None,None]*rows)
            self.spring_inv=inv
            Z=self.Z[1:3]
            self.zero=np.linalg.inv(np.block([[np.eye(2)/lam+rows[0],Z],[Z.T,np.zeros((2,2))]]))
            self.K=self.R.copy()
            self.K-=rho[:,None,None]*(self.R[:,:,1:3]@inv@self.R[:,1:3,:])
            U=np.column_stack((self.R[0,:,1:3],self.Z))
            self.K[0]=self.R[0]-U@self.zero@U.T
            self.base_trace=self.F-self.R[1,:,1:3]@(rho[1]*inv[1]@self.F[1:3])
            self.Eb=self.Ebase+np.eye(2)*rho[1]/2*(self.F[1:3]@inv[1]@self.F[1:3])
            # Stable complement has two negative directions before springs,
            # one for each real phase of the remaining free mode.
            ev=np.linalg.eigvalsh(np.eye(2)/lam+rho[1]*rows[1])
            self.stable=bool(ev[0]<0<ev[1])
        else:
            Z=self.Zs
            self.M=np.block([[self.Rss+np.eye(len(Z))/lam,Z],[Z.T,np.zeros((2,2))]])
            self.lu=lu_factor(self.M)
            self.S=np.vstack((self.Sa,np.zeros((2,2))))
            self.fa=lu_solve(self.lu,self.S)
            self.Eb=self.Ebase+self.S.T@self.fa
            self.stable=bool(np.sum(np.linalg.eigvalsh(self.M)<0)==4)

    def face(self, centers):
        # Arrays have axes (candidate pair, contact endpoint, critical phase).
        x=np.column_stack((centers,centers+L/2))
        key=tuple(centers)
        cached=self.face_cache.get(key) if self.layout is not None else None
        if cached is not None:
            raw_H,wa,col=cached
            invcol=lu_solve(self.lu,col.reshape(len(self.M),-1)).reshape(col.shape)
            H=raw_H-np.einsum('nti,ntj->tij',col,invcol)
            gap=self.F[[0,-1]][None,:,None]*wa-np.einsum('nti,nj->tij',col,self.fa)
            pressure=-np.linalg.solve(H,gap)
            return pressure,self.Eb-np.einsum('tij,tik->tjk',gap,pressure)
        cx=[self.ax.basis(x[:,i]) for i in range(2)]
        ports=(0,len(self.F)-1)
        kernel=self.K if self.layout is None else self.R
        H=np.empty((len(x),2,2))
        for i in range(2):
            for j in range(2):
                H[:,i,j]=((self.ax.weights*kernel[:,ports[i],ports[j]])@(cx[i]*cx[j].conj())).real
        wa=np.stack([waves(self.ax,x[:,i]) for i in range(2)],axis=1)
        if self.layout is None:
            gap=self.base_trace[[0,-1]][None,:,None]*wa
        else:
            U=[]
            for i,p in enumerate(ports):
                resp=np.empty((len(self.row),len(x)))
                for s in np.unique(self.row):
                    mask=self.row==s
                    resp[mask]=(self.X[:,mask].T@((self.ax.weights*self.R[:,s,p])[:,None]*cx[i].conj())).real
                U.append(np.vstack((self.root[:,None]*resp,np.tile(self.Z[p],(len(x),1)).T)))
            col=np.stack(U,axis=2)
            self.face_cache[key]=(H.copy(),wa,col)
            invcol=lu_solve(self.lu,col.reshape(len(self.M),-1)).reshape(col.shape)
            H-=np.einsum('nti,ntj->tij',col,invcol)
            gap=self.F[[0,-1]][None,:,None]*wa-np.einsum('nti,nj->tij',col,self.fa)
        pressure=-np.linalg.solve(H,gap)
        energy=self.Eb-np.einsum('tij,tik->tjk',gap,pressure)
        return pressure,energy

    def witness(self, center, detail=False, cut=False):
        theta=Q*center
        a=np.array([np.cos(theta),np.sin(theta)])
        xx=np.array([center,center+L/2])
        cx=self.ax.basis(xx)
        p,e=self.face(np.array([center]))
        p=p[0]@a
        energy=a@e[0]@a
        inc=np.zeros((len(self.ax.m),len(self.F)),complex)
        inc[:,[0,-1]]=cx.conj()*p
        base=np.exp(-1j*theta)/2
        if self.layout is None:
            rho=self.ax.symbol[0]
            raw=np.einsum('mij,mj->mi',self.R[:,1:3,:],inc)
            raw[1]+=self.F[1:3]*base
            coeff=np.einsum('mij,mj->mi',self.spring_inv,raw)
            z=self.zero@np.r_[raw[0].real,p]
            coeff[0]=z[:2]
            rigid=-z[2:]
            inc[:,1:3]-=rho[:,None]*coeff
            work=np.sum(self.ax.weights[:,None]*rho[:,None]*abs(coeff/self.lam)**2)
            mean=coeff[0].real.sum()/self.lam
        else:
            raw=np.einsum('mij,mj->mi',self.R,inc)
            v=self.Sa@a
            for r in np.unique(self.row):
                mask=self.row==r
                v[mask]+=self.root[mask]*((self.ax.weights*raw[:,r])@self.X[:,mask]).real
            z=lu_solve(self.lu,np.r_[v,p])
            rigid=-z[-2:]
            force=z[:-2]
            work=sum((force/self.lam)**2)
            mean=self.root@force/self.lam
            for r in np.unique(self.row):
                mask=self.row==r
                inc[:,r]-=self.X[:,mask].conj()@(self.root[mask]*force[mask])
        sh=self.f.sheet; axis=self.ax
        v=np.einsum('mij,mj->mi',self.f.sol,inc)
        refl=np.einsum('mij,mj->mi',self.f.sol,inc[:,::-1])
        vec=self.f.free[1]
        correction=(self.F@inc[1])/(2*self.f.d)+base
        # Local-sheet responses add with reflection in the relative gap.
        v[1]-=correction*vec
        refl[1]+=correction*vec
        y=sh.y[sh.y<=sh.o]
        y=np.unique(np.r_[y,sh.o-y])
        y=y[np.r_[True,np.diff(y)>1e-9]]
        def coeffs(yy,der):
            tr=np.array([sh.traces(t,der) for t in yy])
            rev=np.array([sh.traces(sh.o-t,der) for t in yy])
            z=tr@v.T+(-1)**der*rev@refl.T
            if der:
                z[:,0]+=(rigid[1]-rigid[0])/sh.o
            else:
                z[:,0]+=(1-yy/sh.o)*rigid[0]+yy/sh.o*rigid[1]
            return z
        values,slopes=coeffs(y,0),coeffs(y,1)
        h=np.diff(y)[:,None]/3
        curves=np.vstack((values,values[:-1]+h*slopes[:-1],values[1:]-h*slopes[1:]))
        lower=curve_min(axis,curves)
        repair=max(0.,-lower)+1e-12*max(1.,abs(values).max())
        needed=(self.lam*work-energy)/(work+2*repair*mean+2*repair**2)
        if cut:
            if self.layout is None: raise ValueError('Use discrete springs for layout optimization')
            g=force/(self.lam*self.root)+repair
            return g*g,self.lam*work-energy
        if not detail:
            return needed
        yy=np.linspace(sh.e,sh.o-sh.e,41)
        tr=coeffs(yy,0)
        psi=abs(tr)**2@(axis.weights*axis.symbol[0])
        gap=((axis.weights[None,:]*values[[0,-1]])*cx.T).sum(axis=1).real
        return dict(lower_density=needed, gap_lower=lower, repair=repair,
                    trace_contact_error=max(abs(gap)), pressure_min=min(p),
                    mass_error=abs(sum(p)-self.lam*mean)/sum(p),imbalance=np.ptp(p)/np.mean(p),
                    psi_peak_y=yy[np.argmax(psi)],psi_mid_ratio=psi[20]/max(psi),
                    complementarity=abs(p@gap), target_stationarity_energy=energy)


def curve_min(axis,curves):
    """Transverse Bezier convex hull; longitudinal polynomial/Taylor bounds.
    Floating-point bounds without directed rounding."""
    if axis.spline:
        # Exact cubic on each uniform cell. FFT evaluates all its left traces.
        at=axis.basis([0.])[:,0]
        der=axis.basis([0.],1)[:,0]
        val=np.fft.irfft(curves*at,n=axis.n,axis=1)*axis.n
        sl=np.fft.irfft(curves*der,n=axis.n,axis=1)*axis.n
        right=np.roll(val,-1,axis=1); sr=np.roll(sl,-1,axis=1)
        h=L/axis.n
        b=h*sl; c=3*(right-val)-h*(2*sl+sr); d=2*(val-right)+h*(sl+sr)
        low=val.min()
        # A derivative root is evaluated only inside its own cell.
        disc=np.maximum(0.,4*c*c-12*d*b)
        with np.errstate(divide='ignore',invalid='ignore'):
            for t in [(-2*c+np.sqrt(disc))/(6*d),(-2*c-np.sqrt(disc))/(6*d),-b/(2*c)]:
                ok=(t>0)&(t<1)
                if ok.any():
                    low=min(low,(val[ok]+t[ok]*(b[ok]+t[ok]*(c[ok]+t[ok]*d[ok]))).min())
        # Bernstein refinement supplies a lower bound even for near-linear
        # derivative roots lost to cancellation above.
        ctrl=np.stack((val,val+b/3,right-h*sr/3,right),axis=-1)
        for _ in range(14):
            sel=ctrl.min(axis=-1)<low-1e-13
            if not sel.any(): break
            a,b,c,d=ctrl[sel].T
            ab=(a+b)/2;bc=(b+c)/2;cd=(c+d)/2
            abc=(ab+bc)/2;bcd=(bc+cd)/2;mid=(abc+bcd)/2
            low=min(low,mid.min())
            ctrl=np.vstack((np.column_stack((a,ab,abc,mid)),np.column_stack((mid,bcd,cd,d))))
        return min(low-1e-13,ctrl.min()-1e-13)
    n=max(1024,4*axis.n)
    hh=L/(2*n)
    k=axis.m*Q
    a,b,c=[np.fft.irfft(curves*(1j*k)**j,n=n,axis=1)*n for j in range(3)]
    m3=abs(curves)@(axis.weights*k**3)
    curvature=c-hh*m3[:,None]
    with np.errstate(divide='ignore',invalid='ignore'):
        x=np.where(curvature>0,np.clip(-b/curvature,-hh,hh),-np.sign(b)*hh)
    x=np.where((b==0)&(curvature<0),hh,x)
    return np.min(a+b*x+curvature*x*x/2)
