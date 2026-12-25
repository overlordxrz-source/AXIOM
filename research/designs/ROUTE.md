# ROUTE: does the inner route decide how fast something new is learned? (question A of 25 December 2026)
*[Message](../directives/2026-12-25_PRIMARY_AGAIN_WIPE_AND_ASTRA.md): "Can networks with different learned joining routes but identical representation forms exhibit different transfer efficiency on carefully matched unfamiliar tasks? Control for representation form, initialisation, training exposure and original accuracy." Program `experiments/ding2/route.py`. Published nearby: [note, Q3](../prior_art/WIPE_LIFT_ROUTE.md); matched transfer between two orders of computation was not found there.*

**Pairs of networks.** Same starting numbers, starting codes in block 3 (12 of 12 learned there in BLOCK1), same questions drawn, 30,000 updates. Half of every batch abcd; the other half short questions: arm *ab* practises ab, then bc, then both; arm *bc* practises bc, then ab, then both (10,000 updates each). So both see the same amount of everything, the last third is identical, and only the **order** of practice differs.
**New tasks,** products in an order never practised, all weights free, new answer layer from zero:
|task|needs|fits|
|---|---|---|
|dab = d(ab)|ab|arm ab|
|dbc = d(bc)|bc|arm bc|
|dac = d(ac)|neither|none|
All three leave one symbol out and put d in front. **Main measure:** route x task, one number per starting seed: [log time of arm ab on dbc - on dab] + [log time of arm bc on dab - on dbc]. Differences in ease between tasks and between arms cancel.

## Pilot (seeds 1 to 4, development only). Rule written at 04:37, before the first pilot network was trained
**Go on** if in at least 3 of 4 seeds: both networks at least .95 right; final class means at least .8 in block 3 (or 3') and the same block in both arms; and the first join differs as intended, judged by the "move" number with the other symbols held fixed: arm ab has ab at least .5 and bc below .2; arm bc the reverse. **Otherwise stop** and report that the arms could not be made; no other schedule is tried more than once.
Then step sizes are tuned per arm and task on these four seeds, and the test is registered on fresh ones.
**Forecasts:** pilot passes (.5; the likely failure is that the last third with both practices blurs the first join). Later, interaction in the expected direction (.6).

**Result of the pilot, 04:58: go on, 4 of 4 seeds** ([output](../../results/DING2/route/pilot.txt)). All eight networks: 1.000 right, .98 to 1.00 in block 3, and the first join is the one practised **first** (move number 1.00 for the own pair, .00 for the other). So the order of practice alone sets the route, although the last third of the practice is the same for both and both answer all short questions. *Forecast .5: came true, more cleanly than I thought.*
**A rival without any training** ([output](../../results/DING2/route/call.txt), seed 1): both networks already answer short questions. Asking for ab first and then for d(ab) gives all three new tasks 1.000 right at once. So whatever ROUTE1 finds is about how fast the *weights* learn, not about what a system could do that may call itself twice.
