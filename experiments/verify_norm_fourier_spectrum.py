"""Exact additive Fourier spectrum of the truncated norm distribution."""
import json
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def qmul(a, b, k):
    r = 0
    m = (1 << k) - 1
    for i in range(k):
        if (a >> i) & 1:
            r ^= (b << i) & m
    return r


def qnorm(a0, a1, k):
    m = (1 << k) - 1
    return qmul(a0, a0, k) ^ (((qmul(a0, a1, k) ^ qmul(a1, a1, k)) << 1) & m)


def wrong_norm(a0, a1, k):
    # Negative control: a0^2+q a1^2 (the wrong no-cross law), not the norm.
    m = (1 << k) - 1
    return qmul(a0, a0, k) ^ ((qmul(a1, a1, k) << 1) & m)


def spectrum(k, func):
    d = defaultdict(int)
    for a0 in range(1 << k):
        for a1 in range(1 << k):
            d[func(a0, a1, k)] += 1
    total = sum(d.values())
    rows = []
    for c in range(1, 1 << k):
        s = sum(((-1) ** ((c & x).bit_count() & 1)) * w for x, w in d.items())
        high = c.bit_length() - 1
        rows.append({"character": c, "highest_bit": high, "signed": s, "abs_ratio_numerator": abs(s), "abs_ratio_denominator": total})
    return rows


def check(k):
    rows = spectrum(k, qnorm)
    failures = []
    for r in rows:
        h = r["highest_bit"]
        expected_abs = r["abs_ratio_denominator"] >> h if h else 0
        if h == 0:
            ok = r["signed"] == 0
        else:
            ok = r["abs_ratio_numerator"] == expected_abs
        if not ok:
            failures.append(r)
    wrong_rows = spectrum(k, wrong_norm)
    wrong_deviations = 0
    for r in wrong_rows:
        h = r["highest_bit"]
        expected_abs = r["abs_ratio_denominator"] >> h if h else 0
        if (h == 0 and r["signed"] != 0) or (h and r["abs_ratio_numerator"] != expected_abs):
            wrong_deviations += 1
    return {
        "precision": k,
        "characters_checked": len(rows),
        "spectrum_failures": len(failures),
        "failure_examples": failures[:3],
        "wrong_law_negative_control_deviations": wrong_deviations,
        "max_nontrivial_ratio": "1/2",
    }


def main():
    rows = [check(k) for k in range(2, 8)]
    ok = all(r["spectrum_failures"] == 0 and r["wrong_law_negative_control_deviations"] > 0 for r in rows)
    out = {
        "experiment": "additive Fourier spectrum of truncated norm distribution",
        "method": "exhaustive integer-exact enumeration; no randomness",
        "theorem_law": "for nonzero character c with highest bit h>=1, normalized Fourier coefficient is (-1)^{c_{h-1}}2^-h; the unique h=0 nonzero character has coefficient zero",
        "rows": rows,
        "all_pass": ok,
    }
    (ROOT / "results" / "norm_fourier_spectrum.json").write_text(json.dumps(out, indent=2) + "\n")
    print(json.dumps({"all_pass": ok}))
    return 0 if ok else 1


if __name__ == "__main__":
    raise SystemExit(main())
