# PROPOSE2: a simple rule level with the learner
31 December 2026, a fresh agent; practice worlds only, mended drawers. Rules: [simple3.py](../../../experiments/PROPOSE2/rules/simple3.py). All 247 trials: [tried3.log](tried3.log). Chosen on seeds 0-59; the three rules were fixed before any rule of this hunt was run on 60-119.

**The common idea.** Always take the term with the highest *success x still open / work left*.
- *Success:* (hits + 1) / (tries + 2) of its group so far.
- *Still open:* the terms that contain an instance of it and are not yet known equal to an earlier one.
- *Work left:* what working out the term and its parts in full still costs.

**The sign.** A three-letter term waits until some other term is known to agree with it whenever two letters are put equal. Without that agreement no law is possible once the shorter laws are known.

1. **Plain:** the group is the operations-and-brackets. Three-letter terms of three operations come last.
2. **Plain + dry spell:** one-letter terms of three operations go first while the last 20 tries of three operations gave at most 2 hits. Three-letter ones may come at a fifth of their score once their partner lies in a drawer.
3. **Halves, operations, drawers + dry spell:** as 2, but success = root of (success of its operations x of its left half x of its right half x (1 + drawers that agree with it once y = x)).

| summed bill | of S, 0-59 | of S, 60-119 | of the learner T, 0-119 |
|---|---|---|---|
| 1 | .826 [.76, .89] | .807 [.74, .87] | 1.060 [1.03, 1.10] |
| 2 | .803 [.74, .86] | .778 [.71, .84] | 1.027 [1.00, 1.06] |
| 3 | **.772** [.71, .83] | **.757** [.69, .82] | **.993** [.96, 1.02] |
| T | .780 | .760 | 1 |

Two other shuffles of ties change nothing beyond .008. In the typical world T is still 2% cheaper than rule 3, which is cheaper in 50 of 120.

**What counted (0-59).** Without the sign, success x reach / work costs 1.40; with it 1.09; with "still open" instead of all terms about .91; with three-letter terms of three operations last .85; the rest of the way is the finer success, the drawers that agree, and the dry spell (2-3% each).

**What did not matter.** Which groups the success is counted over, powers, priors: nearly all .79-.83. The choice among those is partly luck.

**What hurt.** Every term must show a sign (1.63-2.08); asking for a partner in a drawer already at two operations (1.08); dropping lengths without counting what a law explains (1.95); squared success (1.02); three-letter terms of three operations during a dry spell (.94-1.05).

**Why `tiered` is not S.** S also counts terms it only passes over as failed tries. Leaving out the renamings among them costs 1.5% (0-119). Terms already known equal are counted too; that part I did not test, so the 9% is not fully explained.

**Limits.** Rule 3 is at the edge of "simple": three constants (20, 2, a fifth), plus the root and the usual (1, 2). Its form came from looking at the learner's logs and at which traits foretell a hit on seeds 0-59. T's setting was itself picked on 0-119. Level on practice worlds is not yet level on unopened ones.
