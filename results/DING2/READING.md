# Before the Ding II: readings (24 December 2026)
Small world: a hidden circle of 59 symbols, question "where is x after k steps?", a looped network with two loops for the direct questions. Unseen questions are failed for a long time and then suddenly solved ("the jump"). Practice rounds: [first](practice1/NOTE.md), [second](practice2/NOTE.md).

## CROSS1: who decides when the jump comes? (registered; run and, by the author's account, scored once; **[reviewed](../../research/reviews/REVIEW_CROSS1.md): established with caveats**; the reviewer's last two checks were cut off by the usage limit)
[Registration](../../research/preregistrations/CROSS1.md) · [reader output](cross1_read.txt) · raw files `cross1/`. Run by the other account from 15:18 to 15:33 after its registration commit (253cb85); raw files committed unread (1e5ad4b), then scored once by this account. 288 runs, no errors.

|share of the variance of log2(update of the jump)|with practice|without practice|
|---|---|---|
|the network (with practice: its state after *one* practice run) *(90%, networks redrawn; such intervals cover the truth in only 65 to 86% of tables like these)*|**.80** [.46, .97]|**.70** [.47, .82]|
|which 2,000 questions it gets|.00|.00|
|how well *this* network and *these* questions fit|.19|.21|
|luck of the order|.01|.09|
|runs at the cap of 8,000|2 of 144|0 of 144|
|median jump|700|3,000|

**Verdicts by the rules fixed beforehand.**
- **Q1 (with practice) and Q2 (without): undecided.** The rule asks for a lower end of at least .50; it is .46 and .47. ~~Missed by a hair, and~~ A miss ~~all the same~~. *(With practice the verdict hangs on 2 of 144 runs, network 204 on set 12; other methods put the lower end at .13 to .68. Without practice at .50 to .55.)* No networks are added.
- **Q3 is not read** (it needs two yeses). For the record: rank correlation of the networks with against without practice .34 [.02, .58], between the two limits.
- **Q4: no visible measure with a strong correlation found among 24 networks** (held-out loss, margin, training loss, size of the weights, length of practice; largest .30, chance reaches .49).
- Secondary: practice brings the jump forward 3.4 times (geometric mean), in 22 of 24 networks. *Uncharged; with practice charged by calculation 2.7 times [2.3, 3.2], by answers looked at 2.2, by updates 1.45. Scrambled practice helped as well in the trial.* Among the 22 networks without a miss the share is .95 with practice *(without network 204 also .95, without 211 and 212 .53)*.
- Forecasts: #102 to ~~#105~~ #104 missed, #106 hit; *#105 (odds .30) did not happen, as its odds said.*

~~What may be said. The estimates agree with the practice round (.86): most of the difference in timing sits in the state of the network, none in the choice of questions as such, a fifth in the fit between the two. Both arms point to the starting weights as one source: without practice, starting weights are all that a network brings. That half of the difference or more is settled there is likely and *not established*.~~
*Replaced after review:* **What may be said.** The network's state holds the largest part in the estimates; at least half is not shown. No effect of the question set was seen; up to .18 is not excluded, and the sets overlapped by 68%. With practice, three quarters of the "fit" is one network. **With practice the .80 is not the starting weights:** repeated practice of the same starts splits it into about .43 start and .37 accident of the practice run (reviewer, exploratory). Without practice the start matters beyond doubt.
**What may not be said.** That practice "sets" or "keeps" the order (Q3 not read). That the network "knows" anything before the first question: a head start is not a solution. That nothing shows beforehand: only five outer measures were tried.

## ORIGIN1: what the accident of practice is, and an ordinary repair (registered, run and scored once, 24 December 2026; **[reviewed](../../research/reviews/REVIEW_ORIGIN1.md): numbers confirmed, three conclusions corrected below**)
[Registration](../../research/preregistrations/ORIGIN1.md) · [reader output](origin1_read.txt) · raw files `origin1/` (committed unread). 40 fresh starts, two practised twins each, 520 runs, no errors. "Slow" = later than 1,500 updates or never within 2,000.

|what is done at the change from practice to direct questions|median time|slow|
|---|---|---|
|nothing (own memory of the optimiser)|750|17 of 80|
|memory exchanged with the twin's|see Q1||
|memory wiped (fresh optimiser)|never within 2,000|48 of 80|
|memory set to size 6|750|1 of 80|
|memory wiped, old weights once times .3|400|6 of 80|
|memory wiped, weight decay 4 instead of 1|450|3 of 80|
|*no practice at all*, weight decay 4|800|0 of 40|

- **Q1, yes:** ~~the time follows the memory, not the weights,~~ *the difference **between twins of one start** follows the memory, not the weights,* in 9 of 9 starts whose twins differ at least twofold (p = .002). *The other 31 of 40 starts cannot be read. The start itself still matters much: with a fresh optimiser the times of twins correlate .93.*
- **Q2, Q3, Q4, yes:** each repair removes most slow runs (p at most .0001). *For Q3 and Q4 the comparison is a wiped memory, which itself makes networks slow (48). Against doing nothing (17 slow) both still help: 6 and 3, p = .003 and .002.*
~~Q5, yes, but small: with decay 4 on both sides and practice charged by calculation, practice is cheaper in 28 of 40 starts, by a factor of 1.10 only (p = .008). Most of the "practice brings it forward 3.4 times" of CROSS1 was a badly set ordinary dial. The decay was chosen on practised networks, so the unpractised ones may gain from their own best value; then practice may not pay at all.~~
- *Replaced after review:* **Q5, yes by its rule, but only for the pair 4 against 4:** 28 of 40 starts, factor 1.10 [.97, 1.24]. **Give each side its own best ordinary settings and practice no longer pays** (reviewer, tuned on starts 601 to 610, tested on 611 to 630, practice charged): own best decay .81 [.68, .98], 6 of 20; decay and step size .26 [.24, .28], 0 of 20. *Like with like, practice speeds up 3.4 times uncharged at the old settings and 1.56 with decay 4; charged 2.7 and 1.10.*
- **The step size is the strongest dial** *(reviewer; repeated with separately written code on six new networks, [lines](inside/origin/tuned_check.txt)).* Without any practice, decay 2 and step size .02 bring 95% on unseen questions after about 70 updates (decay 4, old step size: 660 to 1,040). **The wait itself nearly goes away:** seen questions right at 60 to 90, unseen ones at 70 to 90. Scrambled answers are never learned (0 of 6; unseen .01 to .03 where chance is .02).
- Secondary: decay 4 is earlier than the memory repair (factor 1.50, 33 of 39 starts), not earlier than shrinking once (factor .91). Restarting with another twin after 1,000 updates costs more, all charged (mean 1,356 against 770).

~~In plain words. During practice the training jolts now and then. A jolt leaves large remembered step sizes, and these hold the old weights still for a while, during which weight decay shrinks them. Whether practice happens to stop soon after a jolt decides whether a network is fast. A nudge of one part in a million only moves the jolts. So the sensitivity is real and its cause is ordinary: optimiser memory and size of the weights. No hidden understanding needs to be assumed.~~
*Replaced after review:* **In plain words.** During practice the training jolts now and then: the loss leaps 13 to 170 times. A jolt leaves large remembered *gradients*, which make the following steps *small*. That holds the old weights nearly still for a while, and meanwhile weight decay shrinks them. In most slow runs both are needed (hold and shrinking 16 of 17 rescued, hold without shrinking 6, one shrink of the same size without hold 2). When practice stops long after a jolt, slowness becomes a *risk*: memory of 4 or more, 0 of 31 slow; below 4, 17 of 49. A nudge of one part in a million moves the jolts. **So the sensitivity is real and an ordinary cause carries it.** Open: whether the full memory helps by protecting what practice built from being overwritten.
~~Rounding is not the cause: in double precision jolts come as often and the nudge moves them as much.~~ *Corrected the same evening after a recount:* **Rounding does not make the jolts, but it acts like a nudge** (exploratory, ten used starts, [lines](inside/origin/double/)). In double precision, from the same starting numbers, there are 2.6 jolts per 1,000 updates against 3.0. Changing the precision alone shifts them and turned one network from 800 to never and another from never to 1,150. The nudge itself moved less in double precision (memory 1.27 against 2.18, time .18 against .42, twofold 0 against 3 of 20); ten starts are too few to call that a difference. A [2026 preprint](https://arxiv.org/abs/2605.06152) reports that such spikes vanish in double precision elsewhere; not here.
**What may not be said:** that nothing is learned in practice (which wave wins does follow its content, exploratory); that this holds for large models; that a system steered itself. The doses cost about 150 development runs, charged nowhere.
