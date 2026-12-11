"""Sharper analytic Fourier-tail brackets for the fixed-d contact problem.
The high-frequency interval is a Loewner sandwich, not an empirical extrapolation.
Finite arithmetic (including FFT/zeta) is NOT outward-rounded.
"""
from discrete_contact import *
from scipy.special import zeta

class Tail:
    def __init__(self,c):
        self.c=c;M=c.M;self.M=M
        self.Q=float(D*q**3);self.Cc=.5/self.Q
        self.Ch=float(mp.mpf(1)/4+2/((1-nu)*(3+nu)))/self.Q
        clearance=float(q*eps)*(M+1); width=float(q*b)*(M+1)
        # Explicit unloaded decay-basis bounds, see README proof.
        assert clearance>=30 and 10*(width+4)*exp(-width)/(1-float(nu))<.5
        geo=16000*(clearance+4)*exp(-clearance)
        pre=float(c.sig*t/(D*(1-nu**2)*((M+1)*q)**2))
        self.minus=1-geo;self.plus=(1+geo)/(1-pre)
        self.eps=max(1-self.minus,self.plus-1)
        self.hh=2*self.Ch*zeta(3,M+1);self.cc=2*self.Cc*zeta(3,M+1)
    def row(self,n):
        M=self.M;r=np.arange(-n//2,n//2)
        # First positive and negative |m|>M of each signed residue.
        a=M+1+(r-(M+1))%n; b=M+1+(-r-(M+1))%n
        return self.Cc*(zeta(3,a/n)+zeta(3,b/n))/n**3
    def feasible_repair(self,Lam,Dmax,discrete):
        c=self.c;M=self.M
        # Exact relaxed solution: |p|<=Lambda|g_unc|; all low/high row
        # coefficients bounded by tmax. Tail cross compliance is bounded
        # by eps sqrt(R_hh^0 R_cc^0) (disjoint diagonal observations).
        Dmax+=self.eps*sqrt(self.cc*self.hh)
        gmax=float(D0)+2*Lam*abs(c.cbase)*Dmax
        p=Lam*gmax
        a=Lam*(abs(c.cbase)+p*Dmax)
        tmax=max(p,a)
        hv=p*c.hh+tmax*abs(c.hc)
        en=(p*np.sqrt(c.hh)+tmax*np.sqrt(c.cc))**2
        val0=float(b)**1.5*p*sqrt(c.Rzero/float(D));der0=sqrt(float(b))*p*sqrt(c.Rzero/float(D))
        vals=[];ders=[]
        for i,work in enumerate(en):
            m=i+1;k=float(q)*m;ell=min(1,k*float(b))
            if m==1:
                aa=1-float(c.sig)/lamgap;c0=aa*float(1-nu**2);c1=aa*float(2*(1-nu))
            else:
                aa=1.;c0=float(1-nu**2-c.sig*t/(D*(m*q)**2));c1=float(2*(1-nu))
            U=work/(float(D)*k**3)
            vals.append(sqrt(U*(2/ell/c0+2*ell/c1)));ders.append(k*sqrt(U*(2/ell/c1+4*ell/aa+4*ell*float(nu**2)/c0)))
        c0=float(1-nu**2-c.sig*t/(D*((M+1)*q)**2));c1=float(2*(1-nu));co=min(c0,c1)
        pref=sqrt(8/co)*(p+tmax)/self.Q
        vtail=pref*sqrt(2/c0+2/c1)/(2*M*M)
        dtail=pref*float(q)*sqrt(2/c1+4+4*float(nu**2)/c0)/M
        gb=4*(val0+2*(sum(vals)+vtail));sb=2*(der0+2*(sum(ders)+dtail))
        # Verify nonnegative cosine curvature for modes through Mbig,
        # without explicitly summing them. The remainder can be repaired
        # by a rigorously bounded constant opening.
        Mbig=10**8
        ch=self.plus*(p*self.Ch+tmax*sqrt(self.Ch*self.Cc))
        margin=float(D0)/2-sum(np.arange(1,M+1)**2*hv)-ch*math.log(Mbig/M)
        repair=2*ch/Mbig**2
        assert margin>0 and gb<float(D0)/2 and sb<float(phi((b-o)/2,1))
        return 4*p*repair+2*Lam*repair**2,margin,repair,gb,sb


def solve_cont(c,t):
    def energy(Lam,factor):
        den=1+Lam*c.cc; S=1/Lam+c.Rzero+2*sum(c.hh-Lam*c.hc**2/den)+factor*t.hh
        gu=2*(c.hbase-Lam*c.cbase*c.hc[0]/den[0]);eu=-float(c.d)+4*Lam*c.cbase**2/den[0]
        return eu+2*gu**2/S
    x=float(c.d/Bfr);pad=1e-13
    lo=brentq(lambda v:energy(v,t.minus),.99*x,1.1*x,xtol=1e-26,rtol=2e-15)*(1-pad)
    hi=brentq(lambda v:energy(v,t.plus),.99*x,1.1*x,xtol=1e-26,rtol=2e-15)*(1+pad)
    rep=t.feasible_repair(lo,max(abs(c.hc)),False)
    assert energy(lo,t.minus)+rep[0]<0 and energy(hi,t.plus)>0
    assert hi*float(Se)**2/(1+hi*c.odd)>float(c.d)
    return lo,hi,rep

class Refined(Grid):
    def __init__(self,c,n,t,P=8192):
        super().__init__(c,n,P);self.t=t;self.tr=t.row(n)
    def refined_state(self,Lam,factor):
        Z=self.Z+factor*self.tr;den=1+Lam*Z;den1=den[self.zero+1]
        S=1/Lam+self.cnt.Rzero+self.sumHH+factor*self.t.hh+Z[self.zero]-2*self.D0
        f=Lam/den;f[self.zero]=0
        S=S-f@self.Dsq
        gu=-float(D0)-2*Lam*self.cnt.cbase*self.D1/den1
        eu=-float(self.cnt.d)+4*Lam*self.cnt.cbase**2/den1
        return S,gu,eu,f,den1
    def lower(self,Lam):
        S,gu,eu,f,den1=self.refined_state(Lam,self.t.plus)
        Sd=2*self.derD[self.zero]+2*sum(f*self.absD*self.derD)
        gd=2*Lam*abs(self.cnt.cbase)*self.derD[self.zero+1]/den1
        gmin=np.maximum(0,abs(gu)-gd*self.dx)
        return np.min(eu+2*gmin*gmin/(S+Sd*self.dx))
    def upper_trial(self,Lam,i):
        S,gu,eu,_,_=self.refined_state(Lam,self.t.minus)
        return eu+2*gu[i]**2/S[i]
    def solve_refined(self):
        c=self.cnt;x=float(c.d/Bfr);pad=1e-13
        los=[brentq(lambda v:self.upper_trial(v,i),.99*x,1.1*x,xtol=1e-26,rtol=2e-15) for i in (0,self.P//2)]
        idx=(0,self.P//2)[np.argmax(los)];lo=max(los)*(1-pad)
        hi=brentq(self.lower,.99*x,1.1*x,xtol=1e-26,rtol=2e-15)*(1+pad)
        rep=self.t.feasible_repair(lo,max(self.absD),True)
        assert self.upper_trial(lo,idx)+rep[0]<0 and self.lower(hi)>0
        assert hi*float(Se)**2/(1+hi*self.Zodd)>float(c.d)
        return 2*float(L)*lo,2*float(L)*hi,idx,rep

if __name__=='__main__':
    c=Continuum('1e-6',2000);ta=Tail(c);lo,hi,rep=solve_cont(c,ta)
    KL,KU=2*float(L)*lo,2*float(L)*hi;Alo=float(16*L**4*H/Dr)*lo**2;Ahi=float(16*L**4*H/Dr)*hi**2
    print('fixed d',c.d,'M',c.M,'tail factors',ta.minus,ta.plus,'Kinf',KL,KU,'A',Alo,Ahi,'repair',rep,flush=True)
    prev=None
    for n in [4,8,16,32,64,128,256,512]:
        N=2*n;gl,gu,idx,rep=Refined(c,n,ta).solve_refined();dl=gl-KU;du=gu-KL
        Rlo=N**3*dl/Ahi;Rhi=N**3*du/Alo
        p=None if prev is None or dl<=0 or prev[0]<=0 else (math.log2(prev[0]/du),math.log2(prev[1]/dl))
        print('N',N,'K',gl,gu,'Delta',dl,du,'R',Rlo,Rhi,'p_prev',p,'phase',idx,'repair',rep,flush=True)
        prev=(dl,du)
