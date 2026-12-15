# KCov-IV hostile verification: Theorem U

Date: 2026-12-16. Verdict: sound; no material gap found.

## Ring law

Let t=X+1 and sigma(t)=t/(1+t). Put q=t sigma(t)=t^2/(1+t).
Then sigma(q)=q and t^2=q(1+t), so t^2=q+qt.
For a=a0+a1 t and b=b0+b1 t, the q-coordinate product has
constant a0 b0+q a1 b1 and t-coefficient a0 b1+a1 b0+q a1 b1.
Expanding (a0+a1 t)(a0+sigma(t)a1) gives Q=a0^2+q a0 a1+q a1^2.
This derives the law from the x-basis without assuming t^2=q.

## Finite norm image

For units, a0=1. Squaring has only even q-degrees, and the degree-1
term of q a0 a1+q a1^2 is zero when a0=1. Hence unit norms lie in 1+q^2.
Conversely Q(1,b)=1+q(b+b^2). The coefficient recurrence b_n for odd n,
and b_n+b_{n/2} for even n, solves every target 1+q^2 d recursively.
Valuation stripping supplies q^j(1+q^2 s). The construction works at every
finite precision L and is independent of higher digits.

## Fiber bijection and precision

Fix J, v=q^J s, vprime=q^J sprime modulo q^K, and L=K-J.
Let u=sprime/s modulo q^L. The norm-image lemma supplies w modulo q^L
with Q(w)=u modulo q^L. Lift w to precision K. It remains a unit,
so multiplication by w is an input-space bijection. Multiplicativity gives
Q(w a)=Q(w)Q(a) modulo q^K. The difference Q(w)-u is divisible by q^L,
so multiplying by q^J annihilates the difference modulo q^K.
Thus Q(w a)=q^J sprime=vprime. The inverse uses u inverse.
So u is needed only modulo q^(K-J), not Q(w) at precision K.

## Equiregularity to uniformity

In stratum J, values are exactly q^J(1+q^2 s). The free tuple is s
modulo q^(K-J-2). Equal fiber sizes imply identical input counts for every
tuple, hence exact joint digit uniformity conditional on v_q(Q)=J.

## Corollary S

The proof conditions each independent norm draw on its valuation, then uses
independent uniform free digits. For equal valuations J, the sum is
q^(J+2)(U xor V). Therefore additional depth has the halving law until the
finite truncation boundary. At fixed finite precision this is truncated
geometric, not untruncated geometric. Unequal valuations reduce to the
lower valuation. Corollary M is a stratum permutation by a fixed unit.
## Exact checks

Artifact: results/hostile_theorem_u_verification.json.
Generator: experiments/hostile_verify_theorem_u.py. Exact integers only.

- Correct ring law: exhaustive K=3 and exact random K=7; zero failures.
- Wrong law t^2=q: multiplicativity failures, as required.
- Norm image exhaustive K=2 through 9: exact size 1+2^(K-1),
  zero form violations, zero constructive preimage failures.
- Theorem U exhaustive K=9: zero stratum deviations.
- Fiber transitivity K=7: 1364 ordered pairs, zero failures.
  All 1364 one-bit-under-specified controls failed.
- Corollary S K=8: zero digit deviations; all depth ratios 1/2.
- Negative control accepting 1+q units: 32 missed at K=7.

## Conclusion

The proof is accepted. There is no stop condition. The fixed-sample
inverse-limit value r_infty=143/280 is sound.
