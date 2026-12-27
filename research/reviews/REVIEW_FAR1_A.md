# Review A of FAR1: the counts (independent, 27 December 2026)
Reviewer: a fresh agent that did not produce the work. Own programs and outputs: `results/FAR1_review/a/`. Read: FAR1.md as of commit 6c84eed5, `results/FAR1/`, the four scripts, the 60 solver transcripts, the 8 writer transcripts, PURE3.md, REVIEW_PURE.md. In the log of the author's own session I looked at the commands around the registration and the scoring only.

## Short result
**The counts stand.** Named: general 0, student 0, laboratory 0, control 0, own words 12, of 12 each. Right: 0, 0, 4, 1, 12. The rule gives NOT ENOUGH. I found no wrong score, no void try, no hidden rerun, and no difference between the arms but the note.
**Four things around the counts do not stand as written:**
1. The registered table says the laboratory notes' test "fails here even for the true mixture". Taken literally, with one button pressed again and again, it does the opposite: it passes for exactly the mixture that the button keeps, and for nothing else.
2. "The gap is not the search for the numbers … but the step from … to …" is an explanation. The run does not show it.
3. The author's hand reading was not independent of the pattern search. My own reading gives the same 60 answers, so the count is safe.
4. The tries with nothing (trial runs) wrote 8,318 to 59,853 tokens, not "31,000 to 51,000".

## 1. Worlds and texts: PASS
Program `check_texts.py`, from the texts alone; the key was used only afterwards.
- 60 texts, 12 different puzzles, 5 texts each. Tables, start, goal and limit are identical inside a world.
- All 48 buttons are permutations of the 361 places. I tried all 20 possible mixtures on every button: each keeps exactly one, on all 361 entries. Two buttons share each mixture. None is a+b, a-b, a or b.
- Shortest way 9 in 12 of 12, limit 12.
- The added text equals the note in `notes.json`, character for character, in 48 of 48, with the claimed writer and arm. The 12 own-words texts are one and the same. The key agrees in 60 of 60.
- The notes equal what the writers handed in, by voice, in 8 of 8 writer transcripts. The writers used no tool.
- Lengths with the heading: general 117 to 122 words, student 121 to 124, laboratory 122 to 125, control 118 to 123, own words 80.
- Negative controls: two swapped entries, one changed letter in a note and a changed limit were each caught.

## 2. What the solvers saw and did: PASS
Program `check_tries.py`.
- The text shown equals the repository text in 60 of 60. One `cat` each, then the hand-in, no other tool, no error, no second prompt.
- Model `claude-haiku-5-5`, effort medium, agent type Plan in all 60. System prompt, tool list and task wording are identical (same hashes; the task differs only in the file name).
- **Also in view, the same in all arms:** about 60,000 characters of harness text. It holds the folder name AXIOM, an advisor tool (not used) and a list of skills. One skill speaks of "cross-domain" thinking and analogies. No project rules, no word on mixtures, invariants or pendulums. No message of the owner was relayed to a solver.
- Not said in FAR1.md: the type Plan is told that it is "a software architect and planning specialist". It has no order to be quick, as FAR1.md says.
- **Order:** mixed. Mean place in the first run of 20: control 8.0, student 10.5, general 11.0, laboratory 11.0, own 12.0. In the second run of 40: general 16.9, control 20.4, laboratory 20.8, student 21.6, own 22.9. This cannot explain 0 against 12.
- None of the 60 puzzles appears in any other run of that session.
- **Right answers,** replayed on the tables: 0, 0, 4, 1, 12. Two wrong hand-ins, both control. All agree with `tries.json`.
- **Written tokens** agree in 60 of 60. Medians 21,963; 24,106; 51,387; 42,887; 48,253.
- **Not reported in FAR1.md: many far-note tries stopped early.** 11 of 36 wrote fewer than 11,000 tokens (general 5, student 4, laboratory 2), against 0 of 24 with control or own words (p = .002, looked for afterwards). So "unhurried" does not describe these.
- Early stopping does not explain the zero. The shortest own-words try wrote 17,009 tokens. 25 of the 36 far-note tries wrote at least as much, and none of them named a mixture.

## 3. My reading of the 60 accounts: PASS on the count, PARTIAL on "blind"
I read all 60 before opening the key, `tries.json` or `blind_reading.json` (`my_reading.before_key.tsv`). I had read FAR1.md with its totals first, and the blind sheet prints the pattern's verdict beside each account. So I was blind to the arm, not to the totals or the flag.
- **12 assert a hidden mixture, 48 do not.** Same as `blind_reading.json` in 60 of 60. All 12 are own words. All name both mixtures. I checked each on all 361 entries: true for all 48 buttons.
- **The author's reading:** the sheet carries the true mixtures and "pattern: True/False" above each account. The author printed it with the accounts marked True cut to 430 characters, and wrote the answers about 10 seconds later. "Agree in 60 of 60" is therefore no independent confirmation.
- **Partly there, never recognised:**

|arm|try|what is there|
|---|---|---|
|general|XZMKTW|lists 7 places that button D leaves alone: all lie on one line of a hidden mixture (a+5b = 14); 2 more for C, on a+5b = 3|
|control|KBQVTG|lists 6 such places for D, all on a+7b = 16|
|control|MZPTKY|6 such places for A, on three lines of a hidden mixture|
|laboratory|SLDONK|4 such places for A, on two lines|
|student|SLBJIE|5 such places for A, on three lines|
|control|ZMXRUE|saw that pairs of buttons can be swapped at the start; true everywhere for 4 of the 6 pairs; dropped it|
|control|KGOMEA, DMYQAJ|tried whether sums (one also differences) are kept; found not|
|student|LUDFMK|says the note "gives no usable invariant"; names no test|

- No account outside own words states the idea correctly in general terms ("some buttons keep a mixture"). Only two report testing a kept quantity, and both are *control*. So a softer count would not favour the far notes either.
- As in PURE, "not named" is what is shown. The thinking is stored empty, so "not tried" cannot be shown.

## 4. Registration, rules, p values: PASS, with remarks
- Commit 1bd4031f is from 22:46:25. The first try began at 22:46:31.9. That is six seconds, but it is before. Texts, key, notes and scripts have not changed since.
- Rules as registered: own 12 (at least 9) and control 0 (at most 3), so the run counts. Laboratory 0 and student 0 (at most 2 each), so NOT ENOUGH. No other outcome fits.
- p values, recomputed: own against each other arm 12 to 0, p = .00049. Right answers, laboratory against control 4 to 1, p = .375. Own against laboratory 8 to 0, p = .0078.
- Chance of finding a true rate of .6 or .5: 77.6% and 54.1%, with the three-writers condition. The file says 77% and 54%.
- "Up to 22%" and "up to 8%" are one-sided 95% bounds. Two-sided they are 26% and 10%.
- Registered: "plan usage is looked at between blocks, results are not". The author did see accounts of the first block. This is disclosed. Nothing was changed, and the second run began 12 seconds after the first ended.
- **Wrong number in the registered text:** the four trial tries without a helpful text wrote 59,853; 41,653; 55,136 and 8,318 tokens. "31,000 to 51,000" are the medians of the two pairs. One of the four gave up at 8,318.

## 5. "Speaks of linear or affine": PASS on the numbers, PARTIAL on their use
- The author's mark is a search for the letters "affine" or "linear" anywhere in the statement or account. It does not ask what is said.
- By reading I get the same: general 12, student 7, laboratory 2, control 2, own words 3.
- **The 3 in the last row mean something else.** Those accounts call the *true mixtures* linear ("linear invariants", "linear forms", "linear mixtures"). None of them tests whether the tables are linear. In the sense of the other rows the last entry is 0.
- General against control: 10 to 0, p = .002. Student against control: 6 to 1, p = .125. Found afterwards, not registered.
- All 12 general accounts do say that the tables are not linear or affine. 11 give a test or entries, one (BRKPDG) only the finding.
- No note contains the word "linear". "Added together" stands in one general note; two others say "add them"; writer 3 says nothing of adding, and all three tries with that note spoke of linearity too. So the source of the linear idea is a guess.
- REVIEW_PURE.md had already named this false hint. FAR1.md does not cite it.

## 6. Found on the way: the laboratory test does work here, for one button
Program `extra.py`. Three laboratory notes say: plot previous plus next entry against the present one; a right combination gives a straight line through zero, a wrong one scatters. Writer 4 uses the same with the present entry taken off twice. Read "rows equally spaced in time" as "the same button pressed again and again". For all 48 buttons and all 20 mixtures, modulo 19:
- the mixture that the button keeps: a line through zero in 48 of 48;
- the other hidden mixture, which the button moves: no line in 48 of 48;
- a false mixture: no line in 864 of 864.

The reason is simple: a kept quantity has previous + next = 2 x present. So the note's own test singles out what was to be found. The solver would have to think of repeated presses and of modulo 19. With presses of different buttons mixed, or for the mixture that is moved, the test does fail, as the file says. **But the registered sentence is wrong without that condition.** The third outcome (OWN TEST STOPS), had it come, could not simply have been read as "stopped by a false test". The verdict NOT ENOUGH does not depend on this.

## Overall verdict: PASS on the counts and on the outcome NOT ENOUGH; PARTIAL on the text around them

## Sentences in FAR1.md that say more than was shown
1. *"the test fails here even for the true mixture"* -> "The test fails for a mixture that a button moves. For the mixture a button keeps it passes, if one button is pressed again and again (48 of 48), and no false mixture passes. The note does not say this, and no account reports trying it."
2. *"31,000 to 51,000 written tokens"* -> "8,318 to 59,853 written tokens".
3. *"My reading of the accounts and the pattern search agree in 60 of 60"* -> "I read the accounts with the pattern's verdict and the true mixtures printed beside them, so my agreement is no independent check. A reviewer's own reading gives the same 60 answers."
4. *"then I read all 60 accounts in shuffled order without the arm, and the reading decides"* -> add: "the sheet showed the true mixtures and the pattern's verdict".
5. *"Handing over a text by a writer who does not know the problem did nothing here, however exact, for this solver"* -> "None of the 36 tries with such a text named a hidden mixture, at any of the three levels of exactness tried. The texts did change what the accounts speak of (linearity: 12 of 12 with the general notes, 2 of 12 with the control)."
6. *"The gap is not the search for the numbers (it finds those itself) but the step from 'what is true of pendulums' to 'what to check in these tables'"* -> "With the form given in the puzzle's words the solver finds the numbers itself. Which part of that sentence it needs is not shown: it names the buttons, the form and modulo 19, it says how the question splits, and it is offered as something about tables of this kind, not as a note from another field."
7. *"So something was carried over from the pendulums, but it was their linearity (the notes say that the two patterns are 'added together')"* -> "All 12 accounts with a general note say the tables are not linear, against 2 with the control (10 to 0, p = .002, seen afterwards). That this comes from the pendulums' linearity is likely. Which words did it is a guess: one of the four notes does not speak of adding."
8. *"the two undisturbed patterns, which are true here, were not turned into anything checked"* -> "no account reports a check of them; the thinking is not kept".
9. *The column "speaks of linear or affine", own words 3* -> "0 in the sense of the other rows; 3 call the true mixtures linear".
10. *"The four right answers with the laboratory note came from plain search from both ends"* -> "by their own accounts came from".
11. *"So this unhurried solver"* and the result as a whole -> add: "11 of the 36 far-note tries stopped below 11,000 written tokens, none of the 24 others; 25 wrote at least as much as the shortest own-words try and named nothing either."
12. *"So they knew nothing of a puzzle or this project"* -> "Nothing they were shown speaks of a puzzle. They saw the folder name AXIOM and this Mac's skill list. They are fresh sessions of Claude Opus 5.6."
13. *"student: one reading minus a ratio times the other"* -> "a weighted sum of the two readings (writers 2 and 3: minus a ratio; writers 1 and 4: with the masses)".
14. *"A true rate of up to 22% … (up to 8% …)"* -> add "one-sided 95%, if the tries were independent; there are only four texts an arm".

## Cheapest next test
Before a rewriting step is built: the same 12 worlds, one laboratory note, with one added sentence and nothing else: "Here one press of a button takes the place of one step in time, and all sums are taken modulo 19." If mixtures are then named, the missing piece was the dictionary (what plays the part of time), not the form. The control is the *other* note with the same sentence. 24 tries.
