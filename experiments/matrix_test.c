// Test: for fixed y=(y0..y_{K-1}), the map x -> digits c of Q(x,y) is affine-linear:
// c_m = [m even] x_{m/2} + sum_{i+j=m-1} x_i y_j  + const(y).
// Matrix M(y) over F2: M[m][i] = (m even && i==m/2) + y_{m-1-i} (when 0<=m-1-i<K).
// If invertible for all y, exact digit uniformity follows immediately.
#include <stdio.h>
#include <string.h>
#include <stdlib.h>

int rank_f2(unsigned long long *rows, int n) {
    int r = 0;
    for (int col = 0; col < n && r < n; col++) {
        int piv = -1;
        for (int i = r; i < n; i++) if ((rows[i] >> col) & 1) { piv = i; break; }
        if (piv < 0) continue;
        unsigned long long t = rows[r]; rows[r] = rows[piv]; rows[piv] = t;
        for (int i = 0; i < n; i++) if (i != r && ((rows[i] >> col) & 1)) rows[i] ^= rows[r];
        r++;
    }
    return r;
}

int main(int argc, char **argv) {
    int K = argc > 1 ? atoi(argv[1]) : 6;
    int invertible = 0, total = 0;
    int minrank = K;
    for (unsigned yv = 0; yv < (1u << K); yv++) {
        unsigned long long rows[64] = {0};
        for (int m = 0; m < K; m++) {
            unsigned long long row = 0;
            if (!(m & 1)) row |= 1ull << (m / 2);   // [m even] x_{m/2}
            for (int i = 0; i <= m - 1; i++) {
                int j = m - 1 - i;
                if (j < K && ((yv >> j) & 1)) row |= 1ull << i;
            }
            rows[m] = row;
        }
        unsigned long long rcopy[64];
        memcpy(rcopy, rows, sizeof rows);
        int rk = rank_f2(rcopy, K);
        if (rk < minrank) minrank = rk;
        if (rk == K) invertible++;
        total++;
    }
    printf("K=%d: invertible M(y) for %d/%d values of y, min rank=%d\n", K, invertible, total, minrank);
    return 0;
}
