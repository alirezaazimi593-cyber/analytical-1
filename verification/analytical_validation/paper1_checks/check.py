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
for i,(N,_,_,a,b) in enumerate(data):
    cells=next(row.split('|') for row in table.splitlines() if row.startswith('| '+N+' |'))
    assert cells[3+i//8].strip()==a+'–'+b
print('Table 1: all sixteen intervals matched')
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

# Check the typeset numerical rows and the inputs of Tables 2 to 5.
import sys
sys.path.insert(0,str(base.parent))
import pair_certificate as cert
import json
source=base.parents[2]/'manuscripts/paper-1-review'
md=(source/'article.md').read_text()
tex=(source/'article.tex').read_text()
for i in range(1,6):
    part=md.split('**Table '+str(i)+'.**')[0 if i==2 else 1]
    if i==2:part=part.split('### 8.5')[-1]
    else:part=part.split('\n\n',1)[1].split('\n\n')[0]
    cells=[[a.strip() for a in l.strip('|').split('|')] for l in part.splitlines() if l.startswith('|')][2:]
    assert len(cells)==[8,4,2,6,8][i-1]
    texpart=tex.split(r'\begin{table}')[i].split(r'\end{table}')[0]
    clean=lambda a:re.sub(r'\s+','',a.replace('–','--').replace(r'\%','%'))
    for row in cells:
        assert clean('&'.join(row)) in clean(texpart),row
        if i==2:
            for o,cost in zip((20,40),row[1:]):
                log=next(l for l in read('regressions').splitlines() if l.startswith(f'{o} {o//4} {row[0][1:]} ['))
                a,b=map(D,cost[1:-1].split(','))
                vals=list(map(D,re.findall(r'\d+\.\d+',log)))
                assert a<=vals[-4]<a+D('.01') and b-D('.01')<vals[-1]<=b
        if i==3:
            o=int(row[0].split(',')[0][1:])
            ledger=[l.split() for l in (base.parent/'pair_certificate_results.txt').read_text().splitlines() if l.startswith(str(o)+' ')]
            assert len(ledger)==int(row[5]) and int(ledger[0][1])==D(row[2])*10**6 and int(ledger[-1][2])==D(row[3])*10**6
            assert all(a[2]==b[1] for a,b in zip(ledger,ledger[1:]))
            assert D(row[3])*10000//D(row[4])==D(row[6][:-1])*100
        if i==4:
            w=next(w for w in json.loads((base.parent/('pair_'+row[0]+'.json')).read_text()) if w['micro']==D(row[1])*10**6)
            _,hi,lo,*_=cert.endpoint(w)
            a,b=map(int,row[2:])
            assert a<lo<a+1 and b-1<hi<b
        if i==5:
            selected=sorted((int(r[2]),float(r[6])) for r in rows if r[0]==row[0] and D(r[1])==D(row[1]) and r[5]=='strip')
            assert row[2:]==[f'{v:.9f}' if v<1 else f'{v:.2f}' for _,v in selected]
print('All five tables match both sources. Six endpoint enclosures recomputed.')
