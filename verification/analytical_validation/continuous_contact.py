"""Independent finite-target continuum bounds: point-contact relaxation +
full surface feasible Fourier trial. No FEM. Floating-point evaluations of
analytical bounds; NOT interval enclosures of the finite arithmetic.
"""
from validate import *
from scipy.optimize import brentq

# Local coordinate of plate 1, with physical overlap [0,o].
loc=[b-o,b-o+eps,b-eps,b]
ph=mp.matrix([phi(y-b/2) for y in loc])
lamgap=float((D*(1-nu**2)*q*q+2*D*(1-nu)*(mp.pi/b)**2)/t)

class Continuum:
    def __init__(self,d,M):
        self.d=mp.mpf(str(d));self.sig=sigma+self.d;self.M=M
        # exact free fundamental removed, using high precision near the pole
        R1=green(1,loc,loc,self.sig,True)+ph*ph.T/self.d
        self.R=[None,np.array(R1.tolist(),float)]
        self.R += [green(m,loc,loc,self.sig) for m in range(2,M+1)]
        self.R=np.array(self.R[1:]); m=np.arange(1,M+1)
        s=(-1.)**m
        self.c=np.stack([0*s,np.ones_like(s),s,0*s],axis=1)
        self.h=np.stack([np.ones_like(s),0*s,0*s,s],axis=1)
        self.cc=np.einsum('mi,mij,mj->m',self.c,self.R,self.c)
        self.hh=np.einsum('mi,mij,mj->m',self.h,self.R,self.h)
        self.hc=np.einsum('mi,mij,mj->m',self.h,self.R,self.c)
        self.Rzero=float((o*eps**2-4*eps**3/3)/D)
        self.cbase=-float(De)/2;self.hbase=-float(D0)/2
        ctail=min(float(1-nu**2-self.sig*t/(D*((M+1)*q)**2)),float(2*(1-nu)))
        assert float((M+1)*q*b)>=1 and ctail>0
        # 2 signs, two points, unit scaled H1 point bound and sum m^-3.
        self.tail=8/(ctail*float(D*q**3)*M*M)
        codd=np.array([0.,1.,1.,0.]);self.odd=float(codd@self.R[0]@codd)
    def evaluate(self,Lam,tail=False,trial=False):
        cc,hh,hc=self.cc,self.hh,self.hc
        den=1+Lam*cc; R_hh=hh-Lam*hc**2/den
        S=1/Lam+self.Rzero+2*sum(R_hh)
        g_unc=2*(self.hbase-Lam*self.cbase*hc[0]/den[0])
        assert g_unc<0
        E_unc=-float(self.d)+4*Lam*self.cbase**2/den[0]
        if tail:return E_unc+2*g_unc*g_unc/(S+self.tail)
        E=E_unc+2*g_unc*g_unc/S
        if not trial:return E
        reaction=-g_unc/S
        # Full finite-mode minimizer, with point contact active.  For m=0
        # h-c is balanced and the constant enforces c0=reaction/Lambda.
        pp=reaction*self.h-(Lam*reaction*hc/den)[:,None]*self.c
        pp[0]-=Lam*self.cbase/den[0]*self.c[0]
        ff=np.einsum('mij,mj->mi',self.R,pp)
        hvals=np.einsum('mi,mi->m',self.h,ff);hvals[0]+=self.hbase
        edge_margin=-hvals[0]-sum((np.arange(2,self.M+1)**2)*abs(hvals[1:]))
        # Conservative global gap and transverse slope checks for the trial.
        en=np.maximum(0,np.einsum('mi,mi->m',pp,ff))
        val0=float(b)**1.5*reaction*sqrt(self.Rzero/float(D))
        der0=sqrt(float(b))*reaction*sqrt(self.Rzero/float(D))
        vals=[];ders=[]
        for i,work in enumerate(en):
            m=i+1;k=float(q)*m;ell=min(1,k*float(b))
            if m==1:
                a=1-float(self.sig)/lamgap;c0=a*float(1-nu**2);c1=a*float(2*(1-nu))
            else:
                a=1.;c0=float(1-nu**2-self.sig*t/(D*(m*q)**2));c1=float(2*(1-nu))
            U=work/(float(D)*k**3)
            vals.append(sqrt(U*(2/ell/c0+2*ell/c1)))
            ders.append(k*sqrt(U*(2/ell/c1+4*ell/a+4*ell*float(nu**2)/c0)))
        gap_bound=4*(val0+2*sum(vals));slope_bound=2*(der0+2*sum(ders))
        slope_margin=float(2*phi((b-o)/2,1))/2
        return E,edge_margin,gap_bound,float(D0)/2,slope_bound,slope_margin
    def solve(self):
        x=float(self.d/Bfr)
        lo=brentq(lambda v:self.evaluate(v),.99*x,1.1*x,xtol=1e-25,rtol=1e-14)
        hi=brentq(lambda v:self.evaluate(v,True),.99*x,1.1*x,xtol=1e-25,rtol=1e-14)
        # Strict margins, padding is NOT an interval-arithmetic certificate.
        low=lo*(1-1e-11); high=hi*(1+1e-11)
        E,em,gb,gm,sb,sm=self.evaluate(low,trial=True)
        assert E<0 and em>0 and gb<gm and sb<sm
        assert self.evaluate(high,True)>0
        assert high*float(Se)**2/(1+high*self.odd)>float(self.d)
        print('d, M, Lambda lower/upper',str(self.d),self.M,format(low,'.16g'),format(high,'.16g'))
        print('K lower/upper',2*float(L)*low,2*float(L)*high)
        print('onset first ratios',low/float(self.d),high/float(self.d))
        print('onset second ratios',(low-x)/float(self.d)**2,(high-x)/float(self.d)**2)
        print('trial E, relaxed lower energy at high',E,self.evaluate(high,True))
        print('edge margin, gap bound/margin, slope bound/margin',em,gb,gm,sb,sm)
        print('odd-sector margin',high*float(Se)**2/(1+high*self.odd)-float(self.d))
        print('A_th interval from Lambda',float(16*L**4*H/Dr)*low**2,float(16*L**4*H/Dr)*high**2)

if __name__=='__main__':
    for d in ['1e-6','3e-7','1e-7']:
        Continuum(d,1000).solve()
