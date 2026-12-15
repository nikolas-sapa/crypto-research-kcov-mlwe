// Exact nonunit-H random-branch acceptance at q-adic precision L (t-adic K=2L).
// Original model: E=N(s)+N(e), H=1^N(A), y=sigma(A)b, D=E^N(b).
// Conditional nonunit H is obtained by enumerating all A and weighting H=1^N(A)
// with its exact multiplicity. For fixed H, y=sigma(A)b is uniform independent
// of s,e, so the reduced residual equation is evaluated over all y and z.
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>

typedef uint16_t w;
typedef __int128 big;
static int L, K, N, MK;
static w *mul_t, *sg_t, *no_t;

static w tmul_raw(w a, w b) {
    w r = 0;
    for (int i = 0; i < K; i++) if ((a >> i) & 1) r ^= (w)((b << i) & MK);
    return r & MK;
}
static w sigma_raw(w x) {
    w st = (w)(MK ^ 1), p = 1, out = 0;
    for (int i = 0; i < K; i++) {
        if ((x >> i) & 1) out ^= p;
        p = tmul_raw(p, st);
    }
    return out & MK;
}
static inline w tm(w a, w b) { return mul_t[(size_t)a * N + b]; }
static void print_big(big x) {
    char b[80]; int n = 0;
    if (!x) { putchar('0'); return; }
    while (x) { b[n++] = '0' + (int)(x % 10); x /= 10; }
    while (n) putchar(b[--n]);
}

int main(int argc, char **argv) {
    L = argc > 1 ? atoi(argv[1]) : 6;
    K = 2 * L; N = 1 << K; MK = N - 1;
    mul_t = malloc((size_t)N * N * sizeof(w));
    sg_t = malloc(N * sizeof(w));
    no_t = malloc(N * sizeof(w));
    for (w a = 0; a < N; a++) {
        sg_t[a] = sigma_raw(a);
        for (w b = 0; b < N; b++) mul_t[(size_t)a * N + b] = tmul_raw(a, b);
    }
    for (w x = 0; x < N; x++) no_t[x] = tm(x, sg_t[x]);

    uint64_t *nd = calloc(N, sizeof(uint64_t));
    for (w x = 0; x < N; x++) nd[no_t[x]]++;
    uint64_t *ed = calloc(N, sizeof(uint64_t));
    for (w x = 0; x < N; x++) if (nd[x])
        for (w y = 0; y < N; y++) if (nd[y]) ed[x ^ y] += nd[x] * nd[y];

    uint64_t *hw = calloc(N, sizeof(uint64_t));
    for (w a = 0; a < N; a++) {
        w h = 1 ^ no_t[a];
        if ((h & 1) == 0) hw[h]++;  // nonunit H in t-adic ring
    }
    w *Hs = malloc(N * sizeof(w)); int nh = 0;
    for (w h = 0; h < N; h++) if (hw[h]) Hs[nh++] = h;

    uint64_t total = 0, accepts = 0;
    uint64_t words = (N + 63) / 64;
    uint64_t *bits = malloc(words * sizeof(uint64_t));
    for (int hi = 0; hi < nh; hi++) {
        w H = Hs[hi], C = 1 ^ H, invC = 0;
        for (w z = 0; z < N; z++) if (tm(C, z) == 1) { invC = z; break; }
        if (!invC) return 3;
        uint64_t mult = hw[H];
        for (w y = 0; y < N; y++) {
            memset(bits, 0, words * sizeof(uint64_t));
            w shift = tm(no_t[y], invC), sy = sg_t[y];
            for (w z = 0; z < N; z++) {
                w r = tm(H, no_t[z]) ^ tm(y, sg_t[z]) ^ tm(sy, z) ^ shift;
                bits[r >> 6] |= 1ULL << (r & 63);
            }
            for (w e = 0; e < N; e++) if (ed[e]) {
                if ((bits[e >> 6] >> (e & 63)) & 1) accepts += ed[e] * mult;
                total += ed[e] * mult;
            }
        }
    }
    printf("{\"L\":%d,\"K\":%d,\"accepts\":\"", L, K); print_big((big)accepts);
    printf("\",\"total\":\""); print_big((big)total);
    printf("\",\"rate\":%.12f}\n", (double)accepts / (double)total);
    return 0;
}
