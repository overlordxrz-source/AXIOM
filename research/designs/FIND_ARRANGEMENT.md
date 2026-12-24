# Can a system gain by finding its own arrangement? Count on paper (25 December 2026)
**Question.** A network has learned to join two parts. Trained on up to 4 symbols, it is right at 64 if the order of joining is given ([reading](../../results/DING2/depth/READING.md)). What could a system win by finding an order itself, against a fixed left-to-right reader?

|for n symbols|left to right|in pairs|gain|
|---|---|---|---|
|joins in all (work)|n - 1|n - 1|**none**|
|joins in a row (waiting, with enough machines side by side)|n - 1 = 63|log2 n, rounded up = 6|10 times at n = 64|
|right answers|.98 to 1.00|.98 to 1.00 after long training, much worse after short|none; left to right is the safer choice|

**The finding itself is one small check.** Every order gives the same answer exactly if the join is associative: (ab)c = a(bc). Whoever knows that needs no search over orders, since the shortest one follows by counting. The check costs 4 joins per triple and no labelled answer. If a share d of triples breaks the law, k triples miss it with chance (1 - d)^k: for subtraction modulo 60, d = 58/60, one or two triples do; for d = .01 it takes about 300 triples (chance .05), or 1,200 joins.

**Verdict.**
- *In total work a finder can never win here.* Proved by the count: every order has n - 1 joins.
- *In waiting time it can win*, after a cheap check. But that is a known technique (parallel folding of associative operations), and we would supply both the law to test and the reason to test it.
- **So nothing is built.** Condition for this item was a count that shows a win over the fixed reader at full cost.

**Where work itself could fall** (not examined): repeated stretches joined once and reused. The strong rivals are ordinary compression with a memory of earlier joins. Item for the library line, not a new one.

**Also dropped on paper: "start in the smallest block" as something general that survives a wipe.** Block 3 learned best on A5 (12 of 12, against 7 and 3). Carried to a new group, the rule needs that group's blocks, and these are computed from its full table, which is the answer to be learned. *General requirement for the wipe test: what survives may not need the new problem's solution.* What does survive honestly is the training recipe (step size, decay), and that is ordinary tuning, to be named as the rival.
