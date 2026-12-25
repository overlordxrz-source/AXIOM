# Second check of the counting program for PAIRS1, before registration (25 December 2026)
*Independent reviewer, no part in the work. Files: [results/PAIRS1_check2_prog/](../../results/PAIRS1_check2_prog/). Checked: scratch/pairs_v3 (checksums in sha_pairs_v3.txt). "pairs wide count" and own.cpp were never run on the wide family, my copies refuse it. One slip that came near a label: section 8.*

**Verdict: the program counts correctly as far as I can test. Register after M1 to M4.** Three change only the text, one copies files. None touches the labelling code or needs a label.

## 1. Must change
**M1. "About 48 loops that are only renamings of a helper-free loop stay in" is wrong. It is 107.**
By the text's own test (same lists of 3 to 6 items told apart) 107 of the 7,595 loops are the same as a loop without a helper. For 104 of them some program of the class even gives exactly the answers of a helper-free loop on every list of 3 to 6 items; the text says such loops are left out. They stay in because the program compares on *all* lists from the empty one on. 48 is only the part that a checker's differently built listing left over (7,536 = 7,595 - 59; 59 + 48 = 107). Dev: 31 of 1,013. 107 is more than the floor of 100 in N1 and N2, so this can be argued about later.
*Fix:* "Left out: loops with exactly the answers of a loop without a helper on all lists of 0 to 6 items. 107 loops that tell the same lists of 3 to 6 items apart as a helper-free loop stay in and count like any other ([numbers](../../results/PAIRS1_check2_prog/wide_notes_no_labels.txt)); after the count the report says how many of them are rescued." (The reader does not print this; it is looked up with the loop numbers.)

**M2. A recount cannot be built from the text.** Missing: when two companions count as one, which helper value the answer reads, which fixed values may be used, what "none" does, which program of a class gets the label, what "grows" really tests. (The linked LIFT.md names the fixed values and els, not the rest.) Two of these move the numbers a lot. If the answer reads the *new* helper value, dev has 692 loops instead of 1,013. If companions are told apart by value and not by the lists they tell apart, dev has 69 instead of 33; the 13,861 pairs under C and the exact pairs in A hang on that. The text promises a recount by a fresh agent and "no verdict" if the two differ.
*Fix, one paragraph "Exact meaning":* "Two companions are one if they tell the same lists of 3 to 8 items apart; companions that are constant on all these lists are left out. In every step the answer reads the helper as it was before this item. Fixed values 0, 1 and none may stand in every update. max, min and els ignore none (els: the first value unless it is none), add and mul pass it on, eq gives 1 or 0 and none equals none. The first program in the program's order stands for its class; for at least 7 classes (same list) another member differs on longer lists. Grows: the answer passes 10^12 after any number of items on one of 540 fixed lists of 256 items (every pattern of period 1 to 4, 200 random ones), or on a list of up to 8 items, or at the end of a long piece. Short pieces are compared with short ones, long with long ones."

**M3. The 75 exploding loops are partly counted twice in D.** 75 is right (found again in whole numbers of unlimited size). But 19 of them tell the same lists apart as one of the 7,595 loops, so by the text's own definition they are the same loop, and they stand twice in the total. New are 56. The effect is small (at most 1.9 loops in the 10% of D) and on the strict side.
*Fix:* either "75, of which 19 are the same as a listed loop and are counted twice on purpose, on the strict side", or use 56. Decide now.

**M4. The text freezes other files than the ones checked.** It names experiments/pairs/pairs.cpp and pairs_read.py. Both still differ from scratch/pairs_v3 (pairs.cpp only in the listing part, the reader in its search for a good choice of 19). This check holds only for the checksums in sha_pairs_v3.txt.
*Fix:* copy both files over, then write into the text, above "Registered": pairs.cpp sha1 36b567b383196f5da7411fabe15e5f3136d18a9b, pairs_read.py sha1 cb35c56f2df6055ea5a8af026850a9456dfc9a59 (new ones if C1 is taken), build: c++ -O3 -march=native -std=c++17.

## 2. Program against text, everything else
|point|finding|
|---|---|
|order of labels, "enough", growth limit of companions, near copies, pairs|as in the text. Left-out loops: M1. When two companions are one: M2|
|short way of searching|right by reading: a pair is dropped only with a contradiction in hand. Confirmed by trying every pair (part 3)|
|hashes|names of values and keys are exact (under 21 bits each, table never more than 12% full). Only telling loops apart uses a 64-bit hash: chance of any mix-up about 4 in 10^8; exact comparison gives the same sets|
|overflow|answers are cut off at 10^12 on short lists after every item. On long pieces only the *end* is tested (line 48), so a value could overflow in between and come back small. Only loops that pass the growth test get there. Dev: testing after every item changes nothing. Could change (C1)|
|"none", start values, helper|consistent everywhere; the text is silent (M2)|
|growth|one dev loop shows the difference: `h=1; h<-add(h,h) \| v=0; v<-mul(eq(v,0),h)` is 0 after 256 items and 2^k in between. Program: grows. "Over 10^12 on a list of 256 items" read strictly: one companion|
|PART/PARTS|every loop once; dev in 3 parts gives the same lines as in one. The reader refuses a missing part, a part given twice, a cut file, a missing line, a wrong part number. It does not notice a pair cut out of one line (it does not use the printed number of pairs)|
|mode gen|prints no label. **But any misspelt mode counts:** `pairs wide cuont` would label the wide family (tried on dev)|
|"pairs that fell on long lists"|too low, because one long contradiction silently drops more pairs (dev: 2 printed, 4 true). No rule depends on it|
|"200 planted pairs all found"|wide: 196 planted, 48 needed nothing and were not searched, 148 searched and found|

## 3. Comparison with foreign programs
- My own build gives dev_count.txt byte for byte.
- **own.cpp** is independent (other data types, no hashing of keys, no short way) and right for the short pieces; it does not know the long pieces and looks at growth only after exactly 256 items. Against own_dev_101: 33 of 33 companions, all 1,013 loops, one label different (the loop above), 4 pairs on 2 loops more. All 4 are refuted by explicit long pieces, so the program is right.
- **My own program rec.cpp** (new, every companion and every pair, short *and* long pieces): **all 1,013 dev lines equal: label, 749 single companions, 3,144 pairs.**
- Dev does not use min, els, -1, 2 or four items. So I also ran the *wide* companions on 28 ready-made answers (4 hand-made, 24 planted; no loop): all 13,861 pairs each. **Labels, singles and pair lists (up to 1,360 pairs) equal.**
- Are accepted pairs true? 1,774 accepted pairs of the 24 planted wide answers on 10,344 other pieces with 20 other further pieces: none refuted. Control on dev: 448 random pairs that the program had not accepted; 7 of them belong to an answer that needs nothing and are fine, of the other 441 my lists refute 439.

## 4. Wide family without labels (my own listing, exact comparison)
|   |program|mine|
|---|---|---|
|programs tried, exploding programs|1,230,948; 501|the same|
|loops|7,595|7,595, **the same sets**|
|companions, left out because they grow|167, 420|the same, same sets|
|near copies, groups|148, 109|the same, same groups|
|exploding classes|75 "about"|75 exactly (dev: 36 printed, 26 exact, rounding)|
|classes whose members part on longer lists|not looked at|7 found with 1,000 longer lists, so at least 7|

## 5. Controls, and faults built in on purpose
Both control files are finished: all passed. Ten copies with one fault each:
|fault|control dev / wide|comparison of the dev labels|
|---|---|---|
|pairs dropped although the answers differ; dropped on the wrong companion; companions' own values not tested; short pieces with further pieces only behind|**noticed** (dev; the last two also run on wide: noticed)|-|
|pairs not tested on long pieces|missed / noticed|noticed (2 loops)|
|**single companions lost**|**missed / missed**|noticed: 30 loops move from "one" to "rescued"|
|answer reads the new helper value|missed / missed|noticed: 692 loops|
|growth test left out; pairs changed while writing the lines|missed (this part of the program is never run by a control)|noticed (2 and 34 lines)|
|long pieces only with further pieces behind|missed / missed|missed: no dev loop depends on it|

The lost single companions matter most: this fault would *help* a pass, and "all controls passed" would be printed. The present program does not have it (part 3). The controls alone do not show that.

## 6. Time
Measured on companions and ready-made answers: start-up about 3 minutes **per part**, then about 20 ms per loop (2.5 minutes for all), plus 1.25 ms for every valid pair found. If 2,000 loops are rescued with 1% valid pairs: about 6 minutes more. If 4,000 with 5%: about 60. **Expect 10 to 20 minutes of computing, at worst one to two hours.** The same formula gives 17 s for dev, measured 18. Run **2 parts side by side** through heavy.sh; more parts only repeat the start-up.

## 7. Could change
- C1. Two lines, both tried in [stepcheck.cpp](../../results/PAIRS1_check2_prog/stepcheck.cpp), dev output byte for byte the same: refuse unknown modes; test 10^12 after every item on long pieces.
- C2. Name the comparison with an independent program (part 3) as a control in the text; let the control compare single companions too.
- C3. Say that after a stop only the unfinished part is started again. Say 196 planted, 148 searched. Let the reader compare the printed number of pairs.

## 8. Not checked, and my own slips
- Not checked: growth of the wide loops (that is a label); whether the 540 lists find every growing wide loop (by reading, constant lists should); the reader's rule and solver (other reviewer); whether there are more than 7 classes whose members part (programs with huge numbers on the longer lists were left out of that test).
- **Slip 1, near a label.** My listing of the wide loops (list_wide.txt) had a column from which one could have read, loop by loop, whether all programs of a class pass 10^15 on my longer lists. That is close to label 4 ("grows"). It says nothing about companions. I looked only at the 7 rows named above, never at the others, and made no total. The column is blanked in both copies and rec.cpp no longer writes it.
- Slip 2. Four of my runs (103, 94, 65 and 55 s of computing; dev, or wide controls) did not go through heavy.sh.
