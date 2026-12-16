"""Exact finite audit of the valuation-shifted spectrum of completed nonunit W."""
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


def normpair(pair, k):
    x, y = pair
    return qmul(x, x, k) ^ qmul(2, qmul(x, y, k), k) ^ qmul(2, qmul(y, y, k), k)


def ndist(k):
    n = 1 << k
    d = [0] * n
    for x in range(n):
        for y in range(n):
            d[normpair((x, y), k)] += 1
    return d


def conv(a, b):
    n = len(a)
    out = [0] * n
    for i, x in enumerate(a):
        if x:
            for j, y in enumerate(b):
                if y:
                    out[i ^ j] += x * y
    return out


def scaled(d, s, k):
    n = 1 << k
    out = [0] * n
    for x, w in enumerate(d):
        out[qmul(s, x, k)] += w
    return out


def fcoeff(dist, c):
    total = sum(dist)
    return Fraction(sum((-1) ** ((c & v).bit_count() & 1) * w for v, w in enumerate(dist)), total)


def valuation(x):
    return (x & -x).bit_length() - 1 if x else 99


def expected_abs(c, v):
    h = c.bit_length() - 1
    if h == 0 or h == v:
        return Fraction(0)
    if h < v:
        return Fraction(1, 1 << h)
    return Fraction(1, 1 << (5 * h - 4 * v))


def audit(k):
    n = 1 << k
    nd = ndist(k)
    bad = []
    tested = 0
    for H in range(2, n, 2):
        v = valuation(H)
        if v >= k:
            continue
        for cu in range(1, n, 2):
            inv = next(z for z in range(n) if qmul(cu, z, k) == 1)
            scales = [H, H, H, cu, qmul(H, inv, k)]
            d = [0] * n
            d[0] = 1
            for s in scales:
                d = conv(d, scaled(nd, s, k))
            for c in range(1, n):
                got = abs(fcoeff(d, c))
                exp = expected_abs(c, v)
                tested += 1
                if got != exp:
                    bad.append({"k": k, "H": H, "cunit": cu, "character": c, "got": str(got), "expected": str(exp)})
    return {"precision": k, "tested": tested, "failures": bad[:4], "pass": not bad}


def negative_control(k):
    # Compare against the law with the forbidden height omitted; it must fail.
    n = 1 << k
    nd = ndist(k)
    failures = 0
    tested = 0
    for H in range(2, n, 2):
        v = valuation(H)
        if v >= k:
            continue
        cu = 1
        scales = [H, H, H, cu, H]
        d = [0] * n
        d[0] = 1
        for s in scales:
            d = conv(d, scaled(nd, s, k))
        for c in range(1, n):
            h = c.bit_length() - 1
            wrong = Fraction(1, 1 << (h if h < v else 5 * h - 4 * v))
            tested += 1
            if abs(fcoeff(d, c)) != wrong:
                failures += 1
    return {"precision": k, "tested": tested, "law_failures": failures, "pass": failures > 0}


def main():
    rows = [audit(3), audit(4)]
    controls = [negative_control(3), negative_control(4)]
    ok = all(r["pass"] for r in rows) and all(r["pass"] for r in controls)
    out = {
        "experiment": "valuation-shifted spectrum of completed nonunit W",
        "method": "exact scaled norm convolutions and rational Fourier coefficients",
        "magnitude_law": "height h<v: 2^-h for positive h; height h=v: zero; height h>v: 2^-(5h-4v); nonzero height zero also zero",
        "rows": rows,
        "forbidden_height_negative_control": controls,
        "all_pass": ok,
    }
    (ROOT / "results" / "nonunit_scaled_spectrum.json").write_text(json.dumps(out, indent=2) + "\n")
    print(json.dumps({"all_pass": ok}))
    return 0 if ok else 2


if __name__ == "__main__":
    raise SystemExit(main())
