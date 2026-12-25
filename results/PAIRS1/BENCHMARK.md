# The loop table as a test bench (kept, not reopened)
*25 December 2026. The loop field is closed for the wipe test ([owner's answer](../../research/directives/2026-12-25_YES_TO_OEIS_AND_CLOSING.md)). Its table stays for testing instruments: programs that claim to find reuse, a small set of shared parts, or structure.*

**What is in it.** 7,595 short loops, 147 helper values in 90 groups, every pair of helpers tried on every loop. 1,708 loops need a pair. Labels: [wide_count_0/1](wide_count_0.txt), checked by a second program: [recount_*.pooled](recount_0.pooled.txt) (these are the ones to use). What the letters mean: [registration](../../research/preregistrations/PAIRS1.md). "Works" means that no counterexample was found; it is no proof.

**Known answers an instrument must reproduce:**
|question|answer|by whom|
|---|---|---|
|loops left when the best 19 pairs are stored|138|recount; solved again by Astra|
|loops left when the best 19 single helpers are stored and may be combined|52|recount; solved again by Astra|
|the same with 18, 17, 16, 15, 14, 13, 12 helpers|59, 65, 72, 81, 93, 108, 124|Astra (a solver that closed its gap; no formal certificate)|
|share served by the 19 *shortest* helpers, picked blind|84%|[blocks](blocks/READING.md), checked twice|
|helpers learned on one half of the loops, used on the other|92.9%, against 83.3% and 78.5% for two blind ways|[blocks](blocks/READING.md)|

**Any claim of reuse on this table must beat "take the shortest".** That is the lesson of the count.
**Not allowed:** a second count with a changed rule, a learner in the wipe test, moving the limit of 19 helpers or 100 loops after the fact, or calling a success here evidence for HRLR. One field, made by us.
