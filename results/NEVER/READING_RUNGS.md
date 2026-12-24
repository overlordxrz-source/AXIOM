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

> **Corrected on 24 December after [review](../../research/reviews/REVIEW_LIMIT_AND_RANDOM.md): the control was not of equal size, and the machines were chosen against one of the two parts.** The blind *partner* had 8 classes like "last 3 cells", but the finished *products* were more than twice as large. And the hard machines are those on which "last k cells" had already failed. Own recount, blind products at least as large ([output](pairs2.txt)):
> |both parts fail on|product|blind, at least as large|difference per 100|last 5 cells alone|
> |---|---|---|---|---|
> |hard, 228: exits × last 3|25|21.5|+1.5 [−2.1, 5.2]|0 (by selection)|
> |hard, 228: exits × last 4|40|28.7|+5.0 [−0.8, 10.5]|0|
> |not selected, 5 to 7 classes, 167: × last 3|93|54|**+23.4 [12.9, 31.8]**|97|
> |the same kind, 96: × last 4|62|39|**+24.3 [12.8, 34.7]**|26|
>
> **So: on machines not chosen against it, this pair beats a blind partner clearly; on the hard ones it is undecided.** ~~**But the pair is not needed: more of *one* source does at least as well**~~ (own count, [output](pairs3.txt)). **Withdrawn on 24 December after the outside review:** the single source was larger in three of the four rows (much larger in two); in the one row of similar size (54 and 56 classes) the counts are 11 only by the pair, 20 only by the single source, −9.4 per 100 [−25.3, 6.4], undecided ([own join](outside_pairs.txt)):
> |both parts fail on|pair|exits asked at two places|at three|last 5 cells|
> |---|---|---|---|---|
> |hard, 228 (× last 3 / × last 4)|25 / 40|74|107|0 / 0|
> |not selected, 167 (× last 3)|93 (35 classes)|125 (57)|151 (135)|97 (64)|
> |not selected, 96 (× last 4)|62 (54 classes)|71 (56)|83 (130)|26 (64)|
>
> Apart from two hard machines, everything the pairs prove is also proved by one of these single sources. **State of form 2 here: combining beats adding random detail on machines not selected against it. ~~and does not beat asking more of the better source.~~ Against more of one source *at equal size* it is open. That complementary parts are what helps is not shown.** Exploratory; pairs and rivals were looked at afterwards.

- ~~**No.**~~ (Withdrawn, see the box.) Forecasts #37 (50%) and #38 (70%) both missed as worded (#38 speaks of a random *partner* of the same size, which it was; the products were not). Two failures together do solve machines neither solves. ~~A blind partner does it just as well: what helps is *more detail of any kind*, not that these two complement each other.~~
- The 52% belong to the deeper rule, which asks for the exits at three places *while building*. Combining afterwards does not give that.
- **Kind of negative:** one pair of descriptions, one way of combining (product). It says nothing about combining while building, or about choosing the partner for the machine at hand.

## 2b. Random descriptions at full cost: the stop rule fires (24 December)
Forecast #39 and the stop rule ("at least 80% as many as the reaction rule at equal cost: no learner on this world") were fixed before the run. A try: draw a description with K classes at random, run the unchanged checker, charge every move; sides alternate. [Output](blindcost.txt), [checks](blindcheck.txt), [stops](hardstop.txt).
|moves allowed per machine|reaction rule|random, 30 classes|random, 110 classes|
|---|---|---|---|
|10,000|56|62|91|
|100,000|164|135|164|
|1,000,000|173|170|190|

**At equal mean cost (104,750 moves) random descriptions prove 177 of the 254 hard machines, the reaction rule 173:** 1.02 [0.96, 1.09], branches resampled, size (110) chosen on the other half of the branches. 110 was the largest size in the grid; 180 and 250 classes do about as well (after the fact).
- **The rule as run had room for 200 classes, and that room limited it** ([k0c](k0c.txt)). Checked afterwards ([output](roomier.txt)): with room for 1,000 it proves 208 at 242,594 moves on average, random descriptions at that cost 187 (110 classes), that is .90. So the rule is better than luck when given room, by a tenth. The stop rule (80%) would have fired there too.
- **So these machines are not hard in the sense needed.** Plain search failed because it goes through *small* descriptions first; larger ones that work are plentiful, and drawing blindly finds them. The reaction rule's success is nearly matched by luck.
- **Stop: no learner is built on this world,** for capability 3 or 4. This overrides section 3 below.
- *Not everything is luck:* on the 129 hard machines that windows leave, repeated blocks prove 101 at 235,309 moves on average, random 85 at 386,330, the reaction rule 84 at 118,845. At equal cost (reviewer) random proves 83 to the blocks' 101 (.82 [.69, .96]) and 80 to the rule's 84. With room for 1,000 classes the rule leads there by more (.85 [.74, .95]), so on these the 80% line is not safely met.
- **Controls:** all 190 proofs confirmed by a separate checker; 0 of 172 stopping machines proved with 110 classes. **Five of the 342 leftovers do stop** (after 20,397 to 11,821,233 steps), found by running all of them for 50 million steps. None of the five was ever proved by any method. The other 337 never stop: the longest run of any five-state machine that stops is 47,176,870 steps, which is proven. So of the 342 only 337 could be proved, and of the 17 that windows, blocks and the reaction rule leave, five stop.
- **Lesson for the next world, to be checked first:** *how often does a blind candidate succeed, at full cost?* ~~Where solutions are plentiful nothing about discovery can be learned.~~ (Too strong, next point.)
- **Experience does lower the *typical* cost here** (reviewer; own recount, [output](redraw.txt)). Descriptions that worked on other branches prove 241 of 508 cases within 10,000 moves, slightly redrawn copies of them 229, fresh random ones 189, copies with shuffled arrows 158: +10.2 [5.5, 15.0] and +7.9 [3.9, 12.1] per 100. The median cost halves; the mean falls by about a tenth. *Two details differ from the review:* at 100,000 moves I still find a small lead (+3.7 [1.5, 5.9] and +2.2 [0.2, 4.3]) where the review finds none, and shuffled arrows are worse than fresh ones in mine (−6.1 [−10.3, −2.0]), equal in the review. Size, budget and splits differ. Either way the learning (11 to 17 million moves) is not earned back. This is capability 1 or 2. *Right reading: luck nearly matches the rule we supplied, so we stop; whether a system could form such a rule is untested.*

## 3. What follows (before section 2b; superseded)
Small machines can answer: *can a system form such a rule step by step at all, against blind descriptions at equal cost, and does practice on easy machines help?* ~~They cannot show a large saving from experience.~~ Open, see section 1. The weak point stays: whoever writes the language of rules already knows this rule. ~~Proposed remedy: have it written by someone who has seen only the problem.~~ That does not cure it: any fresh agent knows the textbook idea behind the rule. So: report how long the rule is in the chosen language, and how often blind search among rules finds it.
