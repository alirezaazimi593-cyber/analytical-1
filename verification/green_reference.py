"""Free-edge Kirchhoff–Love strip compliance with a certified long-wave fallback."""
import numpy as np
from verification.green_enclosure import float_response, green_enclosure


def _kinematics(q, sigma, b, t, E, nu):
    q = abs(float(q))
    if not np.all(np.isfinite([q, sigma, b, t, E, nu])):
        raise ValueError("Material, geometry, stress and wave number must be finite")
    if not (q > 0 and b > 0 and t > 0 and E > 0 and -1 < nu < 0.5 and sigma >= 0):
        raise ValueError("Invalid geometry, material, compression or wave number")
    D = E * t**3 / (12 * (1 - nu**2))
    chi = np.sqrt(sigma * t / D) / q
    return q, D, chi


def _parameters(q, sigma, b, t, E, nu):
    q, D, chi = _kinematics(q, sigma, b, t, E, nu)
    if chi >= 1:
        raise ValueError("The strip reference requires chi < 1")
    a, c = np.sqrt(1 - chi), np.sqrt(1 + chi)
    separation = 2 * chi / (a + c)
    width = q * b

    def difference(distance, power):
        # Divided difference of r**power * exp(-r*distance), including a == c.
        time_factor = (distance if separation == 0 else
                       -np.expm1(-separation * distance) / separation)
        if power == -1:
            polynomial = 1 / (a * c)
        else:
            polynomial = -sum(c**(power - j - 1) * a**j for j in range(power))
        return np.exp(-a * distance) * (polynomial + c**power * time_factor)

    def basis(y, order):
        entries = []
        for distance, sign in ((y, -1), (width - y, 1)):
            entries.extend(((sign * a)**order * np.exp(-a * distance),
                            sign**order * difference(distance, order)))
        return np.array(entries)

    def kernel(y, z, order, side=None):
        distance = abs(y - z)
        if y == z and order >= 3 and side is None:
            raise ValueError("One-sided derivative required at source")
        sign = (side or 1) if y == z else np.sign(y - z)
        return (-sign)**order * difference(distance, order - 1) / (2 * (a + c))

    def boundary_rows(y):
        return [basis(y, 2) - nu * basis(y, 0),
                basis(y, 3) - (2 - nu) * basis(y, 1)]

    boundary_matrix = np.array(boundary_rows(0) + boundary_rows(width))
    return q, D, width, basis, kernel, boundary_matrix


def _points(points, width):
    points = np.asarray(points, dtype=float)
    if points.ndim != 1 or not np.all((points >= 0) & (points <= width)):
        raise ValueError("Points must be a one-dimensional array in [0,b]")
    return points


def _fast_parameters(q, sigma, b, t, E, nu):
    q, _, chi = _kinematics(q, sigma, b, t, E, nu)
    if chi >= 1 or q * b < .25:
        return None
    parameters = _parameters(q, sigma, b, t, E, nu)
    if np.linalg.cond(parameters[-1]) * np.finfo(float).eps > 1e-8:
        return None
    return parameters


def green_matrix(q, sigma, points, b=150., t=1.5, E=200000., nu=.3,
                 *, reproduce_old_bug=False):
    """Raw response, including the limits of source loads on either free edge."""
    points = _points(points, b)
    parameters = _fast_parameters(q, sigma, b, t, E, nu)
    if parameters is None:
        if reproduce_old_bug:
            raise ValueError("Historical defect reproduction requires the resolved decay branch")
        return float_response(q, sigma, points, b, t, E, nu)
    q, D, width, basis, kernel, matrix = parameters
    stations = q * points
    result = np.empty((len(stations), len(stations)))
    for j, z in enumerate(stations):
        left_side = 1 if reproduce_old_bug and z == 0 else -1
        rhs = []
        for edge, side in ((0, left_side), (width, 1)):
            rhs.extend((kernel(edge, z, 2, side) - nu * kernel(edge, z, 0, side),
                        kernel(edge, z, 3, side) - (2 - nu) * kernel(edge, z, 1, side)))
        correction = np.linalg.solve(matrix, rhs)
        for i, y in enumerate(stations):
            result[i, j] = (kernel(y, z, 0) - basis(y, 0) @ correction) / (D * q**3)
    return result


def boundary_force_response(q, sigma, points, edge, b=150., t=1.5,
                            E=200000., nu=.3):
    """Resolve a unit edge force by homogeneous decays or enclosed transfer."""
    points = _points(points, b)
    parameters = _fast_parameters(q, sigma, b, t, E, nu)
    if edge not in ("left", "right"):
        raise ValueError("edge must be left or right")
    if parameters is None:
        source = 0 if edge == "left" else b
        return float_response(q, sigma, points, b, t, E, nu, sources=[source])[:, 0]
    q, D, _, basis, _, matrix = parameters
    stations = q * points
    rhs = np.zeros(4)
    if edge == "left":
        rhs[1] = 1
    else:
        rhs[3] = -1
    coefficients = np.linalg.solve(matrix, rhs)
    return np.array([basis(y, 0) @ coefficients / (D * q**3) for y in stations])
