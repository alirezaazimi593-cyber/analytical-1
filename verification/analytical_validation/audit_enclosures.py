"""Audit published differences with outward decimal endpoints as exact rationals."""
from fractions import Fraction as F
from pathlib import Path
import re
from certified_contact import iv,rat,hull,dec

HERE=Path(__file__).parent
PAIR=re.compile(r'\[([-0-9.]+), ([-0-9.]+)\]')
def pairs(line):
    return [tuple(map(F,p)) for p in PAIR.findall(line)]

def read(path):
    text=path.read_text(encoding='utf-8-sig').splitlines()
    ref,coef=pairs(next(s for s in text if s.startswith('d ')))
    out={}
    for line in text:
        if not line.startswith('N '): continue
        n=int(line.split()[1])
        grid,printed=pairs(line)
        diff=(grid[0]-ref[1],grid[1]-ref[0])
        assert diff[0]>0 and coef[0]>0
        ratio=(n**3*diff[0]/coef[1],n**3*diff[1]/coef[0])
        # Endpoints were printed independently and rounded outwards.
        # Intersect the two valid enclosures instead of requiring equality.
        result=(max(ratio[0],printed[0]),min(ratio[1],printed[1]))
        assert result[0]<=result[1]
        out[n]=diff
    return out

if __name__=='__main__':
    d={}
    for family in ('small','middle','high'):
        d.update(read(HERE/f'certified_contact_results_{family}.txt'))
    for other in ('odd_staggered_results.txt','alternate_geometry.txt'):
        read(HERE/other)
    for n in sorted(d):
        if 2*n not in d: continue
        lo=d[n][0]/d[2*n][1]
        hi=d[n][1]/d[2*n][0]
        p=iv.ln(hull(rat(lo),rat(hi)))/iv.ln(2)
        print('N',n,'to',2*n,'effective exponent',dec(p,7))
