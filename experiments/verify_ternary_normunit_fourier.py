"""Machine audit for the q^2-even ternary Fourier stripping theorem."""
import json
from fractions import Fraction
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def qmul(a, b, k):
    r = 0
    bb = b
    m = (1 << k) - 1
    while a:
        if a & 1:
            r ^= bb & m
        a //= 2
        bb *= 2
    return r


def normalg(x0, x1, k):
    return qmul(x0, x0, k) ^ qmul(2, qmul(x0, x1, k), k) ^ qmul(2, qmul(x1, x1, k), k)


def polar(x0, x1, y0, y1, k):
    return qmul(2, qmul(x0, y1, k) ^ qmul(x1, y0, k), k)


def coeff(h, a, b, c):
    """Normalized character sum with inputs modulo q^h and output modulo q^(h+1)."""
    k = h + 1
    n = 1 << h
    total = 1 << (4 * h)
    acc = 0
    for x0 in range(n):
        for x1 in range(n):
            nx = normalg(x0, x1, k)
            for y0 in range(n):
                for y1 in range(n):
                    v = polar(x0, x1, y0, y1, k) ^ qmul(a, nx, k) ^ qmul(b, normalg(y0, y1, k), k)
                    acc += -1 if ((c & v).bit_count() & 1) else 1
    return Fraction(acc, total)


def audit_strip(h):
    bad = []
    tested = 0
    mod = 1 << (h + 1)
    for a in range(0, mod, 2):
        for b in range(0, mod, 2):
            for c in range(1 << h, 1 << (h + 1)):
                lhs = coeff(h, a, b, c)
                rhs = coeff(h - 1, (2 * a) % (1 << h), (b // 2) % (1 << h), c >> 1) / 4
                tested += 1
                if lhs != rhs:
                    bad.append({"h": h, "a": a, "b": b, "c": c, "lhs": str(lhs), "rhs": str(rhs)})
    return {"precision_height": h, "tested": tested, "failures": bad[:4], "pass": not bad}


def audit_pair(h):
    bad = []
    tested = 0
    mod = 1 << (h + 1)
    for a in range(0, mod, 4):
        for b in range(0, mod, 4):
            for c in range(1 << h, 1 << (h + 1)):
                lhs = coeff(h, a, b, c)
                rhs = coeff(h - 2, a % (1 << (h - 1)), b % (1 << (h - 1)), c >> 2) / 16
                tested += 1
                if lhs != rhs:
                    bad.append({"h": h, "a": a, "b": b, "c": c, "lhs": str(lhs), "rhs": str(rhs)})
    return {"precision_height": h, "tested": tested, "failures": bad[:4], "pass": not bad}


def audit_law(h):
    bad = []
    tested = 0
    mod = 1 << (h + 1)
    for a in range(0, mod, 4):
        for b in range(0, mod, 4):
            for c in range(1 << h, 1 << (h + 1)):
                got = coeff(h, a, b, c)
                expected = Fraction(1, 1 << (2 * h))
                tested += 1
                if got != expected:
                    bad.append({"h": h, "a": a, "b": b, "c": c, "got": str(got), "expected": str(expected)})
    return {"precision_height": h, "tested": tested, "failures": bad[:4], "pass": not bad}


def audit_odd_negative(h):
    failures = 0
    tested = 0
    mod = 1 << (h + 1)
    for a in range(1, mod, 2):
        for b in range(1, mod, 2):
            for c in range(1 << h, 1 << (h + 1)):
                got = coeff(h, a, b, c)
                expected = Fraction(1, 1 << (2 * h))
                tested += 1
                if got != expected:
                    failures += 1
    return {"precision_height": h, "tested": tested, "law_failures": failures, "pass": failures > 0}


def main():
    rows = {
        "strip_recurrence": [audit_strip(1), audit_strip(2), audit_strip(3)],
        "pair_recurrence": [audit_pair(2), audit_pair(3)],
        "final_law": [audit_law(1), audit_law(2), audit_law(3)],
        "odd_coefficient_negative_control": [audit_odd_negative(2), audit_odd_negative(3)],
    }
    ok = all(r["pass"] for section in rows.values() for r in section)
    out = {
        "experiment": "q^2-even ternary Fourier stripping theorem",
        "method": "exhaustive exact rational character sums",
        "theorem": "for a,b in q^2O and character height h>=1, the alpha=1+a,beta=1+b ternary norm form has positive Fourier coefficient 2^-2h",
        "rows": rows,
        "all_pass": ok,
    }
    (ROOT / "results" / "ternary_normunit_fourier.json").write_text(json.dumps(out, indent=2) + "\n")
    print(json.dumps({"all_pass": ok}))
    return 0 if ok else 2


if __name__ == "__main__":
    raise SystemExit(main())
