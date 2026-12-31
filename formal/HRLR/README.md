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

**Not in Lean:** that the replies are hitting probabilities; minimum panels being only cycles, and their number; the dimension formula; uniqueness of the network up to scale; the transfer to opinions. Wrong replies and a recovery procedure: below.

**How the hard direction goes.** Row i of P minus row i of Q is a combination z of the rows of 1−P. One chosen row o is a combination of the others, so z can be made 0 at o. Each reply to a pair avoiding i carries this zero from one end to the other, so z vanishes everywhere but at i, and there too since no walk stays put. The note counts ranks and uses a positive stationary row; here neither is needed, only that row o depends on the others. That a reply exists is proved by algebra as well.

**Check, all parts:** `python -B formal/HRLR/voltage/check.py` ([output](../../results/VOLTAGE/lean_repair_after_review.log)). It compares the hashes of the statements with the commits, rebuilds, lets Lean compare each finished theorem with the constant of its statement ([Types](voltage/Types.lean)), lists the axioms (Lean's three standard ones) and replays every proof with Lean's separate checker, and tries seventeen wrong versions. "Refused" means that something given breaks; five of the fourteen wrong statements are also proved false in Lean. ~~The first checker searched text ([output](../../results/VOLTAGE/lean.log)), the second read the names after the proofs ([output](../../results/VOLTAGE/lean_errors.log)).~~ Reviewers fooled both, and the third, before the replay, with a proof file that switches Lean's kernel off; their tricks are now among the wrong versions.

**Forecast before the proofs:** all six proved as stated .75 (came true); one statement wrong or empty .15 (no).

## VOLTAGE, wrong replies
[Statements](voltage/SpecErrors.lean) committed at c05dd4ab **before any Lean proof**, all five proved exactly as fixed ([Errors](voltage/Errors.lean)). [Independent review](../../research/reviews/REVIEW_VOLTAGE_LEAN_ERRORS.md): pass, 31 December 2026; its corrections are worked in here. Throughout n ≥ 3 and every question names two different labels. The panel is a list of questions fixed in advance; at most t replies may be wrong, in any way, and nobody says which. Unlike the note, a question may be repeated.

| Claim | What Lean gives |
|---|---|
| RepairIsCut | the walk is still fixed exactly if, without any one label, every cut of the others is crossed by at least 2t+1 questions |
| SettleIsCut | the bare verdict "network or not" needs exactly the same |
| PriceAtLeast | such a panel has at least n(t+1) questions, repeated ones counted; for n < 2t+3 this number is not reached (by hand; in Lean for n = 3, where 3(2t+1) are needed) |
| PriceReached | for n ≥ 2t+3 some panel of n(t+1) different questions does it (in the proof: each label with the next t+1 round the circle) |
| TooSmall | for n < 2t+3 no panel without repetition does it |

Added afterwards: `price` both halves of the price in one theorem; `strong_zero` for t = 0 the condition is that of the first part. By the reviewer ([Tests](voltage/Tests.lean)): `distance`, the note's exact distance formula, for two different walks; the panel for n = 5, t = 1 stands one wrong reply, no longer when a question is removed, and two wrong replies confuse two given walks. The proofs follow the note; for the circle, the removed label and one end of each crossing question are counted together, and two gaps of t+1 labels need 2t+2 of them.
**Not in Lean:** noticing errors without repairing them; lost replies; the distance formula for the verdict alone; solvers that choose adaptively when replies may be wrong (the note claims nothing there either); any statement about chances; rounded replies.
**Forecast before the proofs:** all five as stated .7 (came true).

## VOLTAGE, a method that repairs
[Method and statements](voltage/SpecRepair.lean) committed at 51ffe886 **before any Lean proof**, all four proved exactly as fixed ([Repair](voltage/Repair.lean)). [Independent review](../../research/reviews/REVIEW_VOLTAGE_LEAN_REPAIR.md): pass with corrections, 31 December 2026; they are worked in here. The method is a program that runs: leave out up to t replies in every way, solve the linear equations the rest put on each row, take the first way in which every row has exactly one solution. Throughout n ≥ 3, and every question names two different labels.

| Claim | What Lean gives |
|---|---|
| RepairWorks | with at most t wrong replies, whatever the wrong ones are, on every panel that meets the cut condition of RepairIsCut, the method returns exactly the walk |
| VerdictWorks | for every walk its second step says "network" exactly if there is one |
| RepairIsBest | on any panel fixed in advance where *some* rule names every walk despite any t wrong replies, this method gives the same answer whenever at most t are wrong; nothing about speed or fewer questions |
| TriesAtMost | it leaves out replies in at most (questions + 1)^t ways (tries, not computing time; a loose bound: 56 against 121 for ten questions, t = 2) |

[At work](voltage/RepairTests.lean), checked while the files are built: five states, ten questions, one walk with and one without a network, each reply spoiled in turn by one fixed wrong reply. Tried on small walks before the statements were fixed.
**Not in Lean:** the note's own [code](../../experiments/VOLTAGE/recover.py), which finds the weights as the stationary vector, checks the panel and the replies, rejects results that are not walks and names the wrong replies: this program does none of these checks (~~which grows the weights along a tree~~: that is the note's written proof); the number of arithmetic steps; what happens when more than t replies are wrong (it may then name a wrong walk, numbers that are no walk, or none; the review has a case of each of the first two); rounded replies, since "equal" means exactly equal; noticing by itself that a panel is too weak.
**Forecast:** all four proved as stated .8 (came true).
