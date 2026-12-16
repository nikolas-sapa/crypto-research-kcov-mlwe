"""Exact audit of the signed valuation-shifted spectrum theorem."""
import importlib.util
import json
from fractions import Fraction
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location("nss", ROOT / "experiments" / "verify_nonunit_scaled_spectrum.py")
nss = importlib.util.module_from_spec(spec)
spec.loader.exec_module(nss)


def invunit(c, k):
    return next(z for z in range(1 << k) if nss.qmul(c, z, k) == 1)


def completed_dist(nd, H, cu, k):
    n = 1 << k
    d = [0] * n
    d[0] = 1
    for s in [H, H, H, cu, nss.qmul(H, invunit(cu, k), k)]:
        d = nss.conv(d, nss.scaled(nd, s, k))
    return d


def fcoeff(d, c):
    total = sum(d)
    return Fraction(sum((-1) ** ((c & v).bit_count() & 1) * w for v, w in enumerate(d)), total)


def predicted(c, v, eps):
    h = c.bit_length() - 1
    if h == 0 or h == v:
        return Fraction(0)
    exponent = h if h < v else 5 * h - 4 * v
    parity = (c >> (h - 1)) & 1
    if h < v:
        parity ^= eps
    return Fraction((-1) ** parity, 1 << exponent)


def wrong_predicted(c, v, eps):
    # Mutation: omit the completion q-bit sign flip below the forbidden height.
    h = c.bit_length() - 1
    if h == 0 or h == v:
        return Fraction(0)
    exponent = h if h < v else 5 * h - 4 * v
    return Fraction((-1) ** ((c >> (h - 1)) & 1), 1 << exponent)


def audit(k, wrong=False):
    n = 1 << k
    nd = nss.ndist(k)
    bad = []
    tested = 0
    for H in range(2, n, 2):
        v = nss.valuation(H)
        if v >= k:
            continue
        for cu in range(1, n, 2):
            eps = (cu >> 1) & 1
            d = completed_dist(nd, H, cu, k)
            for c in range(1, n):
                got = fcoeff(d, c)
                exp = wrong_predicted(c, v, eps) if wrong else predicted(c, v, eps)
                tested += 1
                if got != exp:
                    bad.append({"k": k, "H": H, "cunit": cu, "character": c, "got": str(got), "expected": str(exp)})
    return {"precision": k, "tested": tested, "failures": bad[:4], "failure_count": len(bad), "pass": bool(bad) if wrong else not bad}


def main():
    rows = [audit(4), audit(5)]
    controls = [audit(4, True), audit(5, True)]
    ok = all(r["pass"] for r in rows) and all(r["pass"] for r in controls)
    out = {
        "experiment": "signed valuation-shifted spectrum of completed nonunit W",
        "method": "exact scaled norm convolutions and rational Fourier coefficients",
        "signed_law": "height h<v: (-1)^(r_(h-1)+epsilon)2^-h; h=v or h=0: zero; h>v: (-1)^r_(h-1)2^-(5h-4v), epsilon=[q]c",
        "rows": rows,
        "wrong_sign_negative_control": controls,
        "all_pass": ok,
    }
    (ROOT / "results" / "nonunit_signed_spectrum.json").write_text(json.dumps(out, indent=2) + "\n")
    print(json.dumps({"all_pass": ok}))
    return 0 if ok else 2


if __name__ == "__main__":
    raise SystemExit(main())
