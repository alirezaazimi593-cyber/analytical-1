"""Directed interval verification of scalar periodic lap; no FE or fitted data."""
from fractions import Fraction as F
from mpmath import iv
import argparse
if not __debug__:
    raise RuntimeError('Interval certificates require enabled assertions')
iv.dps=75
I=iv.mpf

def rat(x):
    x=F(x);return I(x.numerator)/x.denominator

def hull(a,b):return I([a.a,b.b])
def mx(xs):return max(x.b for x in xs)
def mn(xs):return min(x.a for x in xs)
def cosh(x):return (iv.exp(x)+iv.exp(-x))/2
def sinh(x):return (iv.exp(x)-iv.exp(-x))/2

def dec(x,places=22):
    def frac(v):
        s,m,e,_=v;return F((-1 if s else 1)*m)*F(2)**e
    a,b=map(frac,x._mpi_);p=10**places
    def fmt(n):
        sign='-' if n<0 else '';n=abs(n)
        return f'{sign}{n//p}.{n%p:0{places}d}'
    return '['+fmt((a*p).__floor__())+', '+fmt((b*p).__ceil__())+']'

E,t,nu,b,o,L,eps=map(rat,['200000','1.5','.3','150','20','1000','5'])
D=E*t**3/(12*(1-nu**2));q=2*iv.pi/L;Q=D*q**3
GAP=(D*(1-nu**2)*q*q+2*D*(1-nu)*(iv.pi/b)**2)/t

def mode():
    def rates(x):
        r=q*iv.sqrt(1-x);s=q*iv.sqrt(1+x)
        A=(x+nu-1)*cosh(r*b/2)/((1+x-nu)*cosh(s*b/2))
        return r,s,A
    def shear(x):
        r,s,A=rates(x)
        return r*(r*r-(2-nu)*q*q)*sinh(r*b/2)+A*s*(s*s-(2-nu)*q*q)*sinh(s*b/2)
    a,c=F(95,100),F(999,1000);sa=shear(rat(a));assert sa*shear(rat(c))<0
    for _ in range(190):
        m=(a+c)/2;v=shear(rat(m));assert v>0 or v<0
        if v*sa>0:a=m
        else:c=m
    x=hull(rat(a),rat(c));sig=D*q*q*x*x/t
    assert sig<D*q*q/t and GAP>D*q*q/t and D*(1-nu**2)*(2*q)**2/t>D*q*q/t
    r,s,A=rates(x);a=b/2;integ=lambda k:sinh(k*a)/k
    norm=iv.sqrt(t*q*q*(a+integ(2*r)+2*A*(integ(r+s)+integ(s-r))+A*A*(a+integ(2*s))))
    def phi(y,j=0):
        y=I(y);f=sinh if j%2 else cosh
        return (r**j*f(r*y)+A*s**j*f(s*y))/norm
    return sig,phi

sigma,phi=mode()

def configure(overlap=20,clearance=5):
    """Integer-mm overlap geometry; sheet, material and period stay fixed."""
    global o,eps,D0,De,Se,Bfr,Y,ph,edge_slope,Fmin_trace,Fmax_trace,tail_sep
    if not (0<2*clearance<overlap<75):
        raise ValueError("The derivative certificate here assumes overlap below half the sheet width")
    o,eps=rat(overlap),rat(clearance)
    a=75
    D0=phi(a)-phi(a-overlap)
    De=phi(a-clearance)-phi(a-overlap+clearance)
    Se=phi(a-clearance)+phi(a-overlap+clearance)
    Bfr=2*D0**2+De**2
    assert (1-2*eps/o)*(phi(a)+phi(a-overlap))>D0 and Se**2>Bfr
    Y=(150-overlap,150-overlap+clearance,150-clearance,150)
    ph=[phi(y-a) for y in Y]
    tail_sep=rat(min(clearance,overlap-2*clearance,150-overlap))
    edge_slope=phi(a-overlap,1)
    Fmin_trace=2*phi(rat(F(150-overlap,2)),1)
    Fmax_trace=phi(a-overlap+clearance,1)+phi(a-clearance,1)

configure()

def solve(A,rhs):
    n=len(rhs);a=[list(row)+[v] for row,v in zip(A,rhs)]
    for k in range(n):
        j=max(range(k,n),key=lambda j:abs(a[j][k]).a);a[k],a[j]=a[j],a[k];p=a[k][k];assert p>0 or p<0
        for j in range(k+1,n):
            f=a[j][k]/p
            for l in range(k+1,n+1):a[j][l]-=f*a[k][l]
            a[j][k]=I(0)
    x=[I(0)]*n
    for k in range(n-1,-1,-1):x[k]=(a[k][n]-sum(a[k][j]*x[j] for j in range(k+1,n)))/a[k][k]
    return x

def green(m,sig):
    k=q*m;W=b*k;x=iv.sqrt(sig*t/D)/k;a=iv.sqrt(1-x);c=iv.sqrt(1+x)
    def basis(y,j):return [(-a)**j*iv.exp(-a*y),(-c)**j*iv.exp(-c*y),a**j*iv.exp(-a*(W-y)),c**j*iv.exp(-c*(W-y))]
    def free(dist,j,side):return side**j*((-a)**j*iv.exp(-a*dist)/(2*a)-(-c)**j*iv.exp(-c*dist)/(2*c))/(c*c-a*a)
    A=[]
    for y in (I(0),W):
        A.append([u-nu*v for u,v in zip(basis(y,2),basis(y,0))]);A.append([u-(2-nu)*v for u,v in zip(basis(y,3),basis(y,1))])
    B=[basis(k*y,0) for y in Y];cols=[]
    for z in Y:
        rhs=[]
        for dist,side in ((k*z,-1),(k*(150-z),1)):
            rhs.extend([-(free(dist,2,side)-nu*free(dist,0,side)),-(free(dist,3,side)-(2-nu)*free(dist,1,side))])
        coeff=solve(A,rhs)
        cols.append([(free(k*abs(y-z),0,1)+sum(x*v for x,v in zip(coeff,row)))/(D*k**3) for y,row in zip(Y,B)])
    R=list(map(list,zip(*cols)))
    for i in range(4):
        for j in range(i):assert not (R[i][j].a>R[j][i].b or R[j][i].a>R[i][j].b)
    return R

def work(R,u,v):return sum(u[i]*R[i][j]*v[j] for i in range(4) for j in range(4) if u[i]!=0 and v[j]!=0)

def tail3(a,n=1):
    K=32;z=sum(rat(F(1,(a+j*n)**3)) for j in range(K));a+=K*n
    lower=z+rat(F(1,2*n*a*a))+rat(F(1,2*a**3));upper=z+rat(F(2,n*(2*a-n)**2))
    assert lower<upper
    return hull(lower,upper)

class Data:
    def __init__(self,d='1e-6',M=2000):
        self.d=rat(d);self.sig=sigma+self.d;self.M=M;self.cc=[];self.hh=[];self.hc=[];self.co=[]
        assert self.d>0 and self.sig<GAP and self.sig<D*(1-nu**2)*(2*q)**2/t
        for m in range(1,M+1):
            R=green(m,self.sig)
            if m==1:R=[[R[i][j]+ph[i]*ph[j]/self.d for j in range(4)] for i in range(4)]
            s=(-1)**m;c=(0,1,s,0);h=(1,0,0,s);co=(0,1,-s,0)
            self.cc.append(work(R,c,c));self.hh.append(work(R,h,h));self.hc.append(work(R,h,c));self.co.append(work(R,co,co))
            assert self.cc[-1]>0 and self.hh[-1]>0 and self.co[-1]>0
        self.R0=(o*eps**2-4*eps**3/3)/D;self.cb=-De/2
        delta=q*tail_sep*(M+1);W=q*b*(M+1)
        assert delta>30 and 10*(W+4)*iv.exp(-W)/(1-nu)<rat('.5')
        geo=16000*(delta+4)*iv.exp(-delta);pre=self.sig*t/(D*(1-nu**2)*((M+1)*q)**2)
        self.minus=1-geo;self.plus=(1+geo)/(1-pre);assert self.minus>0 and self.plus>1
        self.Cc=1/(2*Q);self.Ch=(rat('0.25')+2/((1-nu)*(3+nu)))/Q
        self.tc=2*self.Cc*tail3(M+1);self.th=2*self.Ch*tail3(M+1);self.HH=2*sum(self.hh)
    def J(self):
        eta=rat('1e-20');R=green(1,sigma-eta);p=[-D0,-De/2,De/2,D0]
        j1=work(R,p,p)-Bfr**2/(4*eta);assert j1>0
        j1=hull(j1,j1*(1+eta/(GAP-sigma)))
        l=I(0);u=I(0)
        for m in range(2,self.M+1):
            f=D0**2*self.hh[m-1];gap=D*(1-nu**2)*(m*q)**2/t
            l+=f*(1-self.d/(gap-sigma));u+=f
        tail=D0**2*self.th/2
        return 2*(D0**2*self.R0+2*j1+2*hull(l+self.minus*tail,u+self.plus*tail))
    def repair(self,Lam,Dmax):
        Dmax+=(self.plus-self.minus)*iv.sqrt(self.tc*self.th)
        assert D0>2*Lam*abs(self.cb)*Dmax
        p=Lam*(D0+2*Lam*abs(self.cb)*Dmax);tmax=mx([p,Lam*(abs(self.cb)+p*Dmax)])
        val0=b*iv.sqrt(b)*p*iv.sqrt(self.R0/D);der0=iv.sqrt(b)*p*iv.sqrt(self.R0/D)
        sv=I(0);sd=I(0);curv=I(0)
        for m,(hh,cc,hc) in enumerate(zip(self.hh,self.cc,self.hc),1):
            k=q*m;ell=mn([I(1),k*b]);aa=1-self.sig/GAP if m==1 else I(1)
            c0=aa*(1-nu**2) if m==1 else 1-nu**2-self.sig*t/(D*k*k);c1=aa*2*(1-nu)
            U=(p*iv.sqrt(hh)+tmax*iv.sqrt(cc))**2/(D*k**3)
            sv+=iv.sqrt(U*(2/ell/c0+2*ell/c1));sd+=k*iv.sqrt(U*(2/ell/c1+4*ell/aa+4*ell*nu**2/c0))
            curv+=m*m*(p*hh+tmax*abs(hc))
        M=self.M;c0=1-nu**2-self.sig*t/(D*((M+1)*q)**2);c1=2*(1-nu);co=mn([c0,c1])
        pref=iv.sqrt(8/co)*(p+tmax)/Q
        vt=pref*iv.sqrt(2/c0+2/c1)/(2*M*M);dt=pref*q*iv.sqrt(2/c1+4+4*nu**2/c0)/M
        gb=4*(val0+2*(sv+vt));sb=2*(der0+2*(sd+dt))
        ch=self.plus*(p*self.Ch+tmax*iv.sqrt(self.Ch*self.Cc));H=10**8
        margin=D0/2-curv-ch*iv.ln(I(H)/M);repair=2*ch/H**2
        assert margin>0 and gb<D0/2 and sb<edge_slope
        return 4*p*repair+2*Lam*repair**2
    def cont_energy(self,Lam,factor):
        den=[1+Lam*x for x in self.cc]
        S=1/Lam+self.R0+self.HH-2*sum(Lam*c*c/a for c,a in zip(self.hc,den))+factor*self.th
        gu=-D0-2*Lam*self.cb*self.hc[0]/den[0];assert gu<0 and S>0
        return -self.d+4*Lam*self.cb**2/den[0]+2*gu**2/S

class Grid:
    def __init__(self,d,n):
        self.d=d;self.n=n;assert n>=4
        self.Z=[I(0) for _ in range(n)];self.base=self.Z.copy();self.rad=self.Z.copy();self.D=[self.Z.copy(),self.Z.copy()];self.Zodd=I(0);self.coeff=[{} for _ in range(n)];self.omit=[I(0) for _ in range(n)];cut=min(d.M,800)
        for m in range(-d.M,d.M+1):
            if m==0:continue
            r=(m+n//2)%n-n//2;l=(m-r)//n;i=r+n//2;j=abs(m)-1
            self.Z[i]+=d.cc[j]
            if abs(m)<=cut:self.coeff[i][l]=d.hc[j]
            else:self.omit[i]+=abs(d.hc[j])
            if l==0:self.base[i]+=d.hc[j]
            else:self.rad[i]+=abs(d.hc[j])
            for z in (0,1):self.D[z][i]+=(-1 if l*z%2 else 1)*d.hc[j]
            if r==1:self.Zodd+=d.co[j]
        self.z=n//2;a=d.M+1
        self.tail=[d.Cc*(tail3(a+(r-a)%n,n)+tail3(a+(-r-a)%n,n)) for r in range(-(n//2),n-n//2)]
        self.Zodd+=d.plus*self.tail[self.z+1];self.Dmax=mx([abs(x)+y for x,y in zip(self.base,self.rad)])
        # Coefficients of the real trigonometric polynomial for Erel*S.
        # No phase sampling, FFT, or phase-optimum assumption is used.
        self.degree=2*(cut//n+2)
        def realcoef(a):
            v=[I(0) for _ in range(self.degree+1)]
            for j,x in a.items():v[abs(j)]+=x
            return v
        self.p0=realcoef(self.coeff[self.z]);self.p1=realcoef(self.coeff[self.z+1])
        self.p11=[I(0) for _ in self.p1]
        nz=[(i,x) for i,x in enumerate(self.p1) if x!=0]
        for i,x in nz:
            for j,y in nz:
                assert i+j<=self.degree
                self.p11[i+j]+=x*y/2;self.p11[abs(i-j)]+=x*y/2
        self.corr=[]
        for a in self.coeff:
            v=[I(0) for _ in self.p1];items=sorted(a.items())
            for i,(j,x) in enumerate(items):
                v[0]+=x*x
                for k,y in items[i+1:]:v[k-j]+=2*x*y
            self.corr.append(v)
    def phase_test(self,Lam,factor):
        d=self.d;z=self.z;Z=[a+factor*b for a,b in zip(self.Z,self.tail)];den=[1+Lam*x for x in Z]
        S=1/Lam+d.R0+d.HH+factor*d.th+Z[z]
        e=-d.d+4*Lam*d.cb**2/den[z+1];a=2*Lam*d.cb/den[z+1]
        coeff=[4*D0*a*x+2*a*a*y-2*e*v for x,y,v in zip(self.p1,self.p11,self.p0)]
        coeff[0]+=2*D0**2+e*S
        for i,(v,h) in enumerate(zip(self.corr,den)):
            if i==z:continue
            f=-e*Lam/h
            for j,x in enumerate(v):coeff[j]+=f*x
        # Uniform error for omitted finite mixed coefficients; tail model
        # itself has zero mixed entries. Both full/truncated |D_r|<=total.
        total=[abs(x)+y for x,y in zip(self.base,self.rad)]
        err=4*(D0+abs(a)*total[z+1])*abs(a)*self.omit[z+1]
        err+=abs(e)*(2*self.omit[z]+sum(2*Lam*x*y/h for i,(x,y,h) in enumerate(zip(total,self.omit,den)) if i!=z))
        # |cos(k*x)-cos(k*x0)| <= k^2*(1-cos(x-x0)) at x0=0,pi.
        rest=sum(k*k*abs(x) for k,x in enumerate(coeff) if k>=2)
        if coeff[1]>rest:
            return sum((-1 if k%2 else 1)*x for k,x in enumerate(coeff))-err
        if -coeff[1]>rest:
            return sum(coeff)-err
        # A phase-independent lower bound on the polynomial; may be loose.
        # If it does not certify, use the separate triangle bound on Erel.
        coarse=coeff[0]-sum(abs(x) for x in coeff[1:])-err
        if coarse>0: return coarse
        # Curvature-controlled interpolation for interior extrema. All phases
        # are covered; the tabulated values alone would not certify a sign.
        steps=256
        if not hasattr(self,'cos_table'):
            self.cos_table=[iv.cos(iv.pi*j/steps) for j in range(steps+1)]
        kept=min(len(coeff)-1,24)
        residual=err+sum(abs(v) for v in coeff[kept+1:])
        curvature=sum(j*j*abs(coeff[j]) for j in range(1,kept+1))
        lo=None
        for i in range(steps+1):
            v=coeff[0]
            for j in range(1,kept+1):
                k=(i*j)%(2*steps)
                v+=coeff[j]*self.cos_table[min(k,2*steps-k)]
            lo=v.a if lo is None else min(lo,v.a)
        return max(coarse.a,(lo-residual-curvature*(iv.pi/steps)**2/8).a)
    def stable_test(self,Lam):
        p=self.phase_test(Lam,self.d.plus)
        # Only the sign is used, not its magnitude. If the polynomial
        # test cannot prove positivity, try the separate energy bound.
        return p if p>0 else self.energy(Lam,self.d.plus,None)
    def energy(self,Lam,factor,phase=None):
        d=self.d;z=self.z;Z=[a+factor*b for a,b in zip(self.Z,self.tail)];den=[1+Lam*x for x in Z]
        S=1/Lam+d.R0+d.HH+factor*d.th+Z[z]
        if phase is None:
            S+=2*self.rad[z]
            for i,(v,w) in enumerate(zip(self.base,self.rad)):
                if i!=z:S-=Lam*max(I(0),(abs(v)-w).a)**2/den[i]
            v=self.base[z+1];w=self.rad[z+1];D1=hull(v-w,v+w)
        else:
            D=self.D[phase];S-=2*D[z];S-=sum(Lam*x*x/a for i,(x,a) in enumerate(zip(D,den)) if i!=z);D1=D[z+1]
        gu=-D0-2*Lam*d.cb*D1/den[z+1];assert S>0 and gu<0
        return -d.d+4*Lam*d.cb**2/den[z+1]+2*gu**2/S

def bisect_sign(test,steps=58):
    a,b=F(1,10000000),F(1,1000);assert test(rat(a))<0 and test(rat(b))>0
    for _ in range(steps):
        m=(a+b)/2;v=test(rat(m))
        if v<0:a=m
        elif v>0:b=m
        else:break
    assert test(rat(a))<0 and test(rat(b))>0
    return a,b

def budget(d,n=None):
    if n is None:e=lambda x,f:d.cont_energy(x,f);Dmax=mx(map(abs,d.hc));odd=d.co[0]
    else:
        g=Grid(d,n);Dmax=g.Dmax;odd=g.Zodd
        e=lambda x,f:g.stable_test(x) if f is d.plus else min((g.energy(x,f,0),g.energy(x,f,1)),key=lambda v:v.b)
    a,_=bisect_sign(lambda x:e(x,d.minus))
    if n is None:
        _,h=bisect_sign(lambda x:e(x,d.plus))
    else:
        # Locate a candidate with two symmetric phases. Accept ONLY after
        # proving all-phase positivity; otherwise use the global lower test.
        _,h=bisect_sign(lambda x:min((g.energy(x,d.plus,0),g.energy(x,d.plus,1)),key=lambda v:v.a))
        for j in range(18,9,-1):
            cand=h*(1+F(1,10**j))
            if g.stable_test(rat(cand))>0:
                h=cand;break
        else:
            # A failed sufficient test is inconclusive. Retain the last
            # proven upper endpoint, independent of the lower witness.
            left,h=a,F(1,1000)
            assert g.stable_test(rat(h))>0
            for _ in range(58):
                mid=(left+h)/2
                if g.stable_test(rat(mid))>0: h=mid
                else: left=mid
    for k in range(16,5,-1):
        l=a*(1-F(1,10**k));v=rat(l)
        if e(v,d.minus)+d.repair(v,Dmax)<0:break
    else:raise RuntimeError('surface repair could not certify lower endpoint')
    v=rat(h)
    # Ensure contact is active in the point relaxation for every phase,
    # for both diagonal tail surrogates and the exact Green tail.
    assert D0>2*v*abs(d.cb)*(Dmax+(d.plus-d.minus)*iv.sqrt(d.tc*d.th))
    assert e(v,d.plus)>0 and v*Se**2/(1+v*odd)>d.d and l<h
    return hull(2*L*rat(l),2*L*v)

def exposure(d,K):
    """Sufficient uniform exposure/contact-free certificate for 0<d'<=d.

    Uses only the actual critical energy and pressure-mass balance, not the
    point-relaxed trial. K is the two-row continuous budget enclosure at d.
    """
    Lam=(K/(2*L)).b
    assert Se**2>Bfr*(1+Lam*d.co[0])
    # At criticality: Lambda*T/L<=d', pressure mass/L=Lambda*sum mean gaps.
    # Per sheet the total variation of pressure minus spring load / L is <=Tvar.
    Tvar=2*iv.sqrt(2*Lam*d.d)
    e0=2*Tvar*o**3/D;e0p=2*Tvar*o**2/D
    ell=mn([I(1),q*b]);aa=1-d.sig/GAP
    c0=aa*(1-nu**2);c1=aa*2*(1-nu)
    A=iv.sqrt(2/ell/c0+2*ell/c1);B=iv.sqrt(2/ell/c1+4*ell/aa+4*ell*nu**2/c0)
    e1=2*Tvar*A*A/Q;e1p=2*Tvar*A*B*q/Q
    assert 2*q*b>1
    c0=1-nu**2-d.sig*t/(D*(2*q)**2);c1=2*(1-nu)
    A=iv.sqrt(2/c0+2/c1);B=iv.sqrt(2/c1+4+4*nu**2/c0)
    em=2*Tvar*A*A/Q;emp=2*Tvar*A*B*q/Q
    Fmin=Fmin_trace;Fmax=Fmax_trace
    # sum_{m>=2}m^-3<=1/4, sum_{m>=2}m^-5<=3/64.
    err=2*(iv.sqrt(Bfr/2)+o*e0p)*e0p+4*(De/2*e1p+Fmax/2*e1+e1*e1p)+4*em*emp*rat(F(3,64))
    margin=De*Fmin/2-err
    rowgap=D0-De-2*(e0+2*e1+em/2)
    assert margin>0 and rowgap>0
    print('exposure for all 0<dprime<=d: slope error',dec(err,15),'exposure margin',dec(margin,15),'row gap lower bound',dec(rowgap,15),flush=True)

if __name__=='__main__':
    parser=argparse.ArgumentParser();parser.add_argument('--M',type=int,default=2000);parser.add_argument('--d',default='1e-6');parser.add_argument('--counts',nargs='*',type=int,default=[64,128,256,512,1024]);parser.add_argument('--overlap',type=int,default=20);parser.add_argument('--clearance',type=int,default=5);args=parser.parse_args()
    configure(args.overlap,args.clearance)
    if (args.overlap,args.clearance)!=(20,5): print('overlap clearance',args.overlap,args.clearance,flush=True)
    print('sigma0',dec(sigma,30),'bfrak',dec(Bfr,30),flush=True)
    print('Delta0',dec(D0,30),'Deltaeps',dec(De,30),flush=True)
    d=Data(d=args.d,M=args.M);print('J',dec(d.J(),15),flush=True)
    zeta=sum(rat(F(1,m**3)) for m in range(1,1001))+tail3(1001);H=zeta/(16*iv.pi**3)
    K=budget(d);A=4*L**2*H*K**2/(D/2);print('d',args.d,'M',d.M,'Kinf',dec(K,25),'A',dec(A,22),flush=True)
    exposure(d,K)
    print('second onset coefficient bracket',dec((K/(2*L)-d.d/Bfr)/d.d**2,9),flush=True)
    for N in args.counts:
        assert N%2==0 and N//2>=4
        if N//2%2: print("half-pitch offset; odd per-row count",N//2,flush=True)
        Kg=budget(d,N//2);R=N**3*(Kg-K)/A
        print('N',N,'Kgrid',dec(Kg,25),'R',dec(R,9),flush=True)
