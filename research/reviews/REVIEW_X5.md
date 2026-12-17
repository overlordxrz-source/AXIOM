# Independent review · X5

**Verdict: every registered number and forecast score reproduces, and the composition result is established with caveats. The rejection result holds for the two distant false laws tested and does not extend to near misses: in an exploratory test the registered procedure accepted a false table differing from x+y in 8 of 2,304 cells, with two of four bodies, although two of those cells were among the given entries and an exact check refuses the table from them. The stated ceiling for Z2×Z24, "near .5", is wrong; it is at least .75.**

Reviewer: fresh agent, no share in the work. No existing file changed, no network, one training job at a time (117 search tries, about 23 minutes of compute). All reviewer training and constructions are **exploratory**; forecasts were written first, and the wrong ones are listed below.

## Verdict per claim

|Claim|Verdict|
|---|---|
|Order of events, stamps, hashes, numbers, 7 of 8 forecasts, no kill|**Established**|
|x−y and −(x+y) solved in 26 of 32 cases|**Established** as a count of body × relabelling cases on **four** distinct tables. As a rate, **with caveats**: 11 of 16 on two new relabellings of x−y|
|"Two separately learned parts were combined to solve laws neither was trained on"|**Established with caveats**: adder plus undo at the supplied place *is* x−y by definition. What was learned on the target is the 48 symbols|
|*Undo* beats *half* with free symbols (H5)|**Established with caveats**: see question 3|
|Every accepted answer found the true correspondence|**Established** for all 59 tries and for 18 of 18 accepted tries on my new clean x−y tables. **Not established as a general meaning of acceptance** ("So acceptance meant the mapping was right"): one accepted near-miss answer puts two symbols on the same position|
|None of 32 false cases accepted|**Established** for D24 and Z2×Z24 (four tables, eight bodies). Not established for near misses: one was accepted (exploratory, chosen to find the edge)|
|"Acceptance was clear-cut", nothing between .528 and .993|**Established** for the registered tries; **does not generalise**|
|Z2×Z24 ceiling near .5 (report), caps at 50% (protocol)|**Refuted** as the limit for this system (50% is the cap only if the Z2 part is ignored); "shares a true half" is vague rather than wrong|
|No control accepted; no *half* accepted|**Established**; the second is algebra|

## Errors found

1. **research/experiment_reports/X5.md:48 (and the table row at :13); same error in research/preregistrations/X5.md:7 ("caps at 50%").** Write Z2×Z24 as pairs (i, j) with i in Z2, j in Z24, and give the pair wheel position 2j+i. No two symbols share a position, and x+y is then right on **exactly 75%** of cells: only the block where both i are 1 fails. Through the eight real bodies, with no training, this gives validation .720–.762. D24 has a map at **52.1%** (bodies .489–.521), against a best found of .186. So .528 is not "at the ceiling": the search missed much better partial answers on both false tables. The signed protocol cannot be edited, so the report must carry the correction. Rejection still follows, since the best maps I know are below .95; I did not prove that 75% and 52.1% are maximal (swap search from them found nothing better, but from random starts it did not even reach them).
2. **X5.md:1, title.** "26 of 32 tables" and "32 false ones": there are 4 distinct true tables here and 4 distinct false ones, each met by eight bodies.
3. **X5.md:37** leaves out the no-relation figure. On x−y with free symbols, same selection: nothing .036, *half* .433, *undo* .850. On −(x+y): .136, .408, .809. A wrong but fixed change gets roughly half of the gain. Pilot 2 says this; the report does not.
4. **X5.md:27**, p = 1/12,870 treats the two arms as independent groups, but the same eight bodies are in both. The matching paired sign-flip test gives **1/256 = .0039**, the smallest possible for eight bodies. H5 still passes its .01 line. The registered p was computed as registered; this is a caveat, not a scoring error.
5. **X5.md:37**, "never passes once they must be wheel positions", and H3's first half are forced: x+y+½ is symmetric in x and y, x−y is not; for −(x+y) my swap search found no map above 11%. The report says so only at :45.

## What I checked, by packet question

**1. Order and numbers.** Both receipts say 15:14:54 GMT, match the protocol's hash 9178a6db… and verify against a local root bundle. run0.jsonl was born at 10:14:55 local (15:14:55 GMT), one second later by file times, so the order rests on whole-second clocks. All ten code hashes match and the code is unchanged since. No body was dropped. My own forward pass, tables and splits reproduce all 1,008 fits: 949 exactly, and 59 off by one or more tied entries (largest accuracy difference .0036). The differences occur where two answers tie (margin under .0004 on logits near 870); using torch's attention, 0 differ. Scorer picks, 42 acceptances, minimum .99287, 35 exact on scored entries (32 exact on all 2,304), Brier .0427 and step counts all agree.

**2. Leaks.** None found by reading the code. Scored entries are computed and logged but never used for training, checkpoint, try or acceptance. Reusing validation for all three choices does no visible harm: accepted scored accuracy is at least .9929. The preflight on registered targets stored accuracies in its log (20-step runs, other bodies); "not read" cannot be checked. The other preflight file used different targets.

**3. Is the composition fair?** With symbols placed by hand and no target training, adder plus *undo* answers x−y at .980–1.000 for all eight bodies, the same as x+y; untrained bodies give .021 and midpoint bodies .001. So the laws are available in the frozen parts before any target is seen. The relation was trained on 4,096 exact pairs (u, −u) that we supplied. The body alone cannot do it: best free validation on x−y is .081 with no relation and .098 at the wrong place (polished .065 at most). *Half* is a decoy that can compete only while symbols are free. After snapping, the best *half* map my swap search found fits about 11% of cells; the same search, started from a damaged true answer, recovers *undo* at 100%, though from random starts it reaches only 50%.

**4. Correspondence.** My test is stricter than half a step: round to the 48 positions, require all different, and require the law on all 2,304 cells. Accepted tries pass 59 of 59, rejected 0 of 85, accepted ones read under a random renaming 0 of 59. Allowed offsets are 0 for x+y and x−y, and 0, 16, 32 for −(x+y); exactly these occur. Worst placement error .324 step. Of the 85 rejected tries, 28 are near-perfect maps onto a *smaller* wheel (two or more symbols per position), so many "search failures" are true but coarser correspondences.

**5. Near misses.** Saved bodies, new relabelling 7701, right place, three starts. Altered tables swap entries in 2×2 blocks, so every row and column still has each symbol once. Each is confirmed not to be a group table under any renaming, hence "false" by the protocol's own definition.

|Table|Cells altered|Bodies accepting|Best polished validation|
|---|---|---|---|
|x+y, clean (positive control)|0|3 of 4|1.000|
|x+y, 2 swaps|8 (0.35%)|**2 of 4**|**.990**, .977|
|x+y, 5 swaps|20 (0.87%)|0 of 4|.932|
|x+y, 12 swaps|48 (2.1%)|0 of 2|.909|
|x+y, 18 swaps|72 (3.1%)|0 of 2|.733|
|x−y, 18 swaps|72 (3.1%)|0 of 2|.801|
|x+y, 40 swaps|160 (6.9%)|0 of 2|.606|
|Z3⋊Z16, another group of order 48, all nine tries|–|0 of 1|.349|

* **The falsehood was visible in the given entries.** With 2 swaps, 2 of the 8 altered cells are among the entries used for fitting and none is in validation. Elimination on the same 921 entries finds that no candidate law fits, for every altered table above. The acceptance rule looks only at validation, so it never sees those contradictions. Requiring the accepted answer to agree with *all* given entries would refuse this table; I did not test what that would cost on true tables.
* **What was accepted.** Body 5504's accepted answer is the exact renaming of the *unaltered* x+y: right about the nearby law, wrong about this table. Body 5501's has one symbol out of place, sharing a position with another.
* **The bar itself passes more than the search finds.** Given the true symbols, all eight bodies would be accepted at 12 and 18 swaps (validation .958–1.000). So those rejections come from a fragile search, not from detecting falsehood. At 40 swaps the bar does reject (.893–.912).
* **The same fragility is a new limit on the positive claim.** Altering 0.9% of cells stopped acceptance for three bodies that solved the clean table from the same starts. A likely cause, not tested, is that a wrong given entry carries a very large loss.
* These tables fill the gap: 13 tries polished to between .60 and .95, and the accepted false ones sit at .967, .977 and .990. On my clean x−y tables no try below .5 free was rescued, which agrees with X5.md:49; on a false table one went from .27 to .909, still rejected.

**6. Is 81% strong?** Fresh relabellings 7701 and 7702 of x−y, all eight bodies, right place, three starts: 5 of 8 and 6 of 8 accepted, **11 of 16 (69%)**; with the registered 13 of 16, 24 of 32 (75%). Single tries: 18 of 48. Body 5506 failed on both. The 81% depends on best of three; at the right place one try works 48% (x−y) and 33% (−(x+y)) of the time.

**Missing baseline, now run.** The laws are linear, so ordinary elimination mod 16 and mod 3, given the same three candidate laws and no training, solves all six true tables exactly from the same given entries in under .05 s. It also solves them from 90 of the 921 entries, and 5 of 6 from 70, and returns nothing on D24, Z2×Z24 and the isotope. It needs error-free entries. Limit 9 mentions such a solver without giving its result here.

**7. Title.** Not fair as it stands: "tables" should be "cases", and "false ones" needs its scope.

## Required wording changes

1. Title, for example: "A frozen adder plus a separately learned 'undo', joined at places we supplied, solved 26 of 32 cases (eight bodies, four tables) of x−y and −(x+y), and accepted neither of two distant false laws; a near-miss false table was accepted in review."
2. Line 48 (row :13 to match): replace "ceiling near .5" with "at least .75 is possible on the wheel; the search reached .528". Add that D24 allows at least .52 and the search reached .186. Mark the protocol's "caps at 50%" as wrong, on the record.
3. Line 38: limit "acceptance meant the mapping was right" to the registered tables. Line 39: add "on these tables".
4. Line 45: add that the 95% bar accepts tables up to about 5% away from a true law, by design, that one 0.35% away was accepted in review, and that the rule ignores contradictions among the fitted entries.
5. Line 37: add the no-relation figures (.036, .136), say that a wrong fixed change gets about half of the gain, and that the composition is exact by construction, so only finding the symbols was open.
6. Line 27: add the paired p, 1/256.
7. Line 50: add 11 of 16 on two new relabellings. New limit: a few wrong given entries break the search. Line 51: add the elimination baseline.

## My forecasts

Right: the bar passes 12 and 18 swaps with true symbols and fails 40; 2 swaps accepted (.7); 40 swaps and Z3⋊Z16 rejected; 10–15 of 16 fresh cases (11); clean x+y at least 3 of 4; accepted fresh tries all exact. **Wrong:** acceptance at 12 and 18 swaps (.9 given); 40 swaps would reach about .91 (it reached .606). I changed 23 swaps to 18 before training because 23 fell one validation entry over the bar. The 2- and 5-swap tables were added *after* seeing the larger ones rejected, so they were chosen to find the edge; they show that a false accept exists, not how often it happens.

## Not checked

Retraining of source bodies (the author's recount did this; I used the saved ones). Near misses with all nine tries: extra tries could only add acceptances. Other sizes, recipes or groups beyond the three above. A fairer decoy that stays possible after snapping. Why errors break the search. Whether 75% and 52.1% are the true maxima.

## Raw scratch files

Directory: /private/tmp/claude-501/s/757690537273/scratchpad/x5rev.4iN2

* Code: lib.py, recount.py, mism.py, ceiling.py, extra.py, exact.py, groups.py, gate.py, seen.py, fix.py (edits to this file), near.py, near2.py, read.py, env.sh
* Output: recount.out, mism.out, ceiling.out, extra.out, exact.out, groups.out, gate.out, seen.out, plan_first.out, plan.out, plan2.out, near.jsonl, near2.jsonl (every try, with positions), near.stdout, near2.stdout (both empty), read1.out, read2.out, PREDICTIONS.md; n2/near.jsonl is a copy of near2.jsonl; tsa.LAV8/ is empty
