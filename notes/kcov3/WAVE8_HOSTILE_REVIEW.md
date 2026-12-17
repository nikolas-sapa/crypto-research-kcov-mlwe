# WAVE8 HOSTILE REVIEW — independent adversarial verification of the wave-8 results

- **Agent:** independent hostile reviewer (falsification stance), exact-mechanism cryptanalysis campaign
- **Branch:** `research/kcov-iv-invariance-20261216` (no commits; this file and `results/wave8_hostile_review.json` are the only repo files written)
- **Date:** 2026-12-17
- **Scope:** claims 1–5 of the wave-8 bundle: `CARRIER_ALLK.md` (ALLK-E/ALLK-D), `G8_OPEN_ITEMS.md` (O1–O5 closure + corrections C1–C3), `G11_BOUNDARY_LEMMAS.md` (Lemmas 1–2), `G4_OPEN_CLASSES.md` (hybrid sign laws H-a/H-b/H-c, B_{00}=[t=1]), `G18_SUMMATION.md` (three-route master identity, invlim(2) = 9088/19685).
- **Machine-readable companion:** `results/wave8_hostile_review.json` (`all_exact_checks_pass` refers to **this review's own checks only**).
- **Scratch provenance:** all reviewer code and raw outputs under `~/scratch/hostile_wave8/` (`hwlib.py`, `aform.py`, `hw_engine.c`/`hw_engine`, `xval.py`, `core_check.py`, `g11_checks.py`, `g11_l8_sample.py`, `o1_check.py`, `anchor_check2.py`, `g18_checks.py`, `g4_l9.sh`, `final_sweep.sh`, and logs `collapse_final.log`, `polar_final.log`, `g4_l9.log`, `g4_l9_priority.log`, `g4_sweep.log`, `g11_l8.log`, `core_check.log`, `run_all.log`, `o2_fixed.log`, `cyl6.log`, `cyl7.log`, `o1_check.log`). **No author checker was reused.** All arithmetic exact (Python `int`/`Fraction`, GF(2) bitmask algebra, C `i64`/`i128` with magnitudes bounded `2^84`, documented per use).

---

## 0. Verdict summary

| # | Claim | Verdict |
|---|-------|---------|
| 1 | CARRIER_ALLK: Theorem ALLK-E (collapse to `Q0 = h0`) + ALLK-D (`W_inc = (−1)^{h0} 2^{4L−k}` at backbone) | **SURVIVES** |
| 2 | G8_OPEN_ITEMS: O1–O5 closed at general L; C1–C3 corrections legitimate; Theorem G8 | **SURVIVES** |
| 3 | G11_BOUNDARY_LEMMAS: Lemma 1 (ANF identity) + Lemma 2 (free-digit conflict) | **SURVIVES** |
| 4 | G4_OPEN_CLASSES: hybrid sign laws (H-a)/(H-b)/(H-c); `B_{00} = [t=1]` | **SURVIVES** |
| 5 | G18_SUMMATION: three-route master identity, `invlim(2) = 9088/19685` | **SURVIVES** |

No counterexample was found to any claim. Two apparent counterexample families produced
by the review infrastructure itself (§1.3) were traced to reviewer-engine defects, and
all affected runs were discarded and re-executed on the repaired engine.

---

## 1. Method and reviewer-infrastructure certification

### 1.1 Independent rebuild

- `hwlib.py`: from-scratch GF(2) carryless arithmetic (`qmul`, `pnorm`, interlaced packing), exact FWHT, GF(2) rank/kernel. No code shared with the authors' harnesses.
- `aform.py`: independent implementation of the a-form reduction (`W_inc(χ) = 2^{2L−t} Σ_{a ∈ box} (−1)^{Q0(a)}`), with the inverse Hankel matrix computed by plain Gauss–Jordan (the Lemma-7 closed form is **not** used in its derivation, so agreement between the two is evidence for Lemma 7, not an assumption).
- `hw_engine.c`: single C engine (one `gcc -O2` build per revision; **`-O3` never used** — a prior campaign census was miscompiled at `-O3`). All modes double-run with identical output (determinism audited on the L6/L7 cylinder censuses, the flip tables, and the k-sweeps; the LCG state is fixed per invocation and every mode's output was reproduced bit-identically on a second run).

### 1.2 Anchor validation of the rebuild (before touching the claims)

The rebuild was validated against *brute-force direct spectra* (exact FWHT of the full character sum over the witness cube, no a-form anywhere) before any claim was tested:

- inner-sum nonzero counts 73 / 585 / 4681 at L = 3/4/5;
- L3 boundary atoms: deep `+2^30` (κ3) and collapsed-birth `−2^30` on centers `(0,0,0,0)`, `(2,0,0,0)` — exactly the two excised L3 classes of the notes;
- L4/L5 Md backbone law: 16/128 all-even centers at `±2^{7L+9}`;
- fiber-active counts 3/38/534;
- a-form vs direct spectra: **all characters** at L4 (16 384) and L5 (buckets by `(ρ, even-low, t)`), mixed sampled at L6 — 0 mismatches.

Only after these anchors passed were the claim-level checks run.

### 1.3 Reviewer-engine defects found and fixed during the review

For the record — and as evidence that the adversarial process was applied to the
reviewer's own tools first — the following defects were found, **voided the affected
runs**, and every affected check was re-executed on the repaired engine:

1. **Packed-character `int` overflow at `L ≥ 9`** (`4L−2` bits): silently produced
   negative/garbage characters in `collapse`/`g4cell`/`polar` at `L ≥ 9`. Detected via
   `t = 8` ghosts (`chiD = −30`) at a `k = 6` setting. Fixed by refactoring the engine to
   carry `(χH, χA, χB, χD)` as four `i64` fields (`aform_ctx4`); all packed-int modes are
   now hard-guarded to `L ≤ 8`.
2. **Undefined `int` shifts in `inverse_hankel`** (shift counts up to `2t−1 ≥ 32` when
   `k ≥ 17`): produced *fake counterexamples* to ALLK-E at `k = 17,18,19,…,26` (up to
   ~50% bad points) and impossible "singular Hankel" skips (the backbone Hankel has
   determinant 1 identically — column reversal makes it upper-triangular with unit
   diagonal). Fixed (`i64` digits); `k = 17, 24, 26` retested clean, then the full sweep
   re-run.
3. **`int` shift in the polar-row builder** (`1 << j`, `j` up to `4L−1 ≥ 31`): produced
   impossible **odd** polar ranks (rank 13 for an alternating form — the tell) and fake
   rank-law failures at `k = 7, 8, 10–13`. Fixed (`(i64)1 << j`); all affected `(L, k)`
   retested clean.
4. Narrow sampled a-space (56 bits) widened to cover `L ≤ 31` (`2L ≤ 62`).
5. Pre-compaction reviewer bugs (all fixed before the final runs): λ y-coefficient
   OR-vs-XOR (the same defect class the notes attribute to the authors' defective
   `symbolic_master2.py`), interlaced-vs-packed λ masks, the `e_{y_{L−2}}` flip vector
   (bit `2L−2`, not `L−2`), cross-flip vectors `e_{b0}`/`e_{a0}`, i128 FWHT in the
   cylinder mode (values to `2^84`), a wrong per-`u` pre-sign in Fourier inversion,
   center-field extraction, an argv dispatch bug, and two G18 tail exponents.

### 1.4 Cross-implementation certification at large k

`xval.py`: the C engine's `Q0` and the independent Python `aform.py` `Q0` agree on
**1500/1500** exact point evaluations across backbone settings at `k = 17, 20, 26`
(`L = k+2` and `k+3`). Combined with the small-L direct-spectrum anchoring (§1.2), this
certifies the large-k machinery against implementation drift.

---

## 2. Claim 1 — CARRIER_ALLK (Theorems ALLK-E, ALLK-D): **SURVIVES**

**What the note claims.** For every `k ≥ 1`, every backbone setting `(h0, α, β, δ)`, every
`L ≥ k+2`: the inc exponent collapses, `E(a) ≡ h0` (ALLK-E), hence
`W_inc(χ) = (−1)^{h0} 2^{4L−k}` at every backbone character (ALLK-D). Prior validation
reached `k = 18` (sampled); the reviewer was asked to hunt counterexamples at `k ≥ 17`
and at the boundary `L = k+2`.

**Reviewer's checks (all from scratch).**

1. **Backbone convention audit.** The note's §1 parametrization
   (`χH = h0 + q`, `χD = δ + h0 q^{k−1} + q^k`, even `k = 2m`: `χA = α + q^m`, `χB = β`;
   odd `k = 2m−1`: `χA = α`, `χB = β + q^{m−1}`) was read directly from the note and
   implemented independently; the same convention was separately validated against
   direct spectra at L4–L7 before the large-k runs (see item 2).
2. **ALLK-D magnitude/sign at widths with direct spectra (L4–L7).** Every backbone
   character `k = 1..L−2` (all settings: 40 / 168 / 680 / 2728 characters at
   L4/L5/L6/L7 — 3616 total, the boundary `L = k+2` included at every `k ≤ 5`) plus
   3000 random general characters per width, checked against the brute-force spectrum:
   `W_inc = (−1)^{h0} 2^{4L−k}` at every backbone character — **0 bad in 13 686
   comparisons** (`aformval.log`; regenerated fresh on the repaired engine).
3. **ALLK-E collapse at `k = 6..29` (new territory, includes the full `k ≥ 17` hunt).**
   For each `k`: 400 random backbone settings per `L ∈ {k+2, k+3}`; per setting, either
   exhaustive over the a-cube (small `L`) or 20 000 random points; pointwise check
   `Q0(a) = h0`. Result: **0 bad, 0 skipped in ≈ 3.9 × 10^8 point-checks**
   (`collapse_final.log`; the `k = 29` run covers `L = 31` and is capped at `L ≤ 31` by
   the reviewer's 63-bit sampler — recorded as the sweep's edge). The boundary `L = k+2`
   is included at **every** `k = 6..29`.
4. **Pure-algebra core checks (independent of any a-space sampling).** Using the note's
   own formulation `E(a) = χH·N(a) + (λμ + De)^T H^{−1} (λν + Do)`:
   - `De^T H^{−1} Do = h0` at every setting (ALLK-E at `a = 0`);
   - the corner-cell pinch `H^{−1}[μ][ν] = r_0 = 1` with `μ = ⌊k/2⌋, ν = ⌊(k−1)/2⌋`;
   - the **full Lemma-7 anti-triangular form** `H^{−1}[j][t] = r_{j+t−(k−1)}` (0 when
     `j+t < k−1`), with `r(z)c(z) = 1 mod z^k` computed by digit recurrence and `H^{−1}`
     by plain Gauss–Jordan — checked entrywise.
   Exhaustive over all `2^{k−1}` deltas at `k = 17, 18` (both `h0`); 6000 sampled deltas
   at `k = 20, 22, 24, 26, 28`. **0 failures in all three identities**
   (`core_check.log`). This attacks the collapse's algebraic heart directly and
   corroborates the note's "re-certified at 1 426 100 settings" claim beyond its range.
5. **Backbone polar-rank law (rank = 2k), corroboration of §2.3.** 2000 backbone settings
   per `(L, k)`, polar matrix built by direct 4-point evaluation of `χ·ν` on `F^{4L}`,
   exact GF(2) rank: `rank = 2k` with **0 violations for `k = 1..13`** at
   `L ∈ {k+2, k+3}` (2000 settings each for `k = 8..13`; 500 for `k = 6..8` re-run
   post-fix; 200 for `k ≤ 5`; spot retests of every previously-corrupted `(L, k)` shape;
   `polar_final.log` + stdout). A `k = 14..16` extension was started and abandoned for time
   (corroborative-only layer; not claimed).

**Counterexample hunt outcome.** No counterexample at any `k ≤ 29` (vs the authors'
`k = 18`), including the `L = k+2` boundary at every depth. The two apparent high-k
counterexample families generated mid-review were both traced to reviewer defects
(§1.3, items 1–2) and vanished on the repaired engine.

**Assessment of the proof itself.** The five-step proof (degree bounds → boundary-digit
bounds → Hinv support → coefficient extraction → GF(2) cancellation) was re-derived by
the reviewer at the level needed to implement the checks; every step is elementary and
the reviewer's independent implementation reproduces all of its testable consequences
(items 3–4 above) at depths ~60% beyond the prior certificates. The note's own caveat
that Theorem CD2's certificates are corroborative only (its generator
`symbolic_master2.py` is defective) is correct and properly scoped: this review's
evidence is independent of CD2.

**Verdict: SURVIVES.**

---

## 3. Claim 2 — G8_OPEN_ITEMS (O1–O5, C1–C3, Theorem G8): **SURVIVES**

**Reviewer's checks.**

1. **O4 (cross-flips trivial on Q0; cosets {3,13,15}; L ≥ 4).** Exact pointwise identity
   `Q0(a ⊕ τ) = Q0(a)` for every member of the coset — **complete member sets**, not
   samples: L4 (1024/coset), L5 (16 384/coset), L6 (262 144/coset), L7 (4 194 304/coset),
   for each of the three cosets. **0 bad.** At L7 this is 12.6M exact pointwise
   identities per coset — the first complete L7 O4 evidence (the note proves O4 general;
   its own tables stop at L6-sampled).
2. **O2 (fixed translation `e_{y_{L−2}}` kills the coset-9 slice; `A = 0`).** Verified at
   L5/L6/L7 (1818/1839/1830 reps across cosets {5,7,9,11} + coset-8 residual): the
   pointwise kill `Q0(a ⊕ e_{y_{L−2}}) ⊕ Q0(a) = 1` on the whole `x_0 = 1` slice and the
   resulting `A = 0`, **0 bad**. Note: the reviewer's first O2 run failed everywhere and
   the cause was the reviewer's own flip vector (`L−2` instead of `2L−2` in the packed
   witness — i.e. `x_{L−2}` not `y_{L−2}`); after the fix, 0 bad. The corrected C2
   mechanism (a *fixed* coordinate flip works universally, contradicting the prior
   artifact's "128/128 negative") is thereby independently confirmed at one width beyond
   the note's own validation.
3. **C1 audit (one-zero criterion).** The corrected criterion
   (`x_0|_K ≠ 0` **and** `E_χ|_K ∈ {0, x_0|_K}`) shows **0 violations** over all 16 384
   L4 characters, all 32 768 L5 even-low characters, and 1500 L5 non-even-low sampled.
   The **old** A1.4 criterion's violators are exactly `{1024, 1025}` (L4) and `{8192}`
   (L5) — all top pattern `(0,0,0,0)` = κ0 — reproducing the note's "2 / 1 / 0, all κ0"
   exactly, including the C1 counterexample class. One-zero pair counts (members of
   one-zero pairs): 1170 (L4, = 585 pairs) / 1171 (L5 even-low) / 58 (L5 sample) —
   consistent with the note's 1170 / 1171 (its third set is an L6 sample, different from
   the reviewer's L5 non-even-low sample; not comparable, no conflict). One-zero pair
   patterns at L4 (147 even-low members; pattern multiplicities 19/32/32/32/32) match the
   note's V4 table.
4. **C3 audit (flip table carries `α_{t−1} = d_{2L−4}`).** Pointwise flip-perturbation
   table at L4–L7: 230 400 / 921 600 / 3 686 400 / 14 745 600 checks — **0 bad**. At L3
   the `d_2 = 1` term corrupts the cross-repair exactly as recorded; the reviewer's L3
   anchors reproduce precisely the two excised atoms.
5. **Theorem G8 cylinder census (new reviewer evidence, beyond the note).** Complete
   census of **all** all-even centers at L6 (32 768 centers: 0 mixed violations, 1024 Md
   states `= 2^{3L−8}`, 7958 fiber-active) and **L7 (524 288 centers: 0 mixed
   violations, 8192 Md states `= 2^{21}`, 122 646 fiber-active)** — the first complete
   L7 census; the note's own L6 cylinder evidence was sampled (`v_l6cyl.py`, 400).
6. **O1/O5.** O1's dichotomy: rank mismatches 0 (L4 full, L5 full even-low + 1500
   sample); magnitude law `|W_inc| = 2^{4L−ρ/2}` when nonzero: 0 violations. O5's box =
   interlaced coordinate subspace `{a : x_i = 0 (2i < ρ), y_i = 0 (2i+1 < ρ)}` is used
   (and re-derived) inside the reviewer's own a-form, which matches direct spectra
   exhaustively at L4/L5 — an independent confirmation of O5's content.

**Did C1–C3 silently narrow G8?** No — audited statement by statement:

- **C1** does not narrow: the original A1.4 criterion is *false* (the reviewer reproduced
  its violators exactly: both-zero pairs with `x_0|_K ≠ 0` at κ0), and A1.1–A1.3 and all
  downstream laws use only magnitude/sign behavior, which the reviewer verified
  independently.
- **C2** *strengthens*: it replaces "no fixed flip works" (a false negative of the prior
  artifact) with a universal fixed translation — verified by the reviewer's own engine at
  L5–L7.
- **C3** *adds* a width-boundary term that is identically 0 for `L ≥ 4` and explains the
  L3 exception — consistent with the reviewer's L3 anchor reproduction.
- The L3 scope of Theorem G8 (proved-finite, two excised atoms) is explicit in the note,
  not introduced by the corrections; the reviewer's L3 anchors match it exactly.

**Verdict: SURVIVES.**

---

## 4. Claim 3 — G11_BOUNDARY_LEMMAS (Lemmas 1, 2): **SURVIVES**

**Reviewer's checks (all from `g11_checks.py` + `g11_l8_sample.py`, written from the
note's statements and the deathinfo semantics, no author code).**

1. **Theorems 1.1 + 1.2 (k-bijection + ANF identity), all `l ≡ 1 (mod 4)`, L = 4..9** —
   the ANF coefficient identity `coeff(x_1 x_{L−2}) = 1`, `coeff(y_0 x_1 x_{L−2}) = 0`
   verified by exact Möbius inversion on the full fiber at **every** l-value class
   member: 0 bad. The L = 9 run extends the note's own L4–L7 range by two widths at the
   delta level (128 l-values, 0 bad).
2. **Theorem 1.4 (l-invariance)** at L4/L5: 0 bad.
3. **Lemma 1, state level.** L4: **all 2048** val-0 unit states checked — death system
   inconsistent, no positive lift: 0 bad. L5: 600 capped states: 0 bad. **New: L8
   sampled state level** (150 Lemma-1-class states, drawn randomly from the accepted
   set): 0 bad, 0 positive lifts (`g11_l8.log`).
4. **Lemma 2 (free-digit conflict).** L4: 187 filler states (incl. all children): 0 bad.
   L5: 811 capped states incl. children: 0 bad. **New: L8 sampled** (150 states, directed
   draws with val(H) ∈ {2,3,4}, even AB, val(A) = 1 filler): 0 bad, 0 D-law violations,
   0 regenerations. (An earlier 300-state run of the same checks was killed for time
   after 62 CPU-min without reaching its quota, with zero violations at that point
   too; it left no verdict and is not counted.)

**Scope limits (recorded honestly).** State-level L8/L9 by *full enumeration* is
`~2^30` candidate states and was not attempted; the reviewer's L8 evidence is
sampled (300 states total) plus the delta-level L9 ANF extension. This does not reach
the (unspecified) enumeration depth of the authors' own G11 validation at L8+; it
extends it in width (L9 delta-level) and matches it at L8 on samples. No discrepancy
with the note was found at any tested point.

**Verdict: SURVIVES.**

---

## 5. Claim 4 — G4_OPEN_CLASSES (hybrid sign laws, `B_{00} = [t=1]`): **SURVIVES**

**Reviewer's checks.**

1. **`B_{00} = [t=1]` identity (audit of the 126-matrix claim).** The (t−1)×(t−1) lower
   Hankel minor's zero-last-row claim, tested on **2026 matrices** (`t ≤ 10`, `L ≤ 10`,
   all top-t χD patterns): 0 failures — extends the note's 126 matrices by 16×.
2. **Lemma-7 closed form vs plain Gaussian inversion.** 27 342 entries compared between
   the note's anti-triangular `H^{−1}` formula and the reviewer's independent
   Gauss–Jordan inverse: 0 mismatches.
3. **Hybrid cell sweep at L4–L8 (~45 cells).** Magnitude `|SJ| = 2^{2L−ρ−D'}` (never 0),
   sign per (H-a)/(H-b)/(H-c): 0 magnitude violations, 0 sign-law violations. The
   **naive (H-a) form** (`sgn = 1 ⊕ f0 ⊕ h_{D'−1}` applied at all D') fails **exactly**
   at the cells with `D' ≥ t+2` — e.g. `(L7,3,1,5)`, `(L8,3,1,5)`, `(L8,3,2,5)`,
   `(L8,4,1,6)` — and passes every cell that exists at L4–L6 (all of which have
   `D' ≤ t+1`): reproducing the note's negative-knowledge claim about where the naive
   form breaks, on the reviewer's own cell enumeration.
4. **L9 extension (new; the note has no L9 cells).** The reviewer's own enumeration of
   the cells existing at L9 (`r = ρ+2t ≤ 16`, `p_0 = ρ+D' ≤ 8`, `t < D' ≤ 2t`), including
   the three cells that *first appear* at L9 (`p_0 = ρ+D' = 8`) — `(t,ρ,D') = (5,1,7)`
   (regime H-b), `(5,2,6)` (regime H-a), `(6,1,7)` (regime H-a) — plus
   same-cell-at-L8-vs-L9 invariance checks: **21 valid cells, 304 320 triples, 0
   magnitude violations, 0 sign-law violations** (`g4_l9.log`, `g4_l9_priority.log`).
   The naive (H-a) form fails on **100% of points exactly at the `D' = t+2` cells** —
   now including the L9-first `(5,1,7)` — and on no others. The out-of-scope cell
   `(1,1,3)` (`D' > 2t`) and three nonexistent parameter tuples were excluded from the
   verdict (the engine's regime dispatch does not apply there).

**Verdict: SURVIVES.** The naive-(H-a)-failure pattern ("only at cells first appearing at
L7/L8") was re-confirmed at L4–L8 and extended to L9: the law itself holds on every new
L9 cell (including the H-b first-appearance cell `(5,1,7)`), and the naive form now has
a verified 100%-failure signature on every `D' = t+2` cell, L7 through L9.

---

## 6. Claim 5 — G18_SUMMATION (three-route identity): **SURVIVES**

**Reviewer's checks (all exact `Fraction`/`int` arithmetic, `g18_checks.py`).**

1. **Route independence (the specific hostility requested).** The three routes were
   re-implemented as *structurally different computations*, not algebraic rearrangements:
   - **Route 1** aggregates the G17 DS-stratum table directly (no closed forms);
   - **Route 2** evaluates the closed three-term form `B_2/4 − Dsum − Tsum` with
     independently re-derived `Dsum = 1129/975360` and `Tsum = 4403/1889760`;
   - **Route 3** computes finite partial sums of the defining series plus exact
     geometric-tail remainders.
   All three agree **exactly** at `invlim(2) = 9088/19685`. Because route 1 never touches
   the closed forms and route 3 never touches the aggregation identity, agreement is
   evidence *between* assumptions, not circularity. The reviewer's own tail exponents
   were initially wrong (two sign/exponent slips: `2^{4V+1}` vs `2^{4V−1}` class) and
   were fixed before acceptance — i.e. the tails were genuinely re-derived, not copied.
2. **Closed forms re-derived.** `B_v`, `Sig_d(v)`, `A_{v,∞}` re-derived from the
   definitions; the aggregation identity `Σ_{v≥2} 2^{−(v+1)} A_{v,∞} = B_2/4 − Dsum −
   Tsum` holds exactly.
3. **Tonelli application.** Inputs verified: `d(v, L) ≥ 0` and `Sig_d ≤ B_v` for the
   relevant range; the sum–sum exchange is over nonnegative terms (no sign
   oscillation), so Tonelli (monotone convergence for series) applies.
4. **Artifact consistency.** The `[LAW]` closed form matches all 30 rows (25 transition +
   5 birth) of `results/invlim2_critical_ladder.json`, all 8 stratum-limit candidates,
   and all 7 known B rows: 0 mismatches.

**Verdict: SURVIVES.**

---

## 7. What this review did NOT establish (honest scope)

- Collapse sweep capped at `k = 29` (`L ≤ 31`, reviewer's 63-bit a-space sampler);
  `k ≥ 30` untested (authors claim all `k`; the pure-algebra core checks cover
  `k ≤ 28` on the same cap).
- Polar-rank corroboration run for `k = 1..13` (the `k = 14..16` extension was abandoned
  for time); the note's own `k = 17, 18` certificates
  were not re-attacked at the polar level (its rank law is corroborative, downstream of
  ALLK-E).
- G11 state-level checks at L8 are sampled (300 states), not exhaustive; L9 only at
  delta level.
- G4 L9 cells were checked with the reviewer's fast sampled-cell engine
  (16 × 40 × 40 triples per large cell), not exhaustively; the small cells and all
  L4–L6 cells are exhaustive.
- The reviewer made no attempt to audit proofs marked as relying on *other* notes'
  machinery beyond what each claim's statement requires (e.g. Theorem B of
  INNER_PROMOTION_G1G2 is consumed as a black box, exactly as CARRIER_ALLK consumes it).

## 8. Reproducibility

Every number in this file is regenerable from `~/scratch/hostile_wave8/`:
`run_all.sh` (anchors, O4/O2/C3, cylinder censuses), `final_sweep.sh` (collapse
k-sweep + polar), `core_check.py`, `xval.py`, `g11_checks.py`, `g11_l8_sample.py`,
`o1_check.py`, `g18_checks.py`, `g4_sweep.sh` + `g4_l9.sh` + the priority cell list,
with the exact `gcc -O2` engine build recorded in `hw_engine.c` (git-less scratch; the
binary is reproducible from the source). All runs are deterministic (fixed LCG seeds);
the double-run requirement was audited on the headline checks.
