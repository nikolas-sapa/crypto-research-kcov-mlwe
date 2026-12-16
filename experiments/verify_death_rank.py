"""Exact audit of the death-rank law for mortal states."""
import json
from fractions import Fraction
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


def pnorm(x, y, L):
    return qmul(x, x, L) ^ qmul(2, qmul(x, y, L), L) ^ qmul(2, qmul(y, y, L), L)


def F(H, A, B, D, x, y, L):
    return D ^ qmul(H, pnorm(x, y, L), L) ^ qmul(2, qmul(A, y, L) ^ qmul(B, x, L), L)


def solve_f2(rows, rhs, ncols):
    rows = list(rows)
    rhs = list(rhs)
    n = len(rows)
    r = 0
    for c in range(ncols):
        p = None
        for i in range(r, n):
            if (rows[i] >> c) & 1:
                p = i
                break
        if p is None:
            continue
        rows[r], rows[p] = rows[p], rows[r]
        rhs[r], rhs[p] = rhs[p], rhs[r]
        for i in range(n):
            if i != r and ((rows[i] >> c) & 1):
                rows[i] ^= rows[r]
                rhs[i] ^= rhs[r]
        r += 1
    for i in range(r, n):
        if rows[i] == 0 and rhs[i]:
            return False, 0
    return True, ncols - r


def audit(L, mutate=False):
    wl = L - 1
    mw = (1 << wl) - 1
    tot = 0
    bad = 0
    hist = {}
    for H in range(2, 1 << L, 2):
        for A in range(0, 1 << wl, 2):
            for B in range(0, 1 << wl, 2):
                for D in range(1 << L):
                    zs = []
                    for zi in range(1 << (2 * wl)):
                        x = zi & mw
                        y = (zi >> wl) & mw
                        if F(H, A, B, D, x, y, L) == 0:
                            zs.append((x, y))
                    if not zs:
                        continue
                    tot += 1
                    rows = []
                    rhs = []
                    for x, y in zs:
                        n0 = pnorm(x, y, 1)
                        u = 1 | ((y & 1) << 1) | ((x & 1) << 2) | (n0 << 3)
                        if mutate:
                            u &= ~1
                        obs = (F(H, A, B, D, x, y, L + 1) >> L) & 1
                        rows.append(u)
                        rhs.append(obs ^ 1)
                    cons, dim = solve_f2(rows, rhs, 4)
                    pred = Fraction(2 ** dim, 16) if cons else Fraction(0)
                    deathp = 0
                    for wv in range(16):
                        dd = wv & 1
                        a = (wv >> 1) & 1
                        b = (wv >> 2) & 1
                        h = (wv >> 3) & 1
                        alive = False
                        for x, y in zs:
                            obs = (F(H, A, B, D, x, y, L + 1) >> L) & 1
                            n0 = pnorm(x, y, 1)
                            T = obs ^ dd ^ (a & (y & 1)) ^ (b & (x & 1)) ^ (h & n0)
                            if T == 0:
                                alive = True
                                break
                        if not alive:
                            deathp += 1
                    act = Fraction(deathp, 16)
                    key = str((cons, dim if cons else None))
                    hist[key] = hist.get(key, 0) + 1
                    if pred != act:
                        bad += 1
    return {
        "precision": L,
        "mortal_states": tot,
        "rank_law_mismatches": bad,
        "consistency_histogram": hist,
        "pass": tot > 0 and (bad > 0 if mutate else bad == 0),
    }


def main():
    rows = [audit(3), audit(4)]
    control = audit(4, mutate=True)
    ok = all(r["pass"] for r in rows) and control["pass"]
    out = {
        "experiment": "death-rank law for mortal states",
        "method": "exact F2 rank/consistency computation of the affine obstruction system vs brute-force enumeration of digit patterns",
        "law": "death probability equals 2^(dim-4) when the obstruction system w.u(z)=obs(z)^1 is consistent, else 0",
        "rows": rows,
        "dropped_constant_negative_control": control,
        "all_pass": ok,
    }
    (ROOT / "results" / "death_rank.json").write_text(json.dumps(out, indent=2) + "\n")
    print(json.dumps({"all_pass": ok}))
    return 0 if ok else 2


if __name__ == "__main__":
    raise SystemExit(main())
