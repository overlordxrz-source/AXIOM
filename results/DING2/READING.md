# Before the Ding II: readings (24 December 2026)
Small world: a hidden circle of 59 symbols, question "where is x after k steps?", a looped network with two loops for the direct questions. Unseen questions are failed for a long time and then suddenly solved ("the jump"). Practice rounds: [first](practice1/NOTE.md), [second](practice2/NOTE.md).

## CROSS1: who decides when the jump comes? (registered; run and scored once; **not yet reviewed**)
[Registration](../../research/preregistrations/CROSS1.md) · [reader output](cross1_read.txt) · raw files `cross1/`. Run by the other account from 15:18 to 15:33 after its registration commit (253cb85); raw files committed unread (1e5ad4b), then scored once by this account. 288 runs, no errors.

|share of the variance of log2(update of the jump)|with practice|without practice|
|---|---|---|
|the network (its state before the first direct question)|**.80** [.46, .97]|**.70** [.47, .82]|
|which 2,000 questions it gets|.00|.00|
|how well *this* network and *these* questions fit|.19|.21|
|luck of the order|.01|.09|
|runs at the cap of 8,000|2 of 144|0 of 144|
|median jump|700|3,000|

**Verdicts by the rules fixed beforehand.**
- **Q1 (with practice) and Q2 (without): undecided.** The rule asks for a lower end of at least .50; it is .46 and .47. Missed by a hair, and a miss all the same. No networks are added.
- **Q3 is not read** (it needs two yeses). For the record: rank correlation of the networks with against without practice .34 [.02, .58], between the two limits.
- **Q4: no visible measure with a strong correlation found among 24 networks** (held-out loss, margin, training loss, size of the weights, length of practice; largest .30, chance reaches .49).
- Secondary: practice brings the jump forward 3.4 times (geometric mean), in 22 of 24 networks. Among the 22 networks without a miss the share is .95 with practice.
- Forecasts: #102 to #105 missed, #106 hit.

**What may be said.** The estimates agree with the practice round (.86): most of the difference in timing sits in the state of the network, none in the choice of questions as such, a fifth in the fit between the two. **Both arms point to the starting weights as one source:** without practice, starting weights are all that a network brings. That half of the difference or more is settled there is likely and *not established*.
**What may not be said.** That practice "sets" or "keeps" the order (Q3 not read). That the network "knows" anything before the first question: a head start is not a solution. That nothing shows beforehand: only five outer measures were tried.
