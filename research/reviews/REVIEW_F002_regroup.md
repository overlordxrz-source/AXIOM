# F002 post-hoc regrouping review

**Established as stated.** All 40 original losses disappear under permitted regrouping in this finite scan.

## Replay

1. PASS · Ran .venv/bin/python with runpy.run_module('experiments.f002_regroup',run_name='__main__') redirected to scratch/review_f002_regroup/run.jsonl. Byte comparison to results/F002/regroup.jsonl passed. Exact replay followed by independent counts (n, parses, repaired losses) below. Combined run 2.48 s, RSS 19,070,976 bytes, zero warnings/errors, no overruns. Prediction .95 hit.

```
{"n": 1, "total": 1, "gaps": 0, "repaired": 0}
{"n": 2, "total": 2, "gaps": 0, "repaired": 0}
{"n": 3, "total": 8, "gaps": 0, "repaired": 0}
{"n": 4, "total": 40, "gaps": 0, "repaired": 0}
{"n": 5, "total": 224, "gaps": 0, "repaired": 0}
{"n": 6, "total": 1344, "gaps": 40, "repaired": 40}

1 1 0
2 2 0
3 8 0
4 40 0
5 224 0
6 1344 40
```

2. PASS · Witness. In 64 worlds, singleton first takes 64 probes, then pair takes 32+16 and triple takes 24+12+6, giving 154. Original right first costs 64+32+16+8 then 28+14, giving 162. Left first takes 64+32 then 48+24+12+6, giving 186. Within the right child doing the triple first costs 7/4+7/8 versus 15/8 for singleton first.

## Attacks

1. PASS · Syntax legality. Independently represented each leaf by its index and each internal node by the sorted multiset of child codes, splicing only children with identical gates. Checked equality before and after regroup for every parse. Changing AND to OR failed equality as intended.
2. PASS · Optimality accounting. For adjacent children i,j with expected costs c and decisive probabilities p, i first is cheaper iff c_i p_j < c_j p_i. Later reach probabilities do not depend on order by independence. Thus sorted c/p minimizes costs, recursively, both for the original binary nodes and for flattened blocks. All p are positive here. I sorted by exact fractions from explicit truth and probe arrays on 64 worlds (unused bits repeat smaller instances), then simulated short-circuit evaluation. For each n the first 2^n worlds give the totals. Every flattened total equaled both regroup's cost and the assumed F002 optimum on the independently generated target.
3. PASS · Coverage. Independent postfix enumeration chose n−1 gate positions among 2n−1 tokens and all gate strings, rejected stack underflow, assigned labels in leaf order. Unique postfix encoding covers each parse once. Original binary simulation counted precisely 40 strict losses.
4. PASS · Preserved truth. Canonical equality preserves every labeled assignment by commutativity and associativity. The replay also tested complete truth masks and the witness root mutation.
5. PASS · Scope. Counts are of original ordered parses. Regrouped outputs can change leaf order. The computation assumes independent fair bits, unit costs and the base F002 unrestricted DP. It does not settle larger trees, general priors or a general depth-first theorem.
