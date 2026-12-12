"""Exact arithmetic checks for D10-D12 and the smooth-contact bias factor.
These are not a continuum branch solve or a check of the external Lean proof.
"""
from fractions import Fraction as F

# Midpoint primitive and zero-mean correction, squared moment.
def poly_int(p, a, b):
    return sum(c*(b**(i+1)-a**(i+1))/(i+1) for i,c in enumerate(p))
def square(p):
    q=[F(0)]*(2*len(p)-1)
    for i,a in enumerate(p):
        for j,b in enumerate(p): q[i+j]+=a*b
    return q
p=[F(1,24),F(0),F(-1,2)]
q=[F(-11,24),F(1),F(-1,2)]
assert poly_int(p,F(0),F(1,2))+poly_int(q,F(1,2),F(1))==0
assert poly_int(square(p),F(0),F(1,2))+poly_int(square(q),F(1,2),F(1))==F(1,720)
# Nonconstant piecewise-uniform densities, arbitrary cell widths and a final
# row with a different count. The exact centroid/moment correction telescopes.
width=[F(1),F(101,100),F(99,100),F(3,2)]
mass=[F(2),F(2),F(2),F(3)]
offset=[F(0)]+[mass[j]*width[j]/24 for j in range(3)]+[F(0)]
shift=[(offset[j]-offset[j+1])/mass[j] for j in range(4)]
assert all(abs(d)<h/2 for d,h in zip(shift,width))
assert sum(m*d for m,d in zip(mass,shift))==0
value=F(0)
for j,(m,d) in enumerate(zip(mass,shift)):
    value-=m*d
    assert value==offset[j+1]
# Exact arbitrary integer block counts; the last row uses between m_x and
# 2*m_x-1 equal-strength installations and leaves no count remainder.
for m in range(20,101):
    for mx in range(2,m//2+1):
        regular=m//mx-1
        last=m-regular*mx
        assert mx<=last<2*mx and regular*mx+last==m
# For a local g=a r^2, a>0, and normal direction b*r, second-order lift
# b^2/(4a) makes the gap a perfect square. Twice normal work gives p*b^2/(2a).
for a in [F(1,3),F(1),F(5)]:
    for b in [F(-2),F(0),F(3,7)]:
        lift=b*b/(4*a)
        for r in [F(-2),F(0),F(1,3),-b/(2*a)]:
            assert a*r*r+b*r+lift==a*(r+b/(2*a))**2
print('Exact primitive mean and energy: 0, 1/720')
print('Exact variable-cell moment, arbitrary final-row count, and contact-curvature identities passed.')
