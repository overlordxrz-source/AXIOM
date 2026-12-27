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

## PURE3 (added 27 December 2026, 20:30, same reviewer, no longer blind to the project: I had recommended this test)
Programs: `results/PURE_review/pure3.py`, `pure3_stats.py`. Read as in commit 79d8d3a1.

**1. Scores: PASS.** 16 of 16 agree with my scorer: exact-foreign 4 right, loose-own 4 right; medians 15,556 and 11,794 confirmed. Same 8 worlds as PURE1. In all 16 the text read equals the repository's, one `cat`, no other tool, no stray message, the be-quick prompt in all. First try 20:19:19, registered 20:19:12.

**2. Where a true mixture was found: PASS, with NDBRAM counted.**
- Exact-foreign: worlds 0, 1, 2, 5, 6 (both mixtures each) = **5**.
- Loose-own: worlds 0, 4, 5, 7 (both), world 2 (one, for button A only) = 5, and **world 3 (NDBRAM) = 6**. Its four directions A (2,7), B (1,8), C (9,15), D (3,1) are all right, and each fixes the kept mixture (A and D: a-3b; B and C: a+7b). The account even says "each button preserves its own linear functional". It does not say that the buttons pair up, and it did not get further. I count it as found. Both mixtures in full: 5 against 5.
- All mixtures named are true.

**3. Rule and p values: rule PASS, p values PARTIAL.** With 5 or with 6 for loose-own the outcome is "undecided", since exact-foreign has 5. The p values are arithmetically right but **one-sided**, and no side was registered. My figures for PURE1 and PURE2 are two-sided, so ".031" here and ".031" there are not the same strength. Two-sided:

|comparison|found|right|
|---|---|---|
|exact-foreign / far|5:0, p = 0.0625|4:0, p = 0.125|
|loose-own / far|5:0, p = 0.0625 (with NDBRAM 6:0, p = 0.031)|4:0, p = 0.125|
|own words / exact-foreign|3:0, p = 0.25|4:1, p = 0.375|
|own words / loose-own|3:0, p = 0.25 (2:0, p = 0.5)|4:1, p = 0.375|

**4. "Changing only one thing": FAIL for loose-own, PARTIAL for exact-foreign.**
- **Loose-own now asserts the link for this very apparatus:** "there *is* one fixed mixture of the two numbers … that some buttons leave quite untouched". Its parent says so of pendulums only, and the own-words sentence says only "can happen". The solver is told that the link exists here. That is a third difference, and it alone might account for the gain. Not declared.
- Also changed there: the sentence on two unlike pendulums on a slack string is gone, "swells and fades" became "jumps about". "Motions" and "records" stayed, so the words are not wholly the puzzle's own. "Whichever button you press, both numbers soon change" is not true of every entry (in 513 of 11,552 a number stays); in world 4 button B leaves the start itself as it is.
- Exact-foreign: nouns and heading as declared; "whether it does *here*" lost its "here". More important, "so many times", "modulo 19" and "a ring of 19 marks" are the puzzle's own arithmetic. It is the own-words sentence with nouns exchanged, not a note such as another field would write.
- Exact form and invitation to check still move together, as the file says.

**5. Sentences that say more than was shown**
|sentence|wording I would accept|
|---|---|
|"each cure alone lifts the note from 0 to about 5 of 8, both together to 8"|"5, 5 (or 6) and 8 were seen; that both together do better than one is not shown (3:0, p = 0.25), and *loose, own* also asserts that the link exists here"|
|"A note in another field's words can carry the link, if it says it exactly"|"The own-words sentence still worked in 5 of 8 worlds with its nouns exchanged for another field's, its arithmetic kept". "If" claims that exactness is needed; the 0 it rests on is one note.|
|"paired, one-sided p = .031 … p = .0625"|add the two-sided values, 0.0625 and 0.125, and that the side was not registered|
|"Neither foreign words alone nor looseness alone is *the* cause"|"Neither alone stopped the note in all worlds; by the rule the question is undecided"|
|"without naming the mixtures; read that way it is 6"|fair; I read it that way|

**What this changes in my own review above**
- "No mixture was found in under 17,000 tokens" holds for PURE1 and PURE2 only. Here five were found with 7,683 to 15,861 tokens. PURE1 quotes the figure; it should be limited there.
- I said that pendulums, being linear, invite the test "is the button affine?". Two loose-own tries (worlds 1 and 6) made the same test with no pendulum in view. So the word "mixture" or habit is enough; the pendulums' part is weaker than I wrote.
- Giving up early is now the sharper rival: the five tries that found nothing are exactly the five that stopped under 4,000 tokens (1,811 to 3,887); all eleven that wrote more than 7,000 found at least one mixture. Cause or consequence stays open.

**Verdict on PURE3: the numbers and "undecided" are established as stated. The reading of the four corners is not established:** the corners differ in more than two things, and the steps from 5 to 8 are within chance. **Cheapest repair:** the loose-own text with "it can happen that some buttons leave …" in place of "there is", the same two corners again beside the two old ones in one run, on 8 new worlds, with a solver not told to be quick.
