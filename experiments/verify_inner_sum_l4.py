import json, sys
sys.path.insert(0, 'experiments')
def qmul(x, y, L):
    out = 0; yy = y; m = (1 << L) - 1
    while x:
        if x & 1: out ^= yy & m
        x >>= 1; yy <<= 1
    return out
def pnorm(x, y, L):
    return qmul(x, x, L) ^ qmul(2, qmul(x, y, L), L) ^ qmul(2, qmul(y, y, L), L)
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
L = 4
wl = L - 1
bad_c1 = 0; bad_c2 = 0; bad_c3 = 0; tot = 0
for chiD in range(1 << L):
    top = toppos(chiD, L)
    for lx in range(1 << wl):
        for ly in range(1 << wl):
            s = smeas(chiD, lx, ly, L)
            tot += 1
            lampos = [p for p in range(wl) if (lx >> p) & 1] + [p for p in range(wl) if (ly >> p) & 1]
            hi = any(p >= top for p in lampos)
            if top >= 1:
                nonzero_pred = not hi
                if (s != 0) != nonzero_pred: bad_c1 += 1
                if s != 0 and abs(s) != 2 ** (2 * L - top): bad_c2 += 1
            else:
                if chiD == 0:
                    if (s != 0) != (lx == 0 and ly == 0): bad_c3 += 1
                else:
                    # pos0-only: cancelling lambda
                    if (s != 0) != (ly == 0 and lx == 1): bad_c3 += 1
                if s != 0 and abs(s) != 2 ** (2 * L): bad_c2 += 1
out = {"L": L, "characters": tot, "c1_violations": bad_c1, "c2_violations": bad_c2, "c3_violations": bad_c3,
       "all_pass": bad_c1 == 0 and bad_c2 == 0 and bad_c3 == 0}
open("results/inner_sum_l4_exhaustive.json", "w").write(json.dumps(out, indent=1))
print(json.dumps(out))
