# INNER4: INNER3 once more, with its fault removed and other new laws (27 December 2026)
*Fixed by the commit that adds this file. No law collected, no text written.*
**Nearest tried:** [INNER3](INNER3.md): **void**, because the texts of the new laws carried a common mark and most candidates were old texts, which helped step 29. Before it [INNER2](INNER2.md) and [INNER1](INNER1.md). **Different now, one repair:** *candidates are only texts written in the same run.* Everything else stays: model, step 29, scale from the 553 old texts, tests, limits, control. After the fact, INNER3's own data pass this way (words 13, step 29 5 of 41 blind); **that is why the repeat needs laws nobody has seen.**
**Which question, which rivals, what changes:** as in INNER3. *Yes* → step 29 becomes the finding part of the first full loop (find, try, reject, solve). *No* → likeness inside this model is dropped as a finder. **Rival left open there:** the model has *read* these likenesses; 40 of INNER3's 42 laws were widely stated. Now each collector must bring at least 12 rules for which it knows no text that links any two of the situations.

**Material.** As in INNER3: two collectors (Sonnet), list of used rules now 137 + the 63 collected for INNER3, thrown-out ones too; five planted entries (three known in other words: at least two must go as known; two inexact: both must go; otherwise a fresh merger repeats); two mergers, **the first decides**, a different verdict of the second makes the result fragile; Haiku describes by name only, INNER2's instruction, 13 to a call, never two of one law.
**Program:** `RUN=INNER4 ONLYNEW=1 python3 experiments/inner/inner3.py score OUT OLD`. It still prints INNER3's old figures unchanged. *Made-up data, now with a mark common to all new texts:* the old reading says "yes" where there is no link (void by its control, .22), the repaired one does not (control 1.00); with a planted link of .3 it says yes. In [24 made-up runs without any link](../../results/INNER4/no_link_trials.txt) it said (1) yes once and never both.
|verdict|limit|
|---|---|
|(1) fewer tries by step 29 than by shared words|p at most .05|
|(2) fewer than by the model's word vectors (step 0)|p at most .05|
|(3) average tries at most one third of blind order|no test|
**Yes** = (1) and (2) and (3). *(1) no:* the line of likeness inside this model is closed. *(1) yes, (2) no:* word meaning is enough. *(1), (2) yes, (3) no:* real but too weak for a finder.
**Void** if fewer than 20 laws have a question, or laws dealt anew need less than 80% of the blind tries. A second void ends this line for tonight.
**Beside, no gate:** laws not widely stated alone (the figure to look at for the reading rival), the other steps, macOS sentence vectors, words and step 29 together.
**What a yes would not say:** that the model uses this order, or that a link found so helps to solve anything.
**Forecasts** (ledger): (1) .88; (2) .80; (3) .85; void .07; step 29 also ahead of shared words on the not widely stated laws alone, if at least 6: .70.

## Result (27 December, 01:13): **yes**, all three (not yet reviewed)
([score](../../results/INNER4/score.txt), [second merger](../../results/INNER4/score_second.txt): same verdict.) 48 laws, 210 situations; both mergers found all five planted entries; control .99.
|order of the candidates (175 to 200)|links to try until the first true one, mean|
|---|---|
|blind|47.4|
|sentence vectors built into macOS|21.8|
|word vectors of the model (step 0)|14.3|
|shared words|14.2|
|**step 29, fixed beforehand**|**6.0** (half of the questions: 2 or fewer)|

1. (1) yes: 2.1 times fewer than by shared words (1.7 to 2.6), 40 laws to 6, p .00005. 2. (2) yes: 1.8 times fewer than by word vectors (1.5 to 2.2). 3. (3) yes: .13 of the blind tries. Step 29 is again the best of the eight steps, as on the old laws.
4. **The reading rival gets weaker:** on the 19 laws for which the collectors knew no text that states the link, step 29 needs 6 tries, shared words 16, blind 48; no worse than on the widely stated ones (6, 13, 47). That is the collectors' judgement from memory, not a search.

**What it says.** A finished language model carries, half-way through, an order in which things from different fields that obey the same law lie close together, clearly closer than their words show. That is a piece of the space the owner means by HRLR, found in place and not built.
**What it does not say.** (a) *The texts state the law* ("how the quantities depend on each other"), in the words of their own field. So this is likeness between two *stated* laws. An unfamiliar problem does not state its law. (b) Nothing here shows that the model *uses* this order, or that a link found so helps to solve anything. (c) A good modern sentence-likeness model was not a rival (it would be a download); the one built into macOS is weak.
**By the rule:** step 29 becomes the finding part of the first full loop. **Before that** the gap (a) has to be tested: problem side without its law.
Forecasts: .88, .80, .85 came true, void .07 did not; not widely stated .70 came true.
