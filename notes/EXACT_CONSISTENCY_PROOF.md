# Formal proof of exact rank-one mod-2 quadratic consistency

Status: mathematical proof of the decision algorithm implemented in prototype form in `src/exact_consistency.py`, `src/local_units.py`, `src/norm_membership.py`, and `src/constrained_norm.py`. The proof covers the abstract algorithm and the intended semantics of the implementation for valid canonical inputs. It does not by itself certify third-party library behavior or constitute an independent line-by-line software audit; see the portability section at the end.

## 1. Problem and notation

Let `n` be a positive power of two and let

```text
R_2 = F2[X]/(X^n+1).
```

Since `n` is a power of two, `X^n+1=(X+1)^n` in characteristic two. Putting `t=X+1` gives the local presentation

```text
A_n = F2[t]/(t^n).
```

More generally, for every `r>=1`, write

```text
A_r = F2[t]/(t^r).
```

The element `1+t` is a unit in every `A_r`. Define an endomorphism `sigma` of `A_r` by

```text
sigma(t) = t/(1+t).
```

This substitution is well-defined because `t/(1+t)` lies in the maximal ideal `tA_r`, so its `r`th power vanishes. Moreover

```text
sigma(1+t) = 1 + t/(1+t) = (1+t)^(-1)
```

in characteristic two. Thus applying `sigma` twice fixes `1+t`, hence fixes `t`; `sigma` is the truncated local form of inversion `X -> X^(-1)` and is a ring involution. Equivalently,

```text
sigma(t) = t + t^2 + ... + t^(r-1)   in A_r.
```

For `x in A_r`, define

```text
N_r(x) = x sigma(x).
```

The subscript is omitted when the precision is clear. The `t`-adic valuation `v_t(x)` is the least exponent with nonzero coefficient, with `v_t(0)=r` in `A_r`. An element is a unit exactly when its constant coefficient is one.

For finite sequences `a=(a_1,...,a_m)` and `b=(b_1,...,b_m)` and an element `E` of `R_2`, the exact quadratic-consistency question is:

```text
does there exist z in R_2 such that
    N(z) + sum_i N(b_i + a_i z) = E ?                 (1)
```

The implementation represents canonical residues as bitmasks. Bit `j` is the coefficient of the relevant basis monomial. The public entry point validates that `n` is a positive power of two, that the two sequences have equal length, and that every input is a canonical nonnegative `n`-bit coefficient vector. Empty sequences (`m=0`) are mathematically meaningful and represent the equation `N(z)=E`.

The reduction map `A_r -> A_s` for `s<=r` is a ring homomorphism commuting with `sigma`, hence with multiplication and `N`. This compatibility is used throughout the lifting argument.

## 2. Completion identity

After changing to the `t` basis, define

```text
H = 1 + sum_i N(a_i),
y = sum_i sigma(a_i) b_i,
D = E + sum_i N(b_i),
F(z) = H N(z) + z sigma(y) + sigma(z) y + D,
W = H D + N(y).
```

All additions are in characteristic two.

**Lemma 1 (completion identity).** The element `H` is `sigma`-fixed, and

```text
N(Hz+y) + W = H F(z).                                 (2)
```

Moreover `F(z)=0` exactly when `z` satisfies the original consistency equation (1).

**Proof.** Expansion of the original equation gives

```text
N(z) + sum_i N(b_i+a_i z) + E
  = (1+sum_i N(a_i))N(z)
    + z sum_i a_i sigma(b_i)
    + sigma(z) sum_i sigma(a_i)b_i
    + E + sum_i N(b_i).
```

The two linear sums are `z sigma(y)` and `sigma(z)y`, so the left side is exactly `F(z)`. Thus `F(z)=0` is equivalent to (1).

Every norm is `sigma`-fixed because `sigma(x sigma(x))=sigma(x)x`. Therefore `H` is `sigma`-fixed. Expand

```text
N(Hz+y)
  = N(H)N(z) + Hz sigma(y) + sigma(Hz)y + N(y).
```

Since `sigma(H)=H` and the coefficient field has characteristic two, `N(H)=H sigma(H)=H^2` and `sigma(Hz)=H sigma(z)`. Hence

```text
N(Hz+y)+W
  = H^2N(z)+H z sigma(y)+H sigma(z)y+N(y)+HD+N(y)
  = H F(z).
```
∎

## 3. The unit-H and zero-H branches

**Lemma 2 (unit `H`).** If `H` is a unit in `A_n`, exact consistency is equivalent to

```text
W in N(A_n).
```

**Proof.** If `F(z)=0`, then (2) gives `N(Hz+y)=W`. Conversely, if `W=N(v)`, invertibility of `H` allows

```text
z = H^(-1)(v+y).
```

Then `v=Hz+y`, and (2) gives `HF(z)=0`. Multiplication by the unit `H` is injective, so `F(z)=0`. ∎

**Lemma 3 (zero `H`).** If `H=0`, exact consistency is equivalent to solvability of the `F2`-linear equation

```text
z sigma(y) + sigma(z)y = D.                           (3)
```

In particular it is decidable by ordinary Gaussian elimination over `F2`.

**Proof.** When `H=0`, the quadratic term in `F(z)` disappears. The map

```text
z |-> z sigma(y)+sigma(z)y
```

is `F2`-linear because multiplication and the involution `sigma` are `F2`-linear. Hence (3) has a solution exactly when `D` lies in the span of the images of the basis vectors `t^j`. The implementation forms those `n` column vectors and tests membership of `D` in their `F2`-span. If `y=0`, all columns are zero and the test correctly reduces to `D=0`. ∎

## 4. Nonzero nonunit H: exact lift to precision `n+k`

Assume now that `H` is nonzero but not a unit in `A_n`, and put

```text
k = v_t(H),   1 <= k < n,   R = n+k.
```

The auxiliary ring `A_R` need not correspond to a power-of-two cyclotomic modulus: `R` is usually not a power of two. It is simply the truncated local ring `F2[t]/(t^R)` with the involution `sigma(t)=t/(1+t)`.

Lift the canonical input representatives from `A_n` to `A_R` by padding the canonical `t`-coefficient vectors with zeros in positions `n,...,R-1`. Recompute the completion quantities in precision `R`:

```text
H_R,y_R,D_R,W_R.
```

This recomputation is essential. One must not merely zero-pad the completed precision-`n` value `W`, because multiplication and conjugation are performed before reduction and can produce coefficients in positions `n,...,R-1`.

Since reduction `A_R -> A_n` commutes with the operations defining the completion, the newly computed elements reduce to the original `H,y,D,W`. In particular `H_R` has the same lowest nonzero coefficient as `H`, so

```text
v_t(H_R)=k.
```

**Lemma 4 (ideal and annihilator).** In `A_R`, write `H_R=t^k u` with `u` a unit. Then

```text
H_R A_R = t^k A_R,
ann(H_R) = t^(R-k) A_R = t^n A_R.
```

**Proof.** Multiplication by the unit `u` is invertible, so `H_R A_R=t^k A_R`. Let `x` be nonzero and write `x=t^s v` with `v` a unit. If `s<n`, then `k+s<R` and `H_R x=t^(k+s)(uv)` has exact valuation `k+s`, so it is nonzero. Therefore every nonzero element of `ann(H_R)` has valuation at least `n`; together with zero, this is `t^n A_R`. Conversely every element of `t^n A_R` is annihilated by `t^k`, hence by `H_R`. ∎

**Lemma 5 (exact lifting equivalence).** With the notation above, the following are equivalent:

1. there exists `z in A_n` with `F(z)=0`;
2. there exists `v in A_R` such that

```text
N_R(v)=W_R   and   v-y_R in H_R A_R.                  (4)
```

**Proof.** First suppose `z in A_n` satisfies `F(z)=0`. Lift `z` canonically to `z_R in A_R` and set

```text
v = H_R z_R+y_R.
```

The congruence in (4) is immediate. Let `F_R` be the completion residual computed in precision `R`. Compatibility of reduction with the completion operations gives

```text
F_R(z_R) mod t^n = F(z)=0,
```

so `F_R(z_R) in t^n A_R`. By the completion identity in `A_R` and Lemma 4,

```text
N_R(v)+W_R = H_R F_R(z_R)=0,
```

because `H_R` annihilates `t^n A_R`. In characteristic two this is `N_R(v)=W_R`.

Conversely suppose `v` satisfies (4). Choose `z_R in A_R` with

```text
v-y_R=H_R z_R.
```

The completion identity gives

```text
H_R F_R(z_R)=N_R(v)+W_R=0.
```

Thus `F_R(z_R) in ann(H_R)=t^n A_R` by Lemma 4. Reducing `z_R` modulo `t^n` gives `z in A_n` for which `F(z)=0`. ∎

Because `H_R A_R=t^k A_R`, the congruence in (4) depends only on the valuation `k`, not on the unit part of `H_R`. Nevertheless the full `H_R` is passed to the implementation; the constrained solver internally uses only the induced principal ideal.

## 5. Cyclic decomposition of the unit group

Let

```text
U_r = A_r^× = 1+tA_r.
```

There are exactly `2^(r-1)` units. For odd positive `i<r`, define

```text
g_i = 1+t^i
```

and let `ord_r(i)` be the least power of two `2^a` such that

```text
i 2^a >= r.
```

**Lemma 6 (unit-group decomposition).** The unit group decomposes as the direct product

```text
U_r = prod_{i odd, 1<=i<r} <g_i>,
```

where `<g_i>` is cyclic of exact order `ord_r(i)`. Equivalently,

```text
U_r is isomorphic to the direct sum over odd i<r of Z/ord_r(i)Z.
```

For `r=1` the product is empty and `U_1` is trivial.

**Proof.** In characteristic two, Frobenius gives

```text
(1+t^i)^(2^a) = 1+t^(i2^a).
```

Thus `g_i^(ord_r(i))=1`. Write `ord_r(i)=2^A`. Minimality gives `i2^(A-1)<r`, so the displayed lower power has a nonzero coefficient at degree `i2^(A-1)`. Hence the order is exactly `ord_r(i)`.

Write an exponent `e_i` in binary and expand the powers of `g_i`:

```text
g_i^(e_i) = prod_{a: bit a of e_i is 1} (1+t^(i2^a)).
```

Every positive integer `s<r` has a unique decomposition `s=i2^a` with `i` odd. Consequently a tuple of exponents determines a product

```text
prod_{s=1}^(r-1) (1+t^s)^(epsilon_s),   epsilon_s in F2.
```

If not every `epsilon_s` is zero, let `s0` be the smallest index with `epsilon_s0=1`. In the expanded product, the coefficient of `t^s0` is one: the factor indexed by `s0` is the only way to obtain degree exactly `s0`, since all other selected factors have larger degree and every product of two positive degrees is larger than `s0`. Therefore the product is not one. This proves independence of the binary factors, hence injectivity of the natural product map.

There are exactly `r-1` binary factors, one for each positive `s<r`, so the domain has cardinality `2^(r-1)`. This equals `|U_r|`. An injective map between finite sets of the same size is bijective. Grouping the binary factors according to their odd part `i` gives the stated direct product of cyclic groups. ∎

Write the coordinate isomorphism as

```text
chi_r : U_r -> direct sum_{i odd<r} Z/ord_r(i)Z.
```

The norm restricts to a group endomorphism

```text
nu_r(u)=u sigma(u)
```

of `U_r`, because `sigma` is a unit-preserving automorphism.

### Correctness of recursive coordinate extraction

The implementation extracts `chi_r(w)` recursively. Let `r>1` and set `m=ceil(r/2)`. First compute the coordinates of `w mod t^m` in `U_m`. For odd `i<m`, let `q_i=ord_m(i)` and let `rho_i` be the extracted residue modulo `q_i`. Divide `w` by the product of the corresponding low-order powers in precision `r`:

```text
w_hat = w prod_{i odd<m} g_i^(-rho_i).
```

Then `w_hat = 1 mod t^m`. The remaining binary factors are precisely in degrees `s` with `m<=s<r`. Since the product of any two such degrees is at least `2m>=r`, cross terms vanish and

```text
w_hat = 1 + sum_{s=m}^(r-1) epsilon_s t^s.
```

Hence the remaining bits can be read directly from coefficients.

Two disjoint kinds of high-degree positions occur:

1. odd `i` with `m<=i<r`, corresponding to the exponent bit of the order-two generator `g_i`;
2. correction degrees `s=i q_i` for odd `i<m`.

For the second kind, `q_i` is nontrivial because `i<m`; thus `i q_i` is even. Minimality of `q_i` gives `i q_i < 2m`. If `r` is even, `2m=r`; if `r` is odd, `2m=r+1`, and the even integer `i q_i` cannot equal odd `r`. Therefore

```text
m <= i q_i < r.
```

Moreover `ord_r(i)=2q_i`, because `i q_i<r` while `i(2q_i)>=2m>=r`. Hence the high coefficient bit `delta` at degree `i q_i` is exactly the top exponent bit, and the full exponent is

```text
e_i = rho_i + q_i delta.
```

Odd `i>=m` have order two and exponent `epsilon_i`. These positions are distinct from the even correction degrees, and the odd-part decomposition of integers shows that all degrees `m<=s<r` are accounted for. Reconstruction is therefore exact. The recursion terminates because precision halves each time; the bases `r=1` and `w=1` are trivial.

## 6. Valuation structure of the norm image

Define the unit

```text
c_r = (1+t)^(-1) in A_r.
```

No division by the zero divisor `t` is involved. The defining inverse expansion is

```text
c_r = 1 + t + ... + t^(r-1),
```

and multiplication by `t` gives `t c_r=sigma(t)`. This equation does not determine a unit uniquely modulo the annihilator of `t`, but the inverse choice is compatible under reduction. The implementation's shorter coefficient vector omits the degree-`r-1` coefficient of the inverse at precision `r`; whenever it is used with positive exponent `ell`, the relevant quotient length is `r-2ell<r`, so the omitted coefficient lies outside that quotient. For `ell=0` the factor is trivial. Thus the implementation computes the same reduced correction.

**Lemma 7 (norm valuations).** Let `x in A_r` be nonzero of valuation `ell`, and write `x=t^ell u` with `u` a unit. Then

```text
N_r(x) = t^(2ell) c_r^ell nu_r(u).                    (5)
```

Consequently:

1. if `2ell<r`, then `v_t(N_r(x))=2ell`;
2. if `2ell>=r`, then `N_r(x)=0`;
3. `N_r(x)=0` exactly when `v_t(x)>=ceil(r/2)`;
4. every nonzero norm has even `t`-adic valuation.

**Proof.** Since `sigma(t)=t c_r` and `sigma` is multiplicative,

```text
N_r(x)=t^ell u sigma(t^ell)sigma(u)
      =t^(2ell)c_r^ell u sigma(u).
```

Both `c_r^ell` and `nu_r(u)` are units. If `2ell<r`, the displayed product therefore has exact valuation `2ell`. If `2ell>=r`, the factor `t^(2ell)` is zero in `A_r`. The final two assertions follow immediately. ∎

**Lemma 8 (valuation stripping).** Let `w` be nonzero in `A_r`. If `w` is a norm, then `v_t(w)=2ell` is even. Writing

```text
w=t^(2ell) U
```

with `U` a unit modulo `t^(r-2ell)`, existence of `x` with `N_r(x)=w` is equivalent to existence of a unit `u` in `A_(r-2ell)` such that

```text
nu_(r-2ell)(u) = c_(r-2ell)^(-ell) U.                  (6)
```

**Proof.** Necessity of even valuation is Lemma 7. Any preimage must have valuation exactly `ell`, so write it as `t^ell u`. Factoring out `t^(2ell)` is exact modulo its annihilator `t^(r-2ell)`. Thus equality in `A_r` is equivalent to the unit equality (6) in `A_(r-2ell)`. Multiplication by the unit `c^ell` is invertible. Conversely any unit solution in the quotient can be lifted coefficientwise to `A_r`, and `x=t^ell u` is a preimage. ∎

Zero is always in the norm image: for example `x=t^(ceil(r/2))` has norm zero. In `A_1` this element is itself zero, which is harmless.

## 7. Coordinatewise norm membership as a congruence-lattice problem

Choose the cyclic generators `g_i` and identify `U_r` with

```text
G_r = direct sum_{i odd<r} Z/M_i Z,   M_i=ord_r(i).
```

Under this identification, `nu_r` is a finite-abelian-group endomorphism. Let `C` be an integer matrix whose column indexed by `i` contains coordinates of `nu_r(g_i)`. Such a matrix is computed exactly by applying the norm and coordinate-extraction procedures to each generator. If `alpha` is an integer vector of input exponents, the output coordinates are

```text
C alpha   modulo the row moduli M_j.
```

Therefore a target unit `U` with coordinate vector `tau` is in `nu_r(U_r)` exactly when there is an integer vector `alpha` satisfying

```text
C alpha = tau   (coordinatewise modulo M).              (7)
```

**Lemma 9 (congruence lattice).** Let `C` be an integer matrix with `s` output rows, let `M_1,...,M_s` be positive moduli, and let `tau in Z^s`. There exists an integer vector `alpha` satisfying (7) exactly when `tau` lies in the integer lattice

```text
L = col_Z(C) + direct sum_j M_j Z e_j.
```

Hence norm-image membership is decidable by integer Hermite-normal-form lattice membership.

**Proof.** Equation (7) means that `C alpha - tau` is an integer combination of the modular vectors `M_j e_j`. Rearranging shows `tau` is an integer combination of the columns of `C` and those modular vectors. The converse is immediate. ∎

The lattice is full rank because it contains the independent modular vectors `M_j e_j`. Its index in `Z^s` divides `prod_j M_j`, so the product is a valid determinant multiple for modular HNF algorithms. In this application every `M_i` is a power of two smaller than `2r`; consequently matrix entries have `O(log r)` bits, while the product bound has `O(r log r)` bits.

The trivial case `s=0` occurs for `r=1` or for a one-dimensional quotient. The lattice is then the zero-dimensional trivial lattice and membership of the empty target is true.

## 8. Constrained norm preimage in an ideal coset

The remaining subroutine is:

```text
given w,y,h in A_r, decide whether there exists v in A_r such that
    N_r(v)=w   and   v-y in hA_r.                     (8)
```

### 8.1 Unit-norm preimage in a unit coset

First consider the unit form. Let `U,q` be units in `A_r` and let `0<=p<=r`. The question is whether there is a unit `u` such that

```text
nu_r(u)=U   and   u = q mod t^p.                      (9)
```

Use coordinates in the cyclic unit basis. For odd `i<p`, reduction `U_r -> U_p` sends the coordinate `alpha_i` modulo `ord_r(i)` to its residue modulo `ord_p(i)`; both orders are powers of two and `ord_p(i)` divides `ord_r(i)`. Generators with `i>=p` reduce to `1` modulo `t^p`. Therefore the congruence part of (9) is exactly the finite system

```text
alpha_i = chi_p(q)_i   (mod ord_p(i)),   i odd, i<p.  (10)
```

The norm part is the system

```text
C alpha = chi_r(U)      (mod ord_r(j) rowwise).       (11)
```

Combining rows from (10) and (11) is again a coordinatewise integer congruence system and is decided by Lemma 9. An arbitrary integer solution need not initially satisfy the domain exponent bounds. Reducing each `alpha_i` modulo `ord_r(i)` gives a legitimate exponent vector in `U_r`; this reduction does not change the quotient congruence (10), and it does not change the norm output because column `i` of the homomorphism matrix represents the image of a generator of order `ord_r(i)`. Hence no additional domain rows are needed.

If `p=0`, there are no congruence rows and the problem is unconstrained unit-norm membership. If `p=r`, the congruence rows determine all unit coordinates modulo their orders; the combined lattice test still decides whether that unique unit class is a norm preimage. The quotient unit `q` must indeed be a unit modulo `t^p`; in the use below this follows from a valuation equality.

### 8.2 General constrained-preimage theorem

**Theorem 10.** The following case analysis exactly decides (8).

1. **Unit `h`.** The ideal is all of `A_r`, so the answer is ordinary norm membership of `w`.
2. **Zero `h`.** The ideal is zero, so the answer is whether `N_r(y)=w`.
3. **Nonzero nonunit `h`.** Put `k=v_t(h)`, so `1<=k<r` and `hA_r=t^kA_r`.
   - If `w=0`, the answer is yes exactly when

     ```text
     y in t^(min(k,ceil(r/2))) A_r.
     ```

   - If `w` is nonzero and `v_t(w)` is odd, the answer is no.
   - If `v_t(w)=2ell` and `ell>=k`, the answer is yes exactly when

     ```text
     y in t^k A_r
     ```

     and `w` passes the reduced norm-membership test of Lemma 8.
   - If `v_t(w)=2ell` and `ell<k`, the answer is yes exactly when

     ```text
     v_t(y)=ell
     ```

     and, after writing `y=t^ell q` with `q` a unit, the reduced unit problem (9) has a solution in precision

     ```text
     r' = r-2ell
     ```

     with target `U'=c_(r')^(-ell)U`, where `U` is the unit defined by `w=t^(2ell)U` modulo `t^r'`, and congruence precision

     ```text
     p = min(k-ell, r').
     ```

**Proof.** Cases 1 and 2 are immediate. For nonzero nonunit `h`, write `h=t^k u_h` with `u_h` a unit; multiplication by the unit does not change the principal ideal, so the constraint is `v=y mod t^k`.

**Zero target.** By Lemma 7, `N(v)=0` exactly when `v in t^q0A_r`, where `q0=ceil(r/2)`. The question is therefore whether the coset intersection

```text
t^q0 A_r  intersect  (y+t^k A_r)
```

is nonempty. This happens exactly when

```text
y in t^q0 A_r + t^k A_r = t^(min(q0,k))A_r.
```

For a nonzero canonical element this ideal membership is the valuation test; zero also belongs to the ideal.

**Nonzero target.** A norm preimage can exist only if Lemma 7's even-valuation condition holds. Write `v_t(w)=2ell` and factor `w=t^(2ell)U`. By Lemma 8, preimages are precisely elements `v=t^ell u` whose unit part satisfies the reduced unit-norm equation in precision `r'=r-2ell`.

If `ell>=k`, every such `v` lies in `t^kA_r`. Thus the congruence `v=y mod t^k` holds exactly when `y` itself lies in `t^kA_r`; no further restriction on `u` arises.

Now suppose `ell<k`. Since `v` has exact valuation `ell`, the congruence `v-y in t^kA_r` forces `y` to have the same valuation and same leading unit coefficient class. Conversely, if `y` has valuation `ell`, write `y=t^ell q`. The factor `q` is not unique as an element of `A_r`, but two choices differ in the kernel `t^(r-ell)A_r` of multiplication by `t^ell`. For `ell=0`, multiplication by `t^ell` is injective and `q=y` is unique. For `ell>0`, every precision used below is at most `r-2ell<r-ell`; hence in all cases the residue of `q` is well-defined at the required precision. Cancellation of the common factor `t^ell` gives

```text
u = q mod t^(k-ell).
```

Only the coefficients of `u` modulo `t^r'` affect the reduced norm equation: changing `u` by an element zero modulo `t^r'` changes `nu(u)` only in degrees at least `r'`, and multiplication by `t^(2ell)` kills those degrees. Hence the congruence constrains that quotient only through precision

```text
p=min(k-ell,r').
```

If `k-ell<r'`, the higher coefficients of `u` in the norm-determining quotient are unconstrained. If `k-ell>=r'`, all coefficients of the norm-determining quotient are fixed, and coefficients outside that quotient can be chosen on a lift to satisfy any remaining congruence positions without changing the norm. This proves exactness of the reduced unit-coset test. ∎

Theorem 10 covers all possibilities for `w`, `y`, and `h`, including the trivial precision `r=1`.

## 9. End-to-end correctness theorem

The implemented decision procedure is:

1. Validate the public input shape and canonical residue representation, convert from the `X` basis to the `t` basis, and compute `H,y,D,W` at precision `n`.
2. If `H` is a unit, return the norm-membership decision for `W`.
3. If `H=0`, return the result of exact `F2` linear algebra for equation (3).
4. Otherwise set `k=v_t(H)` and `R=n+k`, recompute `H_R,y_R,D_R,W_R` in precision `R` from the lifted original inputs, and return the constrained-preimage decision for `(W_R,y_R,H_R)` in `A_R`.

**Theorem 11 (exactness).** For every valid canonical input, this procedure returns true exactly when equation (1) has a solution `z in R_2`.

**Proof.** Lemma 1 reduces the original equation to `F(z)=0`. Lemma 2 proves the unit-`H` branch, Lemma 3 proves the zero-`H` branch, and Lemma 5 proves the lift in the nonzero nonunit branch. The lifted question is exactly the constrained-preimage problem decided correctly by Theorem 10. The substeps of Theorem 10 use valuation stripping (Lemmas 7 and 8), the cyclic unit decomposition (Lemma 6), exact coordinate extraction, and congruence-lattice membership (Lemma 9). ∎

The algorithm is a decision procedure only. It does not output a consistent witness `z`.

Implementation correspondence:

- `t_gram_completion` computes the quantities in Lemma 1;
- `affine_H0_consistent_t` implements Lemma 3;
- `exact_consistency_t` implements the branch dispatch and precision lift of Lemmas 2, 3, and 5;
- `unit_coordinates` and `reconstruct` implement the cyclic-coordinate extraction of Lemma 6;
- `norm_membership` implements Lemmas 7 and 8 plus unit-image lattice membership;
- `_unit_norm_in_coset` implements the combined congruence system in Section 8.1;
- `norm_preimage_congruence` implements the case analysis of Theorem 10.

## 10. Edge cases

The proof and implementation-facing semantics include the following edge cases.

1. **`n` must be a positive power of two.** This is essential for the original identification `F2[X]/(X^n+1)=F2[t]/(t^n)`. The auxiliary lift precision `R=n+k` need not be a power of two.
2. **Canonical inputs.** Elements are residues represented by coefficient vectors of length `n`. Both the public `X`-basis entry point and the internal `t`-basis decision routine validate canonical bitmasks in the current implementation; lifting means zero-padding those canonical representatives to higher precision. Inputs outside the validated canonical range are rejected rather than covered by the decision theorem.
3. **`m=0`.** Empty sample lists are valid mathematically. Then `H=1`, `y=0`, `D=E`, `W=E`, and the algorithm decides whether `E` is a norm.
4. **`n=1`.** The ring is `F2`. There is no nonzero nonunit, the unit group is trivial, and all lattice matrices have dimension zero. The trivial zero-dimensional lattice test is affirmative.
5. **`H=0` and `y=0`.** The affine equation becomes `0=D`; the span test handles this without a special case.
6. **Nonzero nonunit `H`.** Its valuation satisfies `1<=k<=n-1`, so the lift precision satisfies `n+1<=R<=2n-1`. The low valuation is stable under lifting because the low `n` coefficients are unchanged.
7. **Zero norm target in the constrained solver.** The zero-norm elements form the ideal `t^(ceil(r/2))A_r`, not merely the singleton zero. Coset intersection is therefore an ideal-sum test.
8. **Odd valuation of nonzero `w`.** Such a target is never a norm.
9. **The boundary `ell=k`.** It belongs to the unconstrained-in-the-unit case: both `v` and `y` must be zero modulo `t^k`, and no unit-coset restriction remains.
10. **The cap `p=min(k-ell,r-2ell)`.** This cap is essential. The norm depends on the unit only modulo `t^(r-2ell)`, while the original congruence may mention higher coefficients; those higher coefficients are free on a lift and do not affect the norm.
11. **Characteristic two.** Additive inverses are unnecessary and omitted throughout; `x+y` and `x-y` coincide.

## 11. Complexity analysis

Let `N=(m+1)n` denote the input size up to constant factors. The lifted precision is bounded by

```text
R = n+k <= 2n-1 = O(n).
```

### Binary local-ring arithmetic

Counting coefficient operations over `F2` in the deliberately unoptimized implementation:

- multiplication in `A_r` costs `O(r^2)`;
- inversion of a unit by the finite geometric series costs `O(r^3)`;
- the current implementation of `sigma` precomputes the images of powers using `r` multiplications, hence costs `O(r^3)`;
- one norm therefore costs `O(r^3)`;
- conversion of one canonical `X`-basis element to the `t` basis costs `O(n^3)`;
- completion at precision `r` costs `O((m+1)r^3)`;
- constructing and solving the affine system in the zero-`H` branch costs at most `O(n^4)` with the current naive column construction.

For unit coordinates, exponentiation costs `O(r^2 log r)` because cyclic orders are powers of two of size `O(r)`. Recursive coordinate extraction costs

```text
O(r^3 log r)
```

coefficient operations: the recursion halves the precision, and the dominant level uses at most `O(r)` bounded-power computations. Building the norm matrix for all `O(r)` cyclic generators costs

```text
O(r^4 log r).
```

The same bound covers construction of the constrained unit-coset system.

### Integer lattice step

The congruence systems have `O(r)` rows and columns. Moduli and coordinate entries are powers of two or residues bounded by `O(r)`, hence have `O(log r)` bits. The determinant multiple `prod M_j` supplied to a modular HNF algorithm has `O(r log r)` bits. Exact integer lattice membership by Hermite or Smith normal form is polynomial in the matrix dimension and entry bit length. Therefore the lattice step is polynomial in `r`, and hence in `N`.

Outside the normal-form subroutine, converting the coefficient-operation model to a conservative bit-operation bound adds at most a factor `O(r)` for packed `r`-bit integers. Thus the non-lattice work is at most

```text
O((m+1)n^4 + n^5 log n)
```

bit operations in a deliberately loose packed-bit estimate. In terms of `N`, this is polynomial (crudely subsumed by `O(N^5 log N)`), and the exact-integer normal-form step is polynomial as well. Hence:

**Theorem 12 (polynomial time).** Exact rank-one mod-2 quadratic consistency is decidable in deterministic polynomial time in `(m+1)n` for valid canonical inputs.

These bounds are proof-of-polynomial-time bounds, not optimized complexity claims. The prototype recomputes `sigma` matrices and generator data, uses schoolbook multiplication, and relies on a general-purpose computer-algebra library. Much better practical complexity should be possible, but no optimized asymptotic guarantee is asserted here.

## 12. Implementation-portability assumptions and audit boundary

The mathematical algorithm requires only an exact integer lattice-membership subroutine. The current Python prototype has the following implementation-specific dependencies.

1. **SymPy column-HNF convention.** `_congruence_hnf` passes the matrix whose columns generate

   ```text
   col_Z(C) + direct sum_j M_j Z e_j
   ```

   to `sympy.matrices.normalforms.hermite_normal_form`. The membership test assumes that the returned matrix is the column-style HNF in the rightmost pivot-column arrangement used by current SymPy: after removal of zero columns, the full-row-rank result is a square upper-triangular matrix whose columns generate the same lattice. Back substitution then decides membership by integrality. The implementation now fails loudly if the shape, positive diagonal or upper-triangular orientation is not as expected, and `requirements.txt` pins the tested SymPy version. Lattice equality itself remains a library-behavior assumption. The zero-dimensional trivial lattice is now special-cased before invoking the matrix library; mathematically its membership answer is always true. This case occurs not only at precision one but whenever a reduced nonzero target has top even valuation in odd precision.

2. **Modular `D` behavior.** The prototype passes `D=prod_j M_j`. Mathematically this is a positive multiple of the lattice determinant/index because the lattice contains `diag(M)`. Correct use still depends on SymPy's documented behavior for rectangular full-row-rank input and for the modular-HNF path.

3. **No portable abstraction layer.** A library-independent implementation should explicitly select or implement a column HNF, verify the returned lattice basis/orientation, or use a Smith-system solver with a specified transformation convention. The orientation assertion in `smith_solve_integer` is a useful internal check but is not the production lattice path.

4. **Exact arithmetic.** The proof assumes exact arbitrary-precision integer arithmetic and exact `F2` bit arithmetic. It does not address floating-point behavior because none is used.

5. **Valid-input contract.** The theorem applies to canonical residue inputs and equal-length finite sequences. The public wrapper and `exact_consistency_t` validate bitmask range, dimension, and sequence-length compatibility. Lower-level ring, unit, and lattice helpers are not defensive public APIs and must be called with the precisions and units required by their documentation.

6. **Software audit status.** The mathematical algorithm has now been written out completely, and the static mathematical audit found the branch reductions, ideal arithmetic, unit decomposition, valuation stripping, and lattice reduction correct for valid inputs. That is distinct from a full independent line-by-line audit of the executable Python code and its SymPy-version-dependent normal-form behavior. Brute-force agreement in finite dimensions is supporting evidence, not part of the proof.

Subject to those software qualifications, Theorems 11 and 12 justify calling exact rank-one mod-2 quadratic consistency a proved polynomial-time decision problem. They do not prove any distribution-specific random-pass probability or distinguishing advantage.

## 13. Correctness-validation update

After the proof note was written, the implementation was subjected to a branch-aware correctness audit. The audit is software validation, not part of the mathematical proof.

1. **Integrated exhaustive test.** All `1,048,576` rank-one two-sample instances at `n=4` were compared with independent brute-force existence. There were zero mismatches. Branch coverage was nontrivial: `524,288` unit-`H`, `262,144` zero-`H`, and `262,144` nonzero-nonunit-`H` cases; all nonzero-nonunit cases had valuation `k=2`, the only attainable positive valuation at that precision.
2. **Non-power precision oracle tests.** The constrained norm-preimage oracle agreed exhaustively with brute force for all `32,768` triples at precision `r=5` and all `262,144` triples at precision `r=6`. These tests cover valuations outside the power-of-two-only self-tests and include both `ell<k` and `ell>=k` strata.
3. **Representation and affine microtests.** Multiplication, conjugation, norm and inverse conversion between the `X` and `t` bases reported zero failures at `n=4`. The affine `H=0` solver agreed with exhaustive brute force.
4. **Precision-one edge case.** The public solver agreed with brute force for all `m=0,1,2` inputs at `n=1`.
5. **Negative control.** Replacing the lifted precision `n+k` by the unlifted precision `n` in the nonzero-nonunit branch produced `2,812` errors among the first `20,000` checked nonunit cases. Thus the audit can detect the principal precision-lift mutation and the lift is not incidental.
6. **Artifacts.** `experiments/audit_exact_consistency.py`, `results/exact_consistency_correctness_audit.json`, and `results/exact_consistency_correctness_audit_log.txt`.

Remaining software caveat: these tests do not replace a line-by-line audit of SymPy's rectangular/modular column-HNF behavior or a second independent implementation of the lattice oracle. They do close the main branch-coverage, conversion, affine, non-power-precision and precision-lift gaps identified in the earlier validation audit.
