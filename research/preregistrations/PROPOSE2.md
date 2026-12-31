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

## Amended before any check world was opened (31 December 2026)
The rule hunter ([note](../../results/PROPOSE2/rules/NOTE.md)) and my first learner showed three faults of mine; the limits .85 and .95 stay.
1. **The drawers paid twice.** Terms without z were charged m³ instead of m² assignments, and the same term was worked out again in every naming. [mended.py](../../experiments/PROPOSE2/mended.py) pays each once. Practice worlds 0-23: random order .64, best simple rule **.19** of last night's random order.
2. **S is now, on the mended drawers: "queue, success x deepest parts"** (short first; x and y before z; letters in the order x, y, z; one-letter terms last in their group; inside a group the highest success of the same operations-and-brackets times the depth of its parts).
3. **My first learner was handicapped** (letters renamed, no depth of the weaker part): 1.07 of random order on the old drawers ([train.log](../../results/PROPOSE2/train.log), [where.log](../../results/PROPOSE2/where.log)). The second ([learner2.py](../../experiments/PROPOSE2/learner2.py)) sees everything S uses, S's own score, and the facts known about the operations; trained on 1,200 other worlds, free. Among nine ways to use its forecasts the best on the practice worlds is T; then S and T run once on the check worlds.

Room in hindsight (S without its useless terms, practice 0-23): .48. **New forecast: gate passed .3.**

**A leak, found before any check world was opened.** The second learner ([train2.log](../../results/PROPOSE2/train2.log)) reached .773 of S on practice (gain weight 1, free order), but one trait, the gain so far, was divided by the world's true number of connections, which no rule may see. That .773 does not count. [noleak.py](../../experiments/PROPOSE2/noleak.py) replaces it by a visible count over a fixed constant, same net; T is the best of its three variants on practice. (The training ran before this amendment was committed: a commit had been refused for the length of the handoff.)

**T is chosen** ([noleak.log](../../results/PROPOSE2/noleak.log), practice): no leak, gain weight 1, free order: .770 [.727, .813] of S. The leak had not mattered. **S is hunted once more**, since the first hunt was judged under the old accounting: a second fresh agent, practice worlds only, told what the learner does differently ([what.log](../../results/PROPOSE2/what.log)); same two-sentence limit, at most three rules, the best on all 120 practice worlds becomes S if it beats the present one. My own five imitations cost 1.14 to 2.32 of S ([simple2.log](../../results/PROPOSE2/simple2.log)). This can only make the gate harder. T stays as it is.

## S fixed, check worlds still unopened
The second hunt ([note](../../results/PROPOSE2/rules/NOTE3.md), 247 trials) found untrained rules level with T on practice. **S = "halves, operations, drawers + dry spell"** (rule 3, best on all 120 practice worlds, as announced; T/S there 1.01). It is longer than two sentences, so the plainly simple rule 1 (T/rule 1 on practice .94) runs beside it. The verdict goes by S. With either rule as S, practice already speaks against the gate; [check.py](../../experiments/PROPOSE2/check.py) runs each once.
**Forecast:** gate passed .02; T/S between .93 and 1.07: .85; T/rule 1 above .85: .95.

**Outcome:** gate not passed, T/S 1.021 [.996, 1.046]; stopped. [Reading](../../results/PROPOSE2/READING.md), [review](../reviews/REVIEW_PROPOSE2.md).
