# X6 reuse · Does a remembered composition make the next table cheaper, and do remembered pieces combine?

**Retrieval.** D003 and D005 stopped "reuse" because a direct method matched it once all costs were counted; X3b was not evidence for a library. The X6 [switch finder](../../results/X6/switch/READING.md) finds compositions of add, undo and shifts when its grammar is given; X6 proper's pilots showed that on this substrate learned parts are exact arithmetic, so this tests a **search system's memory**, not learned mechanisms ([design note](../../results/X6/proper/DESIGN.md)). [Pilot](../../results/X6/reuse/PILOT_FORECAST.md) on practice seeds 6690–6699 only.

**System** ([x6_reuse.c](../../experiments/x6_reuse.c), [driver](../../experiments/x6_reuse.py)). The frozen X6 finder plus a memory: one 2 × 2 block pattern (undo and shift per block; no symbols, no groups) copied from the system's own account of an earlier table. Every other start grows symbols by votes under the pattern's rules and fits groups to it; the other starts are the finder's usual ones. Search stops at the true account's length or after 44,000 tries (then scored 44,000 and unsolved). Acceptance is unchanged: memory changes cost only.

**Per seed s** (20 seeds, 6700–6719): solve D24, Z2×Z24 and Dic12 at relabelling s without memory (sources); then targets at relabelling s+1000 under: *none*; *memory* from each listed source, only if that source was solved; *random memory*, a random pattern of the same shape with the same random numbers otherwise (the paired control); *composed*: D24's undo pattern with Z2×Z24's shifts, re-aligned at random on each memory start.
Pairs: Z2×Z24 → Z2×Z24, Dic12 → Dic12, D24 → D24, D24 → switch, D24 → Dic12, Z2×Z24 → Dic12, Dic12 → D24, D24 → clean, Z2×Z24 → clean.

**Primary comparison: memory against random memory, paired by seed.** "Wins" = strictly fewer tries; ties count as not wins. Ratio = memory tries / random-memory tries.

**Forecasts**
* Q1 (.85) Z2×Z24 → Z2×Z24: wins in ≥ 85% of seeds with a solved source, median ratio ≤ .2.
* Q2 (.85) Dic12 → Dic12: same criteria.
* Q3 (.45) D24 → switch: wins in ≥ 70% of seeds.
* Q4 (.70) D24 → Dic12 (no shared shift): wins in ≤ 40% of seeds. A forecast of failure.
* Q5 (.45) Z2×Z24 → Dic12 (partial: a shift on one block is shared, its value is not): wins in ≥ 70% of seeds with a solved source and median ratio ≤ .6.
* Q6 (.75) composed → Dic12: wins over random memory in ≤ 50% of seeds. A forecast of failure.
* Q7 (.60) harm: on clean, the median tries with D24's and with Z2×Z24's memory are each ≤ 3× *none*.
* Q8 (.70) full cost: with medians, solving the source once plus k targets with memory costs fewer tries than k targets without memory already at k ≤ 2, for both Z2×Z24 and Dic12.

**Decision, fixed now.**
* Q1 and Q2 both false: a remembered composition does not cut search here; the memory mechanism is dropped.
* Q1 or Q2 true: reuse of a *whole* remembered composition works in this system. Then Q4, Q5 and Q6 decide the claim about *pieces*: Q5 true is partial transfer of one shared piece; Q6 false (composed wins) is composition of remembered pieces. If both Q5 and Q6 fail, the claim is limited to whole patterns.
* Q8 states whether the memory pays for itself; without it no saving is claimed.
* Not claimed in any case: learned mechanisms (the parts are arithmetic here), novelty (memory-guided restarts are standard in search), or anything beyond order-48 tables.

**Run.** `python -m experiments.x6_reuse results/X6/reuse/main/runI.jsonl SEEDS` for I = 0, 1 on alternate seeds, two processes. Raw output committed before scoring with the frozen [scorer](../../results/X6/reuse/score.py). Then one independent review.

**Code, sha256, frozen before the run:**
```
a47fadd22b09a3ff45104c699091461b07893e4d43a00b162f6fb24e9a568331  experiments/x6_reuse.c
dffe5992d7bb9d248b4763bffa0f2c518f2b7bec6a0d20c1cc1982250ad4e6c0  experiments/x6_reuse.py
4efefd51c126a0cac40d49ee044e132fb937c0cd943599854f78d3187d6dc047  experiments/x6_switch.py
8d32be260a5faab189dc2607b344a4638cbb499470e66f9ef6692ce855058e10  experiments/x6_switch.c
1feb8112337458e4aa6cab74284acdd3aa680185c8731e778323fbeb41a67e78  experiments/x6_count.py
e89d681fb3b52beabaea3c7ceb7f1bf952d8d3449132a77537a1c591aa9c837f  experiments/x2_groups.py
752e1d20eb1618a7c7b863ed69ebbe67632a57ce271d1537a8220b81dc49f629  experiments/x2_run.py
8d2852552cbb5369a35a6fbe146d2da99669786752543d532501f49ef424415e  results/X6/reuse/score.py
```
