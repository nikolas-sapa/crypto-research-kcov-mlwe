"""Stateless exact audit of critical witness-fiber geometry."""
import json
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


def norm(x, y, k):
    return qmul(x, x, k) ^ qmul(2, qmul(x, y, k), k) ^ qmul(2, qmul(y, y, k), k)


def valuation(x, k):
    return (x & -x).bit_length() - 1 if x else k


def wrong_norm(x, y, k):
    return qmul(x, x, k) ^ qmul(2, qmul(y, y, k), k)


def critical_rows(k, mutate=False):
    wl = k - 1
    mw = (1 << wl) - 1
    out = []
    for H in range(1 << k):
        hv = valuation(H, k)
        for A in range(1 << wl):
            for B in range(1 << wl):
                for D in range(1 << k):
                    zs = []
                    for zi in range(1 << (2 * wl)):
                        x = zi & mw
                        y = (zi >> wl) & mw
                        cross = qmul(A, y, k) ^ qmul(B, x, k)
                        if mutate:
                            cross = qmul(A, x, k) ^ qmul(B, y, k)
                        nf = wrong_norm if mutate else norm
                        if (D ^ qmul(H, nf(x, y, k), k) ^ qmul(2, cross, k)) == 0:
                            zs.append((x, y))
                    if not zs:
                        continue
                    any_lift = False
                    for x, y in zs:
                        cross_hi = qmul(A, y, k + 1) ^ qmul(B, x, k + 1)
                        if mutate:
                            cross_hi = qmul(A, x, k + 1) ^ qmul(B, y, k + 1)
                        base = D ^ qmul(H, nf(x, y, k + 1), k + 1) ^ qmul(2, cross_hi, k + 1)
                        obs = (base >> k) & 1
                        c0 = (qmul(H, y, k + 1) ^ B) & 1
                        c1 = (qmul(H, x, k + 1) ^ A) & 1
                        if any((obs ^ (c0 & e1) ^ (c1 & e0)) == 0 for e0 in (0, 1) for e1 in (0, 1)):
                            any_lift = True
                    if not any_lift:
                        out.append((H, hv, A, B, D, zs))
    return out


def fiber_info(zs, wl):
    base = zs[0]
    ss = set(zs)
    affine = all(((a[0] ^ b[0] ^ base[0]), (a[1] ^ b[1] ^ base[1])) in ss for a in ss for b in ss)
    xs = sorted({x for x, y in zs})
    ys = sorted({y for x, y in zs})
    rectangular = len(zs) == len(xs) * len(ys) and all((x, y) in ss for x in xs for y in ys)
    dx = len(xs).bit_length() - 1
    dy = len(ys).bit_length() - 1

    def tail(vals, d):
        b = vals[0]
        diffs = {x ^ b for x in vals}
        start = wl - d
        return diffs == {mask << start for mask in range(1 << d)}

    return affine, rectangular, dx, dy, tail(xs, dx), tail(ys, dy)


def audit(k, mutate=False):
    rows = critical_rows(k, mutate)
    bad = []
    counts = {}
    for H, hv, A, B, D, zs in rows:
        counts[str((hv, len(zs)))] = counts.get(str((hv, len(zs))), 0) + 1
        got = fiber_info(zs, k - 1)
        dim = k + hv - 2
        expected = (True, True, dim // 2, dim - dim // 2, True, True)
        if got != expected:
            bad.append({"state": [H, hv, A, B, D], "got": got, "expected": expected})
    return {"precision": k, "critical_states": len(rows), "count_by_valuation_and_size": counts, "failures": bad[:4], "pass": bool(bad) if mutate else not bad}


def main():
    rows = [audit(3), audit(4)]
    control = audit(4, True)
    ok = all(r["pass"] for r in rows) and control["pass"]
    out = {
        "experiment": "stateless critical witness-fiber geometry",
        "method": "exhaustive exact enumeration of all truncated state residues and witness fibers",
        "law": "critical fibers are affine rectangular tail spaces; dimension L+v-2 split floor/ceil between algebra components",
        "rows": rows,
        "mutated_cross_negative_control": control,
        "all_pass": ok,
    }
    (ROOT / "results" / "critical_witness_fibers.json").write_text(json.dumps(out, indent=2) + "\n")
    print(json.dumps({"all_pass": ok}))
    return 0 if ok else 2


if __name__ == "__main__":
    raise SystemExit(main())
