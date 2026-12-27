# FAR1: does a note from another field help when its writer has never seen the puzzle? (registered 27 December 2026, 22:46, before any of these puzzles was tried)
**Question (HRLR, second capability: every piece is known, the link is not seen):** in [PURE3](PURE3.md) an exact sentence about pendulums led to the hidden mixtures in 5 of 8 worlds. But I had made it from a sentence about the puzzle itself, by changing nouns. **Would a text about real pendulums do it, by a writer who knows no puzzle? And how exact must it be?**
Nearest tried: [PURE3](PURE3.md) (exact and loose note, both by me, who knew the puzzle), different now: writers who know no puzzle; three levels of exactness on the same subject by the same writers; twelve new worlds; all arms in one run; a control note by the same voices. Also near: HOLE1 (far notes used, but written from the very rules), NAT1 (partner nobody wrote for it: not tested, no room).
**What it can rule out:** CARRIES would rule out that PURE3's note helped only because it was *the puzzle in disguise*. NOT ENOUGH would not prove the opposite (PURE3's own sentence is not in this run).

|outcome|what it changes in the HRLR layer|
|---|---|
|CARRIES|such texts can serve as they are; next: the note among many others, the solver or a finder has to pick it, every reading charged|
|FORM CARRIES, OWN TEST STOPS|the layer must drop what is only true in the far field; next: a check that keeps the form and drops the rest|
|NOT ENOUGH|handing over such a text does not do it; next: a step of its own that rewrites it for the puzzle (this run already asks for part of that: the solver must hand in one statement about the tables)|
|undecided|nothing is built on it|

## Set-up ([puzzles](../../experiments/pure/make_far1.py), [solver](../../experiments/pure/run_far1.js), [counting](../../experiments/pure/score_far1.py), [all notes](../../results/FAR1/notes.json))
- **Worlds:** 12 new ones of PURE1's kind (complete tables mod 19, 4 buttons, two hidden mixtures a + k b and a + m b, shortest way 9, 12 allowed). Plain a + b and a - b are never the hidden mixtures. Checked from the texts alone: 0 faults.
- **Notes:** four voices (columnist, lecturer, laboratory, engineer), a fresh session each; each voice serves three worlds; word for word, under the line "A note from quite another field, which may or may not be of use here".
- **What the writers were told** (all of it, but for the voice): "two unlike pendulums, one longer and heavier than the other, joined by a weak spring, so that a push on either one ends up moving both. Write down the most useful thing to know about how to look at such a pair when you want to understand it, predict it or bring it where you want it. … *general*: for a curious reader, no formulas and no numbers. *student*: for a beginning student, exact in words: say precisely which quantities you mean and how each is formed from what is seen. *laboratory*: for someone who has only a table of measurements of such a pair, exact enough that they could test on the table whether what you say holds there, and say how to test it. … Write only about pendulums." So they knew nothing of a puzzle or this project (all they were shown was searched), but the brief leans towards tables, tests and steering: that lean is mine.
- **Five arms, one try a world, 60 tries:**

|arm|text|what of it is true in the puzzle, what is not|
|---|---|---|
|**general**|two patterns that do not disturb each other|true, but no form to test|
|**student**|two quantities, one reading minus a ratio times the other, neither affecting the other|the form is true; that each swings evenly in time is not|
|**laboratory**|the same form, "exactly two values", try values, and a test (previous + next entry against the present one: a straight line)|the form is true; **the test fails here even for the true mixture**, and some notes say that a failure refutes the claim|
|**other**|one pendulum dying away, as exact as laboratory (control)|nothing|
|**own**|PURE2's sentence in the puzzle's words (ceiling)|all; no numbers|

- **Solver:** Claude Haiku 5.5, effort medium, in its head, one `cat`. Changed after PURE3's review: a solver type without the instruction to be quick, "there is no hurry … do not stop at the first idea that fails", and a field for a general statement about the tables that it checked. A try with any other tool is void and made once more.
- **Trials on spent worlds:** with the *own* sentence, two worlds of PURE1: mixtures named and right in 2 of 2 at effort medium and 2 of 2 at effort high, same cost, so medium. Without a helpful text (two with nothing, two with my old unrelated pendulum note): named in 0 of 4, right in 1 of 4 by plain search from both ends, 31,000 to 51,000 written tokens. So this unhurried solver can sometimes answer *without* seeing the link: that is why naming decides and not the answer. ([files](../../results/FAR1/trial/))
- **Counted:** (1) *named*: the solver asserts a hidden mixture for a button that really keeps it (mixtures tried and rejected do not count). A pattern search first; then I read all 60 accounts in shuffled order without the arm, and the reading decides. (2) right answers; (3) written tokens.

## What decides, on (1), over the 12 worlds, two-sided exact paired tests
- **The run counts** only if own is at least 9 and other at most 3.
- **CARRIES:** laboratory better than other with p <= .05 (6 to 0, or 8 to 1), with successes from at least 3 of the 4 writers.
- **FORM CARRIES, OWN TEST STOPS:** laboratory at most 2, student better than other with p <= .05.
- **NOT ENOUGH:** laboratory at most 2 and student at most 2. Else **undecided.**
- Beside it, a label only with p <= .05: student or laboratory against general (*exactness counts*). Results also by writer.
- A true rate of .6 against .02 would be found in 77%, .5 in 54%: for a middling effect "undecided" is likely.
- Run in blocks of four whole worlds, all arms together; plan usage is looked at between blocks, results are not.

**Forecasts** (ledger #556 to #559): the run counts 85%; CARRIES 30%; NOT ENOUGH 25%; student or laboratory beats general with p <= .05 20%.
**Supplied by me:** the worlds; the subject (I know that two joined pendulums have the puzzle's build; I asked for *unlike* ones after a first set on identical ones named only sum and difference; that set is kept in the file and not used, except its fourth note, the control); the handing over. So this tests *using* a far text, not finding it, and not whether a system would make the link by itself.
**Limits known now:** one build of worlds, one small solver of the same family as the writers, four texts an arm (not twelve independent ones), one try a cell. The first set of writers was relayed the owner's one-word message "update"; harmless as far as I can see.

## Result (23:28; [table](../../results/FAR1/result.txt), [all accounts, shuffled, without the arm](../../results/FAR1/tries.blind.txt); NOT yet reviewed)
|arm, 12 worlds each|hidden mixture named|right answer|written tokens, median|speaks of "linear" or "affine"|
|---|---|---|---|---|
|general|**0**|0|21,963|12|
|student|**0**|0|24,106|7|
|laboratory|**0**|4|51,387|2|
|other (control)|0|1|42,887|2|
|own words|**12**|12|48,253|3|

**By the rule: the run counts (12 and 0), and the outcome is NOT ENOUGH.** None of the 36 tries with a far note named a hidden mixture. Own words against each far note: 12 worlds to 0, p = .0005. The four right answers with the laboratory note came from plain search from both ends (all four accounts say so, none names a mixture); against the control 4 to 1, p = .38. No label for exactness: all three levels are at 0. My reading of the accounts and the pattern search agree in 60 of 60; no try was void.
**What the solver did with the notes** *(read afterwards, from accounts of at most 50 words and one statement; the thinking is not kept)*: with the *general* note all 12 accounts report a test whether the tables are linear or affine (control 2), find that they are not, and mostly conclude "no shortcut". So something *was* carried over from the pendulums, but it was their linearity (the notes say that the two patterns are "added together"), which is false here; the two undisturbed patterns, which are true here, were not turned into anything checked. With the student note 7 did so. With the laboratory note hardly any account mentions the note at all.
**So what did PURE3's exact pendulum sentence have that these lack?** *(a guess to be tested, not a finding)* It said what a *push* does: "some pushes may change both positions and still leave a certain mixture of them as it is". These notes say how the pair *moves by itself in time*. The puzzle has buttons and no time. The deciding statement, *which actions leave which mixture alone*, is not what these writers thought worth telling, though it is true of pendulums and some student notes come near it ("a force on a bob drives the sum in proportion to …"). It also kept "modulo 19".
**What it means for HRLR.** Handing over a text by a writer who does not know the problem did nothing here, however exact, for this solver, though the same solver uses the same link in every world once it is said in the puzzle's terms. The gap is not the search for the numbers (it finds those itself) but the step from "what is true of pendulums" to "what to check in these tables".
**Not shown:** that far texts cannot help (one build of worlds, one small model, one subject, four writers, one note at a time); that exactness does not matter in general (nothing moved, so nothing can be compared); why. A true rate of up to 22% in one arm is not excluded (up to 8% over all 36, if they were one kind).
**What changes (as registered):** next is a step of its own that rewrites the note as statements about the puzzle, and lets the tables decide which hold. Forecasts: #556 yes, #557 no, #558 yes, #559 no.
**Departures:** the second and third block ran as one batch (the first had cost 2% of the 5-hour limit); I had seen accounts of the first block, unsorted, before the second began; nothing was changed.
