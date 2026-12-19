# X10: the learned description helps on the surfaces it was trained on, and gives nothing on new kinds (registered; 6 primary + 6 replication seeds; independently reviewed; negative)

**In one paragraph.** A network was trained to re-describe items so that a fixed simple learner needs few answers. On kinds of surface it had never met it gave **nothing** beside the raw readings, in both sets of seeds (−0.1 to −0.5 points), although a learner told the hidden item gained 7 to 9 points there. On the surfaces it was trained on it helped with familiar rules (+2.1, then +2.4 in the replication). With unfamiliar rules on those surfaces the gain was +1.3, then +1.6, but **the replication did not meet the registered bar** (4 of 6 seeds, not 5). On a *new instance* of a trained kind the help survives for decay curves and bumps and is gone for random quadratics. Training on four times as many kinds improved the description on its own by about 1 point on new kinds, but not beyond raw readings. **The registered stop rule fired on the primary seeds and the replication agrees: this route gives no representation gain on new surfaces, and it is recorded as negative.**

*Corrected after [independent review](../../research/reviews/REVIEW_X10.md) and an [own check](check_review.txt) of it. What changed is listed at the end. Earlier versions are in the git history (0c2aca4, d8a0e31). Two things were added after the review and have not been independently reviewed: the equal-compute memory comparison and the author's own positive-control seeds 2 and 3.*

[Protocol, stamped 09:35:41 GMT](../../research/preregistrations/X10.md) · [engine](../../experiments/x10/x10.py) · [all scores](score_primary.txt) · [replication](score_replication.txt) · [12 seeds pooled](score_pooled12.txt) (post hoc) · breakdowns, post hoc: [primary](breakdown_primary.txt), [replication](breakdown_replication.txt), [fit and kinds](fit_check.txt), [pairing and new instances](pairing_check.txt) · [copy check](copy_check.txt)

## The four conditions, primary seeds (16 answers, seeds 0–5; gain of the learned representation beside raw readings)
|structure|surface|best conventional|network|**gain over it**|gain over memory, equal experience|room: told the hidden item|
|---|---|---|---|---|---|---|
|familiar|familiar|82.1|84.3|**+2.1 ± 1.9** (6/6)|+2.0 ± 1.0 (6/6)|85.3|
|**familiar**|**unfamiliar**|76.7|76.6|**−0.1 ± 0.3** (2/6)|+2.1 ± 1.2 (6/6)|85.4|
|**unfamiliar**|**familiar**|80.9|82.2|**+1.3 ± 1.5** (5/6)|+1.4 ± 1.3 (6/6)|82.8|
|**unfamiliar**|**unfamiliar**|75.0|74.9|**−0.1 ± 0.2** (2/6)|+1.0 ± 0.8 (5/6)|82.4|

± is a 95% interval over seeds. Counts are seeds with a positive sign. Told x is a strong reference, not a ceiling.

**What "familiar surface" means here.** In each seed these cells hold 4 trained instances of each of only 2 of the 8 kinds, drawn at random, so that the 2-kind and the 8-kind networks had both met them. The size of the gain therefore depends on the draw. Decay curves, the kind with most to gain, were drawn in 5 of 12 seeds. Weighting the 8 kinds equally gives roughly +1.3 (familiar rules) and +0.4 (unfamiliar rules) ([output](equal_kinds.txt)); several kinds have only 1 to 3 seeds.

## Replication (seeds 6–11, same code, raw files committed before scoring)
|structure / surface|primary|**replication**|12 seeds pooled (post hoc)|
|---|---|---|---|
|familiar / familiar|+2.1 ± 1.9 (6/6)|**+2.4 ± 1.8** (6/6)|+2.3 ± 1.1 (12/12)|
|familiar / unfamiliar|−0.1 ± 0.3 (2/6)|**−0.1 ± 0.6** (2/6)|+0.0 ± 0.3 (5/12)|
|unfamiliar / familiar|+1.3 ± 1.5 (5/6)|**+1.6 ± 3.0** (4/6)|+1.5 ± 1.2 (9/12)|
|unfamiliar / unfamiliar|−0.1 ± 0.2 (2/6)|**−0.5 ± 0.7** (1/6)|−0.3 ± 0.3 (3/12)|

The two zeros and the familiar gain repeat. The gain with unfamiliar structure has the same mean but **misses the registered criterion** (4 of 6 seeds positive; one seed at +7.1 supplies most of it; that is against pca_expert, and +5.0 against the wide kernel). The control arm is chosen again in each set, so the pooled figure is not the average of the other two. Other primary numbers also repeat: beside raw readings, more kinds of surface do not help on new surfaces (all within ±0.4), the wrong context costs 2.8 points (familiar rules) and 1.6 (unfamiliar rules) on known surfaces and 0.2 to 0.7 on new ones, and memory with equal experience loses by 2.3, 1.4, 1.6 and 0.6.

## Reading the conditions
- **New structure, known surface: a small gain, weakly supported.** In the primary seeds it meets the registered bar (mean ≥ 1, at least 5 of 6 seeds), but its interval includes zero. It is clearer at 4 answers (+1.4 ± 0.9, 6/6; replication +1.8 ± 1.6, 6/6) and gone at 64 (+0.2 ± 1.4; replication +0.4 ± 1.8).
- **New surface: a tight zero, not an unclear result.** The interval is ± 0.3 or less at 16 answers in the primary seeds (± 0.7 or less in the replication), and told x gained 7 to 9. The interval covers seeds over the same eight blind kinds, not other kinds of surface; taken over the eight kinds it is about ± 0.5 to 0.6. At 64 answers the network is slightly worse than the best kernel (−0.3 and −0.6).
- **Beating memory on new surfaces is not a success.** Stored scorers do not fit an unknown surface, and the plain conventional arms beat memory there too.
- **Where the known-surface gain comes from** (post hoc, 12 seeds, best arm chosen per row). Mostly from the kinds that hide the item: told x gains 5.7 on decay curves, 5.5 on random quadratics and 3.4 on bumps, and the network gains +4.0, +2.9 and +2.1 (familiar rules). With familiar rules the network reaches a similar share, about 0.7 of told x's gain, with or without decay and quadratics; the gain looks concentrated because the room is. With unfamiliar rules it gains +2.2 on decay and +2.8 on quadratics and −0.2 ± 0.5 on the rest. Those two were set aside because they gained most, which biases the remainder downward, and told x gained only 0.5 there.
- **The average on new surfaces hides losses, not gains** (post hoc, against the best arm chosen per format). Worse on ringdown (−3.2 ± 1.7; replication −2.6 ± 0.6) and ledger digits (−5.5 ± 2.2; replication −3.1 ± 2.4); no reliable difference on the other six, and reliably better on none in either set. Pairing the network with raw explains the ringdown loss (it adds +0.6 ± 0.8 to raw; a kernel is far better than raw there) and most of the ledger loss. On ledger digits the network also makes raw about 1 point worse (0/12).

## New instances of a trained kind (the registered "middle" cells, diagnostic)
The first versions of this reading left these cells out. The surface is a new instance of one of the two kinds; 16 answers, over the best arm:

|rules|primary|replication|
|---|---|---|
|familiar|+1.2 ± 1.6 (4/6)|+1.8 ± 1.8 (5/6)|
|unfamiliar|+0.8 ± 2.2 (3/6)|+1.4 ± 2.4 (4/6)|

The average hides a split (post hoc, 12 seeds, familiar rules, over raw, one value per seed and kind):

|kind|trained instance|new instance|
|---|---|---|
|decay curves, bumps|+5.5 ± 2.3 (7/7)|**+5.4 ± 1.9** (7/7)|
|random quadratics|+2.9 ± 1.2 (3/3)|**−0.5 ± 0.6** (0/3)|
|all six other than decay and bumps|+0.9 ± 0.6 (15/17)|**−0.1 ± 0.2** (6/17)|

Decay curves and bumps are the kinds whose instances resemble each other. On quadratics the network learned the 16 instances it saw, not the kind. Told x still gained there, so this is not for lack of room.

## More kinds of surface, at fixed compute and fixed exposure
8 kinds against 2, in the two new-surface conditions, primary seeds:

|comparison|familiar structure|unfamiliar structure|
|---|---|---|
|fixed compute, 16,000 steps each|+0.1 ± 0.3|+0.2 ± 0.6|
|fixed compute, 4,000 steps each|+0.2 ± 0.5|+0.2 ± 0.6|
|fixed exposure per kind (16,000 against 4,000)|+0.1 ± 0.3|+0.4 ± 0.4|

Neither forecast of a 1-point benefit came true; the registered arm has raw readings beside the description. **The description alone does improve with more kinds** (post hoc, mean of the two new-surface cells, primary / replication): +1.0 ± 0.8 / +0.6 ± 1.1 at 16,000 steps, +1.0 ± 1.1 / +1.1 ± 0.9 at 4,000, and +1.4 ± 0.7 / +1.4 ± 1.0 at fixed exposure. It stays below the best conventional arm. More kinds here also means more instances (128 against 32). On known surfaces the network with 2 kinds is slightly better (by 0.5 ± 0.5 at fixed compute), as expected when it specialises.

## Against memory, at equal exposure and at equal compute
The registered run matched **exposure**: the same rule and surface pairs, with about 5 times as many answers for memory. The network wins at 16 answers in every corner (table at the top).

**Equal compute was added afterwards** (post hoc, seeds 0–5, the scored questions replayed exactly, [code](../../experiments/x10/memory_compute.py), [output](memory_compute_summary.txt)). Memory was enlarged until fitting took 490 to 506 s of processor time, run two at a time. Training the same network, also two at a time, took 541 and 542 s of wall-clock time (positive-control runs). So compute is matched to about 10%, slightly in the network's favour. That gave it about 215 times the network's answers, and stored scorers that are 98% accurate. Network + raw minus large memory:

|structure / surface|4 answers|16 answers|64 answers|
|---|---|---|---|
|familiar / familiar|+4.6 ± 1.4 (6/6)|+1.0 ± 1.0 (5/6)|**−6.1 ± 1.3** (0/6)|
|familiar / unfamiliar|+2.1 ± 0.8 (6/6)|+1.9 ± 1.0 (6/6)|+8.3 ± 0.7 (6/6)|
|unfamiliar / familiar|+2.0 ± 0.7 (6/6)|+1.5 ± 1.5 (5/6)|+4.9 ± 1.3 (6/6)|
|unfamiliar / unfamiliar|−0.0 ± 0.6 (3/6)|+0.6 ± 0.7 (5/6)|+7.8 ± 0.9 (6/6)|

- On problems both have met, memory is far better once there are enough answers to pick the right stored rule. With few answers the network is better.
- Far more experience barely helps memory on anything new (within ± 1 point of the small memory). But on new surfaces the network's lead is no credit to the network: plain conventional arms lead memory by as much.
- Forecasts: "large memory wins familiar/familiar at 16" missed (p = .60); "the network wins unfamiliar/familiar" (p = .60) and "both new-surface cells" (p = .90) hit. They were written after reading the faulty first version, so they count for little.
- The voting rule was kept from the registered run. It assumes 10% errors, which is cautious for scorers this accurate, so a sharper vote could close the 1-point gap at 16 answers.
- *A first version of this comparison is void:* a 32-bit solve was inaccurate and favoured the network ([note](void_float32/README.md)). It was never used in this reading.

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
- **Does the network fit its own training problems?** (post hoc, 12 seeds) The trained surface instances, nearly: at 4, 16 and 64 answers its description alone scores 75.9, 85.1 and 90.7, against 76.2, 85.8 and 91.8 for the same learner *told* the hidden item. The rules, no: memory told the true rules and surfaces scores 89.7 and 96.0 at 16 and 64 answers.
- **Could this network gain on the new kinds at all?** Yes (post hoc positive control, [own code](../../experiments/x10/positive_control.py), forecast first, seeds [2](positive_control_2.txt) and [3](positive_control_3.txt); the review found the same on seeds 1 and 6). Trained on 16 other instances of the *blind* kinds, it beats the best conventional arm on new instances of them by +5.3 and +3.8 (familiar rules) and +3.7 and +3.3 (unfamiliar rules). Trained on the X10 kinds, on the same tasks: −0.2, −0.1, −0.2, −0.1. Both forecasts hit (p = .80 and .85). So the zero is a failure to transfer, not a fault in the test path or the network. Most of that gain is on ringdown, epidemic counts, leaf outline, impedance sweep and, less, spot image; contact distances, neuron rates and ledger digits gain little or nothing even then.
- **Design choices do not explain the zero** (review, one seed, post hoc): other pairings, block scales, context sizes and read-out layers moved it by at most 0.5 points. A linear read-out from 1,000 told examples recovers the hidden item from the description (R² .91 to .999; raw readings .79 to .997). The information is present but not laid out so that 16 answers can use it. Training with a fresh instance at every draw removed the quadratic gain and left new surfaces at zero.
- **Controls.** Shuffled answers fall to 51 to 53 at 16 answers. Giving the network another surface's examples costs 2.1 points on known surfaces (primary seeds) and nothing on new ones: it uses the context where it knows the surface and not where it does not. An untrained network beside raw does not help at 16 answers (at most +0.6). At 64 answers it adds 1.1 to 2.5 points in three corners (12 seeds), and on new surfaces the trained network is no better than it (−0.1 ± 0.3 and −0.2 ± 0.3).
- **Cost.** About 20 million answers and 21 minutes per network with several runs at once (about 6.5 minutes alone, by the review). The conventional arms need none. Memory used 98 million answers and 16 seconds.
- **Not covered.** One problem type (rank items by a hidden key of three attributes). Five unfamiliar rules and eight unfamiliar surfaces from one author. One small network, 2 or 8 kinds of surface, at most 16,000 steps. The blind surfaces have now been used for diagnosis, so a later claim of transfer needs new ones. Eight kinds may be too few for "surfaces in general" to be learned; this run cannot say.

## What it says about the north star
Experience did reshape how a problem was described. Whether that carries to new underlying rules is suggested but not established: it rests on two kinds of surface and a replication that missed its bar. What was learned was knowledge of particular surface instances, and of two kinds whose instances look alike, not skill at finding the structure beneath an unfamiliar one. That second skill is what "seeing new problems differently" needs, and it did not appear here.

## What the review changed
The verdicts stand: the zero on new surfaces, the fired stop rule, the bar met and then missed, and the forecast score. Corrected: "learned its training surfaces" (only the trained instances); the missing middle cells; the 2-of-8 kinds per seed; "more kinds did not help" (true beside raw only); the untrained network at 64 answers; "level on the other six"; "not a general one", which did not hold for familiar rules; and points "available", which treated told x as a ceiling.
