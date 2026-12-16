# Nonunit fixed-`a` reduction and valuation-shifted spectrum

Date: 2026-12-16. Branch: `research/kcov-iv-invariance-20261216`.
Artifact: `results/nonunit_scaled_spectrum.json` (`all_pass: true`).

Status: proved distribution-side reduction for completed `W`. This is not yet an
acceptance or critical-ladder theorem for nonunit `H`.

## 1. Completion applies throughout the nonunit stratum

Let `C_i=N(a_i)` and `H=1+C1+C2` have exact valuation `v>=1`. Looking at constant bits,
exactly one of `C1,C2` is even. Therefore at least one completion coefficient `1+C_i`
is a unit. Relabeling if necessary, put `c=1+C2`. The same completion identity as in the
nondegenerate fixed-`a` proof gives independent uniform `z1,z2` such that

```text
W = H X1 + H X2 + H X3 + c N(z1) + (H/c)N(z2).
```

No unit-scaled convolution theorem can remove `H`, because `H` is nonunit. Instead the
valuation shift is the essential structure.

## 2. Valuation-shifted magnitude theorem

For a nonzero character `r` of height `h`, multiplication by a scalar of exact valuation
`v` shifts character height down by `v` under transpose multiplication. If `h<v`, the
shifted character is zero and the corresponding norm factor is one. If `h=v`, it is a
nonzero height-zero character, where the norm Fourier coefficient is zero. If `h>v`, it
has positive height `h-v`.

Consequently the completed five-term law has magnitude spectrum

```text
|hat W(r)| =
  0              if h=0,
  2^-h           if 1 <= h < v,
  0              if h = v,
  2^-(5h-4v)     if h > v.
```

The four `H`-type factors contribute the `4(h-v)` part of the final exponent; the single
unit-scaled factor contributes `h`. Their signs are not controlled by this magnitude
theorem, but signs do not affect the displayed modulus.

Exact convolution audits at q-lengths 3 and 4 validate the law for every available
nonunit `H` and unit `c`. A mutated law omitting the forbidden height `h=v` fails, so
the zero stratum is load-bearing.

## 3. Interpretation

The forbidden character height `h=v` is a rigid valuation-dependent filtration. This is
a plausible source of the recurrence coefficient family

```text
(8^v-1)/7 = 1,9,73,...
```

appearing in the exact nonunit critical ladder, but no such consequence is yet proved.

## 4. Essential boundary

For nonunit `H`, acceptance is **not** equivalent to unrestricted norm membership of
`W`. The completion identity still gives

```text
N(Hz+y)+W=H F(z),
```

but `Hz+y` is constrained to the proper affine submodule `y+H A`. Thus acceptance is a
restricted-image quadratic lifting problem. The magnitude theorem characterizes only the
completed scalar distribution. It does not prove the nonunit critical-ladder rows, the
collapsed-birth recurrence, valuation-only exact-H dependence, or the total candidate
`invlim(2)=9088/19685`.

## 5. Exact classification evidence

`results/nonunit_completion_classification.json` strengthens the finite picture. At
q-lengths 4 and 5 the full completed scaled-convolution distribution depends only on

```text
(v_q(H), [q]c),
```

not on the unit part of `H` or any higher digits of `c`. Thus there are exactly two
distribution classes per valuation, indexed by the q-degree-one bit of the completion
unit. A naive sign law in which the four H-type signs cancel independently fails for the
nontrivial q-bit class, so the signed Fourier correlations are part of the remaining
proof problem. This classification is exact finite evidence, not yet a theorem.
