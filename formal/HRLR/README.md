# HRLR in Lean

## VOLTAGE, the error-free part ([voltage/](voltage/))
Written proof: [VOLTAGE](../../research/foundations/H1/VOLTAGE.md). [Statements](voltage/Spec.lean) committed at e150335f **before any Lean proof**, all six proved exactly as fixed ([Proof](voltage/Proof.lean)). [Independent review](../../research/reviews/REVIEW_VOLTAGE_LEAN.md): pass, 31 December 2026; its corrections are worked in here. Std only, Mathlib stays unopened. Nearest: [BALANCE core](../VC/README.md).

Walks have n ≥ 3 states (OneReply: any n), never stay put, and every state can reach every other. A question is "a before b?", its reply the whole list of numbers, one for each starting state.

| Claim | What Lean gives |
|---|---|
| OneReply | every question has exactly one reply |
| PanelDetermines | a panel of questions fixed in advance determines every walk exactly if it stays connected when any one label is taken away |
| PanelDecides | the same panels, and no others, always fix whether the walk is a resistor network (that they fix it, not how to compute it) |
| NetworkIsBalance | a network exists exactly if positive weights balance every step with its return |
| CycleEnough | the circle of n questions is a good panel, so by PanelDetermines n questions suffice |
| NeedsN | for each n ≥ 3 there is a walk on which every always-right solver asks at least n questions, however it chooses; other walks may need fewer |

Added after the proofs ([Audit](voltage/Audit.lean); all but the first by the reviewer): `n_enough` an always-right solver with exactly n questions exists, so NeedsN is not empty · `voltages` "network" may be read as in the note, the replies are exactly its voltages · `needs_distinct` repeated and reversed questions do not help · `same_turn`, `finishes` · examples over the rationals: the 3-ring is a walk without a network, and there two questions already show it.

**Not in Lean:** that the replies are hitting probabilities; minimum panels being only cycles, and their number; the dimension formula; uniqueness of the network up to scale; the recovery procedure; everything about wrong replies; the transfer to opinions.

**How the hard direction goes.** Row i of P minus row i of Q is a combination z of the rows of 1−P. One chosen row o is a combination of the others, so z can be made 0 at o. Each reply to a pair avoiding i carries this zero from one end to the other, so z vanishes everywhere but at i, and there too since no walk stays put. The note counts ranks and uses a positive stationary row; here neither is needed, only that row o depends on the others. That a reply exists is proved by algebra as well.

**Check:** `python -B formal/HRLR/voltage/check.py` ([output](../../results/VOLTAGE/lean_after_review.log)). It compares the hash of the statements with the commit, rebuilds, lets Lean compare each theorem with its statement, lists the axioms (Lean's three standard ones) and tries seven wrong versions. "Refused" means that the given proofs break; proved false is only "one question more". ~~The first checker compared the types by a text search ([first output](../../results/VOLTAGE/lean.log)); the reviewer fooled it.~~ Mended.

**Forecast before the proofs:** all six proved as stated .75 (came true); one statement wrong or empty .15 (no).

## VOLTAGE, wrong replies
[Statements](voltage/SpecErrors.lean) fixed on 31 December 2026 **before any Lean proof**: RepairIsCut, SettleIsCut, PriceAtLeast, PriceReached, TooSmall. Panels are lists, so repeated questions are allowed, which the note leaves out. **Forecast:** all five proved as stated .7; the lower bound n(t+1) with repeated questions is the one I am least sure of.
