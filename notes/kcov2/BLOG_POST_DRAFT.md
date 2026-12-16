# Blog post draft, press-enablement asset

Status: draft. Publish only after the ePrint revision posts. Keep the red lines from `PRESS_KIT_DRAFT.md`.

---

## Where exactly does covariance leakage stop?

Lattice-based cryptography is the leading candidate for protecting data against future quantum computers. Schemes like ML-KEM, the standardized version of Kyber, are already being deployed. Their security rests on the hardness of lattice problems such as Ring-LWE: hidden secrets, hidden noise, and the assumption that both are computationally invisible.

Cryptographers do not only study deployed systems. They also study deliberately strengthened leakage models, because today's abstraction is often tomorrow's side channel. One such model is Known-Covariance Ring/Module-LWE, introduced in the literature on threshold lattice encryption: the adversary is handed exact second-order statistical information, the precise covariance of secret and noise terms. That is far more than any realistic attacker gets today, which is exactly the point. If a leakage line cannot be crossed even in the strong model, designers gain confidence. If it can, they learn where to look.

I have spent the past weeks mapping where that line actually is. This post summarizes what a major revision of my IACR ePrint 2026/3290 now proves, and just as importantly, what it disproves.

### Exact laws, not curve fits

The core object is a binary consistency test. Reduce everything modulo 2, and ask whether a candidate hidden vector is algebraically consistent with the leaked covariance. Earlier work showed this test is decidable in deterministic polynomial time in the rank-one case, and measured its random-pass rates at several small precisions. Six exact rates were known, but they were just numbers: 19/32, 267/512, 3979/8192, and so on.

The revision proves the law behind them. The random-pass probability at relaxation rung `s` is exactly

```
rho_s = 9/20 + 1/(7·2^(s-1)) + 1/(1120·16^(s-1))
```

and every constant in that formula now has a structural meaning. The 7 comes from a geometric series over the valuation of a certain linear coefficient. The 5 hiding in the numerator is a critical residue probability of 5/6. The 9/20 is the limiting mixture between two valuation regimes, and the last term is a finite-length boundary correction. The proof works in a chain ring over F2, using Hensel-style lifting lemmas and an exact count of the norm image in the completion.

Two checks make this more than algebra on paper. First, the law reproduces all six previously enumerated rates exactly. Second, it predicts the next two: 242790283/536870912 and 3875057547/8589934592. Those are theorem-level predictions, not measurements, and the enumeration code is public for anyone who wants to verify the smaller rungs bit by bit.

One honest caveat matters here: these are relaxation rates as the number of samples grows at fixed precision. The exact full-precision asymptotic acceptance is a different quantity. In the follow-up work completed after this revision was submitted, that quantity is now also exactly solved, and without any distributional assumptions: at fixed sample count with precision growing, the random-pass probability converges to exact rational constants — 4/7 in the unit stratum and 3923/8680 in the nonunit stratum, total 1269/2480. One honest twist belongs in this post: the first proof of these constants collapsed under hostile review, and the exact finite evidence then pointed near — but not exactly at — the values everyone expected (9/20 and 143/280). The repaired proof showed the true constants differ by exactly 17/8680: close enough to fool extrapolation, far enough to be a different truth. The equality with the relaxation floor was a coincidence after all. The key algebraic input, exact uniformity of truncated norm digits, is a theorem: norm fibers are equipotent within valuation strata because multiplication by a suitable norm-unit bijects them.

### A hard ceiling on extraction

The same algebra also yields a negative result, and I consider it equally valuable. A natural follow-up question is whether consistency information can be aggregated to extract actual secret bits. The answer, in the uniform-bit model, is no in a strong sense: tail-translation invariance caps any affine extraction method at rank n-2, and that cap is a proved ceiling, not an empirical obstacle. Two hidden degrees of freedom cannot be recovered by affine aggregation no matter how many transcripts are reused. The prototype extraction code in the repository is real and validated, but it recovers only partial parity functionals, and the paper is explicit that it is not key recovery.

### Noise changes statistics, not algebra

A second addition studies what happens when the noise is narrow or biased, closer to realistic distributions. Using exact exhaustive Bayesian enumeration at small dimension, no Monte Carlo, the revision shows that nonuniform noise reweights hidden cosets dramatically: posterior mass on the true translate rises from the uniform floor of 0.25 to 0.696 at Gaussian-like parity bias, and 0.906 at bias 1/10. This is statistical inference, not algebraic recovery, and it does not contradict the algebraic ceiling. But it tells designers where the real sensitivity lives: in the noise distribution, not in the binary algebra.

### A ceiling that no resource increase can cross

The follow-up analysis also proves a structural limitation with a simple statement. Add more samples, add more precision — the random-pass probability of the exact consistency test can never drop below 9/20. The proof is a monotonicity squeeze: each added sample only shrinks the acceptance set, and the stationary floor at every precision stays strictly above 9/20. So the distinguishing advantage of the exact quadratic-consistency test in the uniform-bit model is capped at 11/20 forever, regardless of budget. Whether the joint limit along every growth path is exactly 9/20 is the remaining open question, reduced to a clean one-dimensional conjecture.

### What this does not mean

Nothing here breaks Kyber, ML-KEM, or any deployed or standardized scheme. There is no key recovery, no complete encryption attack, no contradiction of existing search-hardness evidence. Known-Covariance LWE is a strong abstraction, and the paper repeats these non-claims in every section where a reader might be tempted to overread.

### Why publish boundary results at all

Because boundaries are what both sides need. Designers need to know which leakage models are already dangerous at the decision level. Cryptanalysts need to know which algebraic structures are exhausted, so effort goes into open directions instead of dead ends. This revision tries to draw one such line exactly, with proofs where proofs are possible, exact enumeration where enumeration is feasible, and explicit labels wherever a claim is only prototype-validated or open.

The paper, the exact artifacts, and the reproduction instructions are public:

- ePrint: https://eprint.iacr.org/2026/3290
- Code and artifacts: https://github.com/nikolas-sapa/crypto-research-kcov-mlwe

The most interesting open problem, in my view, is the exact full-precision asymptotic acceptance rate. The relaxation answer is now known. The real one is not.
