# Independent review request

Claim. With the exact all-start probability oracle and known labels in [VOLTAGE](../../research/foundations/H1/VOLTAGE.md), the recoverability and reciprocal-network criteria coincide. Query count n in deterministic worst case, fixed simple panels with t corruptions require n(t+1) if feasible.

| Step | File or replay | Expected |
|---|---|---|
| Source | python3 -B scripts/recall.py papers "random walks" "resistor networks" | local index then untrusted leads, physics/0405135 cue at 4 |
| Proof | research/foundations/H1/VOLTAGE.md | inspect argument independently |
| Enumeration | python3 -B experiments/VOLTAGE/check.py | reproduce results/VOLTAGE/first.log, no files written |
| Search integration | python3 -B scripts/recall.py selftest | 47 passed |

Assume exact vectors, finite irreducible jump matrix, matching voltages for all pairs with fixed labels, symmetric nonnegative edge conductances and connected support. The previously retrieved paper supplies only motivation. No literature priority claim.

Attack especially restriction modulo constants for asymmetric support, stationarity, local dimension and positivity, necessity for yes/no, adaptivity, edge vs vertex cuts under errors and the t=0 and n=3 extremes. Check which criteria require a fixed panel. Recompute at least one key count independently. Observe lead separation and a wrong input. Record output lines and scope, and for flaws give the failing step and concrete claimed vs actual values.

Added after the first replay. Re-run python3 -B experiments/VOLTAGE/application.py and compare with guarded.log (supersedes application.log for the new distance guard). The combined keyword option in recall.py was added after the initial two-channel check. Verify the social interpretation only under the stated fixed-weight exact equilibrium premise.
