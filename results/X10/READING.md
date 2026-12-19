# X10: the learned description undoes surfaces it has met, and gives nothing on new ones (registered; 6 primary + 6 replication seeds; NOT yet independently reviewed)

**In one paragraph.** A network was trained to re-describe items so that a fixed simple learner needs few answers. On kinds of surface it had never met it gave **nothing**, in both sets of seeds (−0.1 to −0.5 points), although a learner told the hidden item would have gained 7 to 9 points there. On surfaces it had trained on it helped with familiar rules (+2.1, then +2.4 in the replication). With unfamiliar rules on known surfaces the gain was +1.3, then +1.6, but **the replication did not meet the registered bar** (4 of 6 seeds, not 5), and the gain sits in two kinds of surface that hide the item. Training on four times as many kinds of surface did not help on new ones. **The registered stop rule fired on the primary seeds and the replication agrees: this route gives no representation gain on new surfaces, and it is recorded as negative.**

[Protocol, stamped 09:35:41 GMT](../../research/preregistrations/X10.md) · [engine](../../experiments/x10/x10.py) · [all scores](score_primary.txt) · [replication](score_replication.txt) · [12 seeds pooled](score_pooled12.txt) (post hoc) · breakdowns, post hoc: [primary](breakdown_primary.txt), [replication](breakdown_replication.txt), [fit and kinds](fit_check.txt) · [copy check](copy_check.txt)

## The four conditions, primary seeds (16 answers, seeds 0–5; gain of the learned representation beside raw readings)
|structure|surface|best conventional|network|**gain over it**|gain over memory, equal experience|room: told the hidden item|
|---|---|---|---|---|---|---|
|familiar|familiar|82.1|84.3|**+2.1 ± 1.9** (6/6)|+2.0 ± 1.0 (6/6)|85.3|
|**familiar**|**unfamiliar**|76.7|76.6|**−0.1 ± 0.3** (2/6)|+2.1 ± 1.2 (6/6)|85.4|
|**unfamiliar**|**familiar**|80.9|82.2|**+1.3 ± 1.5** (5/6)|+1.4 ± 1.3 (6/6)|82.8|
|**unfamiliar**|**unfamiliar**|75.0|74.9|**−0.1 ± 0.2** (2/6)|+1.0 ± 0.8 (5/6)|82.4|

± is a 95% interval over seeds. Counts are seeds with a positive sign.

## Replication (seeds 6–11, same code, raw files committed before scoring)
|structure / surface|primary|**replication**|12 seeds pooled (post hoc)|
|---|---|---|---|
|familiar / familiar|+2.1 ± 1.9 (6/6)|**+2.4 ± 1.8** (6/6)|+2.3 ± 1.1 (12/12)|
|familiar / unfamiliar|−0.1 ± 0.3 (2/6)|**−0.1 ± 0.6** (2/6)|+0.0 ± 0.3 (5/12)|
|unfamiliar / familiar|+1.3 ± 1.5 (5/6)|**+1.6 ± 3.0** (4/6)|+1.5 ± 1.2 (9/12)|
|unfamiliar / unfamiliar|−0.1 ± 0.2 (2/6)|**−0.5 ± 0.7** (1/6)|−0.3 ± 0.3 (3/12)|

The two zeros and the familiar gain repeat. The gain with unfamiliar structure has the same mean but **misses the registered criterion** (4 of 6 seeds positive; one seed at +7.1 supplies most of it). The control arm is chosen again in each set, so the pooled figure is not the average of the other two. Other primary numbers also repeat: more kinds of surface do not help on new surfaces (all within ±0.4), the wrong context costs 2.8 points on known surfaces and 0.2 to 0.7 on new ones, and memory with equal experience loses by 2.3, 1.4, 1.6 and 0.6.

## Reading the conditions
- **New structure, known surface: a small gain, weakly supported.** In the primary seeds it meets the registered bar (mean ≥ 1, at least 5 of 6 seeds), but its interval includes zero. It is clearer at 4 answers (+1.4 ± 0.9, 6/6; replication +1.8 ± 1.6, 6/6) and gone at 64 (+0.2 ± 1.4; replication +0.4 ± 1.8).
- **New surface: a tight zero, not an unclear result.** The interval is ± 0.3 or less at 16 answers in the primary seeds (± 0.7 or less in the replication), and there were 7 to 9 points to gain. At 64 answers the network is slightly worse than the best kernel (−0.3 and −0.6).
- **Beating memory on new surfaces is not a success.** Stored scorers do not fit an unknown surface, and the plain conventional arms beat memory there too.
- **Where the known-surface gain comes from** (post hoc, 12 seeds, best arm chosen per row). It sits where the surface hides the item: decay curves +4.0 of 5.7 points available and random quadratics +2.9 of 5.5 with familiar rules, +2.2 of 3.6 and +2.8 of 2.1 with unfamiliar rules. Without those two kinds the gain is +0.7 ± 0.4 (familiar rules) and **−0.2 ± 0.5 (unfamiliar rules)**, where only 0.8 and 0.5 points were available. So the gain is not a general one: the network learned to undo the few surfaces that needed undoing. *Correction: the first version of this reading gave +7 to +8 for decay curves. That was against raw readings, not against the best arm.*
- **The average on new surfaces hides losses, not gains** (post hoc, against the best arm chosen per format). Worse on ringdown (−3.2 ± 1.7; replication −2.6 ± 0.6) and ledger digits (−5.5 ± 2.2; replication −3.1 ± 2.4), level on the other six, reliably better on none in either set. The losses come from formats where the best arm is not the raw readings the network is paired with.

## More kinds of surface, at fixed compute and fixed exposure
8 kinds against 2, in the two new-surface conditions, primary seeds:

|comparison|familiar structure|unfamiliar structure|
|---|---|---|
|fixed compute, 16,000 steps each|+0.1 ± 0.3|+0.2 ± 0.6|
|fixed compute, 4,000 steps each|+0.2 ± 0.5|+0.2 ± 0.6|
|fixed exposure per kind (16,000 against 4,000)|+0.1 ± 0.3|+0.4 ± 0.4|

Neither forecast of a 1-point benefit came true. On known surfaces the network with 2 kinds is slightly better (by 0.5 ± 0.5 at fixed compute), as expected when it specialises.

## Complementary knowledge
Gain from adding the network to a fusion of raw, kernel, hand-made and memory arms (16 answers):

|structure / surface|adding the network|adding an untrained one|adding told x (positive control)|
|---|---|---|---|
|familiar / familiar|**+1.2 ± 0.8** (6/6)|+0.0|+1.8|
|familiar / unfamiliar|+0.1 ± 0.1|0.0|+8.2|
|unfamiliar / familiar|+0.6 ± 0.7 (4/6)|0.0|+1.1|
|unfamiliar / unfamiliar|−0.0 ± 0.3|−0.2|+6.6|

The replication gives +1.1 ± 0.8 (6/6), −0.0 ± 0.1, +0.9 ± 1.3 (4/6) and −0.0 ± 0.3. On known surfaces with familiar rules it adds something the other methods lack; with unfamiliar rules that is not established. On new surfaces it adds nothing. The share of errors it "rescues" (18 to 31%) is close to an untrained network's (23 to 27%) and is not evidence.

## Forecasts
5 of 12 came true: P1, P3, P6, P10, P12 hit and P2, P4, P5, P7, P8, P9, P11 missed. Brier .195. P5 missed in the network's favour: at 16 answers it beat memory on familiar problems, at 64 memory won (−1.2 ± 1.0).

## Checks and limits
- **Does the network fit its own training problems?** (post hoc, 12 seeds) The surfaces, nearly: at 4, 16 and 64 answers its description alone scores 75.9, 85.1 and 90.7, against 76.2, 85.8 and 91.8 for the same learner *told* the hidden item. The rules, no: memory told the true rules and surfaces scores 89.7 and 96.0 at 16 and 64 answers. So the zero on new surfaces is not explained by a failure to learn the training surfaces. It learned those and did not generalise from them.
- **Controls.** Shuffled answers fall to 51 to 53. Giving the network another surface's examples costs 2.1 points on known surfaces and nothing on new ones: it uses the context where it knows the surface and not where it does not. An untrained network does not help (at most +0.6).
- **Cost.** About 20 million answers and 21 minutes of computing per network. The conventional arms need none. Memory used 98 million answers and 16 seconds.
- **Not covered.** One problem type (rank items by a hidden key of three attributes). Five unfamiliar rules and eight unfamiliar surfaces from one author. One small network, 2 or 8 kinds of surface, at most 16,000 steps. Eight kinds may be too few for "surfaces in general" to be learned; this run cannot say.

## What it says about the north star
Experience did reshape how a problem was described. Whether that carries to new underlying rules is suggested but not established: it rests on two kinds of surface and a replication that missed its bar. What was learned was knowledge of *particular* surfaces, not skill at finding the structure beneath an unfamiliar one. That second skill is what "seeing new problems differently" needs, and it did not appear here.
