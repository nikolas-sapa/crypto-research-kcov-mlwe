# Hostile line review: Lemmas S/E (critical stripping)

Date: 2026-12-16. Reviewer role: independent hostile reviewer attacking the proof
skeleton in INVLIM2_CRITICAL_STRIPPING.md line by line. Verdict per step recorded
honestly. This review does not change the machine-validation status; it assesses
the PROOF TEXT.

## Step 1: compensation coefficients reduce to constants

Claim: H even forces lift-compensation coefficients c0=B0, c1=A0.
Attack: the compensation coefficients in the lift equation are
c0 = B0 ^ H0.z1[0], c1 = A0 ^ H0.z0[0]. With H0=0 these reduce correctly.
VERDICT: correct, trivially. Note the reduction uses only H0=0, not full evenness —
fine as stated.

## Step 2: nonzero (c0,c1) implies some lift exists

Claim: if (c0,c1) != (0,0), the form (c0 e1)^(c1 e0) attains both values, so a lift
cancels the obstruction.
ATTACK — SEMANTIC HAZARD: the argument is per-witness. It proves each fixed witness
lifts for some (e0,e1), which is the correct semantics of the stateless
digit-extension degeneracy test. However the text must never be read as saying
anything about uniform-over-witnesses lifting, which is the automaton death event.
The c9dd1a7 correction (death probability 1/2 not 1) is exactly this hazard
materialized. Within stateless semantics: correct. VERDICT: correct but must carry
the semantics warning permanently. The algebra "(c0,c1) nonzero linear form in
(e0,e1) is balanced" is a one-line fact, correctly stated, but should be written
for general width explicitly — currently implicit.

## Step 3: acceptance forces even D

Claim: with H,A,B even, the witness equation forces D even.
Attack: in xor-digit arithmetic "even" means bottom digit zero. Bottom bit of F is
D0 ^ (H0.N0) ^ 0 since qmul(2,.) shifts. With H0=0: bit = D0, so F=0 forces D0=0.
VERDICT: correct, but the text should say "bottom digit" not "even" to avoid
integer-arithmetic misreading. Also note: this shows D even only when a witness
EXISTS (acceptance) — correctly stated.

## Step 4: exact stripping of all-even states

Claim: stripping divides the witness equation exactly by q and fibers reduce.
ATTACK — THE REAL GAP: division of the equation by q is trivially correct. But
fiber reduction is NOT a consequence of equation division alone. Witnesses z at
width L-1 reduce modulo q^(L-2); the claim requires (a) every witness of the
stripped system lifts back, (b) reductions land exactly on stripped witnesses.
There is a width-indexing subtlety: the witness width shrinks because the
coefficient precision shrinks, and the cross-term bookkeeping 2(A z1 ^ B z0)
interacts with the width boundary. The memo itself flags this as "width-reduction
bookkeeping open". Machine-validated exhaustively at precision 4->3 (1024 even
states) and through precision 5, so the FACT is solid at small width; the PROOF
for all widths is absent. VERDICT: fact machine-validated; general proof missing —
this is the principal gap of Lemma S.

## Step 5: iteration to unit stratum

VERDICT: valid conditional on step 4, termination at width boundary must use the
unit norm-image criterion — correctly flagged in the memo.

## Sharpened characterization (critical <=> A0=B0=0 AND obs(z)=1 forall z)

Machine-validated zero-mismatch at precision 4 (2911 states) and 5 (49,503 states).
ATTACK: the characterization is a finite-precision empirical equivalence. The
forward implication has the step-2 argument behind it; the reverse (obs=1 for all
witnesses implies criticality) additionally needs that the coefficient digits
(h,a,b,d) cannot rescue the obstruction — which is FALSE in general (that is the
c9dd1a7 correction!) but is correct for the STATELESS digit-extension semantics.
VERDICT: correct only within stateless semantics; the memo does carry the
correction but the characterization's semantics boundary should be stated in one
place at the top, since readers will otherwise misapply it.

## Overall assessment

- Algebraic core (division by q, evenness chain): sound, low-risk.
- Principal gaps: (1) fiber-reduction proof for all widths; (2) per-witness vs
  automaton semantics hazard must be firewall-marked; (3) digit-invisibility bound
  load-bearing for inheritance is validated numerically (8000 cases, zero failures)
  but its proof is not in this document.
- Nothing here yet touches the weighted ladder law; that is correctly deferred to
  the automaton/mass analysis in INVLIM2_PROOF_ARCHITECTURE.md.

Recommendation: accept as machine-validated finite mechanism with exactly the
three flagged gaps; do not cite as a general theorem until the fiber-reduction
proof is written.
