"""Independent brute-force audit of affine-hull extraction at small dimensions."""
import json
import random
import sys
import time
from pathlib import Path

sys.dont_write_bytecode = True
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

import affine_hull as ah
from affine_hull import affine_hull_public_x
from xcyclotomic import xconj, xmul, xnorm


def ideal_contains(delta, h, r):
    if h == 0:
        return delta == 0
    return (delta & ah.mask(ah.valuation(h, r))) == 0


def brute_direction(points):
    base = points[0]
    return [point ^ base for point in points]


def compare_hull(points, got):
    if not points:
        return None if got is None else "false_positive"
    if got is None:
        return "false_negative"
    base_point, direction = got[:2]
    if base_point not in points:
        return "bad_base_point"
    if not ah.same_subspace(direction, brute_direction(points)):
        return "subspace_mismatch"
    return None


def audit_constrained_norm():
    rng = random.Random(99178)
    rows = []
    for r, trials in ((6, 200), (8, 200), (10, 100)):
        bad = []
        feasible = 0
        kinds = {}
        for _ in range(trials):
            h = rng.randrange(1 << r)
            witness = rng.randrange(1 << r)
            delta = rng.randrange(1 << r)
            if h == 0:
                delta = 0
            elif not (h & 1):
                delta &= ~ah.mask(ah.valuation(h, r))
            y = witness ^ delta
            w = ah.norm(witness, r)
            points = [
                v for v in range(1 << r)
                if ah.norm(v, r) == w and ideal_contains(v ^ y, h, r)
            ]
            got = ah.norm_preimage_in_coset_affine_hull(w, y, h, r)
            if got is not None:
                kinds[got[2]["kind"]] = kinds.get(got[2]["kind"], 0) + 1
            err = compare_hull(points, got)
            if err:
                bad.append({"r": r, "w": w, "y": y, "h": h, "error": err})
            else:
                feasible += bool(points)
        rows.append({"suite": f"targeted_constrained_norm_r{r}", "checked": trials, "feasible": feasible, "kinds": kinds, "failures": len(bad), "first_failures": bad[:3]})
    return rows


def public_evaluate(A, B, E, z, n):
    out = xnorm(z, n)
    for a, b in zip(A, B):
        out ^= xnorm(b ^ xmul(a, z, n), n)
    return out ^ E


def audit_public_n4():
    n = 4
    bad = []
    consistent = 0
    checked = 0
    for a in range(1 << n):
        for b in range(1 << n):
            for cov in range(1 << n):
                points = [z for z in range(1 << n) if public_evaluate([a], [b], cov, z, n) == 0]
                got, _meta = affine_hull_public_x([a], [b], cov, n)
                checked += 1
                consistent += bool(points)
                err = compare_hull(points, got)
                if err:
                    bad.append({"a": a, "b": b, "cov": cov, "error": err})
    return {"suite": "exhaustive_public_n4_m1", "checked": checked, "consistent": consistent, "failures": len(bad), "first_failures": bad[:3]}


def audit_public_n16():
    rng = random.Random(16123)
    n = 16
    checked = 0
    bad = []
    for m, trials in ((1, 20), (2, 10)):
        for _ in range(trials):
            A = [rng.randrange(1 << n) for _ in range(m)]
            secret = rng.randrange(1 << n)
            B = []
            error_norms = 0
            for a in A:
                error = rng.randrange(1 << n)
                B.append(xmul(a, secret, n) ^ error)
                error_norms ^= xnorm(error, n)
            cov = xnorm(secret, n) ^ error_norms
            points = [z for z in range(1 << n) if public_evaluate(A, B, cov, z, n) == 0]
            got, _meta = affine_hull_public_x(A, B, cov, n)
            checked += 1
            err = compare_hull(points, got)
            if err:
                bad.append({"m": m, "error": err})
    return {"suite": "random_real_public_n16_bruteforce", "checked": checked, "failures": len(bad), "first_failures": bad[:3]}


def main():
    started = time.time()
    rows = audit_constrained_norm()
    rows.append(audit_public_n4())
    rows.append(audit_public_n16())
    result = {
        "rows": rows,
        "all_pass": all(row["failures"] == 0 for row in rows),
        "seconds": time.time() - started,
    }
    (ROOT / "results" / "affine_hull_audit.json").write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps(result, indent=2))
    if not result["all_pass"]:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
