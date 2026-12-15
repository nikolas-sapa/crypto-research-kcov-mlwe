"""Exact verification of the hard-core unit input-scaling identity."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def qmul(a, b, k):
    r = 0
    m = (1 << k) - 1
    for i in range(k):
        if (a >> i) & 1:
            r ^= (b << i) & m
    return r


def qinv(a, k):
    for x in range(1, 1 << k, 2):
        if qmul(a, x, k) == 1:
            return x
    raise ValueError("not a unit")


def qform(a0, a1, k):
    m = (1 << k) - 1
    return qmul(a0, a0, k) ^ (((qmul(a0, a1, k) ^ qmul(a1, a1, k)) << 1) & m)


def fform(c, b0, b1, u0, u1, k):
    m = (1 << k) - 1
    return qmul(c, qform(u0, u1, k), k) ^ (((qmul(b1, u0, k) ^ qmul(b0, u1, k)) << 1) & m) & m


def val(x, k):
    return k if x == 0 else (x & -x).bit_length() - 1


def check(k):
    identity_failures = 0
    image_failures = 0
    signature_failures = 0
    checked = 0
    nonunit_inverse_failures = 0
    units = list(range(1, 1 << k, 2))
    for c in range(0, 1 << k, 2):
        try:
            qinv(c, k)
        except ValueError:
            nonunit_inverse_failures += 1
    for rho in units:
        ri = qinv(rho, k)
        for b0 in range(1 << k):
            for b1 in range(1 << k):
                im1 = set()
                imr = set()
                sig1 = [0] * (k + 1)
                sigr = [0] * (k + 1)
                for u0 in range(1 << k):
                    for u1 in range(1 << k):
                        lhs = fform(rho, b0, b1, u0, u1, k)
                        su0 = qmul(rho, u0, k)
                        su1 = qmul(rho, u1, k)
                        rhs = qmul(ri, fform(1, b0, b1, su0, su1, k), k)
                        checked += 1
                        identity_failures += lhs != rhs
                        imr.add(lhs)
                        im1.add(fform(1, b0, b1, u0, u1, k))
                for x in im1:
                    sig1[val(x, k)] += 1
                for x in imr:
                    sigr[val(x, k)] += 1
                scaled = {qmul(ri, x, k) for x in im1}
                image_failures += scaled != imr
                signature_failures += sig1 != sigr
    return {
        "precision": k,
        "pointwise_identity_checks": checked,
        "identity_failures": identity_failures,
        "scaled_image_failures": image_failures,
        "valuation_signature_failures": signature_failures,
        "even_nonunit_inverse_failures": nonunit_inverse_failures,
    }


def main():
    rows = [check(3), check(4)]
    result = {
        "experiment": "hard-core unit input-scaling identity",
        "method": "exhaustive integer-exact finite verification; no randomness",
        "identity": "F_rho(u)=rho^-1 F_1(rho u); hence Im(F_rho)=rho^-1 Im(F_1) fiberwise",
        "rows": rows,
    }
    ok = all(
        r["identity_failures"] == 0
        and r["scaled_image_failures"] == 0
        and r["valuation_signature_failures"] == 0
        and r["even_nonunit_inverse_failures"] > 0
        for r in rows
    )
    result["all_pass"] = ok
    out = ROOT / "results" / "unit_input_scaling_verification.json"
    out.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps({"all_pass": ok, "rows": rows}))
    return 0 if ok else 1


if __name__ == "__main__":
    raise SystemExit(main())
