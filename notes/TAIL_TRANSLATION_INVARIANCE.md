# Tail translation invariance of mod-2 witnesses

Status: proved structural lemma; brute-force validated in `experiments/validate_witness_recovery.py`.

## Statement

Let `n>=4` be a power of two and

```text
A_n = F2[t]/(t^n),   sigma(t)=t/(1+t).
```

Define the two-dimensional tail ideal

```text
T_n = t^(n-2) A_n = span{ t^(n-2), t^(n-1) }.
```

Then every rank-one mod-2 quadratic-consistency residual is invariant under translation of the candidate witness by any `delta in T_n`. Consequently every nonempty witness set is a union of four-element `T_n` cosets.

## Proof

First, trace values have positive even valuation. Put `q=t+sigma(t)`. Since `sigma(t)=t/(1+t)`, one has `q=t^2/(1+t)`, hence `t^2=q+q t`. This relation lets every element be written as `x=a(q)+t b(q)`. Since `sigma` fixes `q`,

```text
x+sigma(x)=(a(q)+t b(q))+(a(q)+sigma(t)b(q))=q b(q).
```

The element `q` has valuation two, so every nonzero trace has positive even valuation.

Second, `sigma` fixes `T_n` pointwise. For `j=n-2` or `n-1`,

```text
sigma(t^j)=t^j(1+t)^(-j).
```

If `j=n-2` is even, `(1+t)^j+1` is divisible by `t^2`; if `j=n-1` is odd, it is divisible by `t`. In both cases multiplication by `t^j` vanishes in `A_n`, proving `sigma(t^j)=t^j`. These two monomials span `T_n`.

Now let `delta in T_n`. Since `sigma(delta)=delta`,

```text
N(z+delta)
  = (z+delta)(sigma(z)+delta)
  = N(z)+delta(z+sigma(z))+delta^2.
```

The trace `z+sigma(z)` is either zero or has positive even valuation at least two, so multiplication by `delta` of valuation at least `n-2` vanishes. The square has valuation at least `2n-4>=n`. Hence

```text
N(z+delta)=N(z).
```

Multiplication by any `a` cannot decrease valuation, so `a delta` is again in `T_n`. Therefore every term `N(b_i+a_i z)` in the consistency residual is also unchanged when `z` is replaced by `z+delta`. The whole residual is invariant. QED.

## Consequences

1. **Minimum multiplicity four.** Every consistent rank-one instance at power-of-two `n>=4` has at least four witnesses, and its witness count is divisible by four.
2. **Affine-leakage rank cap.** The two tail directions are actual translation directions of the witness set. Hence every common linear functional vanishes on `T_n`, so affine extraction can recover at most `n-2` independent linear functionals of the secret parity vector.
3. **No complete aggregation by affine hulls.** Even infinitely many reused-secret transcripts cannot complete the last two tail directions through affine-hull constraints alone.
4. **Uniform-bit indistinguishability.** In the uniform-bit secret/error model, translating the secret by `delta` and each error by `a_i delta` is a probability-preserving bijection. Thus tail translates are information-theoretically indistinguishable from the true secret in that toy model. Narrow/nonuniform noise laws break this exact indistinguishability.
5. **X-coordinate form.** Under the binomial `X`/`t` change of basis, the tail plane is the span of the two alternating coefficient vectors in the `X` basis.

This is a structural boundary on parity recovery, not a proof that realistic narrow-error distributions hide the same two degrees of freedom.
