"""Whole-overlap checks for the two-point theorem and F32-F41."""
import certified_contact as c
from fractions import Fraction as F
from pathlib import Path
import ast
if not __debug__:
    raise RuntimeError("run with assertions enabled")

# Read the actual integer witnesses, without executing the other certificate.
lists = {}
for node in ast.parse(Path(__file__).with_name("free_sites_certificate.py").read_text()).body:
    if isinstance(node, ast.Assign) and isinstance(node.targets[0], ast.Name):
        key = node.targets[0].id
        if key in ("NEAR", "FAR", "FIVE"):
            lists[key] = ast.literal_eval(node.value)
assert set(lists)=={"NEAR","FAR","FIVE"}
for key, boxes in lists.items():
    for box in boxes:
        for row in box[-1]:
            if key=="NEAR":
                a,b,i,j,w=row
                assert 0 < a*a+b*b and 25*(i*i+j*j)<=4*(a*a+b*b)
            else:
                u,t,w=row
                assert abs(t)<=400
    print(key,len(boxes))

for o in (20,40):
    c.configure(o,o//4)
    h=o//2
    mid=75-h
    total=c.phi(75)+c.phi(75-o)
    gamma=(c.D0/total)**2
    def component(x,j,sign):
        x=c.rat(x) if isinstance(x,(int,F)) else x
        return h**j*(c.phi(mid+h*x,j)+sign*(-1)**j*c.phi(mid-h*x,j))
    def P(x,j=0):return component(x,j,-1)/c.D0
    def S(x,j=0):return component(x,j,1)/total
    def N(x):return P(x,1)*(S(x)+c.rat(x))-(1+P(x))*(1+S(x,1))
    assert c.rat(".00004")<gamma<c.rat(".001")
    assert P(0,1)>c.rat(".995") and S(0)>c.rat(".997")
    assert P(1,2)<c.rat(".04") and S(1,2)<c.rat(".01")
    assert P(1,1)<c.rat("1.02") and S(1,1)<c.rat(".01")
    assert P(0,3)*S(0)>P(1,1)*S(1,2)+2*S(1,3)
    assert N(0)<0<N(1)
    a,b=F(0),F(1)
    for _ in range(90):
        x=(a+b)/2
        if N(x)>0:b=x
        else:
            assert N(x)<0
            a=x
    x=c.hull(c.rat(a),c.rat(b))
    tau=(1+P(x))/(S(x)+x)
    assert c.rat(".99")<tau<1
    value=1/(1+gamma*tau**2)
    print(o,"x",c.dec(x,14),"tau",c.dec(tau,14),"V2",c.dec(value,14),
          "slope",c.dec(c.L/(c.D0**2*value),9))

    assert tau>P(0,1)
    assert c.rat('.7')<x<c.rat('.8')
    d0=(x-P(x))/(1+x)
    aa=(S(x)+x)/(1+x)-S(0)
    assert aa>2*gamma*d0>0
    assert 2*(1-S(0))/c.iv.sqrt(1+4*gamma)>(1-S(0)*tau)/c.iv.sqrt(1+gamma*tau**2)
    j1=value*(1-S(0)*tau)**2
    print(o,'V1',c.dec(j1,16),'slope1',c.dec(c.L/(c.D0**2*j1),4))
