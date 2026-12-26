# LAYER1: can a small trained map on a frozen model bring together situations of the same law, for laws it never saw?
*Second version, 26 December 2026. REGISTERED: see the last line of this block. The first draft (commit 30edf56, 12:24) was attacked by two fresh agents and is replaced by this text. Programs: `experiments/layer/{layer2,worlds,tenths}.py`; `layer1.py` still supplies the material.*
*No map has been fitted to a real inner state when this was written. What I already know is listed under "Known beforehand".*
@@REG@@

**The owner's question** (26 December): does HRLR have to be in the training, or can a layer be added to an already trained model? **This test answers a first part only:** can the likeness "same law, other field" be *learned* on top of a frozen model from examples of some laws, so that it helps with *other* laws?
**It does not test** whether the space must be a *second* one beside the model's own, whether the model can read it and write back, whether links can be found *without* being told pairs (which is what HRLR asks), or whether a link helps to solve anything. It says nothing about VC.

## Material
137 laws, 788 situations (about 446 different things; 2,802 pairs from different fields, but only 467 different law-with-two-fields combinations), from [KNOWN1](KNOWN1.md); reserved fields and change over time left out. The grouping into laws is the word of Claude agents; only one link per law was looked up. *Noisy teacher.* ~~"The wall is pairs to learn from, 103 known"~~ (my message of 09:18, wrong: I had counted only the looked-up links.) Texts: 788 plain descriptions by Claude Haiku from field and name only, 61 calls, never two of one law in a call.
**Model:** the open 3B model of INNER1, frozen. Average inner state at steps 8, 15, 22, 29, 36, 43, and the word vectors (step 0). The states exist since INNER2.
**Relatives and kinds** ([families.json](../../results/LAYER1/families.json)): two agents, each alone, before any fit, listed close pairs of laws (340 and 320; 278 in both, 382 in either; all 36 of the checker's own list are in both) and sorted the laws into 9 and 10 broad kinds.

## The test
1. **Ten parts of whole laws,** cut so that few relatives lie outside a part. When a part is tested, **every law that either agent calls a close relative of one of its laws is left out of everything, in every arm alike**, as is every situation whose name is half the same as a tested one. Left to learn from: 316 to 642 situations, 68 to 107 laws. *Families could not simply be held out whole: chained together, the 382 pairs make one single family.*
2. **Question:** a situation of the part. **Right:** a situation of the same law from another field, no common word stem in the names, **never written down in the same entry by the same author**. Pool: all of the part from other fields. 84 laws have such a question; 653 questions, 2,201 right pairs; pools of 48 to 87. *A question's pool holds its law's close relatives as wrong answers: hard on purpose.*
3. **Map:** each component divided by its spread, the 64 or 256 strongest directions, then the directions in which partners differ are shrunk (closed form, no random start). Step, size and shrinkage (.03, .1, .4, .8) are chosen inside the training laws, part by part, for every arm in the same way.
4. **Figure:** 1 / place of the first right partner, averaged per law. Beside it the share among the first five.

|arm|what it answers|
|---|---|
|**trained**|the map|
|**partners by lot**, 99 times|the same with laws dealt anew inside each field and part; all wordings of one law in one field move together; one lot serves all ten parts: "any second training helps", "it only removes the field"|
|**untrained**|the same treatment with the spread of all situations, no laws|
|**only divided**|no map at all|
|beside: words, step 0 trained and untrained, *reworded* (learns only from pairs of one field), *names only*|cheap addresses; is the inside needed; are cross-field pairs needed; is it only the writer's wording|

## One verdict, in two stages
- **V1 yes** if trained beats partners by lot (place among 100 at most .05) **and** untrained **and** only divided (sign-flip test, each at most .05). *What changes sign together is a whole part, because its laws share one map and one pool: ten units, all 1,024 patterns.* By single laws: beside.
  *The comparison with untrained carries the weight.* Partners by lot is the weaker hurdle once the untrained states are good: lots learn from fewer pairs (about 1.5 to 1.9 times fewer), and in made-up worlds with nothing to learn trained mostly came first among them.
- **LAW yes** if V1 is yes **and**, when partners are ranked only among situations of their *own broad kind*, trained beats both untrained and only divided at .05, under **both** sortings.
Everything else is beside and decides nothing.

## Reading, fixed now
- **LAW yes:** examples of some laws teach a frozen, already trained model's layer something that helps with laws it never saw, finer than the broad kind. *A layer on top can learn a part of this; the training of the model itself need not be touched for that part.* It says nothing for or against a second space, and "never saw" is true of the map, not of the model.
- **V1 yes, LAW no:** what carries over is shown only for the broad kind of law.
- **V1 no:** *not shown*; the gain with its interval is reported, never "absent". If trained does not beat untrained but both beat words: "the untouched model already does this; nothing was learned". What a no can exclude is read from the interval and from the smallest planted gain that was found (Controls). *Law shown* (half of a tested law's situations may be learned from) is printed beside and is insensitive: with a strongly planted law it moved by .02 only.
- *LAW yes, but no gain when the partner is ranked against close relatives only:* "finer than the broad kind, not shown to tell a law from its relatives".
- What is learned may be only what to *ignore* (differences that do not matter between partners). That counts as learned, and will be said.
**Not to be claimed whatever comes out:** that HRLR works or fails; that links are discovered; that the pairs could be done without.

## Controls on made-up states
@@CTRL@@

## Known beforehand
[INNER1](INNER1.md) and [INNER2](INNER2.md) scored *untrained, only divided* states on these texts: at step 29 the partner is among the first five for .495, at step 36 for .462, words .351 (553 of the 788 situations, other pools). So untrained states will probably beat words at a middle step; that is why this is not a verdict. While trying the program from start to end on made-up states I saw the figure for shared words on the real texts with the present questions: .426 (first five .561). I have not seen any trained map, any figure per law, or the names at steps other than 42.

## Forecasts
V1 yes .45; LAW yes .30; trained beats shared words (beside) .60; the trained map chooses step 22, 29 or 36 in at least six of the ten parts .75; on names only, trained beats untrained (beside) .30. *Reason for less than even odds: some 530 noisy situations are few for a map of 64 to 256 directions, and a good untrained state leaves little room.*

## Limits
One small model. Texts, grouping, relatives and kinds all come from Claude agents. Known links only; the fields are not new, the laws are: a *relative* of arm A+ of test T3 ([assessment](../assessments/hrlr/ASSESSMENT.md), section 6), not A+. "Finer than the broad kind" means finer than those two sortings.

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
