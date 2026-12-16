"""Exact audit of the inc-piece composition identity and H/D factorization.

At L3 exhaustive (all 1024 characters):
  P1. composition: direct FWHT of the inc distribution equals the outer-sum
      composition sum_a (-1)^{chiH.N(a)} S(chiD, M(a)^T(chiA,chiB)) exactly,
      including all interference characters;
  P2. pure H/D factorization: W(chi) = S(chiD,0) . Nsum(chiH) exactly.
Negative control: composition with the witness characters NOT transformed by
the multiplication matrix (naive lambda = (chiA,chiB)) must fail.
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


def pnorm(x, y, L):
    return qmul(x, x, L) ^ qmul(2, qmul(x, y, L), L) ^ qmul(2, qmul(y, y, L), L)


def digit_matrix(sx, sy, L, wl, mw):
    M = [[0] * (2 * L) for _ in range(2 * wl)]
    for j in range(2 * L):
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


def run():
    L = 3
    wl = L - 1
    mw = (1 << wl) - 1
    # enumerate inc distribution once
    dist = {}
    for ax in range(1 << L):
        for ay in range(1 << L):
            sx, sy = psig(ax, ay, L)
            for bx in range(1 << L):
                for by in range(1 << L):
                    y0, y1 = pmul(sx, sy, bx, by, L)
                    na = pnorm(ax, ay, L)
                    nb = pnorm(bx, by, L)
                    key = (na, nb, y0 & mw, y1 & mw)
                    dist[key] = dist.get(key, 0) + 1

    def Wdirect(chiH, chiD, chiA, chiB):
        tot = 0
        for (na, nb, y0, y1), cnt in dist.items():
            e = (bin(chiH & na).count("1") + bin(chiD & nb).count("1")
                 + bin(chiA & y0).count("1") + bin(chiB & y1).count("1")) % 2
            tot += (1 if e == 0 else -1) * cnt
        return tot

    def S_inner(chiD, lx, ly):
        tot = 0
        for bx in range(1 << L):
            for by in range(1 << L):
                nb = pnorm(bx, by, L)
                e = (bin(chiD & nb).count("1") + bin(lx & (bx & mw)).count("1")
                     + bin(ly & (by & mw)).count("1")) % 2
                tot += 1 if e == 0 else -1
        return tot

    def lam_of(ax, ay, chiA, chiB):
        sx, sy = psig(ax, ay, L)
        M = digit_matrix(sx, sy, L, wl, mw)
        cv = [(chiA >> i) & 1 for i in range(wl)] + [(chiB >> i) & 1 for i in range(wl)]
        lx = 0
        ly = 0
        for j in range(L):
            acc = 0
            for i in range(2 * wl):
                acc ^= cv[i] & M[i][j]
            if acc:
                lx |= (1 << j)
        for j in range(L):
            acc = 0
            for i in range(2 * wl):
                acc ^= cv[i] & M[i][L + j]
            if acc:
                ly |= (1 << j)
        return lx, ly

    def Wcomp(chiH, chiD, chiA, chiB):
        tot = 0
        for ax in range(1 << L):
            for ay in range(1 << L):
                na = pnorm(ax, ay, L)
                e = bin(chiH & na).count("1") % 2
                lx, ly = lam_of(ax, ay, chiA, chiB)
                s = S_inner(chiD, lx, ly)
                tot += (1 if e == 0 else -1) * s
        return tot

    def nsum(chi):
        tot = 0
        for ax in range(1 << L):
            for ay in range(1 << L):
                na = pnorm(ax, ay, L)
                e = bin(chi & na).count("1") % 2
                tot += 1 if e == 0 else -1
        return tot

    comp_bad = 0
    comp_tot = 0
    fact_bad = 0
    fact_tot = 0
    naive_bad_control = 0
    naive_tot = 0
    for chiH in range(1 << L):
        for chiD in range(1 << L):
            for chiA in range(1 << wl):
                for chiB in range(1 << wl):
                    wd = Wdirect(chiH, chiD, chiA, chiB)
                    wc = Wcomp(chiH, chiD, chiA, chiB)
                    comp_tot += 1
                    if wd != wc:
                        comp_bad += 1
                    if chiA == 0 and chiB == 0:
                        fact_tot += 1
                        if wd != S_inner(chiD, 0, 0) * nsum(chiH):
                            fact_bad += 1
                    else:
                        # negative control: naive untransformed lambda
                        wn = 0
                        for ax in range(1 << L):
                            for ay in range(1 << L):
                                na = pnorm(ax, ay, L)
                                e = bin(chiH & na).count("1") % 2
                                s = S_inner(chiD, chiA, chiB)
                                wn += (1 if e == 0 else -1) * s
                        naive_tot += 1
                        if wn == wd:
                            naive_bad_control += 1
    checks = {
        "P1_composition_exact": {"pass": comp_bad == 0, "mismatches": comp_bad, "characters": comp_tot},
        "P2_hd_factorization": {"pass": fact_bad == 0, "mismatches": fact_bad, "characters": fact_tot},
        "control_naive_lambda_must_fail": {
            "pass": naive_bad_control < naive_tot // 2,
            "naive_matches": naive_bad_control,
            "interference_characters": naive_tot,
        },
    }
    total = all(c["pass"] for c in checks.values())
    out = {"experiment": "composition", "all_pass": total, "checks": checks}
    (ROOT / "results" / "composition.json").write_text(json.dumps(out, indent=1))
    print(json.dumps({"all_pass": total, "comp_bad": comp_bad, "fact_bad": fact_bad, "naive_matches": naive_bad_control}))
    return total


if __name__ == "__main__":
    import sys
    sys.exit(0 if run() else 1)
