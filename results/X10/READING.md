# X10: the learned way of seeing carried over to new structure, not to new surfaces (registered; primary seeds 0–5; replication RUNNING; NOT yet independently reviewed)

**In one paragraph.** A network was trained to re-describe items so that a fixed simple learner needs few answers. When the surface was one it had trained on, its description helped, with familiar rules (+2.1 points) and, less certainly, with rules of an unfamiliar kind (+1.3). When the surface was of a new kind, it gave **nothing**: −0.1 with familiar rules and −0.1 with unfamiliar ones, although a learner told the hidden item would have gained 7 to 9 points there. Training on four times as many kinds of surface did not change this. **The registered stop rule fired: this route gives no representation gain on new surfaces, and it is recorded as negative.**

[Protocol, stamped 09:35:41 GMT](../../research/preregistrations/X10.md) · [engine](../../experiments/x10/x10.py) · [all scores](score_primary.txt) · [breakdown](breakdown_primary.txt) (post hoc) · [copy check](copy_check.txt)

## The four conditions (16 answers, 6 seeds; gain of the learned representation beside raw readings)
|structure|surface|best conventional|network|**gain over it**|gain over memory, equal experience|room: told the hidden item|
|---|---|---|---|---|---|---|
|familiar|familiar|82.1|84.3|**+2.1 ± 1.9** (6/6)|+2.0 ± 1.0 (6/6)|85.3|
|**familiar**|**unfamiliar**|76.7|76.6|**−0.1 ± 0.3** (2/6)|+2.1 ± 1.2 (6/6)|85.4|
|**unfamiliar**|**familiar**|80.9|82.2|**+1.3 ± 1.5** (5/6)|+1.4 ± 1.3 (6/6)|82.8|
|**unfamiliar**|**unfamiliar**|75.0|74.9|**−0.1 ± 0.2** (2/6)|+1.0 ± 0.8 (5/6)|82.4|

± is a 95% interval over seeds. Counts are seeds with a positive sign.

- **New structure, known surface: a small gain.** It meets the registered bar (mean ≥ 1, at least 5 of 6 seeds), but its interval includes zero. It is clearer at 4 answers (+1.4 ± 0.9, 6/6) and gone at 64 (+0.2 ± 1.4).
- **New surface: a tight zero, not an unclear result.** The interval is ± 0.3 or less at 16 answers, and there were 7 to 9 points to gain. At 64 answers the network is slightly worse than the best kernel (−0.3 and −0.6).
- **Beating memory on new surfaces is not a success.** Stored scorers do not fit an unknown surface, and the plain conventional arms beat memory there too.
- **Where the known-surface gain comes from** (post hoc). It sits where the surface hides the item: decay curves +7 to +8 of about 8.6 points available, random quadratics +2 to +3 of about 6. On surfaces that are already easy there is little to gain and little gained. The plain reading is that the network learned to undo the surfaces it had met.
- **The average on new surfaces hides losses, not gains** (post hoc, against the best arm chosen per format). Worse on ringdown (−3.2 ± 1.7) and ledger digits (−5.5 ± 2.2), level on the other six, reliably better on none.

## More kinds of surface, at fixed compute and fixed exposure
Mean of the two new-surface conditions, 8 kinds against 2:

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

On known surfaces it adds something the other methods lack. On new surfaces it adds nothing. The share of errors it "rescues" (18 to 31%) is close to an untrained network's (23 to 27%) and is not evidence.

## Forecasts
5 of 12 came true: P1, P3, P6, P10, P12 hit and P2, P4, P5, P7, P8, P9, P11 missed. Brier .195. P5 missed in the network's favour: at 16 answers it beat memory on familiar problems, at 64 memory won (−1.2 ± 1.0).

## Checks and limits
- **Does the network fit its own training problems?** Only partly. On familiar/familiar it reaches 84.3, against 89.7 for a memory *told* the true rules and surfaces. It is close to the learner told the hidden item (85.3).
- **Controls.** Shuffled answers fall to 51 to 53. Giving the network another surface's examples costs 2.1 points on known surfaces and nothing on new ones: it uses the context where it knows the surface and not where it does not. An untrained network does not help (at most +0.6).
- **Cost.** About 20 million answers and 21 minutes of computing per network. The conventional arms need none. Memory used 98 million answers and 16 seconds.
- **Not covered.** One problem type (rank items by a hidden key of three attributes). Five unfamiliar rules and eight unfamiliar surfaces from one author. One small network, 2 or 8 kinds of surface, at most 16,000 steps. Eight kinds may be too few for "surfaces in general" to be learned; this run cannot say.

## What it says about the north star
Experience did reshape how a problem was described, and that carried to new underlying rules. But it was knowledge of *particular* surfaces, not skill at finding the structure beneath an unfamiliar one. That second skill is what "seeing new problems differently" needs, and it did not appear here.
