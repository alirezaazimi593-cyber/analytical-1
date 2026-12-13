from flint import arb as R, arb_poly as P, arb_mat, ctx
from math import comb
import json, sys

ctx.prec = int(sys.argv[1]) if __name__ == "__main__" and len(sys.argv) > 1 else 320
x = P([0, 1])
D = R(56250) * 100 / 91
q = R.pi() / 500
nu = R(3) / 10
base = R("1.4938330220712622075282402412355", "5e-31")
T = [P([1]), x]
for _ in range(31):
    T.append(2 * x * T[-1] - T[-2])
B = [T[0], x] + [t.integral().integral() for t in T[:31]]


def integ(p):
    a = p.integral()
    return (a(1) - a(-1)) * 75


def field(data):
    o = data["o"]
    d = R(data["micro"]) / 1000000
    sig = base + d
    f = []
    A = R(0)
    G = R(0)
    for m, row in enumerate(data["u"]):
        u = sum((a * R(v) for a, v in zip(B, row)), P([]))
        du = u.derivative() * (R(1) / 75)
        dd = du.derivative() * (R(1) / 75)
        k = q * m
        A += (
            2000
            * D
            * integ(
                (dd - nu * k * k * u) ** 2
                + (1 - nu**2) * k**4 * u * u
                + 2 * (1 - nu) * k * k * du * du
            )
        )
        G += 3000 * k * k * integ(u * u)
        f.append(
            u(1 + 2 * o * (x - 1) * (R(1) / 150))
            + (-1) ** m * u(1 - 2 * o * x * (R(1) / 150))
        )
    return f, G * sig - A, G


def bern(a, n):
    return [
        sum(a[j] * comb(i, j) / comb(n, j) for j in range(i + 1)) for i in range(n + 1)
    ]


def split(v):
    l = []
    r = []
    while v:
        l.append(v[0])
        r.append(v[-1])
        v = [(a + b) / 2 for a, b in zip(v, v[1:])]
    return l, r[::-1]


def check(A, depth=0):
    if all(v > 0 for row in A for v in row):
        return 1
    if depth >= 36 or A[0][0] < 0:
        raise ValueError(depth, A[0][0])
    return sum(
        check(list(zip(*side)), depth + 1) for side in zip(*(split(row) for row in A))
    )


def positive(f):
    # theta coordinate (1+cos theta)/2
    V = [bern(a, 32) for a in f]
    pol = [a(2 * x - 1) * (R(2).sqrt() if m else 1) for m, a in enumerate(T[:25])]
    return check(
        [bern(sum((a * b for a, b in zip(pol, row)), P([])), 24) for row in zip(*V)]
    )


def green(m, sig, loc):
    k = q * m
    W = 150 * k
    z = (sig * 3 / (2 * D)).sqrt() / k
    a = (1 - z).sqrt()
    c = (1 + z).sqrt()

    def basis(s, j):
        return [
            r**j * (r * (s - h)).exp() for r, h in [(-a, 0), (-c, 0), (a, W), (c, W)]
        ]

    def free(dist, j, side):
        return (
            side**j
            * (
                (-a) ** j * (-a * dist).exp() / (2 * a)
                - (-c) ** j * (-c * dist).exp() / (2 * c)
            )
            / (c * c - a * a)
        )

    A = []
    for y in (R(0), W):
        for j, h in [(2, nu), (3, 2 - nu)]:
            A.append([u - h * v for u, v in zip(basis(y, j), basis(y, j - 2))])
    inv = arb_mat(A).inv()
    B0 = [basis(k * y, 0) for y in loc]
    cols = []
    for u in loc:
        rhs = []
        for dist, side in ((k * u, -1), (k * (150 - u), 1)):
            for j, h in [(2, nu), (3, 2 - nu)]:
                rhs.append([-(free(dist, j, side) - h * free(dist, j - 2, side))])
        co = (inv * arb_mat(rhs)).entries()
        cols.append(
            [
                (free(k * abs(y - u), 0, 1) + sum(r * v for r, v in zip(co, row)))
                / (D * k**3)
                for y, row in zip(loc, B0)
            ]
        )
    return cols


def score(data, f, n):
    o = data["o"]
    sig = base + R(data["micro"]) / 1000000
    r = [a(R(1) / 4) for a in f]
    h = sum(a * a for a in r).sqrt()
    r = [z / h / (R(2).sqrt() if i else 1) for i, z in enumerate(r)]
    pr = data["pr"]
    mass = sum(R(z) for j, k, z in pr)
    ids = sorted({40, 120} | {i for j, k, z in pr for i in (j, 160 - j)})
    y = [R(j) * o / 160 for j in ids]
    loc = [150 - o + j for j in y]
    v = [n - abs(i) for i in range(1 - n, n)]
    ans = R(0)
    for m in range(len(v)):
        lam = R(sum(a * b for a, b in zip(v, v[m:]))) / sum(a * a for a in v)
        s = {i: R(0) for i in ids}
        if m < len(r):
            s[40] += r[m]
        for j, k, z in pr:
            s[j] -= R(z) * r[0] / mass * (R.pi() * k * m / 768).cos()
        w = [(s[i] + (-1) ** m * s[160 - i]) / 2 for i in ids]
        if m == 0:
            mat = [[abs(i - j) ** 3 / (6000 * D) for j in y] for i in y]
        else:
            mat = green(m, sig, loc)
        ans -= (
            lam**4
            * (R(4) / 1000 if m else 1)
            * sum(a * b * c for a, row in zip(w, mat) for b, c in zip(w, row))
        )
    assert ans > 0
    return 1 / ans


def endpoint(data):
    o = data["o"]
    d = data["micro"]
    assert len(data["u"]) == 25 and all(len(a) == 33 for a in data["u"])
    assert all(
        isinstance(j, int) and 0 <= j <= 160 and R(v) > 0 for j, k, v in data["pr"]
    )
    assert data["n"] > 1
    f, e, G = field(data)
    f[0] += R(data["lift"])
    # Constant opening correction costs no free energy.
    boxes = positive(f)
    K = score(data, f, data["n"])
    g = [a((1 + 2 * x) * R(".25")) for a in f]
    h2 = sum(a[0] ** 2 for a in g)
    assert h2 > 0 and e > 0 and G > 0
    # x = (y-epsilon)/width. S_x acts by 1-2x on odd harmonics.
    norm = sum(a * a for a in g) * (1 / h2)
    slope = norm.right_shift(1)
    delta = sum(
        ((a * (1 - 2 * x) if m % 2 else a).right_shift(1)) ** 2 for m, a in enumerate(g)
    ) * (1 / h2)

    def upper(p, l, r):
        return max(v.upper() for v in bern(p(l + (r - l) * x), p.degree()))

    boxes1 = []
    for i in range(16):
        l = R(i) / 32
        r = l + R(1) / 32
        boxes1.append((upper(slope, l, r), upper(delta, l, r), upper(norm, l, r), l, r))
    assert K > e / h2
    return d, K, e / h2, G / (1000000 * h2), boxes1, boxes


def margin(o, trial, other):
    d, K, k, s, boxes, _ = trial
    j, U = other[:2]
    lo = (k + s * min(0, j - d)).lower()
    if not lo > 0:
        return R(1000)
    E = max((K - k).upper(), (U - k - s * (j - d)).upper())
    c = ((R(o) / 2) ** 3 * 2 / (3 * D * 1000 * (1 - nu**2) * R(".72"))).sqrt()
    return max(
        (
            m
            + 2 * (E * (v / lo + c * c * (1 - l) ** 2 * z)).sqrt()
            + E * (c / lo.sqrt() + c * c * r * (1 - l) ** 2)
        ).upper()
        for m, v, z, l, r in boxes
    )


if __name__ == "__main__":
    from pathlib import Path

    if not __debug__:
        raise RuntimeError("Enable assertions")
    ctx.prec = int(sys.argv[1]) if len(sys.argv) > 1 else 320
    assert ctx.prec >= 320
    assert 1 - (base + R(".021014")) / (4 * D * (1 - nu**2) * q * q / (R(3) / 2)) > R(
        ".72"
    )
    assert (D * (1 - nu**2) * q * q + 2 * D * (1 - nu) * (R.pi() / 150) ** 2) / (
        R(3) / 2
    ) > 4 * D * (1 - nu**2) * q * q / (R(3) / 2)
    for o, start, end, cap in [(20, 20055, 20858, 21014), (40, 14470, 15760, 15981)]:
        data = json.loads(Path(__file__).with_name(f"pair_{o}.json").read_text())
        assert all(a["o"] == o and type(a["micro"]) == int for a in data)
        rows = list(map(endpoint, data))
        assert rows[0][0] == start and rows[-1][0] == end
        for a, b in zip(rows, rows[1:]):
            assert a[0] < b[0]
            m1, m2 = margin(o, a, b), margin(o, b, a)
            m = min(m1, m2)
            assert m < R("-.005"), (a[0], b[0], m)
            print(o, a[0], b[0], "trial", a[0] if m1 < m2 else b[0], "upper", m.str(8))
        print(
            "overlap",
            o,
            "closed intervals",
            len(rows) - 1,
            "positive contact boxes",
            sum(z[-1] for z in rows),
            "coverage floor bp",
            10000 * end // cap,
        )
