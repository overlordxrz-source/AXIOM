# Review of OWNPROP2 (31 December 2026)
Fresh reviewer, read-only, commit 90d91453. Shortened by the author from the reviewer's report; numbers are the reviewer's. Programs: `experiments/OWNPROP2/review/`.

**Verdict: both registered verdicts stand** (R fails with 4 of 12; F would fail). No fault found in the programs, every number reproduces. **The main weakness is "best without stock": far too weak.**

1. **Weak comparison ways.** Written after the result, on the same problems: naive Bayes 10.12 on implies, 14.67 on exactly one of (told 9.35 and 14.04, other sorts 10.04 and 15.14); even sums of three that held in all examples 8.00, 9.62, 6.62, 14.63, mean 9.72, better than the told net (10.40) in all four fields, though written knowing the sort. With both, R passes in no field.
2. **Overlapping sorts.** In every implies and one-of field many pairs of things have exactly one empty yes/no combination, in no even-sums field any. With even sums alone as "other", 10 of 12 fields would pass against the registered ways, none after finding 1.
3. **Other readings of R:** threshold .90 gives 7 fields, .95 gives 10; near misses seats .852, spread .862; seed 1 alone 5, seed 2 alone 4; states redrawn never 8. *Dials* could hardly pass at all.
4. **Equal steps held the untold net back:** with 5,400 steps (one seed) mean 11.63, share .93, 7 of 12 fields within 5% of told; F still fails, narrowly.
5. **A forecast scored too kindly:** implies failed against the other sorts, not against pairs.
6. R has the same content as in OWNPROP but is not "word for word" ("the line rests" for "otherwise stop"). Registration and programs committed before the run and unchanged; that no learner saw the new fields fits the file times but cannot be proven.

**Ran:** own recomputation of all tables from the raw prices; generators, 25 arrangements a field; `tables` by brute force; own `play`; one net retrained, all 600 prices identical; one longer net. **Not checked:** a third seed, longer training of the other nets, 8 or 12 examples on the new fields, `ask_on` by running, the development programs (no saved program matches the develop2 logs exactly).

**Done by the author:** the unlearned ways rerun, same numbers; all corrections worked into the reading.
