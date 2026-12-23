# ChatGPT's correction note: attack, reconciliation, and which strategies are worth keeping (22 December 2026)

Material: [note](../external/transfer_correction_2026-12-22/AXIOM_transfer_correction.md) and [checker](../external/transfer_correction_2026-12-22/axiom_transfer_audit.py), stored unchanged. My own answer to the transfer question was [written and timestamped](../ideas/WHICH_OPTIMA_TRANSFER.md) before the zip was opened. The attack was written from the note's text before its checker was read or run. **Exploratory, toy-sized. Independently [reviewed](../reviews/REVIEW_X17_GATE_A.md) on 23 December: sections 1 and 2 stand; section 3 is true but restates definitions; the direction of section 4 stands, several sentences and intervals were replaced; section 5 rewritten. No novelty claimed.**

## In brief
1. **The correction is right.** I could not break any proof or count in it. The replacement example holds, and all of its counts agree with my own code ([T1](../../results/TRANSFER/t1.txt)).
2. **Its new certificate beats one of mine.** It is always at least as sharp as my inversion bound. The carried proof is sharper still and closes the example the note calls loose, *if the right proof is carried*.
3. **There is no contradiction about the old bound.** The old grid contains no small changes at all.
4. **The three-way split is not an invariant.** It is the only way two sets can relate, and where several strategies are tied exactly, a change of one part in a million flips it in about half of the cases (16 of 30).
5. **In this toy, equally good strategies differ predictably later,** partly without any memory. For fresh problems from the same world, one strategy fitted to the world's usual weights beats the winners of the present problem; for variants of the present problem the winner with most slack is about as good. Shown for present problems with at least 8 tied winners, 11% of those drawn.

## 1. The certificate
The note proves L ≤ best target value ≤ loss of any source-optimal reader ≤ U, with U the heaviest target weight among conflicts that weigh at most the source optimum, and L the lightest among those that weigh at least that much. I checked the proof and tried 1,050 random transfers: no violation ([T2](../../results/TRANSFER/t2.txt)). What I add:

- **"The smaller of U − L and 2δ" is always U − L (the two can be equal).** With t_i ≤ s_i + δ ≤ m + δ and t_j ≥ s_j − δ ≥ m − δ, always U − L ≤ 2δ.
- **It is never worse than my inversion bound,** because every pair it compares is one of my inversions. So my "sharpening A" is superseded.
- **Order, proved and seen in all 1,050 cases:** true excess ≤ gap with a carried proof ≤ U − L ≤ inversion bound ≤ 2δ. The carried proof wins twice: it uses the old reader's real loss instead of U, and only the few conflicts of the proof instead of all heavy ones. It costs one evaluation of the old reader.
- **Their loose example, (3,2,1) → (4,1,3).** U − L leaves two units. There are three smallest proofs of the source optimum. One gives the lower bound 3 and closes the gap completely; the other two give 1 and close nothing. **Equally short proofs of the same fact differ in what they are worth later.** That is the owner's question in miniature.

## 2. Reconciling "useful for small changes" with "uninformative on the grid"
Both are true. They answer different questions and use different yardsticks.

- **The grid has no small changes.** Even after the best common rescaling, some weight changes by a factor of at least 2.0, 2.4 and 4.9 in its three pairs. Its totals (7, 3 and 9 sixteenths) differ as well. So the regime in which the bound works is absent.
- **The yardstick matters.** The bound says something only if it is below what one would know anyway:

|weights moved by at most|2δ (median, worst reader's loss = 1)|below the worst reader's loss|below the best-to-worst spread|below the old reader's own loss|U − L (median)|
|---|---|---|---|---|---|
|1%|.013|100%|100%|100%|.000|
|10%|.109|100%|100%|89%|.000|
|20%|.214|100%|100%|56%|.002|
|50%|.442|100%|94%|15%|.033|
|100%|.768|80%|55%|1%|.079|
|unrelated|1.427|17%|9%|0%|.392|

So: 2δ beats doing nothing up to about 50%, and beats simply evaluating the old reader up to about 10 to 20%. U − L stays informative far longer, and is below the spread in 90% of cases even for unrelated weights.

## 3. When all, some or none of the optimal strategies transfer
Let H_s be the conflicts heavier than the source optimum, and H_t the same for the target.

- **Some** transfer exactly when one strategy avoids H_s and H_t together. Given a proof of the target's optimum, that strategy is the proof; without it, it only shows that the loss is no larger than its own.
- **None** transfer exactly when every strategy leaves a member of H_s or H_t. A set of such conflicts that every strategy meets is the proof; its size is not bounded here.
- **All** transfer exactly when every strategy that meets H_t already meets H_s.

These conditions are the definitions rewritten; their agreement with direct solution in all 6,138 grid cases checks the code. They cannot be used before the target is solved, because H_t is defined by its optimum., including the three groups of 490, which the note explains correctly by the unique or tied cheapest end.

**Why it is not an invariant.** Two non-empty sets must stand in one of these relations, so the split occurs everywhere and proves nothing by occurring. The class also differs in the reverse direction in 14 of 30 tied pairs, and shaking the weights by one part in a million changed it in 16 of 30. With unequal random weights there is usually a *single* optimal strategy (median 1 of 324), so "some" is the rarer case: 4 to 15% of the transfers for changes of 5 to 100% (T2). What can be compared across problems is the **amount**: the least and the greatest loss among the present best.

## 4. Are equally good strategies equally useful later?
**In general nothing can be said.** If the future is symmetric between two strategies, no rule separates them (relabel them). So a difference can only come from an asymmetry. Two sources are tested here; knowledge of the world's usual weights is a third (see the control below).

- **Slack: visible now.** Among equally good strategies, prefer the one whose *other* unresolved conflicts are lightest. No memory needed.
- **Track record: visible only with experience.** How the strategy did on earlier problems.

Test ([T3](../../results/TRANSFER/t3.txt)): 200 present problems with 8 to 75 tied best strategies out of 324; later problems; mean loss above the best possible, lower is better.

|later problems|random pick|slack|track record, 3 earlier|track record, 100 earlier|best of the tied (hindsight)|
|---|---|---|---|---|---|
|changed versions of the present one|.086|.044|.040|.036|.031|
|fresh, stable world|.191|.142|.113|.110|.110|
|same, track record of *shuffled* strategies (control)|.190|.142|.190|.193|.109|
|fresh, world reversed after the experience|.566|**.441**|.526|.485|.373|

*Intervals below are over 20 separate worlds, from the [review](../reviews/REVIEW_X17_GATE_A.md); those printed first held for one pair of pools. Only present problems with 8 to 300 tied winners were used, 200 of 1,878 drawn. T4 set its random numbers back to those that built the earlier problems; one of its 200 present problems is therefore a copy of an earlier one.*
- **Slack alone closes about 60 to 76% of the possible gain** without any memory. Any claim that memory helps to choose among solutions must beat slack, not a random pick.
- **Experience adds to slack in a stable world,** by .031 [.026, .035] after ten problems, and three problems give most of it. For changed versions of the *same* problem it adds little: .006 [.002, .009] after ten, .008 [.005, .011] after a hundred; the winner with the most slack is nearly as good as the best record after 30 or more problems (.004 [.001, .008] worse), and better than it after one or three.
- **Experience misleads when the world reverses.** Then slack is better by .077 [.072, .082].

**A larger effect was not among my first forecasts, so I tested it separately with forecasts and new random numbers** ([T4](../../results/TRANSFER/t4.txt)). Pick the strategy with the best track record among *all* 324, ignoring the present problem. Every pick uses earlier problems only.

|later problems|slack among the winners|best winner, *in hindsight*|best record among all, 1 / 3 / 10 / 100 earlier|
|---|---|---|---|
|fresh, stable world|.132|.098|.064 / .023 / .017 / .016|
|changed versions of the present one|.040|.032|.081 / .050 / .044 / .040|
|fresh, world reversed|.423|.367|.502 / .511 / .534 / .539|

- **For fresh problems from a stable world, a strategy fitted to the world's usual weights beats the winners of the present problem.** The best record finds exactly that strategy (in 20 of 20 worlds the same as the optimum for the average weights). On all present problems, without the filter for many ties: winner with most slack .045, best record after 1, 3 and 10 earlier problems .063, .027 and .017. So after one earlier problem the present winner is still the better choice, from three on it is not.
- **For changed versions of the same problem that is not true.** There the winner with the most slack is as good as the best record after 100 problems, and better than it after one or three.
- **When the world reverses, every pick that uses the record does worse than slack, and the best overall record gets worse with more experience** (.52 after one problem, .55 after thirty). Only a random winner is worse still (.57).

With room for three strategies: if on each later problem the best of the three may be used, and is known at no charge, three that cover for each other (chosen on 40 earlier problems) lose .003, against .012 for the three individually best (difference .009 [.007, .011] over 20 separate worlds; the first interval, [.009, .012], came from redrawing one pool) and .255 for three at random.

*Correction, same evening:* my first wording said without qualification that the winner is mostly the wrong thing to keep, and quoted .016 from T3, whose table column of that name is a hindsight value. The out-of-sample value (T3's portfolio line, and T4) is the same, but the statement needs the limits above. Forecasts of T4: all three hit (.8, .55, .7).

*What this does not show.* All 324 strategies were listed and scored on every earlier problem, so nothing was discovered and no cost was saved in building the record. The world is one toy with a built-in tendency. Track records, covering sets and their guarantees are known as algorithm portfolios. The open part is whether a learner can do this when strategies must be *found*, and scoring them costs.

## 5. What it means for the conjecture and for HRLR
- **A retention rule to build in and to attack:** for unfamiliar problems keep by *use across problems* and by *what the kept set still misses*; for variants of a known problem keep the winner with the most slack. A learner must therefore tell the two situations apart. Controls: slack; keep the last winners; keep at random; track record of shuffled strategies.
- **A test memory must be able to fail:** a change of world after the experience, in which it should do harm unless the learner notices.
- the transferable thing here was one constant of the world: which positions usually weigh most. The best overall record is the strategy that is optimal for the average weights. It is not robust: when the weights reverse it loses almost as much as a random winner. That is a statement about a distribution of problems, not about one pair. So a formulation about two problems with "the same structure" may be aimed at the wrong object. I would test, for a generator of problems fixed and sealed beforehand: *a learner that has paid for solving m problems, for finding candidate strategies and for scoring them, solves the next M problems from the same generator at a total bill, all of this included, below that of (a) solving each afresh, (b) keeping the present winner with most slack, (c) one strategy designed for the generator's average weights estimated from the same m problems; and does not after the generator is changed without notice.* m, M, the unit of cost and the factor that counts as success are to be fixed first. It is refuted if (b) or (c) does as well.

## 6. Forecasts
Hit: example (.95), counts and split (.9, .9), exact conditions (.97), certificate valid (.98), order of the bounds (.95 each), some but not every smallest proof closes the loose example (.95, .8), no small change in the grid (.7), split fragile (.85: 10 of 13 "some" cases changed) and directional (.8: 14 of 30); in T3 all five (.75, .7, .9, .75, .8).
**Missed:** I expected 2δ to be uninformative for *all* unrelated weights; it is below the worst reader's loss in 17%.
