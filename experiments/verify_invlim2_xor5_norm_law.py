"""Exact valuation/critical-bit law for an xor of five independent norm draws."""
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


def qnorm(a0, a1, k):
    m = (1 << k) - 1
    return qmul(a0, a0, k) ^ (((qmul(a0, a1, k) ^ qmul(a1, a1, k)) << 1) & m)


def xor_convolve(a, b):
    n = len(a)
    out = [0] * n
    for i, x in enumerate(a):
        if not x:
            continue
        for j, y in enumerate(b):
            if y:
                out[i ^ j] += x * y
    return out


def norm_xor_distribution(k, power):
    n = 1 << k
    base = [0] * n
    for a0 in range(n):
        for a1 in range(n):
            base[qnorm(a0, a1, k)] += 1
    out = [1] + [0] * (n - 1)
    for _ in range(power):
        out = xor_convolve(out, base)
    return out


def qvaluation(x, k):
    if x == 0:
        return k
    return (x & -x).bit_length() - 1


def cylinder_counts(dist, k):
    n = 1 << k
    total = sum(dist)
    rows = {}
    for v in range(k - 1):
        pair = []
        for cb in (0, 1):
            s = 0
            for x, w in enumerate(dist):
                if qvaluation(x, k) == v and ((x >> (v + 1)) & 1) == cb:
                    s += w
            pair.append(Fraction(s, total))
        rows[v] = pair
    return rows


def phi5(c):
    if c == 0:
        return Fraction(1)
    h = c.bit_length() - 1
    if h == 0:
        return Fraction(0)
    sign = -1 if ((c >> (h - 1)) & 1) else 1
    return Fraction(sign, 1 << (5 * h))


def fourier_prefix_probability(v, cb):
    r = v + 2
    xprefix = (1 << v) | (cb << (v + 1))
    total = Fraction(1)
    for c in range(1, 1 << r):
        parity = ((c & xprefix).bit_count() & 1)
        total += phi5(c) * (-1 if parity else 1)
    return total / (1 << r)


def closed_probability(v, cb):
    sign = 1 if cb == 0 else -1
    return Fraction(1, 1 << (v + 2)) * (1 + Fraction(sign, 1 << (4 * (v + 1))))


def check_precision(k):
    exact = cylinder_counts(norm_xor_distribution(k, 5), k)
    rows = []
    failures = []
    for v, pair in exact.items():
        for cb in (0, 1):
            got = pair[cb]
            by_fourier = fourier_prefix_probability(v, cb)
            closed = closed_probability(v, cb)
            valuation_mass = sum(pair)
            bit1_ratio = pair[1] / valuation_mass
            expected_bit1 = Fraction(1, 2) - Fraction(1, 1 << (4 * v + 5))
            ok = got == by_fourier == closed and valuation_mass == Fraction(1, 1 << (v + 1)) and bit1_ratio == expected_bit1
            rows.append({
                "valuation": v,
                "critical_bit": cb,
                "exact_convolution": str(got),
                "fourier_inversion": str(by_fourier),
                "closed_form": str(closed),
                "pass": ok,
            })
            if not ok:
                failures.append(rows[-1])
    return {
        "precision": k,
        "cylinders_checked": len(rows),
        "failures": failures[:3],
        "pass": not failures,
    }


def negative_control(k, power):
    exact = cylinder_counts(norm_xor_distribution(k, power), k)
    mismatches = 0
    checked = 0
    for v, pair in exact.items():
        for cb in (0, 1):
            checked += 1
            if pair[cb] != closed_probability(v, cb):
                mismatches += 1
    return {"power": power, "precision": k, "cylinders_checked": checked, "closed_law_mismatches": mismatches}


def main():
    rows = [check_precision(k) for k in range(3, 8)]
    controls = [negative_control(6, 4), negative_control(6, 6)]
    ok = all(r["pass"] for r in rows) and all(c["closed_law_mismatches"] > 0 for c in controls)
    out = {
        "experiment": "xor-five norm valuation and critical-bit law",
        "method": "exact integer xor convolution plus independent Fourier inversion using the proved norm spectrum",
        "theorem_law": "P(v_q(S)=v, critical bit cb)=2^-(v+2)(1+(-1)^cb 2^-4(v+1)); hence P(v)=2^-(v+1) and P(cb=1|v)=1/2-2^-(4v+5)",
        "rows": rows,
        "negative_controls": controls,
        "all_pass": ok,
    }
    (ROOT / "results" / "invlim2_xor5_norm_law.json").write_text(json.dumps(out, indent=2) + "\n")
    print(json.dumps({"all_pass": ok}))
    return 0 if ok else 1


if __name__ == "__main__":
    raise SystemExit(main())
