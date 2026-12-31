# Review of BESTVIEWS (31 December 2026)
Fresh reviewer, read-only, commit ff671950. Shortened by the author from the reviewer's report; numbers are the reviewer's. Program: `experiments/BESTVIEWS/review/R.java`, output `results/BESTVIEWS/review_out5.txt`.

**Verdict: the registered count is right and the rules were applied as registered. The later headline ("usually one") rests on chains and is too strong.**
1. **Chains.** W = 1 in 146 of 188 kinds (.60 by lot); every two best looks share a best way in 113 (.33); one best way fits all best looks in 109 (.32); only one best way up to order and symmetry in 28 (.03). In 37 of the 146 kinds no single way fits all best looks; chains run up to 4 steps. W = 1 is not automatic: at the second-lowest price 74 of 187.
2. **The D = 335 line was misleading.** That question has W = 1, but 405 different best ways up to symmetry; a greedy search needed 18 of them to cover its looks.
3. **"The answer itself is the best view" is false** unless half the worlds are yes.
4. **Theorem 2, D = 1, has a hidden condition:** "same idea" must allow every renaming that keeps f. Price part right.
5. **Theorem 2's price is known** (Knuth and Yao 1976, by the reviewer's derivation).
6. The forecast for W cannot be dated: program, output and note came in one commit.

**Confirmed:** Lemma 1, Corollary 3 (needs the line that an xor always halves a block), Remark 4; Theorem 2 by brute force for n = 2, 3, 4; best price, N, D, floor and W by an own program in all 5, 17 and 205 kinds for n = 3, 4, 5; the kinds are complete (orbit sizes add up to 2^16 and 2^32); the mend after the crash is honest and harmless; ab xor cd is the only kind on four things short of the floor; 1/6 is exact, reached by one kind; W = 2 first at 8 yes worlds.
**Not checked:** the 4,000 draws, the average-view prices, D at n = 5 directly by the definition, full texts of the papers, whether anything was seen before the registration beyond commit times.
**Done by the author:** all corrections worked into the note.
