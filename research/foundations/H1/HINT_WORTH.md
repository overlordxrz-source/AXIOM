# What is a finder of links worth if it can be wrong? (27 December 2026, 16:31)
**Status: derived by the primary session. The formula for strangers equals the exact best policy (worked backwards over all 4,096 sets of readings, r = 2) in 50 of 50 cases ([program](../../../experiments/skip/hint.py), [log](../../../results/SKIP1/hint.txt)). NOT REVIEWED. The arithmetic is ordinary decision theory; only its use on this family is ours.**
**Question:** VC and HRLR together, in the owner's words of 16:23: can a useful relationship be found *and verified* for less than it saves? Nearest tried: [PARTNER_UNSURE](PARTNER_UNSURE.md), different now: the hint may be wrong, a wrong answer has a price, and rejected pairs are charged. World and letters are the ones there.

**Setting.** p = share of true partners among the pairs, the rest strangers. The finder says "partner" to a share h of the partners and to a share f of the strangers, at t readings per pair, asked about every pair. A wrong answer costs L readings, L above 4r + 2. The numbers are spread so widely that a reading which breaks no equation says nothing.

**1. If every answer must be right, a finder that can err is worth nothing here.** Making sure costs 3r + 2 with a partner and 4r + 2 with a stranger, and 4r + 2 is what a stranger costs anyway. A failed check is free, so there is nothing for a doubtful hint to save.
**2. If errors have a price, there is an exact border.** With chance e that the "partner" is a stranger: trust costs 2r + 2 + e·L, making sure costs 3r + 2 + e·r. **Trust is better exactly if e·(L - r) < r.** Nothing in between is ever best.
**3. What the finder earns per pair:** **p·h·r - (1 - p)·f·(L - 2r) - t**, as long as trusting everybody blindly is not already best. So it may mistake a stranger for a partner at most p·r / ((1 - p)(L - 2r)) times as often as it recognises a partner.

|r = 3, hint free, h = 1|half the pairs are partners|one in ten|one in fifty|
|---|---|---|---|
|a wrong answer costs 20 readings|f below .21|.024|.0044|
|50|.068|.0076|.0014|
|200|.015|.0017|.0003|

**4. Half partners** (r = 2, exact policies in the log): they push the border down further, because nothing in the cheap plan shows them. At L = 50 with 1 in 100 of each false kind trusting is still best; with 5 in 100 of either half, full checking (4r + 1) is. A finder that says *which* half may be shared is worth more than one that says "related": then 3r + 1 readings are certain, instead of 4r + 1.

## The general bill of a link
Let a true link save s, checking it cost k when it is true and k' when it is false.
|job of the finder|earns per pair|needs|
|---|---|---|
|**sieve**: chooses what is checked|p·h·(s - k) - (1 - p)·f·k' - t, against checking all: p(s - k) - (1 - p)·k'|failed checks that cost something (k' above 0). It may err often|
|**judge**: replaces the check|p·h·k - (1 - p)·f·(damage) - t, on top of checking all|very few errors. It earns at most the price of the check|

**What it says about HRLR.** (a) A finder that is right in .8 of the cases can be a good sieve and is useless as a judge, in the same world. "How good must it be" has no answer before its job is named. (b) A sieve has a job only where failed checks are dear or the list is long; that is the pattern already seen in X1, X1c and SHELF1 (trying everything won where trying was cheap). (c) Partial links are the dangerous ones, and *naming the shared part* is worth more than a higher score.

**Limits.** One family; finder's errors independent of the numbers; one candidate per problem; readings counted, not thinking.
