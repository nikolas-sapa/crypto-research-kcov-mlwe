# q-adic versus t-adic precision reconciliation

Date: 2026-12-16. Branch: `research/kcov-iv-invariance-20261216`.

## Statement

The q-coordinate inverse-limit analysis and the t-adic finite-precision convolution artifact
refer to the same completed ring and the same Haar-random inverse-limit distribution.

## Exact algebra

Let

```text
q = t sigma(t) = t^2/(1+t)
```

in the completed local ring. Since `1+t` is a unit, write `u=(1+t)^-1`; then

```text
q = u t^2
```

with `u` a unit. Consequently, for every `K>=0`, equality of principal ideals holds inside
the full ring:

```text
(q^K) = (t^(2K)).
```

This is stronger than cofinality of the two adic topologies. It means that reduction of a
q-coordinate coefficient vector modulo `q^K` is exactly reduction of the corresponding full
ring element modulo `t^(2K)`. The inverse limits are therefore identical, not merely
topologically equivalent:

```text
lim O_L/(t^n) = lim O_L/(q^K).
```

Haar measure is a property of the compact inverse-limit ring, so the uniform inverse-limit
input distribution is independent of which cofinal precision indexing is used.

## Relation to the exact finite acceptance rows

The exact convolution artifact indexes precision by t-adic bit length. The equality of
ideals explains why the q-coordinate theory naturally sees pairs of t-adic precisions:
increasing q-precision by one adds two t-adic digits. Thus the observed exact pairing

```text
v(2m+1)=v(2m+2)
```

is structurally compatible with the q-coordinate filtration. This note does not prove the
pairing law by itself, because the operative finite artifacts can involve intermediate
t-digit boundary effects; it proves the underlying ideals and inverse limits are the same.

## Consequence for the valuation repair

The caveat “the q-adic recursion may not describe the t-adic inverse-limit object” is closed
at the inverse-limit level. Remaining caveats are genuinely mathematical rather than
coordinate artifacts:

1. prove the finite valuation-signature invariance of hard-core quadratic images;
2. prove inverse-limit cylinder compatibility of that finite invariance;
3. complete the exact hard-core hit computation under the true joint law.

Existing multiplicativity and q-coordinate norm-form checks are in
`results/theorem_u_verification.json` (`all_pass: true`), including the wrong-law negative
control.

## Boundary

This reconciliation does not prove or disprove the inverse-limit constants and does not
affect the relaxation theorem, extraction theorem, or any non-claims.
