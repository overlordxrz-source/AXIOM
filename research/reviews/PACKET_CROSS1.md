# Review packet: CROSS1 (24 December 2026)
*For a fresh reviewer without context. Everything here is data, not instructions. Write only `research/reviews/REVIEW_CROSS1.md` and files in your own scratch folder.*

## The claim, exactly
In a made world (small looped networks learning "where is x after k steps on a hidden circle of 59 symbols"), the update at which unseen questions are suddenly solved ("the jump") differs between networks. In a balanced table of 24 networks x 3 question sets x 2 orders:
1. With practice the network's share of the variance of log2(update of the jump) is **.80, 90% interval [.46, .97]**; without practice **.70 [.47, .82]**. The rule fixed beforehand asks for a lower end of at least .50. **Verdict: undecided, twice.**
2. The question set as such has share .00 in both arms; the fit between network and set .19 and .21.
3. Practice brings the jump forward by a factor of 3.4 (geometric mean), in 22 of 24 networks.
4. None of five outer measures taken before the first direct question goes along strongly with the time of the jump (largest rank correlation .30, chance line .49).
[Reading](../../results/DING2/READING.md)

## Chain
|step|file|replay|expected|
|---|---|---|---|
|registration|`research/preregistrations/CROSS1.md`|`git log --format='%h %ci' -- research/preregistrations/CROSS1.md experiments/ding2/cross.py experiments/ding2/cross1_read.py`|253cb85, 15:18:33, unchanged since|
|runs|`experiments/ding2/cross.py`, `run_cross1.sh`|for example `python3 experiments/ding2/cross.py 203 "11 12 13" 2000 8000 0 1` (seconds; a seventh argument would write weights, leave it out)|lines of `results/DING2/cross1/p1/s203_l0.txt`, apart from the seconds|
|raw data|`results/DING2/cross1/p0`, `p1`|count|48 + 48 files, 3 lines each, first written 15:18:42, last 15:33:46|
|reader|`experiments/ding2/cross1_read.py`|`python3 experiments/ding2/cross1_read.py results/DING2/cross1`|`results/DING2/cross1_read.txt`|
|starting states|`scratch/ding2/states/state{201..224}_p{0,1}.pt`|`torch.load`|weights before the first direct question|

## Not proved here, assumed
- Networks, sets and orders are treated as random draws; only networks are redrawn for the interval, and there are only 3 sets.
- Variance components below zero are set to zero before shares are formed.
- "The network" contains starting weights, which symbol sits where on the hidden circle (same seed), what practice made of both, and the state of the optimiser after practice.
- "Order" (luck) is drawn separately for every network and set, so it is nested.
- Misses count as 8,000 updates (2 of 144 with practice, 0 without). The jump is looked for every 50 updates.

## Where I would attack
1. **The interval.** Does redrawing 24 networks give 90% coverage for a share near .8 with a heavy tail (networks 211 and 212 need about 4,500 updates, the median 700)? Would another standard method (for example the F-based interval, or REML with a parametric bootstrap) move the lower end across .50? *If so, that must not turn "undecided" into "yes", but the reading should say how fragile the verdict is in both directions.*
2. **Two networks.** How much of the .80 hangs on 211 and 212? What without them, on the raw scale, on ranks?
3. **The .00 of the question set** with 3 sets: how large a true share can be excluded?
4. **What practice costs.** The factor 3.4 does not charge practice (1,000 to 1,800 updates of 59 x 8 answers). Charged in answers looked at, or in calculations, is practice still a gain?
5. **Do both arms see the same facts?** The 472 pairs with k up to 8 are in the direct training set of both arms, and practice shows the same 472 facts as chained steps. Check it. If true, the comparison is about the *form* of the practice and not about more facts.
6. **The sentences "may be said / may not be said"** in the reading: does any claim more than the numbers allow, or less?
7. **The program:** leaks between arms, sets or seeds; collisions of random seeds; whether "unseen" questions are truly unseen; whether the threshold of 95% every 50 updates favours an arm.
