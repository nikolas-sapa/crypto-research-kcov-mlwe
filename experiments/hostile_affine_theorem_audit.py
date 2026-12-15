"""Hostile edge-case audit of the affine-hull correctness theorem.

Independent brute-force comparisons.  The emphasis is deliberately adversarial:
cap cases, exact congruence boundaries, unitary-kernel subgroups, inconsistent
public inputs, and branch coverage rather than only favorable real transcripts.
"""
import json
import random
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

import affine_hull as ah  # noqa: E402
from xcyclotomic import xmul, xnorm  # noqa: E402


def ideal_contains(delta, h, r):
    if h == 0:
        return delta == 0
    return (delta & ah.mask(ah.valuation(h, r))) == 0


def direction_of_points(points):
    base = points[0]
    return ah.gf2_basis([point ^ base for point in points[1:]]).vectors()


def compare_exact_hull(points, got):
    if not points:
        return None if got is None else {"error": "false_positive", "got": got}
    if got is None:
        return {"error": "false_negative", "point_count": len(points)}
    base, direction = got[:2]
    brute_direction = direction_of_points(points)
    if base not in points:
        return {"error": "bad_base_point", "base": base}
    if not ah.same_subspace(direction, brute_direction):
        return {
            "error": "direction_mismatch",
            "returned_direction": direction,
            "brute_direction": brute_direction,
        }
    return None


def brute_constrained_points(w, y, h, r):
    return [
        v for v in range(1 << r)
        if ah.norm(v, r) == w and ideal_contains(v ^ y, h, r)
    ]


def exhaustive_constrained_geometry(max_r):
    rows = []
    first_failure = None
    for r in range(1, max_r + 1):
        checked = nonempty = 0
        kinds = {}
        cap_counts = {"need_lt_q": 0, "need_eq_q": 0, "need_gt_q": 0}
        for w in range(1 << r):
            for y in range(1 << r):
                for h in range(1 << r):
                    checked += 1
                    points = brute_constrained_points(w, y, h, r)
                    got = ah.norm_preimage_in_coset_affine_hull(w, y, h, r)
                    failure = compare_exact_hull(points, got)
                    if failure:
                        failure.update({"suite": "constrained_geometry", "r": r, "w": w, "y": y, "h": h})
                        first_failure = failure
                        break
                    if points:
                        nonempty += 1
                        kind = got[2]["kind"]
                        kinds[kind] = kinds.get(kind, 0) + 1
                        if kind == "norm_coset":
                            need = got[2]["need"]
                            q = got[2]["q"]
                            key = "need_lt_q" if need < q else "need_eq_q" if need == q else "need_gt_q"
                            cap_counts[key] += 1
                if first_failure:
                    break
            if first_failure:
                break
        rows.append({
            "r": r,
            "checked_triples": checked,
            "nonempty": nonempty,
            "kinds": kinds,
            "cap_counts": cap_counts,
        })
        if first_failure:
            break
    return {"rows": rows, "first_failure": first_failure, "all_pass": first_failure is None}


def brute_unitary_direction(q, p):
    kernel = []
    for u in range(1 << q):
        if not (u & 1):
            continue
        if ah.norm(u, q) == 1 and ((u ^ 1) & ah.mask(p)) == 0:
            kernel.append(u)
    if 1 not in kernel:
        raise AssertionError("unitary kernel does not contain identity")
    return kernel, direction_of_points(kernel)


def audit_unitary_kernels(max_q):
    rows = []
    first_failure = None
    for q in range(1, max_q + 1):
        for p in range(0, q + 1):
            kernel, brute_direction = brute_unitary_direction(q, p)
            got_direction = list(ah.unitary_congruence_direction(q, p))
            ok = ah.same_subspace(got_direction, brute_direction)
            rows.append({"q": q, "p": p, "kernel_size": len(kernel), "direction_rank": len(brute_direction), "match": ok})
            if not ok and first_failure is None:
                first_failure = {
                    "q": q,
                    "p": p,
                    "kernel_size": len(kernel),
                    "brute_direction": brute_direction,
                    "returned_direction": got_direction,
                }
    return {"rows": rows, "first_failure": first_failure, "all_pass": first_failure is None}


def public_evaluate(A, B, E, z, n):
    out = xnorm(z, n)
    for a, b in zip(A, B):
        out ^= xnorm(b ^ xmul(a, z, n), n)
    return out ^ E


def public_points(A, B, E, n):
    return [z for z in range(1 << n) if public_evaluate(A, B, E, z, n) == 0]


def audit_public_random(n, trials, seed):
    rng = random.Random(seed)
    rows = []
    first_failure = None
    branch_counts = {"unit": 0, "zero": 0, "nonunit": 0, "inconsistent": 0}
    for trial in range(trials):
        m = rng.choice([0, 1, 1, 2, 2, 3])
        A = [rng.randrange(1 << n) for _ in range(m)]
        B = [rng.randrange(1 << n) for _ in range(m)]
        E = rng.randrange(1 << n)
        points = public_points(A, B, E, n)
        got, meta = ah.affine_hull_public_x(A, B, E, n)
        failure = compare_exact_hull(points, got)
        if failure:
            failure.update({"suite": "public_random", "n": n, "trial": trial, "A": A, "B": B, "E": E, "meta": meta})
            first_failure = failure
            break
        branch = meta.get("branch", "inconsistent")
        branch_counts[branch] = branch_counts.get(branch, 0) + 1
        rows.append({"trial": trial, "m": m, "branch": branch, "witnesses": len(points)})
    return {
        "n": n,
        "seed": seed,
        "trials_attempted": trials,
        "trials_completed": len(rows),
        "branch_counts": branch_counts,
        "first_failure": first_failure,
        "all_pass": first_failure is None,
    }


def branch_of_h(h, n):
    if h == 0:
        return "zero"
    if h & 1:
        return "unit"
    return "nonunit"


def audit_public_real_targeted(n, per_branch, seed):
    rng = random.Random(seed)
    targets = ["unit", "zero", "nonunit"]
    branch_counts = {target: 0 for target in targets}
    rows = []
    first_failure = None
    for target in targets:
        attempts = 0
        while branch_counts[target] < per_branch and attempts < 20000:
            attempts += 1
            m = rng.choice([1, 2, 2, 3])
            A = [rng.randrange(1 << n) for _ in range(m)]
            At = [ah.xt_basis_change(a, n) for a in A]
            h = 1
            for a in At:
                h ^= ah.norm(a, n)
            if branch_of_h(h, n) != target:
                continue
            secret = rng.randrange(1 << n)
            B = []
            error_norms = 0
            for a in A:
                error = rng.randrange(1 << n)
                B.append(xmul(a, secret, n) ^ error)
                error_norms ^= xnorm(error, n)
            E = xnorm(secret, n) ^ error_norms
            points = public_points(A, B, E, n)
            got, meta = ah.affine_hull_public_x(A, B, E, n)
            failure = compare_exact_hull(points, got)
            if failure:
                failure.update({"suite": "public_real_targeted", "target": target, "A": A, "B": B, "E": E, "meta": meta})
                first_failure = failure
                break
            branch_counts[target] += 1
            rows.append({"target": target, "m": m, "witnesses": len(points), "attempts": attempts})
        if first_failure:
            break
    return {
        "n": n,
        "seed": seed,
        "per_branch": per_branch,
        "branch_counts": branch_counts,
        "rows": rows,
        "first_failure": first_failure,
        "all_pass": first_failure is None and all(branch_counts[t] == per_branch for t in targets),
    }


def exhaustive_public_n4_m1():
    n = 4
    checked = consistent = 0
    branch_counts = {"unit": 0, "zero": 0, "nonunit": 0, "inconsistent": 0}
    first_failure = None
    for a in range(1 << n):
        for b in range(1 << n):
            for E in range(1 << n):
                checked += 1
                points = public_points([a], [b], E, n)
                got, meta = ah.affine_hull_public_x([a], [b], E, n)
                failure = compare_exact_hull(points, got)
                if failure:
                    failure.update({"suite": "public_n4_m1", "a": a, "b": b, "E": E, "meta": meta})
                    first_failure = failure
                    break
                consistent += bool(points)
                branch = meta.get("branch", "inconsistent")
                branch_counts[branch] = branch_counts.get(branch, 0) + 1
            if first_failure:
                break
        if first_failure:
            break
    return {
        "checked": checked,
        "consistent": consistent,
        "branch_counts": branch_counts,
        "first_failure": first_failure,
        "all_pass": first_failure is None,
    }


def main():
    started = time.time()
    geometry = exhaustive_constrained_geometry(6)
    unitary = audit_unitary_kernels(7)
    public4 = exhaustive_public_n4_m1()
    public6_out_of_scope = audit_public_random(6, trials=20, seed=0xA6616E)
    public8 = audit_public_random(8, trials=300, seed=0xA6617E)
    real8_targeted = audit_public_real_targeted(8, per_branch=20, seed=0x8EA1)
    out = {
        "experiment": "hostile_affine_theorem_audit",
        "method": "independent exhaustive/bruteforce affine-hull comparison; deterministic seed where sampling is used",
        "constrained_geometry_exhaustive": geometry,
        "unitary_kernel_bruteforce": unitary,
        "public_n4_m1_exhaustive": public4,
        "public_n8_fixed_seed": public8,
        "public_real_n8_branch_targeted": real8_targeted,
        "negative_controls": {
            "public_n6_out_of_scope": public6_out_of_scope,
            "interpretation": "n=6 is outside the power-of-two public-ring theorem scope; deviation there is a scope control, not a theorem counterexample",
        },
        "summary": {
            "all_pass": all(x["all_pass"] for x in (geometry, unitary, public4, public8, real8_targeted)),
            "geometry_max_precision": 6,
            "unitary_max_precision": 7,
            "public_n8_branch_counts": public8["branch_counts"],
            "real_n8_targeted_branch_counts": real8_targeted["branch_counts"],
            "out_of_scope_n6_deviation_observed": not public6_out_of_scope["all_pass"],
        },
        "runtime_seconds": round(time.time() - started, 3),
    }
    path = ROOT / "results" / "hostile_affine_theorem_audit.json"
    path.write_text(json.dumps(out, indent=2) + "\n")
    print(json.dumps(out["summary"], indent=2))
    if not out["summary"]["all_pass"]:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
