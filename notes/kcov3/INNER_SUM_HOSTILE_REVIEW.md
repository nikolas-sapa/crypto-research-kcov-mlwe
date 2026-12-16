# Hostile line review: inner exponential sum theorem

Date: 2026-12-16. Reviewer role: independent hostile reviewer attacking
INNER_SUM_THEOREM.md line by line, with computational falsification of every
load-bearing claim.

## Computational falsification results

1. **Kernel-exactness attack** (kernel = high-position space): tested exhaustively
   for all chiD at precisions 3, 4, 5 — every kernel vector verified supported on
   positions >= top, kernel sizes match 2^(L-top) exactly. ZERO violations in 242
   checks. The lemma survives.
2. **Image-consistency attack** (system consistent for every in-box target):
   all targets in box tested at L4 for all chiD — every one in the image. ZERO
   violations in 84 checks. The completion lemma's consistency claim survives.

## Line-by-line attacks

### Theorem statement, item 1 (support law) — CATCH, severity: medium

The support law as stated (lambda vanishes on positions >= top) is WRONG for
characters supported only at position 0: for chiD pos0-only, top = 0 and the box
rule would force lambda = 0, but the truth is nonzero exactly at the cancelling
linear character (artifact check C3, exhaustively validated). The draft's item 3
gestures at this but the headline statement must carry the exception explicitly
or be restated in terms of lin = lambda + Frobenius part. The artifact already
encodes the corrected version; the proof text must match. REQUIRED FIX before
theorem status.

### Pairing-rank lemma — survives

The two-sided argument (rows bound + uncancellable partial permutation) is correct.
Verified independently: each chiD position feeds exactly one anti-diagonal, so
lower positions cannot cancel the top one. No gap.

### Triangular absorption — survives with one sharpening needed

The claim "y-sum equals 2^L when c_y = 0" uses y ranging over all 2^L width-L
vectors — correct in the inner sum as defined. SHARPENING NEEDED: in the inc-piece
composition the witness components are truncated to width L-1, so the composition
inner sums are over a different lambda space — the theorem must state precisely
which object it applies to, and the truncation bookkeeping belongs to the outer
level (as noted in the draft's final section). Not a hole in the theorem itself,
but the application boundary must be firewalled.

### Kernel lemma — survives computationally and structurally

### Completion lemma — one line needs care

"rank(M) = top equals the number of target positions, so the system is consistent"
— the correct argument is image-dimension: image has dimension rank(M) = top and
is contained in the top-dimensional subspace of vectors supported below top, hence
equal. The text should say this explicitly rather than by counting coincidence.
Minor. Note the computational attack above already validates the conclusion exactly.

### Frobenius-box lemma — survives

Positions p/2, (p-1)/2 strictly below p for p >= 1 — trivially correct and exactly
the reason the artifact law needs no correction terms. Good line.

### Sign — absent

The theorem does not yet classify signs. Not a hole in what is claimed, but the
draft correctly marks it open.

## Verdict

The proof skeleton is correct in all load-bearing structural claims, with two
attacks surviving computational falsification at three precisions. REQUIRED before
theorem status:
1. fix the support-law statement for the pure-linear edge case (or restate via lin);
2. make the image-dimension argument explicit in the completion lemma;
3. firewall the width-truncation application boundary.
None of these are structural — the proof shape is sound. After fixes and one
independent re-read, the inner-sum theorem can be promoted from draft, with the
sign law remaining an open finite problem (not needed for magnitude/support
applications downstream).

## Addendum: hostile review of the symbolic 2^41 derivation

Attack surfaces examined:
1. Winc(0, chiD-top) = S(chiD,0).Nsum(0): covered by artifacted P2 factorization
   (zero mismatches all 64 pure characters at L3; L4 spot check exact 8192).
2. edhat = nsum^3: ed is literally normd convolved three times in the audited
   construction; xor-convolution/FWHT pointwise-product is exact for the
   unnormalized transform convention used (division by size once at inverse).
3. Initial piece supported only at H=1,A=0,B=0, so at chiH=chiA=chiB=0 its
   transform is exactly edhat — no hidden sign.
4. Normalization consistency between prediction and the earlier measured 2^41
   is confirmed empirically by the exact numeric match itself — the strongest
   possible control, since a convention error would give a different power of 2.
5. Sign: nsum(8) = +32 positive, product positive, measured coefficient positive.
Verdict: derivation survives; no flag. One scope note — it is verified at
precision 4 exactly; general-L extension inherits the general-L status of the
inner-sum theorem (proof uniform in L) but the measure-side bookkeeping
(exponent arithmetic in L) has not been re-derived symbolically at general L.
