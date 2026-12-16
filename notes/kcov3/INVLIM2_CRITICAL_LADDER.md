# invlim(2): valuation-critical ladder and exact candidate

Date: 2026-12-16. Status: exact finite evidence plus a sharp proof target. This is not yet an inverse-limit theorem.

Artifacts:

- compressed exact rows: `results/invlim2_qcompressed.json`
- hostile finite audit: `results/invlim2_critical_ladder.json`
- generators: `experiments/invlim2_qcompressed_verify.py`, `experiments/verify_invlim2_critical_ladder.py`

## 1. Exact finite evidence

Native q-pair compression reduces the exact Gram-state dimension at q-length `L` to `4L-2`. The implementation uses exact signed 128-bit Walsh-Hadamard transforms and exhaustive reduced witnesses. Rows through q-length 5 reproduce the independently computed flattened-t rows exactly; q-lengths 6 and 7 are new exact rows.

| q-length L | acceptance |
|---:|---:|
| 2 | `155/256 = 0.60546875` |
| 3 | `17475/32768 = 0.533294677734375` |
| 4 | `2086499/4194304 = 0.49746012687683105` |
| 5 | `257464035/536870912 = 0.47956413589417934` |
| 6 | `32340596963/68719476736 = 0.47061762544035446` |
| 7 | `4100250099939/8796093022208 = 0.466144467729805` |

## 2. Critical-ladder law

Let `A_{v,L}` be acceptance at q-length `L` conditional on finite valuation stratum `v_q(H)=v`, with the usual finite-boundary collapse at `v=L`. Every available transition `L -> L+1` through q-length 7 satisfies exactly:

```text
v=0:
A_{0,L}-A_{0,L+1} = (2^(4L)-1) / 2^(5L+1)

v>=1:
A_{v,L}-A_{v,L+1}
  = [ ((8^v-1)/7) 2^(4L-4v+3) - 1 ] / 2^(5L+v+1).
```

The hostile artifact checks 25 exact transition rows. This includes valuations 4,5,6 at q-length 7, so the law is not merely fitted to the low strata used to discover it.

The coefficient sequence is

```text
a_v = (8^v-1)/7 = 1,9,73,585,...,
a_v = 8a_{v-1}+1.
```

Equivalently, the leading critical mass at fixed valuation `v` decays as `2^-L`, while the subtracted top-boundary term decays as `32^-L`.

## 3. Collapsed birth recurrence

Let `B_v=A_{v,v}` denote acceptance at the first precision where valuation `v` is visible. At that finite boundary the stratum is a collapsed tail cylinder, not a pure inverse-limit valuation stratum. Nevertheless every available exact row satisfies

```text
B_{v+1} = B_v - d(v,v),
```

where `d(v,L)` is the critical law above. The artifact checks this exactly for `v=2,...,6` using rows through q-length 7.

This boundary collapsing is the main indexing subtlety. A proof must state and prove the finite-cylinder equivalence rather than silently treating `A_{v,v}` as a pure valuation stratum.

## 4. Exact telescoping consequence

If the critical ladder and birth recurrence hold for every precision, then each stratum telescopes exactly. The resulting inverse-limit candidates include

```text
A_0 = 16/31
A_1 = 95/248
A_2 = 6791/15872
A_3 = 441287/1015808
A_4 = 28296647/65011712
```

and the deep nonzero strata approach approximately `0.43537415` from below.

Using exact valuation masses

```text
P(v_q(H)=0)=1/2,
P(v_q(H)=v)=2^-(v+1)   (v>=1)
```

and summing the resulting geometric series gives the sharp total candidate

```text
invlim(2) = 9088/19685
          = 0.4616713233426467...
```

The separation from the large-m relaxation floor is

```text
9088/19685 - 9/20 = 919/78740
                  = 0.0116713233426467...
```

Thus, if the ladder is proved, fixed `m=2` does **not** attain the large-m floor `9/20`. There is no contradiction: the proved joint Fourier mixing theorem concerns `m -> infinity`, not fixed `m=2`.

## 5. Proof obligations

To upgrade the candidate to a theorem, prove all of the following with inverse-limit cylinder compatibility:

1. **Critical-ladder lemma.** For every `L` and `v`, the finite precision-drop probability equals the displayed law.
2. **Collapsed-birth lemma.** For every `v`, `B_{v+1}=B_v-d(v,v)` under the exact finite-boundary definition of `B`.
3. **Valuation weights.** The inverse-limit valuation masses of `H` are exactly geometric as stated.
4. **Countable additivity / cylinder compatibility.** The finite-precision telescoping sums converge to inverse-limit acceptance stratum by stratum, with no mass hidden in `H=0` or infinite-valuation boundary cases.

The first two are the hard finite-automaton/quadratic-lifting part. The last two look routine but must be written explicitly.

## 6. Unit stratum reduction to completed-norm boundary statistics

The completion identity gives a stronger reduction in the unit stratum. Since `H` is invertible,

```text
accept  <=>  W := H D + N(y) in N(A).
```

This is not heuristic. The exact compressed-state audit reports zero unit-completion mismatch at transitions `3->4` and `4->5`.

At a transition `L -> L+1`, all unit critical mass observed exactly satisfies

```text
v_q(W)=L-1     and     [q^L]W=1.
```

Moreover the exact finite audit supports two rigid distribution laws for the unit-H stratum:

```text
P(v_q(W)=v) = 2^-(v+1),

P([q^(v+1)]W=1 | v_q(W)=v)
  = 1/2 - 2^-(4v+5).
```

If these laws are proved with cylinder compatibility, the unit critical ladder follows immediately:

```text
P(critical at L | unit H)
  = 2^-L [1/2 - 2^-(4(L-1)+5)]
  = 2^-(L+1) - 2^-(5L+1)
  = (2^(4L)-1)/2^(5L+1).
```

Thus the unit half of the finite-automaton problem is reduced to proving valuation geometricity and the critical-bit deficit of the single completed scalar `W`. This is substantially smaller than analyzing the full witness set.


The frontier has sharpened further. Exact enumeration through output precision 6 validates
the stronger fixed-H identity

```text
law(W mod q^L | H=h) = law(X1+...+X5 mod q^L)
```

for every exact unit `h`, where the `X_i` are independent norm draws. Independently,
Theorem X5 in `INVLIM2_XOR5_NORM_LAW.md` proves that this xor-five law has exactly the
valuation mass and critical-bit deficit displayed above. Thus the unit half no longer
requires separate geometricity and factor-16 recurrence proofs; it requires exactly the
fixed-H distribution identity plus cylinder compatibility. Exact-y invariance is a
falsified shortcut. The fixed-`(a1,a2)` route is instead a live positive lead after a
multiplication-convention erratum: exhaustive q-length-2 fixed-`a` fibers and representative
q-length-3 fibers match xor-five. Polar completion gives a precise scaled-norm convolution
mechanism in the nondegenerate case, but the general theorem remains unproved.

## 7. Proof lead: degenerate polar lifting

The likely mechanism behind the ladder is high-digit lifting. At the transition from output precision `L` to `L+1`, a witness modulo the lower precision is perturbed in its two new high digits. The quadratic perturbation term is beyond precision, so the new output bit is an affine linear equation in those two digits. Consequently a lower witness lifts whenever the corresponding linear coefficient vector is nonzero. Critical obstructions can occur only when that polar-linear coefficient vector degenerates and the obstruction bit is one.

This is now a proved local algebra lemma, validated in `results/invlim2_polar_lifting.json`. In q-pair coordinates,

```text
B_N(z,e)=q(x_z e1+e0 z1).
```

Perturbing a witness by `q^(L-1)e` changes the residual by

```text
q^L[H(xe1+e0z1)+(Ae1+e0B)] + q^(2(L-1))H N(e)  (mod q^(L+1)).
```

For `L>=3` the final quadratic term vanishes. Thus the linear coefficient vector is exactly

```text
(H z1+B, H x+A),
```

and critical obstructions require its degeneracy. The remaining ladder problem is therefore a finite-automaton count of degenerate polar witnesses, not a search for the lifting mechanism itself. The coefficient family `(8^v-1)/7` is a candidate count of valuation-dependent degeneracy patterns, but that count is not yet proved.

Exact transition analysis in `results/invlim2_critical_states.json` strengthens this reduction. The first implementation audit at `5->6` exposed only a witness-count array-cap bug; after correction, all rows pass:

1. At transitions `3->4`, `4->5`, and `5->6`, the polar lifting rule has zero mismatched weight.
2. Every critical state has all lower witnesses degenerate with obstruction bit one.
3. No critical state has a nondegenerate witness or a zero-obstruction witness.
4. For every nonzero valuation `v_q(H)>=1`, critical mass is exactly concentrated in even `(A,B)`. This follows the constant-bit degeneracy mechanism: when `H` is divisible by `q`, the coefficients reduce modulo `q` to `(B_0,A_0)`.
5. Critical witness counts are powers of two. For exact nonzero valuation `v`, the observed count at transition `L->L+1` is `2^(L+v-2)` through the audited range.
6. Transition `2->3` correctly fails the linear-rule control because the quadratic perturbation term remains in precision.

These are exact finite mechanism facts, but not yet the global automaton.

A further structural explanation of the witness-count law is valuation stripping. In a depth-`v` stratum, the first `v` output digits impose divisibility conditions on the constant term but do not constrain the witness digits. Thus only about `L-v` scalar output digits constrain the `2(L-1)` witness coordinates, leaving free dimension

```text
2(L-1) - (L-v) = L+v-2.
```

This exactly matches the observed critical witness count `2^(L+v-2)`. Making this dimension argument rigorous requires proving triangular/full-rank solvability of the stripped finite system and handling the extra high witness digits that appear after division by `q`. It is now part of the finite-automaton proof target.

## 8. Hostile boundary

- This is exact finite computation, not Monte Carlo.
- The recurrence is validated only through q-length 7; no universal proof is claimed yet.
- The candidate `9088/19685` is a proof target, not a proved constant.
- The earlier sharp conjecture `invlim(2)=9/20` is now contradicted by the precise finite pattern and should be retired unless the ladder fails at a larger precision.
- The result remains in the uniform-bit rank-one independent-covariance model. No key recovery, plaintext recovery, deployed-scheme attack, or finite-parameter security-loss estimate is claimed.
