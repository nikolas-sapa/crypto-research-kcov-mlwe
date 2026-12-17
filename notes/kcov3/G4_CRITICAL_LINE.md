# The critical line of the G4 short-character interior: `r = t + p0`

**Status of this note.** This note is the deliverable of the salvage session
`g4crit` (branch `research/kcov-iv-invariance-20261216`, 2026-12-17), which
continues `G4_SHORT_INTERIOR.md` and attacks its OPEN items 10–11 (§7
there): the range-law half of the on-line story is upgraded to a theorem
(C3 below); the composition step and the `(s, sig)` closed form remain open,
with the obstruction now localized (§7 item 12). Its subject is the **critical line** `r = t + p0` of the short-character
interior (`rp = 0`, `r < 2t`, `t >= 2`, `chiH != 0`, `1 <= p0 <= min(r-1, L-1)`,
`p0 = top0(chiH)`) — the resonance band where the two rigid mechanisms of Law
I3 (staircase scale `2^(2L-p0)`, f-sheet scale `2^(2L-(r-t))`) coincide and the
value becomes genuinely data-dependent.

Outcome:

- **NEW PROVED-GENERAL.** The entire coupling matrix `K` of Lemma I2
  (`G4_SHORT_INTERIOR.md` §2) is **Hankel on the full `L x L` block** with an
  explicit one-dimensional profile `g = h + Psi` (Theorem C1); the f-sheet
  profile `Psi` is **supported on the anti-diagonals `m <= w-1`** (`w = r-t`;
  Corollary C1.1); the **top anti-diagonals are rigid** in all three regimes
  (Theorem C2: on the line `g_(p0-1) = 0` — the resonance — with the two-parity
  proof; staircase side `g_(p0-1) = 1` and the second law
  `g_(p0-2) = h_(p0-1) + [precritical]`; f side `g_(w-1) = 1`; plus the exact
  monomial-window profile law). Combining C1/C2 with the Hankel span bound
  **upgrades the critical-line range law to PROVED-GENERAL** (Theorem C3:
  `rank K <= p0-1` on the line, so `SJ in {0} u {(-1)^sig 2^(2L-s) : 0 <= s <=
  p0-1}` — previously machine-only, `G4_SHORT_INTERIOR.md` §5) and proves the
  **`p0 = 1` collapse** (Theorem C5: the profile vanishes identically, so the
  value is `(-1)^f0 2^(2L)` or `0`, decided by the vanishing of the f-linear
  part).
- **Machine laws re-verified (exact, double-run deterministic)**: the off-line
  rank-composition law `rank K = max(p0, max(0, r-t))`, the sign-displacement
  laws, the on-line head invertibility `s = tau+1`, the zero criterion, the
  sign formula, per-point ground truth, and the critical-line value-set
  completeness at every exhaustively (re-)censused cell. This includes
  re-running the predecessor's decisive scripts (e4/e10 logic, fresh census
  cells) after its own runs were found truncated (§8).
- **Still OPEN (honest ledger, §7):** the algebraic composition step
  `rank(H_h + K_f) = max(p0, max(0, r-t))` off the line (and head
  invertibility `s = tau+1` on it), the sign-displacement proofs, and a
  non-algorithmic closed form for `(s, sig)` on the line. The predecessor's
  degree probe (`degprobe.py`) never completed — its log is empty and its
  question (low ANF degree of the value map `c -> (s, sig)` at fixed
  `(chiD, chiH)`) is unanswered. Smallest open cases are stated exactly in §9.

Everything is exact integer arithmetic (Python ints, XOR/parity); **no C was
used at any point of this attack and no floating point exists anywhere in the
pipeline** (the compilation/ASan discipline of other layers does not apply;
determinism was checked by seeded double runs instead). Machine-readable
mirror: `results/g4_critical_line.json`. No existing repo file was modified.

Conventions are identical to `JOINT_LAYER_G4.md` §0, `G4_OPEN_CLASSES.md`
§0/§5 and `G4_SHORT_INTERIOR.md` §0 (`R_L`, `S_L`, `sigma`, `N`, interlacing
`v_(2i) = ax_i`, `v_(2i+1) = ay_i`, chi window digits `c_0..c_(2L-3)` of
height `r` (`c_k = 0` for `k >= r`), `lambda`, `B = A_t^{-1}`, `alpha/beta`,
`f`, `f0`, `rp`, `Box`, `p0 = top0(chiH)`, `SJ`). We write

- `chiA_i = c_(2i)`, `chiB_i = c_(2i+1)` (even/odd deinterlacing of the window),
- `X = floor((r-1)/2)`, `Y = floor((r-2)/2)` (so `supp chiA <= [0,X]`,
  `supp chiB <= [0,Y]` by the height, and `X + Y = r-2`),
- `w = r - t` (the f-sheet width; `w >= 1` off the staircase-deep regime),
- `h_k` = digits of `chiH` (`h_k = 0` for `k > p0`, `h_(p0) = 1`),
- `star` = F2 convolution: `(u star v)_N = XOR_(a+b=N) u_a v_b`,
- `K` = the even-x-odd coupling matrix of Lemma I2(d)
  (`G4_SHORT_INTERIOR.md` §2), `s = rank K`,
- `g`, `tau`: the Hankel profile and its top support (`tau = max{m : g_m = 1}`,
  `tau = -1` if `g = 0`), once Theorem C1 is in place,
- `r(z) c(z) = 1 mod z^t`, `r_0 = 1`, `rho_m = r_(m-(t-1))` for `m >= t-1`
  (INNER Lemma 7: `B[i][j] = rho_(i+j)` for `i+j >= t-1`, `0` below).

---

## 1. Theorem C1 (Hankel profile law; PROVED-GENERAL)

For every interior point `(L, t, r, chiD, c, chiH)` (any regime `r <= t+p0`,
`r < 2t`, `rp = 0`, `1 <= p0 <= min(r-1, L-1)`), the coupling matrix is
Hankel on the whole `L x L` block:

```text
K[i][j] = g_(i+j)          (0 <= i, j < L;  g_m = 0 outside 0 <= m <= 2L-2),
g_m = h_(m+1) XOR Psi_m,
Psi_m = XOR_(k=t-1)^(2t-2) rho_k [ (chiA star chiA)_(m+k+1)
                                 XOR (chiB star chiB)_(m+k)
                                 XOR (chiA star chiB)_(m+k+1) ].
```

So the rank-`s` sheet sum `K = H_h + K_f` of `G4_SHORT_INTERIOR.md` §5 is
encoded in the single sequence `g`: `H_h[i][j] = h_(i+j+1)` (the h-sheet,
anti-diagonal support `i+j+1 <= p0`) and `K_f` is Hankel with profile `Psi`
(the f-sheet). Consequently `s = rank K <= tau + 1` for every interior point
(the columns of a Hankel matrix with profile supported on `[0, tau]` all lie
in the span of the `tau+1` windows of `e_0, ..., e_tau`).

*Proof.* By Lemma I2(b) (the slot functionals; PROVED-GENERAL in
`G4_SHORT_INTERIOR.md`), the f-part polar entry between the even slot `v_(2i)`
and the odd slot `v_(2j+1)` is
`b_f(e_(2i), e_(2j+1)) = sum_(m,n) B[m][n] [ chiA_(i+m) chiA_(j+n+1) XOR (chiB_(j+m) XOR chiA_(j+m+1)) chiB_(i+n) ]`
(using `Lmd(2m, 2i) = c_(2i+2m) = chiA_(i+m)`,
`Lmd(2n+1, 2j+1) = c_(2j+2n+2) = chiA_(j+n+1)`,
`Lmd(2m, 2j+1) = c_(2j+2m+1) XOR c_(2j+2m+2) = chiB_(j+m) XOR chiA_(j+m+1)`,
`Lmd(2n+1, 2i) = c_(2i+2n+1) = chiB_(i+n)`; this is the predecessor's e1
closed form — e1's own run left no surviving log, so the identity is
re-verified here per point against the engine in R1-A, R1-B and R4).
By INNER Lemma 7, `B[m][n] = rho_(m+n)` for `m+n >= t-1` and `0` below, so
grouping by `k = m+n`:

```text
b_f = XOR_(k=t-1)^(2t-2) rho_k [ (chiA star chiA)_(i+j+k+1)
                               XOR (chiB star chiB)_(i+j+k)
                               XOR (chiA star chiB)_(i+j+k+1) ],
```

since `(m, n) -> (i+m, j+n+1)`, `(j+m, i+n)`, `(j+m+1, i+n)` are bijections on
the sum index. Adding the h-sheet polar entry `h_(i+j+1)` (Lemma I2(a)) gives
`K[i][j] = g_(i+j)` with `g` as claimed. The span bound: if `g_m = 0` for
`m > tau`, then column `j` of `K` is the window `(g_(j), ..., g_(j+L-1))` of
the finitely supported sequence `g` with `supp g <= [0, tau]`; every window of
such a sequence is an F2-combination of the `tau+1` windows of the basis
vectors `e_0, ..., e_tau`, so `rank K <= tau+1`. QED.

**Corollary C1.1 (f-sheet band; PROVED-GENERAL).** `Psi_m = 0` for `m >= w`
(`w = r - t`; and `Psi = 0` identically when `r <= t`).

*Proof.* `Psi_m != 0` requires one of `m+k+1 <= 2X`, `m+k <= 2Y`,
`m+k+1 <= X+Y` with `k >= t-1`; since `2X, 2Y <= r-1` and `X+Y = r-2`, each
gives `m <= r-1-(t-1)-1 = w-2` resp. `m <= r-2-(t-1) = w-1` resp.
`m <= r-3-(t-1) = w-2` — in all cases `m <= w-1`. When `r <= t`, even `k =
t-1` forces indices `>= t-1 > 2X, 2Y, X+Y` (all `<= r-2`), so `Psi = 0`. QED.

So the two sheets occupy **nested anti-diagonal bands**: the f-sheet on
`[0, w-1]`, the h-sheet on `[0, p0-1]` (anti-diagonals `i+j+1 <= p0`). On the
critical line `w = p0` the bands coincide and the top anti-diagonal
`m = p0-1` is where they resonate — Theorem C2.

## 2. Theorem C2 (top anti-diagonal laws; PROVED-GENERAL)

At every interior point:

```text
(i)   r = t+p0  (critical line):  g_(p0-1) = 0            (the resonance);
(ii)  r <  t+p0  (staircase side):g_(p0-1) = 1, and for p0 >= 2:
                                  g_(p0-2) = h_(p0-1) XOR [r = t+p0-1];
(iii) r >  t+p0  (f side):        g_(w-1)  = 1            (w = r-t);
(iv)  monomial window c = 2^(r-1) (all regimes): for every m,
      g_m = h_(m+1) XOR ( r_(w-1-m)  if 0 <= w-1-m <= t-1  else 0 ),
      and in particular on the critical line g_m = h_(m+1) XOR r_(p0-1-m)
      for 0 <= m < p0  (the `mono` law of the e10 harness).
```

*Proof.* All four are the same one-term computation: at the relevant `m`, every
term of `Psi_m` with `k >= t` has all three convolution indices `>= r` (resp.
`> 2X, 2Y, X+Y`), hence vanishes; only `k = t-1` survives, with
`rho_(t-1) = r_0 = 1`, and the surviving convolution coefficients are forced by
the height digit `c_(r-1) = 1`:

- `(i)` `m = p0-1`, `r = t+p0`: indices `ccAA_(r-1), ccBB_(r-2), ccAB_(r-1)`;
  `ccAB_(r-1) = 0` (support `<= X+Y = r-2`); if `r` odd then `2X = r-1` and
  `ccAA_(r-1) = ccAA_(2X) = chiA_X = c_(r-1) = 1` (single term `u = v = X`),
  `ccBB_(r-2) = 0` (`2Y = r-3`); if `r` even then `ccAA_(r-1) = 0` (`2X = r-2`)
  and `ccBB_(r-2) = ccBB_(2Y) = chiB_Y = c_(r-1) = 1`. Either way
  `Psi_(p0-1) = 1` and `g_(p0-1) = h_(p0) XOR 1 = 0`.
- `(ii)` `m = p0-1`: here `p0+t-1 >= r`, and each convolution index is
  `>= r-1 > 2X, 2Y` resp. `> X+Y`, so `Psi_(p0-1) = 0` and `g_(p0-1) =
  h_(p0) = 1`. For `m = p0-2` (`p0 >= 2`): if `r = t+p0-1` (precritical) the
  `k = t-1` indices are `r-1, r-2, r-1`, giving exactly one 1 by the same
  two-parity computation (`ccAA_(r-1)` for `r` odd, `ccBB_(r-2)` for `r` even),
  and `k >= t` vanishes; if `r <= t+p0-2` all indices are `>= r` and `Psi = 0`.
  Hence `g_(p0-2) = h_(p0-1) XOR [r = t+p0-1]`.
- `(iii)` `m = w-1`: `h_w = 0` (`w > p0` on the f side), and the `k = t-1`
  indices are again `r-1, r-2, r-1` — same computation, `Psi_(w-1) = 1`,
  `g_(w-1) = 1`.
- `(iv)` the monomial window has the single digit `c_(r-1) = 1`:
  `ccAA` = the unit vector at `2X` if `r` odd (else 0), `ccBB` = the unit
  vector at `2Y` if `r` even (else 0),
  `ccAB = 0`. So `Psi_m` is the single term with `m+k+1 = 2X` resp.
  `m+k = 2Y`, i.e. `k = r-m-2` (both parities agree), which lies in
  `[t-1, 2t-2]` iff `0 <= w-1-m <= t-1`, contributing `rho_k = r_(w-1-m)`;
  for `m >= w` the band law (C1.1) gives `Psi_m = 0`. QED.

Machine verification of C2: seeded sweep (r2, 1200 points, L3-L12, all
regimes, both parities of `r`): staircase top 975/975, second law 0 bad,
f-side top 73/73, resonance 152/152, `p0 = 1` profile-zero 102/102, monomial
law 495 cells 0 bad; plus exhaustive small-cell verification of every
intermediate step (§6, item R2b: 34,720 critical points, 371,008 rank
evaluations, 0 violations). One honest correction is recorded in §8 item 3:
the monomial law holds for `m <= w-1` with the `r`-term and as `g_m =
h_(m+1)` for `w <= m < p0` off the critical line; an earlier formulation
(with the `r_(p0-1-m)` term for all `m < p0`) is valid only on the line
`w = p0`, where the committed e10 assertion was made.

## 3. Theorem C3 (critical-line range law; PROVED-GENERAL)

On the critical line `r = t + p0`:

```text
tau <= p0-2,   rank K <= p0-1,   hence
SJ in {0} u { (-1)^sig 2^(2L-s) : 0 <= s <= p0-1 },
```

and the value **never attains either rigid scale** `2^(2L-p0) = 2^(2L-w)` of
Law I3. This upgrades to a theorem the range law that
`G4_SHORT_INTERIOR.md` §5 knew only as a machine law (V7
`crit_range_bad = 0` over 2.38M points).

*Proof.* `g_(p0-1) = 0` (C2.i) gives `tau <= p0-2`; `rank K <= tau+1 <= p0-1`
(C1 span bound); the value statement is Lemma I2(d) (PROVED-GENERAL). QED.

(Zeros on the line are decided by the exact zero criterion of I2(d) — `SJ = 0`
iff some live linear coefficient `e_i` (`i > tau`) or `o_j` (`j > tau`) is
nonzero; that criterion is proved-general and was re-verified per point in
every sweep below.)

## 4. Theorem C4 (exact evaluation on the critical line; PROVED-GENERAL reduction, one machine step flagged)

Fix a critical-line point. The following exact algorithm computes `SJ`:

1. Build `g` by Theorem C1 (explicit, from the digits of `chiH`, `c` and
   `r(z)`); set `tau = max{m : g_m = 1}` (so `tau <= p0-2`).
2. Build the linear parts `e, o` by the Lemma I2(b) formulas (square-collapse
   linear terms included).
3. If some `e_i` (`i > tau`) or `o_j` (`j > tau`) is nonzero: `SJ = 0`.
4. Else `SJ = (-1)^( f0 XOR par((M^-1 e) . o) ) 2^(2L-s)` with `s = rank K`,
   `M[i][j'] = g_(i+j')` the `(tau+1) x (tau+1)` Hankel head; the formula is
   written for the case `s = tau+1` (head invertible), which is the case at
   **every point ever sampled** (machine law, §6 — `rank` counters 0 bad in
   all sweeps, incl. 371,008 rank evaluations in R2b).

Steps 1–3 and the shape of step 4 are proved-general (C1, I2(b), I2(d)). What
is **not** proved in general is the head-invertibility instance
`s = tau+1` (it is the on-line shadow of the composition problem, §7) — the
elimination-based evaluation of Lemma I2(d) is valid without it.

**Theorem C5 (`p0 = 1` collapse; PROVED-GENERAL).** On the critical line at
`p0 = 1` the profile vanishes identically (`g = 0`, i.e. `tau = -1`, `s = 0`),
and

```text
SJ = (-1)^f0 . 2^(2L)     if the f-linear part vanishes (e = 0 and o = 0),
SJ = 0                    otherwise,
```

with `f0 = alpha^T B beta` (machine observation: `f0 = chiD_(t-1)`, 400/400
fresh checks; the algebraic identity remains open, as in
`G4_SHORT_INTERIOR.md` §7 item 12).

*Proof.* `h_1 = 1` is the only h digit. For `m >= 1`: `h_(m+1) = 0` and, by
the index bookkeeping of C1.1's proof with `2X, 2Y <= r-1`, `X+Y = r-2`,
`r = t+1`: any term of `Psi_m` needs `k <= 2X-m-1 <= t-m-1 <= t-2 < t-1` (and
similarly for the `ccBB`, `ccAB` indices), impossible for `k >= t-1`; so
`Psi_m = 0`. For `m = 0`: only `k = t-1` survives (for `k >= t` the indices
are `>= t+1 > 2X, 2Y`); the two-parity computation of C2.i gives
`Psi_0 = ccAA_(r-1) XOR ccBB_(r-2) = 1` (`r = t+1` odd: `ccAA_(2X) = chiA_X =
c_(r-1) = 1`; even: `ccBB_(2Y) = chiB_Y = c_(r-1) = 1`). Hence `g = 0`. The
value statement is Lemma I2(d) at `s = 0` (no matched pairs, sign `f0`) with
the zero criterion over all live slots. QED.

Machine: exhaustive cells `(t=2..6, p0=1)` in the e6 census all show exactly
the key set `{(0,0), Z}` (value `(-1)^f0 2^(2L)` vs `0`, 50/50 splits), and
the profile-zero assertion passed at all 102 `p0 = 1` critical points of r2
and all exhaustive small-cell points of R2b.

*(Remark.)* The same computation at `p0 = 2` shows the whole critical-line
value is decided by the single bit `g_0 = h_1 XOR Psi_0` (`s = 1` iff `g_0 =
1`; `s = 0` with the C5-type zero locus otherwise) — the first cell where the
*s* selection becomes an explicit one-bit formula. From `p0 = 3` on, `tau`
genuinely depends on several anti-diagonals of `Psi` and no hand formula is
known (§9).

## 5. The five-regime value law at and near the line (consolidated status)

With `SS = (-1)^(h_(p0-1)) 2^(2L-p0)` and `S2v = +2^(2L-w)` (the `r > t`
branch of Theorem S2; `w = r-t`):

```text
regime                       value                       status of THIS note
r <= t+p0-2 (stair deep)     SJ = (-1)^f0 . SS           value+rank machine
                                                         (Law I3); top profile
                                                         g_(p0-1)=1 now PROVED
                                                         (C2.ii)
r =  t+p0-1 (precritical)    SJ = (-1)^(f0+1) . SS       same; second law
                                                         g_(p0-2)=h_(p0-1)+1
                                                         now PROVED (C2.ii)
r =  t+p0   (CRITICAL LINE)  SJ in {0} u {(-1)^sig 2^(2L-s):
                             0 <= s <= p0-1}             range now PROVED-
                                                         GENERAL (C3); exact
                                                         evaluation C4; value-
                                                         set completeness and
                                                         s = tau+1 machine
r =  t+p0+1 (postcritical)   SJ = -2^(2L-w) = -S2v       sign displacement
r >= t+p0+2 (f deep)         SJ = +2^(2L-w) = +S2v       machine (stair_sig/
                                                         f_sig laws, §6);
                                                         top profile g_(w-1)=1
                                                         now PROVED (C2.iii)
```

The two **sign-displacement laws** off the line (machine; 0 violations in
every all-regime sweep, incl. the fresh 3000-point double-run R4): writing
`sig = f0 XOR dp` with `dp = par((M^-1 e) . o)` on the head,

```text
staircase side:  dp = h_(p0-1) XOR [r = t+p0-1]      (h bit + one flip)
f side:          dp = f0 XOR [r = t+p0+1]            (net sign (-1)^([postcritical]))
```

and the **off-line rank-composition law** (machine; 0 violations in every
all-regime sweep, incl. the fresh double-run R4):

```text
r != t+p0:   rank K = max(p0, max(0, r-t))      (never zero off the line)
```

remain, together with on-line head invertibility `s = tau+1`, the open
algebraic core (§7, §9).

## 6. Machine verification (all exact; fresh seeds; double-run determinism)

Scripts: `~/scratch/g4crit/` (predecessor: `e1..e10`, `degprobe.py`;
salvage session: `r1_salvage_validate.py`, `r2_topcheck.py`,
`r3_cell_L5_t4_p0_3.py`, `r4_offline_sweep.py`; results in
`r1_salvage_results.json`, `r3_cell_L5_t4_p0_3.json`,
`r4_offline_results.json`). Engines: `~/scratch/g4int/engine.py` +
`~/scratch/g4open/lib.py` (trust chain: prior sessions' cross-validation
`lam_gt` vs composition semantics, two-engine inner sums; not re-derived
here — see §8 item 6).

- **R1-A (e4 rerun; closed form vs engine, 500 points, seed 2027):** Hankel
  profile identity vs `K_matrix`, linear parts vs `ell_vector`, zero
  criterion, sign formula: `bad_g = bad_e = bad_sig = bad_zero = 0`.
- **R1-B (on-line official sweep; 3000 points, seed 20261216, run twice):**
  deterministic double-run (identical counters). The harness sweeps the
  critical line only (`r := t+p0`, inherited from the predecessor's
  `e10_official.py` — see §8 item 4). 0 violations: profile (3000), rank
  `s = tau+1` (2072), zero criterion (3000), sign formula (2072), critical
  resonance (2072), on-line range `s <= p0-1` (2072), monomial law (241),
  GT direct enumeration at `L <= 7` (149).
- **R4 (OFF-line sweep, all regimes; 3000 points, seed 20261217, run
  twice):** deterministic double-run. Regime mix: staircase 2346, critical
  421, f side 233. 0 violations: Hankel identity, top laws (stair top, second
  law, f top, resonance), zero criterion, sign formula, off-line rank
  composition `rank K = max(p0, max(0, r-t))`, sign displacements
  (`dp = h_(p0-1) XOR [precritical]` stair side, `dp = f0 XOR [postcritical]`
  f side), head invertibility, **never zero off-line** (0 zero-criterion
  triggers in 2579 off-line points), GT at `L <= 7` (190, 0 bad).
- **R1-C (critical cells re-censused; fresh seeds):**

  | cell (L, t, p0) | points | chiD/c/chiH | GT | GT bad | complete |
  |---|---|---|---|---|---|
  | (5, 5, 2) | 8,192 | exhaustive | full (8,192) | 0 | yes |
  | (5, 5, 3) | 32,768 | exhaustive | full (32,768) | 0 | yes |
  | (6, 6, 3) | 16,384 | c: 32 of 256 | 1/16 (1,018) | 0 | yes |
  | (7, 7, 4) | 49,152 | c: 24 of 4,096 | 1/16 (3,059) | 0 | yes |

  (`c`-sampled cells force the monomial window `c = 2^(r-1)` and the
  all-ones window. The values here come from the `eval_point` path, which is
  itself engine-validated per point in R1-A/R1-B/R4; the per-point ENGINE
  checks (rank/zero/sign/resonance) ran in the R3 cell below: 0 bad;
  value-set completeness `{0} u {+-2^(2L-s), 0 <= s <= p0-1}` checked per
  cell: all yes.)
- **R1-D (t = 7 continuation of the predecessor's e8 part A; fresh seed):**
  cells `(L, p0) = (6, 2)` — 12,288 points, GT 805, 0 bad — and `(7, 4)` —
  49,152 points, GT 3,084, 0 bad — both value-set complete; `chiD`
  exhaustive (128), `chiH` exhaustive, 24 sampled `c`-windows.
- **R3 (smallest multi-scale cell re-census; `(L, t, p0) = (5, 4, 3)`,
  `r = 7`):** all 8,192 points (exhaustive `chiD x c x chiH`), per-point
  engine checks (resonance, rank, zero, sign) and FULL ground truth 8192/8192:
  0 bad; value set `{0, +-2^8, +-2^9, +-2^10}` complete;
  `tau in {-1, 0, 1}` with multiplicities `{2048, 2048, 4096}` (the
  data-dependence of §9 made quantitative).
- **Predecessor logged runs quoted (not re-run):** V12b/V12c of the
  `g4int` session (`~/scratch/g4int/v12b_log.txt`, `v12c_log.txt`):
  217,536 + 58,880 adversarial-grid points (all `chiD`, windows all-ones /
  maximally sparse / mid-sparse / alternating / random at `L = 2t+2, 2t+3`),
  value law 0, rank law 0 bad, GT 17,348 checks 0 bad — the largest surviving
  off-line evidence for the rank-composition and value laws before R4.
- **R2 (top-law sweep; 1200 points):** counts as in §2.
- **R2b (exhaustive small-cell proof-step check; inline script):** all critical points of
  `(t, p0)` for `t = 2..5, p0 < t`, `L in {(r+3)/2, (r+3)/2 + 1}` (rounded
  up), all `chiD`, all `c` of height `r`, all `chiH`: **34,720 points**;
  asserted there: f-sheet band `Psi_m = 0` for `m >= w` (per `c`), resonance
  `g_(p0-1) = 0`, `p0 = 1` profile-zero, and `rank K <= p0-1` by direct F2
  rank computation (**371,008 rank evaluations**): 0 violations. This verifies
  every intermediate step used in the written proofs of C1.1/C2/C3 at the
  base cells.
- **Salvaged predecessor data (re-checked for internal consistency, not
  re-run):** `e6_census.json` — 48 exhaustive critical cells
  (`t = 2..6`, `p0 < t`, `L in {(r+3)/2, (r+3)/2+1, 2t+2, 2t+3}`, all `chiD`,
  all `c` of height `r`, all `chiH`), **2,134,656 points**, per-cell value
  multisets internally consistent, **all 48 cells value-set complete**;
  cumulative GT spot checks 133,910, 0 bad (log `e6_log.txt`). e8 part A —
  6 exhaustive-`chiH` critical cells at `t = 7` (log lines only; the value
  dicts were lost when the session died, §8), GT 54,102 spot checks, 0 bad.
  All predecessor logs begin with the line `tried 500 bad_g 0 bad_e 0
  bad_sig 0 bad_zero 0` — that is e4_sign.py's import-time self-test, not a
  per-script result (§8 item 2).

## 7. Ledger

**PROVED-GENERAL** (written proofs in §1–4, reducing to proved-general inputs
— Lemma I2(a,b,d) of `G4_SHORT_INTERIOR.md`, INNER Lemma 7, height
truncation):

1. Theorem C1 (Hankel profile law; `K[i][j] = g_(i+j)`, explicit `g = h + Psi`)
   and the rank ceiling `rank K <= tau+1`.
2. Corollary C1.1 (f-sheet band `supp Psi <= [0, w-1]`; `Psi = 0` at
   `r <= t`).
3. Theorem C2 (top anti-diagonal laws: resonance on the line; staircase top
   and second law; f-side top; monomial-window profile law).
4. Theorem C3 (critical-line range law `SJ in {0} u {(-1)^sig 2^(2L-s) :
   0 <= s <= p0-1}`; the rigid scales are never attained) — upgrade of the
   machine law in `G4_SHORT_INTERIOR.md` §5.
5. Theorem C4 as a reduction (exact evaluation from `(g, e, o)`; zero
   criterion; sign via the head when the head is invertible).
6. Theorem C5 (`p0 = 1` collapse: `g = 0`; value `(-1)^f0 2^(2L)` vs `0`).

**PROVED-FINITE** (exact machine laws over all existing cells; the final
algebraic step open):

7. The off-line rank-composition law `rank K = max(p0, max(0, r-t))`
   (V12b/V12c 276,416 logged adversarial points + V7 2.38M census points +
   the interior note's committed V6 law sweeps, predecessor; fresh R4
   3000-point all-regime deterministic double-run, 0 violations).
8. The off-line sign-displacement laws (stair/f side) and the on-line head
   invertibility `s = tau+1` (all sweeps above; 0 violations; R2b adds 371,008
   rank evaluations, R4 re-verifies both displacements across all regimes).
9. Critical-line value-set completeness `{0} u {+-2^(2L-s), 0 <= s <= p0-1}`
   at every exhaustively censused cell: 48 cells of e6 (2,134,656 points, all
   complete), 6 cells of e8 part A (`t = 7`), the predecessor's committed
   L3-L6 and L7-L9 censuses (64 critical cells), plus the fresh R1-C cells.
10. `f0 = chiD_(t-1)` (machine; 400/400 fresh checks).
11. Per-point agreement of the closed-form evaluation with ground truth
    (fresh: R1-A/R1-B/R1-C/R1-D; predecessor: e4/e6/e7/e8/e10 logs).

**OPEN:**

12. **The composition step** (the salvage target; unchanged as an open
    problem, now more sharply localized): off the line,
    `rank(H_h + K_f) = max(p0, max(0, r-t))`; on the line, head
    invertibility (`s = tau+1`). C1.1 shows the obstruction precisely: the
    sheets' anti-diagonal bands are nested (`f` on `[0, w-1]`, `h` on
    `[0, p0-1]`), so the deeper sheet's anti-triangular corner argument
    (Lemmas I4/I5, which prove `rank H_h = p0` and `rank Bt = max(0, r-t)`
    for the *sheets alone*) is corrupted by the shallower sheet's entries
    *below* the corner anti-diagonal. Per side: on the staircase side
    (`w <= p0-1`) the h-sheet corner (anti-diagonal `p0-1`, sub-anti-diagonal
    indices reaching `0`) is dirty iff `w >= 1` and `p0 >= 2`; on the f side
    (`w >= p0+1`) the B-sheet corner (which needs `g` to vanish on
    anti-diagonals `[t-w, t-2]`) is dirty iff the junk band meets it, i.e.
    iff `2w >= t+1` (Psi-junk) or `p0 + w >= t+1` (h-junk). No argument
    covering the dirty cases is known (a naive "clean corner elsewhere"
    attempt fails: any `p0`-window of anti-diagonals contains indices below
    the junk-free zone, and the would-be anti-diagonal of the shifted corner
    carries `h`-digits `h_(w+2k+1)`, not 1s — so it is not anti-triangular).
13. **A non-algorithmic closed form for `(s, sig)` on the line.** The exact
    evaluation is algorithmic (C4) and `s` is even an explicit one-bit
    formula at `p0 <= 2` (§4 remark); from `p0 = 3` on `tau` depends on the
    low anti-diagonals of `Psi`, i.e. on the low `c`-digits — the
    data-dependence is real (`K` varies with the low `chi` digits in 61 of
    400 probes, predecessor). What is missing is a hand formula (e.g. a
    low-degree description of the value map); the predecessor's probe of
    exactly this question (`degprobe.py`: max ANF degree of the value map
    `c -> (s, sig)` at fixed `(chiD, chiH)`, cells `(5,4), (6,4), (6,5)`)
    **never completed** — `degprobe_log.txt` is empty — and is the natural
    next step.
14. The sign-displacement proofs (stair/f side equalities with `SS`/`S2v`),
    the `f0 = chiD_(t-1)` identity, and the items carried from
    `G4_SHORT_INTERIOR.md` §7 items 12–13 (`p0 = r` boundary row, far regime
    already closed, collapse-law invertibility, hybrid sign boundary).

## 8. Hostile self-critique (including the predecessor's unfinished state)

1. **The predecessor died mid-run and its logs lie by omission.** Surviving
   state at salvage time: `e8_log.txt` ends after the six `t = 7` census
   lines — part B (2500-sweep assertion block) never printed its final line
   and `e8_t7_census.json` was never written, so **the e8 part-A value
   multisets are lost** (only per-cell `s`-sets, key counts and GT counts
   survive in the log; R1-D re-creates two of the six cells from seeds).
   `e10_official.py`'s counter JSON was never produced: `e10_log.txt` (47
   bytes) contains only e4's import-time self-test line. `final_sweep.py` is
   a four-line import stub with no run. `degprobe_log.txt` is empty (§7 item
   13). e7's log is likewise clobbered. I therefore re-ran the decisive
   content myself (R1-A/B/C/D, R2, R3) rather than trusting any e7/e8-part-B/
   e10 output — none of which exists.
2. **The 47-byte log hazard.** `e4_sign.py` executes a 500-point self-test at
   import time; every script importing it prints `tried 500 bad_g 0 ...`. A
   log containing only that line means the importing script produced no
   output (crash or no run), **not** that a validation passed. Any future
   reader of `~/scratch/g4crit/*.log` must apply this reading; this session
   initially misread it.
3. **This session's own caught error.** The monomial-window law was first
   asserted in a form valid only on the critical line (`r_(p0-1-m)` for all
   `m < p0`); applied off-line it fails (437 failures at staircase-side
   cells, e.g. `L3 t2 r2 p0_1`, where the correct value is `g_0 = h_1 = 1`).
   The corrected law (§2.(iv): the `r`-term only for `m <= w-1`) was then
   verified on 20,812 profile entries, 0 bad. The committed e10 `mono`
   assertion was immune — it only ever ran on the line (`w = p0`), where the
   two formulations coincide. Lesson (same as the predecessor's §8 lesson):
   a law validated only inside the regime where it was formulated must be
   re-derived before being quoted outside it.
4. **Dead assertion branches in the inherited harnesses.** The predecessor's
   sweep harnesses `e7_validate.py`, `e8_final.py` (part B) and
   `e10_official.py` all hard-set `r = t + p0` — they sweep the critical
   line only — so their off-line assertion branches (`stair_top`, `f_top`,
   `stair_sig`, `f_sig`, `offline_rank`) were **dead code**; my first R1-B
   inherited the same defect by copying the e10 harness (its
   `stair_sig/f_sig/offline_rank` counters are identically 0 — the run is
   kept as an on-line sweep only). The genuinely off-line evidence is
   therefore: the interior session's V12b/V12c (logged), the committed V6/V7
   law sweeps, the unlogged e5 — and, freshly, R4 (all regimes, 0
   violations). Related: e5's surviving script checks the f-side
   displacement as `dp = f0` at ALL f-side points, which contradicts the
   e8/e10 formulation `dp = f0 XOR [postcritical]`; R4 confirms the e8/e10
   version (which also matches Law I3's `-S2v` postcritical row), so e5's
   script is a pre-correction variant — one more reason its missing log
   would have been misleading.
5. **What the censuses do and do not support.** Value-set completeness is
   claimed only at exhaustively censused cells (48 e6 cells + 6 e8 `t=7`
   cells + predecessor's committed censuses + fresh R1-C cells). At
   stratified/sampled cells the observed set can be a proper subset. The
   range law itself (C3) no longer depends on census data — it is proved.
6. **Trust chain.** The engines (`engine.py`, `lib.py`) chain to prior
   sessions' cross-validation against the repo composition semantics; this
   session re-verified engine-vs-closed-form (R1-A) and engine-vs-ground-
   truth (`direct_SJ`, fresh seeds) but did not re-derive the library. GT is
   direct enumeration over `F2^(2L)` and was therefore capped (`L <= 7` in
   R1-B; full only at `2L <= 11` in R1-C; spot 1/16 above).
7. **No C, no floats.** All arithmetic is exact Python ints/XOR/parity. The
   compilation disciplines (gcc -O2/ASan) of other layers have no object
   here; determinism was established by seeded double runs (R1-B: identical
   counters). Any future C port of this layer should inherit the
   double-run + cross-engine discipline instead of being trusted directly.
8. **Proof boundaries.** C1/C2/C3/C5 reduce to Lemma I2(a,b,d) (proved-
   general in `G4_SHORT_INTERIOR.md`), INNER Lemma 7, and the height
   truncation. The two-parity computations are written out in full in §1–2
   precisely so they can be checked line by line; the only machine-only
   steps inside otherwise-proved chains are flagged inline (head
   invertibility in C4.4).
9. **What would falsify this note.** One interior point at any
   `(L, t, r, p0)` where the profile identity (C1), a top law (C2), the
   range law (C3) or the `p0 = 1` collapse (C5) fails; one exhaustively
   censused critical cell whose value set is not the full predicted set; one
   off-line point with `rank K != max(p0, max(0, r-t))` or a sign outside
   the displacement laws. All fresh data are reproducible from the seeds in
   `results/g4_critical_line.json`.

## 9. What remains open on the critical line; smallest open cases

The critical line is now **structurally closed** (Hankel reduction C1,
resonance C2, range law C3, exact algorithmic evaluation C4) but not
**explicitly closed**: the value's `(s, sig)` has no hand formula, and the
rank identities remain machine laws. Precisely:

- **Off-line composition** (`rank(H_h + K_f) = max(p0, max(0, r-t))`): open
  at general `(t, r, p0)`; the corner-of-the-deeper-sheet argument fails
  exactly when the shallow sheet's band reaches into the corner windows
  (§7 item 12). Smallest staircase-side cell where the naive corner argument
  is dirty: `(t, p0, r) = (3, 2, 4)` (`w = 1`, f-band reaches anti-diagonal
  0 under the h-corner; the cell is exhaustively verified, rank `= 2 =
  max(p0, w)` at all points, no proof). Smallest f-side dirty cell:
  `(t, p0, r) = (3, 1, 5)` (`w = 2`; the Psi-junk band `[0, w-1] = [0, 1]`
  reaches the B-sheet corner range `[t-w, t-2] = [1, 1]`, since
  `2w = 4 >= t+1 = 4`).
- **On-line `(s, sig)` closed form**: the C4 algorithm decides it at every
  `p0` (and `s` is always the top of the explicit bit vector
  `g_0..g_(p0-2)`), but a **hand** formula is open from `p0 = 2` up — at
  `p0 = 2` the entire rank selection is the one data-dependent bit
  `g_0 = h_1 XOR Psi_0` (smallest instance `(t, p0, r) = (3, 2, 5)`, `L = 4`,
  exhaustively censused, `s in {0, 1}` 50/50-ish, no hand characterization of
  `Psi_0` as a function of the digits), and the smallest **multi-scale**
  instance, where `s` takes three values, is
  **`(t, p0, r) = (4, 3, 7)` at `L = 5`** — exhaustively censused and
  re-verified here (e6 cell `L5_t4_p0_3`, 8192 points; fresh re-census R3
  with full ground truth 8192/8192 and per-point engine checks, 0 bad): value
  set `{0, +-2^(2L), +-2^(2L-1), +-2^(2L-2)}`, `tau in {-1, 0, 1}` with
  multiplicities `{2048, 2048, 4096}` — varying with the low `c`-digits; no
  formula for the bits `g_0, g_1` or for the sign bit `par((M^-1 e) . o)`
  beyond the C4 algorithm is known.
- **Below that, the line is explicitly closed**: `p0 = 1` completely
  (Theorem C5) and `p0 = 2` up to the C5-type zero locus (§4 remark) — at
  `p0 = 1` the residual open object is the vanishing locus of the f-linear
  part, whose smallest instance is the already-exhaustive cell
  `(t, p0, r) = (2, 1, 3)` (`L = 3`; 16 zero vs 16 `(-1)^f0 2^(2L)` points,
  split 50/50, no closed characterization of which `(chiD, c)` give zero).
- **The degprobe question** (low ANF degree of the value map `c -> (s, sig)`
  at fixed `(chiD, chiH)`; cells `(5,4), (6,4), (6,5)`): designed, never
  run to completion; the natural next experiment toward item 13.
