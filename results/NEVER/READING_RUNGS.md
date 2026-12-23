# Steps towards a rule, and two failures combined (23 December 2026, night)
*Exploratory counts, no learner, not reviewed. Rules and forecasts #36 to #38 were fixed before the runs. Outputs: [rungs](rungs.txt), [synth](synth.txt). Code: `experiments/never/rungs.py`, `synth.py`. Each rule has one depth, longest stay 50, both sides, at most 1,000 classes. "Hard" = the 254 machines for which no automaton with up to 7 classes was found (251 have none, 3 were found later with more budget).*

## 1. Does the reaction rule have steps that pay on their own?
Share of machines proved, percent (120 machines per column, 254 hard):
|partial rule|needs 2|3|4|5|6|7|hard|
|---|---|---|---|---|---|---|---|
|exit from the start state only|79|11|0|0|0|0|**0**|
|exits from all states|100|99|79|68|42|33|**10**|
|+ what is left behind, for the start state|100|100|89|86|73|66|**28**|
|+ what is left behind, for all states (the full rule)|100|100|95|100|95|92|**56**|
|*for comparison:* last 2 / 3 / 4 cells|97|69 / 83 / 84|23 / 62 / 70|0 / 47 / 63|0 / 22 / 51|0 / 6 / 40|**0 / 0 / 0**|

- **On easy machines each step pays** (3 to 5 classes: 4, 82, 92, 98%). Forecast #36 (45%): came true.
- **On hard machines too,** except the first (0, 10, 28, 56%). So a fresh start can climb there as well, and carrying the rule over from easy machines can save only a small factor: one try costs about half as much on easy ones (1,069 against 2,383 moves for the second step). *This is the "stairs in both fields" case of the [ceiling note](../../research/foundations/H3/CARRIED_OVER.md). These hard machines are not the place for a large gain from experience.*
- **Easy machines reward a false lead.** "The last few cells" does well there, at a tenth of the cost (86 against 1,069 moves for 4 cells), and proves **none** of the hard ones. A learner that prefers what was cheap and good on easy machines is led astray. Experience can mislead here, measurably.
- Control: 0 of 120 stopping machines proved by any rule.

## 2. Two failures combined (owner's idea I-2)
"Exits" and "last 3 cells" built together at depth 3 prove 52% of the hard machines, alone 10 and 0%. Is that synthesis from two failures? Tested by the plain product of the two finished descriptions, on the 228 machines where **both** fail:
|description|proves, of 228|
|---|---|
|exits × last 3 cells|25|
|exits × *blind* partner of the same size, three draws|33, 29, 33|
|last 3 cells × blind partner|21, 20, 26|
|one step further with a single rule (+ what is left behind, start state)|44|

- **No.** Forecasts #37 (50%) and #38 (70%) both missed. Two failures together do solve machines neither solves, but a blind partner does it just as well: what helps is *more detail of any kind*, not that these two complement each other.
- The 52% belong to the deeper rule, which asks for the exits at three places *while building*. Combining afterwards does not give that.
- **Kind of negative:** one pair of descriptions, one way of combining (product). It says nothing about combining while building, or about choosing the partner for the machine at hand.

## 3. What follows
Small machines can answer: *can a system form such a rule step by step at all, and does practice on easy machines help or mislead it?* They cannot show a large saving from experience, unless the hard field is made of machines on which no partial rule pays. The weak point stays: whoever writes the language of rules already knows this rule. Proposed remedy: have it written by someone who has seen only the problem.
