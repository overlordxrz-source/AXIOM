# Independent review of HOLE1 (27 December 2026)
Reviewer: a fresh agent (Claude Opus 5.6) that shares no context with the author. Reviewed: [packet](PACKET_HOLE1.md), [registration with result](../preregistrations/HOLE1.md).
Work folder: `results/HOLE1_review/` (`copy/` = the replayed copy, `code/` = my programs, `out/` = their output). No existing file was changed.

## Verdict: **established with caveats**
**What stands.** With a note in view that tells the true rule in another field's words, this solver named a rule that solves the case in 22 of 41 cases, against 11 when asked again without notes. My own code gives the same numbers: gain over *again* **+.268 [+.038, +.499]**, over *lot* **+.195 [+.013, +.378]**. In 11 cases only *inner* solves, in none only *again*. I read every solving rule: apart from one case that moves no gain, all of *inner* and *again* state the true rule.

**Caveats, the weightiest first**
1. **The YES hangs on the comparison with *lot*, and that is fragile.** One more solved case in *lot* can take the label away, and there is a candidate: a refused rule in *lot* (land, case 30) that in one of three readings is exactly the true rule. The gain over *again* does not have this weakness.
2. **The notes do not share "only the idea".** They tell the whole rule, side cases included. The two kinds that bring 6 of the 11 extra cases (news, walk) do so nearly in the rule's words.
3. **"No gain where none is in view" is not shown.** The range is [-.37, +.37], and the difference between the two sets is not shown either (p about .1).
4. **Not shown to be better than the solver's own links or notes found by shared words.** In the 41 cases: +.146 [-.070, +.363] and +.146 [-.028, +.321].
5. **"A rule the solver does not think of" is too strong.** It means: not accepted in one list of six.

## The packet's table
|step|verdict|evidence|
|---|---|---|
|true numbers|PASS|12 kinds pass; largest difference 1.39%; same lines as the kept log|
|cases|PASS|"solved 148, wrong 3, nothing fits 77"; `cases.json` identical byte for byte|
|prompts|PASS|"156 calls, 457 answers"; own note in view 41, 15, 21, 36, 0; `calls.json` identical. Prompts of one group differ only by the notes and their sentence (26 of 26 groups); none holds the sentence of the true rule|
|answers|PASS|158 transcripts, all Haiku 5.5; 156 of 156 kept answers equal a transcript without other tools; the two void ones used a tool. The project's terms (HRLR, HOLE1, hidden space, far relative) and the headings of its rule files are in none of them|
|rules to programs|PASS|54 transcripts, all Sonnet 5.6; 2,638 of 2,638 rules with the same status; no arm name in a prompt|
|values|PASS|random sample of 110 programs with my own runner: 0 settle differently; all 108 programs that settled one of the 41 cases: 0; 54 chosen at the edge of the tolerance: 4 differ, none in the 41 cases|
|verdict|PASS|`read.txt`, `outcomes.json` and `look1.txt` identical; my own table agrees in 457 of 457 cells|

**Order of commits: PASS.** Registration, prompts, cases, notes and orders are in e30af793 (11:42:45); the first solver call began at 11:43:03; the first answers were committed at 11:48. These files are unchanged since, and the registration only had the result added.

## The seven points
**1. Were the 41 cases fixed, and is the split fair? PASS.** The split follows from `calls.json`, committed before. It depends on the rule alone: 11 rules in view, 8 not. *Lot* happens to hold the own note in 12 of the 41. Without those 12, *inner* still gains +.276 [+.008, +.544] over *lot* (29 cases). *Inner* also shows more notes written for the same story (2.4 of 6, *lot* 0.6). The 36 cases speak against these siblings being the cause, but only within their wide range.

**2. Is a far note really far? PARTIAL.** The field is far, the rule is not. Examples:
- *walk*: rule "where it last turned round, or where it began if it has not turned round yet"; note "the point where they last turned the work ... before any turn, they go back to where they began".
- *news*: the note even covers "whether they stopped a while ago or never joined in".
- *fund*: "half of whatever is in the jar at that moment".
- *order*, *land* and *offers* use other words but still give every clause; the *offers* note retells the whole process.

Without news and walk the gains are +.161 [-.036, +.359] over *again* and +.129 [-.026, +.284] over *lot*. *For* the claim: the same notes also seem to work in the other arms (own note in *lot*: 5 of 12 against 2 for *again*; in *words*: 6 of 16 against 2). In land case 30 the *lot* answer visibly follows its note.

**3. Do solved rules state the true rule? PASS for *inner* and *again*, PARTIAL for the coder.**
- **Lucky:** row, case 11 (*again*, *inner* and *lot* all solve it with another rule) and offers, case 35 (*own links*: "second-highest of all thirteen", 4.9% off).
- **Right rules lost, both in *own links*:** news, case 54 (refused, although its only workable reading is the true rule) and land, case 71 (fits at +0.3%, beaten by a wrong rule at +0.2%).
- **Doubtful refusals, both in *lot* with the own note in view:** land, cases 17 and 30. In the reading "nearer side of the nearer log" they solve (+0.1%, 0.0%); in the others they miss by 5 to 7%. So the refusal can be defended.
- **None found in *again* or *inner*.** I read all their rules except those of the cut cases (there only rules that break again) and of row and stock (one case each, solved in both arms).
- Counting case 30 gives +.171 [-.017, +.359] over *lot*, and the label is no longer YES. Counting both gives +.146 [-.061, +.354].
- **The failed exact control is noise, not a coding error.** The program is right; run longer it is +0.39% off, not +1.77%.

**4. Other reckonings: PARTIAL (over *again* holds, over *lot* is weak).**
|reckoning (41 cases)|over *again*|over *lot*|
|---|---|---|
|t, kinds (registered)|+.268 [+.038, +.499]|+.195 [+.013, +.378]|
|t, rules as clusters|[+.064, +.473]|[+.031, +.360]|
|t, calls as clusters|[+.078, +.459]|[+.057, +.333]|
|bootstrap of kinds|[+.103, +.481]|[+.072, +.378]|
|every kind counts alike|+.287 [+.091, +.483]|+.272 [+.033, +.510]|
|signs of kinds turned, two-sided|p = .031|p = .031|
|single cases, sign test (ignores clusters)|11 to 0, p = .001|8 to 0, p = .008|
|mixed logistic model, rule as random effect|p = .0001|p = .005|

The last two rows are too optimistic, because they ignore that the effect differs by rule. Against that:
- Leaving out one kind, the label YES survives in **4 of 10** cases. Over *lot* the lower end falls below 0 without fund, land, order, stock or walk.
- Taking one solved *inner* case as unsolved puts the lower end over *lot* below 0 in 5 of 8 cases; over *again* in 0 of 11.
- The two sets (41 against 36) differ by +.268 [-.073, +.609].

**5. The extra sentence in the notes arms: PASS.** *Lot* has the same sentence and the same length, so *lot* is the right control. *Again* alone would not be. This is why caveat 1 matters.

**6. Changes after registering: PASS.** The registered reader of answers loses 14 rules, all in *own links* (14 solved instead of 16); both gains stay exactly the same. The stopping rule does not look at the arm, and my runner, which has its own seeds and stopping, settles the same way. Of the two calls asked again, one was in *inner*; its case among the 41 (queue) is solved by nobody.

**7. Is "no gain" more than a wide range? FAIL.** It is only a wide range around 0. Inside it the rules differ: *takes the place* is solved in 2 of 5 cases with *inner* and 5 of 5 in every other arm; *round after round* in 5 of 6 against 3.

## Premises I think wrong or too weak
- **"Share only the idea of the rule"** (registration, Material and "different now"): see point 2.
- **"A rule that the solver alone misses":** in fund, case 73, the first list already had the true rule and the coder refused it over rounding. In land, 5 of 6 first lists already had sliding or rolling to a free place; in queue, 4 of 6 had coming back later. *Next longest* is solved by every arm at the second asking.
- **15 of the 41 cases cannot tell the arms apart** (*cut again*, *next longest*, *comes back*). In the other 26 the gain is +.423 over *again*; that is chosen after the fact and only a description.
- **"No harm shown"** was tested only for *near* notes without the true one, and the upper end (+.091) lies just under the limit of .10. For far notes there is a hint of harm (*takes the place*).
- Stories, notes, coder and solver are all Claude models; there is one answer per case and arm.

## Sentences that say more than the data
1. Packet, claim 2, and the message of commit 2cb5ff83: "there is no gain", "not in view: no gain". Say: none was measured, but anything from -37 to +37 points is possible.
2. "Four rules are never helped or never need help": three are named, and three it is.
3. "Leaving out news, order or walk moves the lower end over *again* to -.01": true, but it leaves out that the lower end over *lot* falls below 0 for five kinds and YES survives in only 4 of 10.
4. "Gives as much in 1.6 of 100 cases": one-sided; two-sided it is 3.1.
5. "The one exact control that failed is *walk* ..., a kind that carries the gain": this suggests a coding problem. It was noise.
6. "Price for each solved case": computed over all 77 cases, where the gain is not settled, and without the finder and the writing of the notes. It shows no saving.
7. Claim 4, "No harm shown": add "for near notes".

## Not run
The finder itself (step 29) and the making of stories and notes were not replayed. Refused rules in the 36 cases were not read. My reading of the rules was not blind to the arm.

## What the author may say to a layperson
"We gave a small language model puzzles with one missing rule that it had not found at the first try. When one of six short notes from other fields described the same rule in other words, it found a rule that works in about 54 of 100 cases; when simply asked again, in about 27 of 100. The test was small (41 cases, 11 rules) and the notes were written from the answers. So it shows that the model can use such a note, not that such notes can be found in real life, and not that the method as a whole works."
