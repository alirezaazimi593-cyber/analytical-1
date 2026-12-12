"""Generate the two manuscript panels from the archived continuum enclosures."""
from pathlib import Path
import re
import matplotlib.pyplot as plt
from matplotlib.ticker import ScalarFormatter

repo=Path(__file__).resolve().parents[1]
source=repo/'verification/analytical_validation'
def points(files):
    out=[]
    for file in files:
        for line in (source/file).read_text().splitlines():
            if line.startswith('N ') and ' R [' in line:
                n=int(line.split()[1])
                lo,hi=map(float,line.split(' R [')[1].strip(']').split(','))
                out.append((n,(lo+hi)/2,(hi-lo)/2))
    return sorted(out)

if __name__=='__main__':
    fig,(a,b)=plt.subplots(1,2,figsize=(8.4,3.45),layout='constrained')
    for label,files,color,marker in [
        ('20 mm, aligned',[f'certified_contact_results_{s}.txt' for s in ('small','middle','high')],'#183f77','o'),
        ('20 mm, half pitch',['odd_staggered_results.txt'],'#aa4d08','s'),
        ('40 mm, aligned',['alternate_geometry.txt'],'#167259','^')]:
        pts=points(files)
        x,y,err=zip(*pts)
        for ax,cut in [(a,0),(b,120)]:
            sel=[v for v in pts if v[0]>=cut]
            xx,yy,ee=zip(*sel)
            ax.errorbar(xx,yy,yerr=ee,color=color,marker=marker,linestyle='-',linewidth=1,
                        markersize=4,capsize=2,label=label)
    for ax in (a,b):
        ax.axhline(1,color='#555555',linestyle='--',linewidth=.9)
        ax.set_xscale('log',base=2)
        ax.xaxis.set_major_formatter(ScalarFormatter())
        ax.grid(axis='y',alpha=.22)
        ax.set_xlabel('Total connector count, N')
    a.set_ylabel('Normalized excess stiffness, R$_N$')
    b.set_ylabel('R$_N$, enlarged scale')
    b.set_xticks([128,256,512,1024])
    a.legend(frameon=False,fontsize=8)
    fig.savefig(repo/'manuscripts/connector-validation.png',dpi=190)
