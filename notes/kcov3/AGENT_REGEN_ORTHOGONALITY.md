# Regeneration transport, orthogonality, and geometric deletion

Date: 2026-12-16. Machine-readable companion: `results/agent_regen.json`.

Status: exact finite algebra at precision 4 for the input measure, plus exact automaton direction data through parent width 5. This decodes the finite transport mechanism substantially further, but is not yet a general-`L` proof.

## Verdict

- Controls reproduce exactly: cache mass `2^56`; the transition `3->4` has eight v1 regenerating parents, exactly 8 death-positive lifts each, all probability `1/2`.
- The regeneration hyperplane is an exact strip-pullback. If a stratum-`v` parent at width `L` strips to a unit state `S=(U,X,Y,Z)` at width `m=L-v`, then its full lift hyperplane, including the affine constant, is exactly the positive-lift hyperplane of `S`: 664/664 row instances checked, zero mismatches.
- The direction law is now classified over the audited widths. Write `alpha=X0=A[v]` and `beta=Y0=B[v]`. In physical digit order `(dd,a,b,h)`,

  ```text
  dd XOR (beta XOR eps_m) a XOR alpha b XOR alpha h = c(S,m),
  eps_m = 1 iff m=2, else 0.
  ```

  Thus the previously recorded complement is not a mysterious width drift: it is the width-2 boundary law of a death-positive unit parent. At `m>=3` the uncomplemented canonical law `(dd,a,b,h)=(1,beta,alpha,alpha)` is exact at `m=3,4`.
- Mass transport is Fourier-forced. Every biased digit marginal appearing in the transport rows is the singleton `dd` character of magnitude `2^37`. Every selected lift coset needed to kill it is transverse to it: biased-support intersection with the constraint rowspace is empty in all rows. Empty-support parents can and do use `dd`-constant cosets.
- The geometric deletion recursion is now explicit at point-mass level: the `E^3` digit branch cancels inside injections, the `E^2` center asymmetry cancels in the birth pair, and the `E` shared term is cancelled at v1 by a norm-graph low-digit split.

## Controls

Input: `work/dist4_measure.pkl`, SHA-256

```text
cb4988be82f8bda97f12059f38dde651eff4c40f21b4f687b605b3ea5b9b4256
```

Packing and digit convention used below:

```text
H bits 0..3, A bits 4..6, B bits 7..9, D bits 10..13
lift tuple = (dd,a,b,h), integer = dd + 2a + 4b + 8h
```

Note on conventions: `verify_regeneration_law.py` internally packs its four-bit census pattern with bit1=`b` and bit2=`a`. Every direction in this note and JSON is converted to the physical order `(dd,a,b,h)`. This permutation explains several otherwise confusing integer normals; the textual equations are the reliable form.

Regeneration census controls:

| stratum/width | unit width `m=L-v` | REGEN parents | lifts/parent |
|---|---:|---:|---:|
| v1,L3 | 2 | 8 | 8 |
| v2,L4 | 2 | 8 | 8 |
| v3,L5 | 2 | 8 | 8 |
| v1,L4 | 3 | 64 | 8 |
| v2,L5 | 3 | 64 | 8 |
| v1,L5 | 4 | 512 | 8 |

The v1 REGEN count chain is `8 -> 64 -> 512`, as recorded in `regeneration_law.json`.

Precision-4 death-positive chain controls from the cache:

| v | count | death probability | mass fraction | uniform-count fraction | ratio |
|---:|---:|---:|---:|---:|---:|
| 1 | 64 | `1/2` | `1/256` | `1/256` | `1` |
| 2 | 8 | `1/2` | `9/16384` | `1/2048` | `9/8` |
| 3 | 2 | `1/4` | `73/524288` | `1/8192` | `73/64` |

## Direction law decoded as a strip-pullback

For every REGEN parent `P=(H,A,B,D)` at `(v,L)`, define its stripped unit shadow

```text
S = P/2^v = (U,X,Y,Z) at precision m=L-v.
```

The audit compared not merely normals but the entire affine hyperplane `(normal,constant)` of `P` to the positive-lift hyperplane of `S`:

| unit width `m` | stripped unit parent death | row instances | mismatches |
|---:|---|---:|---:|
| 2 | `1/2` | 24 | 0 |
| 3 | `0` | 128 | 0 |
| 4 | `0` | 512 | 0 |

So the width dependence lives entirely in the stripped unit problem. Once `S` is known, valuation stripping transports the automaton equation unchanged back to `(v,L)`.

### Exact direction table

Physical tuple order is `(dd,a,b,h)`. The constant `c` is state-dependent and handled below.

| `m` | `(alpha,beta)` | normal `(dd,a,b,h)` | equation |
|---:|---|---|---|
| 2 | `(0,0)` | `(1,1,0,0)` | `dd XOR a = c` |
| 2 | `(0,1)` | `(1,0,0,0)` | `dd = c` |
| 2 | `(1,0)` | `(1,1,1,1)` | `dd XOR a XOR b XOR h = c` |
| 2 | `(1,1)` | `(1,0,1,1)` | `dd XOR b XOR h = c` |
| >=3, measured 3 and 4 | `(0,0)` | `(1,0,0,0)` | `dd = c` |
| >=3, measured 3 and 4 | `(0,1)` | `(1,1,0,0)` | `dd XOR a = c` |
| >=3, measured 3 and 4 | `(1,0)` | `(1,0,1,1)` | `dd XOR b XOR h = c` |
| >=3, measured 3 and 4 | `(1,1)` | `(1,1,1,1)` | `dd XOR a XOR b XOR h = c` |

Hence:

- `v1/L3`, `v2/L4`, and `v3/L5` all share the width-2 unit boundary law.
- `v1/L4` and `v2/L5` share the width-3 canonical law.
- `v1/L5` confirms the same canonical law at width 4.
- The old “valuation-position law fails at v1/L4” statement is resolved by separating two different unit-width cases: the complemented rule is the `m=2` boundary rule; the uncomplemented rule is the `m>=3` fiber-tail rule.

### Width-2 boundary algebra

At unit width `m=2`, write

```text
U = 1 + u q,   alpha = X0,   beta = Y0,
child witness x = alpha + q xi,  y = beta + q eta.
```

On the exact eight-state unit base class, direct black-box evaluation of the automaton gives two exact Boolean polynomials, checked on all 512 assignments with zero mismatches:

```text
E = u*beta XOR u*alpha*beta XOR dd XOR beta*a XOR alpha*b XOR alpha*h XOR xi

O = beta*h XOR alpha*beta*h XOR u*xi XOR u*beta*xi XOR b*xi
    XOR eta XOR u*alpha*eta XOR a*eta XOR xi*eta.
```

`E` is the acceptance bit at `q^2`; `O` is the next obstruction bit at `q^3`. Eliminating `xi` gives the coefficient of `eta` in `O`:

```text
1 XOR dd XOR a XOR u*alpha XOR u*beta
  XOR a*beta XOR b*alpha XOR h*alpha XOR u*alpha*beta.
```

Death positivity requires this coefficient to vanish, giving exactly

```text
dd XOR (1+beta)a XOR alpha*b XOR alpha*h
  = 1 XOR u*(alpha XOR beta XOR alpha*beta).
```

This proves both the width-2 direction and its constant formula on the boundary base class. The `a` coefficient `1+beta` is a genuine boundary obstruction coefficient, not an indexing mistake.

### Unit fiber-tail structure for `m=3,4`

The larger-width mechanism is the flat-obstruction-stratum mechanism. In the measured unit base fibers, all witnesses share the degeneracy low bits, and exactly one obstruction stratum refines flatly.

- **m=3.** The fixed witness `x` digits are

  ```text
  xw0 = X0,   xw1 = X1 XOR U1*X0.
  ```

  The witness `y` low digit is `Y0`; its top digit is the one-dimensional fiber tail. Parent obstruction is `tail XOR kappa`. Exact constant formula, zero mismatches on all 64 unit states:

  ```text
  c = kappa XOR 1 XOR Y1 XOR U1*Y0.
  ```

- **m=4.** The fixed witness digits are

  ```text
  xw0 = X0, xw1 = X1 XOR U1*X0;
  yw0 = Y0, yw1 = Y1 XOR U1*Y0;
  ```

  and the two top witness digits `x2,y2` are free. Parent obstruction is `x2 XOR kappa`. Exact constant formula, zero mismatches on all 512 unit states:

  ```text
  c = kappa XOR 1 XOR U1*X0 XOR U2*X0 XOR U1*X1 XOR X2.
  ```

Here `kappa` is the parent obstruction bit evaluated at the canonical tail-zero witness. The JSON artifact records the exact finite tables and the ANF forms. A closed all-width formula for `kappa` remains open.

## Spectral orthogonality / transport

Let `m_lift(x)` be the exact 16-point digit marginal of a parent cylinder, and let `S=t+V` be a selected affine lift coset. Its mass is

```text
sum_S m_lift(x)
  = |S|*R*2^42 + sum_chi C_chi sum_S (-1)^(chi.x),
```

where `R` is the parent cylinder ratio. A nonzero character contributes zero exactly when it is nonconstant on `V`; equivalently its index is outside `V-perp`, the selected constraint rowspace.

The exact digit-marginal support in all transport rows is one-dimensional:

| parent class | parent ratio | nonzero digit character | selected coset neutrality |
|---|---:|---|---|
| boundary `(0,0,0,0)` | `73/64` | `dd`, `+2^37` | `a=0,b=0,h=1`; one `dd=0`, one `dd=1` |
| v2 birth `(4,0,0,0)` | `73/64` | `dd`, `+2^37` | `a=0`, `dd XOR h=1`; balanced |
| v1 `(2/6,0,0,0)` | `55/64` | `dd`, `-2^37` | `dd XOR a=1`; balanced |
| all other measured transport parents | `57/64` or `9/8` or `71/64` | none | trivial; `dd`-constant cosets can occur |

Every selected mass equals the selected uniform prediction times the parent ratio exactly:

```text
selected ratio = parent-cylinder ratio
```

for all 11 distinct parent rows in the audit.

The full-measure orbit behind the `dd` marginal is also exact. For the base character packed bit `e13` and the 1024-character annihilator orbit:

- the surviving effective backbone has exactly 64 characters;
- the conditions are `b1=1, h1=1, h2=0, d2=h0`;
- every backbone coefficient is `+2^41` before center phase;
- the backbone sum is `+2^47`, giving normalized digit coefficient `+2^37`;
- the other 832 nonzero orbit coefficients sum to exactly zero.

Important negative result: the selected cosets are **not** literally the kernel/annihilator cosets of the biased characters. If a character were constant on the selected coset, it would not cancel. The correct condition is transversality: the support must have zero intersection with the constraint rowspace. Also, a universal equal-`dd` rule is false; `dd`-constant selected cosets occur precisely when the parent has zero `dd` coefficient.

## Geometric deletion recursion

Use `E=1/8`, so in units of `1/512`:

```text
E=64/512,  E^2=8/512,  E^3=1/512.
```

Exact point-mass coefficient table:

| v | class | multiplicity | ratio | coefficients of `(E,E^2,E^3)` |
|---:|---|---:|---:|---|
| 3 | boundary `dd=0` | 1 | `585/512` | `(+1,+1,+1)` |
| 3 | boundary `dd=1` | 1 | `583/512` | `(+1,+1,-1)` |
| 2 | birth `D0`, `dd=0` | 2 | `585/512` | `(+1,+1,+1)` |
| 2 | birth `D0`, `dd=1` | 2 | `583/512` | `(+1,+1,-1)` |
| 2 | birth `D4` | 4 | `71/64` | `(+1,-1,0)` |
| 1 | stripped `(x0,y0)=(0,0)`, `dd=0` | 8 | `439/512` | `(-1,-1,-1)` |
| 1 | same class, `dd=1` | 8 | `441/512` | `(-1,-1,+1)` |
| 1 | stripped `(0,1)` | 16 | `57/64` | `(-1,+1,0)` |
| 1 | stripped `x0=1` classes | 32 | `9/8` | `(+1,0,0)` |

Weighted sums:

```text
v3:  (2,2,0)  over 2 points   -> mean 1+E+E^2 = 73/64
v2:  (8,0,0)  over 8 points   -> mean 1+E     = 9/8
v1:  (0,0,0)  over 64 points  -> mean 1
```

The deletion mechanism is therefore:

1. **E^3 is the dd digit-bias carrier.** It appears only as a half-difference inside `dd`-biased cylinders and is killed by equal `dd` multiplicity/spectral transversality.
2. **E^2 is the center-dependent zero-mode asymmetry carrier.** At v2 the birth pair has one `d2=0` plus center and one `d2=1` minus center, equal multiplicity, so `+E^2` and `-E^2` cancel.
3. **E is the shared zero-mode carrier.** At v1 the stripped `m=2` norm graph has `Z0=x0`, `Z1=y0`. Consequently:
   - `x0=0,y0=0`: `1-E-E^2`, two H-unit copies;
   - `x0=0,y0=1`: `1-E+E^2`, two H-unit copies;
   - `x0=1`: `1+E`, four H-unit copies.
   The exact identity is the recorded

   ```text
   2(-E-E^2) + 2(-E+E^2) + 4(+E) = 0.
   ```

Thus the geometric sum is not produced by multiplication. It is produced by transporting a plus-injected boundary class and then deleting one carrier level at each valuation descent through exact sign/multiplicity balance.

## Boundary injection: why plus

The precision-4 boundary birth states are

```text
(H,A,B,D) = (8,0,0,0) and (8,0,0,8).
```

Both truncate to the same zero precision-3 center `(0,0,0,0)`, with selector

```text
h=1, a=0, b=0, dd free.
```

At the zero center all phase bits controlling the two zero-mode carriers vanish, so both signs are plus:

```text
R = 1 + E + E^2 = 73/64.
```

The `dd` pair inside that cylinder supplies the next half-difference:

```text
dd=0: 585/512 = 1+E+E^2+E^3
dd=1: 583/512 = 1+E+E^2-E^3.
```

The alternative `D4` center is not a boundary parent at this transition: the only nonzero birth `D` digit is the new top digit and truncates away. Therefore the injection is forced onto the plus-sign zero center.

## Negative knowledge / remaining gaps

- The finite orthogonality theorem is proved exactly for the measured support, but it is a **one-character support theorem** at precision 4. It does not yet prove the general multi-character annihilator statement.
- The affine constants are nonlinear Boolean functions of parent digits. Exact finite formulas are now known at `m=2,3,4`; a closed all-width `kappa`/flatness theorem remains missing.
- The direction law is classified through unit width 4 and is strip-invariant, but `m>=5` remains unmeasured.
- Mass-ratio and Fourier statements are precision-4 cache facts only. Width-5 direction data are automaton statements, not measure statements.
- The canonical unit tables are stored in `results/agent_regen.json`; SHA-256 of their canonical JSON encoding is `806ed2c0d53ad5b91050cd99fb9a9d7e4c464fb3bb2778db1b9334f8f51fcc0f`.
