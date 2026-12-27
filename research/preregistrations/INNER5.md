# INNER5: does the finder still work when the problem does not state its law? (27 December 2026)
*Fixed at 01:15 by the commit that adds this file. No question text written.*
**Nearest tried:** [INNER4](INNER4.md) (yes: step 29 puts the first true far relative after 6 tries, shared words 14, blind 47). **Its gap, and what is different now:** there *both* texts said how the quantities depend on each other. Somebody with an unsolved problem has no such text. Now the problem side only says what is there, what acts on what, and what one would like to know. The library side stays as it is. Also near: [NONE_LOOK](../../results/INNER2/NONE_LOOK.md) (a likeness score cannot tell that *no* relative is there).
**Which question:** HRLR: can a problem be brought to its relatives *before* it is solved? **Rival explanations:** (1) INNER4 only recognised the same law in two wordings; (2) shared words or word meaning do as well.
**What the outcome changes.** *Yes* → the finding part can stand at the start of a full loop (unsolved problem, find, try, reject, solve), and that loop is built next. *No* → this kind of finder only sorts what is already understood; it is no help for discovery in this form, and the loop needs another way in (for example from measured behaviour, as in CHAIN1).

**Material.** INNER4's 48 laws and 210 situations; its law texts are the library. *New:* Haiku describes each situation by name only, "as somebody who has met it but has not yet worked out how it behaves", ending with a question, told not to say how quantities depend on each other or what is largest or smallest ([wording](../../experiments/inner/inner5.py)). **Check of that:** a fresh agent that does not know the aim marks every text that already tells how it behaves; 12 law texts are planted, at least 10 must be marked, otherwise a fresh one repeats once. Marked questions are left out.
**Measure** as in INNER4: step 29, tries until the first situation of another field with the same law, no common word stem in the names, logarithm, average per law, one-sided sign-flip over laws. Each side is centred on itself, spread from the 553 old texts.
|verdict|limit|
|---|---|
|(1) fewer tries by step 29 than by shared words|p at most .05|
|(2) fewer than by the model's word vectors (step 0)|p at most .05|
|(3) average tries at most one third of blind order|no test|
**Yes** = all three. *(1), (2) yes, (3) no:* the inside knows something, too little for a finder. *(1) no:* no gain over words. **Void:** fewer than 20 laws or 100 questions, or laws dealt anew below .80 of blind.
**Beside, no gate:** the name alone in place of the question text; other steps; INNER4's figure on the same situations; widely stated or not.
**Made-up data:** no link: "not shown" twice; a trace of .15 of the law text in the question side: yes, 15 tries.
**What a yes would not say:** Haiku knows these laws and may let them shine through although no sentence tells them; the checker sees sentences, not hints. And nothing is solved yet.
**Forecasts** (ledger): (1) .80; (2) .75; (3) .55; void .05; name alone does as well as or better than the question text (mean tries by step 29) .35.

## Result (27 December, 01:21): **yes**, all three (reviewed: established with caveats)
([score](../../results/INNER5/score.txt), [second merger](../../results/INNER5/score_second.txt): same verdict.) 206 questions, 48 laws; the checker marked 12 of 12 planted law texts and 5 question texts, which were left out; control 1.00.
|order of the 175 to 200 candidates, for a problem that does not state its law|links to try until the first true one, mean|
|---|---|
|blind|47.4|
|name of the problem alone, shared words|36.2|
|question text, shared words|18.6|
|name alone, step 29|15.0|
|question text, word vectors|13.6|
|**question text, step 29**|**6.6** (half of the questions: 3 or fewer)|
|*INNER4's texts on both sides (~~law stated~~), step 29*|*5.7*|

1. (1) yes: 2.2 times fewer than by shared words (1.8 to 2.8), 40 laws to 7. (2) yes: 1.8 times fewer than by word vectors (1.5 to 2.1). (3) yes: .14 of the blind tries.
2. ~~**Leaving the law out costs almost nothing** (6.6 against 5.7). So the order does not rest on two wordings of one law: the description of an unsolved situation is enough.~~ *(Too strong, see below.)*
3. As good on links that the collectors knew nobody to state (5 tries, 19 laws) as on the others (8).
**What it says:** ~~the finding half of HRLR, bringing an unsolved problem to its relatives in other fields, is present inside a finished model, at a place that can be read without training.~~ *(Replaced below.)* **What it does not say:** that a link found so solves anything; that the model uses it itself; that it works for problems nobody has solved: Haiku, who wrote the questions, knows these laws, and its choice of what to mention can point to them without a sentence that tells. That last point needs problem texts from somebody who does *not* know the law.
**By the rule:** the full loop is built next, starting from the unsolved problem.
Forecasts: (1) .80, (2) .75, (3) .55 came true; void .05 and "name alone does as well" .35 did not.

### Corrected after the independent review (03:20, [review](../reviews/REVIEW_NIGHT2.md))
All figures replayed and recomputed with other code. Established with caveats:
1. **Many questions hint.** By the reviewer's stricter marking 100 of 210 name the mechanism or the very quantity of the law. Those need 4.2 tries. **The other 110 need 9.4 (.20 of blind; shared words 24.4), and all three limits still hold there.** For them, leaving the law out costs 1.4 times the tries, not "almost nothing".
2. Where the question holds no hint *and* the partner's text says something else than the law: 31 of 76 blind. Better than words (51), above one third.
3. Step 8 with a learned scale does nearly as well (7.7; step 29 leads 1.04 to 1.09 times, p .08 to .23). Best rival outside the inner steps: 11.7.
4. **Open:** the names come from collectors who had the law in hand, and one model wrote both sides. Only texts by somebody who does not know the law can settle that.
**What stands:** for *solved* problems, named by someone with the law in mind and described by a model that knows it, the order brings a prepared relative forward among about 190. It does not say when there is none.
