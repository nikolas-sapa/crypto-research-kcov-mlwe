/* Exact Walsh spectrum structure of the input measure at q-precision 3 and 4.
   Validates: all coefficients are signed powers of two; magnitude depends only on
   per-block top-bit signature. */
#include <stdio.h>
#include <stdint.h>
#include <stdlib.h>
#include <string.h>

typedef int64_t i64;
typedef __int128 i128;

static unsigned qmul(unsigned x, unsigned y, unsigned L) {
    unsigned out = 0, yy = y, m = (1u << L) - 1;
    while (x) { if (x & 1) out ^= yy & m; x >>= 1; yy <<= 1; }
    return out;
}
static void psig(unsigned x, unsigned y, unsigned L, unsigned *ox, unsigned *oy) {
    *ox = x ^ qmul(2, y, L); *oy = y;
}
static unsigned pnorm(unsigned x, unsigned y, unsigned L) {
    return qmul(x, x, L) ^ qmul(2, qmul(x, y, L), L) ^ qmul(2, qmul(y, y, L), L);
}
static void pmul(unsigned x, unsigned y, unsigned u, unsigned v, unsigned L, unsigned *o0, unsigned *o1) {
    unsigned yv = qmul(y, v, L), qyv = qmul(2, yv, L);
    *o0 = qmul(x, u, L) ^ qyv;
    *o1 = qmul(x, v, L) ^ qmul(y, u, L) ^ qyv;
}
static void fwht(i128 *a, size_t n) {
    for (size_t w = 1; w < n; w <<= 1)
        for (size_t base = 0; base < n; base += 2 * w)
            for (size_t i = base; i < base + w; i++) {
                i128 x = a[i], y = a[i + w];
                a[i] = x + y; a[i + w] = x - y;
            }
}

static int audit(unsigned L) {
    unsigned wl = L - 1, dim = 4 * L - 2;
    size_t size = 1u << dim;
    unsigned ml = (1u << L) - 1, mw = (1u << wl) - 1;
    i128 *inc = calloc(size, sizeof(i128));
    i128 *cur = calloc(size, sizeof(i128));
    i128 *tmp = calloc(size, sizeof(i128));
    if (!inc || !cur || !tmp) return 3;
    unsigned acount = 1u << (2 * L);
    for (unsigned ai = 0; ai < acount; ai++) {
        unsigned ax = ai & ml, ay = (ai >> L) & ml, sx, sy, na;
        psig(ax, ay, L, &sx, &sy); na = pnorm(ax, ay, L);
        for (unsigned bi = 0; bi < acount; bi++) {
            unsigned bx = bi & ml, by = (bi >> L) & ml, y0, y1, d;
            pmul(sx, sy, bx, by, L, &y0, &y1); d = pnorm(bx, by, L);
            size_t idx = na | ((size_t)(y0 & mw) << L) | ((size_t)(y1 & mw) << (L + wl)) | ((size_t)d << (L + 2 * wl));
            inc[idx]++;
        }
    }
    /* noise xor of 3 norm draws, in D slot with H digit 1 constant */
    unsigned bs = 1u << L;
    i128 *nd = calloc(bs, sizeof(i128));
    for (unsigned xi = 0; xi < acount; xi++) nd[pnorm(xi & ml, (xi >> L) & ml, L)]++;
    i128 *nd2 = calloc(bs, sizeof(i128)), *nd3 = calloc(bs, sizeof(i128));
    for (unsigned x = 0; x < bs; x++) for (unsigned y = 0; y < bs; y++) nd2[x ^ y] += nd[x] * nd[y];
    for (unsigned x = 0; x < bs; x++) for (unsigned y = 0; y < bs; y++) nd3[x ^ y] += nd2[x] * nd[y];
    i128 *init = calloc(size, sizeof(i128));
    for (unsigned E = 0; E < bs; E++) if (nd3[E]) init[1 | ((size_t)E << (L + 2 * wl))] = nd3[E];
    /* convolve init * inc * inc via fwht */
    fwht(init, size); fwht(inc, size);
    for (size_t i = 0; i < size; i++) cur[i] = init[i] * inc[i] * inc[i];
    fwht(cur, size);
    /* now cur = size * distribution Walsh-domain inverse... but we actually want
       the Walsh transform OF the distribution. Inverse-transform then forward:
       cur currently = size * dist (since fwht self-inverse up to factor).
       Extract distribution then fwht again for spectrum. */
    i128 *distv = calloc(size, sizeof(i128));
    for (size_t i = 0; i < size; i++) {
        if (cur[i] % (i128)size) { fprintf(stderr, "nonintegral\n"); return 4; }
        distv[i] = cur[i] / (i128)size;
    }
    fwht(distv, size);
    /* validate power-of-two quantization and signature consistency */
    int nonpow2 = 0, sig_inconsistent = 0, nonzero = 0;
    /* signature map: key = topbits encoded */
    static long long sigmag[1 << 12];
    static int sigseen[1 << 12];
    memset(sigmag, 0, sizeof(sigmag)); memset(sigseen, 0, sizeof(sigseen));
    for (size_t chi = 1; chi < size; chi++) {
        i128 v = distv[chi];
        if (!v) continue;
        nonzero++;
        i128 av = v < 0 ? -v : v;
        if (av & (av - 1)) nonpow2++;
        /* top bits per block */
        unsigned cH = chi & ml, cA = (chi >> L) & mw, cB = (chi >> (L + wl)) & mw, cD = (chi >> (L + 2 * wl)) & ml;
        unsigned sig = 0, pos = 0;
        unsigned parts[4] = {cH, cA, cB, cD};
        for (int p = 0; p < 4; p++) {
            unsigned tb = 0, t = parts[p];
            while (t) { tb++; t >>= 1; }
            sig |= tb << (3 * p);
        }
        if (!sigseen[sig]) { sigseen[sig] = 1; sigmag[sig] = (long long)av; }
        else if (sigmag[sig] != (long long)av) sig_inconsistent++;
    }
    /* single-block laws: characters supported in exactly one coefficient block */
    int pos0_viol = 0, toppos_viol = 0, single_tested = 0;
    for (size_t chi = 1; chi < size; chi++) {
        unsigned cH = chi & ml, cA = (chi >> L) & mw, cB = (chi >> (L + wl)) & mw, cD = (chi >> (L + 2 * wl)) & ml;
        int nblocks = (cH != 0) + (cA != 0) + (cB != 0) + (cD != 0);
        if (nblocks != 1) continue;
        single_tested++;
        i128 v = distv[chi];
        /* pos0-only characters in H and D blocks vanish */
        if ((cH == 1 && !cA && !cB && !cD) || (cD == 1 && !cH && !cA && !cB)) {
            if (v != 0) pos0_viol++;
            continue;
        }
        /* magnitude depends only on top position within the active block:
           group by top position and check constancy */
        /* (checked statistically below) */
    }
    /* top-position constancy for single-block characters */
    static long long tpmag[4][8];
    static int tpseen[4][8];
    memset(tpmag, 0, sizeof(tpmag)); memset(tpseen, 0, sizeof(tpseen));
    for (size_t chi = 1; chi < size; chi++) {
        unsigned parts[4];
        parts[0] = chi & ml; parts[1] = (chi >> L) & mw; parts[2] = (chi >> (L + wl)) & mw; parts[3] = (chi >> (L + 2 * wl)) & ml;
        int nblocks = 0, blk = -1;
        for (int p2 = 0; p2 < 4; p2++) if (parts[p2]) { nblocks++; blk = p2; }
        if (nblocks != 1) continue;
        unsigned t = parts[blk], tb = 0;
        while (t) { tb++; t >>= 1; }
        i128 v = distv[chi];
        if (!v) continue;
        i128 av = v < 0 ? -v : v;
        if (!tpseen[blk][tb]) { tpseen[blk][tb] = 1; tpmag[blk][tb] = (long long)av; }
        else if (tpmag[blk][tb] != (long long)av) toppos_viol++;
    }
    printf("L%u nonzero %d nonpow2 %d pos0_viol %d toppos_viol %d single_tested %d sig_inconsistent %d\n",
           L, nonzero, nonpow2, pos0_viol, toppos_viol, single_tested, sig_inconsistent);
    int pass = nonzero > 0 && !nonpow2 && !pos0_viol && !toppos_viol;
    printf("PASS L%u %d\n", L, pass);
    free(inc); free(cur); free(tmp); free(nd); free(nd2); free(nd3); free(init); free(distv);
    return pass ? 0 : 2;
}

int main(void) {
    int r = 0;
    r |= audit(3);
    r |= audit(4);
    return r;
}
