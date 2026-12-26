# Can a likeness score reject a false relative? A look on saved states (26 December 2026, 19:33)
*Exploratory, no verdict, not reviewed. Same texts as INNER2, and step 29 was picked on them. Forecasts were logged before the run (#380, #381). No new text, no new model run. [Program](../../experiments/inner/none_look.py), [output](none_look.txt).*

**Why.** The owner's north star has three parts: find links between distant fields, **reject misleading ones**, use them. The second part had hardly been tested here at all.

|512 questions, 83 laws, average over laws|shared words|word vectors (step 0)|step 29|
|---|---|---|---|
|the true partner beats the unrelated situation that shares most words with the question|.196 *(low by construction)*|.415|**.708** *(partners drawn by lot: .275)*|
|partner in the pool or taken out: told apart by the best score (.5 = not at all, 1 = always; best of three ways)|.574|.593|**.636**|
|threshold that lets 10% of the empty pools through: share of questions where the right partner comes first and passes|.107|.124|**.157**|

**What it says.**
1. *Between two candidates,* the middle steps of an untouched model mostly prefer the relative over the look-alike. That is a real, if modest, piece of "not fooled by words".
2. *Saying "none of these"* hardly works. There is nearly always some unrelated situation that lies as close as a true relative would. A threshold strict enough to refuse nine of ten empty pools keeps only about one relative in six.
3. So a score of likeness can **propose, not reject**. This agrees with the owner's version of HRLR, where links are *tried* and false ones thrown out, and with [X16](../../research/foundations/X16_POPULATIONS.md): if two links fit equally well, only trying decides. It is no evidence that trying works.

**What it does not say.** Partners are the links Claude agents listed; "unrelated" means that neither sorter named the two laws as related, so a few false relatives may be real ones nobody listed. One small altered model, one kind of address, simple thresholds only. A reader that sees both texts together was not tried here.
**What follows.** The test of rejecting belongs where a link is *used*: a false relative handed over must not lower the solver's result, and the solver must be able to drop it. That arm is already in test T1 (random, false, near, far relative). No new line is opened.
