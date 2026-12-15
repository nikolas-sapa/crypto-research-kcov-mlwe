# Exact Fourier spectrum of the truncated norm distribution

Date: 2026-12-16. Branch: `research/kcov-iv-invariance-20261216`.
Artifact: `results/norm_fourier_spectrum.json` (`all_pass: true`).
Hostile memo: `NORM_FOURIER_SPECTRUM_HOSTILE_VERIFICATION.md`.

## Theorem FS

Let `X=Q(a)` be an inverse-limit norm draw, projected to `B_K=F2[q]/(q^K)`. For a nonzero
additive character index `c`, let `h` be its highest nonzero bit position. Then

```text
Phi(c)=E[(-1)^{<c,X>}] = 0                         if h=0,
Phi(c)=(-1)^{c_(h-1)} 2^-h                        if h>=1.
```

In particular every nontrivial magnitude is a power of two and the maximum is `1/2`.

## Proof

By Theorem U, a nonzero norm draw with valuation `j` has the form

```text
X=q^j(1+q^2U),
```

where the digits of `U` are jointly uniform. Its valuation law is `P(j)=2^{-(j+1)}`.
Project to finite precision and fix a nonzero character whose highest bit is `h`.

If `j <= h-2`, position `h` is one of the uniform high digits. Conditional on all other
digits, xor-ing that digit flips the character value, so the conditional character
expectation in every such stratum is zero.

Only `j>=h-1` remains:

- `j=h-1`: position `h` is the forced critical bit zero, while position `h-1` is the
  leading one. The character value is therefore constantly `(-1)^{c_(h-1)}` in the
  stratum.
- `j=h`: position `h` is the leading one, so the character value is constantly `-1`.
- `j>h`: all positions supported by `c` are zero, so the character value is `+1`.

The latter two contributions have equal total mass and cancel:

```text
-P(j=h)+P(j>h) = -2^{-(h+1)} + 2^{-(h+1)} = 0.
```

Thus only the critical stratum remains:

```text
Phi(c)=(-1)^{c_(h-1)} P(j=h-1)=(-1)^{c_(h-1)}2^-h.
```

For `h=0` the nonzero character is `c=1`. The `j=0` stratum contributes `-1/2` and all
deeper strata contribute `+1/2`, so `Phi(1)=0`. Finite-precision projections inherit the
same formula because the finite truncated norm draw is the exact reduction of the
inverse-limit draw. ∎

## Exact verification and negative control

Exhaustive integer enumeration at `K=2,...,7` checks every nonzero character against the
law, with zero failures. The wrong no-cross form `a0^2+q a1^2` deviates at every tested
precision, so the control can fail.

## Mixing corollary

Let `X_1,...,X_m` be independent norm draws and let `S_m` be their xor. At precision `K`,

```text
E[chi_c(S_m)] = Phi(c)^m.
```

Since exactly `2^h` nonzero characters have highest bit `h`,

```text
sum_{c != 0} |Phi(c)|^m
 < sum_{h>=1} 2^h 2^{-mh}
 = 1/(2^(m-1)-1).
```

Fourier inversion therefore gives the precision-independent total-variation bound

```text
TV(S_m, uniform) <= 1/[2(2^(m-1)-1)].
```

This is strong exponential xor-mixing for fixed `m>=3` and a nontrivial structural bound
at `m=2`. It does not by itself prove invlim(2), because acceptance depends on the joint
law of `(H,y,D)`, not on the marginal of `H` alone.

## Boundary

Uniform-bit rank-one model only. No inverse-limit acceptance constant beyond the already
proved `m=1` theorem is claimed here. No key recovery, plaintext recovery, deployed or
standardized scheme impact, or contradiction of BJTW is implied.
