# Can a network's learning be steered by tiny nudges? Answers to the six questions (24 December 2026)
*Questions: [Astra's, passed on by the owner](../directives/2026-12-24_TAKEOVER_AND_STEERING.md). One made world (59 symbols on a hidden circle, small network). **Registered and reviewed:** [ORIGIN1](../../results/DING2/READING.md). Everything marked E is exploratory, on networks used before.*

**Short answer.** The effect of a one-in-a-million nudge is real and has an ordinary cause: it shifts sudden jolts in training (changing the rounding does the same), and what the optimiser remembers of the last jolt changes how fast the network then learns. Two ordinary settings do far more than any nudge. Without any practice a network needs about 2,900 updates at the settings we had used, about 730 with stronger decay, and about 70 to 80 when the step size is tuned too. The wait before the sudden success then nearly vanishes.

|question|answer|kind|
|---|---|---|
|1. A specific sensitive period?|None found. A nudge at update 0, 100 or 500 of practice changed the time at least twofold in 3, 3 and 4 of 20 runs, at 300 and 700 in 0 and 1, at the end in 0. Too few runs to rank the moments.|E|
|2. Does it fade as the inside settles?|Partly answered. When practice ran 1,000 updates longer, nudges at update 1,000 still moved the jolts, but no time changed twofold and 0 of 30 runs were slow. That holds when the network keeps its own optimiser memory: with that memory shrunk to size 0, 3 of 10 were slow again. So whether the *representation* settles is open. In half the starts the nudge came before practice had met its stop rule.|E|
|3. Can early inner measures forecast?|Partly, as a warning only: optimiser memory of 4 or more, 0 of 31 slow; below 4, 17 of 49. Five outer measures of the network showed nothing strong in CROSS1. No forecast has beaten the plain held-out loss here, because none was tested against it.|reviewer's reading of registered data; E|
|4. Chosen interventions against nudges, tuning, restarts?|**Ordinary tuning wins.** Decay 4 leaves 3 of 80 slow runs, against 17 when nothing is done and 48 when the optimiser memory is wiped. It also costs less than restarting (770 against 1,356 updates; side result without a verdict, search for the setting not charged). Step size does more still. Random nudges only reshuffle luck.|registered (decay, step size: reviewer and own repeat)|
|5. Can a good course be handed over?|In a narrow sense: giving a slow twin the optimiser memory of its fast twin makes it fast: in all 9 starts with a clear difference, from never within 2,000 updates to 650 to 1,300. The reverse is less complete (fast weights with slow memory: later than 1,500 in 6 of 9). This is a property of the training program, not of understanding. Between different starts: not tested; published work moves parts of trained networks with gain ([note, Q3](../prior_art/JUMP_TIMING.md)).|registered|
|6. Can a system learn to steer itself, also on new problems?|Not tested. It must beat one fixed ordinary setting, its search charged. In this world little is left to win once settings are tuned.|open|

**Costs.** About 150 development runs found the doses, about 545 short ones the reviewer's settings. Neither is charged in the figures above. A setting pays once it is reused often enough.

**What is known, what may be new.** Known: such jolts, the pull of weight decay, step size deciding whether there is a wait. Not found by us: the exchange of optimiser memory between twins. One small observation, not a law.

**What this changes in the project.**
1. **New rule for every "before the sudden success" test: first tune step size and decay, then see whether a wait is left.** If none is left, the world cannot carry the question.
2. "Practice makes later learning cheaper" is **not** supported in this world once both sides are tuned and practice is charged. The earlier 2.7 times belongs to the old settings.
3. What survives untouched: which wave carries the answer after practice follows what was practised (E). It is about *what* is learned, not how fast.
4. **Next:** find on paper a world where a tuned network still has to wait, or where tuned training needs more loops for longer questions (systems A, B, C). Only there is steering or hidden reasoning worth testing.
