# Steps towards a rule, and two failures combined (23 December 2026, night)
*Exploratory counts, no learner, not reviewed. Rules and forecasts #36 to #38 were fixed before the runs. Outputs: [rungs](rungs.txt), [synth](synth.txt), [blind](blind.txt). **Corrected the same night after a control for size** (section 1b); three sentences withdrawn, struck through. Code: `experiments/never/rungs.py`, `synth.py`. Each rule has one depth, longest stay 50, both sides, at most 1,000 classes. "Hard" = the 254 machines for which no automaton with up to 7 classes was found (251 have none, 3 were found later with more budget).*

## 1. Does the reaction rule have steps that pay on their own?
Share of machines proved, percent (120 machines per column, 254 hard):
|partial rule|needs 2|3|4|5|6|7|hard|
|---|---|---|---|---|---|---|---|
|exit from the start state only|79|11|0|0|0|0|**0**|
|exits from all states|100|99|79|68|42|33|**10**|
|+ what is left behind, for the start state|100|100|89|86|73|66|**28**|
|+ what is left behind, for all states (one setting: depth 2, stay 50)|100|100|95|100|95|92|**56**|
|*for comparison:* last 2 / 3 / 4 cells|97|69 / 83 / 84|23 / 62 / 70|0 / 47 / 63|0 / 22 / 51|0 / 6 / 40|**0 / 0 / 0**|

- **On easy machines the share rises with each step** (3 to 5 classes: 4, 82, 92, 98%). Forecast #36 (45%): came true as worded. ~~Each step pays.~~ It had no control for size, see 1b.
- **On hard machines too,** except the first (0, 10, 28, 56%). ~~So carrying the rule over can save only a small factor, and these machines are not the place for a large gain.~~ **Does not follow:** I compared the cost of one try, but a learner needs successes. Moves for building, per machine proved, easy / hard: exits 1,300 / 23,400; next step 2,400 / 22,300; last 9,300 / 57,800. So rewards on hard machines are 6 to 18 times dearer, and the first step is missing there. What practice on easy machines saves is **open**; it depends on how many rules have to be tried.
- ~~Easy machines reward a false lead; experience can mislead here, measurably.~~ **Withdrawn: built into the choice of machines.** The hard set was made by removing everything that "last k cells" with k up to 8 proves (`left7.py`), so its zeros say nothing. Built together with exits, the same ingredient even proves 52% of the hard ones.
- Control: 0 of 120 stopping machines proved by any rule.

### 1b. Is a step more than extra detail? Exits combined with a blind partner, grown to the same number of classes
|addition to "exits"|easy (360)|hard (254)|hard ones where exits fail (228)|
|---|---|---|---|
|what is left behind, start state|91.7%|27.6%|44|
|blind, at least as many classes|90.0%|22.8%|32|
|what is left behind, all states|**98.3%**|**56.3%**|**117**|
|blind, at least as many classes|91.9%|24.0%|35|

So the middle step is not shown to be more than detail; **the last one clearly is.** A learner would be rewarded for the middle step anyway, but no more than for any refinement: many false steps are rewarded too.
**Wholly blind descriptions are a serious rival.** With 30 classes drawn at random, both sides, 2 of 64 hard machines are proved at the first draw, 10 within 10, 15 within 20; with 8 classes 1 within 20. Of 15 stopping machines none.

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
Small machines can answer: *can a system form such a rule step by step at all, against blind descriptions at equal cost, and does practice on easy machines help?* ~~They cannot show a large saving from experience.~~ Open, see section 1. The weak point stays: whoever writes the language of rules already knows this rule. ~~Proposed remedy: have it written by someone who has seen only the problem.~~ That does not cure it: any fresh agent knows the textbook idea behind the rule. So: report how long the rule is in the chosen language, and how often blind search among rules finds it.
