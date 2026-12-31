# HRLR in Lean

## VOLTAGE, the error-free part ([voltage/](voltage/))
Written proof: [VOLTAGE](../../research/foundations/H1/VOLTAGE.md), reviewed. [Statements](voltage/Spec.lean) fixed on 31 December 2026 **before any Lean proof**. Nearest: [BALANCE core](../VC/README.md) (weights exist exactly if closed walks multiply to one); new here are walks with averages, panels of questions and solvers. Std only, Mathlib stays unopened.

| Claim to be proved | In words |
|---|---|
| OneReply | every question "a before b?" has exactly one reply |
| PanelDetermines | a panel of questions determines every walk exactly if it stays connected when any one label is taken away |
| PanelDecides | the same panels, and no others, always settle whether the walk is a resistor network |
| NetworkIsBalance | a network exists exactly if positive weights balance every step with its return |
| CycleEnough | n questions round a circle suffice |
| NeedsN | no solver that is always right does with fewer than n, however it chooses |

Not in Lean: that the replies are hitting probabilities, minimum panels being only cycles, everything about wrong replies.
**Result (31 December 2026, before review):** all six proved exactly as fixed ([Proof](voltage/Proof.lean), about 790 lines; [log](../../results/VOLTAGE/lean.log)). Added afterwards: `n_enough`, an always-right solver with exactly n questions exists, so NeedsN is not empty. Run `python -B formal/HRLR/voltage/check.py`: it checks that the statements are the committed ones, rebuilds, lists the axioms and tries six wrong versions, all refused.

**The proof of the hard direction differs from the note.** The note uses the positive stationary row and ranks. Lean writes row i of P minus row i of Q as a combination z of the rows of 1−P, moves a multiple of the one relation between those rows so that z vanishes at one label, and each reply then carries z = 0 along the panel. Neither positivity of the stationary row nor a rank count is needed.

**Forecast:** all six proved as stated .75; one statement has to be changed because it is wrong or empty .15.
