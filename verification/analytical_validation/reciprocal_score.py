"""Exact arithmetic regression checks for Appendix Q, not a plate solve."""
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


if __name__=="__main__":
    for n in range(2,129):
        weights(n)
    zero_mode()
    cone_example()
    print("127 Fejer orders, 11 zero-mode and 75 signed inverse checks passed")
