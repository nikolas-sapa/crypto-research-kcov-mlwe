# Formal AUDIT PROMOTION: Theorems A and B of INNER_PROMOTION_G1G2.md (G1/G2)

Date: 2026-12-17. Branch: `research/kcov-iv-invariance-20261216`.
Role: independent audit of the promotion note `INNER_PROMOTION_G1G2.md`
(Theorem A: inner support box / pure-linear exception / magnitude
`2^(2L-top)`; Theorem B: exact inverse-Hankel sign law
`S(chiD,lambda) = (-1)^f 2^(2L-top)`). This was the last blocking debt on G1:
G17's Theorem SM (stratum masses `2^-(v+1)`) and G18's assembly lean on these
theorems with status "audit promotion pending".

Machine-readable companion: `results/g1_audit_promotion.json`
(top-level `all_exact_checks_pass: true`).
Scratch harness (this audit's own code, written from the theorem statements):
`~/scratch/g1_audit_g1g2/{symbolic.py,numeric.py,assemble.py}` — pure Python
ints, exact throughout; no floats, no modular reduction of signs.
No existing repo file was modified; nothing committed.

Sources read line by line (read-only): `INNER_PROMOTION_G1G2.md`,
`INNER_SUM_THEOREM.md` (full, including the stale sections),
`INNER_SUM_HOSTILE_REVIEW.md`, `AGENT_SIGN_LAW.md`,
`results/inner_promotion_g1g2.json`, `results/inner_sum.json`,
`results/inner_sum_l4_exhaustive.json`, `results/agent_sign_law.json`,
the prior scratch harness `~/scratch/inner_promotion_g1g2/verify.py`
(read-only, to confirm independence of conventions, not to reuse),
and the downstream reliance passages in `COUNTABLE_ADDITIVITY_G17.md`
(lines 20-32, 195-230) and `G18_SUMMATION.md` (lines 47, 283-292).

## 0. Verdict

```text
Theorem A (support box / pure-linear exception / magnitude 2^(2L-top)
           / position-0 clause / width firewall):   PROMOTED
Theorem B (exact integer value incl. sign, items 1-5): PROMOTED
Failing steps found: NONE (zero violations in every layer of this audit)
```

Exact scope of both verdicts: every `L >= 1`; every `chiD in R_L` **including
`chiD = 0`**; every **full-width** `lambda = (lx,ly) in R_L^2` (position-0
lambdas included). The width-firewall clauses are audited as scoping
statements (part of what the theorems say), not as composition theorems.
Downstream note: this lifts the dependency recorded in
`G18_SUMMATION.md` section 4.3 blocker 1; G17's Theorem SM instantiates
Theorem A at ambient width `v-1` with `lambda = 0` and uses only the
magnitude — squarely inside the promoted scope and on the correct side of the
firewall.

## 1. Method and independence

Two independent layers, both written fresh from the theorem statements (the
prior harness was opened only to confirm that this audit's routes differ):

**Symbolic layer** (`symbolic.py`). Every lemma identity is re-derived as a
formal polynomial identity over F2 in FREE variables — the digits
`x_i, y_i, d_p, lx_i, ly_i` (and the inverse-series coefficients `r_h`) are
never instantiated. Polynomials live in the square-free (multilinear) F2
ring, i.e. monomials are sets of distinct variables; this is exactly the ring
of Boolean functions, which is the semantic frame of the lemmas (all digits
are F2 scalars, so `v*v = v`). A check passes only if the two sides agree as
formal polynomials — equivalent to agreement under ALL `0/1` evaluations by
uniqueness of the multilinear representative. No point sampling anywhere; no
induction on `L`; the code path for each identity has no `L`-dependent
branching beyond the truncation bound itself, which is part of each identity.
An identity verified symbolically at parameter `L` is a certificate for that
`L` covering all bit assignments; the general-`L` claim rests on the
restated algebraic proofs (section 2), whose steps are manifestly uniform in
`L` (hypothesis H4 in the ledger).

**Numeric layer** (`numeric.py`). Exact integer Walsh spectra of
`b -> (-1)^{chiD.N(b)}` over `R_L^2` (index `w = lx | (ly<<L)`), computed by
my own FWHT, per `chiD`, for **every** `chiD in [0, 2^L)` — including
`chiD = 0` — and compared pointwise against the theorem predictions over the
**full** `2^{2L}` lambda space. Validity of the machinery is itself
established three ways before use: (a) exhaustive cross-check of the FWHT
against the literal nested-double-sum definition (all `(chiD, lambda)` at
L1-L4; sampled at L5-L8); (b) an inverse-transform round trip (double FWHT =
`2^{2L}` times the identity) at one `chiD` per L; (c) the global Parseval
identity `sum_w S(w)^2 = 2^{4L}`, checked per `chiD` — which independently
pins the product (support size) x (magnitude)^2. Theorem B's inverse block is
computed by **F2 Gaussian elimination** on `A_t` — not by the `r`-recurrence;
the closed form `B[i][j] = r_{i+j-(t-1)}` is then certified AGAINST the
elimination inverse for every `chiD` at every L, so the recurrence route is
corroborated by an independent algorithm. Support-set equality is pinned by
the exact nonzero count `2^{2t}` plus in-box positivity, not by spot checks.
The full battery was run **twice**; all three output files are byte-identical
between runs (as are the symbolic outputs). Total: 30,376,752 exact numeric
check points at L1-L8, plus 176 published table entries and the artifact
nonzero counts.

Checker-capability evidence: during shakedown this audit's own checker
exhibited three real self-bugs (a shift-convention error in the phase table,
a double-counted `q*y^2` term, and a parity-bit/`+-1` mixing error) which
produced thousands of failures before being fixed. The final zero-violation
state is therefore a state a failing checker demonstrably does not occupy.

## 2. Lemma-by-lemma audit (elimination chain, Lemmas 0-7)

For each lemma: the claim, what this audit re-derived independently, the
parameter range, and the verdict. All verdicts: **PASS** (0 violations).

- **Lemma 0 (digit relocation).** Symbolically: `x^2` truncated at `q^L` has
  digit `2i = x_i` (and 0 at odd positions) — the cross-term cancellation
  verified as a formal identity; `N(x,y)_{2i} = x_i XOR c_{2i-1}`,
  `N(x,y)_{2i+1} = y_i XOR c_{2i}`, `N_0 = x_0`, for L = 1..14. Numerically:
  all `(x,y)` at L1-L8 (65,536 points at L8). PASS.
- **Lemma 1 (bilinear normal form).** The full exponent identity
  `chiD.N(b) + lambda.b = x^T A y + u.x + v.y` with `A[i][j] = d_{i+j+1}`,
  `u_i = d_{2i} XOR lx_i`, `v_i = d_{2i+1} XOR ly_i`, verified as a joint
  polynomial identity in ALL variables (degree-3 monomials `d_p x_i y_j`
  included), L = 1..12. This certifies both the position-0 absorption
  (`d_0` never occurs in `A`) and the Frobenius relocations. PASS.
- **Lemma 2 (rank = top, anti-triangular).** For the generic `A_t`
  (`d_t := 1`, digits above top 0): the determinant computed by a
  permutation DP with polynomial values equals the constant `1` for
  t = 1..12, and the zero pattern (entries with `i+j+1 > t` vanish,
  anti-diagonal entries `= d_t = 1`) verified structurally for any t. Hence
  `rank(A) = top` exactly. PASS.
- **Lemma 3 (kernel = high positions).** Symbolic: rows `i >= t` of `A` are
  zero and `x^T A = 0` for symbolic `x` supported on positions `>= t`
  (grid `2 <= L <= 12`, all `t < L`); the converse direction holds by
  dimension (nullity `L - rank(A) = L - t` = dim of the high space, from
  Lemma 2). Numerically: RREF rank `= t`, RREF nullspace basis supported on
  `>= t`, kernel dim `= L-t`, AND every high-position vector verified in the
  kernel by direct matrix-vector product, for every `chiD` at L1-L8. PASS.
- **Lemma 4 (y-elimination).** The orthogonality identity
  `sum_y (-1)^{w.y} = 2^n [w = 0]` re-derived by the per-coordinate
  factorization `prod_j (1 + (-1)^{w_j})` (proof restated in this note) and
  verified exhaustively over ALL `w in F2^n` for n = 1..8 — a complete
  finite proof per n, general by the factorization. Its application is then
  exercised implicitly by every downstream exact-value check. PASS.
- **Lemma 5 (Frobenius box).** Symbolic: after substituting digits `> top`
  by 0, `u_i = lx_i` and `v_i = ly_i` exactly for all `i >= t` (grid
  L = 2..10), using `2i, 2i+1 > t` for `i >= t, t >= 1`. PASS.
- **Lemma 6 (image-dimension completion).** Symbolic: `(A x)_j = 0` for all
  `j >= t` with symbolic `x` (containment in `W`), all `t < L <= 12`; the
  image has dimension `rank(A) = t` (Lemma 2) and `W` has dimension `t`,
  hence image `= W` and `Ax = v` is consistent for every in-box `v`.
  Numerically: every `v` supported below `t` (all `2^t` of them, per `chiD`)
  verified consistent by augmented RREF at L1-L8 (21,844 targets at L8).
  PASS.
- **Lemma 7 (inverse Hankel).** Symbolic, t = 1..12: the series identity
  `c(z) r(z) = 1 mod z^t` with `r` from the published recurrence, AND the
  closed form `B[i][j] = r_{i+j-(t-1)}` certified by direct polynomial
  matrix multiplication `A_t B = I` and `B A_t = I` over `F2[d_1..d_{t-1}]`.
  Numerically: `B` closed form equals the Gaussian-elimination inverse for
  every `chiD` with `t >= 1` at L1-L8 (254 certificates at L8). PASS.
- **Digit-expansion equivalence (Theorem B item 2).** Symbolic: the matrix
  form `(lx+alpha)^T B (ly+beta)` and the expansion
  `XOR_h r_h q<t-1+h> + X.lx + Y.ly + C` agree as polynomials in
  `lx, ly` with `r, alpha, beta` free, t = 1..8. Numerically: identical at
  every in-box lambda, every `chiD`, L1-L8 (2,396,744 points at L8). PASS.

Audit-note derivations added beyond the promotion text (both machine-checked
at L1-L8): the exact position-0 sign shift
`f(chiD^1) = f(chiD) XOR ly_{t-1} XOR [t = 1]` — the flip of `alpha_0` hits
`f` through row 0 of `B`, whose only nonzero entry is `B[0][t-1] = r_0 = 1`,
and for `t = 1` that entry multiplies `beta_0 = d_1 = 1`; and the support
size identity `#{lambda : S != 0} = 2^{2t}`, which together with Parseval
independently implies the magnitude law. The promotion's weaker invariance
claim (Theorem A item 4) is what is promoted; these sharper facts are
recorded as audit byproducts (proved-finite at L1-L8, derivation uniform).

## 3. Theorem A — clause-by-clause audit results

Full character range (all `2^L` values of `chiD`, `chiD = 0` included), full
lambda space (all `2^{2L}` values, position-0 included), L = 1..8; zero
violations in every row; double-run identical. Per-L point counts in
`results/g1_audit_promotion.json` under `numeric_layer.per_L`.

| check | what is verified | L1 | L2 | L3 | L4 | L5 | L6 | L7 | L8 |
|---|---|---|---|---|---|---|---|---|---|
| clause 1 (`t = 0`) exact values | `S(0,(0,0)) = S(1,(1,0)) = +2^{2L}`, zero elsewhere; `t=0` class `= {0,1}` | ok | ok | ok | ok | ok | ok | ok | ok |
| clause 2 (support box) | nonzero set = exactly `{lx,ly < 2^t}`; count `2^{2t}`; zero outside | n/a | ok | ok | ok | ok | ok | ok | ok |
| clause 3 (magnitude) | `|S| = 2^{2L-t}` on the box | n/a | ok | ok | ok | ok | ok | ok | ok |
| clause 4 (position-0) | `chiD` vs `chiD+1`: identical support, identical `|S|`; exact sign shift | n/a | ok | ok | ok | ok | ok | ok | ok |
| Parseval | `sum_w S(w)^2 = 2^{4L}` per chiD | ok | ok | ok | ok | ok | ok | ok | ok |
| rank / kernel (Lemmas 2-3) | `rank = t`, kernel = high positions, dim `L-t` | n/a | ok | ok | ok | ok | ok | ok | ok |
| image consistency (Lemma 6) | all `2^t` in-box targets consistent | n/a | ok | ok | ok | ok | ok | ok | ok |

Boundary `t = L-1` exercised at every L (e.g. `chiD = 2^{L-1}`: box = both
components `< 2^{L-1}`, kernel `{0, q^{L-1}}`, magnitude `2^{L+1}`); the
scope claim `top(chiD) <= L-1` holds by definition for `chiD in R_L`.
Negative control (section 5) confirms the support law is not vacuously
satisfied.

## 4. Theorem B — clause-by-clause audit results

Same coverage; zero violations in every row.

| check | what is verified | L1 | L2 | L3 | L4 | L5 | L6 | L7 | L8 |
|---|---|---|---|---|---|---|---|---|---|
| item 1 (exact value, matrix form) | `S = (-1)^f 2^{2L-t}`, `f = (lx^alpha)^T B (ly^beta)`, B by Gaussian elimination | n/a | ok | ok | ok | ok | ok | ok | ok |
| item 1' (closed form certified) | r-recurrence Hankel `B` == elimination inverse, per chiD | n/a | ok | ok | ok | ok | ok | ok | ok |
| item 2 (digit-expansion form) | equivalent to matrix form at every in-box lambda | n/a | ok | ok | ok | ok | ok | ok | ok |
| item 3 (pure-top corollary) | `f = q<2m-1>^ly_{m-1}` (t=2m) / `q<2m>^lx_m` (t=2m+1) | n/a | ok | ok | ok | ok | ok | ok | ok |
| item 4 (`t = 0`) | `+` sign at both degenerate points | ok | ok | ok | ok | ok | ok | ok | ok |
| published tables | 112 L3 entries (`chiD=1..7`) + 64 L4 entries (`chiD=8`), sign and zero pattern | — | — | ok | ok | — | — | — | — |

Sign convention `f = 0 <=> S > 0` confirmed against all 176 published
entries. The known failure mode of the naive law (`chiD = 6,7` at `t = 2`
requiring the boundary product digit `q<2>`; `chiD = 8` at L4 requiring
`q<2> ^ lx1`, not `q<2> ^ ly0`) is reproduced by my computation and by the
negative control below — the promoted law handles both.

## 5. Negative controls (both fail, as required)

1. **Wrong support law** ("support box determined by the LOWEST set chiD
   position"): refuted at every L where it is applicable. Symmetric-
   difference violation counts (my convention: chiD with a strictly lower set
   position, full lambda space): 3 (L2), 45 (L3), 465 (L4), 4,185 (L5),
   35,433 (L6), 291,465 (L7), 2,364,105 (L8). Vacuous at L1 (no such chiD).
   NOTE: counts are convention-dependent (which chiD enter, how mismatches
   are tallied) and are NOT directly comparable to the prior harness's
   48/672/6672/58752/491760/4021344 — the qualitative result (wrong law
   refuted) matches.
2. **Single-product-digit sign law** at L3, `chiD = 6,7`: minimum 4/16
   mismatches over all product digits, all linear subsets, strict AND affine
   variants — exactly reproducing the artifact. PASS (fails as required).

## 6. Cross-checks against published artifacts

- `AGENT_SIGN_LAW.md` L3 sign tables (`chiD = 1..7`) and L4 `chiD = 8` table:
  parsed programmatically from the note and compared entry-by-entry against
  my computed spectra: **176/176 match**, 0 mismatches.
- Artifact nonzero counts 73 / 585 / 4681 at L3 / L4 / L5: **reproduced
  exactly** by independent re-derivation (and independently implied by
  Parseval + `nnz = 2^{2t}`).
- Prior promotion `INNER_PROMOTION_G1G2.md` section 6 table vs its JSON
  `results/inner_promotion_g1g2.json`: **fully consistent** (all 9 rows x 6
  precisions). The JSON contains an exhaustive L8 run, all pass.
- `results/inner_sum_l4_exhaustive.json` (1024 characters, all pass) and
  `results/inner_sum.json` parse and support the header-correction claims.

## 7. Stale-residual audit (INNER_SUM_THEOREM.md)

Two stale residuals were flagged in the corrected header (lines 6-15) of
`INNER_SUM_THEOREM.md`; both confirmed, with dispositions. No content edits
made (outside this task's permissions).

**R1 — `## Sign` (line 130) and `## SIGN TABLES (exact, L3) — partial
decoding status` (line 156).** Stale claims: "General form to be determined",
"[OPEN but finite]", "the fully general closed form is not yet written",
"Status: open finite problem". CONFIRMED SUPERSEDED by `AGENT_SIGN_LAW.md`
(written later the same day; the general inverse-Hankel law with exhaustive
L3/L4/L5 exact-value validation) and by Theorem B of the promotion note,
which this audit has now independently re-verified exhaustively at L1-L8.
The concrete partial fits quoted in those sections remain TRUE as special
cases of the general law (each verified here entry-by-entry: `chiD=4`:
`f = q1 ^ ly0 = (lx.ly)[1] ^ ly[0]`; `chiD=2`: `f = q0 ^ lx0 = lx0 ^ lx0.ly0`;
`chiD=6` rows reproduced exactly). The scope remark "the sign law is NOT
load-bearing for magnitude/support applications downstream" remains accurate
for the promoted clauses (G17's SM uses only `|nhat|`).
*What a reader must trust:* (i) the corrected status header governs over
these two sections; (ii) the sections are historical partial-decoding
records, not current status; (iii) the current law is Theorem B of
`INNER_PROMOTION_G1G2.md` as audited here.

**R2 — `## What is NOT yet done` (line 146).** Item dispositions:
1. "the three flagged proof lines" — SUPERSEDED/DONE: all three
   hostile-review required fixes are present in the current text (pure-linear
   exemption in theorem items 1/3; explicit image-dimension argument in the
   completion lemma; the "Application boundary (firewall)" section).
2. "general-L induction" — SUPERSEDED: the promoted proof is width-uniform
   with no induction; this audit's symbolic re-derivation confirms the
   elimination chain is a chain of F2 identities at arbitrary L.
3. "width-truncation of the witness components in the inc piece" — STILL
   OPEN. Correctly excluded from the promotion by the width-firewall clauses;
   remains open composition-layer debt (G3/G4/G5-G6 boundary).
4. "hostile line review" — SUPERSEDED/DONE: `INNER_SUM_HOSTILE_REVIEW.md`
   records the completed review; both computational attacks survived; the
   review conditioned promotion on the fixes plus one independent re-read —
   `INNER_PROMOTION_G1G2.md` supplied that re-read, and this audit is a
   second, independent one.
*What a reader must trust:* items 1, 2, 4 are done and must not be treated
as open; item 3 remains genuinely open and is fenced off by the firewall
clauses of both theorems.

**R3 (additional, same class) — `## Machine validation status` (line 138).**
Statements true but understated ("64-character sample at L4",
"exhaustive at L3: all 128 (chiD,lambda-truncated)"): superseded by
`results/inner_sum_l4_exhaustive.json` (1024 characters, all pass) and the
L3-L8 exhaustive re-verification. Covered in substance by the header's
correction of stale claim (a).

**Nit (understatement only).** The corrected header says "re-verified exactly
and exhaustively at L3-L7 in `results/inner_promotion_g1g2.json`", but that
JSON also contains an exhaustive L8 run, all pass. Understates evidence;
flagged for a future permitted header touch-up, no action taken.

## 8. Hostile self-critique of this audit

1. **Checker-vacuity attack.** Could the zero-violation state be an artifact
   of a checker that cannot fail? No: during shakedown the checker produced
   thousands of violations from three real self-bugs (phase-table shift
   convention, double-counted `q*y^2`, parity-bit mixing), all diagnosed and
   fixed; the negative controls fail as required in the final state.
   SURVIVES.
2. **Convention attack.** Index conventions (`w = lx | ly<<L`, unnormalized
   FWHT, `f = 0 <=> S > 0`) validated by literal-definition cross-check,
   inverse round trip, Parseval, and 176/176 published entries. SURVIVES.
3. **Proved-general audit.** The general verdicts rest on the algebraic
   proof chain (Lemmas 0-7), which this audit restates and re-derives
   symbolically; symbolic certificates cover L <= 14 / t <= 12 and the
   derivation is uniform in L (hypothesis H4). No step in either proof uses
   induction on L, sampling, or finite extrapolation. SURVIVES.
4. **Independence attack.** The audit code was written from the theorem
   statements; the one genuinely independent algorithmic route (Gaussian
   elimination vs the r-recurrence) agrees everywhere; Parseval and the
   support-count identity give law-independent structural confirmation.
   SURVIVES.
5. **Determinism attack** (per campaign rule, following the prior `-O3`
   miscompile incident): pure Python, no C, no floats; the full battery was
   run twice with byte-identical outputs (numeric and symbolic). SURVIVES.
6. **Scope/overclaim attack.** Nothing outside G1/G2 is promoted: the
   composition layers, measure-side general-L bookkeeping, truncated-width
   sums, and G3-G18 remain exactly as scoped in the promotion note's
   sections 0/8; the two audit byproducts of section 2 are labeled
   proved-finite. SURVIVES.

## 9. Ledger

```text
PROVED-GENERAL  Theorem A of INNER_PROMOTION_G1G2.md, exact scope as in
                section 0 (algebraic chain Lemmas 0-6; restated and
                independently re-derived; hypotheses H1-H4 labeled in
                results/g1_audit_promotion.json).
PROVED-GENERAL  Theorem B of INNER_PROMOTION_G1G2.md, exact scope as in
                section 0 (algebraic chain Lemmas 0-7; same hypotheses).
PROVED-FINITE   All numeric layers of this audit: exhaustive L1-L8, full
                character range, full lambda space, 18 check classes,
                30,376,752 points, 0 violations, double-run byte-identical
                (corroborating only; no general claim rests on it).
PROVED-FINITE   Published L3/L4 sign tables reproduced (176 entries);
                artifact nonzero counts 73/585/4681 reproduced; negative
                controls fail as required.
PROVED-FINITE   Audit byproducts: position-0 sign shift
                f(chiD^1) = f(chiD) XOR ly_{t-1} XOR [t=1]; support size
                2^{2t} (verified L1-L8; derivations uniform).
OPEN            Composition-layer uses (G3 chiD=0 outer layer, G4 joint
                layer, G5/G6 piece coefficients, width-anchor piece laws);
                general-L measure-side bookkeeping (2^41 stays an L4 fact);
                truncated-width inner sums (firewall boundary; inc-piece
                truncation still to be incorporated in proof).
RESIDUAL        INNER_SUM_THEOREM.md still physically contains the stale
                '## Sign', '## Machine validation status', '## What is NOT
                yet done', '## SIGN TABLES' sections (content edits outside
                this task's permissions); fenced off by its corrected header
                and by section 7 of this note.
```

Hypotheses (labeled): **H1** computational model `R_L = F2[q]/(q^L)`,
truncation semantics, `N(x,y) = x^2 + q xy + q y^2` (definitional, from the
source documents); **H2** digit-parity character convention, `S` = integer
Walsh coefficient (definitional); **H3** the theorems quantify full-width
`lambda in R_L^2` and the firewall clauses are part of the statements;
**H4** uniformity in `L` of the symbolic certificates (general claim rests on
the restated algebraic proofs; certificates run at L <= 14 / t <= 12;
exhaustive numeric corroboration L1-L8).

## 10. What this audit does NOT establish

Nothing beyond the two promoted theorems and the labeled byproducts: no
composition-layer statement, no measure-side general-L bookkeeping, no
truncated-width statement, and no verdict on any G3-G18 item beyond recording
that their G1 dependency is now discharged at the scope stated in section 0.
