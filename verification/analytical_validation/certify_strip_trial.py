"""Certify actual conforming finite-strip trial fields using exact polynomial
work and outward intervals for pi and the free mode. The trial finder may
be inaccurate; acceptance depends only on the independently checked field.
"""
import argparse
from fractions import Fraction as F
from math import factorial
import numpy as np
from finite_strip import Data
from certified_contact import I, rat, dec, D, t, nu, q, sigma, phi, D0, De, L

SCALE=10**30

def polynomial_integrals(v):
    a=v[:-1:2];s=v[1::2];b=v[2::2];r=v[3::2]
    a,s=a[:-1],s[:-1]
    P=[a,s,-3*a-2*s+3*b-r,2*a+s-2*b+r]
    P1=[P[1],2*P[2],3*P[3]];P2=[2*P[2],6*P[3]]
    def inner(A,B,den):
        return F(sum((int(np.dot(x,y))*(den//(i+j+1)) for i,x in enumerate(A) for j,y in enumerate(B))),den*SCALE**2)
    return P,inner(P,P,420),inner(P1,P1,60),inner(P2,P2,6),inner(P2,P,60)

def certify(d,n,phase,lam,fields,ne):
    h=F(150,ne);st=sigma+rat(d);lam=rat(str(lam));edge=F(0);val=F(0);der=F(0);curv=F(0);total=I(0);row=[]
    if any((F(y)/h).denominator!=1 for y in (130,135,145,150)):
        raise ValueError('Exact nodal trial requires all observation stations on the mesh')
    if n is not None and (n<4 or n%2): raise ValueError('This archived trial uses aligned even per-row counts')
    M=len(fields)-1;nodes=[2*int(F(y)/h) for y in (130,135,145,150)]
    for m,f in enumerate(fields):
        # Any integer array is permitted: no claim of exact solution of FE.
        v=np.array([round(F(float(x))*SCALE) for x in f],dtype=object)
        P,A,B,C,E=polynomial_integrals(v)
        k=m*q
        work=D*(rat(C/h**3)-2*nu*k*k*rat(E/h)+2*(1-nu)*k*k*rat(B/h)+k**4*rat(h*A))-st*t*k*k*rat(h*A)
        total+=(2 if m==0 else 4)*work
        w=[F(int(v[j]),SCALE) for j in nodes];c=w[1]+(-1)**m*w[2];e=w[0]+(-1)**m*w[3]
        if m==0:edge=e;row.append(rat(c))
        else:
            edge+=2*e;curv+=2*m*m*abs(e);row.append(rat(c)-(De/2 if m==1 else 0))
        start=int(F(130)/h);a,s,b,r=v[2*start:-2:2],v[2*start+1:-1:2],v[2*start+2::2],v[2*start+3::2]
        controls=[3*a,3*a+s,3*b-r,3*b]
        vmax=F(max(int(max(abs(x))) for x in controls),3*SCALE)
        dmax=F(max(int(max(abs(x-y))) for x,y in zip(controls,controls[1:])),SCALE)/h
        val+=(2 if m==0 else 4)*vmax;der+=(2 if m==0 else 4)*dmax
        if m==1:
            # Exact polynomial moments times a degree-8 Taylor enclosure of
            # the normalized analytic mode. Bound remainder by its ninth
            # derivative on the whole strip, valid for every element.
            integ=I(0);err=I(0);Porder=8
            for j in range(ne):
                coeff=[F(int(p[j]),SCALE) for p in P]
                yy=rat(h*j-75)
                for l in range(Porder+1):
                    moment=sum((c/F(i+l+1) for i,c in enumerate(coeff)),F(0))
                    integ+=phi(yy,l)*rat(moment*h**(l+1)/factorial(l))
                err+=abs(phi(75,Porder+1))*rat(sum(map(abs,coeff))*h**(Porder+2)/factorial(Porder+1))
            cross=t*q*q*(integ+I([-err.b,err.b]))
            # G-orthogonality of the computed field is NOT presumed exact.
            total-=4*rat(d)*cross
    a=D0-rat(edge);row[0]+=a
    assert D0/2>rat(abs(edge)+val) and phi(55,1)>rat(der) and D0>rat(curv)
    if n is None:spring=2*lam*(row[0]**2+2*sum(v*v for v in row[1:]))
    else:
        aliases=[I(0) for _ in range(n)]
        for m in range(-M,M+1):
            r=(m+n//2)%n-n//2;l=(m-r)//n
            aliases[r+n//2]+=(-1 if phase and l%2 else 1)*row[abs(m)]
        spring=2*lam*sum(x*x for x in aliases)
    energy=-rat(d)+total+spring
    assert energy<0
    return dec(2*L*lam,24),dec(energy,28),tuple(dec(x,14) for x in (D0/2-rat(abs(edge)+val),phi(55,1)-rat(der),D0-rat(curv)))

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--ne',type=int,default=120);p.add_argument('--M',type=int,default=128);p.add_argument('--d',default='1e-6');p.add_argument('--counts',nargs='*',type=int,default=[8,16,32,64]);a=p.parse_args()
    if any(N<8 or N%4 for N in a.counts): p.error('aligned trial count must be a multiple of four, at least eight')
    data=Data(a.ne,a.M,float(a.d));print('ne M d',a.ne,a.M,a.d,flush=True)
    for N in [0]+a.counts:
        n=N//2 if N else None
        phase=0 if n is None else int(data.solve(n,np.pi)>data.solve(n,0.))
        lam,fields=data.solve(n,phase*np.pi,True,True)
        print('N',N,'phase',phase,'K, full Q/L, cone margins',*certify(a.d,n,phase,lam,fields,a.ne),flush=True)
