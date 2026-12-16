/* Exact validation of the six-bit affine refinement model at q-precision 3->4.
   Model: acceptance of extended state at precision L+1 depends only on the top
   output bit, which is affine-linear in the six new digits (e0,e1,h,a,b,d),
   with coefficients depending only on the precision-L state and witness. */
#include <stdio.h>
#include <stdint.h>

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
static uint32_t F(uint32_t H, uint32_t A, uint32_t B, uint32_t D, uint32_t x, uint32_t y, int k) {
    return D ^ qmul(H, qnorm(x, y, k), k) ^ qmul(2, qmul(A, y, k) ^ qmul(B, x, k), k);
}

int main(void) {
    /* For each precision-4 state and each width-3 witness candidate z',
       check: bit3 of F4 depends only on (reduction of z' to width 2, e0=z'_x bit2,
       e1=z'_y bit2, state), i.e. invariant under changes of no other bits (trivially
       true), and is affine-linear in the six bits (e0,e1,h,a,b,d) holding the
       precision-3 state and z-lower fixed.
       Stronger exact test: for fixed precision-3 state and fixed z-lower, the map
       (h,a,b,d,e0,e1) -> bit3(F4) must be affine: F(0)=c, and each bit flip changes
       output by a constant independent of the others. */
    int aff_fail = 0, nonaff = 0, states_tested = 0, inherit_fail = 0;
    int death_model_mismatch = 0, states_compared = 0;
    for (uint32_t H3 = 0; H3 < 8; H3++)
        for (uint32_t A3 = 0; A3 < 4; A3++)
            for (uint32_t B3 = 0; B3 < 4; B3++)
                for (uint32_t D3 = 0; D3 < 8; D3++) {
                    /* witnesses of precision-3 state, width 2 */
                    uint32_t zs[16]; int nz = 0;
                    for (uint32_t x = 0; x < 4; x++)
                        for (uint32_t y = 0; y < 4; y++)
                            if (F(H3, A3, B3, D3, x, y, 3) == 0) { zs[nz++] = x | (y << 2); }
                    if (!nz) continue;
                    states_tested++;
                    /* for each witness and each base assignment of the six bits zero,
                       extract affine coefficients and verify additivity */
                    for (int zi = 0; zi < nz; zi++) {
                        uint32_t x0 = zs[zi] & 3, y0 = (zs[zi] >> 2) & 3;
                        /* sample all 64 assignments of (e0,e1,h,a,b,d); test affine */
                        uint8_t bits[64];
                        for (uint32_t s = 0; s < 64; s++) {
                            uint32_t e0 = s & 1, e1 = (s >> 1) & 1, h = (s >> 2) & 1, a = (s >> 3) & 1, b = (s >> 4) & 1, dd = (s >> 5) & 1;
                            uint32_t H4 = H3 | (h << 3), A4 = A3 | (a << 2), B4 = B3 | (b << 2), D4 = D3 | (dd << 3);
                            uint32_t x = x0 | (e0 << 2), y = y0 | (e1 << 2);
                            bits[s] = (F(H4, A4, B4, D4, x, y, 4) >> 3) & 1;
                        }
                        /* affine test: bit(s) = c ^ lin(s); verify bit(s)^bit(0) depends only on which bits set, linearly */
                        int lin[6];
                        for (int j = 0; j < 6; j++) lin[j] = bits[1u << j] ^ bits[0];
                        int bad = 0;
                        for (uint32_t s = 0; s < 64; s++) {
                            int pred = bits[0];
                            for (int j = 0; j < 6; j++) if ((s >> j) & 1) pred ^= lin[j];
                            if (pred != bits[s]) { bad = 1; break; }
                        }
                        if (bad) { aff_fail++; if (nonaff < 3) { printf("nonaffine H%x A%x B%x D%x z(%x,%x)\n", H3, A3, B3, D3, x0, y0); nonaff++; } }
                        /* inheritance: with all six bits zero, lower output digits must vanish */
                        uint32_t x = x0, y = y0;
                        if ((F(H3, A3, B3, D3, x, y, 4) & 7) != 0) inherit_fail++;
                    }
                    /* model-based acceptance vs brute-force acceptance for each digit pattern (h,a,b,d):
                       brute force: exists width-3 witness at precision 4.
                       model: exists precision-3 witness z and (e0,e1) solving affine top-bit equation. */
                    for (uint32_t h = 0; h < 2; h++)
                        for (uint32_t a = 0; a < 2; a++)
                            for (uint32_t b = 0; b < 2; b++)
                                for (uint32_t dd = 0; dd < 2; dd++) {
                                    uint32_t H4 = H3 | (h << 3), A4 = A3 | (a << 2), B4 = B3 | (b << 2), D4 = D3 | (dd << 3);
                                    int brute = 0;
                                    for (uint32_t x = 0; x < 8 && !brute; x++)
                                        for (uint32_t y = 0; y < 8 && !brute; y++)
                                            if (F(H4, A4, B4, D4, x, y, 4) == 0) brute = 1;
                                    /* model */
                                    int model = 0;
                                    for (int zi = 0; zi < nz && !model; zi++) {
                                        uint32_t x0 = zs[zi] & 3, y0 = (zs[zi] >> 2) & 3;
                                        for (uint32_t e = 0; e < 4 && !model; e++) {
                                            uint32_t x = x0 | ((e & 1) << 2), y = y0 | (((e >> 1) & 1) << 2);
                                            /* must check lower digits zero too (inheritance) */
                                            uint32_t fv = F(H4, A4, B4, D4, x, y, 4);
                                            if (fv == 0) model = 1;
                                        }
                                    }
                                    states_compared++;
                                    if (brute != model) death_model_mismatch++;
                                }
                }
    /* coefficient law audit: for every precision-3 witness row, verify
       lin = [B0^H0*y0bit, A0^H0*x0bit, N(z)bit0, y0bit, x0bit, 1] */
    int coef_rows = 0, coef_fail = 0, control_fail = 0;
    for (uint32_t H3 = 0; H3 < 8; H3++)
        for (uint32_t A3 = 0; A3 < 4; A3++)
            for (uint32_t B3 = 0; B3 < 4; B3++)
                for (uint32_t D3 = 0; D3 < 8; D3++)
                    for (uint32_t x0 = 0; x0 < 4; x0++)
                        for (uint32_t y0 = 0; y0 < 4; y0++) {
                            if (F(H3, A3, B3, D3, x0, y0, 3) != 0) continue;
                            coef_rows++;
                            uint8_t base[64];
                            for (uint32_t s2 = 0; s2 < 64; s2++) {
                                uint32_t e0 = s2 & 1, e1 = (s2 >> 1) & 1, h = (s2 >> 2) & 1, a = (s2 >> 3) & 1, b = (s2 >> 4) & 1, dd = (s2 >> 5) & 1;
                                uint32_t H4 = H3 | (h << 3), A4 = A3 | (a << 2), B4 = B3 | (b << 2), D4 = D3 | (dd << 3);
                                uint32_t x = x0 | (e0 << 2), y = y0 | (e1 << 2);
                                base[s2] = (F(H4, A4, B4, D4, x, y, 4) >> 3) & 1;
                            }
                            int lin[6];
                            for (int j = 0; j < 6; j++) lin[j] = base[1u << j] ^ base[0];
                            uint32_t n0 = qnorm(x0, y0, 1) & 1;
                            int want[6] = {
                                (int)((B3 & 1) ^ ((H3 & 1) & (y0 & 1))),
                                (int)((A3 & 1) ^ ((H3 & 1) & (x0 & 1))),
                                (int)n0,
                                (int)(y0 & 1),
                                (int)(x0 & 1),
                                1};
                            for (int j = 0; j < 6; j++) if (lin[j] != want[j]) coef_fail++;
                            /* mutated negative control: swap the roles of x0 and y0 in e-coefficients */
                            int wrong[6] = {
                                (int)((B3 & 1) ^ ((H3 & 1) & (x0 & 1))),
                                (int)((A3 & 1) ^ ((H3 & 1) & (y0 & 1))),
                                (int)n0, (int)(y0 & 1), (int)(x0 & 1), 1};
                            int mismatch = 0;
                            for (int j = 0; j < 6; j++) if (lin[j] != wrong[j]) mismatch = 1;
                            if (mismatch) control_fail++;
                        }
    printf("coef_rows %d coef_fail %d control_fail %d\n", coef_rows, coef_fail, control_fail);
    printf("states_tested %d aff_fail %d inherit_fail %d compared %d model_mismatch %d\n",
           states_tested, aff_fail, inherit_fail, states_compared, death_model_mismatch);
    int pass = states_tested > 0 && !aff_fail && !inherit_fail && !death_model_mismatch
        && coef_rows > 0 && !coef_fail && control_fail > 0;
    printf("PASS %d\n", pass);
    return pass ? 0 : 2;
}
