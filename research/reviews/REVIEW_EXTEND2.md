# Review of EXTEND2: what a self-made word adds to search from both ends (24 December 2026)
*Second independent reviewer, no share in the work; the first was cut off, and I checked its program before using it. Scripts, outputs and predictions: `/private/tmp/claude-501/s/578582102183/scratchpad/review_extend2/`.*

## Result
**The numbers are right and the four registered rules were applied correctly. The lead of the helper is real where a hidden helper exists: it comes back on 400 fresh fields, also against stronger order learners. Three statements need correction:**
1. **"Mainly order" is confirmed against the registered *order* arm; against stronger order learners it depends on the cache.** On fresh fields the price part is 7% (cache) or 18% (no cache) of the lead over *order*, but 15 to 20% or 37 to 50% of the lead over the two best order learners.
2. **There is a further effect that "order and price" does not name: by-products.** Paying in old words also produces the inner results. If the expanded arm may list what it has paid for, it **beats the helper** by 0.23 [0.12, 0.34]. So the by-products are worth more than the price saving. (Choosing the helper is still charged at the new price in this arm; at old prices the 0.23 would probably shrink to about 0.15. Not run.)
3. **The control without a hidden helper showed nothing, because every arm was at 80 of 80.** Off the ceiling, with longer tests, the helper arm is 3.53 [3.16, 3.90] *below* plain search; about 1.5 of this is due to the word, about 2.0 to learning an order at all. With 30,000 calculations and a hidden helper it is 3.04 below plain (word 0.85, order 2.20).

## 1. Numbers, rules, dates
- **Recomputed** with separate code from the raw files, paired by field: all figures and intervals in READING.md agree. The 300,000 run repeats byte for byte.
- **Order of events holds.** Registration, program and reader were committed together at 14:13:05; the first raw file was created at 14:13:09. The run script was committed in the same second. Program, reader, design and script are unchanged since.
- **One deviation, not mentioned in READING:** the registration says "the same fields" at 1,000,000. Only 3000 to 3099 were run (100 of 200). The run script, committed before the run, already said so, so this was not chosen after seeing results. No verdict hangs on it.
- **Left out of READING:** the practice run at 30,000 calculations, 80 tests: helper − plain −3.17 [−4.15, −2.18]. The setting was chosen after seeing this (registered: "chosen after practice").
- **At 100,000** no lead is shown over *any* of the three rivals (plain +0.24 [−0.19, 0.67], order +0.33 [−0.08, 0.74]), not only over the richer order.
- **"0.3 wrong proposals per field more" with six answers** is the helper row only; the mean over all arms is 0.43, the largest (*part*) 0.70.
- **"The 46% fewer failures do not hold up … 19% was left unused" is not supported.** At the budget of that comparison (1,000,000) EXTEND2 itself gives 37% fewer failures than plain, 36% fewer than order, 26% fewer than rich (100 fields). And EXTEND1's own second file, with 2% unused, still shows 39% fewer (1.27 → 0.77). In the authors' practice file at 1,000,000 with 20 tests and leftovers used until all are solved (40 fields) failures fall from 1.05 to 0.48, 55% fewer. Unused calculation is therefore not the explanation. Which other difference is (budget, number of tests, rival) was not separated.

## 2. The program
**Read, and tested where stated. I found nothing that hands the helper its lead.**
- *Same total, nothing left over:* every arm stops at 300,000 or when all 80 are solved. Learning is charged: about 50,800 per field for choosing the helper.
- *Hidden helper and test answers:* the hidden helper is used only to make functions and to write a note. Choice uses the ten training functions only. Test answers are compared in the same way for all arms.
- *"Cached" is the helper's list in the helper's order:* **tested** on 80 fields, no exception; a deliberately changed price was caught in 10 of 10.
- *But it is not simply "the helper at old prices".* An old-word step already paid inside an expansion is free later. In 37 of 200 registered fields the cached list is therefore *longer* than the helper's. The cache is an extra that only this arm has.
- *Choosing the helper is charged at the new price in the cached arm too.* At old prices the price part rises from 0.105 to 0.188 [0.136, 0.239].
- *Known small undercharge* (31 per candidate table, not per step) remains; the review of EXTEND1 measured 0.02 of 20. Not re-measured.
- *"Rich" is fair but not the strongest.* It learns a price for the top word and never uses it. Using it changes nothing in *rich* (−0.03), but adds 0.19 to a deeper learner (section 5).
- *"Foreign" is foreign in everything,* also in its word frequencies. Separated: a foreign helper is 0.23 [0.14, 0.31] below the foreign order without it. So rule 4 stands, and most of the 1.7 belongs to the helper.
- **Only about 32 of the 80 tests can show a difference.** The other 48 (built without the hidden helper) are solved by practically every arm (48.1 of 48.1). Measured on fields 980000 to 980399; the registered raw files do not record the kind of test. READING should say so; it also makes the margin "2 of 80" much harder than it looks.

## 3. "Only through order and price"
**Right for this program under a condition READING does not state; as a general sentence too strong.**
- *Holds by construction:* if a word is used only to produce the list, the result depends on which functions are listed, in which order, at what price, on the backward order of steps, and on what learning cost.
- *What the "order part" (cached − order) really contains:* the new order, **and** the fee for finding the helper (worth 0.16 [0.11, 0.21]), **and** other backward prices (small: giving the helper the old ones changes +0.04 [−0.00, 0.09]). It is a net figure.
- *By-products* (measured, section 5): a word hides its inner results, an expansion yields them. This can be booked as "other functions listed", but it is in neither part of the registered split.
- *Not tested, argued only:* a word could also be **undone** as one backward step, or be used inside further words. Here backward steps undo only φ and +. "No experiment can find one" should read "no experiment with this searcher".
- *"Different factors multiply"* is offered as an account, and rightly so labelled. Nothing here tests it.

## 4. Is the split well defined?
**Only relative to a chosen expanded arm.** Price is measured at the helper's order only; the reverse (new price at the old order) is not defined in this design.
|price part ÷ lead of the helper over …|order|rich|deep|deep, top word priced|
|---|---|---|---|---|
|registered fields: with cache|9%|18%|–|–|
|registered fields: no cache|**25.1%** [17, 34]|**49%** [31, 87]|–|–|
|400 fresh fields: with cache (registered way)|7% [5, 10]|12%|15%|20%|
|400 fresh fields: no cache|18% [15, 22]|30%|37%|50%|
|400 fresh fields: cache, choosing also at old prices|13%|21%|26%|–|
|400 fresh fields: cache and by-products listed|**−16%** [−26, −9]|−26%|−32%|–|

- By the registered rule (price below a quarter, order interval above 0) the verdict "mainly order" **is supported**, also on fresh fields.
- READING gives three of the four registered-field cells and leaves out the least favourable one: no cache, against *rich*, 49%. The 25.1% sits on the limit, but the fresh fields put that cell at 18%. Against stronger order learners without a cache the price part is above a quarter, and by the same rule the verdict would be "undecided".
- What survives all versions: at old prices without any cache the helper's order still beats the best order learner I have, by 0.27 [0.04, 0.49]. (The choice of the helper is still charged at the new price there; charging it at old prices cost the cached arm a further 0.08, so this lead could become undecided. That combination was not run.) **Against the registered *order* arm, a better order is the larger part of the gain in every version run.**

## 5. Attack on unused fields (predictions written first)
**400 fields 980000 to 980399, 300,000 calculations; tuning only on 990000 to 990059.** The attack program gave the registered output on 12 registered fields (96 rows, 0 differences).
|arm|solved of 80|helper minus this, 95%|
|---|---|---|
|plain|74.95|+1.35 [1.08, 1.63]|
|order|74.84|+1.46 [1.19, 1.74]|
|rich|75.41|+0.89 [0.63, 1.15]|
|deep: which pair of words stands under which word (primary rival)|75.58|+0.72 [0.47, 0.97]|
|deep, top word priced (mine, secondary)|75.77|**+0.53 [0.28, 0.78]**|
|cached|76.20|+0.11 [0.06, 0.15]|
|uncached|76.04|+0.27 [0.20, 0.33]|
|**cached, paid inner results also listed**|**76.53**|**−0.23 [−0.34, −0.12]**|
|**helper**|**76.30**|–|

- **The lead is not an accident of the 200 fields and not only a weak rival.** But better order learners without a word have cut it from 1.46 to 0.53, and the next one may cut it further.
- **All of the lead is on tests built with the hidden helper** (+1.47 over order; −0.00 on the others, which are at the ceiling). In the registered run it is +1.93 over *rich* in the 42 fields where the hidden helper itself was a candidate and +0.26 in the other 158.
- **No hidden helper, longer tests** (15 to 21 words, 200 fields 982000 to 982199, plain 74.86): helper − plain **−3.53 [−3.90, −3.16]**, − order −1.51 [−1.76, −1.25], − rich −1.80 [−2.09, −1.50]. Every learner loses to plain here (order −2.03, deep −1.77), so only about 1.5 of the 3.53 is the word's doing. This is not the registered control minus the ceiling: the test length was changed too, and learning from short examples may mislead on long tests.
- **30,000 calculations** (200 fields, hidden helper present): helper − plain −3.04 [−3.49, −2.59], − order −0.85 [−1.20, −0.49], − rich −2.10 [−2.51, −1.69].

**Predictions scored** (the five on the top word, on cached and on uncached price parts are mine, written after I had seen a few rows of two fields). Came true: helper above deep (.55); by-products arm not below the helper (.70); choosing at old prices raises the price part above 0.11 (.80); both at 30,000 (.95, .90); helper above *rich* and *deep* with top word priced (.80, .60); cached price part below a quarter (.95). Did not come true: without a hidden helper above rich (.10) or order (.20); foreign helper above foreign order (.08); price part above a quarter with choosing at old prices (.10); backward prices matter by more than 0.3 (.15); top word priced improves *rich* (.45); uncached price part at least a quarter (.50).

## 6. Corrections needed in READING.md
1. Point 2: add the missing cell (49%) and the by-products result. Replace "and it is order" by "mainly order against the learned order of old words; against stronger order learners it depends on the cache".
2. Replace the empty control by the one off the ceiling: with long tests and nothing to find, the helper arm loses 3.5 functions to plain search, about 1.5 of them because of the word.
3. Say that the 1,000,000 run has 100 fields, that 30,000 in practice was −3.17, and that at 100,000 no rival is beaten.
4. Withdraw "do not hold up" and "19% unused" as the explanation of the 46%.
5. State the condition of the paper argument: words used only to produce the list, never undone backwards.
6. Say that about 48 of the 80 tests are solved by every arm.
7. In `results/EXTEND/READING.md`, "mainly order: 75 to 91%" needs the same addition.

## Status of each statement
- **By construction:** nothing beyond list, order, prices, backward order and learning cost, in this program. **Recomputed:** all registered numbers. **Measured by the reviewers:** sections 4 and 5. **Read in the code, not rebuilt:** no leak of hidden helper or answers. **Assumed:** the account by two factors.
- **Not checked:** an independent rebuild of the search (the attack uses the authors' list, helper choice and backward search); helpers of other lengths with leftovers used; other worlds; whether fields 3000 to 3199 were ever looked at outside the files kept; by-products together with choosing at old prices, or without a cache; undoing a helper backwards.
