"""Cross-check this edition. Python 3.10+, standard library, no network calls."""
from decimal import Decimal as D, localcontext
from pathlib import Path
from fractions import Fraction as F
import re

if not __debug__:
    raise RuntimeError("Enable Python assertions")
here = Path(__file__).resolve().parent
root = here.parents[1]
data = root / "verification/analytical_validation"
logs = data / "paper1_checks"


def read(path):
    return path.read_text(encoding="utf-8")


def normal(s):
    return re.sub(r"\s+", "", s.replace("–", "--").replace(r"\%", "%"))


def math_text(s):
    for command in (r"\left", r"\right", r"\,", r"\quad", r"\!"):
        s = s.replace(command, "")
    return normal(s)


md, tex = [], []
for stem, expected in (("article", 84), ("supplement", 231)):
    m, t = (read(here / (stem + ext)) for ext in (".md", ".tex"))
    left = re.findall(r"\$\$(.*?)\$\$", m, re.S)
    right = re.findall(r"^\\\[(.*?)\\\]", t, re.M | re.S)
    assert len(left) == len(right) == expected
    for i, (x, y) in enumerate(zip(left, right)):
        assert math_text(x) == math_text(y), (stem, i, x, y)
    assert m.count("$") % 2 == t.count("$") % 2 == 0
    stack = []
    for kind, name in re.findall(r"\\(begin|end)\{([^}]+)\}", t):
        if kind == "begin":
            stack.append(name)
        else:
            assert stack.pop() == name, (stem, name)
    assert not stack
    assert re.findall(r"\\tag\{([^}]+)\}", m) == re.findall(r"\\tag\{([^}]+)\}", t)
    md.append(m)
    tex.append(t)
    print(stem, len(left), "matching displays")

refs = re.findall(r"\\bibitem\{(ref\d+)\}", tex[0])
used = [x for c in re.findall(r"\\cite\{([^}]+)\}", tex[0]) for x in c.split(",")]
assert len(set(refs)) == len(refs) == 18 and used == refs
assert re.findall(r"https://doi.org/([^)]*)\)", md[0]) == re.findall(
    r"https://doi.org/([^}]*)\}", tex[0])
assert len(re.findall(r"^## Appendix [A-Z]\.", md[1], re.M)) == 26
# Compare inline mathematics in the shear sections as well as displays.
for i, hm, ht, endm, endt in (
    (0, "### 2.3 ", r"\subsection{When shear transfer", "## 3. ", r"\section{Free mode"),
    (0, "### 8.7 ", r"\subsection{How shear transfer", "### 8.8 ", r"\subsection{A fixed target"),
    (0, "### 8.8 ", r"\subsection{A fixed target", "### 8.9 ", r"\subsection{A strip with"),
    (0, "### 8.9 ", r"\subsection{A strip with", "### 8.10 ", r"\subsection{Identifying the occupied"),
    (0, "### 8.10 ", r"\subsection{Identifying the occupied", "### 8.11 ", r"\subsection{How much stiffness"),
    (0, "### 8.11 ", r"\subsection{How much stiffness", "### 8.12 ", r"\subsection{Row placement"),
    (0, "### 8.12 ", r"\subsection{Row placement", "### 8.13 ", r"\subsection{A bound at arbitrary"),
    (0, "### 8.13 ", r"\subsection{A bound at arbitrary", "### 8.14 ", r"\subsection{How much normal"),
    (0, "### 8.14 ", r"\subsection{How much normal", "### 8.15 ", r"\subsection{A spectral price"),
    (0, "### 8.15 ", r"\subsection{A spectral price", "### 8.16 ", r"\subsection{Locating a finite"),
    (0, "### 8.16 ", r"\subsection{Locating a finite", "### 8.17 ", r"\subsection{How many bolts"),
    (0, "### 8.17 ", r"\subsection{How many bolts", "## 9. ", r"\section{Discussion"),
    (1, "## Appendix V.", r"\section{Proof of the shear", "## Appendix W.", r"\section{A fixed-target law"),
    (1, "## Appendix W.", r"\section{A fixed-target law", "## Appendix X.", r"\section{The area law"),
    (1, "## Appendix X.", r"\section{The area law", "## Appendix Y.", r"\section{Recovering the transverse"),
    (1, "## Appendix Y.", r"\section{Recovering the transverse", "## Appendix Z.", r"\section{Testing prescribed rows"),
    (1, "## Appendix Z.", r"\section{Testing prescribed rows", None, None),
):
    m = md[i].split(hm, 1)[1]
    t = tex[i].split(ht, 1)[1]
    if endm:
        m, t = m.split(endm, 1)[0], t.split(endt, 1)[0]
    inline = lambda s: re.findall(r"\$([^$]+)\$", s)
    a = inline(re.sub(r"\$\$.*?\$\$", "", m, flags=re.S))
    b = inline(re.sub(r"\\\[.*?\\\]", "", t, flags=re.S))
    assert a == b and a, hm
    print(hm.strip(), len(a), "matching inline expressions")
assert len(re.findall(r"^\*\*Theorem S\d+", md[1], re.M)) == 15
assert (F(1, 3)**-3 + F(2, 3)**-3) / 16 == F(243, 128)

tables = re.findall(r"(?:^\|[^\n]+\n)+", "\n".join(md), re.M)
typeset = re.findall(r"\\begin\{tabular\}(.*?)\\end\{tabular\}", "\n".join(tex), re.S)
assert len(tables) == len(typeset) == 6
rows = []
for i, (table, block) in enumerate(zip(tables, typeset)):
    r = [[x.strip() for x in line.strip("|").split("|")] for line in table.splitlines()[2:]]
    assert len(r) == (8, 4, 2, 6, 8, 6)[i]
    assert all(normal("&".join(row)) in normal(block) for row in r), i
    rows.append(r)

intervals = read(logs / "intervals.txt")
grids = re.findall(r"^N (\d+) Kgrid \[(.*?), (.*?)\] R \[(.*?), (.*?)\]", intervals, re.M)
baseline = re.findall(r"Kinf \[(.*?), (.*?)\]", intervals)
assert len(grids) == 16 and len(baseline) == 2
for i, (n, lo, hi, a, b) in enumerate(grids):
    row = rows[0][i % 8]
    assert row[0] == n and row[2 + i // 8] == a + "–" + b
    if n == "8":
        with localcontext() as ctx:
            ctx.prec = 45
            l, u = map(D, baseline[i // 8])
            # At either end, the printed percentage is strictly inside
            # the rounding bin by a margin much greater than arithmetic error.
            for pct in ((D(lo) / u - 1) * 100, (D(hi) / l - 1) * 100):
                s = ("0.03032", "0.00838")[i // 8]
                assert abs(pct - D(s)) < D("0.00000499") and s + "%" in md[0]

reg = read(logs / "regressions.txt").splitlines()
for target, *bounds in rows[1]:
    for o, cell in zip((20, 40), bounds):
        line = next(x for x in reg if x.startswith(f"{o} {o//4} {target[1:]} ["))
        vals = list(map(D, re.findall(r"\d+\.\d+", line)))
        a, b = map(D, cell[1:-1].split(","))
        assert a <= vals[-4] < a + D(".01") and b - D(".01") < vals[-1] <= b

ledger = read(data / "pair_certificate_results.txt").splitlines()
for geo, levels, d0, db, du, count, pct in rows[2]:
    o = geo[1:].split(",")[0]
    cells = [s.split() for s in ledger if s.startswith(o + " ")]
    assert len(cells) == int(count) and int(cells[0][1]) == D(d0) * 10**6
    assert int(cells[-1][2]) == D(db) * 10**6
    assert all(x[2] == y[1] for x, y in zip(cells, cells[1:]))
    assert D(db)*10000 // D(du) == D(pct[:-1])*100
    assert all(D(c[6][1:]) + D(c[8][:-1]) < D("-.005") for c in cells)
assert int(rows[3][2][2]) > 5 * int(rows[3][1][3])
ritz = [line.split() for line in read(logs / "ritz.txt").splitlines()]
assert len(ritz) == 160 and sum(r[12] == "AlmostSolved" for r in ritz) == 79
for overlap, stress, *cells in rows[4]:
    values = sorted((int(r[2]), float(r[6])) for r in ritz
                    if r[0] == overlap and D(r[1]) == D(stress) and r[5] == "strip")
    assert cells == [f"{v:.9f}" if v < 1 else f"{v:.2f}" for _, v in values]
print("Matched 5 tables and the Appendix F table across formats, 16 grid intervals, 56 logged cells and 32 strip entries.")
print("These are transcription checks. Recompute endpoint prices with the interval verifier.")
