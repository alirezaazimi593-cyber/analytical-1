"""Section 8.10. Rational enclosures and algebra checks, no layout solve."""
from contextlib import redirect_stdout
from fractions import Fraction as F
from io import StringIO
from math import comb
from slip_count_certificate import evaluate

if not __debug__:
    raise RuntimeError("Run with assertions enabled")


def screen(o, avg, H, T, rho, e, f, S, X, U, Y, V):
    if avg:
        return
    C, dx, dy = S**2-2*H**2-f**2, X**2-U**2, V**2-Y**2
    assert C.lo > 0 and dx.lo > dy.hi > 0
    results = C/dx, dy/dx, C/(dx-dy)
    expected = {20: ('45029.14', '0.011665', '45560.60'),
                40: ('45021.47', '0.008019', '45385.43')}[o]
    for val, digits in zip(results, expected):
        radius = F(1, 2*10**len(digits.split('.')[1]))
        assert F(digits)-radius < val.lo <= val.hi < F(digits)+radius
    for rx, ry in [(1, 1), (2, 1), (50000, 1), (1, 50000)]:
        gap = S**2+rx*U**2+ry*V**2-(2*H**2+f**2+rx*X**2+ry*Y**2)
        diff = gap-dx*(results[0]+ry*results[1]-rx)
        assert diff.lo <= 0 <= diff.hi
        assert gap.hi < 0 if rx == 50000 else gap.lo > 0
    report[o] = [v.printed(8) for v in results]


def average(p, c):
    out = [F(0)]*len(p)
    for j, a in enumerate(p):
        for k in range(0, j+1, 2):
            out[j-k] += a*comb(j, k)*c**k/(k+1)
    return out


def inverse(p, c):
    q = [F(0)]*len(p)
    for k in reversed(range(len(p))):
        q[k] = p[k]-average(q, c)[k]
    return q


def gram_det(m, size):
    mat = [[m[i+j] for j in range(size)] for i in range(size)]
    det = F(1)
    for j in range(size):
        pivot = mat[j][j]
        if not pivot:  # a zero pivot of a positive semidefinite Gram matrix
            return F(0)
        det *= pivot
        for i in range(j+1, size):
            ratio = mat[i][j]/pivot
            for k in range(j, size):
                mat[i][k] -= ratio*mat[j][k]
    return det


def bins(m, n):
    return [comb(n,k)*sum((-1)**j*comb(n-k,j)*m[k+j]
                          for j in range(n-k+1)) for k in range(n+1)]


if __name__ == '__main__':
    report = {}
    with redirect_stdout(StringIO()):
        evaluate(screen)
    assert set(report) == {20, 40}
    for o, values in report.items():
        print(o, 'intercept, slope, isotropic threshold', *values)
    for c in [F(1,10), F(2), F(7,3)]:
        for d in range(17):
            p = [F((-2)**j, j+1) for j in range(d+1)]
            assert average(inverse(p,c),c) == p
    pair = [(F(0), F(1,2)), (F(1), F(1,2))]
    simpson = [(F(0), F(1,6)), (F(1,2), F(2,3)), (F(1), F(1,6))]
    for atoms in (pair, simpson):
        m = [sum(a*z**i for z,a in atoms) for i in range(34)]
        uniform = [F(1,i+1) for i in range(34)]
        mix = [(a+b)/2 for a,b in zip(m,uniform)]
        assert m[1] == F(1,2)
        assert (m[1] == m[2]) == (atoms == pair)
        assert 4*(m[1]-m[2]) <= sum(a for z,a in atoms if 0<z<1)
        assert gram_det(m,len(atoms)) > 0 and gram_det(m,len(atoms)+1) == 0
        assert gram_det(mix,6)>0
        if atoms == simpson:
            assert m[:4] == uniform[:4] and m[4] != uniform[4]
        for n in range(1,33):
            assert bins(uniform,n)==[F(1,n+1)]*(n+1)
            if atoms==pair:
                assert bins(m,n)==[F(1,2)]+[F(0)]*(n-1)+[F(1,2)]
            for moments in [m,uniform,mix]:
                a,b = bins(moments,n),bins(moments,n+1)
                assert sum(a)==1 and min(a)>=0
                assert all(v==((n+1-k)*b[k]+(k+1)*b[k+1])/(n+1)
                           for k,v in enumerate(a))
    print('Passed 51 polynomial inversions, row ranks and binomial coarsening through order 32.')
    print('The three-level Simpson rule matches uniform moments through degree three.')
