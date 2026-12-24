# DEPTH1: what do extra loops buy? (registered 24 December 2026, before any run on seeds 101 to 110)
**Question** (Astra's, [message](../directives/2026-12-24_ORDER_BLIND_AND_DEPTH.md)): do extra loops add reasoning, recover information that one loop lacks, or make up for a limit of the architecture?
**Known before.** Four symbols from A5 (60 elements, order matters), all shown at once, answer = their product. *Exact:* a solver blind to order reaches at most .1637 (4 symbols) and .2739 (3 symbols) ([count](../../results/DING2/wait2/order_ceiling.txt)). *Seen on seeds 1 to 3:* one loop .09 to .12 with 4 symbols and over .99 with 3, so it does use order; three loops 1.0; one loop three times as wide .34 to .54 and still rising. *Published:* log-depth always suffices; one hidden layer needs width growing exponentially with length ([note](../prior_art/DEPTH_AND_HISTORIES.md)). So the direction is expected; we test it at equal cost on our bench.

**Arms** (lengths 2, 3, 4 mixed in training, program `experiments/ding2/depth.py`, 10 fresh seeds each, settings chosen on seeds 1 to 3 and frozen; decay .1, step .003 unless named; 15,000 updates unless named):
|arm|what|calculation per question / in training|
|---|---|---|
|R1|one loop, width 256|1 / 1|
|R3|three loops, same layer, reads the symbols each time|3 / 3|
|F3|three different layers (ordinary depth), step .001|3 / 3|
|O3|three loops, symbols read **once**, before the first|1.2 / 1.2|
|W1|one loop, width 768|3 / 3|
|L1|one loop, 45,000 updates|1 / 3|
|P1, P3|one table for all places, learned mark for the place, one or three loops, step .001|2.4, 3.4|
|Z1, Z3|as R1, R3 with A4 x Z5: order matters, but the group is "solvable" (*settings not tuned for it*)|1, 3|

**Rules.** Measure: share right on 4,000 new questions with 4 symbols. One-sided sign test over seeds, p at most .0125 each.
D1 R3 above W1: depth beats width at equal calculation. D2 O3 above W1: also when nothing can be read again, so loops do not recover information. D3 F3 above W1: also without loops, so it is depth, not repetition. D4 R3 above L1: not a lack of training.
Reported without verdict: solved (.95) per arm, P and Z arms, R3 against F3, shuffling test. The three bills are given apart: waiting steps, calculation per question, calculation in training. *Tuning (about 60 development runs) is charged nowhere.*
**What it cannot show:** that one loop can never do it (W1 is still rising when training ends); anything about large models; which method the loops use inside.
**Stop.** One run. If a seed fails technically, all its arms are repeated once.
