# PROPOSE2: is there anything here for a learner to find that a simple rule cannot? (gate before a test)
Written 31 December 2026 (Windows PC, branch pc2/start), before any learner was run on these worlds. Question: learning to discover (H2). By Claude; asked for by the coordinator.

Nearest tried: [PROPOSE1](../../results/PROPOSE1/READING.md), different now: every operation uses both inputs; the simple rules are hunted for *before* the test by a fresh agent; and first a gate asks whether a learner has room above them. [H2_ceiling](../experiment_reports/H2_ceiling.md) and loop3/ROOM measured room in other worlds.

**Worlds** ([clean.py](../../experiments/PROPOSE2/clean.py)): as PROPOSE1, no operation that ignores an input, none twice. Measure: the *summed* bill to 95% of all connections. Practice 120 worlds, for choosing; check 120 worlds, once per finished rule; deciding worlds are not generated before a registration.

**Already seen on practice** ([rules_first.log](../../results/PROPOSE2/rules_first.log)): the one-line rule of PROPOSE1 costs .98 of shuffling within size here (it lived mostly on broken operations); listed order 1.91.

## The gate
- **S**, the best simple rule: whatever a fresh agent finds on practice worlds without training, in at most two sentences, allowed to use the equalities already known. It hands in at most three; the best on practice is S.
- **T**, a well-trained learner: sees each term's traits, what is known so far about the operations in it and its present class; trained on some hundreds of other worlds; **training and thinking free**. That is more than any learner in a life could have.
- Both run once on the check worlds. **Go on only if T/S (summed) is at most .85 with an upper limit (95%, worlds drawn again) below .95.** Else: *too little to find for this kind of learner*, say so and stop. No second T after the check worlds were seen.
- A stop shows only that this well-fed learner found too little, not that nobody could. The floor (told the best laws) is reported beside it.

**Forecast:** S beats the one-line rule by more than 5% on check: .7. Gate passed: .35.
