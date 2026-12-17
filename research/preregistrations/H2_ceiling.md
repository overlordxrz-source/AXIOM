# H2 ceiling · How good could any judge be, and can experience without answers get there?

Replaces [the draft](H2_ceiling_draft.md). Pilots on the four old laws of AX14 and AX17 are in `results/H2_ceiling/pilot*.json`; none of the sixteen laws below has been evaluated. I have read the list of magnitudes: the twelve main laws are all dense, unlike most pilot laws, so a sparse group was added and C6, C7 were moved from .50, .30 before registering.

**Question.** H2: decide what to keep by estimated future usefulness, learned from experience. In AX14, AX16 and AX17 a learned judge never reliably beat a fixed probe with the same evidence. Was the judge poor, or is there nothing to gain? AX14 found the best linear score, AX16 split prediction from ranking, AX17 tried three training objectives; none computed the best possible decision.

**Setting, AX14's generator unchanged.** An episode has eight hidden values, one law's magnitudes in random order with random signs. The judge sees two equally noisy looks (z, u) and the noise level, then deletes at most one slot of z. Score: squared error saved, 4,096 episodes per law.

**Judges.** None sees the truth except *told* (the law's magnitudes) and *oracle* (everything).
* *fixed*: the standing champion, score z² − 2zu. *agree*: delete where the looks disagree. *learned*: AX14's fitted judge, frozen.
* *told*: the exact best decision given the law and one episode's evidence. This is the ceiling.
* *pool*: exact best decision if the law is one of AX14's two training laws.
* *broad m*: exact best decision if the law is unknown among 856 laws with at most two magnitudes (grid 0 to 1.5), using the evidence of m other episodes of the same law (the previous ones, wrapping around at the start; episodes are independent given the law). m = 0, 1, 4, 16, 64.
* *scale m*: same memory, but learns only one number, the average squared signal. The simple rival.

Memory is extra evidence that *fixed* does not use, and it assumes the judge knows that the law has not changed. The earlier looks were already paid for by the earlier decisions.

**Laws.** Twelve, from seed 8800: six with two off-grid magnitudes (close to what *broad* assumes), six with eight different magnitudes (outside it). C1–C8 use only these. Separately, four *sparse* laws: one to three equal signals of .5–1.5, the other slots empty. Episode seeds 8801–8816.

**Win:** paired mean over the rival ≥ .01 with the lower 95% bound above 0.

**Forecasts**
* C1 (.95) *told* beats *fixed* on ≥ 9 of 12.
* C2 (.45) *broad 0*, no memory, does so on ≥ 9.
* C3 (.15) *pool* does so on ≥ 9.
* C4 (.85) *broad 16* does so on ≥ 9.
* C5 (.85) *learned* does so on at most 4.
* C6 (.65) *scale 16* beats *fixed* on ≥ 9.
* C7 (.20) *broad 16* beats *scale 16* on ≥ 9.
* C8 (.60) *broad 64* gets ≥ 80% of *told*'s summed advantage over *fixed*, in both groups of laws.
* C9 (.90) *broad 16* beats *scale 16* on ≥ 3 of the 4 sparse laws.

**Decision, fixed now.**
* C1 false: no room here; this generator is closed for H2.
* C1 true, C4 false: the law cannot be learned from such experience; the learning claim is dropped.
* C1 and C4 true: room exists, and a judge with this memory reaches it in this toy. *Fixed* never sees that memory, so this is not an equal-evidence win.
* **The headline comes from C7 and C9**, *broad* against *scale*, the only comparison at equal evidence. C7 true: working out the law's shape beats one number, the only result here that supports "learning the law" in general. C9 alone: only for sparse laws. If C7 is false and C6 true, one number explains much of it, and "learning the law" must not be claimed as the reason in general; C9 says whether it holds for sparse laws.
* C4 true, C6 and C7 both false: unresolved; report per law, claim nothing general.
* Old laws cannot rescue a failure on new ones.

**Controls.** Posterior equals full enumeration over arrangements and signs to 1e-10; with noise .01 *told* and *fixed* reach the oracle; *broad 0* is calibrated and wins on its own population; *shuffled* (second look from another episode) and *wrong* (a wrong law) must lose to *told* on every law.

**Cost.** *Broad* computes 856 exact posteriors per episode, *scale* one average; CPU times are in `results/H2_ceiling/timing.stdout`. No comparison at equal compute is made.

**Limits known now.** Exact Bayes with a hand-written model of the world, not a neural network, not HRLR. "Usefulness" here is the immediate gain, not a delayed one. Nothing discovers the form of the model. A win shows the test bed can separate judges and that remembered evidence has value; it is not H2 in networks, and empirical Bayes is old prior art (Robbins; James–Stein).

**Run.** `python -W error -m experiments.h2_ceiling run results/H2_ceiling/run.json`, once, then `score`. Pilot 3 replays exactly under this code. Seconds of CPU. Code (sha256): h2_ceiling.py 24aaa068b5eac2bf2b80af04ae08b03354920a716f45ac9445a75c3184d08def, ax14_h2.py 430c0a8b4b50a958774e760b59514c9d1f30eed93a389296b3f94bd726681ee4, AX14 summary cce84143fb8183541ff30ede50b6e6d226fd9089220767cdec3822243de34702.
