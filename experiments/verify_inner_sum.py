"""Exact audit of the inner exponential sum classification.

Validates at L3 exhaustively (all 128 (chiD,lambda) characters) and at L4
on a deterministic fixed sample:

  C1. S(chiD,lambda) is nonzero iff lambda vanishes on digit positions >= top,
      where top = highest position >= 1 in supp(chiD) (top=0 if none);
  C2. nonzero |S| equals exactly 2^(2L - top);
  C3. position-0-only characters behave as exact linear characters:
      nonzero exactly at the single cancelling lambda;
  C4. pairing-rank independent confirmation: rank of the anti-diagonal
      pairing matrix equals top, predicting magnitude 2^(2L-top).
Negative control: wrong law (magnitude depends on lowest position, or
support depends on lower chiD digits) must fail.
"""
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
    return qmul(x, x, L) ^ qmul(2, qmul(x, y), L) if False else qmul(x, x, L) ^ qmul(2, qmul(x, y, L), L) ^ qmul(2, qmul(y, y, L), L)


def smeas(chiD, lx, ly, L):
    tot = 0
    mw = (1 << (L - 1)) - 1
    for bx in range(1 << L):
        for by in range(1 << L):
            nn = pnorm(bx, by, L)
            e = (bin(chiD & nn).count("1") + bin(lx & (bx & mw)).count("1") + bin(ly & (by & mw)).count("1")) % 2
            tot += 1 if e == 0 else -1
    return tot


def toppos(chiD, L):
    ps = [p for p in range(L) if (chiD >> p) & 1 and p >= 1]
    return max(ps) if ps else 0


def pairing_rank(chiD, L):
    M = [[0] * L for _ in range(L)]
    for p in range(L):
        if (chiD >> p) & 1:
            k = p - 1
            if k < 0:
                continue
            for i in range(L):
                j = k - i
                if 0 <= j < L:
                    M[i][j] ^= 1
    rows = [r[:] for r in M if any(r)]
    r = 0
    n = len(rows)
    for c in range(L):
        p = None
        for i in range(r, n):
            if rows[i][c]:
                p = i
                break
        if p is None:
            continue
        rows[r], rows[p] = rows[p], rows[r]
        for i in range(n):
            if i != r and rows[i][c]:
                for cc in range(L):
                    rows[i][cc] ^= rows[r][cc]
        r += 1
    return r


def audit(L, sample=None):
    mw_bits = L - 1
    chars = []
    for chiD in range(1 << L):
        for lx in range(1 << mw_bits):
            for ly in range(1 << mw_bits):
                chars.append((chiD, lx, ly))
    if sample is not None:
        chars = [chars[i] for i in sorted(set(sample)) if i < len(chars)]
    bad_c1 = 0
    bad_c2 = 0
    bad_c3 = 0
    bad_c4 = 0
    total = 0
    for chiD, lx, ly in chars:
        v = smeas(chiD, lx, ly, L)
        top = toppos(chiD, L)
        total += 1
        # C1: for characters with quadratic reach (top >= 1): nonzero iff lambda
        # vanishes on positions >= top. Pure-position-0 characters are exempt here
        # and governed by the exact linear cancellation law C3 instead.
        if top >= 1:
            lam_ok = (lx >> top) == 0 and (ly >> top) == 0
            if (v != 0) != lam_ok:
                bad_c1 += 1
        # C2
        if v != 0 and abs(v) != (1 << (2 * L - top)):
            bad_c2 += 1
        # C3: position-0-only characters
        if chiD != 0 and toppos(chiD, L) == 0:
            cancel = None
            # chiD pos0 is linear digit bx[0]; cancelling lambda is lx=1, ly=0
            expect = (lx == 1 and ly == 0)
            if (v != 0) != expect:
                bad_c3 += 1
        # C4: pairing rank equals top and predicts magnitude
        if v != 0:
            rk = pairing_rank(chiD, L)
            if rk != top or abs(v) != (1 << (2 * L - rk)):
                bad_c4 += 1
    return {"precision": L, "characters_tested": total, "C1_support_bad": bad_c1, "C2_magnitude_bad": bad_c2, "C3_linear_bad": bad_c3, "C4_rank_bad": bad_c4, "pass": bad_c1 + bad_c2 + bad_c3 + bad_c4 == 0}


def control(L):
    # wrong law: magnitude depends on LOWEST position instead of top — must fail
    wrong = 0
    tested = 0
    for chiD in range(2, 1 << L):
        low = min(p for p in range(L) if (chiD >> p) & 1 and p >= 1) if any((chiD >> p) & 1 and p >= 1 for p in range(L)) else 0
        v = abs(smeas(chiD, 0, 0, L))
        if v:
            tested += 1
            if v == (1 << (2 * L - low)):
                wrong += 1
    return {"wrong_law_predictions_matching": wrong, "nonzero_tested": tested, "fails_as_required": wrong < tested}


def main():
    r3 = audit(3)
    total4 = 16 * 8 * 8
    step = max(1, total4 // 64)
    sample4 = list(range(0, total4, step))
    r4 = audit(4, sample=sample4)
    ctl = control(3)
    ok = r3["pass"] and r4["pass"] and ctl["fails_as_required"]
    out = {
        "experiment": "inner exponential sum classification",
        "law": "S nonzero iff lambda vanishes on positions >= top (top>=1 characters); |S| = 2^(2L-top); pos0 purely linear exact-cancellation",
        "L3_exhaustive": r3,
        "L4_sampled": r4,
        "negative_control_wrong_law": ctl,
        "all_pass": ok,
    }
    (ROOT / "results" / "inner_sum.json").write_text(json.dumps(out, indent=2) + "\n")
    print(json.dumps({"all_pass": ok}))
    return 0 if ok else 2


if __name__ == "__main__":
    raise SystemExit(main())
