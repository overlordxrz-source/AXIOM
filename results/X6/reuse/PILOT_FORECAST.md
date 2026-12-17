# X6 reuse · pilot forecast (practice seeds 6690–6699; targets use relabelling seed+1000), written before the pilot ran

**Prior art.** D003 and D005 stopped "reuse" because a direct method matched it once all costs were counted; X3b was not evidence for a library. So here every try and CPU second is counted, and two controls are run: no memory (the frozen finder's procedure) and a random remembered pattern of the same shape.

**System.** [x6_reuse.c](../../experiments/x6_reuse.c) is the frozen finder plus a memory: one remembered 2 × 2 block pattern (undo and shift per block, no symbols, no groups), taken from the system's own account of an earlier table. Every other start grows symbols by votes under the pattern's rules and fits groups to it; the other half are the finder's usual starts. Search stops at the true account's length. The acceptance rule is unchanged, so memory can change cost, never what is accepted.

**Forecasts (medians over seeds, tries to the true account)**
* R1 (.60) same pattern, hard table: Z2×Z24 → Z2×Z24 and Dic12 → Dic12 cut tries ≥ 5×.
* R2 (.60) D24 → random switch cuts tries ≥ 2×.
* R3 (.50) partial: D24 → Dic12 or Z2×Z24 → Dic12 cuts tries ≥ 2×.
* R4 (.40) composed (D24's undo with Z2×Z24's shift, re-aligned at random) → Dic12 cuts tries ≥ 2×.
* R5 (.80) harm: on clean, tries with any memory ≤ 2× without.
* R6 (.80) random memory: median within 2× of no memory on every target.

## Pilot result (practice seeds 6690–6699; [summary](pilot_summary.stdout); exit 0 twice)

| forecast (medians of tries, against *no memory*) | prob. | outcome | hit? |
|---|---|---|---|
| R1 same pattern on hard tables ≥ 5× | .60 | Z2×Z24 2,036 vs 44,000 (censored; none solved 4 of 10); Dic12 1,682 vs 29,656 | yes |
| R2 D24 → switch ≥ 2× | .60 | 368 vs 924 | yes |
| R3 partial ≥ 2× (either) | .50 | Z2×Z24 → Dic12 10,004 vs 29,656; D24 → Dic12 33,792 (none) | yes, by Z2×Z24 only |
| R4 composed ≥ 2× | .40 | 40,830 vs 29,656 | no |
| R5 clean ≤ 2× | .80 | 222 (D24) and 317 (Z2×Z24) vs 121 | no |
| R6 random memory within 2× everywhere | .80 | clean 261 vs 121 | no, narrowly |

**Against the fairer control** (random pattern, same random numbers, so the comparison is paired): Z2×Z24 → Z2×Z24 memory fewer tries in 7 of 7 (median ratio .046); Dic12 → Dic12 10 of 10 (.057); D24 → D24 7 of 10 with 3 ties (.59); D24 → switch 6 of 10 with 4 ties (.93); Z2×Z24 → Dic12 4 of 7 with 3 ties (.59); D24 → Dic12 2 of 10 (1.00); composed 2 of 7. So R2's gain is mostly the different mixture of starts, not the remembered pattern. Only the exact pattern of a hard table carries a large gain.
