# Review of BOXES and STUDY1 (26 December 2026, independent reviewer)
**Verdict.** Every count replays exactly, and my own code gives the same counts. The main effect is real for these machines: the fitting note helps, and the one added sentence turns 0 of 8 into 7 of 8. **What does not hold is one explanation and some wording:** the failed tries did *not* simply "lack the view, not the data", "both halves named" is wrong for 2 of the 7 hinted successes, and the third find of STUDY1 is not a mere memory.

|claim|verdict|
|---|---|
|1 fitting note: 8 of 10 against 1 of 10|holds with caveats (5 builds, the notes are tried one by one)|
|2 two notes: 0 of 8, with the sentence 7 of 8, sentence alone 0 of 8|counts hold; "both needed" with caveats (one try per machine; the sentence also points at the shelf; 2 of 8 machines need only one note)|
|3 36 of 37|number holds; "they lacked the view, not the data" does **not** hold|
|4 no wrong number|holds as stated (25 numbers given in 89 tries, 25 right)|
|5 the layer|holds with caveats (8 of 8 has no committed log; one refusal cell is 84%)|
|6 STUDY1|"not met" is read correctly; "a memory of one machine" is too strong|

Scratch files: `/private/tmp/claude-501/s/723110316957/scratchpad/review_boxes/` (temporary). "Own code" imports nothing from the repository unless I say so. I changed no other file and asked no other model.

## 1. Replays
- **Rules, times: PASS.** Each rule was committed before its run began (transcript start times): hint rule 23:01:30, first hinted try 23:01:46; last controls 23:10:28 and 23:10:45; repeats 22:47:07 and 22:47:17. The later commits removed no line of BOXES.md.
- **Can they be told apart: PASS.** `reference.py 5`: whole 25 of 25 and 60 of 60 right; twins 25 of 25 and 59 of 60 refused; lawless 25 of 25 refused.
- **Scoring: PASS.** `score.py` on the clean files is identical to solver1_clean.txt: `without {'n': 10, 'UNKNOWN': 9, 'right': 1}`, `with {'n': 10, 'right': 8, 'link found': 8, ...}`, `two_with {'n': 8, 'UNKNOWN': 8, ...}`. Before the repeats: with 8, without 2, bare 1, two notes 1.
- **Controls: PASS.** hint, form and gull are identical to the .txt files: `{'right': 7, 'UNKNOWN': 1}`, `{'UNKNOWN': 8}`, `{'broken': {'UNKNOWN': 5}, 'lawless': {'UNKNOWN': 3}}`.
- **Claim 3: PASS (number).** Clean 27 of 28, hint 1 of 1, form 8 of 8. No log of this program is committed.
- **Layer: PASS.** `v0.py ... 4 key_clean.json`: 9 of 10 notes right, two notes 46 of 48 right, `'two_with': {'right': 8}`. Committed file: 445 of 480 right (93%), 877 of 880 false machines refused. The committed v0_fresh.txt does **not** contain the line behind "8 of 8". I repeated it with 60 seeds: 8 of 8 each time.
- **STUDY1: PASS.** `study_read.py ... 10`: a 66.7%, b 10 of 10, c 130 of 130 refused, d twins of a 30 of 30, twins of b 9 of 10 (1 wrong), e 30 of 30. The committed run with 40 has no wrong twin.
- **Transcripts: PASS.** 50, 15, 8, 16 and 15 tries, all claude-haiku-5-5. `audit.py` shows what the text reports.

## 2. Own recomputation
- Answer after 1,000,000 strokes by repeated doubling of the table: equal to the stored answer for all machines. All tables are one-to-one, and every logged test agrees with its table.
- Right / UNKNOWN / wrong: bare 0/5/0, without 1/9/0, with 8/2/0, told 5/0/0, two notes 0/8/0, two without 0/4/0, twins 0/5/0, lawless 0/3/0, hint 7/1/0, form 0/8/0, gull 0/8/0.
- 36 of 37 with own code: 36. The exception is *without*, machine 7 (12 tests).

## 3. Uncertainty
- **With / without:** 7 machines differ, all in favour of the note: exact paired test p = .016 two-sided (.031 with the first table, 6 to 0). The 10 machines come from 5 builds. By build it is 5 to 0, p = .06. 95% ranges: 8 of 10 = 44 to 98%, 1 of 10 = 0 to 45%.
- **Hint / no hint:** 7 to 0, p = .016 two-sided. 7 of 8 = 47 to 100%; 0 of 8 = 0 to 37%. Without the two *steady* machines (see point 3) 5 to 0, p = .06.
- One try per machine and arm, one model, one set of ten notes by one author; the hint and form arms ran after the others, not mixed with them.

## 4. Points of attack
1. **Does the shelf give the note away? PASS.** Position of the fitting note in *with*: 1st 3 times, 2nd 4, 3rd 1, 4th 2. Length rank 1 to 4: 3, 3, 1, 3. Word overlap with the task text mostly favours the *false* relative; the fitting note is last in 5 of 10. Recorded strokes that happen to hold on the machine: 1 of 160 for the fitting notes. Exactly one note differs between the arms. **Caveat:** the transcripts show the notes being programmed and tested one after another. With four notes that is cheap. What is shown is *testing the notes and using the one that fits*, not noticing a likeness. One of the 8 successes (machine 6) says it used no note, and that machine was also opened without it.
2. **How uncertain? PASS as exploratory.** See section 3.
3. **What does the hint sentence do? PARTIAL.**
   - *More work, yes:* tests 23.3 against 18.0, commands 10.9 against 7.4, written tokens 22,300 against 18,200. On false machines the hinted tries also worked more (commands 10.9 against 7.1).
   - *But more tests are not the cause:* in 5 of the 7 successes the true pair showed up with only **12** tests in hand; the unhinted failures had 15 to 24. The sentence without notes also led to 22.5 tests and opened nothing.
   - *What they did:* hinted tries made a table "every numbering against every kind of move". Unhinted tries tested each note as a whole, a few with partial crossings. This supports the author's reading.
   - *"Look at these notes" is unlikely, not excluded:* 7 of the 8 unhinted tries report that they had tested all four notes. But the sentence says "from one workshop ... from another", so it names the form **and** where the halves lie; it is close to a recipe. A control saying only "two of these notes apply here" was not run.
   - *Two of the eight machines (11, 12; steady) need no second note:* their move is one fixed addition. Both hinted answers name **one** note. So "all seven with both halves named rightly" is false: it is 5 of 7.
4. **Repeats: PASS.** All 15 were repeated and all replaced. The effect goes slightly *towards* the claims (without 2 to 1, bare 1 to 0, two notes 1 to 0), but no reading changes. The ban on help stood only in the repeats and later arms, not in the other 35 clean tries.
5. **"Their tests already singled out the true combination": FAIL as an explanation, PASS as a count.**
   - *Nearly forced:* random tests single out the true pair among these 20 in 92% (12 tests), 98% (15) and 100% (24) of cases. So 36 of 37 describes the world and the list, not the tries.
   - *The list matters little, except once:* against my wider list (19 views, 14 moves, 266 pairs) a false structure also survives in 3 of 37 tries; two of these are machine 17, with 18 false survivors each.
   - *The data often were lacking for the answer:* it was fixed in 10. In about 23 of the 36 the tests left could no longer have filled the missing entries. One try (YRXIAS, *with*, machine 7) had the note, the view and the rule and lacked exactly one entry with no test left.
   - *The view often was not lacking:* in **6 of the 8** failed two-note tries (machines 11, 12, 13, 14, 16, 18) the solver had programmed the true way of looking itself and applied it to its tests, but only with that note's own move or a plain rule such as one addition, never with the other note's move. For machine 11 the constant shift stood on the screen (000 to 81B, FFF to 81A, 001 to 81C). The hinted failure (machine 17) printed "rev table-consistent", the true pair, and passed over it. For *bare*, *without* and *two without* the sentence is fair: none of those 18 failures programmed the true view.
6. **Leaks: PASS.** My own scan of all paths: no key, source or other try was read, and no project text appears. Not reported: a few tries wrote helper files into the shared folder `bx/` (an1.py ...; GQWMZA, LVGUTN, YDLXUW, all on false machines). Each wrote its file before running it, so nothing passed between them.
7. **Care or an easy way out? PARTIAL, both.** Care: in 3 of 5 hinted twins the form was found on a large part of the tests and the try still declined. Easy way out: in 10 failed tries the answer was fixed; try IKQSZY (machine 11) even wrote down the three right numbers and answered UNKNOWN. On false machines 0 of 19 tries were wrong (upper limit 18%).
8. **Mirror + jump an accident? PASS.** With only the two true finds in the space (repository layer, my run) it opens 200 of 200 new machines, and 100 of 100 sisters of each build. It is the only new pair these finds allow. Of 1,500 twins of this pair 14 got a wrong number (0.9%), so "280 of 280" is slightly lucky but far inside the limit.

## 5. STUDY1
- **"Not met" is read correctly.** The limit was 80% in cell a; it is 66.7%. The other two named readings do not fit either.
- **Two true structures: yes.** All five programs use exactly the true numbering and fit 100 of 100 fresh sisters.
- **Third find: as handed in it fits 0 of 100 sisters,** because 15 numbers of its own machine are written into it. **But the structure is true:** when that list is learned instead of written in (32 entries, limit 64), the same rule fits **100 of 100** sisters (control: 0 of 20 machines of another build). So it is a right structure with constants in the wrong place. This changes nothing about the rule and nothing about cell a, but it does change the lesson: the proposed sister test would have thrown away a right idea.
- **Too strong:** "recognised unasked". The task said that a second numbering exists, gave the frame look / slots / learn / move and all 4,096 strokes.

## 6. Sentences to change
BOXES.md:
1. "all seven with both halves named rightly" -> "five with both halves named; on the two *steady* machines only the numbering note was named, the move being one fixed addition".
2. "What was missing was neither the pieces nor the skill of joining them, but knowing *that machines are built that way*: the form." -> "One sentence that gives the form, and says that the halves come from two workshops, was enough on 7 of 8. Whether the form alone or the pointer to the notes did it was not separated."
3. "adds ... only cheapness, refusal and bookkeeping, not an ability" -> "opened 8 of 8 against 7 of 8, no difference shown; cost was not compared; refusal is no advantage here, the hinted model gave no wrong number either".
4. "By the rule: form *and* pieces are needed." -> add "for this model, one try per machine; each alone 0 of 8, upper limit 37%".
5. "It stays careful." -> "No wrong number in 8; in 3 of them it had found the form and still declined, in 5 it had found nothing".
6. "The failed tries did not lack data. They lacked the view in which the data are simple." -> "The tests were enough to recognise the true pair among our 20, as almost any 15 tests are; in only 10 was the answer itself fixed. Without the notes the true view was not tried. With both notes on the shelf at least 6 of 8 had it and did not pair it with another note's move."
7. "v0 meets its limits." -> add "one cell is below 90%: with only the way of looking on the shelf 84% are refused; the other 16% were answered *rightly* (steady is a special case of jump)".
8. "(+7 of 10; all seven machines that differ speak for *with*)" -> add "p = .016 by machine, .06 by build; in one of the 8 the solver says it used no note".

STUDY1.md:
9. "It is not a structure but a memory" -> "It is a true structure with 15 constants of one machine written into the program; so it opens no sister. With these learned it fits 100 of 100."
10. "does not tell a structure from a memory; a second case with other constants does" -> "does not show whether constants were written in; a sister machine does. A find that fails there should be reread with its constants learnable before it is dropped".
11. "'found' means *recognised unasked*" -> "recognised without being named, after being told that a second numbering exists".
12. "with these two finds alone" -> true, but the committed run had all three finds in the space; say so or cite the rerun above.

PACKET: claim 2 "neither alone does anything here" -> "neither alone opened any of 8"; claim 3 as in 6; claim 6 as in 9. Too weak: nothing else found.

## 7. Still open
Relevance pointer against form; whether the sentence works on other notes, other builds or a second try; whether a stronger or repeated plain model needs it; whether the effect of the note survives more than five builds or a long shelf, where testing every note is no longer cheap.
