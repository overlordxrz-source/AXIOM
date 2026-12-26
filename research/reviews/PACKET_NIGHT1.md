# Packet for one independent review: FORM1, the text rival of STUDY1, CHAIN1 (27 December 2026)
You did not make this work. Be sceptical: your verdict decides what is passed on. The machine world is explained in [BOXES](../preregistrations/BOXES.md), its review in [REVIEW_BOXES](REVIEW_BOXES.md).

## Claims
1. **FORM1:** showing one exchange (a fourth note that "closes the square") is not enough for Haiku by the rule: 3 of 16 right (nothing shown 0 of 8, said in a sentence 7 of 8). Lead, not planned: the true pair is written down in 7 of 16 tries, in 0 of 8 without.
2. **STUDY1's rival:** on 8 fresh mirror + jump machines layer v0 with the model's own finds is right on 8, plain Haiku with the same finds in words on 2, with the sentence on 3. With the sentence it worked out the pair in 8 of 8 and lacked entries: the lead is in what to ask next.
3. **CHAIN1 A:** chains of steps with exchanged stretches are enough on four machine forms (right 86 to 98 of 100), false ones refused, wrong at most 1 of 100 per false cell.
4. **CHAIN1 B:** on the same 8 machines the layer is right on 8, told Haiku on 0, Haiku told everything on 1.

## Rows to replay
|claim|text with the rule|files|replay|
|---|---|---|---|
|1|`research/preregistrations/FORM1.md`|`results/FORM1/{tries,tries_b}.json`, key `results/BOXES/key.json`|`experiments/boxes/score_extra.py KEY TRIES ANSWERS` (both inside the saved file: `tries`, `answers`)|
|2|`research/preregistrations/STUDY1.md`, last section|`results/STUDY1/{rival.json,rival_key.json,accepted.json}`|the same; layer: `layer.solve` with `study_read.accept`|
|3|`research/preregistrations/CHAIN1.md`|`results/CHAIN1/{chains.json,note_ids.json,cells.txt}`|`cd experiments/boxes; python3 -B chain_read.py ../../results/CHAIN1/chains.json ../../results/CHAIN1/note_ids.json cells N` (100 took 25 minutes; 20 to 30 per cell is enough, better with another seed, or your own machines)|
|4|the same|`results/CHAIN1/{key,told,told_all}.json`, `same8.txt`|`... same8 ../../results/CHAIN1/key.json`|

## Where I would attack
1. "Worked out the pair" (claims 1 and 2) is my reading of the model's words. Count it yourself from the answers, with your own rule, for all tries of both.
2. Is 1 wrong of 100 in the broken cells the true rate, or luck at the limit? Count more broken machines.
3. Wrong answers on true machines: near relatives with fewer exchanges. How often, and does a further test tell them apart cheaply?
4. Does `chain.py` or the making of machines leak the truth into the layer (order of the shelf, seeds, the choice of cases left out)?
5. Is the told rival a fair one? What did it know less than the layer? Did its tool or its server hinder it?
6. Is "thorough searching, not understanding" the right name for the lead?
7. Is the argument in `research/assessments/2026-12-27_LONG_SHELVES_COUNT.md` sound? It stopped a plan.

*Added after the review: claim 3 also had 3 wrong numbers on 400 true machines; in claim 4 "told everything" should read "told the forms". See [REVIEW_NIGHT1.md](REVIEW_NIGHT1.md).*
