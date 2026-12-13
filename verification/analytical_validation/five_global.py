"""Integer check for F46. Run whole_overlap.py and free_sites_certificate.py too."""
from math import isqrt
from fractions import Fraction as F
import json
from pathlib import Path
import certified_contact as c
if not __debug__:
    raise RuntimeError("assertions required")
def corners(x,y,d):
    assert -256<=x<y<=256 and y-x<=256 and abs(d)==1
    for i,j in [(x,x),(x,y),(y,y)]:
        assert 65536+i*j>0
        yield 256*(i+j),d*(65536-i*j),65536+i*j

def points(box,side,p,s):
    for (x,y),d,z in [(box[0],1,-1),(box[0],-1,-1),(box[1],1,1),(box[2],side,1)]:
        for l,r,h in corners(x,y,d):
            for v,P,S in ([(500000,p+i,s+j) for i in (-1,0) for j in (-1,0)]+
                [(250000,p//2+i,(s+1000000)//2+j) for i in (-2501,2501) for j in (-2200,700)]):
                yield (1000000*h,z*v*h,z*P*l,z*P*r,S*l,S*r)
    for d in [1,-1]:
        for i in range(-256,256,16):
            l,r,h=list(corners(i,i+16,d))[1]
            for v,P,S in [(0,0,997000),(0,0,1000000)]+[(45000,i,j) for i in (44775,45000) for j in (997000,1000000)]:
                yield (1000000*h,v*h,P*l,P*r,S*l,S*r)

def check(node,box,side,p,s):
    if isinstance(node[0],int):
        n,left,right=node
        assert 0<=n<3
        x,y=box[n]; m=(x+y)//2
        assert x<m<y
        return sum((check(branch,box[:n]+[pair]+box[n+1:],side,p,s)
                    for branch,pair in [(left,(x,m)),(right,(m,y))]),[])
    rows=[]
    den=0
    for a,b,u,v,w in node:
        assert all(type(i)==int for i in (a,b,u,v,w))
        assert w>0 and 25*(u*u+v*v)<=9*(a*a+b*b) and a*a+b*b>0
        A=isqrt((a+u)**2+(b+v)**2)+1
        B=isqrt((a-u)**2+(b-v)**2)+1
        rows.append((A+B,A-B,2*a,2*b,2*u,2*v,w))
        den+=4*w*(a*a+b*b)
    def value(h,d,x,y,l,r):
        return F(sum(w*(h*H+d*D+x*a+y*b+l*u+r*v)**2 for H,D,a,b,u,v,w in rows),den*h*h)
    return [max(value(*t) for t in points(box,side,p,s))]

data=json.loads(Path(__file__).with_name('five_witnesses.json').read_text())
assert F(2*256*52,65536+52**2)<F('.395')<F('.755')<F(2*256*117,65536+117**2)
for o,p,s,bound in [(20,499582,999572,106727),(40,498334,998336,106698)]:
    c.configure(o,o//4)
    assert p-1 < 10**6*c.De/c.D0 < p
    assert s-1 < 10**6*c.Se/(c.phi(75)+c.phi(75-o)) < s
    for side in [-1,1]:
        vals=check(data[str(o)][str(side)],[(52,117),(-256,256),(-256,256)],side,p,s)
        print(o,side,len(vals),float(max(vals)))
        assert max(vals)<F(bound,100000)
