"""Independent spring reallocation on fixed, irregular sites via witness cuts."""
import json
import numpy as np
from scipy.optimize import linprog
from verification.overlap_field import Axis,Sheet,Field,grid,L
from verification.overlap_cone import Cone
from verification.overlap_run import closed,budget,OUT

def optimize(kind,ns=12):
    o,e=20.,5.
    mixed=kind=='transverse'
    t=closed(o,e,100)
    sh=Sheet(o,e,2.5,[o/2] if mixed else ())
    ax=Axis(128,False)
    free=sh.free(ax.symbol[:,1])[0]
    f=Field(sh,ax,t['sigma0']+.00003-free)
    a,b=(4,8) if kind=='unequal' else (ns//2,ns//2)
    x,row,w=grid(a,b,kind=kind)
    if mixed:
        row=2*row
        row[[1,4,7,10]]=1
    cuts=[];best=np.inf;best_w=w.copy();trace=[]
    # Diametrically mirrored weight vectors can be averaged when geometry
    # permits, but the LP below gives every station its own variable.
    for it in range(20):
        c=Cone(f,(x,row,w))
        res=budget(c,L,256,.00065)
        total=res['Khi']
        if total<best:
            best,best_w=total,w.copy()
        for phase in np.r_[np.arange(16)*L/16,res['phase_lower_mm']]:
            g2,deficit=c.witness(phase,cut=True)
            if deficit>0:
                cuts.append(g2/(L*deficit))
        A=np.array(cuts)
        lp=linprog(np.ones(len(x)),A_ub=-A,b_ub=-np.ones(len(A)),bounds=(0,None),method='highs')
        if not lp.success: raise ValueError(lp.message)
        dual=np.maximum(-lp.ineqlin.marginals,0)
        lower=dual.sum()/max(1.,(A.T@dual).max())
        trace.append([float(lower),float(best)])
        if lower>best*(1+2e-8): raise ValueError('inconsistent design bounds')
        if best-lower<1e-4*best: break
        weights=2*lp.x/lp.x.sum()
        # Convex damping preserves observability and tests predominantly the
        # LP proposal early; late iterations refine around the best design.
        step=.35/(1+.14*it)
        w=(1-step)*best_w+step*weights
    return dict(layout=kind,N=len(x),x=x.tolist(),y=sh.ports[row+1].tolist(),
                best_stiffness=(best*best_w/2).tolist(),bounds=trace)

if __name__=='__main__':
    result=[optimize(k) for k in ('unequal','cluster','transverse')]
    OUT.mkdir(exist_ok=True)
    (OUT/'weights.json').write_text(json.dumps(result,indent=2)+'\n')
    for r in result: print(r['layout'],r['bounds'][-1])
