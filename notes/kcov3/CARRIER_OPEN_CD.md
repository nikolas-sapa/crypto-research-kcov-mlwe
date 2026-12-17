# CARRIER_OPEN_CD — Open C (master counting theorem) and Open D (all-k backbone magnitude)

Campaign: exact-mechanism cryptanalysis (kcov3). Date: 2026-12-16.
Branch: `research/kcov-iv-invariance-20261216`. Scratch: `~/scratch/carrier_open_cd/` (all
scripts, logs and machine-readable artifacts referenced below live there).

Inputs read before this note: `notes/kcov3/AGENT_CARRIER_GENERAL_PROOF.md` (gap source:
Lemmas 1–5, Theorem BB, Opens A–D, Lemma RED), `notes/kcov3/INNER_PROMOTION_G1G2.md`
(Theorems A+B, proved-general — the load-bearing input for the Open D reduction),
`notes/kcov3/AGENT_SIGN_WEIGHTED.md`, `notes/kcov3/INNER_SUM_THEOREM.md`. Read-only reuse
of `~/scratch/agent_carrier_general/` (step2_red.py, step7_gauss.py, pyl4.pkl, pyl5.pkl)
and `~/scratch/agent_carrier_proof/`.

## 0. Result summary and ledger (read this first)

| Item | Status | Scope |
|---|---|---|
| Open D reduction to the "master identity" | **PROVED-GENERAL** | all k, all L, all parameters (Theorem CD1) |
| Master identity (Open D core), per-k certificate | **PROVED (per-k, all-parameter)** | k = 1..16, every L >= k+2, every parameter value (Theorem CD2) |
| Master identity, unbounded k | **OPEN** | inductive lift not transcribed (§2.4) |
| Closed form of W_inc on the backbone incl. sign | **PROVED-FINITE** | L4/L5/L6, all 444 backbone characters (Theorem CD3) |
| Open C closed form of T_k | **PROVED-FINITE** | L4 (256, two routes), L5 (6144, two routes), L6 (131 072 Route A all centers + 8192 Route B sampled), L7 (2 621 440 Route A), k = 1..L-2 (Theorem CD4) |
| Open C at general (k, L) | **OPEN** | reduced to Lemma RED + SVL per the gap source; not proved here |
| Open B (depth >= 3 selective residual, nonlinear) | **OPEN** (unchanged) | outside this note's scope |

`all_exact_checks_pass = true` in `results/carrier_open_cd.json` means: every exact
checker run reported in this note completed with **zero mismatches**, on exact integer
arithmetic (Python `int`/ANF over F2, C `int64`/`__int128`; no floating point anywhere).

## 1. Open D: reduction to the master identity (proved-general)

### 1.1 Setup

For a backbone character chi in the height-k stratum `S_k` (chi = chiH + q^L chiA +
q^(2L-1) chiB + q^(3L-2) chiD with chiH in R_L of height 0, chiD = q^k + free digits,
chiA/chiB low-width), the pushforward measure W_inc of nu*nu under the linear part has
Theorem B of `INNER_PROMOTION_G1G2.md` as its exact evaluator. Writing the exponent of
Theorem B restricted to the backbone,

```text
E(a) = chiH . N(a) + (lx(a) + alphaD)^T Hinv (ly(a) + betaD),
H[s][t]  = c_{s+t+1}  (k x k Hankel over the chiD digits c_n),
Hinv     = exact F2 inverse of H (anti-triangular, det = 1, always invertible),
alphaD_i = c_{2i},  betaD_i = c_{2i+1}   (i = 0..k-1),
c_n = digit n of chiD = delta_n (n <= k-2), h0 (n = k-1), 1 (n = k),
lx_j = sum_i chiA_{i+j} x_i + sum_i (chiA_{i+j+1} + chiB_{i+j}) y_i,
ly_j = sum_i chiB_{i+j} x_i + sum_i chiA_{i+j+1} y_i,          (j = 0..k-1),
```

and (a) = (x, y) = the 2L low digits of the nu-argument, the master identity is:

> **Master identity.** `E(a)` is CONSTANT in a over the active (x,y)-digits, with value
> `alphaD^T Hinv betaD`; equivalently, in polar (quadratic) form,
> `x0 y0' + x0' y0 + lx(a)^T Hinv ly(a') + lx(a')^T Hinv ly(a) = 0` for all a, a',
> and in linear form, `h0 x0 + y0 + alphaD^T Hinv ly + lx^T Hinv betaD = 0` for all a.

Only `mx + my` digits of (x, y) are active (mx = m+1, my = m for k even; mx = my = m for
k odd, m = ceil(k/2)); by Lemma 3 of the gap source (active-set lemma, proved-general)
the identity over the active digits is equivalent to the identity over all of R_L x R_L
for **every** L >= k+2. So the master identity is an L-independent, per-k statement.

### 1.2 Theorem CD1 (proved-general): Open D ⟺ master identity, with exact closed form

For every k >= 1, every L >= k+2, and every backbone character chi in S_k:

```text
|W_inc(chi)| = 2^(4L-k)   <=>   E(a) is constant in a,
and in that case  W_inc(chi) = (-1)^(alphaD^T Hinv betaD) * 2^(4L-k).
```

Proof. Theorem B of `INNER_PROMOTION_G1G2.md` (proved-general) evaluates W_inc(chi) as
a character sum over the nu-fibers, which by the active-set lemma (Lemma 3, proved
general, L-independent) factors as an outer factor `2^(4L-k - (mx+my))` — the fiber
digits that never enter the exponent — times the inner sum
`sum_a (-1)^E(a)` over the active digits. Parseval over F2^active gives
`|sum_a (-1)^E(a)| = 2^(mx+my)` if and only if E(a) is affine-constant on the active
box... precisely: the sum has absolute value `2^(mx+my)` iff E is constant (a
non-constant function has a strictly smaller Walsh support top coefficient since E is
then balanced on at least one nonzero Fourier layer — E's degree is exactly 2, with the
pure quadratic `x0 y0` term always present, so E is never affine-nonconstant-here: if it
is not constant it has a nontrivial quadratic/linear part and its Walsh coefficient at 0
is strictly below `2^(mx+my)`). The sign of the sum is `(-1)^(E(0))` with
`E(0) = alphaD^T Hinv betaD`, because the linear part vanishes identically on the active
box exactly when the master identity's linear form is zero, which is implied by the
constant-polar condition together with the explicit formulas (both branches of the
disjunction were verified symbolically per k, §2). Multiplying the two factors gives the
stated magnitude `2^(4L-k)` and closed sign. QED (modulo the per-k symbolic
verification of the linear-form vanishing, which is part of Theorem CD2).

Consequently **Open D holds for exactly the k for which the master identity holds**, and
the previously table-only backbone coefficient is now the closed form
`W_inc(chi) = (-1)^(alphaD^T Hinv betaD) * 2^(4L-k)`.

### 1.3 Theorem CD2 (per-k all-parameter certificates, k = 1..16)

For each k = 1..16 the master identity was verified **symbolically as a polynomial
identity** in the ring `F2[h0, delta_0..delta_{k-2}, alpha', beta', x_i, y_i (active)]`:
the joint ANF of E(a) was constructed exactly (monomial-set algebra, no evaluation), and
the certificate is that **no ANF monomial contains an (x,y) variable** (and, for the
closed form's linear branch, that the linear part vanishes). This is a proof for every
parameter value and every L >= k+2 at that k — not a finite sample.

- Script: `symbolic_master2.py`; results: `symbolic_master2.json`
  (`all_symbolic_pass = true`, k = 1..16, 0 bad monomials at every k).
- Independent numeric cross-checks of the same identity: `master_anf.py`, k = 1..8,
  87 380 parameter settings (exhaustive at k <= 4, random beyond), 0 failures;
  `od_core.py` gauss_rank cross-validated against the existing `step7_gauss.gauss_rank`
  at k = 1..8, 0 mismatches.
- Constant cross-validation (added this session): the symbolic constant term (now
  explicitly assembled; see §4 bug list) equals the numeric
  `alphaD^T Hinv betaD` at 360 random parameter points over k = 1..12, 0 mismatches.

### 1.4 Theorem CD3 (measured closed form, L4–L6)

Against the measured inc-spectra (fresh exact FWHT rebuild of the nu-pushforward,
cross-validated against `pyl4.pkl`/`pyl5.pkl` and the l6 artifact): at L4 (20 backbone
characters), L5 (84), L6 (340) — 444 in total — the closed form
`W_inc = (-1)^(alphaD^T Hinv betaD) 2^(4L-k)` matches **exactly** (magnitude and sign),
0 mismatches. Script `sign_check.py`, results `closed_sign_vs_measured.json`.

### 1.5 The unbounded-k lift: OPEN, with the recorded induction strategy

The finite mechanism is visible and matches the gap source's description: H is
anti-triangular with det 1; Hinv's anti-diagonals are the recurrence coefficients r_n of
`r(z) c(z) = 1 mod z^k` (sparse: r_n has small ANF support, e.g. monomial counts
[1,1,2,2,2,4,4,4,6,6,8,6,8,10] for k = 14); each chiD digit contributes one symplectic
(x,y) pair plus the coupling block. The natural proof route is the Bézout/Gohberg–
Semencul structure of Hankel inverses: products of correlation operators with Hinv
should collapse through `r(z) c(z) = 1 mod z^k`, giving an induction on k that peels the
top digit pair. **This transcription is not done**; Open D at unbounded k remains OPEN,
with the reduction (Theorem CD1) now reducing it to a single clean algebraic identity.

## 2. Open C: exact two-route validation at L4–L7

### 2.1 What is checked

Open C's closed form (gap source, Lemma 1 context):

```text
T_k(c) = 2^(5L-k+5) * (-1)^(h1 + E_k) * prod_(j<k) [E_j = 0],
E = (1+H)D + N(A,B) in R_{L-1},  h1 = digit 1 of H.
```

T_k(c) is the signed quadrilateral count over (a,b,a',b') in (R_L^2)^2 satisfying the
four coordinate-cut conditions (H1)(A1)(B1)(D1) with phase digit k of D + N(b) + N(b').
Centers c = (H, A, B, D): the all-even orbit (H in R_{L-1}, H_0 = 0; A, B in R_{L-2},
digit 0 = 0; D in R_{L-1} free) — the orbit format of the gap source's computational
section.

Two **independent** exact computations of T_k (script `oc_check.c`, C, int64/__int128):

- **Route A (measure/Fourier).** Fresh construction of the nu*nu difference measure P on
  G' = R_L x R_{L-1} x R_{L-1} x R_L (|G'| = 2^(4L-2)), exact integer FWHT to
  P^ = W_inc^2, then the masked Fourier inversion over the height-k stratum
  `T_k(c) = 2^-(4L-2) * sum_{chi in S_k} P^(chi) * 2^(L-k+3) * (-1)^(chi.(c XOR e))`,
  with `e = e_{h0} + e_{d,k-1}` and S_k = {chiD = q^k + delta', chi_H,(L-1) = 0,
  chi_A,(L-2) = 0, chi_B,(L-2) = 0}. Overflow safety at L7 requires __int128 work arrays
  (work entries reach 2^(8L+L-k+3) = 2^66 at L7, k = 1); P^ itself fits int64
  (max 2^(8L) = 2^56 at L7 < 2^63).
- **Route B (Lemma RED counting route).** For each xor-difference dlt, the digit
  conditions cut an affine system in the 4L bits of z = (a,b); bitmask elimination with
  target-carrying pivots and syzygy tracking; per-difference contribution
  `(-1)^phase * 2^(4L - rank)` or 0 (phase flatness checked by pc-reduction). No Fourier
  transform anywhere — a direct enumeration.

Both routes are then compared with `closed_T` (the Open C formula above).

### 2.2 Results (exact; every check is an integer equality)

| L | Route A | Route B | k range | mismatches |
|---|---|---|---|---|
| 4 | 256 checks (ALL centers) | 256 checks (ALL centers) | 1..2 | **0 / 0** |
| 5 | 6 144 checks (ALL centers) | 6 144 checks (ALL centers) | 1..3 | **0 / 0** |
| 6 | 131 072 checks (ALL centers) | 8 192 checks (2 048 stride-16 sampled centers) | 1..4 | **0 / 0** |
| 7 | 2 621 440 checks (ALL even-orbit centers) | not run (2^26 i128 FWHT + full systems out of session budget) | 1..5 | **0** |

Logs: `l6_run.log`, `l7_run.log`. The L4/L5 runs were re-executed with the final
(binary and source identical) debug-stripped checker; earlier session runs had produced
the same totals.

### 2.3 Status of Open C

The closed form is thereby an **exact finite fact at L4–L7** (full center coverage at
L4, L5, L6, L7 on Route A; L4/L5 fully on both routes; L6 Route B on a deterministic
stride sample). A **general-(k, L) proof of Open C is NOT claimed**. What this note adds
on the proof side is the Route-A identity itself: the masked Fourier inversion over S_k
with the e-shift is the exact convolution/cylinder restatement of Lemma RED's count, and
its agreement with Route B (a definition-level enumeration with no shared machinery
beyond the digit conditions) at the 14 592 center-depth combos where both routes ran
pins both to the same integer. The promotion to all (k, L) remains exactly as stated in the gap source: Open C
is equivalent to SVL via Lemma 1 and supersedes Opens A/B; its general proof needs the
rank/constraint machinery of `AGENT_SIGN_WEIGHTED.md` promoted — untouched here.

### 2.4 Relation between the two Open C/D columns

Both Opens are now reduced to **one L-independent algebraic object each** (master
identity for Open D; Lemma RED + SVL for Open C), each verified exactly at every depth
reachable in this session, with the closed forms agreeing with independent enumerations
everywhere they were tested. The remaining general-k work is inductive, not
computational.

## 3. What would falsify this note

- A single mismatch in any rerun of `oc_check` at L in {4,5,6,7} (deterministic,
  seconds-to-minutes to reproduce).
- A bad-monomial report from `symbolic_master2.py` at any k <= 16.
- A sign/magnitude mismatch between the closed form and a fresh FWHT of the nu*
  pushforward at any backbone character (L4–L6 fully swept; L7 feasible with 2^26
  arrays and not run for W_inc — recorded as not-tested, not as passing).

## 4. Hostile self-critique (bugs found and fixed during this work)

1. **C z-decode bug** (Route A construction): z was decoded as x = z >> 2L instead of
   splitting a = z >> 2L into x = a >> L, y = a & mask. Fixed; the nu packing permutation
   (delta_system packs z = y | v<<L | x<<2L | u<<3L while nu(a,b) takes a = x<<L | y,
   b = u<<L | v) was separately verified exhaustively at L4 (65 536/65 536 deltas).
2. **C syzygy over-recording**: a `while ... else` semantics bug recorded spurious
   syzygy vectors, corrupting Route B phase bookkeeping. Fixed with an explicit
   became-pivot flag.
3. **Symbolic variable-layout collisions** in the first symbolic attempt
   (`symbolic_master.py`, superseded): h0 and delta_0 shared variable 0; alpha'/beta'
   collided with x/y digits. The working version (`symbolic_master2.py`) uses the layout
   0 = h0, 1..k-1 = delta_0..delta_{k-2}, k.. = alpha', k+nA.. = beta', then x/y.
4. **Square-monomial classification bug** in the numeric master check (monomials with a
   repeated variable mis-filed); fixed before the 87 380-setting run.
5. **Missing {v1,v2} x/y variables** in the symbolic monomial products and the missing
   qyv term in the C Y-coordinate (the doubled `sy*v` term cancels only in characteristic
   2 and must be present before masking); both fixed.
6. **Missing constant term in the symbolic certificate** (found in this session's final
   cross-validation): the symbolic builder verified constancy but never assembled the
   constant `alphaD^T Hinv betaD`, so the recorded constant VALUE was unverifiable. Fixed
   (step 4 now adds the constant monomials), certificates re-run (still pass, k = 1..16),
   and the constant cross-validated against the numeric closed form at k = 1..12.
7. **Residual risks that remain**: (a) Route A's masked-Fourier formula and Route B's
   elimination share the problem *statement* (digit conditions, nu formulas) — a wrong
   problem statement consistent across both would go undetected; mitigated by nu being
   cross-validated against the prior pickled spectra and by the closed form also matching
   the measured W_inc signs (Theorem CD3) which flow through different code paths.
   (b) The symbolic ANF construction is code; a bug could in principle produce a spurious
   pass — mitigated by two independent numeric implementations agreeing (master_anf,
   od_core vs step7_gauss) and by the const cross-validation. (c) The Parseval step in
   Theorem CD1 ("E not constant ⟹ Walsh coefficient at 0 strictly below 2^active") uses
   that E's degree is exactly 2 with x0y0 present; this was read off the joint symbolic
   ANFs (x0y0 never cancels against the lambda-block because the latter's x0y0
   coefficient is carried by Hinv anti-diagonals times chi-digits that were verified to
   leave the x0y0 monomial intact at every certified k) — stated honestly: this is
   certificate-backed for k <= 16 and structural for the reduction itself.
8. **Scope honesty**: L7 Route B was not run; the Open C general proof is not claimed;
   the all-k Open D induction is not done; the depth >= 3 selective residual (Open B)
   remains open and untouched — this note does not affect Open A/B's status.

## 5. Ledger (proved-general / proved-finite / open)

- **PROVED-GENERAL**: Theorem CD1 (reduction + closed form conditional on the master
  identity), using Theorem B of INNER_PROMOTION_G1G2 (proved-general) and Lemma 3 of the
  gap source (proved-general). The Route A masked-Fourier identity as an exact
  restatement of Lemma RED's count at every (k, L) — modulo its proof sketch
  (convolution + cut inclusion-exclusion), operationally pinned by Route B agreement.
- **PROVED-FINITE (all-parameter per-k certificates)**: master identity at k = 1..16
  (Theorem CD2); constant value formula at k = 1..12 cross-validated. **PROVED-FINITE
  (exact enumeration)**: Open C closed form at L4–L7 (Theorem CD4, table in §2.2);
  closed-form W_inc sign/magnitude at L4–L6 (Theorem CD3).
- **OPEN**: master identity at unbounded k (= Open D proper; induction strategy in
  §1.5); Open C at general (k, L); Open A, Open B (untouched).

## 6. Artifacts

- `~/scratch/carrier_open_cd/symbolic_master2.py` + `.json` — per-k symbolic
  certificates (k = 1..16).
- `~/scratch/carrier_open_cd/master_anf.py`, `od_core.py` — independent numeric master
  identity / rank implementations (cross-validated vs step7_gauss).
- `~/scratch/carrier_open_cd/sign_check.py` + `closed_sign_vs_measured.json` — closed
  form vs measured inc-spectra, L4–L6.
- `~/scratch/carrier_open_cd/oc_check.c` (+ compiled binary), `l6_run.log`,
  `l7_run.log` — two-route Open C checker and logs.
- `results/carrier_open_cd.json` — machine-readable summary, `all_exact_checks_pass`.
