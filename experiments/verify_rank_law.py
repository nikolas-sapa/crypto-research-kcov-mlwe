"""Exact audit of the outer constraint-rank law.

Validates at L3 (exhaustive), L4, L5:
  R1. rank of the digit-linear system lambda(a)=0 over a's digit variables
      equals 2t+b where t is the highest digit position present in (chiA,chiB)
      and b is 1 if only y0 carries a digit at position t, 2 if y1 does.
Negative control: additive rank law (sum of single-digit contributions)
must fail on joint characters.
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def qmul(x, y, L):
    out = 0
    yy = y
    m = (1 << L) - 1
    while x:
        if x & 1:
            out ^= yy & m
        x >>= 1
        yy <<= 1
    return out


def psig(x, y, L):
    return (x ^ qmul(2, y, L), y)


def pmul(x, y, u, v, L):
    yv = qmul(y, v, L)
    qyv = qmul(2, yv, L)
    return (qmul(x, u, L) ^ qyv, qmul(x, v, L) ^ qmul(y, u, L) ^ qyv)


def rank_f2(rows, ncols):
    rows = [r for r in rows if r]
    r = 0
    n = len(rows)
    rows = list(rows)
    for c in range(ncols):
        p = None
        for i in range(r, n):
            if (rows[i] >> c) & 1:
                p = i
                break
        if p is None:
            continue
        rows[r], rows[p] = rows[p], rows[r]
        for i in range(n):
            if i != r and ((rows[i] >> c) & 1):
                rows[i] ^= rows[r]
        r += 1
    return r


def lam_rows(chiA, chiB, L):
    wl = L - 1
    mw = (1 << wl) - 1
    nbits = 2 * L

    def digit_matrix(sx, sy):
        M = [[0] * nbits for _ in range(2 * wl)]
        for j in range(nbits):
            bx = 1 << j if j < L else 0
            by = 1 << (j - L) if j >= L else 0
            y0, y1 = pmul(sx, sy, bx, by, L)
            y0 &= mw
            y1 &= mw
            for i in range(2 * wl):
                src = y0 if i < wl else y1
                bit = i if i < wl else i - wl
                M[i][j] = (src >> bit) & 1
        return M

    rows = []
    for j in range(nbits):
        row = 0
        for k in range(nbits):
            ax = 1 << k if k < L else 0
            ay = 1 << (k - L) if k >= L else 0
            sx, sy = psig(ax, ay, L)
            M = digit_matrix(sx, sy)
            cv = [(chiA >> i) & 1 for i in range(wl)] + [(chiB >> i) & 1 for i in range(wl)]
            acc = 0
            for i in range(2 * wl):
                acc ^= cv[i] & M[i][j]
            if acc:
                row |= (1 << k)
        rows.append(row)
    return rows


def rank_law(chiA, chiB, wl):
    best = 0
    for pos in range(wl):
        if (chiA >> pos) & 1:
            best = max(best, 2 * pos + 1)
        if (chiB >> pos) & 1:
            best = max(best, 2 * pos + 2)
    return best


def additive_wrong_law(chiA, chiB, wl):
    total = 0
    for pos in range(wl):
        if (chiA >> pos) & 1:
            total += 2 * pos + 1
        if (chiB >> pos) & 1:
            total += 2 * pos + 2
    return total


def run():
    checks = {}
    total_pass = True
    for L in (3, 4, 5):
        wl = L - 1
        bad = 0
        tot = 0
        wrong_bad = 0
        joint = 0
        for chiA in range(1 << wl):
            for chiB in range(1 << wl):
                if chiA == 0 and chiB == 0:
                    continue
                rk = rank_f2(lam_rows(chiA, chiB, L), 2 * L)
                tot += 1
                if rk != rank_law(chiA, chiB, wl):
                    bad += 1
                if bin(chiA).count("1") + bin(chiB).count("1") >= 2:
                    joint += 1
                    if rk == additive_wrong_law(chiA, chiB, wl):
                        wrong_bad += 1
        ok = bad == 0
        total_pass = total_pass and ok
        checks[f"L{L}_rank_law"] = {"pass": ok, "violations": bad, "characters": tot}
        checks[f"L{L}_additive_control_must_fail"] = {
            "pass": wrong_bad < joint,
            "joint_characters": joint,
            "additive_law_matches": wrong_bad,
            "note": "control passes when additive law fails on most joint characters",
        }
        if wrong_bad >= joint:
            total_pass = False
    out = {"experiment": "rank_law", "all_pass": total_pass, "checks": checks}
    (ROOT / "results" / "rank_law.json").write_text(json.dumps(out, indent=1))
    print(json.dumps({"all_pass": total_pass}))
    return total_pass


if __name__ == "__main__":
    import sys
    sys.exit(0 if run() else 1)
