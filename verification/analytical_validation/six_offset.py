"""Directed rational certificate for Appendices L and O. Run python six_offset.py.
Only Python's standard library and the adjacent count_thresholds.py are needed.
The spectral input is the same free-level enclosure as in that file.
All arithmetic through the reported interval endpoints is integer/rational.
"""
from fractions import Fraction as F
from math import isqrt, comb
from functools import lru_cache
from count_thresholds import ql, qh, al, ah, D, nu, phi
if not __debug__:
    raise RuntimeError("assertions required")

Z = 10**36
def up(n, d):
    return -((-n)//d)

class I:
    def __init__(self, l, h):
        assert l <= h
        self.l, self.h = l, h

    def __neg__(self):
        return I(-self.h, -self.l)

    def __add__(self, y):
        y = iv(y)
        return I(self.l+y.l, self.h+y.h)

    __radd__ = __add__

    def __sub__(self, y):
        return self + (-y)

    def __rsub__(self, y):
        return -self + y

    def __mul__(self, y):
        y = iv(y)
        a = (self.l*y.l, self.l*y.h, self.h*y.l, self.h*y.h)
        return I(min(a)//Z, up(max(a), Z))

    __rmul__ = __mul__

    def __truediv__(self, y):
        y = iv(y)
        assert y.l*y.h > 0
        return self*I(Z*Z//y.h, up(Z*Z, y.l))

    def root(self):
        return I(isqrt(self.l*Z), isqrt(self.h*Z)+1)

    def bound(self):
        return max(abs(self.l), abs(self.h))

    def report(self, digits=12):
        d = 10**(36-digits)
        return (self.l//d, up(self.h, d))

def iv(x, y=None):
    if isinstance(x, I):
        return x
    if type(x) is int and y is None:
        return I(x*Z,x*Z)
    l, h = F(x), F(x if y is None else y)
    return I(l.numerator*Z//l.denominator, up(h.numerator*Z, h.denominator))

def decay(x):
    assert x.l >= 0
    j = 0
    while x.h > Z//8:
        x = x/2
        j += 1
    # Alternating Taylor series, bracket degrees 23 and 24.
    term = acc = iv(1)
    for n in range(1, 25):
        term = -term*x/n
        prev, acc = acc, acc+term
    a = I(prev.l, acc.h)
    for _ in range(j):
        a = a*a
    return a

q, eta = iv(ql,qh), iv(al,ah)
@lru_cache(None)
def response(m, o):
    h, k = eta/m, q*m
    a, b = (1-h).root(), (1+h).root()
    ma, mb = 1-h-nu, 1+h-nu
    sa, sb = -a*mb, -b*ma
    @lru_cache(None)
    def ex(x):
        return decay(a*k*x), decay(b*k*x)
    A, B = ex(150)
    def single(x,y):
        u, v = ex(abs(x-y))
        ret = u/a-v/b
        L, T = ex(y)
        R, U = ex(150-y)
        X, Y = ex(x)
        V, W = ex(150-x)
        for s in (-1,1):
            l, w = (L+s*R)/a, -(T+s*U)/b
            d1, d2 = -(ma*l+mb*w), sa*l+sb*w
            f, g = ma*(1+s*A), mb*(1+s*B)
            i, j = sa*(1-s*A), sb*(1-s*B)
            det = f*j-g*i
            ret += ((j*d1-g*d2)*(X+s*V)+(f*d2-i*d1)*(Y+s*W))/(2*det)
        return ret/(4*h*D*k*k*k*1000)
    e = o//4
    return [single(e,y)+single(o-e,o-y) for y in (e,o-e,0,o)]

def shape(o):
    f = lambda y: iv(phi(y,False),phi(y,True))
    d = f(75)-f(75-o)
    p = (f(75-o//4)-f(75-3*o//4))/d
    return d,p

def terms(n,o,p,r):
    u = v = w = iv(0)
    for j in (-1,0,1):
        m = r*n+j
        x,y,l,far = response(m,o)
        c = iv(1) if j==0 else -p/2
        v += (1 if j==0 else -1)*c*c*y
        w += c*(l+(-1 if m%2 else 1)*far)
        u += c*c*x
    return u,v,w

def pentagon(data):
    # Power coefficients for the lower test at x=-pi/2 divided by 2 sin(y).
    # T_n denotes the Chebyshev polynomial with argument sin(y).
    T = [[1],[0,1]]
    for n in range(2,11):
        c = [0]+[2*x for x in T[-1]]
        for i,b in enumerate(T[-2]):
            c[i] -= b
        T.append(c)
    coef = [iv(0) for _ in range(10)]
    for n,(_,v,w) in enumerate(data[:5],1):
        for i,b in enumerate(T[2*n][1:]):
            coef[i] += (-1)**n*b*v/2
        for i,b in enumerate(T[n][1:]):
            coef[i] -= b*w
    # Bernstein coefficients on each subinterval after t=(j+x)/16.
    lower = Z
    for j in range(16):
        p = [sum(F(comb(i,k)*j**(i-k),16**i)*coef[i] for i in range(k,10)) for k in range(10)]
        for h in range(10):
            lower = min(lower, sum(p[k]*F(comb(h,k),comb(9,k)) for k in range(h+1)).l)
    return lower

def transfer(o):
    # Independent check of (C3) for m=2 in scaled coordinates.
    h, k = eta/2, q*2
    @lru_cache(None)
    def propagator(d):
        x = k*d
        # ||A||_inf <= 3, so the norm series is bounded by exp(6).
        assert 3*x.h<6*Z
        def mm(U,V):
            return [[sum(a*b for a,b in zip(row,col)) for col in zip(*V)] for row in U]
        A = [[0,1,0,0],[0,0,1,0],[0,0,0,1],[h*h-1,0,2,0]]
        U = [[iv(int(i==j)) for j in range(4)] for i in range(4)]
        V=U
        tail=iv(1)
        for i in range(1,101):
            V=[[a*x/i for a in row] for row in mm(A,V)]
            U=[[a+b for a,b in zip(u,v)] for u,v in zip(U,V)]
            tail=tail*6/i
        assert tail.h<10
        return [[a+I(-20,20) for a in row] for row in U]
    def mv(d,V):
        return [sum(x*y for x,y in zip(row,V)) for row in propagator(d)]
    def bc(z):
        return z[2]-nu*z[0], z[3]-(2-nu)*z[1]
    U=(1,0,nu,0)
    V=(0,1,0,2-nu)
    J=(0,0,0,1)
    a,c=bc(mv(150,U))
    b,d=bc(mv(150,V))
    det=a*d-b*c
    def sheet(x,y):
        f,g=bc(mv(150-y,J))
        h1,h2=(b*g-d*f)/det,(c*f-a*g)/det
        w=mv(x,U)[0]*h1+mv(x,V)[0]*h2
        if x>=y:
            w+=mv(x-y,J)[0]
        return w/(D*k*k*k*1000)
    e=o//4
    for y,baseline in zip((e,o-e,0,o),response(2,o)):
        check=sheet(e,y)+sheet(o-e,o-y)
        assert check.h-check.l < Z//10**14
        assert check.l<=baseline.h and baseline.l<=check.h
    print(o,"transfer and reflection enclosures intersect at m=2")

def verify(o,r):
    d,p = shape(o)
    assert 0 < p.l < p.h < Z//2
    M = {3:500,4:375,5:300}[r]
    # For m>=1502, exp(-.99*q*5*m) <= exp(-.031*m).
    # Every nonlocal term in one of U,V,W is bounded in the aggregate
    # by 10^5 exp(-.03 r n)/n. Geometric bound for sum n^2 times it.
    assert F('.99')*ql*5 > F('.031')
    assert 0 < F('.9') < al < ah < 1 and D*ql**3*1000 > 10
    rate = iv('.03')*r
    assert F('.031')*(r*M-1) > F('.03')*r*M
    assert decay(rate).h*(M+2) < Z*F('.92')*(M+1)
    tail = up(10**5*(M+1)*decay(rate*(M+1)).h*100,8)
    assert tail*10**10 < Z
    first = even = 0
    total = iv(0)
    data = []
    for n in range(1,M+1):
        u,v,w = terms(n,o,p,r)
        data.append((u,v,w))
        total += u+((-1)**n if r==4 else 1)*v
        if n%2==0:
            total -= 2*((-1)**(n//2))*w
            even += w.l if n==2 else -(n//2)**2*w.bound()
        if r==3:
            first -= n*v.bound()
            first += -w.h if n==1 else -n*w.bound()
        if r==4:
            if n==1:
                assert v.l>0
                first = w.l
            else:
                first -= n*(v.bound()+w.bound())
        if r==5 and n>5:
            first -= n*(v.bound()+w.bound())
    if r==5:
        first += pentagon(data)
    first -= 2*tail
    even -= tail
    assert first > Z*F('.00002') and even > Z*F('.00003')
    # Whole-line diagonal beyond M. For 0<h<.001 the mean value
    # theorem bounds the multiplier by 1 +/- .002.
    for j in (-1,0,1):
        wt = iv(1) if j==0 else p*p/4
        lo = F(1,2*r*(r*(M+1)+j)**2)
        hi = F(1,2*r*(r*M+j)**2)
        total += wt*iv(F('.998')*lo,F('1.002')*hi)/(2*D*1000*q*q*q)
    total += I(-4*tail,4*tail)
    J0 = d*d*(1+p*p/2)
    Bcount = (iv(1000)/J0)*(iv(1000)/J0)*d*d*total/J0
    limits = {
        (20,3):(3503544,172315,14885877152,14885877387),
        (20,4):(1519491,95270,2089554093,2089554269),
        (20,5):(32101,52826,2574281571,2574281712),
        (40,3):(4099390,251981,1526732252,1526732282),
        (40,4):(1435080,96173,208311732,208311755),
        (40,5):(31981,42673,237678064,237678083)}
    f0,e0,l0,h0=limits[o,r]
    assert first>f0*10**27 and even>e0*10**27
    assert Bcount.l>l0*10**33 and Bcount.h<h0*10**33
    print(o,2*r,"margins x 10^9 >",first//10**27,even//10**27,
          "series x 10^12",total.report(),"Bcount x 10^3",Bcount.report(3))
    return total,Bcount

if __name__=="__main__":
    for o in (20,40):
        transfer(o)
        for r in (3,4,5):
            verify(o,r)
        response.cache_clear()
