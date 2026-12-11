"""Independent analytical evaluations of scalar periodic unilateral lap.
No reference results or fitted constants. Units mm, N, MPa.
"""
import numpy as np
import mpmath as mp
from scipy.linalg import eigh
from scipy.special import roots_legendre
from math import pi, sqrt, exp
mp.mp.dps=65
E,t,nu,b,o,L,eps=map(mp.mpf,['200000','1.5','.3','150','20','1000','5'])
D=E*t**3/(12*(1-nu**2)); Dr=D/2; q=2*mp.pi/L

def rates(chi):
    rm=q*mp.sqrt(1-chi); rp=q*mp.sqrt(1+chi)
    A=(chi+nu-1)*mp.cosh(rm*b/2)/((1+chi-nu)*mp.cosh(rp*b/2))
    return rm,rp,A

def shear(chi):
    rm,rp,A=rates(chi)
    return rm*(rm**2-(2-nu)*q*q)*mp.sinh(rm*b/2)+A*rp*(rp**2-(2-nu)*q*q)*mp.sinh(rp*b/2)
chi=mp.findroot(shear,(mp.sqrt(1-nu**2),mp.mpf('.999')))
sigma=D*q*q*chi**2/t
rm,rp,A=rates(chi)
raw=lambda y:mp.cosh(rm*y)+A*mp.cosh(rp*y)
norm=mp.sqrt(t*q*q*mp.quad(lambda y:raw(y)**2,[-b/2,b/2]))
def phi(y,j=0):
    fun=mp.cosh if j%2==0 else mp.sinh
    return (rm**j*fun(rm*y)+A*rp**j*fun(rp*y))/norm
D0=phi(b/2)-phi(b/2-o); De=phi(b/2-eps)-phi(b/2-o+eps)
S0=phi(b/2)+phi(b/2-o); Se=phi(b/2-eps)+phi(b/2-o+eps)
Bfr=2*D0**2+De**2
# independent Rayleigh-Ritz in Legendre polynomials, exact polynomial quadrature
from numpy.polynomial.legendre import legvander,legder,legval
def ritz(p,m=1):
    nodes,weights=roots_legendre(p+3); k=float(q)*m; B=float(b); N=p+1
    v=legvander(nodes,p); v1=np.column_stack([legval(nodes,legder(np.eye(N)[i]))*2/B for i in range(N)]); v2=np.column_stack([legval(nodes,legder(np.eye(N)[i],2))*(2/B)**2 for i in range(N)])
    gram=lambda x,y:x.T@(weights[:,None]*y)*B/2
    K=float(D)*(gram(v2,v2)+k**4*gram(v,v)-float(nu)*k*k*(gram(v2,v)+gram(v,v2))+2*(1-float(nu))*k*k*gram(v1,v1))
    G=float(t)*k*k*gram(v,v)
    return [eigh(K[np.ix_(ids,ids)],G[np.ix_(ids,ids)],eigvals_only=True)[0] for ids in [np.arange(0,N,2),np.arange(1,N,2)]]
# analytic complementary Green via stable decays. Physical Fourier density units.
def green(m, y, z, sig=None, high_precision=False):
    # uses dimensionless y*k and 1/(D*k^3), with free moment and shear.
    if sig is None:sig=sigma
    lib=mp if high_precision else np
    cast=mp.mpf if high_precision else float
    k=cast(q)*m; width=cast(b)*k; n=cast(nu)
    chi=lib.sqrt(cast(sig)*cast(t)/cast(D))/k
    a=lib.sqrt(1-chi); c=lib.sqrt(1+chi)
    yy=[cast(x)*k for x in y];zz=[cast(x)*k for x in z]
    def basis(x,j):
        return [(-a)**j*lib.exp(-a*x),(-c)**j*lib.exp(-c*x),a**j*lib.exp(-a*(width-x)),c**j*lib.exp(-c*(width-x))]
    def free(x,j,z,side=None):
        d=x-z;sg=(1 if d>=0 else -1) if side is None else side
        return sg**j*((-a)**j*lib.exp(-a*abs(d))/(2*a)-(-c)**j*lib.exp(-c*abs(d))/(2*c))/(c*c-a*a)
    rows=[]
    for x in (0,width):
        rows.append([u-n*v for u,v in zip(basis(x,2),basis(x,0))]);rows.append([u-(2-n)*v for u,v in zip(basis(x,3),basis(x,1))])
    mat=mp.matrix(rows) if high_precision else np.array(rows)
    cols=[]
    for z0 in zz:
        rhs=[]
        for x,side in ((0,-1),(width,1)):
            rhs.extend([-(free(x,2,z0,side)-n*free(x,0,z0,side)),-(free(x,3,z0,side)-(2-n)*free(x,1,z0,side))])
        coef=mp.lu_solve(mat,mp.matrix(rhs)) if high_precision else np.linalg.solve(mat,np.array(rhs))
        cols.append([(free(x,0,z0)+sum(c0*v for c0,v in zip(coef,basis(x,0))))/(cast(D)*k**3) for x in yy])
    return mp.matrix(cols).T if high_precision else np.array(cols).T

# independent pole-free complementary evaluation at fundamental via Legendre
# eigenbasis: load functional is Fourier coefficient of row/edge forces.
Y=[b-o,b-o+eps,b-eps,b]
P=mp.matrix([-D0,-De/2,De/2,D0])
def J1_pole(eta):
    R=green(1,Y,Y,sigma-eta,True)
    return (P.T*R*P)[0]-(Bfr/2)**2/eta

def J1_ritz(p):
    nodes,weights=roots_legendre(p+3); k=float(q); B=float(b); N=p+1
    v=legvander(nodes,p); v1=np.column_stack([legval(nodes,legder(np.eye(N)[i]))*2/B for i in range(N)]); v2=np.column_stack([legval(nodes,legder(np.eye(N)[i],2))*(2/B)**2 for i in range(N)])
    gram=lambda x,y:x.T@(weights[:,None]*y)*B/2
    K=float(D)*(gram(v2,v2)+k**4*gram(v,v)-float(nu)*k*k*(gram(v2,v)+gram(v,v2))+2*(1-float(nu))*k*k*gram(v1,v1));G=float(t)*k*k*gram(v,v)
    vals,vec=eigh(K,G); load=legvander(np.array([float(2*y/b-1) for y in Y]),p).T@np.array(list(P),float)
    return np.sum((vec[:,1:].T@load)**2/(vals[1:]-float(sigma)))

# Independent direct evaluation of high modes with no tail fitting.
def Jm(m):
    R=green(m,[b-o,b],[b-o,b]); p=float(D0)*np.array([1.,(-1.)**m]);return p@R@p
Jzero=D0**2*(o*eps**2-4*eps**3/3)/D
H=mp.zeta(3)/(16*mp.pi**3); gamma=L**2/(32*mp.pi**3*Dr)

def main():
    for name,x in [('D',D),('sigma0',sigma),('chi',chi),('A',A),('phi_center',phi(0)),('phi_55',phi(55)),('phi_60',phi(60)),('phi_70',phi(70)),('phi_edge',phi(75)),('Delta0',D0),('Deltaeps',De),('Sigma0',S0),('Sigmaeps',Se),('bfrak',Bfr),('condition1', (1-2*eps/o)*S0-D0),('condition2',Se**2-Bfr),('ratio',De**2/Bfr),('ratio_squared',(De**2/Bfr)**2),('H_I',H),('gamma',gamma),('A_over_Lambda_squared',16*L**4*H/Dr),('1/bfrak',1/Bfr)]:print(name,mp.nstr(x,24))
    print('moment,shear',mp.nstr(phi(b/2,2)-nu*q*q*phi(b/2),5),mp.nstr(phi(b/2,3)-(2-nu)*q*q*phi(b/2,1),5))
    print('rayleigh',mp.nstr(D*mp.quad(lambda y:phi(y,2)**2+q**4*phi(y)**2-2*nu*q*q*phi(y)*phi(y,2)+2*(1-nu)*q*q*phi(y,1)**2,[-b/2,b/2]),24))
    print('higher harmonic screen',float(D*(1-nu**2)*(2*q)**2/t),'odd/mean-zero screen',float((D*(1-nu**2)*q*q+2*D*(1-nu)*(mp.pi/b)**2)/t))
    for p in (4,8,12,16,24,32):print('ritz',p,ritz(p),'J1',J1_ritz(p))
    print('J0',mp.nstr(Jzero,24))
    for eta in ('1e-8','1e-14','1e-22'):print('J1',eta,mp.nstr(J1_pole(mp.mpf(eta)),24))
    j1=float(J1_pole(mp.mpf('1e-22')));ss=0.;
    for m in range(2,2001):
        ss+=Jm(m)
        if m in (10,50,100,500,1000,2000):
            # conservative analytical bound: point eval on length-one scaled subinterval
            # |f(p)|^2 <= 2 int(|f|^2+|f'|^2); two-point Cauchy yields 8 factor.
            c=float(1-nu-sigma*t/(D*(q*(m+1))**2)); tail=8*float(D0**2)/(c*float(D*q**3))*1/(2*m*m)
            Jlo=2*(float(Jzero)+2*j1+2*ss);print('J partial and truncation bound',m,Jlo,4*tail)
    J=2*(float(Jzero)+2*j1+2*ss)
    # leading explicit tail only an estimate, not enclosure.
    ctail=float(D0**2*(mp.mpf(1)/4+2/((1-nu)*(3+nu)))/(D*q**3))
    Jcorr=J+4*ctail*float(mp.zeta(3,2001))
    print('J tail corrected estimate',Jcorr,'J/bfrak^3',Jcorr/float(Bfr)**3)
    y1=[b-o+eps,b-eps];y2=[eps,o-eps]
    for m in (2,4,8,16,32,64,128,256,512):
        R=(green(m,y1,y1)+green(m,y2,y2))/float(L);print('green',m,*(m**3*R).ravel(),'reciprocity',np.max(abs(R-R.T)))
if __name__=='__main__':main()
