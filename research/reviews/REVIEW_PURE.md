# Review of PURE1 and PURE2 (independent, 27 December 2026)
Reviewer: a fresh agent that did not produce the work. Own programs and outputs: `results/PURE_review/` (`solve.py`, `more.py`, `stats.py`, `finder_ctrl.py`, `pieces.py`, `dump.py` and their `.txt`). Everything was scored from the puzzle texts; the author's key was used only to sort tries by world and arm. No heavy program was needed. The two files were read as they stood in commit ecd5de96.

## Short result
The numbers are right: all 64 scores, all token counts, all 72 look-ups, the 8 worlds, the link sentences. The rules were applied as registered. What does not stand is part of the reading: "it failed at being carried over", "three steps with very different prices", "every look-up right", and PURE1's "far notes must say more than the sort of link", which PURE2 itself contradicts.

## A. Scores and worlds: PASS
- **Scores.** My scorer agrees with the author's in 64 of 64 tries: nothing 0, look 1, placebo 1, far 0, link 8; far+translate 2, placebo+translate 0, own words 7 (of 8 each).
- **Worlds, from the texts.** 8 distinct worlds, each in 8 texts with identical tables, start, goal and limit. Shortest sequence 9 in all; places nearer than the goal 263 to 337; all 4 tables have 361 entries and every button is a permutation. Each button keeps exactly one mixture on all 361 entries, two buttons share each, and the moving coordinate depends only on itself. Random pressing (12 presses) passes the goal in 0.05% to 1.3% of runs, so chance answers are excluded.
- **Link sentences:** true on every entry in 8 of 8.
- **Look-ups:** 72 of 72 right, 8 of 8 ends right.
- **What the solver saw** equals the text in the repository in 64 of 64; one `cat`, no other tool, model `claude-haiku-5-5` in all.
- Small: `run.txt` lists the garbled hand-in (look, world 3) as "wrong 1"; it is a broken form, as PURE1 says. Two tries (far world 1, placebo+translate world 4) had a first hand-in refused by the form and a second accepted; not mentioned, harmless.

## B. Which tries found a true mixture: PASS on the counts, PARTIAL on what they can mean
- By my own reading of all 56 accounts without the finished link: look world 0 (one mixture, "A and C keep b-a fixed"), far+translate worlds 0 and 5 (both), own words 8 of 8 (both). No mixture in words was missed in the far, look, nothing or placebo arms. All mixtures named are true and given to the right buttons.
- **Near miss not seen by `named.py`:** placebo, world 0: "Found no regularity in the tables beyond A(a,a) diagonal values". A maps every place with a=b to a place with a=b (checked). That is a slice of the true mixture a-b.
- **The transcripts cannot settle "found but not reported".** The thinking is stored empty (0 characters in all 82 transcripts) and there is no visible text besides the hand-in of at most 50 words. "Not named" is what is shown, not "not found" or "not tried".
- **Wrong notions were often of the right kind.** In 3 of the 6 failures with far+translate the solver states the idea correctly in general terms: world 1 "the hinted invariant mixtures are eigen-like coordinates", world 3 "could not find a conserved mixture to exploit", world 4 "the note's invariant-mixture idea gave no shortcut". They then failed to *find* it. And in 7 of 8 tries with the *placebo* note plus "translate" (all but world 5) the account speaks of an "invariant" or "button-preserved quantity" that it looked for or missed, though that note names none.

## C. Written tokens: PASS on the counts; effort is confounded with the arms
Medians reproduced exactly. Tries under 6,500 tokens: far 5, look 6, far+translate 5, placebo+translate 6, placebo 4, nothing 1, own words 0, link 0 (of 8 each).
- **Effort alone does not find the mixture:** nothing and placebo have 9 tries of 17,000 tokens or more, none names one.
- **But no mixture was ever found in under 17,000 tokens** (link arm aside), and 13 of the 16 tries with a far note stopped before that. Of the 3 that went on, 2 found it; own words 8 of 8, all above 17,000. 2 of 3 against 8 of 8 is no difference one can show (p = 0.27).
- **Cause or consequence: open.** Finding makes a try longer (the solving itself costs about 9,700, see the link arm), so part of the gap is a consequence. But the far note *lowers* the writing against nothing (paired p = 0.016), and "look" has the same low median: by the accounts the solver tests a first idea (after a far note mostly: is the button affine or linear?), sees it fail, stops. Own words say what to check and where, and nobody stopped early.
- **Not reported and relevant:** the solver ran as the agent type "Explore". Its system prompt says it is "a file search specialist" and "meant to be a fast agent that returns output as quickly as possible". The same in all arms, so it does not favour one, but it pushes towards early giving up, which is the very thing that separates the arms.

## D. Attack points
1. **Pure case: PASS with a remark.** No rule is missing and the tables settle the answer. The link sentence adds no fact in the logical sense. It does hand over the result of a search: two numbers, the grouping of the buttons, and that each coordinate runs by itself. The last cannot be checked "on any entry"; it needs pairs of entries. Own words and the far note assert nothing about these tables ("can happen", "may or may not be of use"), so "no fact" holds, but both hint that it pays to look for this form.
2. **Leaks: PASS for the counted runs, FAIL for the trials as described.**
   - Counted: context identical in all 64 tries except the text and the folder name (`pr`, `pr2`). File names are random letters, order shuffled, no project file, no note, no key. A list of skill names with general advice on analogies was in view of all. The answer form asks "which regularity of the tables you used, if any": "nothing" is therefore not quite nothing. Same in all arms.
   - **Trials:** all 10 got a relayed "user request" (the meaningless word "cvobtibuse") that "wins" over the task, and 8 of 10 also a long pasted message about AXIOM, on a changed representation in which one sees "which individual parts you're solving" and on "hidden parts". PURE1 does not say so. One of the two trial tries with the sort of link is among the 8. The trials should not be cited as evidence, also not as PURE2's "nearest tried".
3. **Far note as carrier of the same link: FAIL.** The two differ in much more than the field:

|in own words, not in the far note|in the far note, not in own words|
|---|---|
|"modulo 19"|another field to be mapped: positions, pushes, records, string|
|"so many times the first plus so many times the second" (whole multiples); far: "so much of"|"may or may not be of use here"|
|"tables of this kind"; "buttons"; "a and b"|time: motions that go on by themselves, "swells and fades"|
|"you can check on the entries whether it does here"|"each running by itself" (own words say only "falls apart")|
|"may change both numbers and still leave"|"Whichever of them you push, both soon swing" beside "some pushes leave [a mixture] quite untouched", which is confusing|
|80 words|114 words|

   - Pendulums also carry a **false hint**: their motions are linear, while here only the mixture is linear and the one-number maps are arbitrary. "Is the button affine?" is what a faithful reader of that note would test, and 10 of the 16 accounts with a far note report it. (Look world 2 and placebo world 2 tested linearity without such a note, so part of it is habit.) The own-words sentence carries no such hint.
   - How much of 8 against 0 this explains: possibly all of it. Nothing in the data separates these differences. Section B speaks for exactness rather than foreign words, since several solvers had the general idea and lacked the form to test.
4. **Placebo and translation: PARTIAL.** The placebo is fair as "any extra text" (125 against 114 words, same opening). It does not promise that a question becomes smaller, so it does not control for that push; "look" does. The request to translate is fair in wording but asks for the impossible with the placebo. Whether anyone translated is **not measured**: the form does not ask for it and the thinking is not kept.
5. **Decisions: PASS.** Registered at 19:55:41 and 20:08:50, first counted tries at 19:56:16 and 20:08:57. Room, far note "not shown", B, translation "not shown": all as fixed. Marked as read afterwards: the accounts. **Not marked as added afterwards:** the finder (PURE1) and the three steps (PURE2). Texts and key of PURE1 were committed at 20:04, during the run; they equal what was read.
6. **Statistics: PARTIAL (none given in the files).** Exact paired two-sided tests over the 8 worlds:

|comparison|mixture found|right|
|---|---|---|
|link / nothing|8:0, p = 0.008|8:0, p = 0.008|
|link / look|7:0, p = 0.016|7:0, p = 0.016|
|link / placebo|8:0, p = 0.008|7:0, p = 0.016|
|own words / far|8:0, p = 0.008|7:0, p = 0.016|
|own words / placebo+translate|8:0, p = 0.008|7:0, p = 0.016|
|own words / far+translate|6:0, p = 0.031|**6:1, p = 0.125**|
|own words / look|7:0, p = 0.016|7:1, p = 0.070|
|far+translate / placebo+translate|2:0, p = 0.5|2:0, p = 0.5|
|far / nothing, placebo, look|0:0, 0:0, 0:1|p = 1|

   - The large contrasts stand. Own words against far+translate stands for finding only, and not after correcting for the number of comparisons. Far against nothing shows no effect and does not show that there is none: 0 of 8 still allows a rate up to about 37%.
   - Own words against far is a comparison across two runs, not a side-by-side one (same model, same context, 12 minutes apart). Acceptable, should be said.
   - **Worlds 0 and 5:** their mixtures are simple (a-b and a-4b; 2a+b and 4a+b). So are those of worlds 4 and 6. Both successes falling among these four has chance 0.21: suggestive, not shown. World 0 is also the only one solved under "look" and the one with the near miss, so it is probably an easy world.
7. **Finder: PARTIAL.** Reproduced: 12.6 look-ups, 1,600 of 1,600. My control without any link: a random button passes "three changes point the same way" in 7 of 4,000 cases, so the rule is sound. But the comparison is not like with like. The program was given the exact form, modulo 19 and the test (compare directions of change), written by someone who knew the structure; it finds the mixtures, not the answer; and look-ups are set against tokens. It shows that the *tables* give the link away cheaply once the test is known, not that finding is cheap for a solver.
8. **"Three steps with very different prices": FAIL.** The steps were not measured separately. Success rates (1 of 32, 2 of 16), tokens (40,000) and look-ups (13) are different units. The 40,000 include using the link. "Saying it in terms of the problem" was never observed, and Section B shows failures after a correct general translation, which belong to step three. "Never" and "1 of 32" also contradict each other.

## E. Sentences that say more than was shown
**PURE1**
|sentence|wording I would accept|
|---|---|
|"here the unseen link is the *whole* difficulty. With every fact in view and every look-up right the solver fails"|"Being told the two mixtures and the grouping was enough in 8 of 8. In a separate control nine forward look-ups per world were all right; in the long searches look-ups did go wrong." Three accounts report wrong look-ups themselves (placebo 1 and 5, nothing 5), and placebo 2 gives D(11,15) = (15,1) where the table says (3,3). Looking up backwards was not controlled.|
|"one sentence that adds no fact makes it right every time, with half the writing"|"three sentences that follow from the tables, with the numbers and the grouping, …; half the writing of *nothing*, twice that of *look* and *far*"|
|"In five of eight … found they are not, and gave up early"|"Five name 'affine' (worlds 1, 2, 3, 4, 7), a sixth 'linear'; world 1 went on to 20,044 tokens, more than the median without a note"|
|"That is a wrong *translation*, not a refused note"|"The accounts suggest …; the thinking is not kept"|
|"*far notes must say more than the sort of link*"|Mark as overtaken by PURE2: a sentence with only the sort of link sufficed when it was said exactly and in the terms of the tables. "*This* far note was not enough."|
|"How hard is the link to find? For a small program that knows the sort of link, not at all"|add "added afterwards" and "that has been given the exact form and the test"|
|"the solver found the true mixtures itself in both" (trials)|add that the trials had a message about AXIOM in view|

**PURE2**
|sentence|wording I would accept|
|---|---|
|"Knowing the *sort* of link was enough for this solver to find the link itself, in every world"|"One sentence that gives the exact form of the link in the terms of the tables, and says it can be checked on the entries, was enough in 8 of 8 worlds"|
|"The far note, which names the same sort of link, gave nothing: it failed at being carried over"|"This far note, which describes the same sort of link less exactly and from a field with linear motions, gave nothing in 8. Whether it failed at being carried over, at being too vague, or by early giving up is open." The file's own "Not shown" says half of this; the bold sentence and the commit title should not say the opposite.|
|"the work falls into three steps with very different prices"|"One may *think* of three steps; the prices of the steps were not measured separately (reading added afterwards)"|
|"the solver never got it by itself: 1 of 32"|"named one in 1 of 32"|
|"in the two worlds in which the translation succeeded the answer followed"|"in the two worlds in which the mixtures were named"|

**Cheapest next test** (written before I opened PURE3, which was registered at 20:19 while I worked). The two missing cells of a square, *own or foreign words* by *exact or vague*:
(a) the far note made exact: "so many times the first position plus so many times the second, counted round a dial of 19 marks", "you can check it on the records";
(b) the own-words sentence made vague: "a certain blend of the two numbers, so much of the first and so much of the second", without "modulo 19", "times" and "check".
On the same 8 worlds this is 16 tries, about 10 minutes. (a) high and (b) low: exactness. (a) low and (b) high: foreign words. Both high: either suffices. Both low: both are needed. Fix beforehand: a mixture named in at least 6 against at most 2. Three things to add: a solver type without "return as quickly as possible"; a field in the answer form for the statement about the tables, so that translating is seen; and the pendulums' linear motions taken out or denied ("each motion may be of any kind").
PURE3 is this square with the same thresholds; I endorse it. It lacks the three additions. Its "exact" sentence also keeps "you can check whether it does here", and its "loose" one drops it, so exactness and the invitation to check still move together; a "high" for exactness should be reported as "exact form plus invitation to check".

## Overall verdict
- **PURE1: established with caveats.** Established: with complete tables Haiku fails without the link (0 of 8) and succeeds when told it (8 of 8); this far note did not help. Caveats: one build of worlds, one solver under a "be fast" prompt; "every look-up right" is wrong; the conclusion about far notes is overtaken; the trials were not clean.
- **PURE2: established with caveats for finding from the own-words sentence (8 of 8, against 0 and 2 with the far note). Not established: that the far note fails *at being carried over*, and the three steps with their prices.** By its registered rule the outcome is "B", but B as worded ("does not carry it over") is one of at least three readings left open.
- Limits of this review: the thinking of the solvers is not kept, so all statements on what they tried rest on their short accounts; I read those alone, knowing the arms.
