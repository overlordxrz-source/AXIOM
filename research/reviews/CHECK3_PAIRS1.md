# Third check of PAIRS1, the last one before registration (25 December 2026)
*Independent reviewer, no part in the work. Checked: `scratch/pairs_v4` of 12:05 (checksums: `sha_pairs_v4.txt`). My files: [results/PAIRS1_recount/](../../results/PAIRS1_recount/). I gave no loop of the wide family a label. My own slips stand at the end.*

**Verdict: register after the seven must-change points.** I found no fault in the counting program. Five points change only the text, one changes two lines of the reader, one is copying files and filling in checksums. None needs a label.

## 1. Must change
**1. The rule for the recount has a gap, and it can decide the verdict.** The text only says that *pairs* refuted by other long lists are struck. It does not say what happens if a loop loses its last *single* companion (the first program never listed pairs for it), if "nothing extra needed" falls, or if a loop grows only on the recount's lists. It does not say which table is the last word. Strikes can raise A, N1 and N2, so they can also turn a fail into a pass.
*Fix, instead of the paragraph "If text, program and recount differ":* "**If text, program and recount differ.** The text counts. The recount is `results/PAIRS1_recount/recount.cpp` (SHA-256 below), written before any label. First it uses the long lists and growth lists of the first program; this must give the same table line by line. Disputed lines are settled by a witness checked against the text. If the recount is right, it goes on as below. If the first program is right, its table gives the verdict and nothing is struck. If neither is right, there is no verdict. Then the recount adds its own long lists and growth lists (seed fixed in the program). A contradiction on any list counts. Whatever only the own lists refute is struck, with a witness: 'nothing needed', a companion or a pair. A loop that loses all it had gets the next label that fits, with the companions or pairs the recount lists for it; a loop that grows on an own list gets label 4. The rule is applied to this pooled table, and **that outcome is the verdict**, in whichever direction it differs. Until then every outcome is called preliminary. No third labelling. If the run stops twice or a control fails: no verdict, no pass. After 'no verdict' nothing further without the owner." Under "How it is run", instead of "a fresh agent recounts with a program that is not mine": "a fresh agent runs recount.cpp with the commands in CHECK3, section 4, and the reader on the two `.pooled.txt` files."
**2. Rule (b) for companions can be read in two ways.** With "every step adds something that depends on the item alone", a value that starts at none and adds from the second item on may be let in or not. Counted: 150 companions if it is, 147 if not (dev 30 and 28). The three are `v=none` with `add(els(v,x),x)`, `add(els(v,x),1)`, `els(add(v,x),0)`. The program leaves them out.
*Fix:* "(b) a plain sum or length: the start value is a number, and every step adds something that depends on the item alone."
**3. Old numbers under "Settled".** "A from 16 to 13, C from .021 to .018, D from 50% to 43%" belongs to the withdrawn rule for companions. With the present program: A 22 to 18, C .021 to .016, D 46% to 39%.
*Fix:* put in these numbers.
**4. The reader accepts two parts of different runs.** One part with longest piece 8 and one with longest piece 7 were read together without a word. It never compares the first lines of the files.
*Fix:* the two changed lines in `reader_header_fix.diff` (the lines "family" and "loops tried" must equal those of wide_gen.txt). Tried: the mixed parts are refused, good parts and the recount's files are read.
**5. "Except two hand-made controls" is wrong.** Five hand-made controls are loops of the list: sum (loop 482), largest item (628), second item from the end (2), best sum of a beginning (960), first = last (4993). So is one of the 24 planted answers of the comparison part; the other 197 were not looked up. This gives nothing away about the outcome, but the sentence is there to say what was known.
*Fix:* "except control answers that happen to belong to it: sum, largest item, second item from the end (0), best sum of a beginning (1), first = last (2), and at least one planted answer."
**6. A control is claimed for another version.** "Development family: every label, single companion and pair compared with the independent program of the second program check" was done for v3 (33 companions, 749 singles, 3,144 pairs), not for the present table.
*Fix:* "... compared with the recount program of the third check: 28 companions, 1,013 labels, 600 single companions, 1,812 pairs, no difference."
**7. Files are not in place.** `experiments/pairs/` holds other versions, `research/preregistrations/PAIRS1.md` is still the draft of 07:05, `@HASH@` is empty, `results/PAIRS1/` (linked for the outputs of the controls) is empty. wide_gen.txt ends with the lines of `time`, so a repeated listing gets another checksum.
*Fix:* cut those lines; copy the text, pairs.cpp, the reader (with point 4) and all outputs; write SHA-256 of pairs.cpp, pairs_read.py, wide_gen.txt, recount.cpp and lists_wide.txt into the text; run the selftest on the copy. Add: "results/PAIRS1/REGISTERED.txt is created at registration, after the commit; the recount refuses to run without it."

## 2. The points of the two earlier reports
|point|state|
|---|---|
|Rule 1 open bounds; 2 the 107 loops; 3 what N1 and N2 mean; 7 the 13 nearly constant ones|done in text, program and reader. FINAL=1 is refused below 7,200 s|
|Rule 4 changes since the owner was told|done, but old numbers (point 3)|
|Rule 5 who decides if the counts differ|half done (point 1)|
|Rule 6 and Program M4 checksums|open (point 7)|
|Program M1 (107), M3 (56 instead of 75), C1 (unknown words refused, 10^12 after every item)|done|
|Program C2 name the comparison as a control|done, but for the old version (point 6)|
|Program M2 exact meaning|done, except point 2|

New faults brought in by the changes: points 2, 3 and 6. Point 4 was there before and nobody had seen it. `pairs.cpp` built by me gives dev_count.txt and dev_gen.txt byte for byte. The selftest passes (9 s).

## 3. Numbers found again with my own code
|   |wide|dev|
|---|---|---|
|companions; plain sums|147; 10|28; 4|
|groups at 99% and 90%; nearly constant|90, 71; 13, all in one group|20, 18; 3|
|loops; marked|7,595; 107, the same ones|1,013; 31, the same ones|
|exploding, not among the loops|56 (75 in all), whole numbers of any size|**13, the program says 26** (rounding)|

None of the 56 has exactly the answers of a helper-free loop. The new decision agrees with what the owner was told (WIPE.md, section 7, commit 37b42fd): a fixed number of times the largest item, or that times the length for plain sums.

## 4. The recount, ready
- **Own work:** rule for companions from the text, brute force over every companion and every pair (no short cuts as in pairs.cpp), own long lists. Words and lists of items come from the second checker's rec.cpp. The *order* of the loops is taken from wide_gen.txt; that it holds the right 7,595 was checked.
- **Development family: no difference.** 1,013 labels, 600 single companions, 1,812 pairs. With my own lists added: nothing struck. My lists alone, without the first program's: the same table.
- **Wide companions on 28 ready-made answers:** labels, single companions and all pairs equal.
- **Broken on purpose** (`broken_on_purpose.txt`): single companions lost, 124 loops differ; long lists left out, 4; new helper value read, 520; growth test left out, 2. The witness checker proves 8 of 8 real strikes and rejects 5 of 8 falsified ones (the other 3 stay true).
- **Loops that fall to the next label** (dev has no real strike, so forced): in a copy that at first accepts everything, all 905 loops that do not grow start as "nothing needed" and must fall to their place through my own step. All 1,013 end as in dev_count.txt, with every companion and pair. The same when they start as "one companion is enough" (854 loops).
- **Lock:** `label wide` stops before any work unless results/PAIRS1/REGISTERED.txt exists. Seen refusing; the open path was only read, never run.
- **How to run,** from results/PAIRS1_recount, two parts side by side through scratch/heavy.sh:
  `c++ -O3 -march=native -std=c++17 -o /private/tmp/recount/recount recount.cpp`
  `/private/tmp/recount/recount label wide ../PAIRS1/wide_gen.txt lists_wide.txt 0 2 ../PAIRS1/recount_0` (and `1 2 ../PAIRS1/recount_1`)
  `python3 -B compare.py ../PAIRS1/wide_count_0.txt,../PAIRS1/wide_count_1.txt ../PAIRS1/recount_0.same.txt,../PAIRS1/recount_1.same.txt`
  `python3 -B check_struck.py ../PAIRS1/wide_gen.txt ../PAIRS1/recount_0.struck.txt ../PAIRS1/recount_1.struck.txt`, then the reader on the two `.pooled.txt` files.
- **Time (estimate):** 28 ms per companion and 35 ms per dev loop measured, so about 40 ms per wide loop, plus under 0.03 ms for every valid pair. **3 to 5 minutes per part;** over 30 minutes something is wrong.

## 5. Could change
- Say that 4 of the 8 further pieces are put behind and 4 in front. Say "best 19 pairs" or "best 19 companions" in the sentence on what a later test must draw from.
- With FINAL=1 the numbers "beside" may take up to 2 hours each as well. Limit them to 600 s.
- Dev has 13 exploding loops, not 26: D is 39.6% instead of 38.9%. The reader's words "that nothing smaller solves" are not true for loops that grow or explode.

## 6. Not checked, and my own slips
- Not checked: the integer programming beyond the selftest and dev; "at least 7" loops whose other members part on longer lists; the owner's own words (folder closed to me); the 197 planted answers against the list of loops.
- The recount borrows the first program's long lists on purpose. A fault in *making* those lists would hit both; my own lists are the guard against it.
- The wide listing and three of the broken copies ran with recount.cpp before its last small edits (a cap for doubling helpers, the witness text); the dev comparison, the 28 answers and the lock were run again with the final file.
- Slip: about ten runs of 33 to 36 s (the dev count by the recount, and one listing of the wide companions) did not go through heavy.sh, and some ran beside the listing of the wide loops.
