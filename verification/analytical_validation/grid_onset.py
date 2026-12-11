"""Independent d->0 first grid correction, then N->infty, not fixed-d contact solve.
Aligned grids, equal even n per row. Free longitudinal phase retained.
"""
from validate import *
from scipy.optimize import minimize_scalar

def compute(n,K=400):
    assert n>=4 and n%2==0
    loc=[b-o,b-o+eps,b-eps,b]
    # Plate 1 source vector. Plate 2 follows by exact reflection/half-period.
    edge0=float(D0); row=float(De)
    const=0.; cross=np.zeros(K)
    for k in range(1,K+1):
        for m,s in [(k*n,np.array([0,edge0,edge0,0])),(k*n-1,np.array([0,-row/2,row/2,0])),(k*n+1,np.array([0,-row/2,row/2,0]))]:
            Hm=green(m,loc,loc)
            p=np.array([-edge0,0,0,-edge0*(-1.)**m]); const+=4*s@Hm@s
            cross[k-1]+=8*s@Hm@p
    kk=np.arange(1,K+1)
    # Phase samples: rigorous Lipschitz bound for the finite trigonometric sum,
    # apart from numerical evaluation error in its coefficients.
    xx=np.linspace(0,pi,4097); yy=const+np.cos(xx[:,None]*kk)@cross
    i=np.argmax(yy); maxi=yy[i]; phase_err=pi/(2*4096)*sum(kk*abs(cross))
    # Absolute remainder from coercivity and disjoint length-one scaled intervals.
    mmin=(K+1)*n-1;c=float(1-nu-sigma*t/(D*(q*mmin)**2))
    assert float(q*mmin*eps)>2
    s0=2*edge0**2;s1=row**2/2;p0=2*edge0**2
    factor=(s0+2*sqrt(s0*p0))+2*(s1+2*sqrt(s1*p0))
    tail=8*factor/(c*float(D*q**3)*(n-1)**3)/(2*K*K)
    N=2*n
    # d->0 coefficient ratio: (2L/B^3)*deltaJ / (16L^4 H/(Dr B^2)).
    fac=float(2*L/Bfr**3/(16*L**4*H/(Dr*Bfr**2)))*N**3
    return const,maxi,fac*maxi,fac*(maxi-tail),fac*(maxi+tail+phase_err),xx[i],fac*phase_err

if __name__=='__main__':
    print('N, self_Jdiff, max_Jdiff_truncated, ratio, ratio_lower_tail_only, ratio_upper_tail_and_phase, n*tau, phase_bound')
    for n in [4,8,16,32,64,128,256,512,1024]:
        print(2*n,*compute(n))
