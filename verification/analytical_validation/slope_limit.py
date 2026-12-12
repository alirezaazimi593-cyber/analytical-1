"""Analytic finite-matrix bilateral upper bound for the slope-limit coefficient.
All transfer entries use directed interval Taylor remainders. No contact solve.
"""
from mpmath import iv
from edge_clearance_transition import rat, dec, mat, transfer, generator, k, b, D, t, nu, q, root, sigma, L, J, sup_displacement

I=iv.mpf

def solve(A, rhs):
    n=A.rows; a=[[A[i,j] for j in range(n)]+[rhs[i]] for i in range(n)]
    for k0 in range(n):
        p=max(range(k0,n),key=lambda j:abs(a[j][k0]).a)
        a[k0],a[p]=a[p],a[k0]; v=a[k0][k0]
        assert v>0 or v<0
        for i in range(k0+1,n):
            f=a[i][k0]/v
            for j in range(k0+1,n+1): a[i][j]-=f*a[k0][j]
            a[i][k0]=I(0)
    x=[I(0)]*n
    for i in range(n-1,-1,-1): x[i]=(a[i][-1]-sum(a[i][j]*x[j] for j in range(i+1,n)))/a[i][i]
    return x

def slope_matrix(s,o):
    # dimensionless y/b; initial states of left wing, overlap sheet 1,
    # overlap sheet 2, right wing. Set derivative gaps in physical units.
    A=generator(s); F=transfer(A,(b-o)/b); H=transfer(A,o/b)
    def block(i,M):
        return [[M[r,j-i] if i<=j<i+4 else I(0) for j in range(16)] for r in range(4)]
    Id=iv.eye(4); l0=block(0,Id); le=block(0,F); a0=block(4,Id); ae=block(4,H); c0=block(8,Id); ce=block(8,H); r0=block(12,Id); re=block(12,F)
    def add(x,y,sgn=1): return [u+sgn*v for u,v in zip(x,y)]
    def moment(X):return add(X[2],[nu*k*k*x for x in X[0]],-1)
    def shear(X):return add(X[3],[(2-nu)*k*k*x for x in X[1]],-1)
    def combine(fun,X,Y,Z):return add(add(fun(X),fun(Y)),fun(Z),-1)
    rows=[moment(l0),shear(l0),moment(re),shear(re),add(le[0],a0[0],-1),add(le[1],a0[1],-1),add(ce[0],r0[0],-1),add(ce[1],r0[1],-1),add(a0[0],c0[0],-1),add(a0[1],c0[1],-1),add(ae[0],ce[0],-1),add(ae[1],ce[1],-1),combine(moment,a0,c0,le),combine(shear,a0,c0,le),combine(moment,ae,ce,r0),combine(shear,ae,ce,r0)]
    M=mat(rows); out=[]
    for j in range(2):
        rhs=[I(0)]*16; rhs[9]=b if j==0 else I(0); rhs[11]=-b if j==1 else I(0)
        x=solve(M,rhs)
        work=lambda r: sum(v*w for v,w in zip(r,x))*D/b**2
        out.append([work(moment(c0)),-work(moment(ae))])
    assert not(out[0][1].a>out[1][0].b or out[0][1].b<out[1][0].a)
    a,c=out[0][0],out[1][1]; off=out[0][1]
    lo=(a+c-iv.sqrt((a-c)**2+4*off**2))/2
    return out, -lo

if __name__=='__main__':
    for ov,ss in [('20','1.514995'),('40','1.510060')]:
        o,s=rat(ov),rat(ss); sc,A,v,ve,mom=root(o)
        assert sigma<s<sc
        assert (1-nu**2)*q*q+2*(1-nu)*(iv.pi/o)**2>q*q
        M,kap=slope_matrix(s,o)
        assert kap>0
        print('o',ov,'target',ss)
        print('Schur matrix', [[dec(v,8) for v in row] for row in M])
        print('bilateral sufficient slope stiffness N',dec(kap,8))
        # independently check that the upper diagonal + kappa is positive
        # and determinant is nonnegative using a rounded-up stiffness.
        up=I(int(kap.b)+1)
        a,c=M[0][0]+up,M[1][1]+up
        assert a>0 and c>0 and a*c-M[0][1]**2>0
        print('strict upper choice',dec(up,0))
        h=o/2; step=rat('1e-6'); assert mom<0
        F0=h**3/105; F1=2*h/15; F2=4/h
        Qv=L*(D*F2+(D*(F2+2*q*q*F1+q**4*F0)-sc*t*q*q*F0)/2)
        E=step*L*mom+step**2*Qv
        sup=max(sup_displacement(A,v,h/b),sup_displacement(A,J*ve,(b-o)/b))
        Gup=(t*q*q*L*b*(sup+step*h)**2).b
        Qup=(E+(sc-s)*Gup).b; assert Qup<0
        lower=(-Qup/(rat('1.5')*L*step**2)).a
        assert lower>0 and lower<kap
        print('unilateral slope coefficient rigorous lower',dec(lower,8))
        print('epsilon^2 K_R lower',dec(2*L*lower,8),'upper',dec(2*L*kap,8))
