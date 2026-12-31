# Review of GROUPS1 (independent, 1 January 2027)
**Verdict: stands with caveats.** The registered numbers are right and G1 / G2 are read correctly. The gain is real but about .04 to .06 of the room, not found in sequences, and thinner without near-copies. Two sentences of the reading must change ("misleads", "most of what can be foreseen").

Programs and logs: [experiments/GROUPS1/review/](../../experiments/GROUPS1/review/). "Share" = share of the room between file order and the all-knowing chooser. Ranges: whole files drawn.

|| point | result |
|---|---|---|
|1|number, registration, leaks|**PASS**|
|2|near-copies, few files, one family|**PARTIAL**|
|3|rival and all-knowing chooser|**PASS**, small correction|
|4|"order holds most of what can be foreseen"|**PARTIAL**: not contradicted, not shown|
|5|"come in groups" / "misleads" / "helps a little"|**PASS / FAIL / PARTIAL**|

## 1. Number, registration, leaks: PASS
- run.py run again: same log, letter for letter. Own code, same starts: +.058 [.017, .101].
- Registration commit 00:34:58, log files created 00:35:00. In order, but only by this computer's clock, two seconds apart.

|| share |
|---|---|
|candidates from seen files removed (19% of a window)|+.065 [.022, .109]|
|6,000 other unseen starts|+.043 [.007, .076]|
|**all 16,445 unseen starts**|**+.051 [.017, .082]**|
|chooser may not use theorem names inside statements|+.060 [.032, .085]|
|needs named in the problem's own statement not counted|+.051 [.018, .083]|
|facts ever named in any statement not counted|+.053 [.023, .082]|

- **One real leak, harmless:** some statements contain names of theorems, and 81% of those are then "needed" by the proof. I extracted the library again (record identical) to find them: 2.9% of counted needs. Taking them out changes nothing.
- Statements and facts are numbered separately; no shared numbers used. The pool itself is chosen by needed facts (at least one, used by at most 100), the same for every chooser.
- 85 to 89% of the repeated needs exist before the first problem of the group; the rest are proved inside the window.

## 2. Near-copies, files, families: PARTIAL
|| share |
|---|---|
|no "samename"|+.057 [.017, .102]|
|no statement with likeness .95 or more to one of the 1,000 before|+.055 [.021, .086]|
|the same at .8 (half of the pool goes)|+.033 [−.003, .068]|
|at .8 and no samename|+.036 [.005, .071]|
|at .6 (18% of the pool left)|+.121 [.071, .168]|

It does not live on near-copies, but at .8 the lower end touches 0.

|| share |
|---|---|
|numbers|+.082 [.012, .157]|
|sequences|**+.007 [−.058, .063]**|
|maps|+.089 [−.003, .200]|
|without the 3 / 10 best files (harsh, picked by result)|+.037 [−.003, .076] / +.001|
|without the 10 biggest files|+.047 [−.015, .105]|

111 files up, 94 down. 1,362 groups better, 1,106 worse, 532 equal; the middle group gains 0. Each file counted once: +.012 ± .013. A small mean tilt, not a rule that works file by file.

## 3. Rival and all-knowing chooser: PASS
- No order-only rival beats "next nine" by more than .01: every 2nd −.34, every 3rd −.54, leave out the first −.03, no samename +.008 [−.117, .172], better handling of the file's end +.006 at most.
- The all-knowing chooser is not the best: another greedy rule with exchanges reaches .501 instead of .469. The room is at least 17% larger and the share becomes **+.050 [.015, .086]**. G2 fails more clearly.
- Limits hardly matter: window 30 to 3,000: +.043 to +.081; groups of 3 to 40: +.056 to +.092; facts used by at most 30 to any number: +.036 to +.073. **Exception:** facts used by at most 10: −.012 [−.072, .042]. The gain is not about the rarest facts.

## 4. "People's order already holds most of what can be foreseen": PARTIAL
Rule written first ([RULE](../../experiments/GROUPS1/review/RULE_better_chooser.txt)): .15 or more = the sentence falls, .10 to .15 = partial, below .10 = not contradicted.

|chooser (statements and places only)|overlap|share|
|---|---|---|
|file order|.284|0|
|registered|.295|+.058 [.017, .101]|
|**learned on seen files, one test**|**.299**|**+.077 [.049, .103]**|
|best of three, learned on four fifths of all files, tested on the rest (exploratory)|.301|+.092 [.066, .115]|

- Learned minus registered: +.019 [−.008, .045] of the room: not clearly better. It is steadier (above 0 in every family; +.043 [.012, .077] without its 10 best files).
- Above "by lot in the file", order has .90 [.87, .93] of what the learned chooser gets. So the sentence is not contradicted.
- **But it is not shown.** (a) Three learned kinds fail to go further; that is no bound on what can be foreseen. (b) The chooser with **statements only, no places,** does as well as order: .283 against .284. One could as well write "the statements already hold most of it". The two overlap; neither owns it. (c) Over 90% of the room is reached by nobody.
- My first net was worse than the registered chooser on held-out seen files (it learned files by heart). I changed the kind once, in writing, before touching unseen files. On the seen files the second kind only equalled the registered chooser (.131 against .130).

## 5. The other sentences
- **"Natural questions do come in groups": PASS** for this library. Order minus by lot in the file: +.153 [.116, .183]; without near-copies (.8, samename) still +.100 [.064, .124]. By lot anywhere: .034.
- **"Likeness to one question misleads": FAIL.** It is weaker than file order (−.142 [−.191, −.097]) but far better than lot in the same file: +.126 [.090, .156] overlap; without near-copies +.051 [.016, .077]. It helps; it does not mislead.
- **"Likeness to the group helps a little": PARTIAL.** Only together with nearness. Alone it equals order (−.010 [−.059, .038]).

## Strongest fair sentence
> In the Lean core library, neighbouring theorems share many needed facts (.28 of needs repeat in ten neighbours, .15 in ten by lot from the same file). Choosing the ten by likeness of statements to the whole group plus nearness gives slightly more: about .05 of the room up to a chooser that sees the needed facts, on average, with no gain seen in sequences. A chooser trained on other files got .08, not clearly more.

**May not be said:** that order holds most of what *can* be foreseen (say: "none of the choosers tried got much beyond order"); that likeness to one question misleads; that the gain holds in every family or most files; that groups save work; anything beyond this library.

## Not checked
Other libraries or proofs; whether shared facts save work; choosers that read the full statement (the record keeps only which symbols occur, not their arrangement), which may foresee more; a true best group; whether the registered rule was tried on unseen files before the commit (cannot be seen from the repository; no sign of it).

## Run after seeing results
Everything but the exact rerun and the rule of point 4 was designed knowing the registered result. In order: own recomputation; near-copies and limits; rivals; the leak check (added because a rough mark of "facts that show in the statement" cut the share to +.011 [−.028, .044] on 3,000 starts; on all starts +.034 [.006, .063], against +.043 to +.048 with as many like facts removed by lot; half of the marked facts were no leak); first net (seen files only); second kind (seen files, then one unseen test); training on more files (uses needed facts of unseen files for training, never of the tested file); point 5. Many ranges, no correction for their number.
