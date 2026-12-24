# Is there a world where a well-tuned network still waits, or needs more loops? (24 December 2026, exploratory, not reviewed)
*Why: [ORIGIN1](READING.md) showed that tuned settings nearly remove the wait in the circle world. [Roadmap](../../ROADMAP.md): two candidates, then stop.*

## Candidate 1: a harder rule of the same size. Dropped
Table of 60 x 60 with opaque symbols, half of it seen. **Circle:** addition mod 60. **A5:** the 60 even rearrangements of five things, where order matters. Program `experiments/ding2/wait1.py`; table checked (a group, 300 pairs whose order does not matter, as theory says). 16 settings with two networks each, then ten new networks with frozen settings ([grid](wait1/), [new](wait1/)).

|world, loops, decay, step size|seen 95%|unseen 95% (median)|wait, factor|never|
|---|---|---|---|---|
|A5, 2, 1, .02|40|380|**9.5**|0 of 10|
|A5, 1, 4, .01|220|300|**1.4**|0 of 10|
|A5, 2, 4, .01 (best in the grid)|1,245|–|1.3|**6 of 10**|
|circle, 2, 1, .04|125|145|1.1|0 of 10|
|circle, 1, 4, .01|150|170|1.2|0 of 10|
|scrambled answers, 3 settings|||never learned|30 of 30|

- **Dropped by the rule fixed beforehand** (at its best setting the wait is under 2). *Forecasts: "A5 waits at least 3 times" (even odds) missed; "circle under 1.5" hit.*
- **The wait is mostly a statement about memorising.** Two ways of training A5 get the unseen questions about equally early (300 and 380), but one waits 9.5 times and the other 1.4 times: the seen questions come at 40 or at 220. So "how long before the sudden success" says little about how hard the understanding is. *Known in kind (step size and decay decide whether there is a wait, [note](../../research/prior_art/JUMP_TIMING.md)).*
- **A warning on tuning:** the setting that won the grid on two networks failed in six of ten new ones. Two networks per setting are too few near a cliff.

## Candidate 2: chains of 2 to 4 symbols. Kept
For A5 four symbols need more than one loop at this width, for the circle one is enough ([runs](wait2/)). It became DEPTH1: [reading](depth/READING.md).
