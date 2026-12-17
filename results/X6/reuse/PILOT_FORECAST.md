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
