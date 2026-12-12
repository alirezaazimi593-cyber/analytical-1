"""Directed offset-sensitive two-row Schur check at a prescribed stress.

The input phase is a fraction of one grid pitch; n is the count on each row.
No fitted stiffness, assumed reflection sector or parity of n is required.
"""
from fractions import Fraction
import certified_contact as c


def interval_grid(data,n,shift):
    if n<3:
        raise ValueError('The two critical phase residues must be distinct')
    shift=Fraction(shift)
    re=im=diag=c.I(0)
    for m in range(1+( (-data.M-1+n-1)//n)*n,data.M+1,n):
        j=abs(m)-1
        diag+=(data.cc[j]+data.co[j])/2
        mixed=(-1 if abs(m)%2 else 1)*(data.cc[j]-data.co[j])/2
        angle=2*c.iv.pi*c.rat((shift*((m-1)//n))%1)
        re+=mixed*c.iv.cos(angle)
        im+=mixed*c.iv.sin(angle)
    # Both ends of the Hermitian tail are scalar matrices. The phase map is
    # unitary on each alias, so the same Loewner sandwich survives any offset.
    start=data.M+1
    tail=data.Cc*(c.tail3(start+(1-start)%n,n)+c.tail3(start+(-1-start)%n,n))
    u,v=c.ph[1:3]
    base=(u*u+v*v)/data.d-diag
    # Rationalize the small eigenvalue to avoid subtracting two large roots.
    off=2*u*v/data.d-re
    mod=c.iv.sqrt(off*off+im*im)
    nominal=(base*base-mod*mod)/(base+mod)
    den=c.hull(nominal-data.plus*tail,nominal-data.minus*tail)
    assert den>0
    return 2*c.L/den


if __name__=='__main__':
    from bilateral_comparison import grid_bilateral
    d=c.Data(M=1200)
    for n in (4,7,16,31,128):
        for shift in (Fraction(0),Fraction(1,4),Fraction(1,2)):
            k=interval_grid(d,n,shift)
            if shift==Fraction(n%2,2):
                old=2*c.L*grid_bilateral(d,n,shift)
                assert k.a<=old.b and old.a<=k.b
            print('N',2*n,'pitch fraction',str(shift),'bilateral budget',c.dec(k,22),flush=True)
