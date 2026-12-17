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

## Pilot 2 · result ([control](pilot2_control.jsonl), [router](pilot2_router.jsonl), [diagnosis](diag.stdout))

* **Positive control passed: pilot 1 was not a bug.** On x−y with undo fixed on y, X5's own code reached ≥ .9 in 3 of 6 starts (.951, .948, .945); the new code in the same 3 of 6, at matching values. (a) hit (.75), (b) hit (.60). So pilot 1's arms B, C and E failed through search or the router, not the wrapper.
* **Router alone, true symbols given: failed everywhere** (D24 best .046, random switch .068, Z4×Z12 .094; no agreement with the rows). Forecasts: D24 miss (.70), rows miss (.70), switch miss (.60), Z4×Z12 floor hit (.90).
* **Why (diagnosis, true symbols and true rows).** Undo at partial strength c on the true rows: accuracy .518 for c = 0 to .5, .560 at .75, .994 only at 1. Partial undo elsewhere is destructive: at strength .12 on x everywhere, .174; on the answer, .188. The router starts at .12 everywhere (.168). **Activating a learned relation is all-or-nothing in these parts, under interpolation of codes and mixing of answer scores** (scope added after advisor review; a probability mixture over the eight place-sets was tested afterwards, see Check 4): a blend of a code and its reverse is not a meaningful state for the body, so a gradient along the gate carries no signal toward the switch.

**Consequence.** In this setting, discovering where a relation acts must be a discrete trial (switch on, keep if it explains more), not a soft gate. This matches X1 (try-and-verify). Pilot 3 tests discrete trials with true symbols.

## Pilot 3 · forecast before running
Per symbol and role (as first or second input), a choice among: no undo, undo on x, on y, on the answer. An entry's places are the row symbol's choice and the column symbol's choice combined (choosing the same place twice cancels). Coordinate ascent on the 614 fit entries from "none", using the frozen network's answers with true symbols; ten random orders. Not told: groups, places, or that rows matter more than columns.
* D24 and random switch: validation ≥ .95 and unseen ≥ .95 (.85 each). x−y: all rows (or all columns) choose y (.80). x+y: nothing chosen (.90).
* Floors: Z4×Z12 at the finder's positions and Dic12 at its true positions (needs a shift, not in this language): validation < .95 (.85 each).

## Pilot 3 · result ([raw](pilot3.jsonl))

| table | validation | unseen | rows choosing undo on y | forecast |
|---|---|---|---|---|
| x+y | .997 | .994 | 0 | nothing chosen (.90): hit |
| x−y | .993 | .995 | all 48 | all choose y (.80): hit |
| D24 | .993 | .993 | 24 | ≥ .95 (.85): hit |
| random switch | .997 | .995 | 24 | ≥ .95 (.85): hit |
| Dic12 (needs a shift too) | .765 | .739 | 24 | floor (.85): hit |
| Z4×Z12, finder's positions | .664 | .701 | 0 (1 on x) | floor (.85): hit |

Columns never chose anything. With true symbols, discrete trials find where undo acts, with no group count or place told, and do not invent a switch where none helps (x+y, Z4×Z12). On Dic12 they find the switch half and stop at the missing shift, which is the leftover a second part would have to explain.

**What remains open, and is the X6 question.** Symbols and routing together. Gradient cannot find the symbols for D24 even with the switch told (pilot 1, arm B, 0 of 3), and cannot find the routing even with the symbols told (pilot 2). The exact finder solves both jointly, but in a language of two groups I wrote after seeing D24 and with hand-coded arithmetic.

## Check 4 · after advisor review ([script](check4.py), [output](check4.stdout)); no forecast was written, so it is exploratory

* **The learned parts, read on wheel positions, are exact arithmetic.** With *undo* at each of the eight sets of places, the body's answers match ±x±y (and its negation) on .9935–.9944 of all 2,304 entries. With *half*, only the empty set matches (.994); the other seven match .000–.042. So rejecting *half* is algebra, as X5's limit 3 said.
* **A probability mixture over the eight place-sets** (gate from both symbols' codes, gradient, true symbols, D24, 3 starts) reaches validation .485–.521 and does not follow the rows (.50–.52). It splits entries between equivalent pairs (x+y written two ways, x−y written two ways) instead. So gradient routing fails under this gate too, for a different reason: it does not generalise across a symbol's entries, rather than having no signal.
