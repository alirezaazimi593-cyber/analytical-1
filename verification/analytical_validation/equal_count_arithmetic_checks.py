"""Small exact arithmetic checks for the free-location equal-count law.
These do not evaluate the plate-field constants or prove a contact regularity result.
"""
from fractions import Fraction as F

def dist(z):
    return min(z-z.__floor__(),z.__ceil__()-z)
for n in range(1,21):
    assert dist(F(n,2))==F(n%2,2)
    p=(F(1,4), F(1,2), F(1,4))
    if n%4==0: assert all(dist(n*x)==0 for x in p)
    else: assert max(dist(n*x) for x in p)>=F(1,4)
# Test the elementary separation lemma for rational approximants with
# both error signs, without assuming the perturbed number is irrational.
for q in [3,7,13]:
    a=1; eps=F(1,2*q*200); N=1//(2*q*eps)
    for n in range(1,N+1):
        for sign in [-1,1]:
            assert dist(n*(F(a,q)+sign*eps))>=n*eps
# Count vector in a rational affine one-parameter family, with q0=2,
# p=(theta/2,1-theta,theta/2), using a scalar integer approximation.
for m in range(1,21):
    theta=F(5,13); a=round(m*theta); n=2*m
    counts=[a,2*m-2*a,a]
    assert min(counts)>=0 and sum(counts)==n
    err=[F(counts[i],n)-x for i,x in enumerate([theta/2,1-theta,theta/2])]
    assert sum(x*x for x in err)==6*(F(a,n)-theta/2)**2
print('Exact parity, rational-approximant separation, and count-vector checks passed.')
