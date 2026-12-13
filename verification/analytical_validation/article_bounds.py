"""Finite-target bounds in Section 8.5. Run rigid_square_certificate.py first.
Stress in MPa and total stiffness in N/mm. Assertions must be enabled.
"""
import certified_contact as c

if not __debug__:
    raise RuntimeError("Run with assertions enabled")

for o, e, cap in [(20, 5, ".021014"), (40, 10, ".015981")]:
    c.configure(o, e)
    upper = c.rat(cap)
    higher = 4*c.D*(1-c.nu**2)*c.q**2/c.t
    gap = min(c.GAP.a, higher.a) - c.sigma
    assert 0 < upper < gap
    a = c.rat(75)
    total = c.phi(a)+c.phi(a-o)
    assert o*c.phi(a-o/2,1)/c.D0 > c.rat(".995")
    assert o*(c.phi(a,1)-c.phi(a-o,1))/(2*total) < c.rat(".01")
    assert abs(-c.De/c.D0+c.Se/(2*total)) < c.rat(".01")
    assert c.De/c.D0+c.Se/(2*total) > c.rat(".98")
    assert c.rat(".76")**2*(1+(c.D0/total)**2) < c.rat(".79")**2
    # Check the endpoint-only relaxation against an interior point.
    defect = (c.phi(a-o+1)+c.phi(a-1))/total + (c.phi(a-o+1)-c.phi(a-1))/c.D0 - c.rat(2)/o
    assert defect > 0
    print("endpoint test defect at 1 mm", o, c.dec(defect, 10))
    for level in (".001", ".005", ".010", ".014"):
        d = c.rat(level)
        assert 0 < d < upper and c.sigma+d < c.D*c.q**2/c.t
        green = c.green(1, c.sigma+d)
        stable = [[green[i][j]+c.ph[i]*c.ph[j]/d for j in range(4)] for i in range(4)]
        def compliance(sign):
            z = (0, 1, sign, 0)
            return c.work(stable, z, z)
        Cminus, Cplus = compliance(-1), compliance(1)
        even = c.De**2-d*Cminus
        odd = c.Se**2-d*Cplus
        assert Cminus > 0 and Cplus > 0 and even > 0 and odd > 0
        lower = 2*c.L*d/c.Bfr * (1+d*(1-upper/gap)/(upper-d))
        higher_budget = 2*c.L*d / min((2*even).a, odd.a)
        assert lower < higher_budget
        print(o, e, level, c.dec(lower, 5), c.dec(higher_budget, 5))
