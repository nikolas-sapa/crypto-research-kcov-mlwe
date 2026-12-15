// Exact enumeration of norm-unit digit distributions mod q^K.
// Elements a = a0 + a1 t, a0,a1 uniform in F2[q]/q^K. Norm Q = a0^2 + q a0 a1 + q a1^2.
// For each nonzero Q: valuation J, normalized unit u = Q/q^J (mod q^(K-J)).
// Norm theorem says unit in 1 + q^2: degree0=1, degree1=0. "Scrambled" claim:
// digits at positions 2..K-J-1 of u are independent uniform bits.
// We test: per-position bias, and pairwise correlations, conditional on J,
// plus whether digit distribution depends on J at all (memorylessness).
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

static inline unsigned qmul(unsigned a, unsigned b, int K) {
    unsigned r = 0;
    for (int i = 0; i < K; i++) if ((a >> i) & 1)
        for (int j = 0; j < K - i; j++) if ((b >> j) & 1)
            r ^= 1u << (i + j);
    return r;
}
static inline unsigned Qform(unsigned a0, unsigned a1, int K) {
    unsigned s0 = qmul(a0, a0, K);
    unsigned c = qmul(a0, a1, K);
    unsigned s1 = qmul(a1, a1, K);
    return s0 ^ ((c ^ s1) << 1 & ((1u << K) - 1));
}

int main(int argc, char **argv) {
    int K = argc > 1 ? atoi(argv[1]) : 6;
    unsigned long long sz = 1ull << (2 * K);
    unsigned mask = (1u << K) - 1;
    // counts[J][pos][bit] : histogram of unit digits conditional on valuation J
    // positions relative to unit start (0 = leading). max pos < K.
    static unsigned long long cnt[20][20][2];
    static unsigned long long jtot[20];
    static unsigned long long pair11[20][20][20]; // [J][p1][p2] both-1 counts for pairs p1<p2<=9
    for (unsigned long long idx = 0; idx < sz; idx++) {
        unsigned a0 = idx & mask, a1 = (idx >> K) & mask;
        unsigned qv = Qform(a0, a1, K);
        if (!qv) continue;
        int J = __builtin_ctz(qv);
        unsigned u = qv >> J;  // unit digits, valid positions 0..K-1-J
        int npos = K - J;
        if (J >= 20) continue;
        jtot[J]++;
        for (int p = 0; p < npos && p < 20; p++) cnt[J][p][(u >> p) & 1]++;
        for (int p1 = 0; p1 < npos && p1 < 10; p1++)
            for (int p2 = p1 + 1; p2 < npos && p2 < 10; p2++)
                if (((u >> p1) & 1) & ((u >> p2) & 1)) pair11[J][p1][p2]++;
    }
    printf("K=%d\n", K);
    for (int J = 0; J < K - 2; J++) {
        if (!jtot[J]) continue;
        printf("J=%d count=%llu digits:", J, jtot[J]);
        // positions 2..: report exact bias numerator (count of 1s) and denominator
        int bad = 0;
        for (int p = 2; p < K - J && p < 8; p++) {
            unsigned long long ones = cnt[J][p][1];
            printf(" p%d=%llu/%llu", p, ones, jtot[J]);
            if (2 * ones != jtot[J]) bad++;
        }
        printf(" | d0=%llu/%llu d1=%llu/%llu", cnt[J][0][1], jtot[J], cnt[J][1][1], jtot[J]);
        printf(" | biased_positions=%d\n", bad);
    }
    // pairwise: check independence of positions 2,3 for each J
    for (int J = 0; J < K - 4; J++) {
        if (!jtot[J]) continue;
        unsigned long long n11 = pair11[J][2][3];
        printf("J=%d pair(2,3) both1: %llu/%llu (exact-independence would be %llu/4*4=%.4f of total)\n",
               J, n11, jtot[J], jtot[J], jtot[J] / 4.0);
    }
    return 0;
}
