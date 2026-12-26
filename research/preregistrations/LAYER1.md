# LAYER1: can a small trained map on a frozen model bring together situations of the same law, for laws it never saw?
*Third version, 26 December 2026. REGISTERED: see the last line of this block. The first draft (commit 30edf56, 12:24) was attacked by two fresh agents and is replaced by this text. A second version was stopped by my own rule at 14:48; the third was attacked once more by a fresh agent at 15:24 and tightened ([objections](../../results/LAYER1/check/objections_third.json), all accepted). Programs: `experiments/layer/{layer2,worlds,calibrate,tenths}.py`; `layer1.py` still supplies the material.*
*No map has been fitted to a real inner state when this was written. What I already know is listed under "Known beforehand".*
**REGISTERED 26 December 2026, 16:00, with the commit that adds this line.** Program sums (sha256, first 16): layer2.py 0f04a4ed6478ed53, layer1.py 51d7b437f0ad810d, families.json 2f23795f90f2a32a, texts.json f32a36745d65b523. One run: `layer2.py run STATES 99`. The states of the bare names are computed after this commit; those of the texts exist since INNER2.

**The owner's question** (26 December): does HRLR have to be in the training, or can a layer be added to an already trained model? **This test answers a first part only:** can the likeness "same law, other field" be *learned* on top of a frozen model from examples of some laws, so that it helps with *other* laws?
**It does not test** whether the space must be a *second* one beside the model's own, whether the model can read it and write back, whether links can be found *without* being told pairs (which is what HRLR asks), or whether a link helps to solve anything. It says nothing about VC.

## Material
137 laws, 788 situations (about 446 different things; 2,802 pairs from different fields, but only 467 different law-with-two-fields combinations), from [KNOWN1](KNOWN1.md); reserved fields and change over time left out. The grouping into laws is the word of Claude agents; only one link per law was looked up. *Noisy teacher.* ~~"The wall is pairs to learn from, 103 known"~~ (my message of 09:18, wrong: I had counted only the looked-up links.) Texts: 788 plain descriptions by Claude Haiku from field and name only, 61 calls, never two of one law in a call.
**Model:** the open 3B model of INNER1, frozen. Average inner state at steps 8, 15, 22, 29, 36, 43, and the word vectors (step 0). The states exist since INNER2.
**Relatives and kinds** ([families.json](../../results/LAYER1/families.json)): two agents, each alone, before any fit, listed close pairs of laws (340 and 320; 278 in both, 382 in either; all 36 of the checker's own list are in both) and sorted the laws into 9 and 10 broad kinds.

## The test
1. **Ten parts of whole laws,** cut so that few relatives lie outside a part. When a part is tested, **every law that either agent calls a close relative of one of its laws is left out of everything, in every arm alike**, as is every situation whose name is half the same as a tested one. Left to learn from: 316 to 642 situations, 68 to 107 laws. *Families could not simply be held out whole: chained together, the 382 pairs make one single family.*
2. **Question:** a situation of the part. **Right:** a situation of the same law from another field, no common word stem in the names, **never written down in the same entry by the same author**. Pool: all of the part from other fields. 84 laws have such a question; 653 questions, 2,201 right pairs; pools of 48 to 87. *A question's pool holds its law's close relatives as wrong answers: hard on purpose.*
3. **Map:** each component divided by its spread, the 64 or 256 strongest directions, then every direction is weighed. The untrained map takes the directions and weights from the spread of *all* situations; the trained map moves from there towards the spread of the *differences between partners*, by a share of .3, .6 or 1. Weights follow one of 16 curves. Closed form, no random start. **Step, size, share and curve are chosen for every arm in the same way,** part by part inside the training laws, by their true partners (there also partners from the same entry or with a common word stem: an easier question than the tested one). *So "untrained" is tuned: no pair shapes its map, but known pairs pick its few settings.*
4. **Figure:** 1 / place of the first right partner, averaged per law. Beside it the share among the first five.

|arm|what it answers|
|---|---|
|**trained**|the map|
|**partners by lot**, 99 times|the same with laws dealt anew inside each field and part; all wordings of one law in one field move together; one lot serves all ten parts: "any second training helps", "it only removes the field"|
|**untrained**|the same freedom, but no pair shapes the map|
|**only divided**|no map at all|
|beside: *self-taught*: partners are guessed (among each other's three nearest under the tuned untrained map), nobody tells which belong together|can the pairs be done without? A first look at what HRLR asks|
|beside: *same kind 1, 2*: taught only by pairs of one broad kind, other law, other field, once per sorting|is it only the kind? (They also decide, in stage two)|
|beside: *phrasing out*: small words, length and signs (64 figures) taken out of every state component, then trained and untrained again|is it only how a law's texts are worded?|
|beside: words, step 0 trained and untrained, *reworded* (learns only from pairs of one field), *names only*|cheap addresses; is the inside needed; are cross-field pairs needed; is it only the writer's wording|

## One verdict, in two stages
- **V1 yes** if trained beats partners by lot (place among 100 at most .05) **and** untrained, *by more than .035, also when any one of the ten parts is left out*, **and** only divided (sign-flip test, each at most .05). *What changes sign together is a whole part, because its laws share one map and one pool: ten units, all 1,024 patterns.* By single laws: beside.
  *The comparison with untrained carries the weight.* Partners by lot is the weaker hurdle once the untrained states are good: lots learn from fewer pairs (1.4 to 1.8 times fewer).
- **LAW yes** if V1 is yes **and**, when partners are ranked only among situations of their *own broad kind*, trained beats untrained, only divided **and both same-kind maps** at .05, under **both** sortings. (Figure there: the share of wrong ones of the own kind that lie behind a right one, over all right ones; 75 and 71 laws have such a question.)
Everything else is beside and decides nothing.

## Reading, fixed now
- **LAW yes** (the name means "finer than the broad kind", no more: groups of about five laws would pass too)**:** examples of some laws teach a frozen, already trained model's layer something that helps with laws it never saw, finer than the broad kind. *A layer on top can learn a part of this; the training of the model itself need not be touched for that part.* It says nothing for or against a second space, and "never saw" is true of the map, not of the model.
- **V1 yes, LAW no:** something carries over; *not shown to be finer than the broad kind, and not shown to be the kind* either. "The kind" is said only if the same-kind maps too beat untrained.
- *A V1 yes with a gain near the margin, or with untrained above .85 among the first five, is weak evidence and is called so.*
- *Which arm does as well?* ("As well" = trained does not beat it at .05 by parts.) Reworded: "no link between fields was needed; it learned meaning against wording." Trained word vectors (step 0): "the inside was not needed." No gain on names only: "the writer's wording is not excluded." Gain gone with phrasing out: "what was learned may be phrasing."
- **V1 no:** *not shown*; the gain with its interval is reported, never "absent". If trained does not beat untrained but both beat words: "the untouched model already does this; nothing was learned". What a no can exclude is read from the interval and from the smallest planted gain that was found (Controls). *Law shown* (half of a tested law's situations may be learned from) is printed beside and is insensitive: with a strongly planted law it moved by .02 only.
- *LAW yes, but no gain when the partner is ranked against close relatives only:* "finer than the broad kind, not shown to tell a law from its relatives".
- *V1 yes, but self-taught does as well as trained:* the pairs were not needed. *Self-taught beats untrained* is a lead for a test of its own, never a result here.
- What is learned may be only what to *ignore* (differences that do not matter between partners). That counts as learned, and will be said.
**Not to be claimed whatever comes out:** that HRLR works or fails; that links are discovered; that the pairs could be done without.

## Controls on made-up states
All in `results/LAYER1/worlds/` (same situations, laws, fields and entries, invented states).
**The second version failed them and was not registered** (`stopped_version_*`). It was silent in 25 of 25 worlds without law and in 40 of 40 where the law is plain to everybody at a middling strength, but said yes in 4 of 4 where the untrained state was very good. Cause: the untrained rival had one fixed weight curve. With the same freedom it closed the gap and beat the old trained map. My forecast allowed at most 3 false yeses in 29 and named the consequence: not registered.
**Third version,** [rules written before the calibration](../../results/LAYER1/worlds/rule_second.txt):
|world|untrained, first five|gain of trained|passes (sign tests and margin)|
|---|---|---|---|
|law plain to all, nothing to learn, 60 worlds, four strengths|.52 to .92|-.000 to +.016|3 of 60: *this sets the margin, .035*|
|the same, 40 fresh worlds|.53 to .93|-.003 to +.021|**2 of 40** (4 allowed)|
|*hidden*: only examples can show where the law sits, .7 / .8 / .9|.61 / .70 / .80|+.057 / +.146 / +.263|6 / 10 / 10 of 10|
|only the broad kind shared in this way|.49|+.076|5 of 10; **LAW 0 of 10**|
|only groups of about five laws shared|.60|+.099|8 of 10; *LAW 6 of 10: the word means "finer than the kind"*|
**So a planted average gain of about .15 is found safely, one of .06 in 6 of 10.** A smaller true gain will probably be missed.
**The complete program once through every kind of world, 19 lots** (`full_a`, `full_b`): *hidden* law found in 3 of 3 (gain about .15, LAW yes); only the kind shared: V1 yes, LAW no; nothing (2), copies of one thing (1), one author's mark (2), relatives left out (1): silent in 6 of 6; law plain to all: silent in 1, **a false yes in 1** (gain .051 at a very good untrained state). So over all fresh worlds with a plain law 3 of 42 passed. *A yes with a gain near the margin is therefore weak evidence and will be called so.*

**Tightened after the third checker** (gain must hold with any part left out; two same-kind rivals for LAW), [five pass rules written first](../../results/LAYER1/worlds/rule_third.txt), everything run again (`third_*`): **all five held.**
|rule|result|
|---|---|
|a. law plain to all: V1 in at most 3 of 60 and 4 of 40|0 of 60, 1 of 40 (untrained above .85: 1 of 34; below: 0 of 66)|
|b. kind hidden, law plain to all: LAW in at most 2 of 20|2 of 20 (5 of 20 without the new rivals): *just held*|
|c. six kindred steps, nothing to learn: V1 in at most 1 of 15|0 of 15|
|d. hidden law, .8: V1 and LAW in at least 8 of 10|10 and 10 of 10 (average gain .144)|
|e. complete program with 19 lots, law plain to all: V1 in at most 1 of 6|0 of 6|
Smaller hidden law (.7, average gain .058): V1 7 of 10, LAW 5 of 10. Only the kind: LAW 0 of 10. Groups of about five laws: LAW 7 of 10.

## Known beforehand
[INNER1](INNER1.md) and [INNER2](INNER2.md) scored *untrained, only divided* states on these texts: at step 29 the partner is among the first five for .495, at step 36 for .462, words .351 (553 of the 788 situations, other pools). So untrained states will probably beat words at a middle step; that is why this is not a verdict. While trying the program from start to end on made-up states I saw the figure for shared words on the real texts with the present questions: .426 (first five .561). The third checker found, on the real texts without any state, that small words, length and signs alone bring partners forward (1/place .274 against .168 by chance, p .002; inside the own kind .587 and .584 against .5): phrasing is a possible route. I have not seen any trained map, any figure per law, or the names at steps other than 42.

## Forecasts
V1 yes **.25**; LAW yes **.15**; self-taught beats untrained (beside) .15; trained beats shared words (beside) .60; the trained map chooses step 22, 29 or 36 in at least six of the ten parts .75; on names only, trained beats untrained (beside) .30. *V1 stood at .45 for the stopped version, whose rival was badly tuned. Some 530 noisy situations are few for such a map, and a well tuned untrained state leaves little room.*

## Limits
One small model. Texts, grouping, relatives and kinds all come from Claude agents. Known links only; the fields are not new, the laws are: a *relative* of arm A+ of test T3 ([assessment](../assessments/hrlr/ASSESSMENT.md), section 6), not A+. "Finer than the broad kind" means finer than those two sortings.

---
## Result (26 December, run 16:02 to 16:14, one run, 99 lots, no error line; [printout](../../results/LAYER1/score.txt); **[reviewed](../reviews/REVIEW_LAYER1.md) by a fresh agent, 16:49: established with caveats**; own code, same place in 653 of 653 questions; full replay identical. Struck sentences below were too strong and are repaired from that review)
**V1: no. LAW: no. "Not shown."** ~~By the reading fixed above: the untouched model already does this; nothing was learned.~~ *Repaired:* no gain of the taught map over the untaught one was shown. The model's inner states, *each component divided by its spread*, already bring partners forward better than shared words do; its *raw* states do not (.297 to .431 over the inner steps, .384 at step 29, words .426). The fixed sentence broke my own rule "never absent".
|arm|1/place of the first right partner|first five|
|---|---|---|
|**trained**|**.571**|.756|
|**untrained, tuned**|**.563**|.745|
|only divided by the spread|.589|.766|
|partners by lot (99)|.567, highest .579||
|reworded / self-taught|.563 / .571|.747 / .769|
|taught by one broad kind, sorting 1 / 2|.568 / .561|.745 / .749|
|word vectors (step 0), trained / untrained|.420 / .421|.558 / .557|
|names only, trained / untrained|.311 / .308|.442 / .426|
|shared words|.426|.561|

- **Verdict figures.** Against untrained +.008 (95% -.004 to +.019), p .082, with any part left out at least +.005 (asked: above .035). Against lots p .15. Against *only divided* -.018 (95% -.048 to +.012), p .88. None of the three holds.
- **What this no excludes.** ~~The interval leaves room for a gain of about .02 for this kind of map, this model and this material, not for a large one.~~ *Repaired:* it excludes a large gain from *this way of teaching* a linear map with 316 to 642 situations. **It does not say how much there is to learn:** with a law planted weakly in the *real* states the program gained nothing (-.002, -.020), although a map told the right directions gained .10 to .14; stronger plants gave +.064, +.086, +.139 (reviewer, one or two draws each). A wider grid removes even the +.008 (.580 against .579). In made-up worlds a planted law was found in 10 of 10 at an average gain of .144 and in 7 of 10 at .058 (gains the map reached, not what was there to reach; lots not run in these 20; the law lay in the strongest directions). In six more worlds (law .4, average gain .018) it was found in none; this was left out above by mistake. It does not say that a different layer (not linear, more examples, trained inside the model) learns nothing.
- **Within the own broad kind** (.5 = by chance): trained .773 and .762, untrained .772 and .758, words .653 and .644. No p at or below .05 for trained against any rival.
- **Beside, no verdict:** untrained beats words by +.137 (95% +.101 to +.173, 58 laws to 24, p .001) and its own word vectors by +.142 (p .001). This was expected from INNER2, on largely the same texts, and its settings (step, size, curve) were chosen with known pairs of *other* laws. All ten parts of *only divided* chose step 29.
- **Phrasing is part of it.** With small words, length and signs taken out, untrained falls from .563 to .481 (+.082, p .001), trained to .485. Small words carry some meaning too, so this does not say how much is mere wording. ~~Whether .481 still beats shared words (.426) was not tested.~~ Tested by the reviewer: +.055 (95% +.016 to +.094), p .006, but 45 laws worse and 38 better; suggested, not firm.
- *Self-taught* does not beat untrained (+.007, p .30): no lead there. On names only nothing is gained (+.003, p .41).
- *The 71 looked-up links:* partner among the first five for .711 trained, .718 untrained, .430 words.

**Forecasts:** V1 yes .25: no. LAW yes .15: no. Self-taught .15: no. Names .30: no. Trained beats words .60: yes. Step 22, 29 or 36 in at least six parts .75: yes (step 29 in at least seven).

- **Control "law shown"** (left out above by mistake, insensitive as registered): with half of a tested law's situations among the learning ones .603, without .597 (p .027). So this run does not tell "learned, but does not carry over" from "hardly learns from these pairs at all".
- **Stronger word rivals** (reviewer): words and word pairs .450, letter groups .449; tuned untrained leads them by .11 (p .001).
- *Time:* the registration commit is of 15:59:29, the text says 16:00; the names were computed after it ([log](../../results/LAYER1/run_log.txt)).

- **Looked at afterwards, exploratory** ([reading](../../results/LAYER1/after/READING.md)): the same kind of map, taught with other situations of the asked laws themselves, does help with new situations of them (+.045, p .001); taught with other laws only it is not shown to (+.010, p .07). A lesson that carries over to other laws is *not shown*. *(Being checked since 16:57, `experiments/layer/relatives.py`: "all laws" also kept close relatives of the asked law, and some "new situations" may be a taught thing in other words.)* A second form of map is no better. The line rests.

**In plain words.** ~~A finished model that nobody taught this already puts situations of one law from different fields closer together than their words do. A simple layer taught with examples of some laws did not make that better for other laws.~~ In this finished model, once each component of the inner states is divided by its spread, descriptions of situations of one law from different fields lie closer together than their words do; for the raw states no such lead was shown. A simple layer taught with examples of some laws was not shown to improve on that. Whether the model met these laws in its own training is unknown, and another model, which knew the names, wrote the descriptions.

---
## The attack on the first draft, and what was accepted
> **14:10, attacked by two fresh agents before registration ([all objections](../../results/LAYER1/check/objections.json), scripts beside it): do not register as written.** The core holds (no leak of tested laws found). To be repaired, all accepted:
> 1. **Cousin laws** left in training give a false yes (3 of 3 made-up worlds; 33 of 71 links have a close cousin). *Whole families held out*, outer and inner folds. Two agents, each alone, list close pairs from [the laws](../../results/LAYER1/laws_for_sorting.txt) before anything is computed; a pair counts if either names it.
> 2. **The broad kind of law** ("an optimum", "a balance") passes for the law (7 of 7 worlds). *The partner is also ranked within its own kind;* "law" may be said only if trained beats untrained there too. Kinds sorted by the same agents, beforehand.
> 3. **Written side by side:** each tested link was written down by one author in one entry (3 of 3 worlds). *Partners from another entry only.*
> 4. **The shuffle was too kind:** wordings of one thing in one field must move together, and one lot per shuffle must serve all folds (gate passed 5 of 12 and 9 to 20 of 100 worlds without law).
> 5. **One verdict, V1.** V2 and V3 can say yes when nothing was learned; they go beside, with the untrained figures.
> 6. *All laws decide,* not only the 71 links, which are too few and were looked at; the 71 are reported beside.
> 7. "Not shown" is never read as "absent": give gain and interval. One control on real states, *law shown* (other members of the tested law stay in training).
> 8. Arms added beside: *reworded* (learns only from pairs of one field), *names only*. Smaller shrinkage .03 added. "About 446 things and 467 law-with-two-fields combinations" goes beside "788 and 2,802". Fields are not new, laws are: a *relative* of arm A+, not A+.
> 9. The header is out of date: the texts exist, and [INNER2](INNER2.md) has scored untrained states of 553 of the 788 on them.
> *Two things changed after this list:* families held out whole became "relatives left out of everything" (point 1; the pairs chain into one family), and "the 71 beside" is reported with their own pool. A flaw of my own first repair, found in a made-up world and removed: relatives had been left out of the trained arm only, which gave a false yes.
