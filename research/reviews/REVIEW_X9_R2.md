# Independent review: X9-R2, amortised inference (packet items 1-7), 2026-12-19

Reviewer: fresh agent, no shared context. No existing file was changed. Section reviewed: X9-R2 of [READING.md](../../results/X9/READING.md) as of d2c6518. Accuracies are in points. "Seed interval" is a t 95% half width over seeds. "Key interval" is 1.96 standard errors over test rules with the trained networks held fixed, so it leaves out training noise. Everything under "new runs" is **post hoc**.

## Verdicts

|claim|verdict|one line|
|---|---|---|
|1. Table, per-seed differences, forecasts, Brier|**established**|All recompute. "It never matched the search" is too broad: it holds on unfamiliar rules, not on rework at low label counts.|
|2. No leak|**established with caveats**|No leak found that changes a result. But role-renamed copies of the test rules were *not* removed (253 of 360 test rules have one among the 16,384), and the 95% cut was measured on only 1,500 pairs, so on fresh pairs surviving rules reach up to 96.4%. The packet's "including role swaps" holds only for Johnson, Weitzman and rework.|
|3. Fairness; "beats logs narrowly"; "stored rules beat the network"|**established with caveats**|Log inputs do not help the network. The lead over logs is real in direction (every network trained, old and new); the 2-point bar is not resolved. "Stored rules beat the network" is true for 1,024 and 16,384 rules and **reversed for 64**.|
|4. "More experience barely helped"|**number established, reading not established**|The network does not fit even its own training rules, so this run cannot show what more experience is worth. Doubling the training did not repair it.|
|5. Johnson, Weitzman, rework against logs|**Johnson and Weitzman established; rework not resolved**|Rework: -0.35 +- 0.98, one seed positive.|
|6. Cost, E7|**not established**|The search timer leaves out answering the questions, while the network timer includes it. With that included, break-even falls *below* 20,000. With duplicate rules merged it rises far above. E7 has no stable answer.|
|7. H3-See paragraph|**claims more than was shown in two places**|"Directly readable" fails the standard used for R0 and R1; "copy of what stored rules already give" is wrong at 64 rules. "Cheaper" holds per problem, but against the stored-rule vote training pays back only after about 21,000 to 74,000 problems.|

## Evidence computed by me

### a. Recomputation (claims 1, 5)
Own code, raw files: 3 x 1,080 result rows, no duplicates, no values out of range. Every entry of the table, the per-seed differences, the four hits (E1, E2, E8, E9) and the Brier score (.2078) reproduce. I regenerated the evaluation stream and replayed the full vote for 21 problem-by-label cells per seed: 63 of 63 exact.

|network (16,384) minus|16 labels|per seed|
|---|---|---|
|logs, unfamiliar rules|+2.08 +- 1.78 (key interval 0.56)|+2.13, +2.77, +1.34|
|12 features|-0.96 +- 0.83|-0.72, -0.82, -1.34|
|vote, same 16,384 rules|-2.11 +- 1.84|-1.44, -1.98, -2.91|
|vote, same 1,024 rules (1,024-rule network)|-1.41 +- 1.84|-0.57, -1.67, -1.98|
|**vote, same 64 rules (64-rule network)**|**+2.60 +- 3.15**|**+3.67, +2.93, +1.20**|
|logs, Johnson|-6.46 +- 1.56|-6.79, -5.74, -6.86|
|logs, Weitzman|-1.91 +- 0.73|-2.16, -1.59, -1.99|
|logs, rework|-0.35 +- 0.98|-0.63, -0.52, **+0.10**|

- Johnson against logs is negative in all three seeds at all six label counts, as stated.
- E1 passes by 0.08 points with a seed interval of 1.78. E2 passes on a last step of +0.16 (1,024 to 16,384).
- The 12 features lead only from 16 labels. At 2, 4 and 8 labels the two are level (+0.1, -0.1, +0.2); at 64 the features lead by 3.3.
- "It never matched the search" is false outside the unfamiliar rules: on rework the network is above the full vote at 2, 4 and 8 labels (+0.8, +1.8, +1.7) and on Weitzman at 4 and 8 (+0.5, +0.2). All of these are inside seed noise, so "level" is the fair word there.

### b. Leak audit (claim 2)
Universes regenerated; agreement measured on 20,000 fresh pairs.

- **What the filter enforces.** Agreement below 95% *on 1,500 pairs*, either sign. For the test rules it checks the original column order only; for Johnson, Weitzman, rework and "two holding costs" it checks all six orders. On fresh pairs the closest surviving rule in the 16,384 agrees with a test rule at median 94.7 to 95.0% and at most **96.4%**. 152 of 360 test rules still have a trained neighbour at 95% or more, 39 at 95.5%, 3 at 96%.
- **No exact copy, either sign, in the same column order** (0 shared orderings on 512 pairs).
- **Role-renamed copies of test rules remain:** 81, 99 and 73 of 120. They are the same formula with the columns renamed. They do not explain the result: without them the network leads logs by +1.8 +- 1.2 (key interval, 107 rules), with them by +2.2 +- 0.6. (Rules without a renamed copy are easier for every arm.)
- **Standing depends on having a close trained neighbour.** Splitting the 360 test rules into thirds, farthest to nearest trained rule, the network minus the 12 features goes -2.5 +- 1.1, -0.7 +- 0.6, +0.1 +- 0.7, and minus logs +1.7 +- 1.0, +1.9 +- 0.9, +2.5 +- 1.0 (key intervals).
- **Johnson.** No rule in the training pool is above 95.9% in any column order. The closest are of the type (U/u)-(U/v) (seeds 0 and 2) and (u-v)/(u*v) (all seeds). The vote over the same trained rules beats logs on Johnson at 16 labels (88.4 against 86.8). So "outside its grammar" does not by itself explain the network's loss there.
- **Weitzman and rework are exactly in the grammar** (v-(u/w) and u/(v*W) agree on 100% of pairs). They were removed from training (closest left 95.1% and 92.9%) but they are not outside tests. The reading does not say so.
- **Constant rules:** excluded from test, training and votes by the balance filter. No test rule changes order by rounding (32- against 64-bit, none above 0.1% of pairs).
- **Order:** questions and evidence are shuffled for the arms that could use it; the constant key scores 49.5 to 50.5. The network is told which item won, which is the label and not a leak.
- **Duplicates.** The 16,384 "rules" are 4,275 to 4,441 distinct orderings, the 1,024 are 769 to 840, and the 120 test rules are 94 to 103.
- **The swapped control is contaminated on the held-out families.** "Another problem" is the previous one, and in 26 of the 171 cases with a predecessor from the same family that is the same rule in the same column order (group means at 16 labels 72 to 92). This explains Weitzman's 57 in the score file. The control is clean for unfamiliar rules, which is what E8 scores.

### c. New runs (claims 3, 4; post hoc)
Shipped training function; seeds 0 to 2 evaluated on the regenerated problems and compared with the **recorded** scores. I did not retrain a shipped network at 12,000 steps on the same seed as a control, so "against the shipped network" rests on the recorded numbers.

|variation|against logs, 16|against the shipped network|against the vote over 16,384 rules|
|---|---|---|---|
|log x and log(1-x) added to the inputs, seeds 0, 1, 2|+1.65, +1.84, +1.53|-0.48, -0.93, +0.18|-1.92, -2.91, -2.73|
|fresh seed 3, shipped setup|+1.61|-|-2.60|
|24,000 steps, 16,384 rules, seed 1|+1.59|**-1.18**|-3.16|
|24,000 steps, 64 rules, seed 1|+2.88|-0.17|-1.86; +2.76 against the vote over its own 64 rules|

- **Nothing reversed the lead over logs, and nothing reached the vote over 16,384 rules.** Over the four seeds of the shipped setup the lead is +1.96 +- 1.00, just under the 2-point bar. With log inputs it is +1.67.
- On Johnson every variation still loses to logs at 16 labels, by 5.2 to 7.2.
- **Are the 12 features favoured by construction?** Only partly. On the 305 test rules containing + or - the network minus the features is -0.8 +- 0.5 and minus logs +2.4 +- 0.6; on the 49 pure product or ratio rules using 1-u, 1-v or 1-w, whose order is exactly linear in the features, it is -2.0 +- 1.5 and +1.2 +- 1.5 (key intervals). Some of the 305 are also linear in the features, so this does not remove the advantage fully.
- **The vote is essentially the network's own training target** (reasoning, not a run). Training draws rules uniformly from the pool with noiseless answers, so the best possible one-look answer on that pool is the vote among the pool rules that fit the evidence (the scored vote also admits reversed rules). "Remembering beat compiling" therefore measures how far this network falls short of its own optimum. It is not a general finding about memory against compilation. At 64 rules the pool describes the test rules poorly, and the network generalises better than the exact vote.
- **The network underfits.** On its *own* training rules, at 16 / 64 labels:

|seed (log-input networks)|network|vote over the same rules|logs|
|---|---|---|---|
|0|83.7 / 86.9|92.3 / 99.6|83.7 / 86.0|
|1|82.4 / 85.8|92.9 / 99.6|81.1 / 84.5|
|2|84.8 / 87.0|93.6 / 99.7|83.0 / 86.0|

  The shipped input form does the same (fresh seed 3: 84.0 / 86.7). It is no better on rules it trained on than on unfamiliar ones, so the limit is the network or its training, not a shortage of rules.
- **Twice the steps did not help.** At 24,000 steps on seed 1 the 16,384-rule network is 1.3 points *below* the 64-rule one (key interval 0.7). One seed only. Changes of about a point between trainings are ordinary here, as large as the whole 64-to-16,384 gain.

### d. Cost (claim 6)
In `amortise.py` the `search` timer stops after the evidence is scored. Answering the 400 questions (`Sq = allsign(qa_, qb_)` and the vote) is outside every timer, and `retime_amort.py` repeats this. The network's time does include the 400 answers. I re-timed with process CPU time on a loaded machine (60 problems of seed 0; training 1,025 s, extrapolated from 400 steps):

|what is charged to the rival|pooled median|mean over problems|16 labels only|
|---|---|---|---|
|shipped timer (no answers)|27,415|17,486|21,463|
|full vote, answers included|**7,169**|**4,602**|**14,157**|
|full vote over distinct orderings, answers included|94,604|58,998|189,069|
|vote over the 16,384 stored rules, answers included|34,440|21,262|73,526|
|logarithms + learner|298,169|482,510|276,935|

- The first row reproduces the reading's 20,441 to 26,461, so the method agrees with theirs. My training time is 1,025 CPU seconds against their 335 to 441 s, because the machine was busier; only the ratios carry over.
- Per problem the network took 2.3 ms, the stored-rule vote 32 ms, the logarithm learner 5.8 ms (pooled medians).
- The third row merges the 85,614 non-constant forms into 6,691 distinct orderings and weights each by its count. It gave the same answer on every question tried. Finding the duplicates is a one-off cost not charged here.
- My view, post hoc: total cost needs the mean, not the median. The recorded run gives 38,885 by the mean against 65,794 by the median.
- So E7 is a miss as scored, a hit if the search has to answer, and a clear miss against a search that skips duplicates. It should carry no weight. Brier is .208 as scored (4 of 9) and .152 (5 of 9) if E7 is counted a hit.

## Required corrections (exact wording)

1. **Cost paragraph.** Replace everything from "E7 (pays back within 20,000 problems) missed" to "at 16 labels." with: "E7 (pays back within 20,000 problems) was scored a miss at 65,794 problems, but **it is not decided**. The search timer left out answering the questions, while the network's included it. Re-timed by the reviewer with answers included, break-even is about 4,600 to 14,200 problems, which would be a hit. If the search skips duplicate rules, which changes no answer, it is about 59,000 to 189,000. Against a vote among the 16,384 stored rules it is about 21,000 to 74,000. None of these is a like-for-like payback: at 16 labels the network is 6.7 points less accurate than the full search and 2.1 less than the stored-rule vote." Add to the forecasts line: "E7's miss depends on what the timer covers; counted as a hit, the score would be 5 of 9 and Brier .152."
2. **"Remembering the rules beat compiling them."** Replace with: "**With many stored rules, remembering beat compiling; with few, compiling won.** At 16 labels on unfamiliar rules a vote among the same rules is 2.1 points better at 16,384 rules and 1.4 at 1,024, but 2.6 *worse* at 64 (+-3.2 over seeds; all three seeds agree in sign at each size). On Johnson the vote is better at all three sizes (8.1 at 16,384). The vote is essentially the best possible answer on the rules the network was trained on, so this measures how far the network falls short of its own target."
3. **"More experience barely helped."** Add: "This does not show that more experience is worthless. The network scores only about 84 at 16 labels on the rules it was trained on, where a vote among them scores about 93. It is limited by its form or its training, and doubling the steps did not help (reviewer, one seed). The 16,384 rules are also only about 4,300 distinct orderings."
4. **Opening answer.** Replace "It never matched the search it was meant to replace." with "On unfamiliar rules it stayed below the search it was meant to replace at every label count."
5. **Filter sentence.** Replace "Training rules that agree with ... were removed." with: "Training rules that agreed with a test rule (same column order) or with Johnson, Weitzman or rework (any column order) on 95% or more of 1,500 sampled pairs, either sign, were removed. On fresh pairs the closest rule left agrees up to 96.4%. Copies of a test rule with its columns renamed were not removed: 253 of the 360 test rules have one. Without those rules the lead over logarithms is +1.8 +- 1.2 (over rules, networks fixed)."
6. **Weitzman and rework.** Replace the last sentence of the Johnson bullet with: "Weitzman and rework can be written exactly in the grammar, so they are removed rules and not outside tests. On Weitzman the network is below logarithms at 16 labels (87.9 against 89.9); on rework the two are level (87.7 against 88.1, one seed of three the other way)." Add after the Johnson numbers: "A vote among the same trained rules beats logarithms there (88.4 against 86.8), so the grammar alone does not explain the loss."
7. **Logs bullet.** Add: "The 2-point bar is not resolved: the 95% interval over seeds is +-1.8, and with a fourth seed (reviewer) the mean is +1.96 +- 1.0. Giving the network logarithms as inputs did not help."
8. **H3-See paragraph.** Replace with: "**For H3-See.** A network can learn to turn a few answered comparisons into answers in one pass, without fitting or search. On new rules from its own grammar it was about 2 points better than logarithms and no better than 12 hand-made features; on Johnson it was clearly worse than logarithms. By the standard used for R0 and R1 it is **not** 'directly accessible': at 2 to 4 labels it is level with the 12 features. With 64 rules it did better than a vote among them; with 1,024 or more it did worse. Scrambled or undiverse experience was not tried here. This is not evidence of seeing a new kind of problem better."
9. **Control bullet.** Add: "On Johnson, Weitzman and rework this control is contaminated: in 26 of 171 cases the 'other' problem was the same rule in the same column order."

## Read or inferred, not computed
- Forecasts were committed at 02:26 and the scorer at 02:29, before the raw outputs at 03:39 (git times). I did not verify the timestamps by other means.
- `Net()` for the untrained arm is built before any seed is set, so it is probably the same network in all three seeds. It is one draw, not three. No claim depends on it.
- The docstring's ">= 95% of pairs is removed" has the same limits as correction 5. Testing only the original column order for test rules may have been deliberate; the packet's wording suggests otherwise.

## Not checked
- Larger or different networks, other learning rates, and training beyond 24,000 steps. The cause of the underfitting (size, pooling or optimisation) is open.
- 24,000 steps on more than one seed; fresh seeds beyond one (a planned seed 4 was stopped to save time).
- The shipped networks themselves: their weights were not saved, and I did not retrain seeds 0 to 2 in the shipped form. The own-training-rule test used log-input networks and one fresh shipped-form seed.
- Timing on a quiet machine. Other jobs were running throughout; ratios are more reliable than seconds.
- Budget: my runs took about 75 minutes of wall time because the machine was shared, against the 45 allowed, with at most three of my processes at once.
- R0, R1 and everything outside the X9-R2 section. Commits for X9-R2c and X10 landed during this review and were not read; READING.md, the code and the raw X9-R2 files were unchanged since d2c6518 when I last checked.
