# Review of ARRANGE1 (25 December 2026)
*Independent reviewer. Reviewed: [reading](../../results/ARRANGE/READING.md), [rules](../preregistrations/ARRANGE1.md), program, outputs. My programs, outputs and [proofs](../../results/ARRANGE_review/proofs.txt): `results/ARRANGE_review/`. **Proved** = by hand; **recomputed** = their program, my build; **measured** = my own code or my switched-off copy of theirs.*

**Verdict.** The counts stand: 18 of 22, 7 only with a companion, no false find. The wording does not yet stand. Change first: the comparison with blind companions, the choice of pairs as a finding, and what the controls show. One of the 18 rules (is-sorted) can be wrong once 0 is an allowed item.

|claim|verdict|what decides it|
|---|---|---|
|rules and program fixed before the outputs|PASS|commit 04:47:50, outputs created 05:00:03 to 05:02:27, no change since (times of the author's own machine)|
|outputs replay|PASS (recomputed)|arms 0, 1, 2 and `score.txt` byte-identical|
|18 rules right on the listed items|PASS (measured)|21,600 lists of 1 to 257 items, very uneven cuts: no error|
|rules right for every item the loop allows|**17 yes, 1 no**|proved line by line; is-sorted refuted|
|loops compute what their names say|PASS (measured)|all 22 agree with my own plain definitions. Against the paper: NOT RUN, no copy here|
|7 found only with a companion|PASS, depends on the transcription|7 as written; 9 if loops may be read from the right; 10 by the paper's column as copied in the prior-art note; 13 if a piece hands over only the answer|
|blind companions nearly as good (17 against 18)|**FAIL**|one good draw. Of the 7 companion loops, 12 draws find 2 to 6, mean 4.8: 13 to 17 of 22, mean 15.8. Full search: 7 of 7 with each of 6 seeds|
|waiting free: left to right; dear: pairs|**FAIL as a finding**|the choice never looks at the loop. Every pattern that finishes costs n-1 joins, so "left to right" is a tie won by list order; pairs win at every price above 0|
|work goes up 1.3 to 3 times|PARTIAL|only for pieces of one item. Pieces of 64: 1.01 to 1.68, median 1.02|
|pays back after 5,400 to 99,000 lists|PARTIAL|counts waiting only. Extra work charged too: 3 of 18 loops with pieces of one item, all 18 with pieces of 64|
|a state table does the same for 7 loops|PASS (measured)|built: 3 to 9 effects, right on 20 of 20 lists of 4,096, one look-up per join; only for few fixed item values|
|R2, no false find|PASS, says less than it seems|the length check works (a counter capped at 100 is flagged). But all 4 controls **passed** the test "do both pieces' values decide the whole"; only the 4-word limit stopped them|
|mss missed because a single companion passed by accident|PARTIAL|the accident is real ("first item + sum" fails with pieces of 5). But it is not the whole cause: made to look at pairs anyway, the search has 3,656 sufficient sets, tries only the 120 smallest and still refuses (recomputed with the pairs switch; the same with items 2;-1;-3)|

**is-sorted.** Its rule asks `last_L * ok_L * ok_R = min(last_L, min_R)`. An unsorted piece makes the left side 0; an item 0 can make the right side 0 too. Pieces [0] and [1,0] are called sorted. With items 0, 1, 2 it is wrong on 11,264 of 14,400 pairs. Given those items from the start, the search finds a correct rule. Empty pieces, which the program never makes, break 2nd-min, is-sorted, count-1s and line-sight.

**Transcription.** From the right, mps is the same loop as mts, and poly is atoi with 3 for 10. Both are then found with a companion: still 18, but 9 with companions, and 22 loops are not 22 separate cases. Reading left to right, the extra values of mps, poly, 2nd-min, line-sight and dropwhile are needed anyway, so handing them over is fair. The registration does not name two more twins among the development loops: minsuffix (mts) and horner3 (atoi).

**What the language supplies** (switched off, 7 companion loops). Without the leaf -1, count-1s is lost. Without the loop's own numbers (the 10), atoi is lost. Without "smallest first", or without reading the loop's values, nothing is lost. No find uses two companions. I wrote solutions for mss and max-block-1 inside the language (rules of at most 3 words). Size limit: not switched off.

**Controls.** *Proved:* for cube, sumsquared and quad all lists of n items have different effects, for every n without a modulus, and modulo 10007 up to 8 items (cube) or 13. *Proved with two cited theorems:* modulo 10007 no summary of cube with fewer than 8,921 numbers is exact. *Measured:* 4,000,000 random lists of 40 items gave no repeat in any of the three, so the three values the system can hand over are not enough (95% bound). **maxmod is not a control:** 36 of 40 random pieces of 16 items, and 40 of 40 of 32, had forgotten their start; the piece's own value is then a full summary.

## Sentences to change
1. Title -> "Given a loop's text, a search over short formulas finds a joining rule for 18 of 22 textbook loops; 11 need no extra value, 7 need one. The frame 'cut, read, join' is supplied. One rule (is-sorted) holds only if no item is 0."
2. "It sees a loop only on lists of up to 6 items (8 for 0/1 lists)" -> "It searches on all lists of up to 6 items (8 for 0/1 lists). It also reads the loop's inner values and constants, and uses eight lists of 64 items to limit the size of companions."
3. "When waiting is free it keeps reading left to right; when waiting is dear it joins in pairs." -> "The pattern does not depend on the loop: all patterns that finish need n-1 joins and pairs have the fewest in a row, so pairs win at any price above zero. With free waiting all tie and the first in my list is printed."
4. "because it does not depend on the length" -> "because it is a true joining rule for these items (proved in the review; for 17 loops, for every item the loop allows)."
5. Balanced, add: "and neither may the left piece's own lowest depth."
6. Work, add: "if every piece is one item; with pieces of 64 items 1.01 to 1.68 times (median 1.02)."
7. "117 million to 1.2 billion per loop" -> "... for the 18 finds, up to 2.8 billion for a miss. For the 11 loops without companion, 0.6 to 3.0 million were enough (arm 1)."
8. "it pays back after ..." -> "counting waiting only, it pays back after 5,400 to 99,000 lists. If the extra work is charged at the same price, only 3 of 18 loops ever pay back with pieces of one item; with pieces of 64 items all 18 do, after 5,900 to 101,000 lists."
9. "Inventing companions is not the hard part here ... What carries the result is ..." -> "Blind companions reached 17 in this run, but 13 to 17 (mean 15.8) over 12 draws, so trying all companions does help. They are drawn from the companions already listed and filtered, so they still pay for the listing. No arm isolates the test 'do both pieces' values decide the whole?', and all four controls passed it."
10. "I have not proved ... For maxmod the statement was false as well" -> "Proved in the review for cube, sumsquared and quad (modulo 10007 up to 8 or 13 items; beyond that by cited theorems for cube, measured for the others). maxmod is not a control, because long pieces forget their start; three controls remain."
11. "... on lists this short a single one passed by accident" -> add: "That is not the whole cause: with pairs always searched, mss is still refused, because only the 120 smallest of 3,656 sufficient sets are tried. mss and max-block-1 have solutions inside the language; the limits of the search missed them."

## Not checked, and limits
The paper's own loop texts; whether mts-p and mps-p have a solution within 4 words; whether an earlier run of the 22 loops happened (no trace seen in the scratch folder). The 40 long lists are weak for some loops: min, max and 2nd-min give one and the same answer on all 40 (measured, same recipe). *My own breach:* several of my programs ran 11 to 30 seconds outside `heavy.sh`, some beside my queued replay; results are not affected.
