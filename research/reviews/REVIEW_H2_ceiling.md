# Independent review · H2 ceiling

Reviewer shared no context with the author. Own posterior, own scoring, own rivals; only the episode generator, the law sampler and (where stated) the repo's mixture were imported. "Win" is the registered rule: mean ≥ .01 and lower 95% bound > 0.

**Summary.** The computation is correct and replays exactly. The registered verdicts stand. Three readings must change: the sparse result needs only two learned numbers, the "shape, not range" story does not generalise, and "broad 16 reaches the ceiling" depends on laws staying near the judge's 1.5 limit.

## Verdicts

|Claim|Verdict|
|---|---|
|Order, stamps, hashes, numbers, C1–C9 outcomes, Brier|**Established**|
|*Told* is the exact ceiling (one deletion, immediate gain, law known)|**Established**|
|Room above *fixed* on every law (C1)|**Established**, also on 320 fresh laws|
|C2, *broad* without memory wins on ≥ 9|**Hit stands, not robust**: 4 of 20 fresh law seeds|
|C4, remembered evidence beats *fixed*|**Established with caveats**: 17 of 20 fresh seeds, but very large losses on laws with a magnitude above 2|
|C6, *scale 16* beats *fixed*|**Established with caveats**: 18 of 20 seeds; only 34 of 80 fresh sparse laws|
|C7 false: shape not shown better in general|**Established for *broad***, 2 of 20 seeds reach 9. **Not for shape learning as such**: a free-shape rule reaches 9 in 15 of 20|
|C9, "learning the law may be claimed for sparse laws"|Numbers **established** (80 of 80 fresh). Reading **established with caveats**: two numbers, size and count of filled slots, are enough|
|Post hoc "shape, not range"|**Established with caveats on those three laws; refuted as a general account**|
|"Experience fixed which law, not what kind"|**Not established** in general; true of *broad* by construction|

## Errors and misleading passages

In `research/experiment_reports/H2_ceiling.md`:
1. **Lines 34 and 1.** "Learning the law" for sparse laws: see test B. The rival that also learns how many slots are empty matches *broad*.
2. **Line 39, "raising the limit changed almost nothing"** is right for the three laws (largest values 1.77, 1.52, 1.80) but is a poor guide: see test D.
3. **Line 39, "a few small values and one large one"** is wrong. exp0 is .02 .06 .17 .27 .85 1.00 1.12 1.77; exp1 and exp2 also have several middle and large values.
4. **Line 39, "More memory barely helped"** is true only from 16 to 64. From 0 to 16 the gain on these laws rose by .217, .096, .154.
5. **Line 39, the −.041, −.002, +.025 to +.080, +.046, +.081 comparison** changes three things (third magnitude, coarser grid, limit 1.8). The clean control is in `posthoc.stdout` and should be quoted: two magnitudes on the same coarse grid gave −.050, −.028, −.004.
6. **Line 38** counts "clearly lost on three" of six. *Broad 16* also lost slightly on normal0 (−.010, interval −.019 to −.001).
7. **Line 33** does not say that *broad* with no memory already wins on 9 of 12 against 10 with memory. The win count is therefore not evidence for memory. The direct comparison is, and the report omits it: *broad 16* beats *broad 0*, and *scale 16* beats *scale 0*, on all 16 laws.
8. **C9 was close to a replication.** `pilot3.json` already showed *broad 16* over *scale 16* by +.104 and +.261 on the two old sparse laws. The protocol says why the sparse group was added but not that the pilot had shown this.
9. `experiments/h2_ceiling.py:94-101` (`check`): enumeration covers at most three distinct magnitudes, while six registered laws have eight. I closed this gap; no error found.

No error was found that changes a registered number.

## What I ran

**A. Replay and recount.** Both stamps verify (19:22:55 GMT; raw output written 19:23:39 GMT by local clock). Three code hashes match; code and protocol unchanged since registration. `run` and `pilot` replay identically apart from timing. My posterior (assignment over subsets of slots, log domain) agrees with the repo's plain and log paths to 1.6e-13 on all 4,096 episodes of all 16 laws, and with all 8! orderings to 6e-13 (60 episodes each, five laws including exp0, exp2, normal0). My *broad*, *scale*, *told*, *fixed*, *agree* reproduce the raw means and lower bounds exactly.
* C7 is 8 and C9 is 4 at every threshold from 0 to .03, so the threshold does no work. Blocks of 128 episodes instead of independent errors change no *broad* against *scale* verdict. Dropping the first 64 episodes (wrap-around) changes none.
* Ceiling: (z+u)/2 is sufficient given sigma, and episodes are independent given the law, so no memory can beat *told*. *Told*'s promised minus delivered gain is within 1.5 standard errors on all 16.
* Room is not only weakness of *fixed*: *told* beats the best of doing nothing, *fixed*, *agree* and *scale 0*, chosen per law afterwards, by at least .070.
* Leaks: zeroing the truth changes no *broad* or *scale* output. Positive control: editing one episode moves exactly it and the next 16, for both.

**B. Cheap rivals, same 17 episodes (exploratory).** Gain over *fixed*, mean of the four registered sparse laws, then 80 fresh sparse laws:

|Rule|Registered sparse|Fresh sparse|
|---|---|---|
|*broad 16*|+.116|+.139|
|*count*: one size and the number of filled slots, rest empty|+.115|+.139|
|*scale 16*|+.048|+.026|

*Broad* beats *count* on 0 of 4 and 0 of 80; *count* beats *scale* on 4 of 4 and 80 of 80. *Count* is *broad* restricted to a sparse family (121 laws), so it is told the form; it fails on other laws (−.19 and −.25 on exp1, exp2). Weaker two-number rules did not match *broad*: two averages (moments) gave +.060, an independent-slot version +.098. A maximum-likelihood one-number rule was no better than *scale* (+.054), so *scale* is a fair one-number rival.

**C. A free-shape rule (exploratory).** *Grid*: any distribution of magnitudes on 0 to 2.0 in steps of .1, fitted by 40 EM steps to the same 17 episodes; settings fixed before use, not tuned. On the registered laws it beats *scale 16* on 10 of 12 main and 4 of 4 sparse, and beats *broad* on all three exponential laws. *Broad* beats it on all four sparse laws by .016 to .042. About .16 s per law. So the C7 miss is a limit of the two-magnitude judge, not evidence that shape is worthless.

**D. Twenty fresh law seeds (exploratory).** `new_laws` seeds 770100–770119, 320 laws, 4,096 episodes each.

|Count of seeds reaching the registered bar|of 20|
|---|---|
|C1 told over fixed|20 (smallest single-law gain .047)|
|C2 broad 0 over fixed|4|
|C4 broad 16 over fixed|17|
|C6 scale 16 over fixed|18|
|C7 broad 16 over scale 16|2 (range 7 to 10)|
|C9 broad 16 over scale 16, sparse|20, always 4 of 4|
|grid over scale 16, C7's bar|15|

Sixty fresh exponential laws, by largest magnitude. Entries: mean difference, wins.

|Largest|Laws|broad − scale|limit 2.6 (step .2) − broad|three magnitudes − broad|
|---|---|---|---|---|
|≤ 1.5|29|+.001, 7|−.001, 3|+.020, 11 of 21|
|1.5 to 2|14|+.014, 7|+.004, 5|+.056, 9 of 9|
|> 2|17|**−2.22**, 1|**+2.00**, 17|+2.11, 6 of 6 (its limit is 1.8)|

Below 2, shape matters and range does not, which supports the author. Above 2, range dominates: *broad* cannot believe in a signal above 1.5, so it deletes real large signals. The worst law (largest 3.83) costs 12.8 per episode against *scale*. The repo's own mixture gives the same numbers on the six fresh laws I cross-checked. *Grid* never lost clearly to *scale* on an exponential or normal law with largest value ≤ 2 (100 laws), but did on 9 of 17 exponential laws above 2, its own limit.

**E. Forecast changes.** With the earlier C6 = .50 and C7 = .30 the Brier score would be .198 instead of .178. No verdict or decision branch changes. The change was disclosed.

Everything in B, C and D is exploratory: chosen after reading the report, not registered. The *count* rule was written after weaker two-number rules fell short.

## Not checked

Whether any earlier unsaved run existed (git and file times show none). AX14's fit of the learned judge. Equal-compute comparisons. Other noise levels, episode sizes or several deletions. The repo's three-magnitude family was used as is, on 12 of the 20 seeds. C8 on fresh laws. Nothing about networks or delayed usefulness.

## Required wording changes

1. C9 bullet (line 34): "On sparse laws *broad* beat the one-number rule on 4 of 4. A rule learning two numbers, signal size and how many slots are filled, does equally well (reviewer, exploratory). This shows that one number is too few there, not that the full shape must be learned."
2. C7 bullet: add "This concerns our two-magnitude judge. A free-shape rule with the same evidence beat *scale* on 10 of 12 (reviewer, exploratory), so a fair test of shape learning is still open."
3. Post hoc section: limit "shape, not range" to these three laws; state that on fresh laws with a magnitude above 2 the range limit causes losses far larger than any gain reported. Fix the description of the laws, the memory sentence (0 to 16 helped, 16 to 64 did not), and quote the same-grid control.
4. Memory bullet (line 33): cite the direct comparison with the no-memory versions; say the counts 9 and 10 do not show it.
5. Title: replace "whose shape it cannot express" with "outside its model", and "recovers it" with "recovers most of it".
6. Say C2 and C4 depend on the law draw, and that the pilot already favoured C9.
7. Carry 1 to 3 into the H2 entry of `HANDOFF.md`. Any follow-up should use *count* and *grid* as rivals and include laws beyond the judge's range.

## Raw scratch files

Directory: `/private/tmp/claude-501/s/757690537273/scratchpad/h2rev.hX3Z`

* Code: `rev.py` (posterior, rivals, scoring), `t0.py` (recount of raw), `t1.py` (exactness), `t2.py`, `t3.py` (rivals, leaks, wrap-around), `t4.py` (fresh laws), `t5.py` (count rule, full leak control), `t6.py`, `t7.py` (tables, cross-check).
* Output: `t0.out` to `t7.out`, `fresh.jsonl` (320 laws), `run_replay.json`, `pilot_replay.json`, `V_*.npz` (16) and `W_*.npz` (20) per-episode gains.
* Note: in `t3.out` the *broad* leak control used 22 laws and did not respond to the edit; `t5.out` repeats it with all 856 and it does.
