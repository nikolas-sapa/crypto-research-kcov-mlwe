"""Exact Fourier law of the binary norm-polar form."""
import json
from fractions import Fraction
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def qmul(a, b, k):
    r = 0
    m = (1 << k) - 1
    for i in range(k):
        if (a >> i) & 1:
            r ^= (b << i) & m
    return r


def polar(x0, x1, y0, y1, k):
    return qmul(2, qmul(x0, y1, k) ^ qmul(x1, y0, k), k)


def wrong_polar(x0, x1, y0, y1, k):
    return qmul(2, qmul(x0, y1, k), k)


def check(k, func):
    n = 1 << k
    vals = []
    total = 1 << (4 * k)
    for x0 in range(n):
        for x1 in range(n):
            for y0 in range(n):
                for y1 in range(n):
                    vals.append(func(x0, x1, y0, y1, k))
    rows = []
    failures = []
    for c in range(1, n):
        signed = sum((-1) ** ((c & v).bit_count() & 1) for v in vals)
        ratio = Fraction(signed, total)
        h = c.bit_length() - 1
        expected = Fraction(1) if h == 0 else Fraction(1, 1 << (2 * h))
        ok = ratio == expected
        rows.append({"character": c, "highest_bit": h, "coefficient": str(ratio), "expected": str(expected), "pass": ok})
        if not ok:
            failures.append(rows[-1])
    return {"precision": k, "characters": len(rows), "failures": failures[:4], "pass": not failures}


def main():
    rows = [check(k, polar) for k in (2, 3, 4)]
    control_rows = [check(3, wrong_polar)]
    wrong_failures = sum(len(r["failures"]) for r in control_rows)
    # The wrong control need not fail every character, but it must have at least one mismatch.
    ok = all(r["pass"] for r in rows) and wrong_failures > 0
    out = {
        "experiment": "binary norm-polar Fourier law",
        "method": "exhaustive integer character sums",
        "theorem_law": "for nonzero character height h>=1, E chi_c(B(u,v))=2^-2h; for the unique nonzero height-zero character the coefficient is 1",
        "rows": rows,
        "missing_cross_term_negative_control_failures": wrong_failures,
        "all_pass": ok,
    }
    (ROOT / "results" / "polar_binary_form.json").write_text(json.dumps(out, indent=2) + "\n")
    print(json.dumps({"all_pass": ok}))
    return 0 if ok else 2


if __name__ == "__main__":
    raise SystemExit(main())
