# ADOPT · do other fields' papers foretell which method a field takes up later? Registered 1 January 2027, before any later use after 2012 was looked at by subfield
**Question (VC, second half: hidden structure shared by unrelated fields decides which way is best):** if the build of a problem decides the way, then a subfield whose problems look like those that *other* fields solve with a method should take that method up later, even while it hardly uses it. This is a forecast in time, so the authors' choice cannot have shaped the text that is read.

**Nearest tried:** [SAMEWAY](SAMEWAY.md) (same papers and 24 methods: does one paper's first sentence tell the method named in that paper? weak yes; habit not excluded). **Different now:** later instead of same time; papers read name none of the methods; habit is a rival. **Also near:** PROPERTY_IN_MADE_WORLDS and OWNPROP, OWNPROP2 (closed or stopped: made-up worlds, a system finding the deciding property itself; nothing of that here), INNER3 (closed: a language model's inner step; none is used), X17 (closed: formula parts), WIPE_TEST (closed: nothing is erased or learned over rounds), CROSSLOOK (27 textbook problems, cheapest method known), WINNER (dropped, too little material). GROUPS1: other data. PRICING (closed; no translation between problems is looked for or priced). NEXTQ (exact best questions in ten made fields; one measure nearly decides there; here real fields, no exact best known). TABLES1 (which of eleven ways fills a hidden cell best, measured by us on number tables; here use by others, over time).

## Set-up, frozen in this commit ([adopt.py](../../experiments/ADOPT/adopt.py))
- Cut 2015, later = 2016 to 2026. Subfields (first arXiv category) with 500 papers before and after.
- **Reader:** plain words, one per method, fitted on texts up to 2015 of *other* groups of fields only. It scores up to 400 papers per subfield that name none of the 24 methods; sentences naming one are left out. A subfield's mean over all methods is taken off.
- **Cells:** subfield and method where early use is at most half of the overall rate. **Pairs:** two subfields of one group, same method, early rates within a factor 1.5. **Score:** share of pairs in which the one ranked higher uses it more later (.5 = guessing). Ranges: subfields drawn.
- **Rivals:** own early use; use among neighbours (shared categories); both together = habit.
- **Control:** scores exchanged between subfields of a group, 500 times.

|| claim | needed |
|---|---|---|
|A1|other fields' papers foretell later use|words: range above .5, and the control as good in under .05|
|A2|beyond habit|habit + words minus habit: range above 0|

Control mean outside .47 to .53: no verdict. A1 without A2: "yes, but habit tells as much". Neither: "not shown".

**Seen (exploratory, cut 2005, later 2006 to 2012: [first](../../results/ADOPT/dev_1.log), [after repairs](../../results/ADOPT/dev_2.log)):** nothing. Words .521 [.450, .592], added to habit −.022 [−.104, .053]; 48 subfields, two groups. The set-up was not tuned on this; the repairs were a division by zero and the joint rival.
**Forecasts:** A1 .35, A2 .15, own early use above .5 .85, control in order .95.

## Limits known beforehand
Use is not benefit. "Later use" counts papers that *name* a method; in SAMEWAY's review 38 of 60 really used it. Fashion moves whole groups. A miss does not refute VC: 24 broad methods, plain words and averages over a subfield are a coarse look.
