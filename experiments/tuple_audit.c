// Full joint distribution of unit digit tuples conditional on valuation J.
// If exactly uniform over all 2^m patterns, digits are fully independent uniform.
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
    int K = argc > 1 ? atoi(argv[1]) : 7;
    unsigned long long sz = 1ull << (2 * K);
    unsigned mask = (1u << K) - 1;
    printf("K=%d full-tuple uniformity test\n", K);
    int maxbad = 0;
    for (int J = 0; J < K - 3; J++) {
        int npos = K - J;      // valid unit digit positions 0..npos-1
        int nfree = npos - 2;   // free digit positions 2..npos-1
        if (nfree < 1) continue;
        int npat = 1 << nfree;
        unsigned long long *hist = calloc(npat, sizeof(unsigned long long));
        unsigned long long tot = 0;
        for (unsigned long long idx = 0; idx < sz; idx++) {
            unsigned a0 = idx & mask, a1 = (idx >> K) & mask;
            unsigned qv = Qform(a0, a1, K);
            if (!qv || __builtin_ctz(qv) != J) continue;
            unsigned u = qv >> J;
            unsigned pat = (u >> 2) & (npat - 1);
            hist[pat]++;
            tot++;
        }
        // check exact uniformity
        int bad = 0;
        unsigned long long expect = tot / npat;
        for (int p = 0; p < npat; p++) if (hist[p] != expect) bad++;
        printf("J=%d free=%d patterns=%d total=%llu expect=%llu nonuniform_patterns=%d %s\n",
               J, nfree, npat, tot, expect, bad,
               (tot % npat == 0 && bad == 0) ? "EXACT-UNIFORM" : (bad==0?"uniform-but-uneven-total":"DEVIATION"));
        if (bad > maxbad) maxbad = bad;
        free(hist);
    }
    printf("verdict: %s\n", maxbad == 0 ? "ALL EXACT UNIFORM" : "DEVIATIONS EXIST");
    return 0;
}
