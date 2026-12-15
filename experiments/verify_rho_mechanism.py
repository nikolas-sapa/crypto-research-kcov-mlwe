"""Exact finite tests of the two mechanism lemmas behind rho-invariance."""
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


def qform(a0, a1, k):
    m = (1 << k) - 1
    return qmul(a0, a0, k) ^ (((qmul(a0, a1, k) ^ qmul(a1, a1, k)) << 1) & m)


def val(x):
    return (x & -x).bit_length() - 1


def image(rho, b0, b1, k):
    n = 1 << k
    m = n - 1
    out = set()
    for u0 in range(n):
        for u1 in range(n):
            out.add((qmul(rho, qform(u0, u1, k), k) ^ (((qmul(b1, u0, k) ^ qmul(b0, u1, k)) << 1) & m)) & m)
    return out


def cylinder_rows(ell, s=2):
    k = s + ell
    n = 1 << k
    nd = defaultdict(int)
    for a0 in range(n):
        for a1 in range(n):
            nd[qform(a0, a1, k)] += 1
    ed = defaultdict(int)
    vals = list(nd)
    for x in vals:
        for y in vals:
            ed[x ^ y] += nd[x] * nd[y]
    gd = defaultdict(int)
    for e, w in ed.items():
        if e and val(e) >= s:
            gd[(e >> s) & ((1 << ell) - 1)] += w
    rows = []
    ok = True
    for v in range(ell):
        ws = [gd[g] for g in gd if val(g) == v]
        rows.append({"valuation": v, "residues": len(ws), "distinct_weights": sorted(set(ws))})
        ok &= len(set(ws)) == 1 and len(ws) == 2 ** (ell - v - 1)
    return {"quotient_precision": ell, "cylinder_uniform": ok, "rows": rows}


def image_difference_rows(k):
    units = list(range(1, 1 << k, 2))
    tested = 0
    bad = []
    for b0 in range(1 << k):
        for b1 in range(1 << k):
            ims = {r: image(r, b0, b1, k) for r in units}
            for i, r in enumerate(units):
                for rp in units[i + 1:]:
                    c = defaultdict(int)
                    cp = defaultdict(int)
                    for x in ims[r] - ims[rp]:
                        c[val(x)] += 1
                    for x in ims[rp] - ims[r]:
                        cp[val(x)] += 1
                    tested += 1
                    if c != cp and len(bad) < 5:
                        bad.append({"b0": b0, "b1": b1, "rho": r, "rho_prime": rp,
                                    "first_minus_second": dict(c), "second_minus_first": dict(cp)})
    return {"precision": k, "unit_pair_b_instances_tested": tested, "bad_count_examples": bad,
            "valuation_balanced": not bad}


def image_valuation_signature_rows(k):
    units = list(range(1, 1 << k, 2))
    bad = []
    tested = 0
    for b0 in range(1 << k):
        for b1 in range(1 << k):
            signatures = []
            for rho in units:
                counts = defaultdict(int)
                for x in image(rho, b0, b1, k):
                    counts[val(x)] += 1
                signatures.append(tuple(counts[v] for v in range(k + 1)))
            tested += 1
            if len(set(signatures)) != 1 and len(bad) < 5:
                bad.append({"b0": b0, "b1": b1, "distinct_signatures": len(set(signatures))})
    return {"precision": k, "b_instances_tested": tested, "bad_examples": bad,
            "valuation_signature_rho_independent": not bad}


def multiset_valuation_rows(k):
    units = list(range(1, 1 << k, 2))
    bad = []
    tested = 0
    for b0 in range(1 << k):
        for b1 in range(1 << k):
            signatures = []
            for rho in units:
                counts = defaultdict(int)
                m = (1 << k) - 1
                for u0 in range(1 << k):
                    for u1 in range(1 << k):
                        x = (qmul(rho, qform(u0, u1, k), k) ^ (((qmul(b1, u0, k) ^ qmul(b0, u1, k)) << 1) & m)) & m
                        counts[val(x) if x else k] += 1
                signatures.append(tuple(counts[v] for v in range(k + 1)))
            tested += 1
            if len(set(signatures)) != 1 and len(bad) < 5:
                bad.append({"b0": b0, "b1": b1, "distinct_multiset_signatures": len(set(signatures))})
    return {"precision": k, "b_instances_tested": tested, "bad_examples": bad,
            "input_multiset_valuation_rho_independent": not bad}


def main():
    cylinders = [cylinder_rows(ell) for ell in (3, 4, 5)]
    image_rows = [image_difference_rows(k) for k in (3, 4)]
    signature_rows = [image_valuation_signature_rows(k) for k in (3, 4)]
    multiset_rows = [multiset_valuation_rows(k) for k in (3, 4)]
    result = {
        "experiment": "rho-invariance mechanism lemmas",
        "method": "integer-exact finite enumeration; no randomness",
        "deep_quotient_cylinder_uniformity": cylinders,
        "hardcore_image_difference_valuation_balance": image_rows,
        "hardcore_image_valuation_signature_invariance": signature_rows,
        "hardcore_input_multiset_valuation_invariance": multiset_rows,
        "negative_control": "full prefix uniformity of the deep quotient is false; the positive claim is only uniformity inside fixed valuation cylinders",
        "theorem_status": "exact finite evidence for two mechanism lemmas; inverse-limit proof not yet complete",
    }
    result["all_pass"] = all(x["cylinder_uniform"] for x in cylinders) and all(x["valuation_balanced"] for x in image_rows) and all(x["valuation_signature_rho_independent"] for x in signature_rows) and all(x["input_multiset_valuation_rho_independent"] for x in multiset_rows)
    out = ROOT / "results" / "rho_mechanism_verification.json"
    out.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps({"all_pass": result["all_pass"]}))
    return 0 if result["all_pass"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
