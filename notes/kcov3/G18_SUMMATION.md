# G18: the final summation, assembled end-to-end (conditional derivation)

Date: 2026-12-16. Branch: `research/kcov-iv-invariance-20261216`.
Gap target: **G18** of `UNIFIED_PROOF_DRAFT.md` §5 — "perform the summation only
after G1–G17". Machine-readable companion: `results/g18_summation.json`
(top-level `all_exact_checks_pass: true`; 97 exact checks, single unshadowed
failure list). Harness: `~/scratch/g18/g18_derive.py` (scratch, not in repo);
output mirror `~/scratch/g18/g18_derive_out.json`. All arithmetic is exact
(Python `int`/`fractions.Fraction`); no floating point anywhere; no C was
needed (no totals approach 2^62 in fixed-width registers — Python ints are
unbounded, so the split-exact discipline is satisfied trivially).

## 0. What this note is

G18 is the *assembly* gap: given the standing wave results, run

```text
d(v,L) = c_v 2^(-L-5v+2) - 2^(-(5L+v+1)),      c_v = (8^v - 1)/7,
B_{v+1} = B_v - d(v,v),
A_{v,infty} = B_v - sum_{L=v}^infinity d(v,L),
invlim(2) = sum_v 2^-(v+1) A_{v,infty} = 9088/19685.
```

as one conditional derivation, with every input lemma's exact status stated,
the summation carried out symbolically at general `v` wherever the inputs
allow, and the residual blockers identified *exactly*. This note performs the
summation; it does **not** promote any finite evidence, close any upstream gap,
or upgrade any draft-grade status. The correct current statement remains:

```text
unitlim(2) = 16/31 is proved;
invlim(2) = 9088/19685 is a sharp conditional candidate:
  unconditional given (G16 + G17) + the closed-form ladder law d(v,L),
  and the ladder law itself is open (G10/G11/G13-shaped debt).
```

## 1. Input inventory with exact statuses

Every input consumed by the assembly, with its status as recorded in its own
note (statuses are quoted, not upgraded; "draft grade" means the algebra is
written and machine-verified at reachable widths but has **not** had the
campaign's independent hostile line review).

| input | content used | status |
|---|---|---|
| `COLLAPSED_BIRTH_LEMMA.md` (G16) | `B_1 = 1/2`; `B_{v+1} = B_v - d(v,v)` for every `v >= 1` under the exact finite-cylinder definition (split identity `A_{L,L} = A_{L-1,L}`, Corollary E, Lemma A) | **proved-general (draft grade)** — algebra at general `L`, exhaustive at every reachable width; independent hostile review of P1/P2/Lemma A explicitly open |
| `COUNTABLE_ADDITIVITY_G17.md` (G17) | Theorems RC (C1–C7), SM (stratum masses `2^-(v+1)`, `P(H=0)=0`), PA (partition, measurability, König, countable additivity, zero `H=0` residue), FL (pure/diagonal flow, branch halving, `d >= 0`), W12 (`K=1` exclusion; `B_1`, `d(1,1) = 7/128` exact base facts; re-acceptance confined to unit `1->2`), DS (T1–T5: finite telescope, limit, aggregation `B_2/4 - Dsum - Tsum`, diagonal double-entry `2^-j`, deep-ledger closure) | **proved-general (draft grade)**; Theorem SM leans on G1 Theorem A (`[PG]`, **audit promotion pending**) for `top(c) <= v-2`; C1–C3 and SM's edge case not independently reviewed |
| `AGENT_BOUNDARY_CONTROL.md` | Theorem B1 (rescue dichotomy; low-bit lemma; `K=2` corrected coefficient), Corollary B1.1 (oddAB inert at all widths, draft), Theorem B2 (finite boundary control 2–4, no leaks) | B1/B1.1 **draft-grade general**; B2 **proved-finite** (precisions 2–4 mass-exact, 4→5 count-only); `K=1` strip boundary **uncontrolled** (negative knowledge, zero recursion impact per G17 W12) |
| `DEATH_AUTOMATON_G10.md` (G10) | Theorems A/B (six-bit affine refinement + witness resolution, all `L >= 2`, `H=0` included), C (death-rank law `2^(dim-4)` / 0), D (`H=0` closed forms; deep death region `{d=1, a=0, b+h=0}`, probability `1/8`) | **proved-general** (this note's own ledger; machine-exact `L = 2..5`, two implementations) |
| `COUNTING_RECURSION_G11.md` (G11) | Theorem F (converse automaton + counting recursion `DP(v,L+1) = 8·REGEN(v,L)`) | **proved-general modulo two precisely stated boundary items**: Open-1 (`k = 0` unit class at general width, verified `L = 4,5,6` only) and Open-2 (zero-filler exclusion, machine-verified in all 15 censuses, no general proof); Open-3 (odd-AB artifact census) out of scope |
| `AGENT_CARRIER_GENERAL_PROOF.md` (G13-shaped) | Lemma 1 (RED: `Z_k = 2^(9L-2k-5) T_k`), Lemma 3 (active set), Lemma 5 (phase bookkeeping), Theorem BB for `k <= 10` | Lemma 1/3/5 **proved-general**; Lemma 4 (backbone magnitude) **proved for `k <= 10` only**; the chain-mass stratum identity `Z_k = c_k 2^(14L-3k)` requires **Open A** (or **Open C**) plus **Open D** — all four **OPEN** |
| `ATOM_AGGREGATION_G15.md` (G15) | Signed deviations aggregate to exactly one atom `-2^-(5L+v+1)` at every `(v,L)`, `L >= 3`, `v >= 1` | **conditional on three labeled hypotheses H1, H2, H3** (§3 there): H1 census weight law (G11/G13-shaped), H2 single-character support on DP cylinders (G8-refined), H3 digit-bias mass law (G9-refined); reduction chain proved-general; `L = 2` and `v = 0` excluded from the theorem |
| Ladder artifact `results/invlim2_critical_ladder.json` | 25 exact transition rows, 5 collapsed-birth rows, `B` rows through q-length 7, stratum-limit candidates `v = 0..7`, negative control | **proved-finite** (exact, through q-length 7); the closed-form law is *fitted and validated*, not proved |
| Unit campaign | `A_{0,infty} = 16/31` | **proved** (external, per draft §1) |

**Not an input** (and not needed): G3's chiD=0 layer as a theorem, G5/G6 piece
coefficients as theorems, G8/G9 as theorems — they enter only through the
labeled hypotheses above. This is a fact about the *assembly*, recorded in §5.

## 2. The summation at general `v` (exact, step by step)

Throughout, `d(v,L)` denotes the closed-form ladder law (labeled hypothesis
**[LAW]** below); every step is elementary exact algebra and is
machine-verified symbolically (the closed forms are checked against direct
finite summation for `v = 1..300` and against exact geometric tails, all
exact — see §4 and the JSON `checks` array).

### 2.1 The diagonal term

```text
d(v,v) = [8 c_v - 1] / 2^(6v+1) = (8^(v+1) - 15) / (7 · 2^(6v+1)).
```

Base facts: `d(1,1) = 7/128` (exact width-2 enumeration, G17 W12) and
`B_1 = 1/2` (exact `2^14` enumeration). Both are *measured* base facts; the
general-`v` formula for `d(v,v)` is part of [LAW].

### 2.2 The birth column in closed form (general `v`)

From G16 (proved-general) and 2.1:

```text
B_v = 1/2 - sum_{j=1}^{v-1} (8^(j+1) - 15)/(7 · 2^(6j+1)).
```

Two geometric sums (exact, general `v`):

```text
sum_{j=1}^{v-1} 2^(2-3j) = (4/7)(1 - 8^(1-v)),
sum_{j=1}^{v-1} 2^(-6j)  = (1/63)(1 - 64^(1-v)).
```

Hence the **new closed form**

```text
B_v = 64/147 + (32/49) · 8^(-v) - (160/147) · 64^(-v)      for every v >= 1.
```

In particular `B_infty = 64/147` and the birth column converges (absolutely;
the terms are nonnegative losses subtracted from `1/2`).

### 2.3 The tail series in closed form (general `v`)

```text
Sig_d(v) := sum_{L=v}^infinity d(v,L)
          = c_v · 2^(-5v+2) · sum_{L=v}^infinity 2^(-L)  -  sum_{L=v}^infinity 2^(-(5L+v+1))
          = c_v · 2^(3-6v) - 2^(-6v-1) · 32/31
          = (8/7) · 8^(-v) - (360/217) · 64^(-v).
```

(Used: `sum_{L=v}^infty 2^(-L) = 2^(-v+1)`; `sum_{L=v}^infty 2^(-5L) = 2^(-5v)·32/31`.)
The series is nonnegative (G17 FL: `d >= 0`) and dominated by `B_v`, so the
Tonelli exchanges of G17 DS apply verbatim. **New closed form**:

```text
Sig_d(v) = (8/7) · 8^(-v) - (360/217) · 64^(-v)      for every v >= 1.
```

### 2.4 The stratum limits in closed form (general `v`)

By G17 DS (T2) — itself proved-general given G16 + RC/PA/FL:

```text
A_{v,infty} = B_v - Sig_d(v)
            = 64/147 - (24/49) · 8^(-v) + (2600/4557) · 64^(-v)   for every v >= 1.
```

New combined closed form (the `8^(-v)` coefficients combine as
`32/49 - 8/7 = -24/49`; the `64^(-v)` coefficients as
`-160/147 + 360/217 = 2600/4557`, LCD `4557 = 3·49·31`). Note
`A_{v,infty} -> 64/147` from below as `v -> infinity`: the deep-stratum
acceptance limit equals the birth-column limit, as it must, since the diagonal
losses vanish like `2^(-6v)` while the tail sum `Sig_d(v)` vanishes like
`8^(-v)`.

### 2.5 The two aggregate series

```text
Dsum = sum_{j=2}^infty 2^-(j+1) d(j,j)
     = (1/7) sum_{j>=2} 2^(1-4j) - (15/7) sum_{j>=2} 2^(-7j-2)
     = (1/7)(1/120) - (15/7)(1/4)·2^(-14)·(128/127)
     = (1/7)(1/120 - 15/65024) = 1129/975360.

Tsum = sum_{v=2}^infty 2^-(v+1) Sig_d(v)
     = (1/7) sum_{v>=2} 2^(2-4v) - (1/7 + 2/31) sum_{v>=2} 2^(2-7v)
     = (1/7)(1/60 - 1/4064) - (2/31)(1/4064)
     = 143/60960 - 1/62992 = 4403/1889760.
```

Both agree exactly with the closed forms recorded in
`COUNTABLE_ADDITIVITY_G17.md` §7/§8 (`(1/7)(1/120 - 15/65024)` and
`143/60960 - 1/62992`). The diagonal double-entry weight (G17 DS T4) is
visible in the algebra: `d(j,j)` enters once through stratum `j`'s own limit
deficit (weight `2^-(j+1)`, inside `Sig_d`/`Tsum`) and once through the births
of all deeper strata (weight `2^-(j+1)`, inside the `B`-telescoping/`Dsum`),
total weight `2^-j = sum_{w>=j} 2^-(w+1)`.

### 2.6 The total (three independent exact routes)

```text
Route 1 (G17 DS aggregation):
  invlim(2) = (1/2)(16/31) + (1/4)(95/248) + B_2/4 - Dsum - Tsum
            = 8/31 + 95/992 + 57/512 - 1129/975360 - 4403/1889760
            = 9088/19685.

Route 2 (direct closed three-term evaluation):
  sum_{v>=1} 2^-(v+1) A_{v,infty}
    = (64/147)/2 + (-24/49)/30 + (2600/4557)/254
    (from sum_{v>=1} 2^-(v+1) = 1/2;  sum 2^(-4v-1) = 1/30;  sum 2^(-7v-1) = 1/254)
  invlim(2) = 8/31 + 32/147 - 12/735 + 1300/(4557·127) = 9088/19685.

Route 3 (fully finite: partial sums to v,N = 39 + exact geometric tails):
  invlim(2) = 8/31 + sum_{v=1}^{39} 2^-(v+1)(B_v - sum_{L=v}^{39} d(v,L)
                     - tail_v(40)) + Btail(39) - Tsumtail(39)
            = 9088/19685,
  with tail_v(N) = c_v 2^(-N-5v+3) - 32/(31·2^(5N+v+1)) and Btail/Tsumtail
  the exact geometric tails of the closed forms of 2.2/2.5.
```

All three routes agree exactly at `9088/19685 = 0.4616713233426467...`
(`= 9/20 + 919/78740`, strictly above the large-`m` relaxation floor, per
draft §6.5).

### 2.7 What in §2 is unconditional

The **algebra of §2.2–2.6** is exact rational manipulation of the symbol
`d(v,L)`; as identities in the law they are proved here (and machine-verified
symbolically to `v = 300` and against exact tails). With `d` replaced by the
exact finite-cylinder transition losses, the telescope, the limit
identification, the Tonelli exchanges, and the aggregation
`B_2/4 - Dsum - Tsum` are **already proved at general `(v,L)` by G17 DS/FL and
G16** (draft grade). What is *conditional* is only the closed-form
identification [LAW] itself:

```text
[LAW]   d(v,L) = c_v 2^(-L-5v+2) - 2^(-(5L+v+1))   for all v >= 1, L >= v.
```

Everything in §2 that quotes numerical values (`1129/975360`, `4403/1889760`,
`9088/19685`, the `A_{v,infty}` candidates) is conditional on [LAW].

## 3. Exact validation (all checks pass; 97/97)

Harness `~/scratch/g18/g18_derive.py`; every check appends to a single
failure list that is never reassigned (no shadowing); the JSON top-level flag
is computed from that list. Highlights:

| check group | scope | result |
|---|---|---|
| law vs artifact transition rows | all 25 rows `v = 0..6`, transitions `2->3` .. `6->7` | exact, 0 mismatches |
| law vs collapsed-birth rows | `d(v,v)`, `v = 2..6` | exact |
| `B_v` closed form vs G16 chain | `v = 1..200` | exact identity |
| `B_v` vs measured rows | `B_1..B_7` (draft §1.1 + G16 §5) | exact |
| split identity `A_{v,v+1} = B_{v+1}` | `v = 1..6` (law side) | exact |
| finite ladder rows vs G17 rebuilt table | 13 `(v,L)` cells `v = 1..5, L <= 5` | exact |
| unit row | `A_{0,L}` `L = 2..5` vs G17 rebuild; unit flow `d(0,L)` `L = 2..4` | exact (telescoping starts at the base fact `A_{0,2} = 49/64` — monotonicity genuinely fails at `1->2`, G17 W12) |
| `A_{v,infty}` symbolic vs artifact candidates | `v = 1..7` | exact (`95/248`, `6791/15872`, `441287/1015808`, `28296647/65011712`, `1811420615/4160749568`, `115934401991/266287972352`, `7419829589447/17042430230528`) |
| telescope `A_{v,7} - tail(7) = A_{v,infty}` | `v = 1..7` | exact |
| `Dsum` closed form + partial + exact tail | `N = 10, 30, 60` | exact `1129/975360` |
| `Tsum` closed form + partial + exact tail | `V = 10, 30, 60` | exact `4403/1889760` |
| master identity | route 1 (aggregation), route 2 (closed three-term), route 3 (finite + exact tails) | all exactly `9088/19685` |
| three-term single forms | `B_v`, `Sig_d(v)`, `A_{v,infty}` vs direct sums, `v = 1..300` | exact |
| negative controls | mutant coefficient `8^(v-1)` changes `A_{2,infty}`; dropping the correction atom changes `A_{v,infty}` (`v < 40`); dropping `Dsum` changes the total | all fail as required |

Finite ladder rows through q-length 7 reproduced from the symbolic form
(`A_{v,7} = B_v - sum_{L=v}^{6} d(v,L)`):

```text
A_{1,7} = 1653638177/4294967296    A_{4,7} = 14956432417/34359738368
A_{2,7} = 3680011297/8589934592    A_{5,7} = 29918255777/68719476736
A_{3,7} = 7465665569/17179869184   A_{6,7} = 59837410297/137438953472 = B_7
```

(the last equality is the split identity `A_{v,v+1} = B_{v+1}` at `v = 6`).

## 4. Blocker analysis: what still blocks the unconditional statement

The conditional derivation consumes exactly one conditional numerical input,
[LAW], plus the proved-general machinery of G16/G17 (draft grade) and the
proved unit row. The question "which open items block the unconditional
statement" therefore reduces to: **what blocks [LAW]?** The law has two terms,
and the assembly answers for each:

### 4.1 Chain-mass main term `c_v · 2^(-L-5v+2)` — blocked (confirmed)

- **Carrier all-k lift: CONFIRMED as a blocker.** The main term is the
  chain-mass ratio law `r_v = c_v/8^(v-1)` at general `(v,L)` (G13). The
  general-`L` carrier transcription (`AGENT_CARRIER_GENERAL_PROOF.md`) reduces
  the stratum identity `Z_k = c_k 2^(14L-3k)` to **Open A** (h0/cross-flip
  magnitude-invariance classification) *or* **Open C** (master counting
  theorem), **plus Open D** (all-k backbone magnitude law — Lemma 4 is proved
  only for `k <= 10`, and "verified up to 10" is not an all-`k` proof). Open B
  (depth-`>=3` selective residual) is needed on the spectrum route. Until
  these close, the `c_v` coefficient has no general proof. This is precisely
  the "carrier all-k lift" blocker named in the task: **confirmed**, and
  sharpened into Open A/B/C/D.
- **G4 intermediate offsets: CONFIRMED, but as an upstream (transitive)
  blocker.** In the assembled chain, G18 never quotes G4 directly: the
  summation consumes `d(v,L)` only through G16/G17. G4 (the joint
  `chiD != 0` composition layer: rank of the linear constraint in
  `Box(top(chiD))`, the restricted quadratic character sums, and the inner
  inverse-Hankel sign interaction) enters through the piece-coefficient and
  annihilator-orbit machinery (G5/G6/G7) on which the carrier Lemmas 3–4 and
  the measure factorization used by G15's L4 law rest. So G4 blocks the main
  term *through* the carrier opens, not the summation itself. Refuted is any
  stronger claim that G4 independently blocks the atom term or the telescoping
  — it does not appear in that part of the dependency chain.

### 4.2 Correction atom `2^-(5L+v+1)` — blocked (confirmed)

- **G9-class dd-bias law: CONFIRMED.** The atom is G15's aggregation theorem,
  which closes only modulo its three labeled hypotheses:
  - **H3** is exactly the G9-refined digit-bias mass law at general `(v,L)`
    (the `Z_dd` three-valued law with the refined phase form); general proof
    open — the expected blocker, confirmed;
  - **H2** (G8-refined single-character support on DP cylinders) and **H1**
    (census weight law) are additional blockers of the same atom. H1 in turn
    rests on G11's Theorem F, which is proved-general only modulo
    **Open-1** (`k = 0` unit class at general width) and **Open-2**
    (zero-filler exclusion). These are part of the same confirmation: the
    G9-class blocker is real but not alone — the atom is blocked by the
    H1+H2+H3 cluster.

### 4.3 Blockers of the *machinery* (found by the assembly; not in the expected list)

1. **G1 audit promotion.** G17's Theorem SM (stratum masses) leans on G1's
   Theorem A for the Walsh spectrum law at `top(c) <= v-2`; if G1 fell, SM
   needs a replacement (the law itself is machine-exact through `L = 12`).
   The summation's stratum-mass weights `2^-(v+1)` therefore inherit G1's
   audit status.
2. **Independent hostile line review of the G16/G17 digit lemmas**
   (P1/P2/Lemma A; C1–C3; SM's edge case) and of boundary-control B1. All
   current general statuses are draft grade by the campaign's own standard
   (§0 labels); until reviewed, the conditional theorem's *machinery* is not
   promotion-eligible either.
3. **Deep-stratum doubling (G15 §5 item 4) is proved-finite** (widths 2–6).
   The assembly notes this is *consistent with* G17 FL(iii), where branch
   halving is proved general; the two statements differ (G15's doubling is a
   measure-transport statement about `T_S` masses), and only the conditional
   reading at `v = L` would shift if it failed — the absolute aggregate and
   the telescoping would not. Recorded as a consistency remark, not a new
   blocker of the summation.
4. **Diagonal closed form `d(v,v)` at general `v`** — proved-finite
   `v = 2..6` (artifact) plus exact base `d(1,1) = 7/128`; subsumed by [LAW];
   listed so the birth column's finite status is not overstated.

### 4.4 What does *not* block

- The unit row: `A_{0,infty} = 16/31` is proved and enters the total with
  weight `1/2`; no `d(0,L)` general law is needed (the finite unit rows in the
  artifact are consistency anchors only).
- The `K=1` strip boundary and the unit `1->2` re-acceptance: explicitly
  excluded and confined by G17 W12; they touch no transition used above.
- `H = 0` hidden residue: exactly zero mass (G17 PA/SM), no residue term.
- Countable additivity and the `Dsum`/`Tsum` telescoping at general `(v,L)`:
  closed by G17 DS (draft grade).

## 5. Hostile self-critique

1. **Candidate agreement is not independent evidence.** The artifact's
   `stratum_limit_candidates` were themselves computed from [LAW]; that my
   symbolic form reproduces them exactly (`v = 1..7`) is a check of two
   computations from the same law (one geometric-series evaluation against
   the artifact's), not of the law. The genuinely independent finite anchors
   are the 25 measured transition rows, 5 birth rows, the `B` rows, and G17's
   rebuilt `A_{v,L}` table — the harness checks the law against all of those,
   with zero mismatches, and the negative controls confirm sensitivity.
2. **Harness bugs were found and fixed during this run; the honest record:**
   (a) the unit-row telescope was initially started at `L = 1`, which is
   invalid — acceptance monotonicity genuinely fails at `1->2` (G17 W12), so
   the unit telescoping must start at the base fact `A_{0,2} = 49/64`;
   (b) the telescope check had a sign error (`A_infty = A_7 - tail`, not
   `+`); (c) two tail closed forms had inverted numerator/denominator
   fractions and a wrong coefficient sign (`1/7 + 2/31 = 45/217`, not
   `1/7 - 2/31`); (d) route 3 used the tail index `39` where `40` is required
   and initially omitted the `B`-column tail. All were caught by *exact*
   failures (floats would have hidden (c) and (d) entirely), fixed, and the
   final run passes 97/97. The failure list was a single append-only list at
   all times; the top-level flag is computed from it.
3. **The three-term closed forms are new results of this note** and are
   verified exactly for `v = 1..300` plus by algebraic derivation; the
   derivation is elementary (two geometric sums), but the note's own history
   (bug 2c) shows how easily sign/inversion slips in — the machine checks,
   not the algebra on the page, are the evidence.
4. **`v >= 8` birth checks and `A_{v,infty}` for `v >= 8`** have no finite
   reconstruction here (q-length `>= 9`, state spaces `2^34+`); they rest on
   G16's general proof (draft grade) and [LAW]. The route-3 tail uses the
   three-term `B` form beyond `v = 39`, justified by its `v = 1..300`
   verification and the algebra.
5. **No new general theorem about the model is claimed.** The unconditional
   content of this note is (i) the exact rational algebra of §2 as identities
   in the law symbol, and (ii) the observation that G16+G17 (draft grade)
   already make the telescoping unconditional in `d`. Everything numerical is
   conditional on [LAW].
6. **Status discipline.** G16/G17 are recorded as proved-general *draft
   grade*; this note neither upgrades them nor hides them. The checklist of
   draft §7 items 1–10 remains the promotion gate; item 11 (the summation
   check) is what this note performs and passes conditionally.
7. **No cryptographic implication.** Everything is internal mathematics of the
   campaign's finite-cylinder measure model; no key recovery, no deployed-
   scheme claim (draft §6.5 scope boundary inherited verbatim).

## 6. Ledger

**Proved-general here (exact algebra; machine-verified symbolically `v = 1..300`
and against all reachable finite artifacts; conditional only in the sense
that the evaluated values inherit [LAW]):**
- the closed birth column `B_v = 64/147 + (32/49)·8^(-v) - (160/147)·64^(-v)`;
- the closed tail series `Sig_d(v) = (8/7)·8^(-v) - (360/217)·64^(-v)`;
- the closed stratum limit
  `A_{v,infty} = 64/147 - (24/49)·8^(-v) + (2600/4557)·64^(-v)`;
- the closed aggregates `Dsum = (1/7)(1/120 - 15/65024) = 1129/975360`,
  `Tsum = (1/7)(1/60 - 1/4064) - (2/31)(1/4064) = 4403/1889760`;
- the master identity in three independent exact routes to `9088/19685`;
- the diagonal double-entry weight `2^-j` made explicit in the algebra.

**Inherited proved-general (draft grade, not re-proved here):** G16 Theorem
(split identity, recurrence, `B_1 = 1/2`); G17 RC/SM/PA/FL/W12/DS; boundary
B1/B1.1; G10 Theorems A–D; G11 Theorems A–F modulo Open-1/Open-2; carrier
Lemmas 1/3/5.

**Inherited proved (no caveat):** unit row `A_{0,infty} = 16/31`.

**Proved-finite:** all 25 artifact transition rows and 5 birth rows (law
coincidences through q-length 7); `B_v` rows `v = 1..7`; G17 rebuilt
conditional-acceptance table `v <= 4/L <= 5` (+ `A_{5,5}`); stratum masses
`L <= 12`; `d(1,1) = 7/128`, `A_{0,2} = 49/64` base facts; deep-ledger masses
at `L = 2..5`; every machine check in the JSON at its stated scope.

**Open (labeled; exactly the blockers of the unconditional statement):**
- **[LAW]** the closed-form ladder law `d(v,L)` at general `(v,L)` —
  decomposed in §4 into:
  - chain-mass main term: carrier **Open A** (or **Open C**) + **Open D**
    (+ Open B on the spectrum route) — the "carrier all-k lift" blocker
    (confirmed);
  - upstream of the main term: **G4** (joint `chiD != 0` layer, the
    "intermediate offsets") through the piece-spectrum/annihilator machinery
    (confirmed, transitive);
  - correction atom: **G15 hypotheses H1** (census weight law; via **G11
    Open-1/Open-2**), **H2** (G8 support on DP cylinders), **H3** (the
    **G9-class dd-bias law**, confirmed);
- G1 audit promotion (feeds G17 SM's stratum masses);
- independent hostile line review of G16/G17 digit lemmas and B1;
- G15 deep-stratum doubling at general width (measure transport; affects only
  the `v = L` conditional reading);
- G11 Open-1 (`k = 0`), Open-2 (zero filler), Open-3 (odd-AB census).

**Integrity boundary.** This note assembles and evaluates the final summation
of the nonunit inverse-limit ladder at `m = 2` inside the campaign's own
uniform-bit rank-one independent-covariance xor-digit model. It closes no
upstream gap, claims no unconditional inverse-limit theorem, and asserts no
cryptographic implication of any kind.
