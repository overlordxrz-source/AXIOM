# X6 reuse · A remembered whole composition cut the search for the same structure 13–33-fold; remembered pieces, alone or combined, did not help — exact search, not learned mechanisms; not yet reviewed

[Protocol, stamped 23:04:44 GMT before the run](../preregistrations/X6_reuse.md) · [pilot, practice seeds](../../results/X6/reuse/PILOT_FORECAST.md) · [raw, seeds 6700–6719](../../results/X6/reuse/main/) (both processes exit 0, code hashes match the protocol) · [score](../../results/X6/reuse/main/score.json) from the frozen scorer, written before the run. 1,474 CPU s in all.

**System.** The X6 finder (exact search for an account of an order-48 table in a language of add, undo, two hidden groups and shifts) plus a memory of one 2 × 2 block pattern, copied from its own account of an earlier table: no symbols, no groups. Every other start uses the pattern. The acceptance rule is unchanged, so memory changes only cost. The primary comparison is *memory* against *random memory* (a random pattern of the same shape, same random numbers), paired by seed.

| source → target | seeds with a solved source | memory fewer tries than random memory | median ratio (memory / random) |
|---|---|---|---|
| Z2×Z24 → Z2×Z24 | 11 | **11** | **.077** |
| Dic12 → Dic12 | 18 | **17** | **.030** |
| D24 → D24 | 20 | 12 (8 ties) | .62 |
| D24 → random switch | 20 | 11 (8 ties) | .78 |
| D24 → Dic12 (shares the switch, not the shift) | 20 | 2 (12 ties) | 1.00 |
| Z2×Z24 → Dic12 (shares "a shift on one block", not its value) | 11 | 2 (6 ties) | 1.00 |
| composed: D24's switch + Z2×Z24's shift → Dic12 | 11 | 4 | 1.39 (worse) |
| Dic12 → D24 | 18 | 0 (18 ties) | 1.00 |
| D24 → clean; Z2×Z24 → clean | 20; 11 | 4; 0 | 1.00; 1.00 |

Medians of tries without memory (capped at 44,000): D24 169, switch 421, clean 101, Dic12 32,862, Z2×Z24 43,558 (most runs hit the cap). Z2×Z24 sources were solved in only 11 of 20 seeds and Dic12 in 18, so those rows have fewer seeds.

|Forecast|Prob.|Outcome|
|---|---|---|
|Q1 Z2×Z24 → Z2×Z24: ≥ 85% wins, ratio ≤ .2|.85|hit: 100%, .077|
|Q2 Dic12 → Dic12: same|.85|hit: 94%, .030|
|Q3 D24 → switch: ≥ 70% wins|.45|miss: 55%|
|Q4 D24 → Dic12: ≤ 40% wins (forecast of failure)|.70|hit: 10%|
|Q5 Z2×Z24 → Dic12: ≥ 70% wins, ratio ≤ .6 (partial transfer)|.45|miss: 18%, 1.00|
|Q6 composed → Dic12: ≤ 50% wins (forecast of failure)|.75|hit: 36%|
|Q7 clean with memory ≤ 3× none|.60|hit|
|Q8 source once + k targets cheaper than k without, k ≤ 2|.70|hit (Z2×Z24: 42,094 + 626k vs 43,558k; Dic12: 25,932 + 741k vs 32,862k)|

Brier .107.

**Decision as registered.** Q1 and Q2 are true: reusing a *whole* remembered composition works in this system. Q5 is false and Q6's forecast of failure is true: neither a shared piece nor a combination of two remembered pieces helped. **The claim is limited to whole patterns.**

## What it shows
* Once the system has found the structure of a hard table, the same structure on a new relabelling costs a few hundred tries instead of tens of thousands. The memory holds no symbols, only the block pattern of the account.
* A piece of a pattern does not transfer here. Sharing the switch (D24 → Dic12), or sharing "one shifted block" with the wrong shift value (Z2×Z24 → Dic12), gives no gain over a random pattern. Forcing the two pieces together made the search worse.
* On easy tables the memory costs a little: half the usual starts are replaced, so tries rise 2–3× on clean and D24, a fraction of a CPU second.

## What limits it
1. **We chose which memory each target received.** The system did not select among remembered patterns; nothing is claimed about selection.
2. **Same-pattern pairs are close to being told the answer.** The memory *is* the target's block pattern. The informative tests are the partial and composed pairs, and they failed.
3. **Q8 nearly restates Q1–Q2.** Source and no-memory costs come from the same distribution, so "pays for itself by k = 2" amounts to "memory cuts tries by more than half". No cost of keeping or searching a library is included.
4. **"None" is capped at 44,000 tries**, so ratios against no memory understate the gain on Z2×Z24. The primary comparison, against random memory, is paired and uses the same cap.
5. **Not learned mechanisms.** On this substrate the parts are exact arithmetic (X6 proper, Check 4). Memory-guided restarts are standard in search; no novelty is claimed.
6. Why pieces fail is not established. Two candidates: the remembered shift is a *value*, not the abstraction "some shift" (24 is needed, 46 was remembered); and votes under a wrong rule mislead the growth step.
