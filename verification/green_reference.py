"""Independent high-q Kirchhoff-Love Green reference; not the original benchmark."""
import numpy as np


def _parameters(q, sigma, b, t, E, nu):
    q = abs(float(q))
    D = E*t**3/(12*(1-nu**2))
    if not (b > 0 and t > 0 and E > 0 and -1 < nu < 0.5 and q > 0 and sigma > 0):
        raise ValueError("Expected positive geometry, compression and q")
    chi = np.sqrt(sigma*t/D)/q
    if not 0 < chi < 1:
        raise ValueError("Reference supports only separated real roots")
    a, c = np.sqrt(1-chi), np.sqrt(1+chi)
    B = q*b
    rates = np.array([-a, -c, a, c])

    def basis(y, n):
        return rates**n*np.exp(rates*np.array([y,y,y-B,y-B]))

    def kernel(y, z, n, side=None):
        delta = y-z
        if delta == 0 and n >= 3 and side is None:
            raise ValueError("One-sided derivative required at source")
        sg = np.sign(delta) if side is None else side
        return sg**n*((-a)**n*np.exp(-a*abs(delta))/(2*a)
                      -(-c)**n*np.exp(-c*abs(delta))/(2*c))/(c*c-a*a)

    BC = np.array([basis(0,2)-nu*basis(0,0),
                   basis(0,3)-(2-nu)*basis(0,1),
                   basis(B,2)-nu*basis(B,0),
                   basis(B,3)-(2-nu)*basis(B,1)])
    return q,D,B,basis,kernel,BC


def green_matrix(q, sigma, points, b=150., t=1.5, E=200000., nu=.3,
                 *, reproduce_old_bug=False):
    """Raw reciprocal matrix, dimensionless-coordinate correction, no symmetrization."""
    q,D,B,basis,g,BC = _parameters(q,sigma,b,t,E,nu)
    p = np.asarray(points,dtype=float)
    if p.ndim != 1 or not np.all((p >= 0) & (p <= b)):
        raise ValueError("Points must be a 1D array in [0,b]")
    p = p*q
    out = np.empty((len(p),len(p)))
    for j,z in enumerate(p):
        left = 1 if reproduce_old_bug and z == 0 else -1
        rhs = np.array([g(0,z,2,left)-nu*g(0,z,0,left),
                        g(0,z,3,left)-(2-nu)*g(0,z,1,left),
                        g(B,z,2,1)-nu*g(B,z,0,1),
                        g(B,z,3,1)-(2-nu)*g(B,z,1,1)])
        co = np.linalg.solve(BC,rhs)
        for i,y in enumerate(p):
            out[i,j] = (g(y,z,0)-basis(y,0)@co)/(D*q**3)
    return out


def boundary_force_response(q, sigma, points, edge, b=150., t=1.5,
                            E=200000., nu=.3):
    """Independent direct homogeneous BVP with unit external edge force."""
    q,D,B,basis,_,BC = _parameters(q,sigma,b,t,E,nu)
    rhs = np.zeros(4)
    if edge == "left":
        rhs[1] = 1
    elif edge == "right":
        rhs[3] = -1
    else:
        raise ValueError("edge must be left or right")
    co = np.linalg.solve(BC,rhs)
    return np.array([basis(q*y,0)@co/(D*q**3) for y in points])
