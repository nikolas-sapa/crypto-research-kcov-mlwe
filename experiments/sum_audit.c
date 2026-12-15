// Sum-of-two-independent-norms scrambling: X=N(a), Y=N(b) independent uniform draws.
// W = X+Y. Normalize: strip valuation V=v(W), unit digits of W/q^V should be
// independent uniform at positions 2.. (scrambled), and V geometric.
// Exact enumeration over pairs at precision K, aggregate over all (a,b).
// Tests tuple uniformity of post-normalization digits.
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
    unsigned long long sz = 1ull << K;
    // distribution of single norm values at precision K
    unsigned long long *ndist = calloc(1u << K, sizeof(unsigned long long));
    for (unsigned long long idx = 0; idx < sz * sz; idx++) {
        unsigned a0 = idx & mask, a1 = (idx >> K) & mask;
        ndist[Qform(a0, a1, K)]++;
    }
    // now exact distribution of W = X+Y over independent draws weighted by ndist
    // tuple uniformity of post-normalization unit digits at positions 2.. upto bit K-1
    // use only cases where V <= K-4 so at least 2 free positions exist; check positions 2,3 jointly (4 patterns)
    static unsigned long long hist[16][4]; // [V][pattern of bits 2,3]
    static unsigned long long vtot[16];
    unsigned long long tot_nonzero = 0;
    for (unsigned x = 0; x <= mask; x++) {
        if (!ndist[x]) continue;
        for (unsigned y = 0; y <= mask; y++) {
            if (!ndist[y]) continue;
            unsigned w = x ^ y;
            if (!w) continue;
            unsigned long long weight = ndist[x] * ndist[y];
            tot_nonzero += weight;
            int V = __builtin_ctz(w);
            if (V > K - 4 || V >= 16) continue;
            unsigned u = w >> V;
            int pat = (u >> 2) & 3;
            hist[V][pat] += weight;
            vtot[V] += weight;
        }
    }
    printf("K=%d sum-of-norms post-normalization digit test (positions 2,3)\n", K);
    int allbad = 0;
    for (int V = 0; V < K - 3 && V < 16; V++) {
        if (!vtot[V]) continue;
        int bad = 0;
        for (int p = 0; p < 4; p++) if (hist[V][p] * 4 != vtot[V]) bad++;
        printf("V=%d total=%llu patterns: %llu %llu %llu %llu %s\n", V, vtot[V],
               hist[V][0], hist[V][1], hist[V][2], hist[V][3],
               bad ? "DEVIATION" : "EXACT-UNIFORM");
        if (bad) allbad++;
    }
    printf("verdict: %s\n", allbad ? "DEVIATIONS EXIST" : "ALL EXACT UNIFORM");
    return 0;
}
