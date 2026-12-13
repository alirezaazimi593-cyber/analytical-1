"""Small exact checks for D14-D19, not a plate simulation."""
from fractions import Fraction as F
from math import lcm

if not __debug__:
    raise RuntimeError("assertions required")


def count_error(n, parts):
    def dist(x):
        return abs(x-round(x))
    return max(dist(n*p) for p in parts)


for parts in [(F(1),), (F(1,2),)*2, (F(1,3),F(1,4),F(5,12))]:
    period=lcm(*(p.denominator for p in parts))
    for allowance in range(period+2):
        worst=max(min(count_error(n-j,parts) for j in range(allowance+1))
                  for n in range(2*period,3*period))
        assert (worst==0)==(allowance+1>=period)


def test_partition(m,degree):
    # Increasing quantiles y=(i/m)^degree / 4, with horizontal length 1.
    y=[F(i,m)**degree/4 for i in range(m+1)]
    leaves=[]
    def split(a,b):
        if (b-a)*(y[b]-y[a])<=1:
            leaves.append((a,b))
        else:
            mid=(a+b)//2
            assert a<mid<b
            split(a,mid)
            split(mid,b)
    anchor=1 << (m.bit_length()-2)
    roots=m//anchor
    for i in range(roots):
        split(m*i//roots,m*(i+1)//roots)
    assert sum(b-a for a,b in leaves)==m
    assert all((b-a)*(y[b]-y[a])<=1 for a,b in leaves)
    assert sum(F(1,b-a) for a,b in leaves)<=18*(y[-1]-y[0])+F(32,m)


for size in (17,51,257,1025):
    for power in (1,2,4):
        test_partition(size,power)

# Two transfers meeting at one atom. Units of one spring.
left,atom,right=F(25,4),F(7,2),F(21,4)
assert left+atom+right==15
assert (left-F(1,4),atom+F(1,2),right-F(1,4))==(6,4,5)
print("D14-D19 rational schedules, quantile subdivisions and transfers passed.")

# D20-D24. Eliminate a free moment from a positive Gram example.
# Quadratic form 7 a^2 + 6 a m + 5 m^2.
for a in [F(i,12) for i in range(-12,13)]:
    m=-3*a/5
    effective=F(26,5)*a*a
    for step in (F(-2),F(0),F(3,7),F(1)):
        x=m+step
        assert 7*a*a+6*a*x+5*x*x==effective+5*step*step
for p in (F(1,2),F(2,5),F(3,11)):
    for n in range(1,50):
        price=min(F(26,5)*(j-n*p)**2 for j in range(n+1))
        assert price==F(26,5)*count_error(n,(p,1-p))**2
        if p==F(1,2):
            assert price==F(13,10)*(n%2)
# In a coupled metric the largest-remainder solution can be suboptimal.
# Ideal counts (1.45,1.35,1.2), nearest Euclidean rounding (2,1,1).
def coupled(i,j):
    x,y=i-F(29,20),j-F(27,20)
    return 4*x*x+y*y
assert coupled(1,2)<coupled(2,1)
print("D20-D24 Schur, parity and metric rounding checks passed.")
