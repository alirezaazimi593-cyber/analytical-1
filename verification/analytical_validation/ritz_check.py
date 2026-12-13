"""Independent spectral diagnostic for the symmetric continuous problem (mm, MPa).
Run with OPENBLAS_NUM_THREADS=1. No reference kernel or row budget is imported.
"""
import numpy as np
from numpy.polynomial import Chebyshev
from scipy.linalg import eigh, cholesky, solve_triangular
from scipy.sparse import csc_matrix, vstack, eye, csr_matrix, block_diag
import clarabel as cl
import sys
L,b,t,nu=1000.,150.,1.5,.3
D=200000*t**3/(12*(1-nu**2))
q=2*np.pi/L

def model(o,d,M,p):
    # Integrated Chebyshev basis spans all polynomials through degree p.
    B=[Chebyshev.basis(j).integ(2) for j in range(p-1)]
    B=[Chebyshev.basis(0),Chebyshev.basis(1)]+B
    def basis(x,j=0):
        return np.array([f.deriv(j)(x)*(2/b)**j for f in B]).T
    x,w=np.polynomial.legendre.leggauss(p+2)
    U,V,W=[basis(x,j)*np.sqrt(w[:,None]*b/2) for j in range(3)]
    Y=np.linspace(0,o,161)
    left,right=basis(1+2*(Y-o)/b),basis(1-2*Y/b)
    blocks=[]
    for m in range(M+1):
        k=q*m
        A=D*((W-nu*k*k*U).T@(W-nu*k*k*U)+(1-nu**2)*k**4*(U.T@U)
             +2*(1-nu)*k*k*(V.T@V))
        G=t*k*k*(U.T@U)
        C=(left+(-1)**m*right)/np.sqrt(2*L)
        if not m:
            # The affine trace is constant. Retain a free opening.
            block=solve_triangular(cholesky(A[2:,2:]).T,C[:,2:].T,lower=True).T
            blocks.append(np.c_[np.ones(len(Y)),block])
            continue
        if m==1:
            ev,u=eigh(A,G,subset_by_index=[0,0],driver='gvx')
            # Refine the pole using a Rayleigh quotient and inverse iteration.
            v=u[:,0]
            for _ in range(3):
                v=np.linalg.solve(A-1.49*G,G@v)
                v/=np.sqrt(v@G@v)
            free=v@A@v/(v@G@v)
            stress=free+d
            from scipy.linalg import null_space
            Z=null_space((G@v)[None,:])
            R=cholesky(Z.T@(A-stress*G)@Z)
            blocks.append(np.c_[C@v/np.sqrt(d),solve_triangular(R.T,(C@Z).T,lower=True).T])
        else:
            blocks.append(solve_triangular(cholesky(A-stress*G).T,C.T,lower=True).T)
    # Column 0 opening, p carrier, final column objective.
    # Eliminate numerically invisible stable directions on the sampled overlap.
    for m,F in enumerate(blocks):
        r=int(m<=1)
        U,s,_=np.linalg.svd(F[:,r:],full_matrices=False)
        blocks[m]=np.c_[F[:,:r],U[:,s>s[0]*1e-12]*s[s>s[0]*1e-12]]
    return free,Y,blocks

def solve(Y,blocks,sites,stride,extract=False):
    M=len(blocks)-1
    p=blocks[0].shape[1]
    n=sum(a.shape[1] for a in blocks)+1
    I=eye(n,format='csr')
    stable=np.delete(np.arange(1,n-1),p-1)
    lengths=np.cumsum([0]+[a.shape[1] for a in blocks])
    def trace(j):
        return block_diag([a[j:j+1] for a in blocks]+[np.zeros((0,1))],format='csr')
    scale=np.max(abs(blocks[1][:,0]))
    rows=[vstack([I[p],csr_matrix((1,n)),I[stable]])]
    cones=[cl.SecondOrderConeT(len(stable)+2)]
    for j in sites:
        rows.append(vstack([I[-1],trace(j)/scale]))
        cones.append(cl.SecondOrderConeT(M+2))
    A=vstack(rows,format='csc')
    angles=np.arange(32*M+1)*np.pi/(32*M)
    F=np.cos(np.outer(np.arange(M+1),angles))*np.sqrt(2)
    F[0]=1
    cuts={(0,0),(0,32*M)}
    config=cl.DefaultSettings()
    config.verbose=False
    config.max_threads=1
    config.max_iter=300
    config.tol_gap_abs=config.tol_gap_rel=config.tol_feas=1e-9
    for it in range(160):
        ordered=sorted(cuts)
        H=np.array([np.r_[np.concatenate([f[j]*F[m,k] for m,f in enumerate(blocks)]),0] for j,k in ordered])
        mat=vstack([-A,-csc_matrix(H/scale)],format='csc')
        rhs=np.zeros(mat.shape[0]);rhs[1]=1
        for boost in (1.,.5,2.,.25,4.,.125,8.):
            sol=cl.DefaultSolver(csc_matrix((n,n)),boost*np.eye(1,n,n-1)[0],mat,rhs,
                 cones+[cl.NonnegativeConeT(len(cuts))],config).solve()
            if str(sol.status) in ("Solved","AlmostSolved"):break
        else: raise ArithmeticError(sol.status)
        a=np.array(sol.x)
        coef=np.array([f@a[l:r] for f,l,r in zip(blocks,lengths,lengths[1:])])
        gap=coef.T@F
        new={(j,int(gap[j].argmin())) for j in range(81) if gap[j].min() < -scale*1e-8}
        if not new-cuts:break
        # Add the worst violated transverse point and local phase minima.
        j,k=min(new-cuts,key=lambda jk:gap[jk])
        cuts.add((j,k))
        for k in range(1,len(angles)-1):
            if gap[j,k]<-scale*1e-8 and gap[j,k]<=min(gap[j,k-1],gap[j,k+1]):
                cuts.add((j,k))
    else: raise ArithmeticError('contact iterations')
    norms=np.linalg.norm(coef,axis=0)
    weights=np.array(sol.z)[A.shape[1]-1:A.shape[0]:M+2]/boost
    pressure=np.array(sol.z)[A.shape[0]:]/boost
    fine=np.cos(np.outer(np.arange(M+1),np.linspace(0,np.pi,128*M+1)))*np.sqrt(2)
    fine[0]=1
    offgrid=(coef.T@fine).min()/scale
    assert abs(weights.sum()-1)<1e-5 and abs(a[p]**2-a[stable]@a[stable]-1)<1e-4
    if extract:
        return coef,ordered,angles,pressure,a[p]**2-a[stable]@a[stable],str(sol.status)
    # Left-half KKT fractions include the reflected partner.
    return (1/(scale*a[-1])**2, gap.min()/scale, (norms[40:81].max()/norms[40])**2-1,
            weights[0],Y[40+norms[40:81].argmax()],it+1,str(sol.status),offgrid,pressure.sum(),max(abs(H@a/scale*pressure)),sol.r_prim,sol.r_dual)

if __name__=='__main__':
    o=int(sys.argv[1])
    for d in ([1e-6,.01,.020055,.0208] if o==20 else [1e-6,.01,.01447,.01565]):
        if len(sys.argv)>2 and d!=float(sys.argv[2]):continue
        for M,p,stride in [(6,12,8),(12,20,4),(18,28,2),(24,32,1)]:
            free,Y,B=model(o,d,M,p)
            for name,sites in [('pair',[40]),('inward',[40+stride]),('three',[40,80]),('four',[40,60]),('strip',range(40,81,stride))]:
                print(o,d,M,p,'%.13g'%free,name,*[float(v) if isinstance(v,np.floating) else v for v in solve(Y,B,sites,stride)],flush=True)
