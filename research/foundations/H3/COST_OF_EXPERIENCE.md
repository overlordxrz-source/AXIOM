# When can accumulated knowledge make discovery cheaper? (theory note for X17)
Status: 2026-12-20, elementary arguments with numerical checks ([code](../../../experiments/x17_cost.py), [output](../../../results/X17/cost_counts.txt)); **not yet independently reviewed**. The ingredients are known (see the end). No novelty claimed.

## Setting
A new domain has a hidden solution S, one of N candidates. A learner tries candidates one at a time; each try can be checked. T is the number of tries. K is everything it knows beforehand: past domains, links between them, and cues from the new domain.

## Result 1. The speed-up is bounded by information, and the bound can be reached
For any way of choosing the order from K:
 **H(S|K) − log₂(1 + ln N) ≤ E[log₂ T]**, and trying candidates in order of their probability given K achieves **E[log₂ T] ≤ H(S|K).**
*Proof.* Given K, the order makes T and S determine each other, so H(T|K) = H(S|K). Put q(t) = 1/(t·h), h = 1 + 1/2 + … + 1/N ≤ 1 + ln N. Coding T with q costs at least its entropy: H(T|K) ≤ E[log₂ T] + log₂ h. For the second part, the candidate at place t has probability at most 1/t, so T ≤ 1/P(S|K). ∎
**Consequence.** The best possible saving from knowledge, in doublings of search speed, is H(S) − H(S|K) = **I(S; K)**, up to log₂(1 + ln N), which is about 4 for a million candidates and 5 for 10¹³. Knowledge that carries no information about the next solution cannot help on average, however much there is of it.
*What this leaves out:* the cost of one try, of learning, of looking things up, and tasks where a try reveals more than "wrong". With richer feedback, as in learning from graded examples, the same role is played by the information per example; that case is not covered here.

## Result 2. Memory never has to cost more than a factor of two
Run the search with memory and the search without it in turn, one try each. Then T ≤ 2·min(T_with, T_without). With a share ε of the tries given to the memoryless search, T ≤ min(T_with/(1 − ε), T_without/ε), rounded up.
**So a system whose accumulated knowledge makes it much slower has a design fault, not a law of nature against it.** X8 had that fault: each stored fragment widened every later search. [Replaying X8's committed records](../../../results/X17/replay_x8.py): side by side, all 30 training searches that succeed without memory still succeed, where memory alone kept 25 or 26. The bill is 1.28 times the memoryless one instead of 1.39 to 1.44. It is still above 1: X8's memory had little to offer. X8's verdict is unchanged.

## Result 3. Whether progress continues is first a property of the world
Let the domains share a world θ that does not change, with S₁, S₂, … independent given θ. The best learner's remaining excess at domain k is I(S_k; θ | S₁…S_{k−1}), and the excesses add up to I(θ; S₁…S_n).
- **θ with D numbers (smooth case):** the sum grows like (D/2)·log₂ n, so the excess at domain k is about D/(2k ln 2) bits. **Progress is fast at first and then saturates**, at H(S|θ).
- **θ without end** (new kinds of regularity keep appearing): the sum can grow like a power of n, and progress continues, ever more slowly.
- **θ = nothing shared:** no progress, whatever the learner.

So a flat curve has two very different readings: the learner stopped, or the world has no more to give. They can only be told apart if the ideal curve is known or bounded. **X17 must therefore report the share of the available information that was used, not only whether cost fell.**

## What "relational" knowledge means here, measurably
Split K into contents C (which mechanisms exist, how often) and links R (which go together, which domain corresponds to which). Then I(S; C, R) = I(S; C) + **I(S; R | C)**. The second term is exactly what relational knowledge adds. A control with the same contents and re-dealt links removes it and keeps everything else.
Links are more numerous than contents (about N² against N), so they take more domains to learn. Count for chains of 4 mechanisms out of N:
|world|bits per link|links are worth ≥ 1 bit (half the search) from|bits saved by links after 30 / 250 domains|
|---|---|---|---|
|10 mechanisms|1.5|3 domains or fewer|3.7 / 4.7|
|20 mechanisms|2.0|7 domains|3.1 / 5.3|
|40 mechanisms|2.4|15 domains|1.9 / 4.9|
|20 mechanisms, links nearly empty|0.2|never|0.0 / 0.5|

With re-dealt links the saving stays below 0.6 bits. This is a made-up world of simple chains and simple counting learners. It sets the size of X17 (tens to hundreds of domains, not seven) and gives its positive and negative control. It is not evidence for HRLR.

## The owner's five distinctions as five separate measurements
|question|measurement|can hold without the next|
|---|---|---|
|Is there shared structure?|information between past domains and the next solution, I(S; past). Exact in a made-up world; in a natural one, bounded from below by the best predictor found|yes|
|Is it discovered?|bits the learner's own proposals save on the next solution, before any search|yes|
|Is it exploited?|examples and tries to the threshold|yes|
|Does it pay?|total cost, with learning, storage, look-up, checking and failures, against the best conventional method|yes|
|Does discovery itself improve?|after a *change of world*, is the new world learned in fewer domains than by an equal learner that starts there?|–|

The last is the strongest claim and needs its own arm: knowledge of world A can help in world B only through what A and B share, or through a better way of learning. With equal compute and an A that shares nothing with B except its *form* (for example "links run between classes"), only the second is left.

## Link to the Vagalinski Conjecture
Result 1 does not need the solutions to be the same, or the domains to look alike. It needs only that past domains lower the uncertainty about **which actions are optimal** here. If several solutions are equally good, S is replaced by "any member of the optimal set" A. If a learner proposes candidates at random from its own distribution π, independently each time, then E[T] = 1/π(A), so E[log₂ T] ≤ log₂(1/π(A)). What counts is the weight the learner puts on the whole *set*, not on one favourite. So the conjecture has a testable core: *is there a description of problems, computable at a cost below the search it saves, under which the optimal sets of different domains become predictable from each other?* Existence, finding it, and profiting from it are the separate rows above.

## Known work
- Entropy and guessing: Massey 1994, Arikan 1996 (with side information); search summaries only, e.g. through [this paper](https://arxiv.org/abs/1801.01265). Result 1's form with E[log T] is a standard coding argument.
- Trying in order of prior weight, and running searches side by side: Levin search and algorithm portfolios.
- Finite, logarithmic and power-law growth of what the past says about the future: [Bialek, Nemenman and Tishby](https://arxiv.org/abs/physics/0007070) (abstract).
- Cost per task falling to that of knowing the shared representation: [Cao, Liu and Vempala](https://arxiv.org/abs/2110.14098), [Wang and others](https://arxiv.org/abs/2511.01847) (abstracts).
- Growing libraries slow search, and forgetting helps: [Forgetgol](https://arxiv.org/abs/1911.06643) and others in the [X9 note](../../prior_art/X9_HIGHER_ORDER_LIBRARIES.md).
- Links between operators as a prior for finding formulas: [Bartlett and others 2023](https://arxiv.org/abs/2304.06333); operator statistics of physics equations: [2408.11065](https://arxiv.org/abs/2408.11065); a concept library for formula search: [LaSR](https://arxiv.org/abs/2409.09359) (all search summaries). **So "relations learned from known laws help to find others" is known in form.** What we did not find: a charged, longitudinal curve against the available information, with links removed at equal contents and a change of world.
