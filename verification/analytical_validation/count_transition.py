"""Section 8.17. Directed free-mode tests and exact angular identities."""
from contextlib import redirect_stdout
from fractions import Fraction as Q
from io import StringIO
from slip_count_certificate import evaluate

if not __debug__:
    raise RuntimeError("Enable Python assertions")


def classify(o, avg, H, T, rho, e, f, S, X, U, Y, V):
    if avg:
        return
    # Slopes of the two cancellations. Point normal channel only.
    assert (X**2-Y**2).lo > 0 and (X*U-Y*V).lo > 0
    ra = f**2/(X**2-Y**2)
    rc = f*S/(X*U-Y*V)
    assert 0 < ra.lo < ra.hi < rc.lo < rc.hi
    assert (f**2+ra*(Y**2-X**2)).lo <= 0 <= (f**2+ra*(Y**2-X**2)).hi
    assert (f*S+rc*(Y*V-X*U)).lo <= 0 <= (f*S+rc*(Y*V-X*U)).hi
    assert (rho**2*T**2-H**2-ra*X**2).lo > 0
    # Strict exclusion for every nonnegative pair of ratios in the
    # mixed and opposite branches by coefficientwise comparison.
    assert (S**2/2+rho**2*T**2-H**2-f**2).lo > 0
    assert (V**2/2-Y**2).lo > 0
    assert (X**2-Y**2-f**2).lo > 0 or (f**2+Y**2-X**2).lo > 0
    assert (S**2+rc*(U**2+V**2)+2*rho**2*T**2-
            2*H**2-f**2-rc*(X**2+Y**2)).lo > 0
    report[o] = (ra.printed(10), rc.printed(10))


report = {}
with redirect_stdout(StringIO()):
    evaluate(classify)
print(report)
assert report == {
    20: ('[0.5215545153, 0.5215545154]', '[63414.8980336777, 63414.8980336778]'),
    40: ('[1.4748674177, 1.4748674178]', '[62687.6533997087, 62687.6533997088]'),
}

# Exact work on diameters. The signs follow V.1, with the constant
# translation set to zero. Opposite phase averaging removes linear terms.
def dot(x,y):
    return sum(a*b for a,b in zip(x,y))


def wave(x,y,a,b,n):
    return x*dot(a,n)+y*dot(b,n)


def work(j,n,a,b,rx,ry):
    rot = (n[1],-n[0])
    return (wave(j*f,S,a,b,n)**2+rx*wave(X,j*U,a,b,rot)**2+
            ry*wave(j*Y,V,a,b,n)**2)


f,S,X,Y,U,V = map(Q,(1,4,3,1,1,2))
checks = 0
for i in range(-8,9):
    t = Q(i,5)
    n = ((1-t*t)/(1+t*t),2*t/(1+t*t))
    w = (-n[1],n[0])
    for a,b in [((1,0),(0,0)), ((0,0),(0,1)), ((1,2),(3,-4)),
                ((-1,5),(1,2)), ((1,1),(1,1))]:
        for ry in (Q(0),Q(1),Q(7)):
            for rx in (Q(0),Q(1), (f*f+ry*Y*Y)/(X*X), (f*S+ry*Y*V)/(X*U)):
                mean = sum(work(j,d,a,b,rx,ry) for j in (-1,1) for d in (n,w))/4
                aligned = (work(1,n,a,b,rx,ry)+work(-1,n,a,b,rx,ry))/2
                crossed = (work(1,n,a,b,rx,ry)+work(-1,w,a,b,rx,ry))/2
                da,db,c = f*f+ry*Y*Y-rx*X*X,S*S+ry*V*V-rx*U*U,f*S+ry*Y*V-rx*X*U
                assert 2*(aligned-mean) == da*(2*dot(a,n)**2-dot(a,a))+db*(2*dot(b,n)**2-dot(b,b))
                assert crossed-mean == c*(2*dot(a,n)*dot(b,n)-dot(a,b))
                checks += 1
print(checks, "aligned and crossed work identities passed")

for den in range(2,65):
    for m in range(-10,11):
        if m % den:
            assert all((k*den-m) % den for k in range(-12,13))
print("Box multiplier residue test passed for denominators 2 through 64")
