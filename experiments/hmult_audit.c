// H-multiplication scrambling test: X norm-drawn, H independent unit 1+qU form.
// Claim used in 4/7 proof: Y = H*X preserves post-normalization digit uniformity.
// Exact enumeration at precision K over independent norm draws and unit draws.
#include <stdio.h>
#include <stdlib.h>

static inline unsigned qmul(unsigned a, unsigned b, int K) {
    unsigned r = 0;
    for (int i = 0; i < K; i++) if ((a >> i) & 1)
        for (int j = 0; j < K - i; j++) if ((b >> j) & 1)
            r ^= 1u << (i + j);
    return r;
}
static inline unsigned Qform(unsigned a0, unsigned a1, int K) {
    return qmul(a0,a0,K) ^ (((qmul(a0,a1,K) ^ qmul(a1,a1,K)) << 1) & ((1u<<K)-1));
}

int main(int argc, char **argv) {
    int K = argc > 1 ? atoi(argv[1]) : 6;
    unsigned mask = (1u << K) - 1;
    unsigned long long sz2 = 1ull << (2 * K);
    unsigned long long *ndist = calloc(1u << K, sizeof(unsigned long long));
    for (unsigned long long idx = 0; idx < sz2; idx++)
        ndist[Qform(idx & mask, (idx >> K) & mask, K)]++;
    // H = units of form 1 + q*c (any unit actually: constant digit 1); enumerate all units mod q^K
    // Y = H*X for X norm-drawn nonzero. Check post-normalization digits at positions 2,3 uniform per valuation.
    static unsigned long long hist[20][4];
    static unsigned long long vtot[20];
    for (unsigned x = 1; x <= mask; x++) {
        if (!ndist[x]) continue;
        for (unsigned h = 0; h <= mask; h++) {
            if (!(h & 1)) continue;  // units only
            unsigned y = qmul(h, x, K);
            if (!y) continue;
            unsigned long long w8 = ndist[x];
            int V = __builtin_ctz(y);
            if (V > K - 4 || V >= 20) continue;
            int pat = (y >> (V + 2)) & 3;
            hist[V][pat] += w8;
            vtot[V] += w8;
        }
    }
    printf("K=%d H-multiplication post-normalization digit test\n", K);
    int allbad = 0;
    for (int V = 0; V < K - 3 && V < 20; V++) {
        if (!vtot[V]) continue;
        int bad = 0;
        for (int p = 0; p < 4; p++) if (hist[V][p] * 4 != vtot[V]) bad++;
        printf("V=%d total=%llu %llu %llu %llu %llu %s\n", V, vtot[V],
               hist[V][0], hist[V][1], hist[V][2], hist[V][3], bad ? "DEVIATION" : "EXACT-UNIFORM");
        if (bad) allbad++;
    }
    printf("verdict: %s\n", allbad ? "DEVIATIONS" : "ALL EXACT UNIFORM");
    return 0;
}
