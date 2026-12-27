# What is a finder of links worth if it can be wrong? (27 December 2026, 16:31)
**Status: derived by the primary session. The formula for strangers equals the exact best policy (worked backwards over all 4,096 sets of readings, r = 2) in 50 of 50 cases ([program](../../../experiments/skip/hint.py), [log](../../../results/SKIP1/hint.txt)). ~~NOT REVIEWED.~~ [Reviewed](../../reviews/REVIEW_SKIP1.md) 16:52: **points 2 and 3 with the table established, for every r; point 1 narrowed, point 4 withdrawn, the row *judge* corrected.** The arithmetic is ordinary decision theory; only its use on this family is ours.**
**Question:** VC and HRLR together, in the owner's words of 16:23: can a useful relationship be found *and verified* for less than it saves? Nearest tried: [PARTNER_UNSURE](PARTNER_UNSURE.md), different now: the hint may be wrong, a wrong answer has a price, and rejected pairs are charged. World and letters are the ones there.

**Setting.** p = share of true partners among the pairs, the rest strangers. The finder says "partner" to a share h of the partners and to a share f of the strangers, at t readings per pair, asked about every pair. A wrong answer costs L readings, L above 4r + 2. The numbers are spread so widely that a reading which breaks no equation says nothing.

**1. If every answer must be right, a finder that can ~~err~~ call a stranger a partner is worth nothing here** (one that only misses partners is worth p·h·r - t)**.** Making sure costs 3r + 2 with a partner and 4r + 2 with a stranger, and 4r + 2 is what a stranger costs anyway. A failed check is free, so there is nothing for a doubtful hint to save.
**2. If errors have a price, there is an exact border.** With chance e that the "partner" is a stranger: trust costs 2r + 2 + e·L, making sure costs 3r + 2 + e·r. **Trust is better exactly if e·(L - r) < r.** Nothing in between is ever best.
**3. What the finder earns per pair:** **p·h·r - (1 - p)·f·(L - 2r) - t**, as long as trusting everybody blindly is not already best (and never less than -t: a hint not worth trusting is ignored). So it may mistake a stranger for a partner at most p·r / ((1 - p)(L - 2r)) times as often as it recognises a partner.

|r = 3, hint free, h = 1|half the pairs are partners|one in ten|one in fifty|
|---|---|---|---|
|a wrong answer costs 20 readings|f below .21|.024|.0044|
|50|.068|.0076|.0014|
|200|.015|.0017|.0003|

**4. Half partners** (r = 2, exact policies in the log): ~~they push the border down further, because nothing in the cheap plan shows them.~~ **Withdrawn: wrong for r = 3.** If either half may be shared, checking is dearer, and trusting stays best up to a *larger* share of false pairs from r = 3 on (.064 with strangers only, .080 with halves, L = 50); only if it is known *which* half does the border fall. At L = 50 with 1 in 100 of each false kind trusting is still best; with 5 in 100 of either half, full checking (4r + 1) is. A finder that says *which* half may be shared is worth more than one that says "related": then 3r + 1 readings are certain (3r + 2 if strangers are possible), instead of 4r + 1.

## The general bill of a link
Let a true link save s, checking it cost k when it is true and k' when it is false.
|job of the finder|earns per pair|needs|
|---|---|---|
|**sieve**: chooses what is checked|p·h·(s - k) - (1 - p)·f·k' - t, against checking all: p(s - k) - (1 - p)·k'|failed checks that cost something (k' above 0). It may err often|
|**judge**: replaces the check|p·h·k - (1 - p)·f·(damage - k') - t *(corrected: - k' was missing)*, on top of checking all|very few errors. It earns at most the price of the check|

**What it says about HRLR.** (a) ~~A finder that is right in .8 of the cases can be a good sieve and is useless as a judge, in the same world.~~ The same finder can be useful as a sieve and useless as a judge, or the reverse, depending on p, k' and the damage. "How good must it be" has no answer before its job is named. (b) A sieve has a job only where failed checks are dear or the list is long; that is the pattern already seen in X1 and SHELF1 (trying everything won where trying was cheap; ~~X1c~~ tested dear checks). (c) ~~Partial links are the dangerous ones, and *naming the shared part* is worth more than a higher score.~~ *Naming the shared part* saves r readings (r - 1 with strangers) against only knowing that some half may be shared; it was not compared with a better score.

**Limits.** One family; finder's errors independent of the numbers; one candidate per problem; readings counted, not thinking.
