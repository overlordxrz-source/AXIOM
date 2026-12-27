# Review of FAR1, part B: the design and the reading (independent, 27 December 2026)
Reviewer: a fresh agent that did not produce the work. FAR1 was read as it stood in commit 6c84eed5. I read all 60 accounts with the arm in view. I did not read the other reviewer's file. My programs and outputs are in `results/FAR1_review/b/`: `truth.py` (what of the notes is true in the tables), `cost.py`, `physics.py`, `stats.py`, `extra.py`, each with its `.txt`. They read the tables from the puzzle texts, not from the key.

## Short result
- **What stands:** with these notes the solver named a hidden mixture in 0 of 36 tries, with the author's own sentence in 12 of 12. By the registered rule the outcome is NOT ENOUGH.
- **What does not stand:** the reasons given.
- **Most important correction:** the file says that the laboratory note's test "fails here even for the true mixture". **That is so for mixed presses. If one and the same button is pressed again and again, the test works:** over all starting places it picks out exactly the mixture that this button leaves alone, for 48 of 48 buttons, and no false one. (The other true mixture, which this button moves, fails it; another button finds that one.) So the student and laboratory notes do contain enough to reach the link, under one particular translation. The solver reported no such translation.

## 1. The notes: right as physics? Is the link in them?
**Physics: PASS.** I built 300 random pairs (one pendulum longer and heavier, weak spring, no friction) and solved them exactly. The slow and fast pattern, which bob swings wider, "S minus the fast ratio times L", the sums weighted by mass, the rule for forces and both forms of the laboratory test held in 300 of 300.
Three small remarks. Laboratory note 1 does not mention friction. "Any other weight scatters" is true, but the scatter can be tiny: in 161 of 300 pairs at least one of my four wrong weights missed the line by less than a thousandth. The four control notes are right for drag proportional to speed, dry friction and drag growing with the square.

**What is true of the puzzle** (checked on all 361 entries of every button, 12 worlds):

|statement in the notes|where|in the puzzle|
|---|---|---|
|there are mixtures "first plus a number times second"|student, laboratory|**true**, counted modulo 19; no note says so. In ordinary numbers no whole number from -9 to 9 passes the laboratory test (0 of 864)|
|"exactly two" such numbers|student 2, all laboratory|**true**: 48 of 48 buttons have exactly two mixtures that go by themselves|
|neither affects the other|all student, all general, laboratory 3|**true**, 48 of 48: the next value of the mixture depends only on its present value|
|"fixed proportion", "keeps its shape"|general 1, 2, 4; student|**true of what a button does**: each button changes a and b in one fixed proportion, 48 of 48. This is the cheapest test there is|
|previous plus next against present gives a straight line|laboratory|**true for one button pressed again and again** (exactly the kept mixture, 48 of 48 over all starts; 45 of 48 on a single run of 24 presses from the puzzle's own start, and the kept one always passes). **False** for the mixture that the button moves, and for mixed presses (0 of 24)|
|every motion is both patterns added together|general|true of a place (a and b follow from the two mixtures), false of the moves|
|each swings at its own steady rate, start and speed fix the future|all|false for the moved mixture, empty for the kept one|
|one number positive, one negative|student 1, 2, 3; laboratory|no meaning modulo 19. Written from -9 to 9 the signs differ in 6 of 12 worlds|
|masses, amplitudes, slow and fast, pushing in rhythm, reading error|various|cannot be translated|

Negative control: with 48 random permutations in place of the buttons no mixture passes any of these tests.

**Is the link in the note?**
- **General: hardly.** It has two patterns that do not disturb each other. It names no mixture and no check. Note 4 comes nearest ("a fixed proportion").
- **Student and laboratory: yes, in a weaker form that is enough.** The reader must take four steps: a tick of time is one press of the *same* button; count modulo 19; drop the even swinging; try the numbers. For a program that is cheap: 4 presses of one button (median) leave one number, where the run does not close too early (841 of 960 runs). "Goes by itself" needs 12 entries.
- **What all 12 notes lack:** that an action leaves one mixture exactly as it is; that the buttons fall into two groups; whole numbers modulo 19. "Left alone" is the handiest form: one entry gives the number by one division, a second confirms it.
- **The obstacle:** the notes speak of *free* motion. In the puzzle nothing moves without a press. A reader who takes a button for a *push* finds little: a rule for forces in student 1 and 4, pushing in rhythm in the general notes. A reader who takes it for a *tick of time* finds enough. I found this knowing the answer. That a reader who does not know it would do so is not shown.

**Which of the two do the data support? Neither alone.**
- For the 12 general tries, "the note does not contain a link that can be checked" is a sufficient explanation.
- For the 24 student and laboratory tries it is not: the notes contain enough. There "the solver did not report carrying it over" is the better description. No account forms a mixture, and none runs the laboratory test.
- Whether the solver could not translate, did not try, or tried and failed cannot be read off. The thinking is stored empty (I checked all 60 transcripts).

## 2. What differs between the 12-of-12 sentence and the notes
Verdict: **at least nine differences; the run separates none of them. Two could each explain the gap in every arm.** Comparison: PURE3's pendulum sentence (5 of 8), PURE1's far note (0 of 8).

|in the own sentence|in FAR1's notes|could it alone explain 12 against 0?|
|---|---|---|
|buttons, a, b, tables|pendulums|unlikely: PURE3's sentence had foreign nouns, 5 of 8|
|no doubtful heading|"from quite another field, may or may not be of use"|unlikely: same heading in PURE3's sentence|
|"you can check on the entries"|laboratory says how to test|not for laboratory|
|"falls apart into two small ones"|"predict and steer these, then solve back"|unlikely|
|"modulo 19"|absent|not for general and student: 14 of these 24 accounts use "mod 19" unasked. Possible for laboratory: 0 of 12 do|
|"so many times the first plus so many times the second"|laboratory 1: "a fixed weight times"; absent in general|possible for general only|
|**some buttons leave a mixture as it is, the others another**|absent|**yes, possible**|
|**nothing false, nothing superfluous**|even swinging, frequencies, straight lines, signs|**yes, possible**|
|says it of "tables of this kind"|says it of pendulums only|unlikely: PURE3's sentence also spoke of pendulums only, 5 of 8|

- PURE3's sentence was the own sentence with other nouns. It kept "leave as it is", the two groups, "so many times", "modulo 19", the invitation to check and the pay-off, and it had no false parts. 5 of 8 against 0 of 12 for laboratory gives p = .004 (Fisher, not registered). It is a comparison across runs, with another solver type and other worlds.
- **"Exact" means two things.** In PURE3 it meant *exact about the puzzle's arithmetic*. In FAR1 it means *exact about pendulums*. FAR1 did not vary what PURE3 varied. "However exact" hides this.

## 3. The author's explanations
**"What is carried over is linearity": PARTIAL.**
- For the general notes the count stands: 12 of 12 accounts against 2 of 12 (p = .0001). For student it is 7 against 2 (p = .09). For laboratory 2 against 2, although these notes speak of a straight line. So it is a finding about the general notes only.
- **Rivals that fit as well:**
  1. *Textbook knowledge.* Six accounts say "normal-mode", "linear-mode" or "eigen-decomposition". Of the notes only student 1 says "normal modes". The solver seems to have recognised the textbook topic, tested its usual condition (a linear rule) and dropped the topic when that failed. What was carried over is then the solver's own knowledge, not the note.
  2. *A vacuum.* The less a note says how to test, the more often the solver makes its stock test: 12, 7, 2. In PURE3 two tries made the same test with no pendulum in view (from its review).
  3. *The answer form.* It asks for a "general statement about the tables which you checked". "Not affine" is the quickest one to hand in.
- "The notes say that the two patterns are added together": true of three of the four general notes, of one student note only in another sense, of no laboratory note. The first version of this sentence said that no general note mentions linearity. It was replaced without a visible mark in the file.

**Pushes against motion in time: a fair guess, but the file leaves out evidence against it. PARTIAL.**
- **Against:** PURE1's far note said just this, in pendulum words: a mixture "that some pushes leave quite untouched, and another fixed mixture that the other pushes leave untouched". It gave **0 of 8**, and 2 of 8 with a request to translate (hurried solver). So the statement about pushes is not enough by itself. PURE3's sentence had it *and* the arithmetic, and no motions.
- **"Not what these writers thought worth telling" is not right.** In the unused first set the same four voices told it: student 2 and 3 say that equal pushes change only the sum and opposite pushes only the difference; student 1 and general 1, 2 and 4 say much the same. It vanished when the author changed the subject to *unlike* pendulums. In the used set student 1 and 4 give the rule for forces, from which it follows.

**Did the notes do harm? Not shown.**
- On what was counted there is nothing: named 0 against 0, right 0 against 1.
- Written tokens against the control: general less in 9 of 12 worlds (sign test p = .15, signed ranks .27), student less in 9 of 12 (.15 and .03), laboratory *more* in 9 of 12. These tests are mine, several and not registered.
- There is no arm without a note, so "harm" has no zero point.
- Of the 19 general and student tries that report the linear test all but about four went on searching by hand. They gave up the *note* early, not the puzzle.
- "Did nothing" is also wrong: the general notes changed what the solver tested.

**The control is not quite empty.** Control note 1 says "what stays constant from peak to peak". Two control accounts (KGOMEA, DMYQAJ) looked for a sum or difference that a button keeps, which is nearer to the link than anything in the 36 (2 of 12 against 0 of 36, p = .06). "Nothing" in the registered table is slightly too strong. It does not touch the outcome.

## 4. The registered next step
**Does the outcome support it? By the rule yes. By the evidence only in part.** The run is compatible with it and does not single it out. My check helps it: a translation of the student and laboratory notes exists that is true in 12 of 12 worlds. For the general notes a rewriter would have to add what is missing.

**Strongest objection: the rewriter may supply the link itself.** A strong model that sees the puzzle may write "look for a mixture that a button leaves alone" with any note, or with none. And "the tables decide" needs a list of the forms that can be checked. If the author writes "there is a number n such that a + n b …" into the checker, the link stands in the checker. So the step needs the control note and no note at all as rivals, and every statement tried must be charged. It has also been tried in a weaker form: PURE2 asked the solver to translate first, 2 of 8 against 0. Three of its six failures stated the untouched mixture rightly and still did not find it. The file should name that as the nearest thing tried.

**Cheapest test, two stages.** *Stage 0 is done:* `truth.py` rules out "the student and laboratory notes contain nothing from which the link follows".

**Stage 1, translating alone, 32 short tries.** Give the opening text of the puzzle *without the tables* and one note: "write at most five statements about what the buttons do to a and b that would hold if the note's idea held here". Four student, four laboratory, four control notes and four times no note, once each for Haiku and once for the writers' model. A program checks each statement on the tables of a few worlds and on random permutations. It counts if it is true of the first and false of the second. Judge without the arm in view.

**Stage 2, 8 new worlds, FAR1's solver and form, 32 tries, and the own sentence on 4 of the worlds as a check that the run works (36).**
- **a.** the student note as it was.
- **b.** the student note in the puzzle's words, nothing added: bobs become a and b, "at each moment" becomes "after each press of one and the same button". False parts stay. "Modulo 19" is not added.
- **c.** the student note plus one sentence in pendulum words: "Some pushes change both displacements and still leave one of these two quantities exactly as it was; other pushes leave the other."
- **d.** the student note plus one sentence on conduct: "The note makes several separate claims. Check each by itself; one that fails here says nothing about the others."

|explanation|stage 1|a|b|c|d|
|---|---|---|---|---|---|
|(i) the note lacks what is needed|with the notes no more often than with the control or with none, in both models|0|low|**high**|low|
|(ii) the solver does not translate|the writers' model yes, Haiku no (if Haiku can when asked: it does not do so unasked)|0|**high**|low|low|
|(iii) it translates and drops the note at the first failed check|Haiku yes|0|low (the false parts are still in)|low|**high**|

Fix beforehand: high = a hidden mixture named in at least 6 of 8 (6 to 0 against *a* gives p = .03), low = at most 1, anything else undecided. The three can hold together. If b, c and d are all low, no single cure is enough; then join them two by two. My guess, not measured: b high 35%, c high 45%, d high 10%. If only one stage can be afforded, take stage 1.

## 5. Where the file says too much or too little
**Too much:** see the list below.
**Too little:**
- the laboratory test works for one button pressed repeatedly;
- PURE1's far note contained the statement about pushes and gave 0 of 8;
- the first set of notes contained it too;
- "exact" has changed its meaning since PURE3;
- the limits of 22% and 8% are one-sided 95% limits (two-sided for 0 of 12: 26%);
- the writers are Claude Opus, not people. The file says "same family" only under Limits. The commit title says "strangers";
- in the column "linear or affine" the 3 of *own* mean something else ("linear invariants", a true find).

**Rightly said and worth keeping:** four texts an arm, not twelve; one build of worlds; "a guess to be tested"; "not shown: why"; the lean of the brief towards tables and tests.

## Verdicts
|point|verdict|
|---|---|
|1. the notes are right as physics|PASS|
|1. the registered table of what is true in the puzzle|**FAIL for the laboratory row, PARTIAL for general and control**|
|1. the link is in the notes|general: hardly. Student, laboratory: yes, in a weaker form that is enough|
|2. the cause of 12 against 0|open: two differences could each do it in every arm (what an action leaves alone is missing; false parts are present), others in single arms|
|3. "it was their linearity"|PARTIAL: general notes only, rivals open|
|3. pushes against time|PARTIAL: a guess, with evidence against it that the file does not name|
|3. the notes did harm|not shown (the file does not claim it)|
|4. next step|follows from the rule; needs the control note and no note as rivals|

**Overall: established with caveats.** Established, for this solver, these worlds and these twelve texts: a hidden mixture was named in 0 of 36 with the notes and in 12 of 12 with the own sentence; the outcome by the rule is NOT ENOUGH. The wrong laboratory row does not change that outcome. Not established: why, that such texts "do nothing", and that note and own sentence carry "the same link". Recounting the scores was not my part.

## Sentences that say more than was shown
|sentence|wording I would accept|
|---|---|
|"**the test fails here even for the true mixture**" (table, laboratory)|"the test fails for mixed presses; for one button pressed again and again it holds exactly for the mixture that this button leaves alone (found in review)"|
|"nothing" (table, control)|"nothing about two mixtures; control note 1 does advise looking for what stays constant"|
|"Handing over a text by a writer who does not know the problem did nothing here, however exact"|"None of these twelve texts led this solver to name a hidden mixture, also not those that are exact about pendulums. None of them says what an action leaves alone, or counts modulo 19."|
|"the same solver uses the same link in every world once it is said in the puzzle's terms"|"the same solver finds and uses the mixtures in every world when told, in the puzzle's terms, that some buttons leave one as it is; the notes do not say that"|
|"The gap is not the search for the numbers … but the step from 'what is true of pendulums' to 'what to check in these tables'"|"The search for the numbers succeeds once the form is given. Whether the gap lies in what the notes leave out, in translating, or in dropping the note after one failed check is open."|
|"something *was* carried over from the pendulums, but it was their linearity"|"After the general notes all 12 accounts report a test for linearity (control 2). It may come from the note, from what the solver knows about pendulums, or be its usual first test; with the laboratory notes it was no more frequent than in the control."|
|"The deciding statement, *which actions leave which mixture alone*, is not what these writers thought worth telling"|"A candidate is the statement which actions leave which mixture alone. The notes on *unlike* pendulums do not say it; the same voices did say it of identical ones. PURE1's far note said it and gave 0 of 8, so by itself it was not enough there."|
|"how exact must it be?" (question) and "three levels of exactness"|add: "exact about pendulums, not about the puzzle's arithmetic as in PURE3"|
|"next is a step of its own that rewrites the note …, and lets the tables decide which hold"|add: "against the same step with the control note and with no note; nearest tried: PURE2, *translate first*, 2 of 8"|
|"by strangers" (commit title d3d302ba)|"by fresh sessions of a larger model of the same family that were not told of the puzzle"|

**Limits of this review:** I knew the hidden structure when I looked for translations. I read the accounts knowing the arms. Comparisons with PURE1 to PURE3 cross runs, worlds and solver types. My p values beyond the registered ones were chosen after seeing the data.
