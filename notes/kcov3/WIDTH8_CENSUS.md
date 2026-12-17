# Width-8 census — unit_exceptional empty through L = 8, recursion links closed, refined lift-bijection law

Campaign: exact-mechanism cryptanalysis, branch `research/kcov-iv-invariance-20261216`.
Predecessors: `notes/kcov3/G11_BOUNDARY_LEMMAS.md` (unit_exceptional empty at L = 6, 7;
odd-AB population laws m = 1, 2), `notes/kcov3/WAVE7_HOSTILE_REVIEW.md` (independent
width-7 censuses, regen_ev = dp_ev = 8^(m-1) at (0,7)–(5,7), all links closed),
`notes/kcov3/B1_HOSTILE_REVIEW.md` (empty at L = 4, 5), `notes/kcov3/COUNTING_RECURSION_G11.md`
(counting induction DP(v,L+1) = 8·REGEN(v,L)).

This note pushes the width-cutoff question and the recursion links to **width 8** and
reports one new measured law (the lift-bijection, §5). Machine-readable mirror:
`results/width8_census.json` (top-level `all_exact_checks_pass: true`, empty failure
list at writing time). No repo file was modified; nothing was committed.

---

## 0. Headline

| Question | Width-8 answer |
|---|---|
| `unit_dp_exceptional` at L = 8 | **0** over all 2,097,152 dp unit states — **empty**, as expected; the first possible occurrence moves to **L ≥ 9** |
| regen = dp = 8^(m−1) at (v,8), m ≥ 2 | exact at every stratum v = 0..6 (full unit population at v = 0; even-AB canonical class at v = 1..6) |
| Canonical failure counters | coset / coset_ev / filler_ev / graph_ev / topflip_ev / evenfill_dp / evenfill_regen / dirlaw_even = **0 at all eight strata** |
| Count chain at v = 1 | 8 → 64 → 512 → 4096 → 32768 → **262144** (= 8^6) ✓ |
| Odd-AB laws m = 1, 2 | **extend exactly** at (7,8) and (6,8) (§4) |
| New law | **DP(v,L+1) = n_pos(v,L)**: (accepted state, positive-lift pattern) ↦ dp child is a bijection onto the next-width dp population — 21/21 measured transitions, artifacts included (§5) |

No counterexample to any standing law was found anywhere at width 8. Nothing here is a
general proof; see the ledger (§6).

---

## 1. Engine and validation

New exact census engine `~/scratch/width8/census8.c` (single-thread-per-H, 8 threads),
arithmetically exact: u32 carryless `F2[q]/q^L` via PMULL `vmull_p64`, self-tested
against a bitwise reference (20,000 random pairs × widths 1..10, 0 failures); no
floating point; all counters i64 (max state count 2^29 ≪ 2^62, so no split-exact
totals were needed — totals below 2^62 throughout).

Semantics are those of G11 §0 / B1 §1 (identical to the campaign engine
`~/scratch/g11_boundary/engine.c` and the wave-7 reviewer engine
`~/scratch/wave7_hostile/census7.c`). The engine reorganizes the computation in four
ways, each derived on paper and then validated empirically (details in the engine
header comment): (a) the D-independent part G(z) = H·N(z) + q(Ay+Bx) classifies all D
at once (char-2 addition has no carries: witness for D ⟺ G(z) = D in R_L, and
o(z) = bit_L G(z)); (b) the death-system rows (1, y0, x0, x0) have only 4 types with
rank 3 (v4 = v1+v2+v3), so consistency ⟺ no type sees both rhs values **and**, when
all 4 types occur, their rhs values xor to 0; (c) child witnesses are exactly the
extensions z2 = z + e·q^(L−1) of parent witnesses (forced by reduction mod q^L), and
one width-(L+2) evaluation G2(z2) per candidate yields both the child-witness
selector bit_L G2(z2) = dd + h·x0 + a·y0 + b·x0 and the child rhs bit
bit_(L+1) G2(z2) + h·N1 + a·y2,1 + b·x2,1 (N1 = y0(x0+1); note the child's a,b digits
contribute at q^L through the digit-1 bits — the engine initially used digit-0 bits
here and the bug was caught by the validation below); (d) per-H/per-A/per-B tables.

**Validation battery (all exact):**

1. **Committed-census regression, 22/22.** Every committed artifact
   `census_*.json` for (v,L) = (0,3), (0,5), (1,3)–(1,5), (2,4), (2,5), (3,5), (4,5),
   (0,6)–(5,6), (0,7)–(6,7): all population counters (accepted/even/odd, dp/even/odd,
   fill splits, regen/even/odd, zero), dpdim_hist, regen_lift_hist, coset_failures,
   unit_dp / unit_dp_companion / unit_dp_exceptional, and the lxt cross-tab
   reproduced **exactly**.
2. **Independent naive reference.** A from-scratch Python implementation (direct F
   evaluations, full Gauss elimination, no shared code) agrees per state — class
   **and exact positive-lift pattern sets** — over the complete strata (0,3), (1,3),
   (0,4), (1,4), (2,4) (7,504 accepted states, 0 mismatches).
3. **Build robustness.** −O2 (primary), −O0, and ASan builds agree on all checked
   strata (15 strata L ≤ 6 plus width-8 strata (1,8), (5,8), (6,8), (7,8) under ASan;
   no sanitizer errors). −O3 was not used (prior-session miscompile precedent).
4. **Double-run determinism.** Independent processes at (0,8), (4,8) (multi- and
   single-thread) and all cross-run comparisons: identical output.
5. **Pattern-set identity with the committed engine.** At (0,3) the positive-lift
   pattern sets of all 64 regen states are **identical** to the committed engine's
   (its code run with a dump patch in scratch).

**Provenance note on the dirlaw counter (non-integrity).** The committed
`dirlaw_failures_even/odd` figures at 8 low-v points are legacy-counter outputs: they
are not reproducible by the current `engine.c` source, by our engine, or by the naive
reference — we characterized the legacy functional as the Theorem-D hyperplane law
with the beta·a term dropped (v ≥ 1 points: (1,3) 4, (1,4) 32, (1,5) 256, (2,4) 4,
(2,5) 32, (3,5) even 4 — each exactly reproduced by the dropped-term functional) and
with a/b-coefficients swapped (v = 0 points: (0,3) 32, (0,5) 2048 — exactly
reproduced). At every v ≥ 3 point the committed odd values ARE reproduced by the
correct Theorem-D functional — those deviations are real and are concentrated exactly
on the odd-AB artifact regen populations (as G11 §5 documented). The counter is
reported-data, not an integrity check (G11 §5; wave-7 review §2.1 discarded it and
re-derived the correct law). Our width-8 dirlaw values use the correct functional.

---

## 2. Task 1 — unit_exceptional at L = 8: EMPTY

Complete census of the v = 0 stratum at L = 8: 2^29 = 536,870,912 states, every
accepted state's death system computed directly and every zero parent's 16 children
child-analyzed directly at widths 9/10 — **no theorem-carried exclusion anywhere** in
this stratum's classification.

```
unit_dp             = 2,097,152  (= 8^7, exactly the prediction 8·REGEN(0,7))
unit_dp_companion   = 2,097,152
unit_dp_exceptional = 0          <-- class EMPTY at L = 8
```

The companion law (l(S) ∈ {0, q^(L−1)}; operational test D = ib or D = ib + q^(L−1)
with ib = H^(−1)N(A,B) mod q^L) holds on the complete dp unit population.

**The unit dichotomy at L = 8 is ground-truth complete** (lxt, columns
[dp, regen, zero-no-lift]; l = 0 last):

| val(l) | dp | regen | zero-no-lift |
|---|---|---|---|
| 0 | 0 | 0 | 134,217,728 = 2^27 |
| 1 | 0 | 0 | 67,108,864 = 2^26 |
| 2 | 0 | 0 | 33,554,432 = 2^25 |
| 3 | 0 | 0 | 16,777,216 = 2^24 |
| 4 | 0 | 0 | 8,388,608 = 2^23 |
| 5 | 0 | 0 | 4,194,304 = 2^22 |
| 6 | 0 | 0 | 2,097,152 = 2^21 |
| 7 = L−1 | 2,097,152 | 0 | 0 |
| l = 0 | 0 | 2,097,152 | 0 |

dp ⟺ val(l) = L−1; regen ⟺ l = 0; every mid-valuation state is a zero parent with no
positive lift (measured, not inferred); every l = 0 state regenerates with exactly 8
positive lifts (regen_lift_hist concentrated at 8); all dp states have dim 3;
even/odd dp split 2^19 : 3·2^19 (the same 1:3 as at (0,4)–(0,7)); dp parents with
positive lifts: 0.

**Standing upgraded:** unit_exceptional is empty, exhaustively, at L = 4, 5
(B1_HOSTILE_REVIEW), L = 6, 7 (G11_BOUNDARY_LEMMAS §4), and now **L = 8** — the width
cutoff moves to **L ≥ 9**.

---

## 3. Task 2 — recursion links at width 8

Canonical table (all strata v = 0..7 at L = 8; "ev" = even-AB canonical class
C(v,L); expected per the m = L−v law):

| (v,8) | m | accepted | dp_ev | regen_ev | 8^(m−1) | dp_odd | regen_odd |
|---|---|---|---|---|---|---|---|
| (0,8) | 8 | 270,532,608 | 524,288 | 524,288 | **dp = regen = 2,097,152 = 8^7** (full unit population) | 1,572,864 | 1,572,864 |
| (1,8) | 7 | 100,925,440 | 262,144 | 262,144 | 262,144 ✓ | 0 | 0 |
| (2,8) | 6 | 56,655,872 | 32,768 | 32,768 | 32,768 ✓ | 0 | 0 |
| (3,8) | 5 | 28,708,864 | 4,096 | 4,096 | 4,096 ✓ | 0 | 0 |
| (4,8) | 4 | 14,377,472 | 512 | 512 | 512 ✓ | 196,608 | 32,768 |
| (5,8) | 3 | 7,190,080 | 64 | 64 | 64 ✓ | 98,304 | 65,536 |
| (6,8) | 2 | 3,595,112 | 8 | 8 | 8 ✓ | 49,152 | 32,768 |
| (7,8) | 1 | 1,797,559 | 2 | 0 | (m=1 law: 2 / 0, as at (6,7)) | 24,576 | 0 |

All canonical failure counters are zero at every stratum (§0 table). The raw
(unsplit) filler/graph/topflip counters are nonzero exactly on the odd-AB artifact
populations (e.g. at (4,8): filler_fail = 229,376 = dp_odd + regen_odd exactly), the
documented raw-counter phenomenon of wave-7 §2.1.

**Links.** Each dp state at (v,8) has a unique parent at (v,7) (its low digits); the
engine dumped each (v,7) regen state's positive-lift pattern set into a map and
checked every (v,8) dp state against it:

- **v = 0..3: full closure.** dp(v,8) = 8·regen(v,7) = the entire lift image; every
  dp state's parent is regen and carries its pattern (link_ok = link_dp = dp;
  fail_parent = fail_pattern = 0). All regen lift sets have exactly 8 elements.
- **v = 4, 5: canonical sub-link closes** (dp_ev(v,8) = 8·regen_ev(v,7): 512 = 8·64,
  64 = 8·8), fail_pattern = 0, and the **odd births** are exactly the dp-state lifts
  at (v,7) (§5).
- **v = 6: the whole stratum is born** — regen(6,7) = 0, and all 49,160 dp states at
  (6,8) are positive lifts of the 6,146 dp states at (6,7) (dump-verified: every
  parent is dp, every pattern in the parent's lift set, 0 failures; the two even m=1
  dp states at (6,7) have 4 lifts each, the 6,144 odd ones 8 each).

---

## 4. Task 3 — count chain at v = 1, and Task 4 — odd-AB artifact laws at width 8

**Count chain (task 3).** regen_ev(1,L) = dp_ev(1,L):

```
L = 3    4      5       6       7        8
    8 → 64 → 512 → 4096 → 32768 → 262144 = 8^6 ✓
```

the law regen_ev(1,L) = 8^(L−2) now measured through L = 8.

**Odd-AB artifacts (task 4).**

**(7,8), m = 1 — Theorem 3.4' extends.** dp_odd = 24,576 = 3·2^13, regen_odd = 0;
every odd dp state is in the shear orbit (orbit tags: A-odd leaders with B ≡ 0 and
B ≡ A: 8,192 + 8,192; B-odd leaders with A ≡ 0: 8,192; **zero** out-of-orbit dp, zero
in-orbit plain-zeros); all odd dp states have dim 2. Exactly the m=1 law of
G11 §3.5, now at its sixth measured point.

**(6,8), m = 2 — Theorem 3.5 extends (refined).** dp_odd = 49,152 = 3·2^14,
regen_odd = 32,768 = 2^15 (both = 4× the (5,7) values, the x4 width-step recurrence).
Per-state cross-tabs (0 exceptions):

- **A-odd orbit** (B ≡ B_0·A mod q^6; 65,536 states): perfect DL dichotomy —
  regen exactly at dl = 0 (16,384 + 16,384 across the two orbit tags), dp exactly at
  dl = 1 (16,384 + 16,384); **no plain zeros inside the A-odd orbit**; dl = D_1 +
  [B + B_0·A]_6 (the shear-translated law D_1 = B_v + B_0·A_v).
- **B-odd mirror orbit** (A ≡ 0 mod q^6; 32,768 states): dp exactly when
  D_1 = A_6 (16,384), plain zero otherwise (16,384), **never regen** — matching the
  (4,6) B-odd structure (dp-only artifacts), consistent with the m=3 B-odd law's
  first digit (§3.5' of G11).
- Outside both orbits: no artifacts (all four tag-2 cross-tab cells are 0).

**(5,8), m = 3** (open law; measured): dp_odd = 98,304 = 4×(4,7)'s 24,576 and
regen_odd = 65,536 = 4×(4,7)'s 16,384 — the x4 continuation holds at fixed m = 3 for
one more step. **(4,8), m = 4**: dp_odd = 196,608, regen_odd = 32,768 — the regen
window **reopens** at (v=4, m=4) while it was closed at (v=3, m=4) ((3,7): 0),
confirming G11's warning that the m ≥ 3 laws are (v,L)-dependent (Open-15).
**(3,8), m = 5**: dp_odd = regen_odd = 0 — the v = 3 artifact windows (dp included)
are fully closed at m = 5, a new closure data point (dp was still 16,384 at (3,7),
m = 4).

---

## 5. New measured law: the lift bijection DP(v,L+1) = n_pos(v,L)

At every measured transition, the dp population at width L+1 equals the **total
number of positive lifts over all accepted states** at (v,L):

```
DP(v,L+1) = n_pos(v,L) = 8·REGEN(v,L) + Σ_{dp states S} npos(S)
```

— i.e. the map (accepted state S at (v,L), positive-lift pattern of S) ↦ child state
at (v,L+1) is a **bijection onto the dp population** at (v,L+1). (Injectivity is
automatic — parent low-digits + pattern determine the child; the content is the count
identity plus the link check that every dp child's unique parent carries its
pattern.)

Evidence, 21/21 transitions exact:

- Committed width ≤ 7 data, all 14 pairs (v,L)→(v,L+1) with L+1 ≤ 7 (e.g. (0,6)→(0,7):
  262,144 = 262,144; (4,6)→(4,7): 24,640 = 24,640) — the law was already satisfied by
  the published censuses, though not previously stated.
- Width 8, all 7 pairs (v,7)→(v,8), v = 0..6: 2,097,152 / 262,144 / 32,768 / 4,096 /
  197,120 / 98,368 / 49,160 — each equal.

Notably the law **includes the artifact populations**: the odd-AB dp/regen artifacts
are recursion-propagated (positive lifts of dp parents), not spontaneous, at every
measured transition; the "births" of the canonical recursion DP(v,L+1) =
8·REGEN(v,L) + (dp-state lifts) are exactly the second term, zero at v ≤ 3 and the
whole story at the m = 1 boundary (v = 6). At (7,8) there is no parent stratum
(val(H) = 8 forces H = 0); its 24,578 dp states are the boundary birth class.

---

## 6. Ledger

**Proved-general** (unchanged from G11_BOUNDARY_LEMMAS §6 / WAVE7 §5; nothing here
adds or retracts a general proof): Lemma 1 (val-0 units zero-death, no lift, L ≥ 4),
Lemma 2 (zero-filler exclusion), Theorems 1.1/1.2/1.4, 3.1–3.3, 3.6, the G11
dichotomy/counting theorems as audited by wave-7, the G17/G4 results as audited.

**Proved-finite** (exact exhaustion; this wave):

1. unit_dp_exceptional = 0 over all 2,097,152 dp unit states at L = 8; the full unit
   dichotomy table (§2) ground-truth complete at L = 8 (dp/regen/zero/no-lift all
   directly computed).
2. dp = regen = 8^(m−1) at every (v,8) stratum, v = 0..6 (full population at v = 0;
   canonical even-AB class at v = 1..6); m = 1 canonical law (2 dp, 0 regen) at (7,8).
3. All canonical failure counters zero at all eight strata.
4. Recursion links: full closure v = 0..3; canonical sub-link + exact birth
   accounting v = 4, 5; all-births structure dump-verified at v = 6.
5. The lift-bijection law DP(v,L+1) = n_pos(v,L) at 21/21 measured transitions
   (14 committed + 7 new), artifacts included.
6. Count chain regen_ev(1,L) = 8^(L−2) through L = 8 (term 262,144).
7. Odd-AB m = 1 law at (7,8) (sixth point); m = 2 law (refined, both leader roles)
   at (6,8); m = 3 x4-continuation at (5,8); the m = 4 regen reopen at (4,8) and the
   m = 5 full closure at (3,8) as new measured boundary data.
8. Engine validation battery (§1): 22/22 committed reproduction, per-state pattern-set
   identity, O0/O2/ASan agreement, double-run determinism.

**Open:**

9. First occurrence width of unit_exceptional: empty exhaustively through L = 8;
   open at L ≥ 9 (and no general proof that it stays empty beyond the audited
   Lemma-1/dichotomy machinery).
10. Closed-form odd-AB population law at m ≥ 3 (now with the (5,8), (4,8), (3,8)
    data points; the m = 4 regen reopen at v = 4 sharpens the (v,L)-dependence).
11. General-width proof of the lift-bijection law DP(v,L+1) = n_pos(v,L) (new
    conjecture; at width ≤ 8 it subsumes the counting recursion and explains the
    artifact propagation).
12. The B-odd mirror of Theorem 3.3 at general width (unchanged; the m = 2 mirror
    data point (6,8) added).

---

## 7. Hostile self-critique

- **The engine is a re-derivation, not a copy.** Its four reorganizations were each
  the site of a real bug during development (the child-rhs digit-1 contributions; a
  negative array index on B-odd leaders; a map-width overflow; a wrong dim formula
  when all 4 row types occur) — every one was caught by the validation battery
  (committed-census regression, independent naive per-state reference, or the
  dirlaw/coset cross-counters), and the final binary passes all of them. Residual
  risk: a common-mode misreading of the semantics inherited from the campaign
  sources; mitigated by the 22-point exact reproduction and the pattern-set identity
  with the committed engine.
- **The (0,8) census is ground-truth complete** — every accepted state classified by
  direct computation, every zero parent's 16 children child-analyzed at width 9/10.
  No dichotomy lemma is consumed. For the links, the same is true (the lift maps and
  pattern membership are direct computations).
- **The dirlaw provenance issue** (§1) means one column of the historical G11 §5
  table is not reproducible; we flagged it rather than silently matching it. The
  integrity counters are unaffected.
- **The lift-bijection law is measured, not proved** — 21 transitions is a strong
  finite base but includes exactly the widths where artifacts live; a general proof
  would need the artifact-carryover mechanism (dp-state lifts) to be identified
  algebraically; we have not done that.
- **Compute honesty:** the eight width-8 strata total ≈ 4.3M (H,A,B) groups × ~33k
  witness evaluations plus child analyses; wall clock ≈ 4 minutes on 8 cores for the
  full sweep (−O2). The ASan runs agree. Everything is re-runnable from
  `~/scratch/width8/census8.c`.

## 8. Integrity boundary

- No existing repository file was modified; no commits. The two new deliverables are
  `notes/kcov3/WIDTH8_CENSUS.md` (this note) and `results/width8_census.json`.
- Scratch artifacts: `~/scratch/width8/` (engine `census8.c`, binaries, per-stratum
  JSONs under `out/` and `out/final/`, width-7 lift maps `out/map7_v*.bin`, width-8
  lift maps `out/map8_v*.bin`, validation scripts `validate_all.py`, `reftar.py`,
  `cmp_states.py`, aggregator `build_json.py`). Every number in the JSON traces to a
  named artifact; `all_exact_checks_pass` is computed from the explicit failure list
  and was true with an empty failure list at writing time.
- Nothing here is a cryptanalytic claim; all statements concern the finite automaton
  (states at width L) → (dp/regen/zero) and its counting recursions.
