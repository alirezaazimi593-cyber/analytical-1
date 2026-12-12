"""Exact checks for U43-U52, F13 algebra, G39-G46."""
from fractions import Fraction as F
from itertools import product
from math import factorial
if not __debug__:
    raise RuntimeError("assertions required")

# Pairing of shifted grids with opposite means.
for rho,gamma in product([F(0),F(1,7),F(3),F(100)], [F(1),F(11,10),F(7)]):
    delta=gamma*(1+rho)
    H=rho+2*delta
    w=1/(2*H)
    alpha=1+1/H
    for j in range(21):
        t=F(j,20)
        def second(lo,hi,mean):
            assert lo<=mean<=hi
            return (mean-lo)*(hi-mean)+mean**2
        v=min(t,1-t,w)
        both=second(-t,2-t,-v)+second(-1-t,1-t,v)
        assert both+2*H*v*v<=F(3,2)-w
        assert both+2*H*v*v==(F(3,2)-w-2*(t-F(1,2))**2 if v==w else 1+2*(H-1)*v*v)
    assert 8*(3-alpha)/12+alpha/6==F(3,2)-w
    assert rho/H**2+2*delta/H**2==1/H
    for J in [F(1),F(13,7),F(5)]:
        logm=rho*J
        assert J/(2*H)==J**2/(2*((1+2*gamma)*logm+2*gamma*J))

# U47 local potential and tangent comparisons
def partial(x,n):
    return sum(x**i/factorial(i) for i in range(n))
assert partial(F(11,30),4)>F(10,7)
assert partial(F(13,10),5)>F(10,3)
assert partial(F(13,3),9)>48
for c in [F(2,3),F(1),F(7,3)]:
    assert c*(8*c+8)>4
    for i in range(5,21):
        x=F(i,10)
        for j in range(1,2*i+1):
            y=F(j,10)
            lhs=(8*x*x+y*y)*(c+1-1/x)
            rhs=9*c+(16*c+9)*(1-1/x)+2*c*(1-1/y)
            assert lhs>=rhs and ((lhs==rhs)==(x==y==1))
    for u,w in product([F(0),F(1,5),F(1)],[F(1,6),F(2)]):
        assert c*((1-u)*w*w+u*(1+w)**2-u-w*(2*u-1))==c*w*(1+w)
# F13 and U50
for b,a,d,x in product([F(1,5),F(3)],repeat=4):
    assert (b-a*x)**2-(b*b-a*a*d)*(1-x*x/d)==(b*x-a*d)**2/d
assert sum(F(c**4,1)/F(c,6)**3 for c in [1,2,3])==6**4
# G43 and G44. Same final input, different reaction.
def slide(s,d):
    s=min(max(s,d-F(3,2)),d+F(1,2))
    t=(d-s)*F(4,3)
    return s,t,1+t/2
assert slide(F(0),F(0))==(0,0,1)
assert slide(slide(F(0),F(9,5))[0],F(0))==(F(3,10),F(-2,5),F(4,5))
for ds in product([F(-2),F(0),F(9,5),F(4)],repeat=4):
    s=F(0)
    for d in ds:
        old=s
        s,t,p=slide(s,d)
        assert abs(t)<=p and t*(s-old)==p*abs(s-old)
    A=[d-F(3,2) for d in ds]
    B=[d+F(1,2) for d in ds]
    assert s==max(min(0,min(B)),max(min(A[j],min(B[j:])) for j in range(4)))
# G45
for n in range(1,10):
    tau=lambda i:F(1,4*16**i)
    assert sum(tau(i) for i in range(1,n+1))+F(1,60*16**n)==F(1,60)
    x=tau(n)
    cost=lambda z:3*z*z+sum((F(1,2**(2*i+1))+2**i*(1-z))**2 for i in range(1,n+1))
    assert cost(F(1))-cost(1-x)>=x
print("Sparse slopes, staggering, chord, pressure, history and tail checks passed.")

# U53. Rational proof of all table bounds, independent of floating point.
def exp_lower(x):
    assert x>0
    return partial(x,13)
assert exp_lower(F('1.28'))*F('.28')>1
assert exp_lower(F('.72'))>2
assert exp_lower(F('.12'))*F('.9')>1
for lo,hi,x,g in [(F(2,5),F(4,9),F('.75'),F('.112')),
                  (F(4,9),F(2,3),F('.73'),F('.128'))]:
    assert x*exp_lower(lo-g)>1
    assert lo*(8*lo+8)>4
    for c in (lo,hi):
        assert (48/exp_lower(3+2*c)+9*c+(16*c+9)*(1-1/x)
                +2*c*(1-1/(2*x)))<0
    w=(1-g)/(1+g)
    assert w*(1+w)<F('1.5')
    for p,b,ymax,loss in [(F('.28'),F('.75'),F('.40'),F('.335')),
                          (F('.24'),F('1.5'),F('.31'),F('.402'))]:
        assert 4*x*(p-g)/(1+p)<ymax
        assert 48*b*x**3*(p-g)**2/(1+p)<loss
        assert F('.08')*ymax+F('.4')*(2-3*ymax)>loss
print("U53 tangent and exterior-site loss bounds passed.")

# U54. Normalize log(2) to one by homogeneity in (a,b).
for i in range(-4,17):
    a=F(i,16)
    def price(t):
        w=max(t,a/2)
        l,c,r=(w-t)/2,1-w,(w+t)/2
        assert min(l,c,r)>=0 and l+c+r==1 and r-l==t
        v0=-a*w
        vl=-a*c+4*(1-a)*r
        vr=-a*c+4*(1-a)*l
        assert vl>=2*v0-vr and (l==0 or vl==2*v0-vr)
        assert 2*(l*vl+c*v0+r*vr)==4*(-a*w+w*w-(1-a)*t*t)
        return 2*(l*vl+c*v0+r*vr)
    upper=(-3*a/2 if a<=0 else -a-a*a if a<=F(1,2) else -2*a*a-(1-a)/2)
    assert max(price(F(j,32))+price(F(16-j,32)) for j in range(9))==upper
    if a>F(1,2):
        assert upper+3*a/2==-2*(a-F(1,2))**2<0
print("U54 and U55 three-site identities passed.")

# A35. Reduce polynomials in a modulo a^3+3a^2-9a-3.
def plus(*args):
    return [sum(g[i] for g in args if i<len(g)) for i in range(max(map(len,args)))]
def times(*args):
    p=[F(1)]
    for g in args:
        if isinstance(g,(int,F)):
            g=[g]
        u=[F(0)]*(len(p)+len(g)-1)
        for i,x in enumerate(p):
            for j,y in enumerate(g):
                u[i+j]+=x*y
        p=u
    return p
def zero(p):
    p=p[:]
    while len(p)>3:
        j=len(p)-4
        v=p.pop()
        for k,c in enumerate((3,9,-3)):
            p[j+k]+=v*c
    assert not any(p)
def power(x,n): return times(*([x]*n))
a=[0,1]
B=[F(-1,4),F(1,4)]
A=plus(a,times(-1,B))
d=[-1,1]
zero(plus(power(a,3),times(-3,B,a,a),times(-3,A)))
zero(plus(d,times(-4,B)))
c5=plus(times(F(1,60),power(a,5)),times(F(-1,12),B,power(a,4)),times(F(-1,12),A))
# Integrate the squared second derivative on the two half-intervals.
u=plus(times(F(1,2),a,a),times(-1,B,a),times(-1,A))
inner=plus(times(u,u),times(F(1,3),u),[F(1,20)])
outer=plus(times(F(1,20),power(d,5)),times(F(-1,4),B,power(d,4)),
           times(F(1,3),B,B,power(d,3)))
zero(plus(times(2,inner),times(2,outer),times(-1,c5)))
def poly(p,x): return sum(v*x**i for i,v in enumerate(p))
lo,hi=F('2.0641777724759'),F('2.0641777724760')
assert poly([-3,-9,3,1],lo)<0<poly([-3,-9,3,1],hi)
assert sum(v*(lo if v>0 else hi)**i for i,v in enumerate(c5))>F('.07223425316')
assert sum(v*(hi if v>0 else lo)**i for i,v in enumerate(c5))<F('.07223425317')
print("A35 cell equation, energy and sharp constant passed.")

# G50. Check cone projection by orthogonality and polar membership.
from itertools import product
for f,n,r in product([F(0),F(1,3),F(1),F(2)],range(-4,5),range(6)):
    if n>=0 and r<=f*n:
        p,s=n,r
    else:
        p=max(F(0),(n+f*r)/(1+f*f))
        s=f*p
    assert p>=0 and s<=f*p
    assert p-n>=f*abs(s-r)
    assert (p-n)*p+(s-r)*s==0
print("G50 fixed-cone projection checks passed.")

# A38. One-sided third derivatives and the affine lower support.
assert 2*F(1,4)*F(1,3)==F(1,6)  # squared norm of the triangular primitive
assert F(2,6)*F(1,2)+F(1,6)==F(1,3)
for lp,lm in product([F(0),F(1,5),F(7)],repeat=2):
    for z in [F(-8),F(-3,2),F(-1),F(1),F(11,10),F(9)]:
        price=(lp if z>0 else lm)*abs(z)**3
        line=(lp+lm)/2+(lp-lm)*z/2
        assert price>=line
        if abs(z)==1:
            assert price==line
print("A38 triangular work, jump and one-sided support checks passed.")
