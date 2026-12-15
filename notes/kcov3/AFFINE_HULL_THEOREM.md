# Affine-hull correctness theorem

Date: 2026-12-15. Branch: `research/kcov-iii-exact-affine-20261215`.

This note upgrades the affine-hull extraction algorithm from a validated prototype to a proved algorithm for the canonical input class implemented in `src/affine_hull.py`. It uses:

- the exact-consistency completion and constrained-preimage proof in `notes/EXACT_CONSISTENCY_PROOF.md`;
- the subgroup affine-hull proposition in the manuscript;
- the finite-chain exponent-kernel theorem in `notes/kcov3/AFFINE_KERNEL_FORMALIZATION.md`.

No key recovery or encryption attack is claimed. The result computes the affine hull of the exact quadratic-consistency witness set.

## 1. Finite unit subgroup affine hulls

Let `K` be a multiplicative subgroup of the unit group of `A_q=F2[t]/(t^q)`, and let `S` be the least `F2`-subspace containing `1` and invariant under multiplication by a generating set of `K`.

**Lemma A.** The linear span of `K` is `S`, and

```text
aff(K)=1+(S intersect tA_q).
```

Proof. Since `1` lies in `S`, invariance under the generators places every positive generator word in `S`. The group is finite, so inverses are positive powers; hence `K` is contained in `S`, and therefore `span(K)` is contained in `S`. Conversely `S` is contained in `span(K)` because `span(K)` itself contains `1` and is invariant under multiplication by `K`. Thus equality holds.

Because every unit has constant coefficient one, an xor sum of elements of `K` has constant coefficient equal to the parity of the number of summands. The even part is exactly `S intersect tA_q`, and it is spanned by pairwise differences `k+1`. Since `1` lies in `K`, this even part is the affine direction of `K`. ∎

The worklist in `invariant_unit_span` inserts only independent vectors, closes under multiplication by the generators, and therefore computes `S`. `maximal_ideal_part` performs the constant-coefficient parity reduction and computes `S intersect tA_q`.

**Lemma B.** The unconstrained unitary kernel

```text
K_q={u in U(A_q): u sigma(u)=1}
```

has affine direction `tA_q`.

Proof. The element `1+t` lies in `K_q`, since `sigma(1+t)=1/(1+t)`. Hence `t=(1+t)+1` is in the affine direction. Multiplication by `1+t` preserves the invariant unit span and the maximal ideal. If `t^j` is in the direction, then `(1+t)t^j=t^j+t^(j+1)` is also in it; xor with `t^j` gives `t^(j+1)`. Induction reaches every positive degree below `q`. ∎

## 2. Affine hull of an unconstrained norm fiber

Let

```text
V(w)={v in A_r:N(v)=w}.
```

**Lemma C.** The following affine-hull case analysis is exact.

1. If `w=0`, then

   ```text
   V(0)=t^(ceil(r/2))A_r,
   ```

   so its offset is `0` and its direction is spanned by `t^i` for `ceil(r/2)<=i<r`.

2. If `w` is nonzero and is not in the norm image, `V(w)` is empty.

3. Otherwise write `v_t(w)=2ell`, `q=r-2ell`, choose one reduced unit preimage `u0` in precision `q`, and set `v0=t^ell u0`. Then

   ```text
   aff(V(w))=v0+span{t^i: ell+1<=i<r}.
   ```

Proof. The zero case and valuation structure are Lemmas 7 and 8 of the exact-consistency proof. For a nonzero norm, every preimage has valuation exactly `ell`, hence has the form `v=t^ell x`. Multiplication by `t^ell` kills coefficients of `x` at degrees at least `r-ell`. The norm depends on the unit part only modulo `q=r-2ell` after valuation stripping.

Fix one reduced preimage `u0`. Every other reduced preimage differs multiplicatively by an element of the unitary kernel `K_q`: if `N(u)=N(u0)`, then `N(u u0^-1)=1`, and conversely multiplication by kernel elements preserves the norm. By Lemma B, the affine direction of this kernel is all of `tA_q`. Multiplication by the fixed unit `u0` preserves `tA_q`, so the low norm-determining directions contribute `t^(ell+i)` for `1<=i<q`.

The coefficients of the lifted unit part in degrees `q,...,r-ell-1` do not affect either the reduced unit norm equation or the lifted value `v=t^ell x` differently from their direct contribution: they are free tail coefficients. After shifting by `ell`, they contribute degrees

```text
ell+q = r-ell  through  ell+(r-ell-1)=r-1.
```

The union of the low unitary directions `ell+1,...,r-ell-1` and these free tail directions is exactly `ell+1,...,r-1`. No direction of valuation `ell` or lower can occur because all elements of the fiber have the same fixed valuation-`ell` leading class and the zero constant/lower coefficients forced by exact valuation. Thus the displayed affine hull is exact. ∎

## 3. Affine hull of a constrained norm fiber

For `h` nonzero nonunit of valuation `k`, consider

```text
V(w,y,k)={v in A_r:N(v)=w, v=y mod t^k}.
```

Unit `h` gives the unconstrained case; zero `h` gives the singleton-or-empty exact case.

**Lemma D.** The implementation's constrained case analysis gives the exact affine hull of `V(w,y,k)`.

Proof.

### Zero target

By Lemma C, the zero-norm fiber is `I=t^sA_r`, `s=ceil(r/2)`. The constrained set is the intersection of two affine/linear ideal cosets. It is nonempty exactly when the low coefficients of `y` below `min(k,s)` vanish. In that case the coefficients in degrees below `max(k,s)` are fixed, while all coefficients in degrees `max(k,s),...,r-1` are free. This is exactly the returned base and monomial direction.

### Nonzero target with `ell>=k`

A nonzero norm target must have even valuation `2ell`. Every preimage has valuation `ell`. If `ell>=k`, every preimage is automatically zero modulo `t^k`. Hence the coset constraint is either vacuous, when `y=0 mod t^k`, or inconsistent. In the consistent case the affine hull is the unconstrained hull of Lemma C.

### Nonzero target with `ell<k`

Exact valuation of every preimage forces `y` to have valuation `ell`. Write `v=t^ell x` and `y=t^ell Y`. Cancellation is legitimate at the precisions used, as established in Theorem 10 of the exact-consistency proof. Put

```text
q=r-2ell,   need=k-ell,   p=min(need,q).
```

The norm equation depends on the unit part `x` only modulo `t^q`; the coset equation fixes it modulo `t^need`. On the norm-determining quotient this is the congruence `x=Y mod t^p`. If a solution exists, fix one, `x0`.

Two solutions `x0,x1` of the same constrained unit-norm fiber differ multiplicatively by

```text
kappa=x1 x0^-1
```

with `N(kappa)=1` and `kappa=1 mod t^p`. Conversely every element of

```text
K(q,p)={kappa in U(A_q):N(kappa)=1, kappa=1 mod t^p}
```

gives another solution. Thus the norm-determining direction is multiplication by `x0` applied to the affine direction of the multiplicative subgroup `K(q,p)`.

The kernel `K(q,p)` is exactly the exponent kernel of the mixed congruence system: low congruence rows enforce the residue modulo `t^p`, while norm-coordinate rows enforce the unitary equation. By the finite-chain exponent-kernel theorem, `integer_kernel_projection` generates this kernel after reduction modulo the cyclic generator orders. Lemma A then makes the worklist/invariant-span computation the exact affine direction of `K(q,p)`. This is the implementation's `unitary_congruence_direction(q,p)` path.

Coefficients of the lifted unit part at degrees at least `max(q,need)` and below `r-ell` are free: they neither affect the reduced norm nor are fixed by the congruence. After shifting by `ell`, they contribute the returned high monomial directions. All lower coefficients are either fixed by exact valuation/coset data or spanned by the transformed unitary direction. Hence no directions are missing and no spurious directions are added. ∎

## 4. Completion branches are affine bijections

Let `F(z)` be the exact quadratic-consistency residual and define `H,y,D,W` as in the completion identity

```text
N(Hz+y)+W=H F(z).
```

### Unit `H`

Multiplication by `H` is invertible and translation by `y` is bijective. Therefore

```text
z -> v=Hz+y
```

is an affine bijection from the witness set to the norm fiber `N(v)=W`. Multiplication by `H^-1` exactly transforms both the base point and the direction subspace back to witness coordinates.

### Zero `H`

Completion degenerates to an affine `F2`-linear equation. The implementation obtains one solution by exact row-space/witness linear algebra and the kernel by exact GF(2) nullspace computation. For a linear system, solution set plus nullspace is exactly its affine hull.

### Nonzero nonunit `H`

Let `k=v_t(H)` and lift to precision `R=n+k`. Write `H_R=t^k U` with `U` a unit modulo the recovered precision. As shown in the exact-consistency proof, the map

```text
z mod t^n   <->   v=H_R z+y_R mod t^R
```

is a bijection between precision-`n` witnesses and the constrained fiber

```text
N(v)=W_R,   v=y_R mod t^k.
```

Injectivity follows because changing a lift of `z` by a multiple of `t^n` changes `H_R z` by a multiple of `t^(n+k)=t^R`. Surjectivity follows by dividing the divisible difference `v-y_R` by `t^k` and multiplying by `U^-1`; the norm equation then implies `F(z)=0 mod t^n`.

Consequently the inverse affine-linear transformation

```text
v -> z=(v-y_R)/(t^k U)
```

exactly transforms the constrained fiber affine hull into the witness affine hull. This is the implementation's shift by `k` and multiplication by `inverse_unit_part`. The direction divisibility assertion is structural: all constrained-fiber directions lie in `t^kA_R`, either because they arise from congruent unitary differences or because lower coefficients are fixed by the coset.

## 5. End-to-end theorem

**Theorem.** For canonical inputs at power-of-two precision `n`, `affine_hull_public_t(A,B,E,n)` returns `None` exactly when the exact quadratic-consistency witness set is empty. Otherwise it returns `(z0,D)` such that

```text
aff({z in A_n: N(z)+sum_i N(b_i+a_i z)=E}) = z0 + span_{F2}(D).
```

The same statement holds in the public negacyclic `X` basis after the exact invertible basis transformation used by `affine_hull_public_x`.

Proof. The completion identities reduce the witness set branchwise as in Section 4. Unit and nonunit branches use Lemmas C and D for the exact affine hulls of the corresponding norm and constrained-norm fibers. The constrained-unit kernel generation is exact by the finite-chain exponent-kernel theorem. Lemma A makes the multiplicative-subgroup worklist exact. The zero branch is exact linear algebra. Finally, all branch transformations are affine bijections, so affine hulls transport exactly. The `X`-basis conversion is invertible and is applied both to the base point and to every direction. ∎

## 6. Computational corroboration and remaining boundary

This proof is independent of Monte Carlo evidence. Existing exact artifacts remain useful falsification controls:

- exhaustive constrained norm-fiber hull comparison at precisions 1 through 5 in `results/affine_kernel_formalization_audit.json`;
- targeted constrained cases through precision 10, exhaustive public `n=4,m=1`, and brute-force public checks at `n=16` in `results/affine_hull_audit.json`, all passing;
- the hostile follow-up audit in `results/hostile_affine_theorem_audit.json`: exhaustive constrained geometry through precision 6, all unitary kernels through precision 7, exhaustive public `n=4,m=1`, and 20 targeted real transcripts in each completion branch at `n=8`, all passing.

The remaining limitations are input-scope limitations, not proof gaps:

1. precision `n` must be a power of two for the public negacyclic identification;
2. inputs must be canonical representatives;
3. the theorem computes affine hulls of consistency witnesses only, not secret keys, plaintexts, or a complete attack;
4. the tail rank cap `n-2` remains a separate information-theoretic boundary.
