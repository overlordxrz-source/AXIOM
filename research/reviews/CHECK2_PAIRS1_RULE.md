# Second check of the text and the reader of PAIRS1, before registration (25 December 2026)
*Independent reviewer. Checked: `scratch/pairs_v3/PAIRS1.md` of 11:15 and `pairs_read.py` (hashes: `inputs.sha`). Programs and outputs: [results/PAIRS1_check2_rule/](../../results/PAIRS1_check2_rule/). No loop of the wide family was labelled by me.*

**Verdict: register after the must-change points.** The reader computes correctly. The thresholds told to the owner (20, .01, 200, 10%, closed for good) are unchanged. **One definition is looser than told:** companions that grow with the list were announced for plain sums only; now 20 others of the 167 may grow too. This is not said. Besides, one case has no outcome, the text describes another list of loops than the program uses, and N1 and N2 are explained as something they are not.

## Must change
**1. "Still open" has no clear outcome, and the reader has no last word.** The text says "number 2 at best". Number 2 needs A met; number 1 closes the field for good. So an open A can be read both ways. The reader prints NO VERDICT YET for ever, also for an open N1 or N2, where the text says outcome 2 (forced by me: `attack.txt`, last block). The selftest line "no verdict while a bound is missing" checks nothing. The default limit is 600 s, the 2 hours stand nowhere in the program.
*Fix, text:* "Still open after 2 hours: if nothing among A, C, D is *not met*, the outcome is number 2, also when it is A that is open." *Fix, reader:* a switch `final` that turns an open bound into outcome 2 and prints "still open after the full time"; two selftest lines that force an open A and an open N1 and check the printed outcome with and without `final`; the command with LIMIT=7200 in the text.

**2. The text describes 7,536 loops, the program labels 7,595.** The text leaves out "loops with exactly the answers of a loop without a helper" and defines sameness on lists of 3 to 6 items. The program compares with helper-free loops on *all* lists, the empty one and those of 1 and 2 items included. My own listing (`classes_wide.txt`): 107 of the 7,595 are a helper-free loop up to renaming on 3 to 6 items, not "about 48"; in 59 of them every loop has exactly the answers of a helper-free one, so the text throws them out and the program keeps them. 107 is the size of the floor of 100. In the development family 31 of 1,013 are such, 2 of them rescued.
*Fix:* "Left out: ... loops with exactly the answers of a helper-free loop on all lists of 0 to 6 items. 107 loops that are a helper-free loop up to renaming (48), or differ from one only on lists of at most 2 items (59), stay in. Their numbers are listed before the count (file, SHA-256); all five numbers are also reported without them, no rule. The first loop in the program's order stands for its class." The list does not exist yet: `gen` has to print the loops.

**3. N1 and N2 do not ask "whether fewer than 20 things do nearly all the work".** 100 is an absolute number. Both directions (`attack.txt`):
|invented table|19 best pairs serve|N1, N2|outcome|
|---|---|---|---|
|one pair serves 4,800 loops, 75 other pairs share 200|97.8%|112, 154|**pass**|
|one pair serves 2,881 of 3,000, 119 odd ones|96.6%|101, 101|**pass**|
|19 pairs serve 1,900 of 2,000, 100 odd ones|95.0%|100, 1,100|**pass**|
|25 separate pairs, 10 loops each|76%|60, 160|no pass; the reader says "few tricks do most of the work"|
|30 separate pairs, 8 loops each|63%|88, 168|no pass, same sentence|

The text admits the hub, and it admits that C and D can fail a usable field; it admits neither of these. The origin of 100 is not given.
*Fix:* "N1 and N2 ask whether at least 100 loops are left for a test once the best 19 pairs, or the best 19 companions, are simply stored. 100 is (the author states the true origin; if it was a judgement, say so), fixed before any label. It is no share: with 3,000 rescued loops 19 pairs may serve 96% and the field passes; the share is reported. With few loops it is strict: 25 separate pairs with 10 loops each do not pass." Reader, outcome 2: "fewer than 100 loops are left after the best 19", and print both shares.

**4. The changes since the owner was told are not named as changes, and one of them loosens.** The column "told to the owner: yes" is true for the numbers, not for what is counted. New since then: *20 growing companions besides the 10 plain sums and lengths* (e.g. `max(v+x, 0)`, `max(v,x)+1`; told was "that times the length for plain sums"); the whole family instead of a random draw; pieces of at least 3 items (the 07:05 draft said so openly, the present text no longer does); renamed loops count once; grows and explodes in D (said). And "05:56, in git" points to a text without 200 and without 10%: these first stand in commit 37b42fd, 05:59; the draft headed 07:05 lies in a commit of 06:58.
*What the changes do in the development family (recounted):* growing companions let in: A 18 to 13, C .016 to .018, D 38% to 43%, so easier for D, harder for A and C. Shortest piece 3 instead of 1: A 16 to 13, C .021 to .018, D 50% to 43%, so easier for C, harder for A and D. In the wide family unknown.
*Fix:* "Told to the owner: WIPE.md, commit 37b42fd (05:59). Changed since, all before any label: (this list, with the development numbers). **Looser than told:** 20 more companions may grow with the list." The owner should see that line before the registration.

**5. Nobody says what counts if text, program and recount differ, or if the run fails twice.** Gate L1 had just this quarrel. "No verdict until the reason is found" does not say what follows then; "one run" seems to forbid a repair.
*Fix:* "If text and program differ, the text counts. If the recount follows the text and the first program does not, the recount decides; both results are shown. Pairs that the recount refutes with other long lists are struck from the table and the rule is applied once more to it. No third labelling, and nothing further if the run stops twice or a control fails (no verdict, no pass), without the owner."

**6. The files are not pinned.** The text links `experiments/pairs/`; both files there are older than the tested ones in `scratch/pairs_v3/`. *Fix:* copy, then write SHA-256 of pairs.cpp, pairs_read.py and wide_gen.txt (groups, the 75 exploding loops) and both commands into the text.

**7. One group is no group of copies, and it can turn a pass into "no pass".** Group 59 holds 13 companions that show one and the same value on at least 99.4% of the lists ("all items are 0", "all items are 2"). They "guess" each other only because hardly anything happens; of the rare cases some guess nothing (`groups.txt`). 78 of the 148 near pairs come from there. Grouping can only lower N1 and N2 (19 kept pairs become at most 19 group pairs that serve at least as much), so it makes no false pass. Invented: 26 separate pairs, 20 loops each; with both parts of 13 pairs glued together N1 falls from 140 to 0.
*Fix:* "Group 59 (13 nearly constant companions) counts as one although its members are no copies; this is the strict reading and it decides. N1 and N2 are also reported with these 13 kept apart. If only that version reaches 100, the outcome is number 2 and the owner is told why." The other groups are real copies (at least 95% of the rest beyond the commonest value is guessed).

## Could change
- Near copies depend on the limit: 109 groups at 99%, 98 at 95%, 84 at 90%, 56 at 80%. Report N1 and N2 also at 90%.
- Numbers without a stated origin: 99% for copies; 10^12 at 256 items; 10^6 up to 6 items; 4 x 2 x items; 7,500 long pieces; 2 hours. One line each, or "chosen by judgement on (date), before any label".
- Say how a pair inside one group counts (reader: one pair for N1, one companion for N2), and that C is valid pairs divided by 13,861, near copies not joined.
- Wrong small numbers: development D is 43.2% with today's reader, not 45%; N1 and N2 are 0 there; 196 planted pairs in the wide control (178 in the other), not 200; "some list of 256 items" is one of 540 test lists.
- "No loop has been given a label" is not quite true: two hand-made controls are loops of the wide family, "first = last item" (2) and "best sum of a beginning" (1). Harmless; use them as a check inside the count.
- "Known before" should also name what was seen for single companions in this family: at least 31 foreign loops, chance 3.9%. It makes A more likely.
- After a pass, a test must draw its loops from those the best 19 do not serve; otherwise a stored list of 19 may solve 97% of them.

## The questions one by one
- **Loosened?** The thresholds: no. The definition of a companion: yes (point 4), with mixed effect in the development family. N1 and N2 are marked as added, honestly. An open A could become a way out of "closed" (point 1).
- **Floors.** 19 is the project's old floor of 20 minus one. 100 is defensible as the least number of loops left to test on (WIPE worked with 40 problems per condition), not as a statement about diversity. If all kinds are equally frequent it asks for 38 pairs at 200 rescued loops, 24 at 500, 20 at 2,000.
- **A field with a real pass of L1 that fails:** 25 separate pairs among 5,000 hopeless loops (D 9.1%), or with 250 easy loops (C .013): closed for good. The text admits both.
- **Text and reader agree** on bounds, order of labels, totals of C and D, exact pairs for A, groups for N1 and N2. Rounding at exactly 10% is harmless.

## What was run
- Selftest: passed, 26 s. Own enumeration of every choice (`own_left.cpp`) against the whole reader, grouping included: 76 random tables, 56 with near copies, 47 with a valid pair inside one group, 16 with the real 19 kept: A and N2 equal in 76, N1 in all 58 that could be enumerated. Control: a reader falsified in 11 tables is noticed in 11.
- Groups: own simulation finds the same 148 near pairs and the same 109 groups. Own listing finds the same 1,230,948 tried loops, 501 over 10^6 and 7,595 classes.
- Solver, sparse tables: nine invented ones of 500 to 3,000 loops, 1 to 10 valid pairs per loop: all bounds closed within 1 s (`big.txt`).
- Solver, dense tables: limit 180 s for each number, companions grouped as in the wide family (`hard.txt`). 500 loops, 19 valid pairs each: all exact, N2 after 125 s. 1,000 loops, 97 pairs each: all exact, A after 178 s. **3,000 loops, 25 pairs each: none closed:** A 331 to 360, N1 1,249 to 1,297, N2 185 to 316. These lie above the floors, so the verdict was clear all the same; with a true N2 nearer to 100 a gap this wide decides nothing. An open bound is therefore a real possibility (point 1). Three more tables were stopped by me; longer limits were not tried.
- *Withdrawn by me:* a first version of this report said that members of 49 classes part on longer lists. That came from my own marker for values over 10^12; without it the development family gives 0 of 1,013 (`classes2_dev.txt`). For the wide family not repeated.
- *Own slip:* `attack.py` and one recount of the development family ran for about 2 minutes outside `heavy.sh`, against my limit of 30 seconds.

**Not checked:** the owner's own words (the folder is closed to me), the counting program beyond the points above, the time the count needs, the number 75.
