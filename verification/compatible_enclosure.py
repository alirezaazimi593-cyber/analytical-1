"""Fixed-point rational intervals for the shifted-lap compatible determinant.

Every endpoint is an integer multiple of 10^-65. Products and division by
positive integers are rounded outwards using integer arithmetic. No float
or external interval package enters the certificate.
"""
from fractions import Fraction as F
from itertools import permutations
from math import factorial

P = 10**65


class I:
    def __init__(self, x=0):
        v = F(x)*P
        self.lo = v.numerator//v.denominator
        self.hi = -(-v.numerator//v.denominator)

    @classmethod
    def raw(cls, lo, hi):
        z = cls(); z.lo, z.hi = lo, hi; return z

    def __add__(self, b):
        b = b if isinstance(b, I) else I(b)
        return I.raw(self.lo+b.lo, self.hi+b.hi)

    __radd__ = __add__

    def __neg__(self):
        return I.raw(-self.hi, -self.lo)

    def __sub__(self, b):
        return self+(-b if isinstance(b, I) else I(-F(b)))

    def __rsub__(self, b):
        return -self+b

    def __mul__(self, b):
        b = b if isinstance(b, I) else I(b)
        v = [a*c for a in (self.lo,self.hi) for c in (b.lo,b.hi)]
        return I.raw(min(v)//P, -(-max(v)//P))

    __rmul__ = __mul__

    def divint(self, n):
        assert n>0
        return I.raw(self.lo//n, -(-self.hi//n))

    def bounds(self):
        return F(self.lo,P), F(self.hi,P)


def pi_interval():
    # Machin's identity plus the alternating-series remainder theorem.
    def atan_inv(x):
        n=60
        s=sum((F((-1)**k,(2*k+1)*x**(2*k+1)) for k in range(n)),F(0))
        r=F(1,(2*n+1)*x**(2*n+1))
        return I.raw(I(s).lo,I(s+r).hi)  # n is even, next term positive
    return 16*atan_inv(5)-4*atan_inv(239)


def zeros(n):
    return [[I() for _ in range(n)] for _ in range(n)]


def eye(n):
    return [[I(int(i==j)) for j in range(n)] for i in range(n)]


def mul(a,b):
    n=len(a)
    return [[sum((a[i][k]*b[k][j] for k in range(n)),I()) for j in range(n)] for i in range(n)]


def exponential(a):
    n=len(a); norm=max(sum(max(abs(x.lo),abs(x.hi)) for x in row) for row in a)
    # Rescale until the induced infinity norm of the ENTIRE interval is <=1.
    s=0
    while norm>P:
        a=[[x.divint(2) for x in row] for row in a];s+=1
        norm=max(sum(max(abs(x.lo),abs(x.hi)) for x in row) for row in a)
    term=eye(n);total=eye(n);order=48
    for k in range(1,order+1):
        term=[[x.divint(k) for x in row] for row in mul(term,a)]
        total=[[total[i][j]+term[i][j] for j in range(n)] for i in range(n)]
    # Tail in induced infinity norm <= 1/(order+1)! /(1-1/(order+2)).
    err=I(F(order+2,(order+1)*factorial(order+1))).hi
    total=[[I.raw(x.lo-err,x.hi+err) for x in row] for row in total]
    for _ in range(s):total=mul(total,total)
    return total


def determinant(a):
    n=len(a);result=I()
    for p in permutations(range(n)):
        v=I(1)
        for i,j in enumerate(p):v=v*a[i][j]
        inversions=sum(p[i]>p[j] for i in range(n) for j in range(i+1,n))
        result=result+(-v if inversions%2 else v)
    return result


E=F(200000);t=F(3,2);nu=F(3,10)
C=E*t/(1-nu*nu);mu=E*t/(2*(1+nu));D=E*t**3/(12*(1-nu*nu))
# Common similarity scaling of x,f; arbitrary strictly positive diagonal.
SCALE=[F(1),F(1,100),F(1),F(1),D/10**6,D/10**4,C/100,C/100]


def lap_determinant(sigma):
    """Enclose det of the scaled free-left/free-right traction block."""
    sigma=F(sigma);q=pi_interval()*F(1,500);q2=q*q;q4=q2*q2
    def scaled(a):
        return [[a[i][j]*(SCALE[j]/SCALE[i]) for j in range(8)] for i in range(8)]
    def segment(c,m,d,s0,s2,length):
        a=zeros(8);a[0][1]=I(1);a[1][0]=nu*q2;a[2][3]=-q;a[3][2]=nu*q
        for i,v in enumerate((0,1/d,1/m,1/c)):a[i][i+4]=I(v)
        vs=[d*(1-nu*nu)*q4-sigma*q2*(s0+s2*q2),
            (2*d*(1-nu)-sigma*s2)*q2,(c*(1-nu*nu)-sigma*s0)*q2,-sigma*s0*q2]
        for i in range(4):
            a[4+i][i]=vs[i]
            for j in range(4):a[4+i][4+j]=-a[j][i]
        return exponential([[x*length for x in row] for row in scaled(a)])
    es=segment(C,mu,D,t,F(0),130)
    el=segment(2*C,2*mu,8*D,2*t,2*t*(t/2)**2,20)
    j=eye(8);j[2][0]=-t/2*q;j[3][1]=I(-t/2)
    # S^-T: the two shear entries reverse sign and transpose.
    j[4][6]=t/2*q;j[5][7]=I(t/2);j=scaled(j)
    T=mul(es,mul(j,mul(el,mul(j,es))))
    return determinant([row[:4] for row in T[4:]]).bounds()


def lap_spectral_screen():
    """Exact sufficient inequalities at sigma=2.8 for uniqueness of root."""
    target=F(14,5);qlo,qhi=(pi_interval()*F(1,500)).bounds()
    aa=[];cc=[]
    for c,m,d,s0,s2,b in [(C,mu,D,t,F(0),130),(2*C,2*mu,8*D,2*t,2*t*(t/2)**2,20)]:
        # Upper bound on the small-q bracket, or uniform subdivision bound.
        J=max(F(182,10),1+(qhi*b)**2+F(6,5)+12/(qlo*b)**2)
        if min(c*(1-nu),m)<=target*s0*J:return False
        a=d*(1-nu*nu)-target*s2;h=2*d*(1-nu)-target*s2
        if not (h>0 and a*(2*qlo)**2>target*s0):return False
        aa.append(a);cc.append(h)
    pilo,_=pi_interval().bounds()
    return min(aa)*qlo*qlo-target*2*t+min(cc)*(pilo/280)**2>0
