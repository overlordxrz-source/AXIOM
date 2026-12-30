# CHART for the next agent

Read [the question](../../research/preregistrations/CHART.md) and [the theorem](../../research/foundations/H1/CHART.md) before reusing a result. Run `python3 -B formal/VC/check.py` from the repository root. Uses the locally installed Lean version pinned here with Std only. No package retrieval or shared build cache. Compare [recorded output](../../results/CHART/replay.log).

| Claim | What the named Lean result gives | What still needs justification |
|---|---|---|
| linear_criterion | A fixed safe linear denominator exists iff the image misses a direction | A and B never both zero on the requested states |
| quadratic_safety | The sum of squares is safe given Regular and SquareLaw | SquareLaw is an explicit field assumption. Over the reals a nonzero square is positive |
| derivatives89 | Two polynomial identities for the stated vector field | Interpreting the source, differentiation rules and conservation |
| coverage89 | Every direction is hit on the anti-diagonal | 2 nonzero and square roots of r²+2 exist for all r. True over the reals |
| obstruction89 | No uniform linear denominator on that line | Apply to a larger set by restriction |

[Spec](Spec.lean) → [Proof](Proof.lean) and [Examples](Examples.lean) → [Audit](Audit.lean). The four statements and tests were pinned at b1b35d48 before the proofs. The examples include full coverage, rational witnesses with pointwise choices but no uniform choice, two axes with a common choice, and field values. The checker rebuilds from source and verifies the reported axiom lists. Its three changed copies test sensitivity to a sign, direction matching and quantifier order. Rejection means the original examples no longer check as written. It is not a proof of semantic correctness. In particular negating a coordinate can preserve coverage while changing a specified witness.

If Spec or the examples change, the hash check stops replay. Reopen the dependent claims and compare with the source by hand before updating the hashes. Treat a changed proof as pending replay and independent review. This is a local drift check, not a security boundary or automatic invalidation of other notes.

The real-field interpretation, classification of all rational invariants, degree lower bounds, continuous extension argument and comparison with KEEP are **written mathematics**. Never cite Lean as checking them. Source-reading mistakes, failed experiments and open research decisions still belong in the handoff and experiment index.
