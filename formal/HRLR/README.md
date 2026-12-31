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
**Forecast:** all six proved as stated .75; one statement has to be changed because it is wrong or empty .15.
