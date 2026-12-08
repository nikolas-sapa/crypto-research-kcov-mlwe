#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <math.h>

static int mul8(int a, int s) {
    int out = 0;
    for (int i = 0; i < 8; i++) if ((a >> i) & 1) {
        for (int j = 0; j < 8; j++) if ((s >> j) & 1) {
            int k = i + j;
            int sign = 1;
            if (k >= 8) { k -= 8; sign = -1; }
            out ^= (sign < 0 ? 1 : 1) << k; /* signs vanish mod 2 */
        }
    }
    return out;
}

int main(void) {
    const int nbits = 8, N = 256;
    const size_t total = (size_t)N * N * N;
    uint32_t *real = calloc(total, sizeof(uint32_t));
    uint32_t *covhist = calloc(N, sizeof(uint32_t));
    uint16_t *norm = malloc(N * sizeof(uint16_t));
    uint16_t *mtab = malloc((size_t)N * N * sizeof(uint16_t));
    if (!real || !covhist || !norm || !mtab) return 2;
    for (int x = 0; x < N; x++) {
        int cj = x & 1;
        for (int i = 1; i < nbits; i++) if ((x >> i) & 1) cj ^= 1 << (nbits - i);
        norm[x] = mul8(x, cj);
    }
    for (int a = 0; a < N; a++) for (int s = 0; s < N; s++) mtab[a*N+s] = mul8(a,s);
    for (int s = 0; s < N; s++) for (int e = 0; e < N; e++) covhist[norm[s] ^ norm[e]]++;
    for (int a = 0; a < N; a++) for (int s = 0; s < N; s++) for (int e = 0; e < N; e++) {
        int cov = norm[s] ^ norm[e];
        int b = mtab[a*N+s] ^ e;
        real[((size_t)a*N + b)*N + cov]++;
    }
    double tv = 0.0, partv = 0.0;
    double rmarg[8] = {0}, qmarg[8] = {0};
    double denom = (double)N*N*N;
    for (int a = 0; a < N; a++) for (int b = 0; b < N; b++) for (int c = 0; c < N; c++) {
        size_t idx = ((size_t)a*N + b)*N + c;
        double rp = real[idx] / denom;
        double qp = covhist[c] / (denom * N);
        tv += fabs(rp - qp);
        int mi = (__builtin_popcount(a)&1)*4 + (__builtin_popcount(b)&1)*2 + (__builtin_popcount(c)&1);
        rmarg[mi] += rp; qmarg[mi] += qp;
    }
    for (int i=0;i<8;i++) partv += fabs(rmarg[i]-qmarg[i]);
    printf("{\"n\":8,\"full_statistical_distance\":%.17g,\"augmentation_marginal_statistical_distance\":%.17g,\"nonlinear_information_gap\":%.17g}\n", tv/2, partv/2, (tv-partv)/2);
    free(real); free(covhist); free(norm); free(mtab);
    return 0;
}
