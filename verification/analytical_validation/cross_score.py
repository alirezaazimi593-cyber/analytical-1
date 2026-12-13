"""Compare independent Ritz displacement and signed Green work. Floating point."""
import numpy as np
from numpy.polynomial import chebyshev as ch
import validate as g
from ritz_check import model,solve
import sys

def compare(o,d,M,p):
    free,Y,B=model(o,d,M,p)
    f,cuts,angles,pressure,energy,status=solve(Y,B,[40],1,True)
    # Reconstruct the transverse polynomial. Derivative envelopes use
    # |T_j|<=1 and the triangle inequality, separately for both variables.
    P=ch.chebfit(2*Y/o-1,f.T,p)
    assert np.max(abs(ch.chebval(2*Y/o-1,P)-f))<1e-10
    w=np.r_[1,np.full(M,np.sqrt(2))]
    dy=abs(ch.chebder(P,2,axis=0)).sum(axis=0)
    nt,ny=4096,2048
    fine=ch.chebval(np.linspace(-1,1,ny+1),P)
    cos=w[:,None]*np.cos(np.outer(np.arange(M+1),np.linspace(0,np.pi,nt+1)))
    rem=(dy@w*(2/ny)**2+abs(P).sum(axis=0)@(w*np.arange(M+1)**2)*(np.pi/nt)**2)/8
    lift=max(0.,rem-(fine.T@cos).min())
    fine[0]+=lift
    maxgap=np.linalg.norm(fine[:,ny//4:3*ny//4+1],axis=0).max()+np.linalg.norm(dy)*(2/ny)**2/8
    low=energy/maxgap**2
    if M==24:
        from scipy.optimize import linprog
        # Necessary tests on translates only. No symmetry imposed on purchases.
        J=2*M+2
        angle=2*np.pi*np.arange(J)/J
        modes=np.cos(np.outer(np.arange(M+1),angle))*w[:,None]
        samples=f[:,40:121].T@modes+lift
        work=np.array([np.roll(samples,i,axis=1).ravel()**2 for i in range(J)])
        peak=work.mean(axis=0).max()
        lp=linprog(np.ones(work.shape[1]),-work/peak,-np.ones(J),method='highs-ipm')
        assert lp.success and abs(lp.fun-1)<1e-6
        print('translationLP',o,d,J,work.shape[1],lp.fun,energy*lp.fun/peak,
              (work@lp.x/peak).min(),flush=True)
    # Use a nonnegative unit-norm design density on the pair, independent of
    # the unrestricted trial bound. Balance before applying the angular filter.
    r=f[:,40].copy();r[0]+=lift
    r/=np.linalg.norm(r)
    r[1:]/=np.sqrt(2)
    j,k=np.array(cuts).T
    pwork=np.maximum(pressure,0)
    pwork*=r[0]/pwork.sum()
    ids=np.unique(np.r_[j,160-j,40,120])
    y=Y[ids]
    scores=[]
    terms=[]
    nmax=640
    for m in range(2*nmax-1):
        s=np.zeros(161)
        np.add.at(s,j,-pwork*np.cos(m*angles[k]))
        if m<=M:s[40]+=r[m]
        s=(s[ids]+(-1)**m*s[160-ids])/2
        if m==0:
            assert abs(s.sum())+abs(s@y)<1e-12
            R=abs(y[:,None]-y)**3/(6*float(g.L*g.D))
            terms.append(-s@R@s)
        else:
            # By reflection both sheets give the same quadratic work.
            loc=150-o+y
            G=g.green(m,loc,loc,g.sigma+g.mp.mpf(str(d)),m==1)
            G=np.array(G.tolist(),float)
            assert np.max(abs(G-G.T))<1e-10*max(1,np.max(abs(G)))
            terms.append(-4*s@G@s/1000)
    for n in (10,14,18,22,26,30,34,40,160,640):
        v=n-abs(np.arange(1-n,n))
        lam=np.correlate(v,v,'full')[2*n-2:]/(v@v)
        # Two squared-Fejer convolutions per force, as in T3.
        score=np.array(terms[:len(lam)])@(lam**4)
        scores.append(1/score if score>0 else np.inf)
    print(o,d,M,status,'lift',lift,'trial',low,'reciprocal costs',*scores,'balance',pwork.sum()-r[0],flush=True)
    assert low>0 and np.isfinite(min(scores)) and min(scores)>low*(1-1e-7)
if __name__=='__main__':
    o=int(sys.argv[1])
    for d in ([1e-6,.01,.020055,.0208] if o==20 else [1e-6,.01,.01447,.01565]):
        for M,p in [(18,28),(24,32)]:compare(o,d,M,p)
