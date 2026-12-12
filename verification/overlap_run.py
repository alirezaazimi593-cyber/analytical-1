"""Reproduce manuscript verification data: python -m verification.overlap_run.

Set OPENBLAS_NUM_THREADS=1 for reproducible and efficient small dense solves.
"""
import argparse
import json
from pathlib import Path
import numpy as np
from scipy.optimize import brentq
from scipy.special import zeta
from scipy.linalg import expm
from verification.overlap_cone import Cone
from verification.overlap_field import Axis, Sheet, Field, grid, L,B,T,E,NU,D,Q
from verification.green_reference import green_matrix

OUT=Path(__file__).with_name('overlap_results')
HI=zeta(3)/(16*np.pi**3)


def closed(o,e,tail=300):
    a=B/2
    def modes(eta):
        r=Q*np.sqrt([1-eta,1+eta])
        mm=(r*r-NU*Q**2)*np.cosh(r*a)
        vv=r*(r*r-(2-NU)*Q**2)*np.sinh(r*a)
        return r,mm,vv
    def det(eta):
        _,m,v=modes(eta)
        return m[0]*v[1]-m[1]*v[0]
    eta=brentq(det,np.sqrt(1-NU**2),1-1e-13,xtol=1e-15)
    r,mm,vv=modes(eta)
    A=np.array([1.,-vv[0]/vv[1]])
    def integ(k):
        return a if abs(k)<1e-14 else np.sinh(k*a)/k
    norm=sum(A[i]*A[j]*(integ(r[i]+r[j])+integ(r[i]-r[j])) for i in range(2) for j in range(2))
    A/=np.sqrt(T*Q*Q*norm)
    y=np.array([0,e,o-e,o],float)
    phi=np.cosh((y[:,None]-a)*r)@A
    delta, de = phi[0]-phi[-1],phi[1]-phi[-2]
    bf=2*delta**2+de**2
    sig=D*Q**2*eta**2/T
    # Finite part from a Cauchy circle average for the regular Laurent term.
    # State uses y/B to equilibrate the transfer at the isolated first pole.
    def polar(stress):
        k=Q*B
        mat=np.array([[0,1,0,0],[0,0,1,0],[0,0,0,1],
                      [stress*T*Q**2*B**4/D-k**4,0,2*k*k,0]],complex)
        U=np.array([[1,0],[0,1],[NU*k*k,0],[0,(2-NU)*k*k]])
        bc=np.array([[-NU*k*k,0,1,0],[0,-(2-NU)*k*k,0,1]])
        jump=np.array([0,0,0,B**3/D])
        src=np.array([-delta,-de/2,de/2,delta])
        cache={}
        def transfer(dist):
            if dist not in cache: cache[dist]=expm(mat*(dist/B))
            return cache[dist]
        initial=-U@np.linalg.solve(bc@transfer(B)@U,bc@sum(c*transfer(B-v)@jump for v,c in zip(y,src)))
        return sum(c*(transfer(v)@initial+sum((w*transfer(v-z)@jump for z,w in zip(y,src) if z<=v),start=np.zeros(4)))[0] for v,c in zip(y,src))
    fp=np.mean([polar(sig+.02*np.exp(2j*np.pi*j/24)) for j in range(24)]).real
    high=0.
    for m in range(2,tail+1):
        H=green_matrix(m*Q,sig,[0,o])
        z=np.array([1.,(-1.)**m])
        high+=delta**2*(z@H@z)
    j0=delta**2*(o*e**2-4*e**3/3)/D
    J=2*(j0+2*fp+2*high)
    c=min(1-NU**2-sig*T/(D*(tail+1)**2*Q**2),2*(1-NU))
    return dict(sigma0=sig,delta0=delta,delta_e=de,bfrak=bf,J_partial=J,
                J_tail_bound=16*delta**2/(c*D*Q**3*tail**2),
                slope=2*L/bf,quadratic=2*L*J/bf**3,
                margins=[(1-2*e/o)*(phi[0]+phi[-1])-delta,(phi[1]+phi[-2])**2-bf],
                edge_moment=float(abs(mm@A)),edge_shear=float(abs(vv@A)))


def phase_test(c, length, count):
    if c.layout is None and not c.ax.spline:
        p,ee=c.face(np.array([0.]))
        if min(p[0,:,0])<=0 or not c.stable: raise ValueError('invalid phase')
        return ee[0,0,0],0.
    vals=[]
    # Process sector batches at a uniform half-width over the whole orbit.
    half=np.pi*length/L/count
    from verification.overlap_cone import sector_min
    for start in range(0,count,96):
        theta=(np.arange(start,min(start+96,count))+.5)*2*half
        p,en=c.face(theta/Q)
        if not c.stable or any((p@np.stack((np.cos(theta+s),np.sin(theta+s)),axis=1)[:,:,None]).min()<=0 for s in (-half,half)):
            raise ValueError('sector multiplier or complement inertia failed')
        e=sector_min(en,theta,half)
        j=e.argmin()
        vals.append((e[j],theta[j]/Q))
    return min(vals)


def budget(c, length, count, guess):
    # Secant locates the zero of a rigorous-in-exact-arithmetic sufficient
    # condition. A positive residual at the saved endpoint is mandatory.
    def ev(lam):
        c.set_density(lam)
        return phase_test(c,length,count)
    x0=guess; v0,_=ev(x0)
    x1=guess*1.005
    for _ in range(12):
        v1,ctr=ev(x1)
        if 0<=v1<3e-14*c.f.d: break
        if abs(v1)<2e-12*c.f.d:
            x1*=1+1e-11
            v1,ctr=ev(x1)
            if v1>=0: break
        if v1==v0: raise ArithmeticError('inverse iteration stagnated')
        x2=x1-v1*(x1-x0)/(v1-v0)
        x0,v0,x1=x1,v1,x2
    v1,ctr=ev(x1)
    for padding in (1e-10,1e-9,1e-8):
        if v1>=0: break
        x1*=1+padding
        v1,ctr=ev(x1)
    if v1<0: raise ArithmeticError('negative upper energy')
    # Compare a sector center, aligned and half-cell phases, also a
    # quarter-cell phase (relevant for staggered designs).
    trials=[(c.witness(v),v) for v in np.unique([ctr,0,length/4,length/2,3*length/4])]
    lo,ct=max(trials)
    details=c.witness(ct,True)
    return dict(Klo=2*L*lo,Khi=2*L*x1,phase_lower_mm=ct,sector_count=count,
                sector_span_mm=length,upper_energy=v1,**details)


def bilateral(c,guess):
    def criterion(x):
        c.set_density(x)
        if not c.stable: raise ValueError('unstable complement')
        return np.linalg.eigvalsh(c.Eb)[0]
    x=brentq(criterion,guess*.8,guess*4,xtol=2e-15)
    return 2*L*x


def execute(args):
    name=args.name
    o,e=args.o,args.e
    sh=Sheet(o,e,args.h)
    ax=Axis(args.m,args.spline)
    target=closed(o,e,args.tail)
    output=dict(model='tensor cubic FE' if args.spline else 'Fourier / Hermite FE',
                modes=args.m,h=args.h,overlap=o,epsilon=e,closed=target,targets=[])
    # Two transverse shapes in the fundamental block, and sampled higher
    # longitudinal free levels, plus the analytical all-tail energy screen.
    sig,u,nextsig=sh.free(ax.symbol[:,1])
    fe=u[sh.portids]
    output['free']=dict(stress=sig,next_transverse=nextsig,delta0=fe[0]-fe[-1],delta_e=fe[1]-fe[-2],
                        m2=sh.free(ax.symbol[:,2])[0])
    for d in args.d:
        # All meshes target the identical prescribed physical stress.
        f=Field(sh,ax,d+target['sigma0']-sig)
        sy=np.array([m for m in (8,16,32,64,128,256) if m<=args.m])
        gam=L**2/(32*np.pi**3*(D/2))
        output['symbol']=[dict(m=int(m), diagonal=f.R[m,1,1]*m**3/L/gam*(np.sinc(m/ax.n)**8 if ax.spline else 1),
                               cross=f.R[m,1,2]*m**3/L/gam*(np.sinc(m/ax.n)**8 if ax.spline else 1)) for m in sy]
        c=Cone(f)
        guess=d/target['bfrak']
        cont=budget(c,L/ax.n if ax.spline else L,args.sectors,guess)
        bas=(cont['Khi']+cont['Klo'])/2
        bil=bilateral(c,d/target['delta_e']**2)
        line=dict(d=d,stress=f.stress,continuum=cont,bilateral=bil,grids=[])
        output['targets'].append(line)
        for nn in args.n:
            n1=nn//2; n2=nn-n1
            for name2 in args.layout:
                if name2=='unequal': n1=max(2,nn//3); n2=nn-n1
                else: n1=nn//2;n2=nn-n1
                sites=grid(n1,n2,.5 if name2=='staggered' else 0,name2)
                c=Cone(f,sites)
                repeat=np.gcd(n1,n2) if name2 not in ('cluster','weighted') else 1
                if ax.spline: repeat=np.gcd(repeat,ax.n)
                ans=budget(c,L/repeat,args.sectors,bas/(2*L))
                A=16*L**4*(bas/(2*L))**2*HI/(D/2)
                ans.update(N=nn,layout=name2,n1=n1,n2=n2,
                           Rlo=(ans['Klo']-cont['Khi'])*nn**3/A,
                           Rhi=(ans['Khi']-cont['Klo'])*nn**3/A)
                if name2=='uniform' and args.bilgrid:
                    ans['bilateral']=bilateral(c,bil/(2*L))
                line['grids'].append(ans)
        print(name,d,cont['Klo'],cont['Khi'],[(v['N'],round(v['Rlo'],3),round(v['Rhi'],3)) for v in line['grids']],flush=True)
    OUT.mkdir(exist_ok=True)
    (OUT/(name+'.json')).write_text(json.dumps(output,indent=2,allow_nan=False,default=float)+'\n',encoding='utf-8')


if __name__=='__main__':
    p=argparse.ArgumentParser(__doc__)
    p.add_argument('name');p.add_argument('--spline',action='store_true')
    for opt,val in [('o',20.),('e',5.),('h',2.5)]: p.add_argument('--'+opt,type=float,default=val)
    for opt,val in [('m',128),('sectors',64),('tail',400)]: p.add_argument('--'+opt,type=int,default=val)
    p.add_argument('--d',type=float,nargs='+',default=[1e-5])
    p.add_argument('--n',type=int,nargs='*',default=[16,32,64])
    p.add_argument('--layout',nargs='+',default=['uniform'])
    p.add_argument('--bilgrid',action='store_true')
    execute(p.parse_args())
