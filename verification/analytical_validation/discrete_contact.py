"""Fixed-d, aligned even grids, full-cone analytical brackets.
Finite Fourier calculations and analytic tails/phase bounds; no FEM and no
interval rounding. The unrestricted discrete optimum is NOT computed.
"""
from continuous_contact import *
import math

class Grid:
    def __init__(self, cont,n,P=8192):
        self.cnt=cont; self.n=n;self.P=P
        assert n>=4 and n%2==0 and P>2*cont.M/n+4
        M=cont.M; self.m=np.r_[np.arange(-M,0),np.arange(1,M+1)]
        self.ix=abs(self.m)-1
        self.r=(self.m+n//2)%n-n//2;self.l=(self.m-self.r)//n
        self.rs=np.arange(-n//2,n//2); self.ii=self.r+n//2;self.zero=n//2
        self.c=cont.c[self.ix];self.h=cont.h[self.ix];self.R=cont.R[self.ix]
        self.cc=cont.cc[self.ix];self.hh=cont.hh[self.ix];self.hc=cont.hc[self.ix]
        self.Z=np.bincount(self.ii,weights=self.cc,minlength=n)
        self.sumHH=np.sum(self.hh)
        self.absD=np.bincount(self.ii,weights=abs(self.hc),minlength=n)
        self.derD=np.bincount(self.ii,weights=abs(self.l*self.hc),minlength=n)
        arr=np.zeros((n,P),complex);np.add.at(arr,(self.ii,self.l%P),self.hc)
        self.Dx=np.fft.ifft(arr,axis=1)*P
        self.Dsq=abs(self.Dx)**2
        self.D1=self.Dx[self.zero+1].real; self.D0=self.Dx[self.zero].real
        self.Z1=self.Z[self.zero+1]
        self.dx=pi/P
        sig=cont.sig;cc=min(float(1-nu**2-sig*t/(D*((M+1)*q)**2)),float(2*(1-nu)))
        self.tailrow=16/(cc*float(D*q**3))*((M+1)**-3+1/(2*n*(M+1)**2))
        # all high modes, h - t c with |t|<=1, 4 evaluation loads.
        self.tailS=4*cont.tail
        # odd sector: at |m|=1 c_even for odd involution uses opposite parity
        self.codd=self.c.copy();self.codd[:,2]*=-1
        ccodd=np.einsum('mi,mij,mj->m',self.codd,self.R,self.codd)
        self.Zodd=sum(ccodd[self.r==1])+self.tailrow
    def state(self,Lam):
        c=self.cnt;den=1+Lam*self.Z;den1=den[self.zero+1]
        # D_x uses the demodulated residue Fourier series.
        S=1/Lam+c.Rzero+self.sumHH+self.Z[self.zero]-2*self.D0
        f=Lam/den;f[self.zero]=0
        S=S-f@self.Dsq
        gu=-float(D0)-2*Lam*c.cbase*self.D1/den1
        eu=-float(c.d)+4*Lam*c.cbase**2/den1
        return S,gu,eu
    def lower_energy(self,Lam):
        c=self.cnt;S,gu,eu=self.state(Lam)
        den=1+Lam*self.Z;den1=den[self.zero+1];f=Lam/den;f[self.zero]=0
        assert max(f*self.absD)<1
        # uniform over grid origin by Lipschitz sampling and analytic tails
        Sd=2*self.derD[self.zero]+2*sum(f*self.absD*self.derD)
        gd=2*Lam*abs(c.cbase)*self.derD[self.zero+1]/den1
        gt=2*Lam*abs(c.cbase)*self.tailrow*(1+Lam*self.absD[self.zero+1])
        gmin=np.maximum(0,abs(gu)-gd*self.dx-gt)
        eul=-float(c.d)+4*Lam*c.cbase**2/(den1+Lam*self.tailrow)
        return np.min(eul+2*gmin*gmin/(S+Sd*self.dx+self.tailS))
    def trial(self,Lam,idx,checks=False):
        c=self.cnt;S,gu,eu=self.state(Lam);E=eu+2*gu[idx]**2/S[idx]
        if not checks:return E
        assert idx in (0,self.P//2)
        reaction=-gu[idx]/S[idx];sgn=np.ones_like(self.m) if idx==0 else (-1.)**self.l
        Dx=self.Dx[:,idx].real; den=1+Lam*self.Z
        abase=np.zeros(self.n);abase[self.zero-1]=abase[self.zero+1]=c.cbase
        coeff=Lam*(abase+reaction*Dx)/den;coeff[self.zero]=reaction
        pp=reaction*self.h-(sgn*coeff[self.ii])[:,None]*self.c
        ff=np.einsum('mij,mj->mi',self.R,pp)
        hv=np.einsum('mi,mi->m',self.h,ff);hv[abs(self.m)==1]+=c.hbase
        pos=self.m>0;hvals=hv[pos];en=np.maximum(0,np.einsum('mi,mi->m',pp,ff)[pos])
        assert np.max(abs(ff[pos]-ff[~pos][::-1]))<1e-10
        em=-hvals[0]-sum((np.arange(2,c.M+1)**2)*abs(hvals[1:]))
        val0=float(b)**1.5*reaction*sqrt(c.Rzero/float(D));der0=sqrt(float(b))*reaction*sqrt(c.Rzero/float(D))
        vals=[];ders=[]
        for i,work in enumerate(en):
            m=i+1;k=float(q)*m;ell=min(1,k*float(b))
            if m==1:
                a=1-float(c.sig)/lamgap;c0=a*float(1-nu**2);c1=a*float(2*(1-nu))
            else:
                a=1.;c0=float(1-nu**2-c.sig*t/(D*(m*q)**2));c1=float(2*(1-nu))
            U=work/(float(D)*k**3)
            vals.append(sqrt(U*(2/ell/c0+2*ell/c1)));ders.append(k*sqrt(U*(2/ell/c1+4*ell/a+4*ell*float(nu**2)/c0)))
        gb=4*(val0+2*sum(vals));sb=2*(der0+2*sum(ders));gm=float(D0)/2;sm=float(phi((b-o)/2,1))
        assert E<0 and em>0 and gb<gm and sb<sm
        return E,em,gb/gm,sb/sm
    def solve(self):
        c=self.cnt;x=float(c.d/Bfr)
        # The feasible trial at either symmetric phase gives a necessary budget.
        los=[brentq(lambda v:self.trial(v,i),.99*x,1.1*x,xtol=1e-25,rtol=1e-14) for i in (0,self.P//2)]
        idx=(0,self.P//2)[np.argmax(los)];lo=max(los)*(1-1e-11)
        hi=brentq(self.lower_energy,.99*x,1.1*x,xtol=1e-25,rtol=1e-14)*(1+1e-11)
        margins=self.trial(lo,idx,True);assert self.lower_energy(hi)>0
        odd=hi*float(Se)**2/(1+hi*self.Zodd)-float(c.d);assert odd>0
        return 2*float(L)*lo,2*float(L)*hi,idx,margins,odd

if __name__=='__main__':
    c=Continuum('1e-6',4000);x=float(c.d/Bfr)
    low=brentq(lambda v:c.evaluate(v),.99*x,1.1*x,xtol=1e-25,rtol=1e-14)*(1-1e-11)
    high=brentq(lambda v:c.evaluate(v,True),.99*x,1.1*x,xtol=1e-25,rtol=1e-14)*(1+1e-11)
    assert c.evaluate(low,trial=True)[0]<0 and c.evaluate(high,True)>0
    cc=c.evaluate(low,trial=True);assert cc[1]>0 and cc[2]<cc[3] and cc[4]<cc[5]
    KL=2*float(L)*low;KU=2*float(L)*high
    Alo=float(16*L**4*H/Dr)*low**2;Ahi=float(16*L**4*H/Dr)*high**2
    print('fixed d',c.d,'M',c.M,'Kinf',KL,KU,'A',Alo,Ahi,flush=True)
    prev=None
    for n in [4,8,16,32,64,128,256]:
        N=2*n; gl,gu,idx,margins,odd=Grid(c,n).solve()
        dl=gl-KU;du=gu-KL
        Rlo=N**3*dl/Ahi;Rhi=N**3*du/Alo
        p=None if prev is None or dl<=0 or prev[0]<=0 else (math.log2(prev[0]/du),math.log2(prev[1]/dl))
        print('N',N,'K',gl,gu,'Delta',dl,du,'R',Rlo,Rhi,'p_prev',p,'phase',idx,'margins',margins,'odd',odd,flush=True)
        prev=(dl,du)
