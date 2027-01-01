# Review of FORM1_CORNER (1 January 2027, independent reviewer)
**Verdict: the counts and the registered outcome UNDECIDED stand. The interpretation needs correcting.** 6 of 16 against 4 of 16, p = .375. The sentence "the pointing at the corner is what is left over" is not earned: neither rival was excluded, and the plan tied that reading to another outcome (FEW PAIRS), which did not happen. Two facts that bear on it are missing from the reading.

I checked with my own code: the files in the repository and the 32 task texts, which are still in the author's temp folder (`fc/px`). I did **not** open the transcripts. What the tries did beyond their answers I know only from `audit.txt`.

## Findings, by weight
**1. "What is left over" is too strong (verified).**
- The registration allows "pointing likeliest" only if each arm has at most 4. Corner has 6. The reading brings the same conclusion back in softer words.
- "Not shown" in a run this small is not "excluded". So nothing is left over.
- The square's 9 of 16 is itself not clearly above corner's 6 of 16 (Fisher, one-sided, .24) or twin's 4 of 16 (.07). These are two runs, so this is only a guide.
- The four rates stand in this order: square 9, corner 6, twin 4, placebo 3. A modest help from *any* shown exchange, plus chance, fits that as well as pointing does.

**2. The breakdown by kind of move is left out, and it does not favour pointing (verified; found afterwards, no rule).** `beside.txt` has it, READING.md does not. Without shelves 11 and 12 (one fixed addition):

|run|an exchange shown|none shown|
|---|---|---|
|FORM1_PLACEBO|square 5 of 12|placebo 1 of 12|
|FORM1_CORNER|corner 4 of 12|twin 1 of 12|

On these shelves the exchange that does not point did about as well as the one that does. For this run alone p = .25, so it shows nothing by itself. It is a lead, seen with the arms known. But it speaks against naming pointing as the remaining cause, and the earlier reading did report this split.

**3. The corner shelf points at a *wrong* machine (verified in the texts; the effect is only suspected).** On all 8 shelves the missing corner shares exactly one piece with the true machine: on 11, 13, 15, 17 the true numbering with a wrong move, on 12, 14, 16, 18 the true move with a wrong numbering. Corner is therefore not "exchange without pointing" but "exchange with a decoy that is half right". It could mislead or help. No answer names the decoy as its rule. By kind: corner 2 and 4, twin 2 and 2. This limit stands nowhere.

**4. "Valid by the registered words" is not exact (verified in the files).** The words are "a *refused* stray call ... that shows nothing". OTCLFH's call went through. `audit.txt` says so, READING.md does not. Dropping its machine changes nothing (6 against 4, p .375).

**5. "Twin has as few pieces as the square had" is not true on shelf 18 (verified from the registration and the earlier review).** There the square had 6 pairs, twin has 9, because the bystander was changed. Counting pairs not yet told, twin has 6, the square 5 (2 on shelf 18).

**6. Smaller points.**
- The reader's prompt adds a rule the registration does not have: a rule "fitted in pieces on the plain numbers" is 0. It was written after the tries were in. It settles PFIJXU (corner) and BPCDAQ (twin), one in each arm. Sensible, harmless, should be said.
- The three "closest no codes" are not named in READING.md. They are PFIJXU, BPCDAQ and TPZLIX. `beside.txt` was made by no program that is kept.
- The masking hides letters but not the arm entirely. In twin two notes tell the same pair, and some masked answers show it ("[another trade] and [another trade] (rev(rev(x)+c), c=341 and c=731)", DFZEXS). The reader was not told the design, and all such answers I saw are clear zeros.

## What holds
|question|result|
|---|---|
|Order of events|Registered 14:16:20, task texts made 14:16:24, answers, key and masked sheet committed 14:39:20, codes, score and reading committed 17:59:28. Registration, `make.py`, `read.py`, `collect.py`, `ask.txt` are unchanged since the registration; answers and key unchanged since their commit|
|Codes|I coded all 32 from `answers.json` before opening the reader's codes or the arms: **the same 32**. The ten: ALKDEP, UHENDG, CRKWTE, ETHSAL, HPLWAF, BMFQVX, CIOKNL, SYVKLC, SIRQLO, QOHURK. I ran the rules of eight of them (not BMFQVX, SYVKLC, whose tables are not in the answers) on the true tables: right wherever they say something|
|Doubtful codes|CIOKNL, SYVKLC, QOHURK name both pieces with an incomplete table: yes, by "for the entries it has". FNPDAO and KHWXNO have the true numbering but a fixed addition that holds only below 256: no. TPZLIX names the grid, not the mirror: no. Its rule really fits all its tests, but hardly any other number|
|Table|Pairs 6 and 4, right 4 and 3, wrong number 1 and 0, tests 319 and 329. Shelf differences 0, -1, 1, 1, 0, 2, -1, 0; p = 96/256|
|Shelves (all 32 texts)|In each pair only the fourth note differs, in the same place. Corner: exactly one exchange, missing corner never the machine. Twin: none. Both: 3 numberings, 3 moves, 9 pairs; the true numbering and the true move are each told once, neither in the fourth note, never together. Untold pairs 5 against 6, as registered|
|Notes unambiguous|The 16 strokes of every note fit only the told pair (a fixed addition is also a special case of sixteen amounts)|
|Length|Corner minus twin: -200 to +218 signs of about 4,600, mean +10. No other hint found. On some shelves the two fourth notes come from different trades; unavoidable|
|Voids|CRKWTE and FGNJSB are answers in prose, so not void; right to count them. I could not compare the copies with the originals. Without both machines: 5 against 3 of 14, p .31. SYVKLC's file is there and is empty (0 bytes); it broke the task text, not the registered list. KHWXNO and DFZEXS read output of their own calculations; read strictly, "other files" could void them. Dropping *all* six questionable tries: 5 against 3 of 10, p .31|
|Robustness|No change of one, two or three codes gives THE IDEA OF EXCHANGE HELPS. No single change alters the outcome; 15 of 496 double changes give FEW PAIRS|

**Power (simulated, 20,000 runs each).** True rates .45 against .25: the rule says "helps" in about 14 of 100 runs. .56 against .19, the gap of the earlier run: about 46 of 100. Equal rates of .25: 1 of 100. So "would mostly be missed" is right and even mild. About 67 tries per arm would be needed to see a fifth four times in five. The observed difference is 12 points, rough 95% interval over shelves -19 to +44.

**No third run of the same kind:** a reasonable judgement, and I agree. But its first reason (the differences stay open) is an argument about size, not against the question. Only the second reason carries it. Say also what is given up: square and corner were never run side by side, so pointing was never tested directly.

## Corrections asked for in READING.md
1. Replace the bullet "*The pointing at the corner* is what is left over ..." by: "*The pointing at the corner:* not tested here. No arm pointed at the machine, and the outcome the plan tied to this reading (at most 4 in each arm) did not come. All three explanations stay open."
2. Add the split: without the two fixed-addition shelves corner 4 of 12, twin 1 of 12 (p .25); in FORM1_PLACEBO square 5 of 12, placebo 1 of 12. Found afterwards, a lead only; it does not favour pointing.
3. Add to the limits: the missing corner is a decoy, it shares one piece with the true machine on every shelf, so corner may mislead or help.
4. Stray calls: "two refused, one (OTCLFH, twin) went through and showed nothing; counted as valid in the sense of the rule, not by its letter."
5. "Twin has as few pieces as the square had": add "except on shelf 18 (9 pairs against 6)". Head the bullet "Fewer pieces *alone*", and keep "not supported", not "excluded".
6. "That shows no help from the idea of exchange" can be read as proof of no help. Write: "That does not show that the idea of exchange helps, and does not rule it out."
7. Name the three closest codes, and say that the "fitted in pieces" line in the reader's prompt came after the registration.
8. Give the power as a number (about 1 in 7 for a fifth), and say that square and corner were never run side by side.

## Fairest short sentence
*On 8 made-up shelves a small model wrote down the true pair in 6 of 16 tries when a note completed an exchange that pointed at a wrong machine, and in 4 of 16 when no exchange was shown; the run is too small to say whether the idea of exchange helps, and it leaves the cause of the earlier 9 against 3 open.*

*Author, 1 January 2027: all eight corrections were made in READING.md; the withdrawn sentences stay there, struck through.*
