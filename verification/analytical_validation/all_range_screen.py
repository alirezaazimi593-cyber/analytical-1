"""Directed arithmetic check of the all-design odd screen and ceiling brackets.
Uses the existing free-mode and Rayleigh formulas, not a contact solver.
"""
from finite_load_bounds import rat,dec,phi,sigma,s1,s2,D,q,b,t,nu,L,ceiling_trial
from mpmath import iv

if not __debug__:
    raise RuntimeError('Run with assertions enabled')

for overlap, clearance, jup in [('20','5','3.426'),('40','10','9.707')]:
    o,e,J=map(rat,(overlap,clearance,jup))
    a=b/2; D0=phi(a)-phi(a-o); De=phi(a-e)-phi(a-o+e)
    beta=2*D0**2+De**2
    Smin=2*phi((b-o)/2)
    assert (1-2*e/o)*(phi(a)+phi(a-o))>D0
    sig_u,d_u=ceiling_trial(overlap)
    Gamma=min(s1.a,s2.a)-sigma
    A2=b/((1-sig_u/s1)*D*2*(1-nu)*q*q)
    margin=Smin**2-beta-4*d_u*A2
    assert margin>0 and d_u<Gamma
    dlo=beta**2/(J+beta**2/Gamma)
    assert dlo>0 and dlo<d_u
    # For every target d<d_inv, K*(d) >= (2L/beta)*[d +
    # d^2*(1-d_u/Gamma)/(d_inv-d)]. The following constant
    # multiplies 1/(d_inv-d) for the asymptotic liminf.
    divconst=2*L/beta*dlo**2*(1-d_u/Gamma)
    assert divconst>0
    print('o eps',overlap,clearance)
    print('all-design odd margin',dec(margin))
    print('ceiling lower increment formula',dec(dlo))
    print('ceiling upper increment formula',dec(d_u))
    print('liminf (d_inv-d)*K lower constant',dec(divconst))
