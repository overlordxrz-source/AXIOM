# Independent review of WAY1, 27 December 2026
*Fresh reviewer, no part in the work. Written in pieces; the overall verdict is at the end. Scratch: `/private/tmp/claude-501/s/723110316957/scratchpad/review_way1/`.*

## Rows replayed
- **Row 1** `way1.py fake`: runs, last line `-> THE METHOD CARRIES OVER: SAVES WORK`; all five structure checks True; each of the seven made-up solvers gets its reading (detail below).
- **Row 2** `way1.py read`: byte for byte equal to `results/WAY1/read.txt`; last line `placebo  unreadable 0 | wrong with the near relative's number 1 of 216 | note helped {'YES': 0, 'PARTLY': 1, 'NO': 215, None: 0}`.
- Also `way1_look.py words`: byte for byte equal to `results/WAY1/look.txt`.
- **Row 3** own program (`own.py`, own reading of prompts and answers, nothing imported from the project): 864 answers, 0 unreadable; arms, notes, halves and "no kind twice" confirmed from the prompt texts themselves. High half written 9,612 / 10,150 / 11,269 / 9,845; right .812 / .910 / .924 / .847; method against alone 1.178 [1.011, 1.371], number 1.111 [.978, 1.261], placebo 1.122 [.988, 1.274]; gain +.111 [+.034, +.188], +.014 [-.048, +.076], +.076 [+.002, +.151]. Low half 1.249 [.979, 1.594], right .972 against .917. Same verdict by the written rule: **no** (through the rival *number* only), low half not settled. Wrong with the relative's number (converted to the question's size): 0 / 1 / 2 / 1 of 216.
- **Row 4** not a dozen but **all 144** transcripts of the four named folders: written tokens, read tokens, number of rounds and answer text equal `raw.json` in every call. One model (claude-haiku-5-5), only tool call `SubagentHandback`, no web or adviser use, no rule file attached. Thinking blocks are there but their text is empty, so "hidden thinking cannot be read" is true. Longest call 122,561 written tokens: no cut-off at a limit that would flatter an arm.
- **Row 5** five ways, chosen for the largest misses, two of those mended by hand (27, 90) and different kinds, carried out step by step by program, and each story simulated by my own code: tank 149 2.0769 (-1.10% of the known number; closing equation confirmed), order 27 11.7505 (-0.13%), news 90 156.89 (+0.38%), row 133 1,568 (+0.43%; 32 of the 120 orders, as the way says), fund 60 11.8206 (-0.51%). My simulations lie within 0.75% of the known numbers. All within 3%. The text's "all 45 within 1.1%" agrees with the kept file (worst: 149).

## Notes while working (judgements follow below)
- "A saving of a quarter is excluded": holds with every unit and price tried (`st.py`). Lower limits, method against alone / number / placebo: calls 1.01 / .98 / .99; draws as units (t, 5 df) 1.04 / .99 / 1.03; nested bootstrap 1.01 / .98 / .99; without any one question at worst .91 / .91 / .90; written tokens only 1.00 / .97 / .99. Single calls below .75: 1, 1, 2 of 24.
- "Write more, not less" is weaker: written tokens only against alone 1.166 [1.000, 1.360], median call 1.03; against number and placebo the range holds 1.
- `number` stands at .910, so a gain of +.10 over it (the registered way to a second yes) was out of reach by arithmetic (.090 at most), and the *no* comes through *number* alone.
- Earlier, unmentioned beside the lead: SHELF2's arm *without* (near relatives with their numbers, same 48 questions, same solver) was right .77 against .79 alone, -.02 [-.10, +.06].

## Attack points
**(1) Halves: PASS, with a remark.** They differ in much more than carry-over: all *fund*, *walk*, *news* lie high, all *stock*, *tank* low; alone is right .81 high against .92 low. Length of the ways is equal (158 and 157 words). The text calls high against low a description and reads no cause into it. Remark: ten questions have the same mean judgement 2.0; four went high and six low **by lot** (in the program, not said in the registration). So "nearly every step" holds for 19 of the 24 high questions (both judges 3), not for 24. On those 19: right .868 / .939 / .982 / .904.

**(2) Placebo as a rival: PARTIAL.** As long (155 against 158 words), as right (ways miss the known number by .24% against .21%), and harmless (price 1.05 and 1.01 of alone, right +.03 and -.03). But by its making it brings other kinds: in the high half a third of the placebo notes are *stock* and *tank*, none *fund*, *walk* or *news*. It is said to help in 1 of 216 tries, so it is a rival for "any note", not for "any note that looks usable". The verdict does not rest on it.

**(3) The shared instruction: NOT RUN** (would need new calls). It is the same in three arms, so it cannot make a difference *between* them, but it may well push the solver to work everything out anew in all three. The text says the hint is supplied, not that the "no" may depend on it. The sentence that the changed rule "forces it to do again" the working out is therefore untested.

**(4) Price: PASS for the first question.** *No* at 0, .2 and 1 per token read, each time through *number* alone. The second question is on a knife's edge: 1.249 at .2 (limit 1.25), and at price 1 it is 1.300 [1.030, 1.642], which would read *dear*. "Stays open" is the right word.

**(5) Draws: PASS.** Unlike SHELF2 no draw contradicts another: against alone 1.37, 1.01, 1.04, 1.17, 1.22, 1.29; the lowest of all 18 draw figures is .92. No single draw of four calls reads *no* by the rule (too few calls), any five of six do, three of six do in 10 of 20 choices.

**(6) Is the way really used: PASS for the high half, PARTIAL for the low half.** Fourteen workings read, and counted for all: runs of three words shared with the near way (words of the question left out) are 3.5 a working in *method* against .6 in *number* on the same questions (more in 22 of 24); low half .93 against .47 (12 of 24). Workings take over the way's own notation and even its words ("T teams and s single clerks" for a question about bees). So the way is taken up and adapted, and still saves nothing.

**(7) The lead: PARTIAL. The pattern holds as a lead; the explanation offered for it does not get support.**
- *Pattern.* Number against alone +.079 [+.019, +.138] by calls, +.069 [+.025, +.114] by questions, 14 better, 1 worse; without the three best questions +.044 [+.010, +.079]. Corrected for the six pairs p = .049 against alone, .082 against placebo. Nothing by itself in the low half. *Method* shows the same gain, so what goes with it is "a near relative with its number", not "only its number".
- *Counter-evidence not named beside it:* SHELF2's *without* (five near relatives with numbers, same 48 questions and solver, other instruction, twelve questions a call): .77 against .79, one draw much worse, one better.
- *Test piece.* I read every working in *number* that names the note: 29 of 216 do work out the relative and compare. ("At least 20" is true, but by luck: of the 20 hits of the word search, number_3_0/question 19 and number_4_7/question 83 are no such check, and 11 real ones are missed.) So the behaviour is real. But 19 of the 29 stand in questions *alone* always solves, and those 29 tries hold only 1.8 of the 17 extra right answers; 15.2 come from tries without such a statement, and 11.2 from tries that say NOTE HELPED: NO. Hidden thinking (98.3% of what is written) cannot be read, so testing in silence is not excluded; it is simply not shown.

**(8) Sentences that claim more than the figures**
|file|words|why|
|---|---|---|
|WAY1.md, heading of the result|"The method made the solver write more, not less"|1.18 is the *price*. Written tokens: 1.166 [1.000, 1.360], median call 1.03, sign-flip p .049; against *number* and *placebo* the range holds 1. Shown: "not less"; "more" only leans that way|
|WAY1.md|"the way adds nothing to the number"|the range reaches +.08, and *number* at .91 leaves at most +.09. Shown: no gain seen, little room to see one|
|WAY1.md|"What it writes is mostly the working out by hand, which the changed rule forces it to do again"|98.3% is hidden thinking nobody can read, and no arm without a changed rule was run|
|WAY1.md|"So the relative may serve as a test piece ..., not as a recipe"|hedged, but the figures do not tie the checks to the gain (7), and in *method* it does serve as a recipe (6)|
|WAY1.md, material|"nearly every step stays" (high half); "mostly the general idea only" (low half)|5 of 24 high ones have 2 to 2.5; 6 of 24 low ones have 2.0; ties by lot, not said|
|WAY1.md, material|"Five small slips in figures (at most half a percent)"|true of the results; in way 27 the figures .305 to .311 and .0254 to .0259 moved by 2%|
|EXPERIMENTS.jsonl|"Haiku writes 1.18 [1.01, 1.37] times what it writes alone"|that is the price with reading; written it is 1.17 [1.00, 1.36]. Not said: only the 24 high questions|
|EXPERIMENTS.jsonl|"the way adds nothing"|as above|
|EXPERIMENTS.jsonl|"the solver seems to use the relative as a test piece for its own way"|29 of 216 workings; the count and "a lead" are missing|
|packet|"24 questions to which nearly every step ... carries over, by two blind judges"|19 of 24; and the judges are two runs of one model|
|packet|"so the way adds nothing to it"; "perhaps because the solver tests its own way on it"|as above|

Not an overclaim but out of date: `HANDOFF.md` still says of WAY1 "being asked".

## Other things checked
- Order: registered 08:09:35, first solver call started 08:10:05, last 10:45:45, all calls kept 10:50:25, read after that. `calls.json`, `ways.json`, `carry.json` unchanged since registration; the later change of `way1.py` touches only the collecting of answers, not rows or verdict. That the arms were not compared between draws rests on the author's word.
- "No project text seen" holds for rules, results and titles. The list of skills did show every solver the owner's first name and, in 67 of 144 calls (17, 16, 17, 17 by arm; from the third draw on), one-line descriptions of three project workflows. Balanced, harmless.
- Every arm stands equally often in each place of a group (9 of 36). Frame of read tokens equal in all six draws (40,982 to 40,993).
- `way1.py power` replays identically. Room from SHELF2 (35 and 41 of 48) recomputed. Judges' agreement .95 recomputed. Ledger entries 451 to 457 and their scores agree with the text.
- **A limit of the design the text should carry:** the room was looked up for *alone* only. With *number* at .910 the second way to a yes was closed (even a faultless *method* gains .090, below the .10 asked), and part of the *no* ("gain below +.10") is easy to meet for the same reason. The work half of the *no* does not suffer from this.

## Not checked
The finder's order (47 of 48; needs the local model's states), the blind making of the ways, whether arms were peeked at, any effect of the hint, anything by asking a model.
One command of mine (a word search over `research/*.md`, which could have reached a file closed to me) was refused before it ran; nothing of it was read and I did not repeat it.

## Overall verdict: **established with caveats**
Stands: by the limits fixed beforehand the reading is **no**; a saving of a quarter by a near relative's way is excluded for this solver, on these 24 questions, asked six at a time, on every unit and price tried.
Caveats that must travel with it:
1. "Writes more" is a leaning, not a result; 1.18 is price, not written tokens.
2. "Adds nothing to the number" means: no gain seen, up to +.08 not excluded, at most +.09 possible.
3. The hint "at least one rule differs, its number is not the answer" stood in every note arm; what the *no* owes to it is unknown.
4. The lead (more right answers with a near relative) is worth a test, but SHELF2's *without* speaks against it and must be named; the test-piece explanation is not supported by where the gains lie.
