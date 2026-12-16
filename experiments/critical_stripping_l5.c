/* Exhaustive stateless critical-stripping audit at q-precision 5 -> 4. */
#include <stdio.h>
#include <stdint.h>
#include <stdlib.h>

static uint32_t qmul(uint32_t a, uint32_t b, int k) {
    uint32_t r = 0, m = (1u << k) - 1;
    while (a) {
        if (a & 1) r ^= b & m;
        a >>= 1;
        b <<= 1;
    }
    return r;
}
static uint32_t qnorm(uint32_t x, uint32_t y, int k) {
    return qmul(x, x, k) ^ qmul(2, qmul(x, y, k), k) ^ qmul(2, qmul(y, y, k), k);
}
static int valq(uint32_t x, int k) {
    if (!x) return k;
    return __builtin_ctz(x);
}

/* witness fiber at precision k: digits width k-1 */
static int fiber(uint32_t H, uint32_t A, uint32_t B, uint32_t D, int k, uint32_t *out, int cap) {
    int wl = k - 1, n = 0;
    uint32_t mw = (1u << wl) - 1;
    for (uint32_t zi = 0; zi < (1u << (2 * wl)); zi++) {
        uint32_t x = zi & mw, y = (zi >> wl) & mw;
        if ((D ^ qmul(H, qnorm(x, y, k), k) ^ qmul(2, qmul(A, y, k) ^ qmul(B, x, k), k)) == 0) {
            if (out && n < cap) out[n] = zi;
            n++;
        }
    }
    return n;
}

/* criticality: accepted at k, but no witness lifts with any high-digit extension to k+1 */
static int critical(uint32_t H, uint32_t A, uint32_t B, uint32_t D, int k) {
    uint32_t zs[256];
    int n = fiber(H, A, B, D, k, zs, 256);
    if (!n) return 0;
    int wl = k - 1;
    uint32_t mw = (1u << wl) - 1;
    for (int i = 0; i < n; i++) {
        uint32_t x = zs[i] & mw, y = (zs[i] >> wl) & mw;
        uint32_t base = D ^ qmul(H, qnorm(x, y, k + 1), k + 1) ^ qmul(2, qmul(A, y, k + 1) ^ qmul(B, x, k + 1), k + 1);
        uint32_t obs = (base >> k) & 1;
        uint32_t c0 = (qmul(H, y, k + 1) ^ B) & 1;
        uint32_t c1 = (qmul(H, x, k + 1) ^ A) & 1;
        for (uint32_t e = 0; e < 4; e++) {
            if ((obs ^ (c0 & (e & 1)) ^ (c1 & ((e >> 1) & 1))) == 0) return 0;
        }
    }
    return 1;
}

int main(void) {
    /* enumerate critical states at L5 and L4 */
    int counts5[6] = {0}, counts4[5] = {0};
    static uint32_t crit5[4096][5];
    int nc5 = 0;
    for (uint32_t H = 0; H < 32; H++)
        for (uint32_t A = 0; A < 16; A++)
            for (uint32_t B = 0; B < 16; B++)
                for (uint32_t D = 0; D < 32; D++) {
                    if (critical(H, A, B, D, 5)) {
                        int hv = valq(H, 5);
                        counts5[hv]++;
                        crit5[nc5][0] = H; crit5[nc5][1] = hv; crit5[nc5][2] = A; crit5[nc5][3] = B; crit5[nc5][4] = D;
                        nc5++;
                    }
                    if (critical(H % 16, A % 8, B % 8, D % 16, 4)) { /* counted separately below */
                    }
                }
    /* separate L4 enumeration */
    static uint32_t crit4[1024][5];
    int nc4 = 0;
    for (uint32_t H = 0; H < 16; H++)
        for (uint32_t A = 0; A < 8; A++)
            for (uint32_t B = 0; B < 8; B++)
                for (uint32_t D = 0; D < 16; D++)
                    if (critical(H, A, B, D, 4)) {
                        int hv = valq(H, 4);
                        counts4[hv]++;
                        crit4[nc4][0] = H; crit4[nc4][1] = hv; crit4[nc4][2] = A; crit4[nc4][3] = B; crit4[nc4][4] = D;
                        nc4++;
                    }

    printf("L5 critical total %d by valuation:", nc5);
    for (int v = 0; v < 6; v++) printf(" v%d=%d", v, counts5[v]);
    printf("\nL4 critical total %d by valuation:", nc4);
    for (int v = 0; v < 5; v++) printf(" v%d=%d", v, counts4[v]);
    printf("\n");

    /* test: every v>=1 critical state at L5 even, strips to critical at L4, injective, fiber reduction */
    int even_bad = 0, strip_bad = 0, fib_bad = 0, nonunit5 = 0, stripped_ok = 0;
    /* build lookup of crit4 */
    static int8_t lookup[16 * 8 * 8 * 16];
    for (int i = 0; i < nc4; i++) {
        uint32_t key = ((crit4[i][0] * 8 + crit4[i][2]) * 8 + crit4[i][3]) * 16 + crit4[i][4];
        lookup[key] = 1;
    }
    for (int i = 0; i < nc5; i++) {
        uint32_t H = crit5[i][0], hv = crit5[i][1], A = crit5[i][2], B = crit5[i][3], D = crit5[i][4];
        if (hv < 1) continue;
        nonunit5++;
        if ((H | A | B | D) & 1) { even_bad++; continue; }
        uint32_t Hs = H >> 1, As = A >> 1, Bs = B >> 1, Ds = D >> 1;
        uint32_t key = ((Hs * 8 + As) * 8 + Bs) * 16 + Ds;
        if (!lookup[key]) { strip_bad++; continue; }
        stripped_ok++;
        /* fiber reduction: fibers at width 4 reduce mod width 3 */
        uint32_t z5[256], z4[64];
        int n5 = fiber(H, A, B, D, 5, z5, 256);
        int n4 = fiber(Hs, As, Bs, Ds, 4, z4, 64);
        /* compare reduced sets */
        static int8_t seen[64], want[64];
        for (int t = 0; t < 64; t++) { seen[t] = 0; want[t] = 0; }
        for (int t = 0; t < n5; t++) {
            uint32_t x = z5[t] & 15, y = (z5[t] >> 4) & 15;
            uint32_t rx = x & 7, ry = y & 7;
            seen[ry * 8 + rx] = 1;
        }
        for (int t = 0; t < n4; t++) {
            uint32_t x = z4[t] & 7, y = (z4[t] >> 3) & 7;
            want[y * 8 + x] = 1;
        }
        int match = 1;
        for (int t = 0; t < 64; t++) if (seen[t] != want[t]) { match = 0; break; }
        if (!match) fib_bad++;
    }
    /* sharpened characterization at L5: critical <=> A0=B0=0 and obs(z)=1 forall z (v>=1 accepted states) */
    int char_mism = 0, accepted_checked = 0;
    for (uint32_t H = 2; H < 32; H += 2)
        for (uint32_t A = 0; A < 16; A++)
            for (uint32_t B = 0; B < 16; B++)
                for (uint32_t D = 0; D < 32; D++) {
                    uint32_t zs[256];
                    int n = fiber(H, A, B, D, 5, zs, 256);
                    if (!n) continue;
                    accepted_checked++;
                    int crit = critical(H, A, B, D, 5);
                    int pred = ((A & 1) == 0) && ((B & 1) == 0);
                    if (pred) {
                        for (int t = 0; t < n; t++) {
                            uint32_t x = zs[t] & 15, y = (zs[t] >> 4) & 15;
                            uint32_t base = D ^ qmul(H, qnorm(x, y, 6), 6) ^ qmul(2, qmul(A, y, 6) ^ qmul(B, x, 6), 6);
                            if (((base >> 5) & 1) != 1) { pred = 0; break; }
                        }
                    }
                    if (crit != pred) char_mism++;
                }
    printf("nonunit5 %d even_bad %d strip_bad %d stripped_ok %d fib_bad %d\n", nonunit5, even_bad, strip_bad, stripped_ok, fib_bad);
    printf("L5 characterization: accepted_checked %d mismatches %d\n", accepted_checked, char_mism);
    int pass = (nonunit5 > 0) && !even_bad && !strip_bad && !fib_bad && stripped_ok == nonunit5 && !char_mism;
    printf("PASS %d\n", pass);
    return pass ? 0 : 2;
}
