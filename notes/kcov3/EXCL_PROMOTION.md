# EXCL_PROMOTION — EXCL(k) proved at general k; Theorem OC-k unconditional at k = 1, 2

Campaign: exact-mechanism cryptanalysis (kcov3). Date: 2026-12-16.
Branch: `research/kcov-iv-invariance-20261216`. No repo file was edited; this note and
`results/excl_promotion.json` are new files. Scratch (all scripts/logs/JSONs referenced
below): `~/scratch/excl/`.

Inputs read before writing: `notes/kcov3/CARRIER_ALLK.md` (the EXCL flag, §3.1/§3.3/§3.4,
and the collapse theorem), `notes/kcov3/CARRIER_OPEN_AB.md` (Theorems A1/A2, S1, S2,
Lemma G1/G2, the onezero definition), `notes/kcov3/INNER_PROMOTION_G1G2.md` (Theorem B,
Lemma 7), and the scratch artifacts of `~/scratch/carrier_allk/` (reused read-only:
`cube_sweep.py`, `exclusion_test.py`, `core_allk.py`, `measured_xval.py`) and
`~/scratch/agent_carrier_general/` + `~/scratch/carrier_open_cd/` (measured spectra:
`pyl4.pkl`, `pyl5.pkl`, `fresh/l6_incspec.bin`; `sign_check.py` packing).

## 0. Result summary and ledger (read this first)

| Item | Status | Scope |
|---|---|---|
| **EXCL(k)** (onezero ⟹ quadratic-cube form) | **PROVED-GENERAL (new here)** | all `k >= 1`, all strata `1 <= k <= L-1` (interior `k <= L-2` a fortiori), all parameters; two elementary lemmas, no induction, no finite extrapolation |
| Converse (quadratic-cube form ⟹ onezero / x0-kernel condition) | **PROVED-FINITE** `k <= 8` (unconditional direction of the equivalence); at general k conditional on S2(b)'s linear-part identity | certified range |
| Theorem OC-k at k = 1, 2 (the depth-1-2 carrier law) | **UNCONDITIONAL now** (was conditional on EXCL) | all `L >= 4`, all even centers |
| onezero ⟹ `rho = 2k` (half of conjecture CA) | **PROVED, conditional on S2(b)'s linear-part identity** (open at general k); certified k <= 7 directly | all k given S2(b) |
| Correction to `CARRIER_OPEN_AB` Lemma G2 **prose** | the Gauss zero-criterion is `(q2 + lin)|_K == 0`, not `lin|_K == 0`; explicit witness recorded (§5) | the prior *measured censuses are unaffected* (fastlib.analyze used the full criterion) |
| S2(b) linear-part identity, CUBE(k) at general k, CA's converse, boundary sign | **OPEN** (unchanged) | — |

`all_exact_checks_pass = true` in `results/excl_promotion.json` means every exact checker
reported in this note completed with zero mismatches on exact arithmetic (Python `int`
bitmask linear algebra over F2; no floating point anywhere; no C binaries were needed, so
the prior gcc/-O3 census caveat does not apply). The JSON's top-level `violations` list is
the single accumulated failure list over all checks (never shadowed by an intermediate
reassignment); `all_exact_checks_pass` is `(len(violations) == 0)`. Determinism was checked
by running the entire battery twice (independent processes, identical seeds) and diffing
all part JSONs modulo timings.

**Headline.** EXCL — the tested-not-proved exclusion property on which Theorem OC-k was
stated conditionally — is **true at general k**, and the proof is short. It splits into two
halves that together avoid the Bézout-obstruction zone entirely:

1. **Top exclusion (Lemma E1).** If `top(alpha) >= k` or `top(beta) >= k`, the polar
   matrix `P_chi` has an explicit unit column: the row `(u, top(alpha))` or `(v, top(beta))`
   of `P_chi` **is** `e_{x0}^T`. So `e_{x0} in im(P)` and the h0-pair cannot be onezero.
   This is a 4-line entry check; no Gauss sums, no inverse series.
2. **h-forcing (Lemma E2).** If `top(alpha), top(beta) < k`, the Theorem-B reduction turns
   the onezero question into a **Hankel system** `C g = e_0` for the L x L Hankel matrix of
   the exponent's x–y anti-diagonal coefficients `gamma(d) = h_{d+1} XOR Psi(d)`. The
   system is solvable **whenever `e = (gamma(d-1))_d` is nonzero** — the solution is the
   single unit vector `g = e_{top(e)-1}` (shift-by-top trick). Hence onezero forces
   `gamma ≡ 0`, which is exactly `h_{1..k} = h*_{1..k}` and `h_{>k} = 0`.

So the exclusion is a *vanishing statement on the non-forced part*: onezero holds exactly
when the quadratic part of the reduced exponent vanishes identically (`gamma ≡ 0`), i.e.
exactly on the quadratic-cube (cube-image) locus. The full Bézout series `r(z)` never has
to be controlled — it is *cancelled* by the aligned `h` digits, and any uncancelled digit
immediately hands over the unit-vector solution. This is why the non-forced cube points are
*harmless* for EXCL even though they are the obstruction zone for the master identity and
for CUBE.

## 1. The exact statement of EXCL(k) (extracted, not paraphrased)

From `CARRIER_ALLK.md` §3.1 (the reduction chain): "survivors = cube image
[EXCL(k): onezero => quadratic-cube form] (open, general k)"; §3.4 item 3: "EXCL(k) —
survivor classification. onezero => quadratic-cube form."; and the operative definition in
the campaign's own `exclusion_test.py` (docstring): "For chi in S_k ... EXCL: e_{x0} in
rowspace(P_chi) UNLESS chi has the quadratic-cube form (top(alpha),top(beta) <= k-1, ...
h_p = h*_p for 1<=p<=k, h_p = 0 for p > k; h_0 arbitrary). Equivalently: x_0|_ker(P) != 0
==> quadratic-cube form."

> **EXCL(k) (operative form).** Fix `k >= 1`, width `L` with `k <= L-2` (interior stratum;
> the proof below works verbatim up to `k = L-1`), and a character
> `chi = (h, alpha, beta, delta)` in the stratum `S_k` (`top(delta) = k`, i.e.
> `delta = dl + q^k`, `dl` digits `0..k-1` free; `h in R_L`, `alpha, beta in R_{L-1}`).
> Let `P_chi` be the 4L x 4L polar matrix of the increment exponent
> `f_chi = <h, N(a)> + <alpha, X> + <beta, Y> + <delta, N(b)>` (block entries below).
> **If `e_{x0} notin rowspace(P_chi)`** (equivalently `x_0` is nonconstant on
> `ker P_chi`) — the h0-pair onezero condition of Theorem A1.4 — **then** `chi` has the
> *quadratic-cube form*:
> (i) `top(alpha) <= k-1` and `top(beta) <= k-1`;
> (ii) `h_p = h*_p(alpha, beta, dl)` for `1 <= p <= k`, where
> `h* = F + sum_{d=0}^{k-1} Psi(d) q^{d+1}` is the S2 closed form;
> (iii) `h_p = 0` for `p >= k+1`;
> (`h_0` arbitrary — EXCL is h0-flip invariant, as it must be, since neither `P_chi` nor
> (i)-(iii) involve `h_0`.)

The pair-level phrasing ("exactly one member of the h0-pair `{chi, chi + e_{h0}}` has
`W != 0`") implies the operative hypothesis by the necessary direction of A1.4
(onezero ⟹ `x_0` nonconstant on `ker P_chi`), which is re-proved below from the corrected
Gauss criterion (§3, step 0). So the theorem is proved in both phrasings.

**Conventions and block entries** (identical to `CARRIER_ALLK` §1 and the machine-verified
`polar_entries.py`; re-derived and re-anchored this session, §4):

```text
N(a)_n = w_n ^ XOR_{p+q=n-1} x_p y_q,  w_{2r} = x_r, w_{2r+1} = y_r   (and (u,v) for N(b))
X_p    = XOR_{i+j=p} x_i u_j ^ XOR_{i+j=p-1} y_i u_j ^ XOR_{i+j=p-1} y_i v_j
Y_p    = XOR_{i+j=p} x_i v_j ^ XOR_{i+j=p} y_i u_j          (the doubled q y v cancels)
P[x_i][y_j] = h_{i+j+1};  P[x_i][u_j] = alpha_{i+j};  P[x_i][v_j] = beta_{i+j};
P[y_i][u_j] = alpha_{i+j+1} ^ beta_{i+j};  P[y_i][v_j] = alpha_{i+j+1};
P[u_i][v_j] = delta_{i+j+1}.
```

## 2. Lemma E1 (top exclusion) — PROVED-GENERAL

> **Lemma E1.** For any `chi in S_k` (`k >= 1`, any `L >= k+1`) with
> `max(top(alpha), top(beta)) >= k`, the row of `P_chi` indexed `(u, top(alpha))` or
> `(v, top(beta))` equals `e_{x0}^T`. Consequently `e_{x0} in im(P_chi) = (ker P_chi)^perp`,
> so `x_0` vanishes on `ker P_chi`, so the h0-pair of `chi` is **anti or bothzero** (never
> onezero), and `chi` is not of quadratic-cube form.

**Proof.** Two cases, each a direct entry check using only `top(delta) = k`,
`B_{top(beta)} = 1`, `A_n = 0 (n > top(alpha))`, `B_n = 0 (n > top(beta))`,
`delta_n = 0 (n > k)`:

*Case (a): `s := top(beta) >= k` and `s >= top(alpha)`. Take `z = e_{(v,s)}`.* Then
`(P z)_r = P[(v,s)][r]` (P symmetric), and:

```text
r = (x, j):  P[(v,s)][(x,j)] = P[(x,j)][(v,s)] = beta_{j+s} = [j = 0]   (B_s = 1; j >= 1 => j+s > s)
r = (y, j):  P[(y,j)][(v,s)] = alpha_{j+s+1} = 0    (j+s+1 >= s+1 > top(alpha)  iff s >= top(alpha))
r = (u, j):  P[(u,j)][(v,s)] = delta_{j+s+1} = 0    (j+s+1 >= k+1 > k = top(delta))
r = (v, j):  P[(v,j)][(v,s)] = 0                    (no v–v block)
```

So `P z = e_{(x,0)} = e_{x0}`.

*Case (b): `t := top(alpha) >= k` and `t > top(beta)`. Take `z = e_{(u,t)}`.* Then:

```text
r = (x, j):  P[(u,t)][(x,j)] = alpha_{j+t} = [j = 0]   (A_t = 1; j >= 1 => j+t > t)
r = (y, j):  P[(u,t)][(y,j)] = alpha_{j+t+1} ^ beta_{j+t} = 0 ^ 0
                                              (j+t+1 > top(alpha); j+t >= t > top(beta))
r = (u, j):  0                                          (no u–u block)
r = (v, j):  P[(v,j)][(u,t)] = delta_{j+t+1} = 0        (t+1 >= k+1 > k)
```

So `P z = e_{x0}` again.

*Coverage:* if `top(beta) >= top(alpha)` then `s = top(beta) = max >= k` and case (a)
applies; otherwise `top(alpha) > top(beta)` and `t = top(alpha) = max >= k`, so case (b)
applies. Finally, `im(P) = (ker P)^perp` for the symmetric `P`, so `x_0|_{ker P} = 0`; the
two h0-pair members' exponents differ by exactly `x_0` (Lemma G1: the digit `h_0` meets
only `N(a)_0 = x_0`), so their Gauss sums `W_inc` vanish on both members or on neither
(zero-ness criterion, §3 step 0) — the pair is anti or bothzero, in particular not onezero,
and (i) fails. QED.

(Note the lemma says more than EXCL needs: *no* hypothesis on `h` or on the free `delta`
digits is used, and the certificate is the explicit unit column — no elimination.)

## 3. Lemma E2 (h-forcing via the Hankel system) — PROVED-GENERAL

Assume now `top(alpha), top(beta) <= k-1` (the cube window). Notation:
`Delta e_j = delta_{2j}`, `Delta o_j = delta_{2j+1}` (`0 <= j < k`);
`Bm[j][t] = r_{j+t-(k-1)}` if `j+t >= k-1`, else 0, where `r(z) c(z) = 1 mod z^k`,
`c(z) = sum_j c_{k-j} z^j`, `c_n = delta_n` (Lemma 7 / Theorem B of
`INNER_PROMOTION_G1G2`, proved-general);
`lamu_j(a) = sum_i alpha_{i+j} x_i ^ sum_i (alpha_{i+j+1} ^ beta_{i+j}) y_i`,
`lamv_j(a) = sum_i beta_{i+j} x_i ^ sum_i alpha_{i+j+1} y_i`.

> **Lemma E2.** In the cube window, define the reduced 2L-variable exponent
> `Q_0(a) = <h_{>=1}, N(a)> + (lamu ^ De)^T Bm (lamv ^ Do)` (the Theorem-B exponent at
> `t = k` with the `h_0 x_0` term removed), a quadratic form on `F2^{2L}`, `a = (x, y)`.
> Let `gamma(d)` (`0 <= d <= 2L-2`) be the common coefficient of the monomials `x_i y_j`
> with `i + j = d` in the ANF of `Q_0` (it *is* common: `S2(a)` of `CARRIER_OPEN_AB` —
> proved general — gives: x–x and y–y coefficients vanish identically; the x–y
> coefficient of `phi ∘ lambda` depends only on `i+j` and equals `Psi(i+j)`, with
> `Psi(d) = 0` for `d >= k`; adding `<h_{>=1}, N(a)>` contributes `h_{i+j+1}` to `x_i y_j`,
> also anti-diagonal). So
>
> ```text
> gamma(d) = h_{d+1} ^ Psi(d)   (d < k),     gamma(d) = h_{d+1}   (k <= d <= L-2),
> gamma(d) = 0                  (d >= L-1,  since h digits stop at L-1 and Psi = 0 above the band).
> ```
>
> Let `C` be the L x L Hankel matrix `C[i][j] = gamma(i+j)` and
> `e_n := gamma(n-1)` for `1 <= n <= 2L-1` (so `e_n = 0` for `n >= L`). Then:
>
> **(a) [unconditional — this is EXCL's direction] if the h0-pair of `chi` is onezero,
> then `e ≡ 0`** (hence `h_{1..k} = h*_{1..k}` and `h_{>k} = 0`).
>
> **(b) [converse, conditional] if `e ≡ 0`, then the h0-pair is onezero ⟺ the linear
> part `lin(Q_0)` of `Q_0` lies in `{0, x_0}`.** At every tested depth
> `lin(Q_0) = F · x_0` exactly (the S2(b) linear-part identity — open at general `k`,
> verified `k <= 8` here and `k <= 6` in prior waves), so within all certified ranges
> `onezero ⟺ e ≡ 0`; at general `k` the converse consumes that identity.

**Proof.**

*Step 0 (zero-ness criterion; also repairs the G2 prose).* Let `f = q2 + lin + const` be a
quadratic form on `F2^n` with alternating polar matrix `P` of rank `rho`, `K = ker P`.
Splitting `F2^n = K ⊕ W` and using `B_P(k, w) = 0` for `k in K`:
`f(k + w) = [q2(k) + lin(k)] + [q2(w) + lin(w)] + const`, and `q2|_K` is *linear on K*
(`q2(k + k') = q2(k) + q2(k') + B_P(k,k') = q2(k) + q2(k')`). Hence

```text
sum_z (-1)^{f(z)} = [ sum_{k in K} (-1)^{(q2+lin)(k)} ] · ( ± 2^{rho/2} ),
```

so `f`'s Gauss sum is nonzero **iff `(q2 + lin)|_K ≡ 0`** — the quadratic part restricted
to the kernel participates. (The prose of Lemma G2 in `CARRIER_OPEN_AB` states the
criterion with `lin|_K` only; that is incorrect in general — explicit witness in §5 — but
every *computed* prior validation (`fastlib.analyze`, `cube_sweep.ok_rad`) evaluated the
full `q2 + lin` on the kernel, so all prior data conclusions stand. The only direction
consumed below is the necessary one.)

*Step 1 (the pair).* By the master reduction and Theorem B at `t = top(delta) = k`, with
the box automatic because `top(alpha), top(beta) < k` (Theorem S1, proved general):

```text
W_inc(chi) = 2^{2L-k} · G(Q_0 + h_0 x_0),      G(Q) = sum_{a in F2^{2L}} (-1)^{Q(a)}.
```

The polar of `Q_0 + h_0 x_0` is `M = [[0, C], [C^T, 0]]` (x–x and y–y blocks zero by
S2(a); the x–y block is the Hankel matrix of `gamma`), independent of `h_0`; the linear
parts of the two pair members are `lin(Q_0) + h_0 x_0` and `lin(Q_0) + (h_0 ⊕ 1) x_0`.
So by Step 0 (applied on `F2^{2L}` with kernel `K_M = ker M`), member `h_0`'s `W_inc` is
nonzero iff the functional `(q2 + lin(Q_0) + h_0 x_0)|_{K_M} ≡ 0`, and the two members'
functionals differ by exactly `x_0|_{K_M}`. Nothing about the values of `q2 + lin(Q_0)` on
`K_M` will be needed — only the comparison between the two members.

*Step 2 (the unit-vector solution — the whole point).* Suppose `e ≢ 0`, and let
`T = top(e) >= 1`. Because `gamma(d) = 0` for `d >= L-1`, we have `T <= L-1`, so
`g := e_{T-1}` is an admissible window vector (`T-1 <= L-2 < L`). Then for every row `i`:

```text
(C g)_i = sum_j gamma(i+j) g_j = gamma(i + T - 1) = e_{i+T} = [i = 0],
```

since `e_T = 1` and `e_{i+T} = 0` for `i >= 1`. So `C g = e_0`, i.e.
`e_0 in im(C) = (ker C^T)^perp`. Hence `x_0` vanishes on every `x` with `C^T x = 0`, and
therefore on all of `K_M` (pair such an `x` with `y = 0`). So the two pair members'
functionals on `K_M` — `(q2 + lin(Q_0) + h_0 x_0)|_{K_M}` and the same with `h_0 ⊕ 1` —
**coincide** (they differ by `x_0|_{K_M} = 0`). Their Gauss sums are nonzero on both
members or on neither: the pair is anti or bothzero. **Not onezero.**

*Step 3 (converse, conditional).* If `e ≡ 0` then `gamma ≡ 0`, so `C = 0` and
`K_M = F2^{2L}`; then member `h_0`'s functional is `lin(Q_0) + h_0 x_0` on the whole
space, and exactly one member's functional vanishes iff `lin(Q_0) in {0, x_0}`. This
proves (b). (At an aligned point the survivor member is `h_0 = F` and `Q ≡ const` — that
full statement is S2(c) and consumes the S2(b) linear-part identity; EXCL does not.)

*Step 4 (identification of `e ≡ 0`).* `e ≡ 0` reads: `gamma(d) = 0` for all
`0 <= d <= 2L-2`. For `d < k`: `h_{d+1} = Psi(d)`, i.e. `h_{1..k} = h*_{1..k}` (S2(b)'s
closed form has `h*_p = Psi(p-1)` for `1 <= p <= k`). For `k <= d <= L-2`: `h_{d+1} = 0`,
i.e. `h_p = 0` for `k+1 <= p <= L-1`. For `d >= L-1`: automatic. And `h_0` never enters.
Together with the cube window (hypothesis), `chi` has the quadratic-cube form. QED.

## 4. Theorem EXCL and the promotion

> **Theorem EXCL (general k).** For every `k >= 1`, every `L >= k+2`, every
> `chi in S_k`: if the h0-pair of `chi` is onezero (in either phrasing: pair-level, or the
> operative `e_{x0} notin rowspace(P_chi)`), then `chi` has the quadratic-cube form.
> Conversely, every quadratic-cube-form character satisfies the operative x0-kernel
> condition at all certified depths (k <= 8 here; general k conditional on the S2(b)
> linear-part identity) — so within certified ranges EXCL is an equivalence, and its
> exclusion direction is unconditional at all k.

**Proof.** If `max(top(alpha), top(beta)) >= k`, Lemma E1 rules out onezero. Otherwise the
cube window holds and Lemma E2(a) gives onezero ⟹ `e ≡ 0`, which is exactly the
quadratic-cube h-condition (Step 4). QED.

**Dependency audit (what the proof consumes).** Every input is proved-general in the
campaign corpus, and each was re-anchored exactly this session:

1. *Digit formulas of `nu` / polar block entries* — re-derived here from
   `N, X, Y` (including the doubled-`q y v` cancellation in `Y`), cross-checked three
   ways at every tested character: block table vs. literal-ANF construction
   (identical), ANF vs. carryless pointwise evaluation of `nu` (identical), and the
   whole polar machinery vs. **measured spectra**: zero-pattern and magnitude
   `|W_inc| = 2^{4L-rho/2}` at L4 full strata (14 336 characters, `k >= 1`), L5 full
   (253 952), L6 137 154 of 150 000 sampled — 0 mismatches (§6, `measured`).
2. *Master reduction* `W_inc = sum_a (-1)^{<h,N(a)>} S(delta, lambda(a))` — proved in a
   prior wave; validated there against the measured L4 spectrum on all 16 384 characters;
   consumed as stated.
3. *Theorem B + Lemma 7* (the `(u,v)`-Gauss summation, box, `2^{2L-k}`, anti-triangular
   `Bm`, inverse series `r`) — proved-general (`INNER_PROMOTION_G1G2`), certificates there;
   re-exercised here through the 2L form (§6, `part2`).
4. *S1 box automaticity* for `top(alpha), top(beta) < k` — proved-general
   (`CARRIER_OPEN_AB`).
5. *S2(a)*: the quadratic part of `phi ∘ lambda` is x–y-Hankel with anti-diagonal values
   `Psi(i+j)`, `Psi(d) = 0` for `d >= k`; x–x, y–y vanish — proved-general (same note,
   §4.2(a)); re-verified numerically at every tested cube point (`part2_hankel`,
   `part2_band` checks).
6. *G1* (h0 enters only as `x_0`) — one line from `N_0 = x_0`; re-verified structurally
   (P is h0-independent; `selfcheck_h0flip`).
7. *Step 0's Gauss criterion* — elementary; the corrected form is proved here (§3 Step 0).

**What the proof does NOT consume:** the S2(b) *linear-part* identity (open at general k),
the CUBE identity, the master identity at non-forced points (Theorem ALLK-E is not used at
all — EXCL never touches the non-forced-point obstruction zone), Lemma RED, and CA.

### 4.1 Promotion: Theorem OC-k at k = 1, 2 is now unconditional

`CARRIER_ALLK` §3.3 stated: *Theorem OC-k (k = 1, 2; all L >= 4; all even centers) — if
EXCL(k) then `Z_k(c) = 2^{14L-3k} c_k` and `T_k(c) = 2^{5L-k+5} c_k`.* With Theorem EXCL
the hypothesis is discharged (at all k, a fortiori at 1, 2), and every other input of that
chain (A1, A2, S1, Theorem B, Lemma RED — proved-general; S2(b)(c) and CUBE at k = 1, 2 —
exactly certified identities at those two depths in `oc_cube12`/prior waves) is in place.
Therefore:

> **Theorem OC-k, k = 1, 2 — now PROVED-GENERAL in L.** For every `L >= 4`, every even
> center `c`: `Z_k(c) = 2^{14L-3k} c_k` and `T_k(c) = 2^{5L-k+5} c_k`, `k = 1, 2`.

(The k = 1, 2-specific pieces remain exact finite-depth certificates — that is their
correct status for a theorem stated at k = 1, 2; the L-uniformity, which was the open
part, is now unconditional.)

### 4.2 Corollaries and non-corollaries (honest)

- **Onezero ⟹ `rho = 2k` (half of CA), conditional.** onezero ⟹ cube form (EXCL); at a
  cube form point, if S2(b)'s linear-part identity holds then `Q_0` is affine, the
  survivor member has `|W_inc| = 2^{2L-k} · 2^{2L} = 2^{4L-k}`, and G2 (4L form) forces
  `rho = 2k`. Without S2(b)-linear the value argument breaks; the rank law is instead
  certified directly (k = 3..6 exhaustive, k = 7 sampled, prior `cube_sweep`; re-certified
  here through the excl sections' rank data only insofar as recorded). CA's converse
  (`rho = 2k` ⟹ onezero) remains open.
- **EXCL does not close Open C at general k.** The remaining identities are exactly as in
  `CARRIER_ALLK` §3.4: S2(b)'s linear-part identity and CUBE(k). EXCL was one of the three;
  the other two are untouched (and the Bézout-series obstruction applies to *them*, not to
  EXCL — see the Headline).
- **Boundary stratum.** The proof of E1/E2 nowhere uses `k <= L-2` (E1 needs
  `top(alpha), top(beta) <= L-2`, true in the group; E2 needs `k <= L-1` so that
  `gamma(d) = 0` for `d >= L-1`). So EXCL also holds at the boundary stratum `k = L-1`;
  validated there (§6: `excl 3 4`, `excl 4 5`, `excl 5 6`). This does not affect the
  boundary *sign* phenomenon of `CARRIER_OPEN_AB` §4.5 (that is a CUBE-side failure).
- **Udeg scope.** `S_k` inside `Udeg` restricts `top(h) <= L-2`, `top(alpha), top(beta) <=
  L-3`. The theorem is proved and validated on the **full group stratum** (a superset), so
  it holds a fortiori on `Udeg` strata.

## 5. Hostile self-critique, defects found, and the G2 correction

1. **CORRECTION TO PRIOR PROSE (`CARRIER_OPEN_AB`, Lemma G2 and the proof sketch of
   A1.4).** The stated criterion "`sum = 0` iff `lin|_K != 0`" omits `q2|_K`, which is
   linear on `K` and need not vanish. Explicit witness (exact, reproducible in seconds):
   `L = 4, k = 1, h = q^2, alpha = q, beta = 0, delta = q` — here `W_inc = 2^{14} != 0`
   (measured `pyl4.pkl` AND brute-force 2^16-point summation of the exponent agree),
   while `lin|_K != 0` (e.g. kernel vectors with `u_0 = 1`); the resolution is
   `q2|_K = lin|_K != 0`, so `(q2 + lin)|_K ≡ 0`. Consequences: (a) A1.4's *necessary*
   direction (onezero ⟹ `x_0` nonconstant on K) is proved-general and is all that EXCL
   consumes; (b) A1.4's *iff* held at every tested character (full L4 spectrum: 0
   mismatches; sampled L5/L6), so no prior data conclusion is affected — the prior
   censuses classified pairs from measured spectra / the full criterion, not from the
   flawed prose; (c) the iff's converse (`x_0`-condition ⟹ onezero) additionally needs
   `(q2 + lin)|_K in {0, x_0|_K}`, which held at every tested point but is proved here
   only in the aligned case (E2 Step 3). Ledger entry: the iff is **PROVED-FINITE
   (L4 full, L5/L6 sampled), necessary direction PROVED-GENERAL**.
2. **Bugs found and fixed in this session's own code** (each caught by disagreement with
   an independent path, fixed, re-run from scratch):
   (a) `twoL_anf` initially paired `lamu_j` with `lamv_j` (same index) instead of
   `lamv_t` — caught by hand-computation disagreement at `k = 2, L = 4`,
   `alpha = 1, beta = 2`;
   (b) the session's first e-sequence subtracted `h_n` although `gamma` already contains
   the h digits (double-subtraction) — caught by spurious `part2_equiv` violations;
   (c) `|=` instead of `^=` in the 2L linear-part accumulation — caught by the bonus
   S2(b) linear-part check at `k = 1`;
   (d) the first measured-section criterion used `lin in rowspace(P)` — the exact error
   class of the G2 prose — caught immediately by 964 L4 mismatches against measured
   data, root-caused to the missing `q2|_K`, and re-run with the full criterion (0
   mismatches).
   An intermediate buggy `parts` directory was discarded; all saved part JSONs come from
   the final code (verified by the double run).
3. **Residual risks.** (a) The proof consumes Theorem B, S1, S2(a), and the master
   reduction as black boxes from prior waves; a defect there would propagate — mitigated
   by this session's independent re-anchoring of the digit formulas against measured
   spectra (three-way checks above) and by prior cross-validations. (b) The `part2`
   battery is exhaustive over cube points for `k <= 5` and sampled beyond (documented
   seeds); the `excl` battery is exhaustive over the full group strata at
   `{1,2} x {4..7} u {3} x {4..7} u {4} x {5..7} u {5} x {6,7}` (36 829 184 characters;
   the `k = L-1` members of these products are the boundary strata) and sampled at
   `k = 6..30` — the theorem itself is proved for
   all k, so sampling only guards against transcription slips between proof and code.
   (c) All arithmetic is Python-int exact; no compiled binaries were used, so the prior
   `-O3` census caveat does not apply; determinism was verified by full double runs.
4. **What would falsify this note.** A single character in the validated ranges with
   `x_0` nonconstant on `ker P_chi` but not of quadratic-cube form (violates Lemma E1 or
   E2 — reproducible via `run_section.py excl K L`); a measured zero-pattern or magnitude
   mismatch (`run_section.py measured`); a non-Hankel or above-band x–y coefficient at a
   cube point (`run_section.py part2 K`); a non-reproducible double run.

## 6. Validation summary (this session; all exact, all double-run)

Script: `~/scratch/excl/run_section.py` (+ `excl_core.py`), driver `driver.sh`, results in
`~/scratch/excl/parts/run1|run2/`, logs `driver1.log`, `driver2.log`. Seeded RNG
(documented per section); no floats; no compiled code.

| Check | Scope | Result |
|---|---|---|
| `selfcheck` (structural) | block P == literal-ANF P; ANF eval == carryless `nu` eval; h0-flip invariance of P and of the x0-kernel condition; k = 1..8, L in {k+2, k+3}, 300 chars each | 0 bad in 4 800 structural + 38 400 pointwise + 4 800 flip comparisons |
| `measured` (anchor) | corrected zero-pattern `(q2+lin)|_K == 0` and magnitude `2^{4L-rho/2}` vs measured inc spectra: L4 full (14 336 chars), L5 full (253 952), L6 137 154 (of 150 000 sampled; top ≥ 1) | 0 bad in 405 442 comparisons |
| `a14` | iff (x0-kernel cond ⟺ true pair-onezero) + totals agree: L4 full, L5 120k, L6 60k sampled | 0 mismatches in 185 148 comparisons; x̃-total == onezero-total (1 123) |
| `part2` (Lemma E2 machinery) | cube points exhaustive k <= 5 (2+8+...+32 768 = 37 352 pts; k=1,2 at L=3,4; k=3..5 at L=k+2), sampled 20k/8k/4k at k = 6/7/8; h exhaustive where L <= 6 (131 072 + 8 192 tests at k <= 4), 8 random h per point at k >= 5: Hankel consistency; `Psi` closed form == ANF anti-diagonals; band vanishing; `onezero^{4L} == onezero^{2L} == (e ≡ 0)`; unit-vector solution `g = e_{T-1}`; bonus S2(b) linear-part check at aligned points | 0 bad in 69 448 cube points / 657 952 h-tests (incl. the bonus linear-part identity through k = 8) |
| `excl` (Theorem EXCL, operative form) | full group strata, all `h` (incl. `h_0`), exhaustive: k=1: L=4,5,6,7; k=2: L=4,5,6,7; k=3: L=4(boundary),5,6,7; k=4: L=5(boundary),6,7; k=5: L=6(boundary),7 — 36 829 184 characters | 0 violations; `onezero == quadcube` at every character (160 320 each); onezero-count invariant `2^{3k+1}` exact at every (k, L); Part I unit-column certificate verified on all 245 856 max-top ≥ k (A,B,dl); sampled true pair-onezero (corrected criterion) on 610 strata points, 0 bad |
| `random` | k = 6..16 (400k chars each: L = k+2, k+3), k = 17, 18 (200k), k = 20/24/30 (80k/40k/20k) — 4 940 000 characters | 0 violations; Part I certificates on 4 167 108 sampled max-top ≥ k (A,B,dl) |
| determinism | entire battery run twice (run1, run2, independent processes, same seeds); all 44 part JSONs diffed modulo `seconds` | identical (`double_run_match = true`) |

Grand totals: **41 769 184 characters** checked against EXCL (36 829 184 exhaustive
full-strata + 4 940 000 random), 4 412 964 Part I unit-column certificates, 405 442
measured-spectrum anchors, 185 148 iff-comparisons, 657 952 reduced-form h-tests —
**0 mismatches anywhere**; combined `violations` list empty; `all_exact_checks_pass = true`.

## 7. Ledger

- **PROVED-GENERAL (new here).** Lemma E1 (top exclusion, explicit unit columns; no
  hypotheses beyond `top(delta) = k`). Lemma E2(a) (h-forcing; cube window; consumes
  Theorem B, S1, S2(a), corrected Gauss criterion). Theorem EXCL (onezero ⟹
  quadratic-cube form) — all `k >= 1`, all `L >= k+2` (and the boundary `k = L-1`). The
  corrected Gauss zero-criterion (`(q2+lin)|_K ≡ 0`), with witness against the G2 prose.
  Theorem OC-k at k = 1, 2 unconditional (§4.1).
- **PROVED-FINITE (exact certificates).** All validated ranges of §6 (exhaustive strata
  as listed; sampled beyond, seeds documented). A1.4's iff at L4 full / L5, L6 sampled.
  Bonus S2(b) linear-part verification at aligned points k <= 8 within the part2 battery.
- **OPEN (unchanged).** S2(b)'s linear-part identity at general k; CUBE(k) at general k;
  CA's converse (`rho = 2k` ⟹ onezero); the boundary sign at `k = L-1`; Open B.
  Consequently Open C at general `(k, L)` remains open, now reduced to TWO identities
  (S2(b)-linear, CUBE) — EXCL removed from the list.
- **RETRACTED / CORRECTED.** The G2/A1.4 prose criterion `lin|_K` (corrected to
  `(q2 + lin)|_K`; witness recorded; prior data conclusions unaffected because the
  computations used the full criterion).

## 8. Artifacts

`~/scratch/excl/`: `excl_core.py` (exact core: polar matrices via two independent
constructions, carryless pointwise anchor, corrected Gauss criterion, h* closed form, 2L
Theorem-B form, Hankel diagnostics), `run_section.py` (section runner), `driver.sh`,
`driver1.log`, `driver2.log`, `parts/run1/*.json`, `parts/run2/*.json` (double run).
Reused read-only: `~/scratch/carrier_allk/` (prior builders and tests),
`~/scratch/agent_carrier_general/` + `~/scratch/carrier_open_cd/` (measured spectra,
packing).
