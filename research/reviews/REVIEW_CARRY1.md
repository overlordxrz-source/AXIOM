# Review of CARRY1 by a fresh agent (26 December 2026, 20:25)
*Text of the agent unchanged. It judged [READING.md](../../results/CARRY1/READING.md) as it stood in commit 9275aed. [Its programs](../../results/CARRY1/review/). Its main findings were confirmed with [own finer grids](../../results/CARRY1/finer/).*

## Verdict
DO NOT RELY ON IT AS WRITTEN. The arithmetic is right, but the main conclusion is wrong beyond the one size in the table.

What holds: my own solver shares no code with theirs and was built from the definition. It reproduces every worst-case row of the main table on their grid: best values, sets of best first queries, opening loss and copying loss. It also reproduces the average-yardstick row on 9 values. The leaf losses are right, the spread bound is proved, and the statements about Astra's pair (1/5, 3/13, 15/13, 65/63) are correct.

What fails:
(1) 'Only the budget moves the best first query' is false in the same family. At five values the average yardstick moves it: one read, {1} becomes {2}; three reads, {1,3} becomes {3}. A threshold known beforehand also moves it: five values and three reads, {1,3} becomes {2,3,4}; seven values and three reads, {1,3} becomes {4}. Their own program confirms the five-value cases when asked.
(2) 'Weights do move the first query, 1.25 to 1.33' and '1/3 weights add a first query' are effects of very coarse grids. Both vanish on finer grids, and for 1/2 and 1/3 weights they contradict the F010 theorem the reading cites.
(3) '6% for one more query' is a grid effect. The true figure in the continuous game is 1/9, about 11%, and their own other files show 11% to 40%.
(4) 'Whole old method unchanged' is not what was computed. Only the reading plan is kept; the final answer is chosen afresh and perfectly for the new task.
(5) A row fixed before the run (equal weights) and a computed number (one more query, up to 2.00) are missing from the reading. Both weaken its message.

What survives: in this toy family, changing the question (insertion, reconstruction, weighted sum) or drawing the slot at random left the best first query unchanged at every size I tried, up to eight values. The budget moves it. The later steps can cost something. The short list of three questions 'For HRLR' is a guess, not a result of this table.

Limits of this review: small sizes and finite grids. The continuous values were worked out by hand for four values and checked on grids that include the critical points. I ran their program only to confirm three five-value average cases and one known-threshold case; it wrote no files. My scratch programs are in /private/tmp/claude-501/s/723110316957/scratchpad/carry_review/.

## Findings
1. **results/CARRY1/READING.md, points 1 and 2: 'Neither the question asked, nor the yardstick, nor when the threshold is known moves the best first query' and 'The one thing that moves the first query is the budget'. The commit title of 9275aed says the same.** (wrong)
   This holds at n=4, K=2 and fails at five values in the same family.

Average yardstick: n=5, K=1 moves the best first query from {1} to {2}. The old first query then loses 1.4%, 2.6%, 3.3% and 3.7% on grids of 9, 13, 17 and 21 values, so the effect grows with the grid. n=5, K=3 moves {1,3} to {3}, with first query 1 losing 2.4% to 3.4% on five grids from 9 to 17 values. n=6 with K=1 and K=3 behaves the same way.

Threshold known beforehand: the task becomes a halving search. At n=5, K=3 the set {1,3} becomes {2,3,4}, and old first query 1 has a positive loss where the best is 0. At n=7, K=3 it becomes {4}, which shares nothing with {1,3}.

Their own carry.py gives the same answer for the five-value cases I put to it: (5,1) on 9 and 13 values and (5,3) on 7 values for the average, and (5,3) with threshold 7/16 known. The follow-up program never tested the average, and it printed 'best is 0 on this grid, no ratio' for exactly the known-threshold case where the first query moves. That zero is real, not a grid effect.

The reading's own control row (weights reversed: first query 3, loss 2.22) also contradicts 'the one thing'.
   *Repair:* Mark both sentences as withdrawn and say why. Replace with: 'At four values and two reads only the budget and reversed weights moved the best first query off 2. At five values the average yardstick and a threshold known beforehand move it too. Changing the question (reconstruction, weighted sum) or drawing the slot at random did not move it at any size tried.' Add the average and the known-threshold sets to the other-sizes table. The missed forecast on the yardstick (.55) needs a note that it comes true at n=5.

2. **READING.md, 'What it does not say': 'Five values gave the same picture where it could be computed (three queries: also 1/3 weights add a first query; four of five read: weights do move the first query, 1.25 to 1.33)'. Source: more_5_3_8.txt and more_5_4_6.txt.** (wrong)
   Both exceptions are pure grid effects. At n=5, K=3 with 1/3 weights the set is {1,2,3} only on the 9-value grid. On 17, 25, 41 and 61 values it is {1,3}, and first query 2 loses 7% to 10%. At n=5, K=4 the original 1/2 weights show {1,2,4} only on the 7-value grid. On 13, 19 and 25 values it is {2,4}, the same as for 1/3 and 2/3 weights. So the weights moved nothing; the old game had a false extra tie at query 1.

For 1/2 and 1/3 weights this also contradicts the F010 theorem cited in point 1, which says the set depends only on the number of queries. The author's own reviewed file (REVIEW_PROP1_TWOBATCH.md, row 2) already lists {2,4} for (5,4). 'Five values gave the same picture' is wrong for a second reason: see the finding on points 1 and 2.
   *Repair:* Withdraw the bracket. Say: 'On very coarse grids (7 and 9 values) extra ties appear; they vanish on finer grids, as the theorem requires.' Rerun the n=5 cases with K=3 and K=4 on at least 13 to 17 values, into new files, and leave the old logs in place.

3. **READING.md, point 2 'costs little: 6% for one more query', and the table row 'one more query, 1.06'** (wrong)
   1.0625 comes from the 24-value grid. In the continuous game the loss is exactly 10/9 = 1.111: after first query 2 the worst answer is 1/9, giving 1/72 against the best 1/80. My grids with 61 and 91 values give 1.104 and 1.111.

Their own other files disagree with 'costs little' as well: 1.25 for n=3 (one read to two), 1.111 for n=5 (two to three), 1.400 for n=5 (three to four; on finer grids the worst old opening costs about 1.17 to 1.24). One query fewer costs 57% in the same table. The sentence that plays the effect down rests on the smallest number available.
   *Repair:* Replace with: 'One more query costs 11% in the continuous game at four values (6% on this grid), 10% to 25% at the other sizes, and one query fewer costs 57%.' Drop 'costs little'.

4. **READING.md, table column 'whole old method unchanged'; carry.py, function carry (leaf value new.V)** (overclaims)
   Only the old READING PLAN is carried over. The final answer (which slot, which estimate) is chosen afresh and perfectly for the new task. For reconstruction and the sum that is unavoidable, because the answer is a different kind of thing. For a known threshold it changes nothing. For the other rows the column title is untrue.

Random slot: keeping the old fixed slot rule gives (3/104)/(3/176) = 1.69 in the continuous game (1.76 on their grid), not 1.07 to 1.10. Average yardstick on 9 values: 1.11 to 1.20 with the old slot rule kept, not 1.04 to 1.13. For 1/3 weights at n=4, K=2 it should make no difference, because the loss comes from the unread first value, where the slot rule is the same. With two unread values the kept slot rule alone costs 5%.

The bottom of each range is also not blind copying. It is the old best method that happens to suit the new task best, and picking it requires solving the new task.
   *Repair:* Rename the column 'old reading plan kept, final answer chosen perfectly for the new task'. Add the true whole-method figures for the random slot (1.69) and the average (1.11 to 1.20). Say that the lower number needs knowledge of the new task and the upper number is the guaranteed one.

5. **READING.md, table and point 4: 'When what is known, and how fast weights fall, cost far more (2 to 8 times) than changing the question'** (overclaims)
   Weights: the rule fixed before the run listed equal weights as a case. It was computed (table.txt: first queries {1,2,3,4}, copying 1.000 to 1.026) but is missing from the reading without a word. It is the cheapest change of all and contradicts point 4. Weights 2/3 cost 1.19 to 1.22, less than the weighted sum's 1.41. At n=5, K=3 the 1/3 weights cost 1.13 to 1.29 against 1.00 to 1.22 for the sum. Only the 1/3 weights at n=4 reach 2.

Known threshold: at t = 0.2, 0.3 and 0.4 the table gives 1.00-1.23, 1.00-1.33 and 1.13-1.50, about the same as the sum. Over 99 evenly spaced thresholds, about 65% cost at least 2.

The wording is also ambiguous. The factors 2 to 8 are losses against the best, not '2 to 8 times more than changing the question'.
   *Repair:* Put the equal-weights row into the table and say it was left out. Rewrite point 4: 'A threshold known beforehand costs a factor of 2 or more for about two thirds of the thresholds, and little for thresholds between about 0.2 and 0.45. Weights falling by 1/3 cost a factor of 2 at four values; equal weights or weights falling by 2/3 cost no more than changing the question.'

6. **READING.md, table row 'one more query', last column '–'** (gap)
   The program computed this number (table.txt: 1.062 to 2.000), and the reading prints a dash as if it did not exist. It means that an old best plan, followed by the best possible extra read, can lose a factor of 2. That does not fit 'costs little' in the text. For one query fewer the dash is right.
   *Repair:* Print 1.06 to 2.00, with the continuous values 1.11 to 2.00.

7. **research/preregistrations/CARRY1.md, 'What would make me drop the idea of a short list: the objective costs as much as the others', against READING.md, 'For HRLR'** (gap)
   The reading never scores its own stop condition, and by the table it is at least partly met. Changing the question to the weighted sum costs 1.06 to 1.41. That is more than the random slot (up to 1.10), the average (up to 1.13), equal weights (up to 1.03), 2/3 weights (up to 1.22) and the opening loss of one more query (1.06). Only 1/3 weights, some known thresholds and the budget cost more.

The reading still offers a short list of three questions, and the list leaves out the yardstick, which does move the first query at n=5. Nothing in the table shows that these three questions predict the loss.
   *Repair:* Score the stop condition openly, for example 'partly met: the weighted sum costs as much as several other changes'. Label the three questions 'a guess to be tested', and add the yardstick or say why it is left out.

8. **READING.md, table, all copying-loss figures (their grid: 21 even steps plus 3/13, 11/50 and 3/14)** (unclear)
   Several figures depend on which grid points exist. Continuous values from my run with the critical points included, theirs in brackets:
- reconstruction 1.154 to 1.154 (1.10 to 1.15)
- weighted sum 1.090 to 1.410 (1.06 to 1.41)
- random slot 1.058 to 1.058 (1.07 to 1.10, so the true value lies outside the printed range)
- weights 1/3 2.048 (2.04 to 2.14)
- reversed weights 2.17 and 4.33 (2.22 and 4.44)

The three extra points were chosen for the old game and for Astra's pair, not for the other tasks. Their own control shows this: reversed weights are the exact mirror image of the old game and must have the same best value 3/104 = .02885, but the table has .02812.

'1.0 to 3.0, once 8.0' depends on which nine thresholds were picked. The loss is 8 for EVERY threshold up to 3/26 (about .115).
   *Repair:* Give the continuous values beside the grid values, or mark the table 'grid values, up to about 5% off'. Replace 'once 8.0' with '8 for every threshold below about 0.115'.

9. **READING.md, 'Forecasts: 4 of 5 came true'** (minor)
   The count is right by the letter at n=4, K=2. The 'at most 10%' forecast passes only because the largest grid point strictly between 1/5 and 3/13 is 0.22, which gives exactly 1.100. The reading itself reports 1.154 for the continuous game, where the forecast fails. The reading admits this, but the headline count still includes it.
   *Repair:* Write '3 of 5 clearly, one only because of the grid (it fails in the continuous game), one missed at n=4 but true at n=5'.

10. **READING.md, point 1: 'All of them spoil the later steps'** (overclaims)
   In the table itself the best old plan loses nothing (1.000) for known thresholds 0.2 and 0.3. In more_5_2_12.txt it loses nothing for reconstruction, the weighted sum and threshold 1/4. In more_5_3_8.txt it loses nothing for reconstruction and the sum. Some of these zeros may be grid effects, as at n=4, but as printed the sentence does not match the files. With one read (n=3) there are no later steps to spoil.
   *Repair:* Say 'most of them can spoil the later steps; for some thresholds a suitable old plan loses nothing'.

11. **The sentence that would mislead a lay reader most** (overclaims)
   'The one thing that moves the first query is the budget ... So "same structure" does not fix the best start; the means do.' It sounds like a law about problems. It is one cell (four values, two reads) of a toy family, and it fails at five values. The likely takeaway would be 'if the budget is the same, the old first step is safe', which is false here.

The second most misleading item is the column title 'whole old method unchanged'.
   *Repair:* Withdraw the sentence visibly. Lead with the size limit: 'At four values and two reads ...'.

12. **READING.md, point 5, the spread bound** (checked and right)
   The proof is correct. With M and m the largest and smallest ratio of new to old price over all end states: new loss of the old plan ≤ M·(old best), and new best ≥ m·(old best).

Conditions it needs:
- same moves, same number of reads and same possible answers
- worst case in both problems
- the final answer re-chosen perfectly in the new task
- no end state that is free in one task and costs in the other

The third condition is not stated. If the old slot rule is really kept, the bound can fail: with two unread values and weights 1/2 changed to 1/3 the loss is 1.05 while the bound says 1.

'It held in every case computed' is true for the 25 printed rows that have a spread number, and I found no violation in 150 random pairs. But 9 known-threshold rows print 'none', and it was not computed for the average, reversed or equal weights. Agreement with a proved bound is a check of the program, not evidence. The bound is often loose (1.52 against 5.06).
   *Repair:* Add the condition 'the final answer is chosen anew for the new task'. Say 'held in all 25 cases where it says anything; it says nothing for a known threshold and was not computed for the average, reversed or equal weights'.

13. **READING.md, point 3 (Astra's pair)** (checked and right)
   Derived by hand and confirmed numerically. After first query 2 with answer x, insertion must not read value 1 next if x < 3/13 and must read it if x > 3/13. Reconstruction switches at 1/5. So they must part exactly for x strictly between 1/5 and 3/13, a width of 2/65 = 3.1% of the range.

The copying loss is 15/13 for every old best plan in the continuous game, not only for the best copy. The compromise switches at x = 13/63 and loses 65/63 = 1.0317, which is the least possible.

Two small wording points: '15% at most ... for the best copy' is confusing, since it is exactly 15/13 for all of them. And '3% of the range' is not a 3% chance: with evenly spread random values the second value lands there about 5% of the time.
   *Repair:* Write 'exactly 15/13 for every copied plan'. Optionally add that 3% is a length, not a probability.

14. **experiments/vc/carry.py, leaf losses (insertion, mixed_run, reconstruct, total, avg_leaf)** (checked and right)
   I recomputed the leaf losses from the definition, with all slots, all sorted completions including middle values, and a dense set of thresholds plus the critical ones. On 300 random states with 3 to 5 values and mixed weights there were 0 disagreements for insertion with several unread runs, known threshold, weighted sum and reconstruction. For the random slot, a linear program on 60 states gave 0 disagreements.

Only one run can matter for insertion, because the threshold lies in one gap. The randomised value 'total weight / 4' is right for any weights, so the 'at least halving' check in the code is not needed. The average leaf is right for 'all sorted lists on the grid equally likely, thresholds at the grid midpoints'; my separate enumeration gives the same numbers (1.377, 1, 1.733, 2.754; copying 1.043 to 1.128). The reading does not say which average was used.

My first run showed 34 insertion disagreements. They came from an incomplete list of critical thresholds in MY checker and vanished once I corrected it.
   *Repair:* State in the reading which average is meant. Remove the dead code ('if False else') in carry.py when it is next changed.

15. **Definition of 'old best method' in carry.py (any plan whose worst case equals the old best)** (checked and right)
   This is a fair and complete definition. It includes plans that play carelessly once the opponent has erred. I also computed the range for plans that are best in every state. At n=4, K=2 the ranges are the same for every row except known thresholds 0.3 (1.00 to 1.00 instead of 1.00 to 1.33) and 0.4 (1.13 to 1.27 instead of 1.13 to 1.50). So the upper ends of the other rows are not caused by careless plans.
   *Repair:* One sentence naming the definition in the reading would be enough.

16. **Main table at n=4, K=2, recomputed on their grid** (checked and right)
   Mine, on their 24 values:
- base 3/104, first {2}
- reconstruction .0250, {2}, 1.000, copying 1.1000 to 1.1538
- weighted sum .0375, {2}, 1.000, 1.0583 to 1.4103
- one more query .0125, {1,3}, opening 1.0625, copying 1.0625 to 2.000
- one fewer .0795, {1}, opening 1.571
- random slot .0164, 1.0714 to 1.0989
- 1/3 weights 2.038 to 2.138
- equal weights {1,2,3,4}, 1.000 to 1.026
- reversed {3}, 2.222 and 4.444
- average on 9 values {2}, 1.043 to 1.128

Every one of these agrees with theirs. The statement that changing the question leaves the best first query unchanged also held at all sizes I tried (up to n=8 with K up to 3, and n=6 and 7 with K=4), apart from extra ties on coarse grids. Where I refined the grid (weighted sum, K=3) those ties vanished.
   *Repair:* None needed for the numbers. This surviving statement could become the reading's main sentence, limited to changes of the question and the random slot.

