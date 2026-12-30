# Detecting bad shortcuts before trusting them

30 December 2026 · [Registration](../../research/preregistrations/LINKFORM.md) · [Proof](../../research/foundations/H1/LINKFORM.md) · [Independent review](../../research/reviews/REVIEW_LINKFORM.md)

**Decision.** Reject a single opponent ranking for the archived competition at 10 percentage points. Three rankings suffice to explain the table at that tolerance. They leave too much freedom to guarantee that accuracy on even one hidden cell. Keep a simple additive mean as the stronger point predictor on this replay. These are exploratory finite results. The table, the application and the menu of models were chosen by a human.

## What went in

- [Competition, Table 26, Appendix I, v1, page 25](https://arxiv.org/pdf/2402.08112v1#page=25). Library span 693323, papers18.gz row 5173. All 17 named agents, all 272 directed percentages, no self-play or overall column. Player 1 is the row, player 2 the column. A reversed entry is a different matchup. The analysis treats the printed percentages as numbers, with no claims about underlying probabilities, game rules or statistical significance.
- [Scholarship ballot](https://math.libretexts.org/Bookshelves/Applied_Mathematics/Math_in_Society_(Lippman)/02%3A_Voting_Theory/2.11%3A_Whats_Wrong_with_Copelands_Method) and [vacation ballot](https://math.libretexts.org/Bookshelves/Applied_Mathematics/Math_in_Society_(Lippman)/02%3A_Voting_Theory/2.10%3A_Copelands_Method_(Pairwise_Comparisons)), local LibreTexts spans 95716 and 95714. Use the first complete preference schedule in each and convert each ordered pair to the percentage preferring the first alternative to the second. These are textbook examples.
- [Extraction](../../experiments/LINKFORM/data.py) works from the local library. A search on Bradley Terry and property testing surfaced [Georgakopoulos and Tyros](https://arxiv.org/abs/1609.05194). The paper motivates distinguishing near fit from exact membership. We selected the two types of tables through local full-text searches for head-to-head outcomes. The paper and the tables did not provide the answers below.

## What a common scale can explain

Minimum possible worst error, in percentage points, with all entries visible. Each response curve is free to be any nondecreasing function. The first model achieving at most 10 was selected, otherwise the procedure abstained. This tests a supplied list of hypotheses. It is not a complexity ranking of all possible models.

| Model | Competition | Scholarship | Vacation |
|---|---:|---:|---:|
| One constant | 50 | 30 | 20 |
| One score per label and a symmetric curve of the score difference | 35 | 25 | 5 |
| One score per label, free curve of the difference | 23.5 | 25 | 5 |
| Separate first and second role scores and one curve of their difference | 21.5 | 25 | 5 |
| One common ordering of columns with a free curve per row | 18.5 | 25 | 0 |

Integer weights supporting fits and cancelling witnesses ruling out smaller errors are in [replay.jsonl](replay.jsonl). Record references are indices into the deterministic feature sequence in [solve.py](../../experiments/LINKFORM/solve.py). Lower witnesses therefore do not require storing another copy of the input tables. [Controls](check.log) include positive fixtures, reverse-direction changes, deliberately broken certificates and a three-row contradiction invisible to all two-row checks. The first run failed on a Python Boolean passed to the symbolic solver for an all-zero difference. [Original error](first.err) retained. An explicit Boolean cast fixed that interface, and integer checks then passed.

### Four entries refute every single opponent ranking

Against Ragnar and bRHEAdBot, sophia scores 88 and 41. Against those same two opponents, 2L scores 56 and 93. One ordering has to reverse at least one of the gaps 47 and 37, or make it a tie. Hence at least one error is at least 37/2 = 18.5. The matching upper certificate covers the full table. Finding this particular witness used the table, so its four entries are the cost of checking it, not of discovering it.

## How soon can a bad fit be caught?

Post hoc partial-access replay. Retain the same 10-point tolerance. Each observed difference above 20 in one row forces a strict order on two columns. A cycle rejects the one-order family. Failure to find a cycle is undecided. The code only uses observed entries for each decision. Enumerating all complete-row or complete-column subsets is an efficient replay using the full table. Scattered cells were simulated with 2,000 seeded random permutations. No choice of favorable labels.

| Cells available | Entire rows, exact | Entire columns, exact | Scattered cells, simulated |
|---:|---:|---:|---:|
| 32 | 21/136 | 8/136 | 13/2,000 |
| 64 | 1,216/2,380 | 706/2,380 | 178/2,000 |
| 96 | 9,540/12,376 | 7,220/12,376 | 662/2,000 |
| 128 | 22,299/24,310 | 19,757/24,310 | 1,301/2,000 |
| 160 | 19,050/19,448 | 18,340/19,448 | 1,755/2,000 |

Complete rows first cross 50% at four rows, columns at six columns. Scattered cells first cross 50% at 128 among the five sampled budgets. All subsets of 14 complete rows or columns reject. Grouping by rows lets comparisons reuse the same opponents and expose reversals. These frequencies depend on this table. No optimal query policy was established. [Partial access code](../../experiments/LINKFORM/partial.py) · [full counts](partial.log).

## The minimum number of rankings

Every pair among Mayari, Aggrobot and sophia forces opposite orders on some two opponents. For example Mayari scores 100 versus 78 against NaiveMCTS and MyMicroRtsBot, while Aggrobot scores 66 versus 94. Each gap exceeds 20. The other two conflicts and a second disjoint triple appear in the independent review. Thus these three rows require at least three groups. The other triple remains if any one row of this triple is removed.

One feasible partition groups 2L, Aggrobot and POWorkerRush together, sophia with Ragnar, and the remaining twelve together. The check is acyclicity of each group's union of required comparisons. There are 13,079 nonempty compatible subsets, including singletons. The scholarship ballot needs two groups and the vacation ballot one. There is no claim that these groups identify physical or psychological types.

## Does the structure determine an unseen answer?

Hide each directed tournament entry in turn, allow **every** feasible grouping into at most three rankings, and find the smallest and largest possible replacement within the 10-point model. For 199 of 272 cells the span is at least 50 points. For 17 it is the full 100. The median is 64. The smallest is 24, so **no entry can be guaranteed to within 10 points from this model and the remaining cells alone**. In the tightest example RandomBiasedAI against Mayari can lie anywhere between the extremes 0 and 24 at least in the sense of attainable endpoints. The recorded answer is 0. Some other attainable sets have gaps. The interval hull suffices for worst-case absolute error.

[Complete enumeration](orders.jsonl) stores group bit masks in source order. Each extrema record gives zero-based row, column, low, high, and companion masks attaining the two ends. A second check constructs orders and feasible curves at both endpoints. [Algorithm](../../experiments/LINKFORM/orders.py).

### Point predictions

For each deletion the minimum group count computed using the other entries was again three. Extremal midpoints minimize maximum possible error conditional on a correct model. They need not minimize mean error on the actual table. All rivals see the same remaining entries, including the opposite role.

| Predictor | Mean absolute error | Within 10 out of 272 |
|---|---:|---:|
| Constant 50 | 25.11 | 56 |
| Row mean | 20.71 | 68 |
| Column mean | 15.65 | 116 |
| Midpoint of model extremes | 12.73 | 126 |
| Complement of reverse cell | 12.01 | 176 |
| Row mean + column mean − global mean, clipped | **8.66** | 177 |
| Equal blend of last two | 8.88 | 182 |

The extra idea of clipping a predictor to the interval between possible extremes helped the reverse baseline on 17 cells and the blend on one. It changed **none** of the additive predictor's answers. Forecast 650 missed. No projection could hurt here because the full table fits with the same K as every deletion. That premise need not hold elsewhere. The selection of further tests after seeing intermediate results rules out treating this as a prospective benchmark. [Original replay](predict.log) · [extended controls](project.log) · [prediction code](../../experiments/LINKFORM/predict.py).

## Takeaway for AXIOM

A short explanation of a known table can coexist with very weak constraints on a new answer. Before transferring a route, ask how far apart two answers could be while obeying the observations and the proposed structure. Here the answer is constructive, and the better predictor stayed simpler. The theory also gives a low-dimensional sample test for average failures. The numerical guarantee is too loose for these small tables, so the partial-access replay reports actual detection frequencies separately.

Reproduce with Python 3.14 and z3-solver 4.16.0 from the project root. Run the scripts in [the review packet](REVIEW_PACKET.md) with python3 -B, then partial.py in the same folder. Redirect new outputs to scratch. No network or new data needed on this machine.
