# Independent review: "Answer geometry" pilot and the "Before the Ding" idea

Reviewed 2026-12-19 by a fresh agent (Claude Opus 5.5). Exploratory review, not an AXIOM result.
Material: `research/external/answer_geometry_2026-12-19/`. Nothing there was changed.

## Result in five sentences

The pilot's numbers reproduce exactly, and I found no bug or leak that changes them.
On 40 new starting networks with new questions, the hidden direction (PC1) still beats the pilot's output comparison, but by less: 63.1% against 60.9%.
That lead exists only because the pilot's comparison throws away most of what the output scores contain. Applying the pilot's own recipe to the 21 raw output scores gives 65.2%, which is better than PC1.
So PC1 is **not** a signal the output hides. About 91% of that direction is visible in the output scores, and the invisible remainder of it orders pairs at chance (49.0%).
There is nevertheless a real hidden signal that the pilot did not look for: a read-out trained on labelled six-move examples does better from the hidden state than from the output scores (76.7% against 72.9%), and it saves about a third of an attempt per mistake.

## What I ran and what I only read

Ran, in a scratch folder, at most two processes:

- The author's three scripts, unchanged (Python from Homebrew, NumPy 2.4.4).
- 40 new arithmetic networks (seeds 1000-1039) with the author's training recipe, and 20 scrambled networks, each with its **own** scrambled table. Every network got its own 2,100 six-move questions, because the author's question generator ignores the network's seed.
- Harness check: my code on the author's five seeds and questions returns 67.34% and 64.20%, the published values.
- Controls: the true answer scores 100%, random noise 50.0%, a probe trained on shuffled labels 50.0%.

Ranges in square brackets are 95% bootstrap intervals over networks, not over pairs, because pairs overlap heavily. They are not corrected for the many comparisons made. Predictions were written before each computation and are scored at the end.

Only read: PLAN.md, README.md, the ideas page, PROVENANCE.md. Published work is cited from memory.

## 1. Reproduction and code check

- `results.csv` and `wrong_only.csv` come out byte-identical. `posthoc.csv` agrees to 4e-15.
- The gradient check passes, the retry totals in the README (17.32% and 18.34%) follow from the csv, and the PC1 axis uses only one-move states. No six-move answer leaks into it.
- The README states openly that the same-wrong-guess test was invented after seeing results, that pairs overlap, and that all runs share questions. That is accurate and fair.
- Not disclosed as a problem: the scrambled table keeps each move's set of possible outputs. A "+3" move can still only end in 3 to 20. So the last move alone orders scrambled pairs at 59.2%. The scrambled world is therefore not free of numeric order.

## 2. Is 67.3 against 64.2 distinguishable?

Not from the five networks in the pilot: t-test p = 0.13, with one of the five going the other way.
With 40 new networks it is, narrowly:

| read-out on same-wrong-guess pairs | new networks | PC1 minus this |
|---|---|---|
| PC1 | 63.1% [61.3, 64.8] | |
| probability-weighted output (pilot's rival) | 60.9% [59.7, 62.0] | +2.1 points [+1.0, +3.4], PC1 ahead in 28 of 40 |

The 67.3% level was high for this recipe. Single networks range from 49% to 73%, and only 3% of random groups of five of my networks average 67.3% or more. The seeds were plainly 0 to 4, not picked. But the test itself was devised after seeing those five networks' results, so some shrinkage on new networks is expected. I cannot separate that from luck. New questions on the old networks did not lower the score (68.7%).

## 3. Stronger rivals with the same information

None of the first six rows uses any six-move answer.

| read-out | score | PC1 minus this |
|---|---|---|
| PC1 recipe applied to the 21 output scores | 65.2% | -2.1 [-2.6, -1.7] |
| plain sum of (number x raw output score), nothing fitted | 65.7% | -2.6 [-3.2, -2.0] |
| number read-out fitted on one-move output scores | 62.7% | +0.4 [-0.5, +1.2] |
| number read-out fitted on one-move hidden states | 60.8% | +2.3 [+1.4, +3.1] |
| output median | 59.2% | +3.8 [+2.6, +5.1] |
| entropy-adjusted output mean | 62.1% | +1.0 [-0.2, +2.1] |
| output mean, temperature from 200 labelled six-move problems | 66.1% | -3.1 [-3.8, -2.4] |
| output mean, best temperature in hindsight (12) | 66.3% | -3.2 [-3.9, -2.6] |

Calibrating the temperature on one-move problems is meaningless here. The network is always right on them, so the fitted temperature runs to the lowest value allowed, the output becomes nearly one answer, and the score drops to 51%.

On the author's own five networks and questions the same thing holds: the PC1 recipe on output scores gets 68.5%, and the plain weighted sum 69.1%, against 67.3%.

**What "hidden" can mean.** The output scores are a linear map of the 48 hidden numbers. Softmax ignores a constant shift, so the output can show 20 directions and is blind to 28. There are three different claims:

1. *Missing from the probability-weighted average.* True of PC1. The average is dominated by the top answer, and the ordering information sits in the low-probability scores.
2. *Missing from the output scores.* False of PC1. Its visible part alone scores 64.0%, slightly better than the whole, and its invisible part 49.0%.
3. *Present in the hidden state and not recoverable from the scores.* True of something else. The read-outs below were trained on labelled six-move problems and tested on different ones:

| training labels | from hidden state | from output scores | gap |
|---|---|---|---|
| 200, linear | 74.9% | 71.6% | +3.3 [+2.6, +4.0] |
| 2,100, linear | 76.7% | 72.9% | +3.8 [+3.1, +4.5] |
| 1,500, curved (kernel), 20 networks | 78.4% | 75.3% | +3.1 [+2.5, +3.7] |

A read-out that sees **only** the 27 directions the raw scores cannot show reaches 66.4% [64.9, 67.8] with 2,100 labels, so the blind part does carry order. (In scrambled networks it gets 55.1%, less than the last move alone gives.) Softmax's own blind direction, the common shift of all scores, adds almost nothing: raw scores with it included reach 73.1%, still 3.6 points [3.0, 4.3] below the hidden state.

I expected this gap to be just "which move came last", which the hidden state shows better than the scores (98% against 72%). It is not. Giving both read-outs the last move leaves a gap of +3.7. A stronger output-only probe could still narrow it.

## 4. Simpler explanations

- **Starting number alone:** 64.7%, level with PC1 (difference -1.6 [-5.2, +2.0]).
- **Start plus a count of ups minus downs:** 85.8%, far above anything read from the network.
- **Start plus the moves' average effects:** 100% by construction. In this arithmetic, that sum *is* the answer. Any probe that sees the question can solve the task, so ordering skill only says what the *network* kept.
- **"A running total survives while the final rounding drifts": not supported.** If it were true, rounding the hidden total would beat the network's answer. It is worse: 11.1% correct against 13.5%. The total itself drifts. PC1's rank agreement with the true running answer falls from 0.96 after one move to 0.73 after six. PC1 and the output read the same drifting total.
- **That total is slightly leaky.** A straight-line fit on the start and the six moves explains 74% of PC1's variation, with weights rising from about 0.69 for the start to 0.90 and 0.84 for the last two moves.
- **The scrambled world is not a fair control for "larger".** Its numbers have no order for the network to learn, so a score near 50% is close to guaranteed. I also used a test that needs no order: given two problems and their two true answers, match them up. Arithmetic scores 61.5% from the output scores and 62.7% from the hidden centres. Scrambled scores 53.7% and 53.2%. So the arithmetic network does keep more after six moves. But the scrambled network has nearly lost the thread altogether (5.5% correct, chance is 4.8%), so the control shows "nothing survives there", not "PC1 is special". Renaming the numbers of ordinary arithmetic would be no control either, since the network never sees them as numbers.

## 5. Usefulness

Mean further attempts after the first wrong answer, over about 1,816 mistakes per network:

| strategy | attempts | saved against next-best output score |
|---|---|---|
| random order | 10.39 | -4.20 |
| next-best output score | 6.18 | 0 |
| nearest hidden centre | 6.03 | 0.15 [0.08, 0.22] |
| numbers nearest the wrong guess | 6.03 | 0.16 [0.05, 0.25] |
| numbers nearest the output average | 5.98 | 0.20 [0.08, 0.31] |
| numbers nearest PC1's value | 6.13 | 0.05 [-0.16, 0.25] |
| output only, tuned on 200 labelled problems | 4.60 | 1.59 [1.35, 1.88] |
| the same plus PC1 | 4.55 | 1.63 |
| the same plus PC1 and full hidden read-outs | 4.25 | 1.93 [1.65, 2.25] |

- **Second guess:** the pilot's small lead for hidden centres (18.3% against 17.3%) disappears on new networks: 13.9% against 14.0%.
- **PC1:** adds 0.05 attempts [0.01, 0.10] once the output is tuned. That is negligible.
- **Full hidden state:** adds 0.34 attempts [0.23, 0.47] over the equally tuned output. Small, but real in this toy.
- **Direction of the correction:** PC1 is right 61.6% of the time and the output average 63.9%. Simply knowing the wrong guess (a low guess should go up), with the usual direction for each guess learned from 2,100 labelled problems, gives 71.7%. A hidden read-out tuned on 200 labels gives 80.0%, and the same from output scores 77.6%.
- **Size of the correction:** average miss is 3.57 for PC1, 3.77 for the output average, 2.18 for the tuned hidden read-out and 2.39 for the tuned output read-out.

Feeding the predicted symbol back in solves every problem with no extra attempts. In this toy nothing about correction is therefore of practical use. What remains of interest is the general question: when such a clean fix is *not* available, does the hidden state save attempts over an equally tuned output?

## 6. "Before the Ding"

I saved 37 checkpoints for each of the 40 networks, fitted on 20 and tested on the other 20, over 50 random splits. The splits reuse the same 40 networks, so they are not independent evidence.

- **Ordinary six-move accuracy has no ding in this toy.** It creeps from 5% to about 13% by step 120 and stays there.
- **Accuracy with feedback does jump,** from 16% at step 25 to 97% at step 60. PC1's alignment is already 0.94 at step 15, when that accuracy is 9%. So, on average, internal order does come before this jump, as the idea suggests. But so does an ordinary visible measure: one-move accuracy is already 33% at step 15 and climbing, and it is the visible measure, not PC1, that forecasts the timing below.
- **Order is not what causes or times it.** In the pilot's own table at step 50, the five scrambled networks already score 95% to 100% with feedback although their order measure is low (0.10 to 0.20), while the five arithmetic networks, with order near 0.99, score 71% to 94%. The jump goes with one-move accuracy rising from 56% to nearly 100%, while the loss falls smoothly.
- **Forecasting the jump's timing for a new network:** hidden measures had no skill at any step tried, 10 to 30 (explained variance 0.00). Output measures had none up to step 20, then 0.16 at step 25 and 0.34 at step 30. One-move accuracy alone reached 0.30 and 0.54. A planted signal was detected (0.38 to 0.53), so the test can find something of that size. All networks jump between steps 33 and 42, so there is little to forecast. I chose this target after seeing the curves.
- **Forecasting six-move accuracy gains over the next 15 steps** (target fixed beforehand): nothing had skill, neither output (-0.03) nor hidden (-0.03). That is uninformative, not a refutation.
- **Forecasting when six-move accuracy reaches half its final value** (fixed beforehand): at steps 15 and 20 hidden measures added 0.04, just passing the bar I had set, but total skill was only about 0.1. The target was badly chosen: 20 of the 40 networks had already passed the mark by step 15 and 28 by step 20 (4 of them at step 0), so much of this is not forecasting at all. Forecasts of final accuracy, which I added, gained between -0.01 and +0.07 depending on the step. I treat all this as a hint at most.

This toy cannot decide the idea. The deciding test needs a task where accuracy on unseen questions stays flat for a long time and then jumps at widely different moments in different runs, such as modular addition with weight decay. Train about 40 runs. Fix the hidden measures and the forecast in advance, fit on 20 and test on 20. Compare with elapsed training, training loss, weight size, and the margin, right-answer probability and loss on the same unseen questions. **Stop** if hidden measures add less than 0.05 explained variance in jump time, or their interval includes zero.

Related work, **from memory, not checked:** Power and others (2022) on grokking, meaning delayed generalisation; Nanda and others (2023) on internal progress measures for it; Barak and others (2022) on hidden progress in learning; Wei and others (2022) on emergent abilities and Schaeffer and others (2023) on how the choice of metric can create apparent jumps; Alain and Bengio (2016) on linear probes; Hewitt and Liang (2019) on control tasks for probes. The general "Before the Ding" idea has close relatives there. What would be new is beating output scores at forecasting on fresh runs.

## What is still interesting

1. The hidden state holds usable information about a wrong answer that the output scores lack, at equal labelled budget. It is not PC1.
2. Training on one-move states does not find it (60.8%). Two hundred labelled six-move problems do (74.9%). This suggests, without proving it, that the way errors build up has to be learned from long problems.
3. Any future "the network knows more than it says" claim should be tested against the raw scores, not the average or the top answer.

## Smallest decisive next experiment

**Question:** does the hidden state save verified attempts over the output scores when feeding symbols back in does not already solve the task?

- Same toy, but hold out about 15% of the start-and-move combinations from training, so feedback makes real mistakes. First check that it does; if feedback still exceeds 95%, the test is void.
- 40 new networks, own questions, everything frozen beforehand.
- 200 labelled long problems for every method: (a) output scores, linear and kernel, taking the better by cross-validation; (b) the same plus hidden state; (c) wrong guess and feedback answer only.
- One measure: mean attempts until correct, per network.
- **Stop result:** if (b) saves less than 0.2 attempts over the better of (a) and (c), or the 95% interval over networks includes zero, drop this line. PC1 should not be carried forward either way.
- Cost: minutes on this machine. Training my 60 networks took about two minutes.

## Predictions, scored

Right: exact reproduction; PC1 stays ahead of the plain output average; output scores match or beat PC1; one-move temperature is useless and hindsight temperature passes PC1; PC1 saves almost nothing; no ding in free accuracy; hidden measures add nothing to timing the feedback jump; the kernel gap and the raw-score gap survive.
Wrong: I expected the one-move hidden read-out to beat PC1 (it lost by 2.3 points); the starting number to score 55-60% (64.7%); the leaky-total fit to exceed 80% (74%); order-free matching in the scrambled world to stay under 53% (53.7%); all hidden read-outs together to save under 0.2 attempts (0.34); and "last move" to explain most of the hidden gap (it explains almost none). I also predicted hidden measures would add less than 0.03 to every forecast; on the half-time target fixed beforehand they added 0.044 and 0.036, so that is a miss, though on the flawed target described in section 6.

## Not checked

- The viewer, the chart, the zip's contents against the loose files, and whether PLAN.md really predates the runs.
- Eight-move problems, other network sizes, other training settings, other sizes of number range.
- The "snap to centre" and "erase PC1" interventions beyond reproducing their numbers.
- What the extra hidden information consists of, and whether a still stronger output-only probe would recover it.
- Scrambled worlds across training, beyond the pilot's own table.
- The cited literature.
- My scripts, raw results and dated predictions sit in a temporary folder, `/private/tmp/claude-501/s/757690537273/scratchpad/ag.LrSj`, and were not kept in the repository, since I was to write one file only. That folder can be wiped. My own results have not been independently reviewed.

## Verdicts

| claim | verdict |
|---|---|
| The published numbers | **holds** (reproduced exactly) |
| PC1 orders same-wrong-guess pairs better than chance | **holds with limits** (63%, not 67%, on new networks; the starting number alone does as well, 64.7%) |
| PC1 beats the probability-weighted output | **holds with limits** (+2.1 points over 40 networks; five networks could not show it) |
| PC1 carries ordering information that the output scores lack | **wrong** (its visible part does all the work) |
| PC1's lead over the output average reveals hidden knowledge | **explained by something simpler** (the average discards the low-probability scores) |
| The hidden state as a whole holds more than the output scores | **holds with limits** (my finding, exploratory, needs labelled long problems) |
| Nothing found in the scrambled world shows PC1 is tied to real order | **explained by something simpler** (no order to find, and the network is near chance there) |
| Hidden centres give a better second guess | **not distinguishable** (13.9% against 14.0%) |
| PC1 guides a useful correction | **not distinguishable** in practice (0.05 attempts) |
| Feeding symbols back in solves the task | **holds** (follows from perfect single moves) |
| "Before the Ding": hidden measures forecast the jump better than scores | **not distinguishable** (not a clean null: one pre-set target passed narrowly but was degenerate, the other had no skill for any method; idea still open) |
