# X6 reuse · A remembered whole composition cut the search for the same structure 13–33-fold; a remembered piece with the wrong shift value did not help, alone or with the right switch; composing two correct pieces was not tested — exact search, not learned mechanisms; [reviewed with caveats](../reviews/REVIEW_X6_reuse.md)

[Protocol, stamped 23:04:44 GMT before the run](../preregistrations/X6_reuse.md) · [pilot, practice seeds](../../results/X6/reuse/PILOT_FORECAST.md) · [raw, seeds 6700–6719](../../results/X6/reuse/main/) (both processes exit 0, code hashes match the protocol) · [score](../../results/X6/reuse/main/score.json) from the frozen scorer, written before the run. 1,474 CPU s in all.

**System.** The X6 finder (exact search for an account of an order-48 table in a language of add, undo, two hidden groups and shifts) plus a memory of one 2 × 2 block pattern, copied from its own account of an earlier table: no symbols, no groups. Every other start uses the pattern. The acceptance rule is unchanged, so memory changes only cost. The primary comparison is *memory* against *random memory* (a random pattern of the same shape, same random numbers, except the composed arm, which draws extra random numbers and is not paired), paired by seed.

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

Medians of tries without memory (capped at 44,000): D24 169, switch 421, clean 101, Dic12 32,862, Z2×Z24 43,558 (half the runs, 10 of 20, hit the cap). Z2×Z24 sources were solved in only 11 of 20 seeds and Dic12 in 18, so those rows have fewer seeds.

|Forecast|Prob.|Outcome|
|---|---|---|
|Q1 Z2×Z24 → Z2×Z24: ≥ 85% wins, ratio ≤ .2|.85|hit: 100%, .077|
|Q2 Dic12 → Dic12: same|.85|hit: 94%, .030|
|Q3 D24 → switch: ≥ 70% wins|.45|miss: 55%|
|Q4 D24 → Dic12: ≤ 40% wins (forecast of failure)|.70|hit: 10%|
|Q5 Z2×Z24 → Dic12: ≥ 70% wins, ratio ≤ .6 (partial transfer)|.45|miss: 18%, 1.00|
|Q6 composed → Dic12: ≤ 50% wins (forecast of failure)|.75|hit: 36%|
|Q7 clean with memory ≤ 3× none|.60|hit|
|Q8 source once + k targets cheaper than k without, k ≤ 2|.70|hit by medians (Z2×Z24: 42,094 + 626k vs 43,558k; Dic12: 25,932 + 741k vs 32,862k). With means and the full cost of failed sources charged, Z2×Z24 does not break even by k = 2 (77,000 vs 72,300)|

Brier .107.

**Decision as registered.** Q1 and Q2 are true: reusing a *whole* remembered composition works in this system. Q5 is false and Q6's forecast of failure is true. **The positive claim is limited to whole patterns.** The negative is confounded (review C2): the only shift piece offered could not have the right value.

## What it shows
* Once the system has found the structure of a hard table, the same structure on a new relabelling costs a few hundred tries instead of tens of thousands. The memory holds no symbols, only the block pattern of the account.
* A shift remembered from Z2×Z24 (all solved values are 2 × odd) cannot equal Dic12's 24 under any relabelling, and it gave no gain (2 of 11; the pilot had 4 of 7, ratio .59). Sharing the switch alone (D24 → Dic12) gave none either. Combining the right switch with that wrong shift was not better (4 of 11, median ratio 1.39; not paired by random numbers).
* On easy tables the memory costs a little: half the usual starts are replaced, so tries rise 2–3× on clean (218 and 277 vs 101) and with a foreign or random pattern on D24 (525 and 511 vs 169), a fraction of a CPU second. With its own memory, D24 falls slightly (136 vs 169).

## What limits it
1. **We chose which memory each target received.** The system did not select among remembered patterns; nothing is claimed about selection.
2. **Same-pattern pairs are close to being told the answer.** The memory *is* the target's block pattern. The informative tests are the partial and composed pairs, and they failed.
3. **Q8 nearly restates Q1–Q2.** Source and no-memory costs come from the same distribution, so "pays for itself by k = 2" amounts to "memory cuts tries by more than half". No cost of keeping or searching a library is included.
4. **"None" is capped at 44,000 tries**, so ratios against no memory understate the gain on Z2×Z24. The primary comparison, against random memory, is paired and uses the same cap.
5. **Not learned mechanisms.** On this substrate the parts are exact arithmetic (X6 proper, Check 4). Memory-guided restarts are standard in search; no novelty is claimed.
6. Why pieces fail: the leading explanation is by construction. No Z2×Z24 shift (class 2 × odd) can be rescaled to 24, so the partial and composed arms supplied a wrong value; the system remembers a *value*, not the abstraction "some shift". Composing two *correct* pieces was not tested.
7. Source seeds 6700–6709 are the X6 switch counted tables, so which sources were solved was known before registration for half the seeds (targets 7700–7719 are fresh). Random memory is a junk pattern; the wrong-but-valid controls are the cross pairs.
8. The pilot and the main run disagree on partial transfer (4 of 7 vs 2 of 11), so the negative is not robust either way.

## Corrections after independent review (2026-12-17, [review](../reviews/REVIEW_X6_reuse.md): established with caveats)

Withdrawn wording, verbatim:

|Where|Withdrawn|Why|
|---|---|---|
|Title|"remembered pieces, alone or combined, did not help"|The only shift piece was in a value class that cannot equal 24; no two correct pieces were composed|
|What it shows|"A piece of a pattern does not transfer here."|Same; pilot 4/7 vs main 2/11|
|What it shows|"Forcing the two pieces together made the search worse."|Composed arm not paired by random numbers; 4 of 11, ratio 1.39 is "not better"|
|What it shows|"so tries rise 2–3× on clean and D24"|False for D24 with its own memory (136 vs 169)|
|Medians|"(most runs hit the cap)"|10 of 20|
|Limit 6|"(24 is needed, 46 was remembered)"|Remembered values were 2, 6, 10, 18, 26, 30, 38, 46, all 2 × odd|
|Q8|"hit" without qualification|Holds by medians only|

The registered scores (6/8, Brier .107) are unchanged. Open test for caveat C2: compose two correct pieces, or offer a shift of the right class.
