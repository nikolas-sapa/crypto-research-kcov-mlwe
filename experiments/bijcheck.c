// Verify the fiber-bijection mechanism at precision K.
#include <stdio.h>
#include <stdlib.h>

static inline unsigned qmul(unsigned a, unsigned b, int K) {
    unsigned r = 0;
    for (int i = 0; i < K; i++) if ((a >> i) & 1)
        for (int j = 0; j < K - i; j++) if ((b >> j) & 1)
            r ^= 1u << (i + j);
    return r;
}
static inline unsigned Qf(unsigned a0, unsigned a1, int K) {
    return qmul(a0,a0,K) ^ (((qmul(a0,a1,K) ^ qmul(a1,a1,K)) << 1) & ((1u<<K)-1));
}
// t-ring multiplication in q-coordinates, t^2 = q:
// (a0 + a1 t)(b0 + b1 t) = (a0 b0 + q a1 b1) + (a0 b1 + a1 b0) t
static inline void tmul(unsigned a0, unsigned a1, unsigned b0, unsigned b1,
                        unsigned *c0, unsigned *c1, int K) {
    unsigned m = (1u << K) - 1;
    *c0 = qmul(a0,b0,K) ^ ((qmul(a1,b1,K) << 1) & m);
    *c1 = qmul(a0,b1,K) ^ qmul(a1,b0,K);
}

int main(int argc, char **argv) {
    int K = argc > 1 ? atoi(argv[1]) : 5;
    unsigned mask = (1u << K) - 1;
    unsigned long long sz2 = 1ull << (2 * K);
    long long badmul = 0, checked = 0;
    for (unsigned long long i = 0; i < sz2 && badmul == 0; i += 97) {
        unsigned a0 = i & mask, a1 = (i >> K) & mask;
        for (unsigned long long j = 0; j < sz2; j += 131) {
            unsigned w0 = j & mask, w1 = (j >> K) & mask;
            unsigned c0, c1;
            tmul(w0,w1,a0,a1,&c0,&c1,K);
            unsigned lhs = Qf(c0,c1,K);
            unsigned rhs = qmul(Qf(w0,w1,K), Qf(a0,a1,K), K);
            checked++;
            if (lhs != rhs) { badmul++; printf("MULT FAIL w=(%u,%u) a=(%u,%u) lhs=%x rhs=%x\n", w0,w1,a0,a1,lhs,rhs); }
        }
    }
    printf("K=%d multiplicativity: %lld checks, %lld failures\n", K, checked, badmul);
    return 0;
}
