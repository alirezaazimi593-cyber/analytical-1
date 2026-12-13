"""Rational five-site bounds for Appendix N. Requires adjacent count_thresholds.py.
All inequalities are over intervals, no sampling of design performance.
"""
from fractions import Fraction as F
from count_thresholds import phi, deriv
if not __debug__:
    raise RuntimeError("assertions required")

def quadratic(g, l=F(-1), r=F(1)):
    A=g(F(0))
    B=(g(F(1))-g(F(-1)))/2
    C=g(F(1))-A-B
    upper=max(g(l),g(r))
    if C<0 and l<=-B/(2*C)<=r:
        upper=max(upper,A-B*B/(4*C))
    return upper

P,S=F('.995'),F('.997')
half=F(1,2)
two,three=F(2,5),F(3,5)
target=F('1.02185')

def one():
    a,b,w=F('.073'),F('.140'),F('.1387')
    def upper(negative):
        out=F(0)
        for v in (0,-half if negative else half):
            for p in (P,F(1)):
                for s in (S,F(1)):
                    def g(c):
                        return w*(1-a*v+c*(p*v-a*s))**2+(1-w)*((1-b*v)**2+(1-c*c)*(p*v-b*s)**2)
                    out=max(out,g(F(1)) if negative else quadratic(g))
        return out
    x,y=upper(True),upper(False)
    assert (x+4*y)/5<target and y>1
    print("one against four, upper x 10^9", int((x+4*y)*10**9/5)+1)

def pairs():
    k=F('.028')
    amax=bmax=F(0)
    # 5000 rational subintervals covering [0,1/2].
    for i in range(5000):
        l,h=F(i,10000),F(i+1,10000)
        x=max(F(1),1+half*h/S-k*(P*half+S*P*l))
        A=two*x*x+three*(1-P*l*l)**2
        mid=(l+h)/2
        t=max(F(0),(mid-F('.2'))/(three*mid*mid+half))
        assert 0<=t<=half
        X=1+half*t
        Y=half+t
        U=1-l*t
        V=max(abs(P*l-t),abs(h-S*t))
        B=two*(X*X+k*k*Y*Y)+three*U*U+two*V*V+two*k*X*Y*V/(1-h*t)
        amax,bmax=max(amax,A),max(bmax,B)
    print("large and small bisectors, uppers x 10^9",int(amax*10**9)+1,int(bmax*10**9)+1)
    assert max(amax,bmax)<target

def references():
    assert half/S<F('.6')
    assert target+F('.6')*9*F('.00002')<F('1.022')
    for o,d in ((20,F('2e-9')),(40,F('5.9e-9'))):
        dl=phi(75,False)-phi(75-o,True)
        dh=phi(75,True)-phi(75-o,False)
        th=phi(75,True)+phi(75-o,True)
        assert o*deriv(75-o//2)>P*dh
        assert 2*phi(75-o//2,False)>S*th
        assert 1512*d<dl*dl*(F('1.022')-target)
    print("shape bounds, separation and positive-load checks passed")

if __name__=="__main__":
    one()
    pairs()
    references()
