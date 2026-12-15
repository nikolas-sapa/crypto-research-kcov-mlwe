# Hard-core rho-invariance: reduced finite proof target and evidence

> **2026-12-16 status: solved as a finite image invariant, superseded as the final proof route.**
> `UNIT_INPUT_SCALING_IDENTITY.md` proves both Conjecture MS and Conjecture VS by the exact
> identity `F_rho(u)=rho^-1F_1(rho u)`. This finite invariant alone does not prove the
> inverse-limit acceptance theorem because the target measure is correlated; the completed
> acceptance proof is `INVERSE_LIMIT_INVARIANCE_PROOF.md`. The text below is retained as the
> research record of the pre-solution reduction and dead ends.

Date: 2026-12-16. Branch: `research/kcov-iv-invariance-20261216`.
Artifacts: `results/rho_invariance_verification.json`,
`results/rho_mechanism_verification.json`.

## Exact problem

For `u=(u0,u1)` in `(F2[q]/q^K)^2`, fixed `b=(b0,b1)`, and a unit `rho`, consider the
hard-core image

```text
I_rho(b,K) = { rho Q(u) + q(b1 u0 + b0 u1) mod q^K : u }.
```

The inverse-limit scaling step reduces to the following finite statement.

**Conjecture MS (input-multiset valuation invariance, stronger).** For every `K`, every
`b`, and every unit `rho`, the multiset of output valuations as `u` ranges over all inputs
is independent of `rho`. This is false pointwise but passes exhaustively at `K=3,4`.

**Conjecture VS (valuation-signature invariance).** For every `K`, every `b`, and every
unit `rho`, the vector

```text
vstrat(I_rho(b,K)) = ( #{x in I : v(x)=j} : j=0..K )
```

is independent of `rho`.

Exact evidence:

- all units and all `b` at `K=3,4`: pass;
- representatives of the primitive/stripping classes at `K=5,6`: pass;
- all unit-pair symmetric differences are valuation-balanced at `K=3,4`;
- exact weighted true-target hit counts are identical for every unit at quotient precision
  `L=3,4,5` and stripping depths `s=2,3,4` tested.

## Why this is sufficient

The deep noise quotient is not uniform. The positive replacement property is narrower and
exactly supported: conditional on a fixed valuation, its nonzero truncated residues are
uniformly weighted inside that valuation cylinder (`L=3,4,5` exact). This is the finite
shadow of Theorem U plus critical-bit balance. Therefore rho-independence of the image
valuation signature suffices for rho-independence of hard-core acceptance; no full uniform
target law is needed.

## Finite signature structure

At `K=4`, representative signatures for `rho=1` show a recursive valuation classification:

```text
b0 odd                                      -> (5,0,2,1,0)
b0 even, b1 odd                             -> (4,3,0,1,0)
b0,b1 divisible by q but next layer b0' odd -> (4,2,2,0,0)
b0',b1' layer primitive in the other order  -> (4,2,1,1,0)
deeper layers merge into the same stable form
```

This is evidence for a finite automaton/lifting recurrence over the digits of `b`, not a
completed recurrence proof.

## Dead ends and negative controls

1. **Image equality is false.** For fixed nonzero `b`, images for distinct units differ.
   The invariance is distribution/cardinality-level, not instance-wise.
2. **Linear equivalence of `rho Q` and `Q` is false for bit1-one units.** Exhaustive matrix
   search at `K=2,3` finds no invertible linear equivalence for `rho=3` or `rho=7`. Any
   proof must use nonlinear/image-level lifting or representation counts.
3. **Uniform target replacement is false.** Deep quotient fixed-prefix cylinders remain
   biased; cylinder uniformity is only conditional on valuation.
4. **Fiber equipotence is false.** Representation fibers inside a fixed output valuation
   stratum can have different sizes for nonzero `b`; proof must use aggregate counts or a
   permutation, not constant fibers.
5. **Small-precision implementation control.** The first C probe incorrectly used `ctz(0)`
   and included the finite zero boundary incorrectly; corrected artifacts exclude zero before
   valuation. That inflated-hit artifact is invalidated and superseded.

## Proof search directions

Promising:

- coefficientwise triangular lifting/counting of representation trees;
- induction on `r=v(rho+1)` and precision: modulo `q^r` the hard-core map agrees with the
  `rho=1` polarization form, while deeper strata require a stripping recurrence;
- constructing a measure-preserving triangular input permutation realizing the stronger
  multiset invariant;
- a finite automaton over the stripping digits of `b`;
- quadratic Gauss-sum/representation-count orthogonality over `F2[q]/q^K`, adapted to the
  characteristic-two square/cross structure.

Not sufficient:

- pointwise scaling bijections at fixed `(b,g)`;
- cardinality equality of images alone;
- uniform-target arguments.

## Boundary

This note does not claim the inverse-limit constants. It records a sharp finite conjecture
with exact evidence and the reason it is sufficient. No key recovery, plaintext recovery,
deployed/standardized scheme impact, or contradiction of BJTW is implied.
