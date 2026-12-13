"""Read logged outputs, match printed Table 1 and compare independent grids."""
from pathlib import Path
from decimal import Decimal as D
import re, math
if not __debug__:raise RuntimeError('enable assertions')
base=Path(__file__).resolve().parent
def read(name): return (base/(name+'.txt')).read_text()
table=(base.parents[2]/'manuscripts/paper-1-review/article.md').read_text().split('**Table 1.**')[1].split('\n\nAt 64')[0]
data=re.findall(r'^N (\d+) Kgrid \[(.*?), (.*?)\] R \[(.*?), (.*?)\]',read('intervals'),re.M)
assert len(data)==16
for N,_,_,a,b in data[:8]:
    assert any(row.startswith('| '+N+' |') and a+'–'+b in row for row in table.splitlines())
print('Table 1: all eight intervals matched')
for block in read('refinement').split('===grid')[1:]:
    o=block.split('-')[0]
    rows=re.findall(r'^N (\d+) K (\S+) (\S+) .*? R (\S+) (\S+) ',block,re.M)
    assert len(rows)==8
    for (N,l,u,x,y),(n,a,b,c,d) in zip(rows,data[:8] if o=='20' else data[8:]):
        assert n==N and D(l)<=D(a)<=D(b)<=D(u)
        assert D(x)<=D(d) and D(c)<=D(y)
    print(block.splitlines()[0], 'eight budget containments and ratio overlaps')
rows=[l.split() for l in read('ritz').splitlines()]
assert len(rows)==160 and all(len(r)==18 and r[12] in ('Solved','AlmostSolved') for r in rows)
print('Solved',sum(r[12]=='Solved' for r in rows),'AlmostSolved',sum(r[12]=='AlmostSolved' for r in rows))
print('max primal, dual, complementarity product, worst scaled gap',*[max(abs(float(r[j])) for r in rows) for j in [16,17,15]],min(float(r[13]) for r in rows))
for r in rows:
    if r[5]!='strip' or r[2]!='24':continue
    costs={u[5]:float(u[6]) for u in rows if u[:3]==r[:3]}
    print(r[0],r[1], 'strip',r[6],'pair relative spread',abs(costs['pair']/costs['strip']-1),'inward ratio',costs['inward']/costs['pair'])
    if r[1]=='1e-06':
        ref=re.findall(r'Kinf \[(.*?),',read('intervals'))[int(r[0]=='40')]
        print('relative onset budget discrepancy',abs(float(r[6])/float(ref)-1))
lp=[r.split() for r in read('scores').splitlines() if r.startswith('translationLP')]
assert len(lp)==8
print('max LP objective error',max(abs(float(r[5])-1) for r in lp))
for l in read('scores').splitlines():
    if l.startswith('translation'):continue
    low=float(l.split(' trial ')[1].split()[0])
    high=min(map(float,l.split('costs ')[1].split(' balance')[0].split()))
    assert 0<low<high<math.inf
    print(*l.split()[:3],low,high,high/low-1)
