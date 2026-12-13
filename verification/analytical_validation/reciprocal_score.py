"""Exact arithmetic regression checks for Appendices Q and R and T1–T2, not a plate solve."""
from fractions import Fraction as F
if not __debug__:
    raise RuntimeError("assertions required")


def weights(n):
    m = 2*(n-1)
    w = [n-abs(i) for i in range(1-n,n)]
    s = sum(a*a for a in w)
    assert s == n*(2*n*n+1)//3
    for j in range(m+1):
        b = sum(x*y for x,y in zip(w,w[j:]))
        assert 0 <= b <= s and (s*s-b*b)*n*n <= 3*j*j*s*s
    D, H = n**5, n*n+1
    rho = F(H*(4*m+4),D)
    assert rho <= F(10,n*n)
    # Equal numbers of entries allow the added constant offsets to cancel.
    assert 2*m+3-(2*m+1) >= 1
    assert F(22,7)*m*(m+1)/(4*D*m*(m+1)) < F(1,D)
    assert 1+F(2*m+3,D) <= 1+rho


def cone_example():
    # Q=-d*z^2+k*w^2, gap at row = c + u*z + v*w,
    # contact inequality c >= t*z + l*w (z positive).
    # Positive budget from direct minimization equals inverse signed score.
    for d in range(1,6):
        for k in range(2,7):
            for u,t,v,l in [(2,3,1,-1),(1,2,0,1),(5,1,-2,2)]:
                A,B = u+t,v+l
                score = F(A*A,d)-F(B*B,k)
                assert score>0
                K=1/score
                w=-K*A*B/(k+K*B*B)
                assert A+B*w>0
                assert k*w*w+K*(A+B*w)**2 == d
                assert k*w+K*B*(A+B*w)==0


def zero_mode():
    # Load second differences at 0,h,2h give a triangular bending moment.
    for h in range(1,12):
        p=(1,-2,1)
        value=sum(a*b*abs(i-j)**3*h**3 for i,a in enumerate(p)
                  for j,b in enumerate(p))
        assert F(value,6)==F(4*h**3,3)  # two sheets, L*Ds=1


def signed_smoothing(n):
    # Exact lag-one loss, including two frequency signs and a stable tail.
    w = [n-abs(j) for j in range(1-n, n)]
    norm = sum(x*x for x in w)
    lag = F(sum(x*y for x,y in zip(w,w[1:])), norm)
    assert lag == 1-F(3, 2*n*n+1)
    assert 0 <= 1-lag**2 <= F(3,n*n)
    m = 2*(n-1)
    samples = 4*n*n*m*(m+1)
    delta = F(1,n*n)
    assert samples % 2 == 0
    assert F(22,7)*m*(m+1)/samples < delta
    for mix in (F(0), delta):
        mult = lag*(1-mix)
        assert 0 <= 1-mult**2 <= F(5,n*n)
        second = (1-mix)*F(sum(x*y for x,y in zip(w,w[2:])),norm)
        # Per-sign scores 4, -1/5, -1/7 at 1, 2, and m+1.
        before = 2*(4-F(1,5)-F(1,7))
        after = 2*(4*mult**2-second**2/5)
        assert before-after <= 8*(1-mult**2)


def interpretation():
    sigma_lo = F('1.493833022071262207528240241235')
    sigma_hi = sigma_lo+F(1,10**30)
    for d,cap,cover,gain in [('0.020055','0.021014',9544,134),
                              ('0.014470','0.015981',9055,97)]:
        # Units of 0.01 percentage point, signed rounding checks.
        assert abs(10000*F(d)/F(cap)-cover) < F(1,2)
        for stress in (sigma_lo,sigma_hi):
            assert abs(10000*F(d)/stress-gain) < F(1,2)
    for r in range(1,21):
        assert (2*r)**4 == 4*(2*r*r)**2
        a = F(r,r+1)
        assert r**4/a**3 + 1/(1-a)**3 == (r+1)**4
    # A positive score bracket and the induced relative penalty.
    lp,up,lr,ur = F(7,5),F(3,2),F(1),F(6,5)
    for sp in (lp,up):
        for sr in (lr,ur):
            assert lp/ur-1 <= (1/sr-1/sp)/(1/sp) <= up/lr-1


if __name__=="__main__":
    for n in range(2,129):
        weights(n)
        signed_smoothing(n)
    interpretation()
    zero_mode()
    cone_example()
    print("Signed smoothing, sample margins, percentages, allocations and penalties passed")
    print("127 Fejer orders, 11 zero-mode and 75 signed inverse checks passed")
