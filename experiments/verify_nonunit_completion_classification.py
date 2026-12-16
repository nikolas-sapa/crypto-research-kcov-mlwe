"""Exact finite evidence for the two-class valuation/q-bit classification."""
import importlib.util
import json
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
    return tuple(d)


def audit(k):
    n = 1 << k
    nd = nss.ndist(k)
    classes = {}
    total = 0
    for H in range(2, n, 2):
        v = nss.valuation(H)
        if v >= k:
            continue
        for cu in range(1, n, 2):
            key = (v, (cu >> 1) & 1)
            classes.setdefault(key, set()).add(completed_dist(nd, H, cu, k))
            total += 1
    rows = [{"valuation": v, "completion_q_bit": e, "distinct_distributions": len(ds)} for (v, e), ds in sorted(classes.items())]
    return {"precision": k, "scale_pairs": total, "rows": rows, "pass": rows and all(r["distinct_distributions"] == 1 for r in rows)}


def main():
    rows = [audit(4), audit(5)]
    ok = all(r["pass"] for r in rows)
    out = {
        "experiment": "valuation/q-bit classification of completed nonunit scaled convolution",
        "status": "exact finite evidence for an unproved classification theorem",
        "classification": "at fixed q-precision, distribution depends only on v_q(H) and the q-degree-one bit of completion unit c, not on the unit part of H or other digits of c",
        "rows": rows,
        "all_pass": ok,
    }
    (ROOT / "results" / "nonunit_completion_classification.json").write_text(json.dumps(out, indent=2) + "\n")
    print(json.dumps({"all_pass": ok}))
    return 0 if ok else 2


if __name__ == "__main__":
    raise SystemExit(main())
