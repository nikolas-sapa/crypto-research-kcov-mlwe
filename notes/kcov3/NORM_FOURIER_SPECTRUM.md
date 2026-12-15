# Exact Fourier spectrum of the truncated norm distribution: sharp conjecture

Date: 2026-12-16. Branch: `research/kcov-iv-invariance-20261216`.
Artifact: `results/norm_fourier_spectrum.json` (`all_pass: true`).

## Finite statement

Let `B_K=F2[q]/(q^K)` and let `X=Q(a0,a1)=a0^2+q a0a1+q a1^2` be the pushforward norm
draw for uniform `(a0,a1)`. Additive characters of `B_K` are indexed by `c in B_K`:

```text
chi_c(x)=(-1)^{<c,x>}
```

where `<c,x>` is the xor-dot product of coefficient bitvectors. Define the normalized
Fourier coefficient

```text
Phi_K(c)=E[chi_c(X)].
```

**Conjecture FS (exact norm Fourier spectrum).** For every `K>=2` and nonzero character
`c`, let `h` be the highest nonzero bit position of `c`. Then

```text
Phi_K(c)=0                 if h=0,
|Phi_K(c)|=2^-h            if h>=1.
```

Exact exhaustive evidence: all nonzero characters at `K=2,...,7` satisfy the law. The
maximum nontrivial magnitude is exactly `1/2`. Artifact rows are integer-exact and use no
randomness.

## Negative control

The same artifact evaluates the wrong no-cross form `a0^2+q a1^2`. That control deviates
from the spectrum law at every tested precision, so the experiment can distinguish the
correct norm multiplication law from a known-bad law.

## Why this matters for joint scaling

The xor of `m` independent norm draws has Fourier coefficients `Phi_K(c)^m`. If
Conjecture FS is proved, then

```text
sum_{c != 0} |Phi_K(c)|^m
 <= sum_{h>=1} 2^h 2^{-mh}
 = 1/(2^(m-1)-1),
```

uniformly in `K`. Fourier inversion would therefore give exponential additive-xor mixing
of the `H-1` distribution in total variation, with a precision-independent bound for
fixed `m>=3`, and a nontrivial structural starting point for `m=2`. This is the missing
quantitative input behind the xor-mixing discussion in `JOINT_SCALING.md`.

The spectrum statement is **not yet a theorem**. In particular, the obvious
finite-quadratic-form rank argument does not directly apply after truncation: the linear
functional changes only lower-order terms in one coordinate description, while the
empirical magnitudes depend on the highest character digit. A correct proof likely needs
the triangular coefficient structure of the truncated norm or a recursive character-sum
factorization.

## Exact proof target

Prove the rank/recurrence identity for the quadratic exponential sums

```text
S_K(c)=sum_{a0,a1 in B_K} (-1)^{<c,Q(a)>}
```

showing that `|S_K(c)|=2^(2K-h)` for `h>=1` and `S_K(c)=0` for `h=0`. Exhaustive signs
are also recorded in the artifact generator, but the mixing application needs only the
magnitude law.

## Boundary

This note does not prove invlim(2), joint `(n,m)` scaling, or any inverse-limit constant.
It isolates a sharper finite algebraic statement with exact evidence. Uniform-bit rank-one
model only; no key recovery, plaintext recovery, deployed or standardized scheme impact,
or contradiction of BJTW is implied.
