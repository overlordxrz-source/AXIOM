# X6 proper · pilot forecast (practice only, written before any code ran)

**Question.** X5's frozen adder and *undo* (retrained identically from the saved bodies) plus a *router*: for each entry, a small linear map of the two input symbols' codes chooses how much *undo* acts on the first input, the second input or the answer. Not told: that a switch exists, which symbols it depends on, or where *undo* goes. Symbols are learned as in X5.

**Pilot (body 5500, practice relabelling 6690, three starts each).**
* A. *Built*: true wheel symbols and the true switch, no learning. Forecast: ≥ .95 of D24 entries right (.85). If not, the frozen parts cannot express D24 and the neural line stops here.
* B. *Switch told*: the true row groups are given, symbols learned. Forecast: validation ≥ .95 in ≥ 1 of 3 (.55).
* C. *Router*: nothing told. Validation ≥ .95 in ≥ 1 of 3 (.30). Router decision follows the true row groups (agreement ≥ .9) whenever C succeeds (.80).
* D. *No router* (X5's best place, y): validation < .60 in 3 of 3 (.90).
* E. Router on x−y (true, no switch): validation ≥ .95 in ≥ 1 of 3, router nearly constant (.60).

Stop: A fails → the neural composition cannot even state D24.

## Result (body 5500, relabelling 6690, 3 starts per arm; [raw](pilot.jsonl), exit 0, 1,239 s)

| arm | forecast | best validation of 3 | hit? |
|---|---|---|---|
| A built: true symbols, true switch | ≥ .95 (.85) | .994 of all 2,304 entries | yes |
| B switch told, symbols learned | ≥ .95 in ≥ 1 (.55) | .254 (fit .72: memorised, not found) | no |
| C router, nothing told | ≥ .95 in ≥ 1 (.30) | .081; router follows the rows at .50–.65 | no |
| D no router, undo on y | < .60 in 3 (.90) | .062 | yes |
| E router on x−y | ≥ .95 in ≥ 1 (.60) | .072 | no |

**Reading (hypothesis until the control below is run; advisor: no positive control for the new code).** The frozen parts can *state* D24, so the composition exists inside them. Learning the 48 symbols by gradient failed in every arm, including the told switch. So the obstacle here is X5's known one (limit 9: search unreliable; X5 single tries succeeded 33–48% at the right place, with snapping to wheel positions). Three starts per arm is small: 0 of 3 at a one-in-three success rate happens about 30% of the time by chance. E is not the same set-up as X5's fixed place, because the router starts with a little *undo* at every place.

**Consequence.** Tuning gradient search is not the HRLR question (owner: do not optimise training accuracy unless it tests the mechanisms). The exact finder already solves the symbol problem. That points to a hybrid design that connects a discrete tool with learned mechanisms, recorded in the design note.

## Pilot 2 · forecast before running (same body and relabelling)

* **Positive control for the new code.** x−y, undo fixed on y, six starts. (a) X5's own `align` + `Composed`: free validation ≥ .9 in ≥ 1 of 6 (.75). (b) the new `Routed(fixed)` + `fit`: ≥ .9 in ≥ 1 of 6 (.60). If (a) succeeds and (b) does not, pilot 1 measured a bug, and its reading is withdrawn.
* **Router alone, symbols fixed at their true wheel positions** (the switch is the only thing to find). D24: validation ≥ .95 in ≥ 1 of 3 (.70), and the router's undo-on-y follows the true row groups at ≥ .9 (.70). Random switch: ≥ .95 (.60) (expressible, not a floor). Z4×Z12, symbols at the finder's best account: < .95 in 3 of 3 (.90).
