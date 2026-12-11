"""Closed-transfer/disk checks for the vector two-strip model; no FE or intervals."""
import pytest
mp = pytest.importorskip('mpmath')

roots_legendre = pytest.importorskip('scipy.special').roots_legendre


class Model:
    def __init__(self):
        self.E, self.t, self.nu, self.width, self.L, self.a = map(
            mp.mpf, ['200000', '1.5', '.3', '150', '1000', '2'])
        E, t, nu, b, L, a = self.E, self.t, self.nu, self.width, self.L, self.a
        self.q = q = 2*mp.pi/L
        self.D = E*t**3/(12*(1-nu**2))
        self.C, self.mu = E*t/(1-nu**2), E*t/(2*(1+nu))

        def rates(chi):
            rm, rp = q*mp.sqrt(1-chi), q*mp.sqrt(1+chi)
            A = (chi+nu-1)*mp.cosh(rm*b/2)/((1+chi-nu)*mp.cosh(rp*b/2))
            return rm, rp, A

        def shear(chi):
            rm, rp, A = rates(chi)
            return (rm*(rm**2-(2-nu)*q*q)*mp.sinh(rm*b/2)
                    + A*rp*(rp**2-(2-nu)*q*q)*mp.sinh(rp*b/2))

        self.chi = mp.findroot(shear, (mp.mpf('.955'), mp.mpf('.98')))
        self.rm, self.rp, self.A = rates(self.chi)
        self.sigma = self.D*q*q*self.chi**2/t
        self.norm = mp.sqrt(L*t*q*q*mp.quad(
            lambda z: (mp.cosh(self.rm*z)+self.A*mp.cosh(self.rp*z))**2,
            [-b/2, b/2]))

    def M(self, r):
        z = self.a*mp.sqrt(r*r-self.q*self.q)
        return 2*mp.besseli(1, z)/z if z else mp.mpf(1)

    def phi(self, z, j=0, disk=True):
        f = mp.cosh if j % 2 == 0 else mp.sinh
        coeff = self.M(self.rm) if disk else 1
        coeff2 = self.M(self.rp) if disk else 1
        return (coeff*self.rm**j*f(self.rm*z)
                + self.A*coeff2*self.rp**j*f(self.rp*z))/self.norm

    def port(self, y, e, j=0):
        # Unitary real phase frame: axial port divided by i.
        p, q = self.phi(y-75, j), self.phi(y-205, j)
        dp, dq = self.phi(y-75, j+1), self.phi(y-205, j+1)
        return mp.matrix([[-e*self.q*p, -e*self.q*q], [-e*dp, -e*dq], [p, -q]])

    def V(self, e, sigma):
        # Translational membrane initial-stress work is principal order.
        S = sigma*self.t
        factor = self.L**3/(360*mp.pi**2*self.a**3)
        def j(u, axial):
            z = 1-u*u
            if axial:
                return u*u*z/(self.mu-S*z)+z*z/(self.C-S*z)+e*e/self.D*z*z
            return z*z/(self.mu-S*z)+u*u*z/(self.C-S*z)+e*e/self.D*u*u*z
        return mp.matrix([2*factor*mp.quad(lambda u: j(u, True), [-1,1]),
                          2*factor*mp.quad(lambda u: j(u, False), [-1,1]),
                          self.L**5*(2/self.D)/(14175*mp.pi**2*self.a**3)])

    def certificate(self, e):
        q, b, D, nu, t = self.q, self.width, self.D, self.nu, self.t
        cm = min(self.C*(1-nu), self.mu)
        J = 1+(q*b)**2+mp.mpf('1.2')+12/(q*b)**2
        U0 = 1/(mp.sqrt(D*(1-nu**2))*q*q)
        U1 = 1/(mp.sqrt(2*D*(1-nu))*q)
        U2 = 1/mp.sqrt(D)+nu*q*q*U0
        Mm = mp.sqrt(J)/(q*mp.sqrt(cm))
        Mm1 = mp.sqrt((1+mp.sqrt(J))**2+1)/mp.sqrt(cm)
        fac = 16/(mp.pi**2*self.a*self.L)
        C0 = mp.sqrt(fac*(Mm**2+(1+e*e*q*q)*U0**2+e*e*U1**2))
        C1 = mp.sqrt(fac*(Mm1**2+(1+e*e*q*q)*U1**2+e*e*U2**2))
        r0 = 4*C0*C0
        ap, am = mp.matrix([1, 1])/mp.sqrt(2), mp.matrix([1, -1])/mp.sqrt(2)
        def g(y, j=0): return self.port(y, e, j)*ap
        def Q(y): return mp.re((g(y).H*g(y))[0])
        sp, sm = 2*Q(145), 2*mp.norm(self.port(145, e)*am)**2
        a0, a1 = 2*C0*mp.sqrt(2)*C0*mp.sqrt(sp), 2*C1*mp.sqrt(2)*C0*mp.sqrt(sp)
        M0, M1 = mp.norm(g(145)), mp.norm(g(145, 1))
        gap, vq = Q(145)-Q(mp.mpf('142.5')), mp.diff(Q, mp.mpf('142.5'))
        blim = min(1/r0, (sm/sp-1)/(2*r0), M0/a0, gap/(12*M0*a0),
                   vq/(4*(M1*a0+2*M0*a1)))
        lam2 = self.E*t*t*(2*q)**2/12
        return min(lam2/2-self.sigma, sp/(2*r0), sp*blim/2), sp, sm

    def complement(self, d, n, e):
        q, D, C, mu, nu, t, b, a = (self.q, self.D, self.C, self.mu, self.nu,
                                     self.t, self.width, self.a)
        sigma = self.sigma+d
        B = mp.zeros(4)
        B[0, 1], B[1, 0], B[2, 3], B[3, 2] = 1, nu*q*q, -q, nu*q
        K = mp.diag([0, 1/D, 1/mu, 1/C])
        V = mp.diag([D*(1-nu**2)*q**4-sigma*t*q*q, 2*D*(1-nu)*q*q,
                     (C*(1-nu**2)-sigma*t)*q*q, -sigma*t*q*q])
        A8 = mp.zeros(8)
        A8[:4, :4], A8[:4, 4:], A8[4:, :4], A8[4:, 4:] = B, K, V, -B.T
        eigenvalues, X = mp.eig(A8)
        assert mp.norm(A8*X-X*mp.diag(eigenvalues)) < mp.mpf('1e-48')
        Xinv = X**-1
        def matfun(f): return X*mp.diag([f(v) for v in eigenvalues])*Xinv
        def prop(s): return matfun(lambda r: mp.exp(s*r))
        M = matfun(self.M)
        Finv = prop(b)[4:8, 0:4]**-1
        # The large homogeneous/pole term uses exact disk multipliers at mp
        # precision. Gauss nodes are binary64 only for the bounded triangle.
        nodes, weights = roots_legendre(n)
        half = mp.pi/2
        def weight(x): return 2*mp.sin(q*a*mp.cos(x))*mp.cos(x)/(mp.pi*a*q)
        uv = []
        for xx, wx in zip(nodes, weights):
            tt, wt = half*mp.mpf(float(xx)), half*mp.mpf(float(wx))
            ht, center = (tt+half)/2, (tt-half)/2
            for yy, wy in zip(nodes, weights):
                vv = center+ht*mp.mpf(float(yy))
                uv.append((a*(mp.sin(tt)-mp.sin(vv)),
                           wt*ht*mp.mpf(float(wy))*weight(tt)*weight(vv)))
        Tri = matfun(lambda r: mp.fsum(w*mp.exp(r*z) for z, w in uv))
        R = mp.zeros(6)
        for sign, centers in [(1, [135, 145]), (-1, [5, 15])]:
            P = mp.matrix([[-e*q, 0, sign, 0], [0, -e, 0, sign], [sign, 0, 0, 0]])
            source, obs = mp.zeros(8, 3), mp.zeros(3, 8)
            source[4:8, :] = P.T
            obs[:, :4] = P
            for i, y in enumerate(centers):
                for j, z in enumerate(centers):
                    ans = (obs*prop(y)*M)[:, :4]*Finv*(prop(b-z)*M*source)[4:8, :]
                    if i == j:
                        ans -= obs*Tri*source
                    elif y > z:
                        ans -= obs*prop(y-z)*M*M*source
                    R[3*i:3*i+3, 3*j:3*j+3] += ans/self.L
        T = mp.zeros(6, 2)
        T[:3, :], T[3:, :] = self.port(135, e), self.port(145, e)
        R += T*T.T/d  # subtract the negative pole, not its absolute value
        assert mp.norm(R-R.T) < mp.mpf('1e-20')
        assert max(abs(mp.im(x)) for x in R) < mp.mpf('1e-45')
        R = mp.matrix([[mp.re(R[i, j]) for j in range(6)] for i in range(6)])
        # Do not symmetrize. The positive-work check is a numerical diagnostic.
        assert min(mp.eigsy(R, eigvals_only=True)) > 0
        ta = T*mp.matrix([1, 1])/mp.sqrt(2)
        sp = (ta.T*ta)[0]
        def gg(budget): return mp.lu_solve(mp.eye(6)+budget*R, ta)
        budget = mp.findroot(lambda B: B*(ta.T*gg(B))[0]-d, (d/sp, 2*d/sp))
        g = gg(budget)[3:6]
        Q = (g.T*g)[0]
        V = self.V(e, sigma)
        C4 = 32*budget**2*(V[0]*g[0]**2+V[1]*g[1]**2)/Q
        C6 = 128*budget**2*V[2]*g[2]**2/Q
        return R, (2*budget, C4, C6)


@pytest.fixture(scope='module')
def model():
    with mp.workdps(60):
        yield Model()


def test_fundamental_and_disk(model):
    m = model
    assert abs(m.sigma-mp.mpf('1.49383302207126220752824')) < mp.mpf('1e-22')
    for r in (m.rm, m.rp):
        a, q = m.a, m.q
        direct = mp.quad(lambda x: 2*mp.sin(q*a*mp.cos(x))*mp.cos(x)
                         *mp.exp(r*a*mp.sin(x))/(mp.pi*a*q), [-mp.pi/2, mp.pi/2])
        assert abs(m.M(r)-direct) < mp.mpf('1e-50')


def test_parity_and_exposure_radius(model):
    m = model
    for e in (mp.mpf(0), m.t/2):
        rad, sp, sm = m.certificate(e)
        assert rad > mp.mpf('1e-9') and sm > sp > 0
        T = mp.zeros(6, 2)
        T[:3, :], T[3:, :] = m.port(135, e), m.port(145, e)
        P = mp.matrix([[1, 1], [1, -1]])/mp.sqrt(2)
        E = P.T*T.T*T*P
        assert abs(E[0, 1]) < mp.mpf('1e-50')
        assert abs(E[0, 0]-sp) < mp.mpf('1e-50')
        assert abs(E[1, 1]-sm) < mp.mpf('1e-50')
        # Positive slopes away from the center of the free trace (not a proof
        # from sampling; the exact convexity argument is in the document).
        ap = P[:, 0]
        for y in (141, 143, 145):
            g, gp = m.port(y, e)*ap, m.port(y, e, 1)*ap
            assert mp.re((g.H*gp)[0]) > 0
    assert min(m.C*(1-m.nu), m.mu)/(mp.mpf('18.2')*m.t) > 4000


def test_mechanical_slope_injectivity(model):
    m = model
    for y in (135, 140, 145):
        T = m.port(y, m.t/2)
        assert abs(mp.det(T[:2, :])) > mp.mpf('1e-12')


def test_fixed_target_disk_compliance(model):
    m = model
    d = mp.mpf('1e-9')
    refs = [('0.0003742275733799069050528', '0', '0.1295560225923189790765'),
            ('0.0001282643135646614274513', '9.283962367872299400811445e-8',
             '0.005216362791817290482812')]
    for e, expected in zip((mp.mpf(0), m.t/2), refs):
        R20, results20 = m.complement(d, 20, e)
        R40, results40 = m.complement(d, 40, e)
        assert mp.norm(R20-R40) < mp.mpf('1e-16')
        for got, got2, ref in zip(results20, results40, expected):
            assert abs(got-got2) < mp.mpf('1e-17')
            assert abs(got2-mp.mpf(ref)) < mp.mpf('1e-16')*max(1, abs(got2))
        assert abs(mp.im(results40[1])) < mp.mpf('1e-45')
        assert (results40[1] == 0) if e == 0 else (mp.re(results40[1]) > 0)


def test_derivative_fractional_curvature(model):
    # Independent check in direct purchased-budget coordinates.
    u = mp.matrix([1, 1, 1])/mp.sqrt(3)
    v = mp.matrix([1, -1, 0])/mp.sqrt(2)
    w = mp.matrix([1, 1, -2])/mp.sqrt(6)
    hc = mp.matrix([1, 1, -2])
    assert abs((u.T*mp.diag(hc)*u)[0]) < mp.mpf('1e-50')
    assert abs((u.T*mp.diag(hc)*v)[0]) < mp.mpf('1e-50')
    assert abs((v.T*mp.diag(hc)*v)[0]-1) < mp.mpf('1e-50')
    elastic_curvature = (u.T*mp.diag([h*h for h in hc])*u)[0]
    schur_curvature = (u.T*mp.diag(hc)*w)[0]**2
    kc = elastic_curvature+schur_curvature
    assert abs(kc-4) < mp.mpf('1e-50')
    assert abs(9*2**(-mp.mpf(2)/3)*kc**(mp.mpf(1)/3)-9) < mp.mpf('1e-50')


def test_rectangular_budget_hessian(model):
    R = mp.matrix([[2, mp.mpf('.3')], [mp.mpf('.3'), 1]])
    T = mp.matrix([[1], [2]])
    K = mp.diag([1, 2])
    H = mp.diag([mp.mpf('.4'), -mp.mpf('.2')])
    G = (mp.eye(2)+R*K)**-1*T
    exact = -2*(G.T*H*(mp.eye(2)+R*K)**-1*R*H*G)[0]
    def work(t):
        Kt = K+t*H
        return (T.T*(mp.eye(2)+Kt*R)**-1*Kt*T)[0]
    assert exact < 0
    assert abs(mp.diff(work, 0, 2)-exact) < mp.mpf('1e-50')
