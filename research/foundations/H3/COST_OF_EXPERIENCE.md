# When can accumulated knowledge make discovery cheaper? (theory note for X17)
Status: 2026-12-20, elementary arguments with numerical checks ([code](../../../experiments/x17_cost.py), [output](../../../results/X17/cost_counts.txt)); [independently reviewed](../../reviews/REVIEW_X16_X17_THEORY.md) and corrected the same day. **Four statements of the first version were wrong or too strong; they are struck through.** The ingredients are known (see the end). No novelty claimed.

## Setting
A new domain has a hidden solution S, one of N candidates. A learner tries candidates one at a time; each try can be checked. T is the number of tries. K is everything it knows beforehand: past domains, links between them, and cues from the new domain.

## Result 1. The saving in *typical* tries is bounded by information, up to log₂(1 + ln N)
For any way of choosing the order from K:
 **H(S|K) − log₂(1 + ln N) ≤ E[log₂ T]**, and trying candidates in order of their probability given K achieves **E[log₂ T] ≤ H(S|K).**
*Proof.* Given K, the order makes T and S determine each other, so H(T|K) = H(S|K). Put q(t) = 1/(t·h), h = 1 + 1/2 + … + 1/N ≤ 1 + ln N. Coding T with q costs at least its entropy: H(T|K) ≤ E[log₂ T] + log₂ h. (Candidates are not repeated; a random order is covered by conditioning on the learner's own random numbers.) For the second part, the candidate at place t has probability at most 1/t, so T ≤ 1/P(S|K). ∎
**Consequence.** The best possible saving from knowledge, in doublings of search speed, is H(S) − H(S|K) = **I(S; K)**, up to log₂(1 + ln N), which is about 4 for a million candidates and 5 for 10¹³. Knowledge that carries no information about the next solution cannot help, however much there is of it.
**Corrected: this is about typical tries (the geometric mean), not about the total bill.** Total tries can fall by far more: if one candidate has probability .999 and the rest is spread over a million, knowing S is worth .031 bits, yet the mean number of tries falls from 501 to 1. They can also fall by far less: with 20 mechanisms and 7 domains, links save 1.8 to 1.9 doublings of typical tries but only .4 doublings of total tries (review). The slack of 3 to 5 bits is as large as the savings expected here. **X17 must count total tries, and may not infer them from bits.**
*What this leaves out:* the cost of one try, of learning, of looking things up, and tasks where a try reveals more than "wrong". With richer feedback, as in learning from graded examples, the same role is played by the information per example; that case is not covered here.

## Result 2. Memory never has to cost more than a factor of two *in tries*
(Building and reading the memory come on top, and the factor needs twice the budget.)
Run the search with memory and the search without it in turn, one try each. Then T ≤ 2·min(T_with, T_without). With a share ε of the tries given to the memoryless search, T ≤ min(T_with/(1 − ε), T_without/ε), rounded up.
**So a system whose accumulated knowledge makes it much slower has a design fault, not a law of nature against it.** X8 had that fault: each stored fragment widened every later search. [Replaying X8's committed records](../../../results/X17/replay_x8.py): side by side, all 30 training searches that succeed without memory still succeed, where memory alone kept 25 ~~or 26~~ correct rules (the 26th was a wrong rule). The bill is 1.28 times the memoryless one instead of 1.39 to 1.44 if failures are charged at the full budget, and **1.47 instead of 1.56 to 1.63 in recorded evaluations** (checked again). On held-out families side by side costs 1.01 to 1.04, for one arm more than memory alone. It is still above 1: X8's memory had little to offer. X8's verdict is unchanged.

## Result 3. Whether progress continues is first a property of the world
Let the domains share a world θ that does not change, with S₁, S₂, … independent given θ. Let them also be identically distributed given θ. The best learner's remaining excess at domain k, in bits of uncertainty and not in tries, is I(S_k; θ | S₁…S_{k−1}). It never rises, and the excesses add up to I(θ; S₁…S_n).
- **θ with D numbers (smooth case):** the sum grows like (D/2)·log₂ n, so the excess at domain k is about D/(2k ln 2) bits. ~~**Progress is fast at first and then saturates**~~ **Corrected:** this holds for a smooth, identifiable family and *k much larger than D*; then progress slows like 1/k and saturates at H(S|θ). Before that it can be slow, steady or sudden. With 399 unknown numbers the exact excess is .61, .60, .57, .50 bits at domains 1, 10, 30, 100: nearly steady. X17's planned range lies there.
- **θ without end** (new kinds of regularity keep appearing): the sum can grow like a power of n, and progress continues, ever more slowly.
- **θ = nothing shared:** no progress, whatever the learner.

So a flat curve has ~~two~~ **three** very different readings: the learner stopped, the world has no more to give, or too few domains have been seen. They can only be told apart if the ideal curve is known or bounded. **X17 must therefore report the share of the available information that was used, not only whether cost fell.**

## What "relational" knowledge means here, measurably
Split K into contents C (which mechanisms exist, how often) and links R (which go together, which domain corresponds to which). Then I(S; C, R) = I(S; C) + **I(S; R | C)**. The second term is exactly what relational knowledge adds. A control with the same contents and re-dealt links removes most of it. ~~It keeps everything else.~~ Re-dealt links still save up to .57 bits here, mostly from which mechanism comes first, and false links can do harm of their own. So an arm **without links** is needed beside it.
Links are more numerous than contents (about N² against N), so they take more domains to learn. Count for chains of 4 mechanisms out of N:
|world|bits per link|bits saved by links after 30 / 250 domains|**typical** tries halved from|**total** tries halved from|
|---|---|---|---|---|
|10 mechanisms|1.5|3.7 / 4.7|3 domains or fewer|7 to 10|
|20 mechanisms|2.0|3.1 / 5.3|about 4|20 to 25|
|40 mechanisms|2.4|1.9 / 4.9|10 to 15|30 to 60|
|20 mechanisms, links nearly empty|0.2|0.0 / 0.5|about 250|not by 250|

*(The last two columns are the reviewer's real counts of tries, 20 to 80 worlds, rough. They replace a column "≥ 1 bit (half the search)", which was a threshold in bits and not in search.)*

With re-dealt links the saving stays below 0.6 bits. This is a made-up world of simple chains and simple counting learners. It sets the size of X17 (tens to hundreds of domains, not seven) and gives its positive and negative control. It is not evidence for HRLR.

## The owner's five distinctions as five separate measurements
|question|measurement|can hold without the next|
|---|---|---|
|Is there shared structure?|information between past domains and the next solution, I(S; past). Exact in a made-up world; in a natural one only the gain over a *good* baseline can be given, and it is no strict bound|yes|
|Is it discovered?|bits the learner's own proposals save on the next solution, before any search|yes|
|Is it exploited?|examples and tries to the threshold|yes|
|Does it pay?|total cost, with learning, storage, look-up, checking and failures, against the best conventional method|yes|
|Does discovery itself improve?|after a *change of world*, is the new world learned in fewer domains than by an equal learner that starts there?|–|

The last is the strongest claim and needs its own arm: knowledge of world A can help in world B only through what A and B share, or through a better way of learning. With equal compute and an A that shares nothing with B except its *form* (for example "links run between classes"), what is left is knowledge one level higher. That is still shared information, not a separate kind of gain.

## Link to the Vagalinski Conjecture
Result 1 does not need the solutions to be the same, or the domains to look alike. ~~It needs only that past domains lower the uncertainty about **which actions are optimal** here.~~ **Corrected:** lower uncertainty about the optimal set is not enough. If the set is {1} or {1, 2}, learning which is one bit and saves nothing: action 1 is right either way. If several solutions are equally good, S is replaced by "any member of the optimal set" A. If a learner proposes candidates at random from its own distribution π, independently each time, then E[T] = 1/π(A), so E[log₂ T] ≤ log₂(1/π(A)). What counts is the weight the learner puts on the whole *set*, not on one favourite.
**Exact form (reviewer).** Let V(K) be the mean over K of the smallest E[log₂ 1/π(A) | K] over all π. Then V(K) − log₂(1 + ln N) ≤ E[log₂ T] for every order, and some order reaches E[log₂ T] ≤ V(K). *Proof:* give the candidate at place t the weight q(t) of Result 1; then π(A) ≥ q(T). For the second part draw from the best π; leaving out repeats only helps, and some fixed order is as good as the average. ∎ **What past domains must do is lower V: move more weight onto the set of optimal actions.**
 So the conjecture has a testable core: *is there a description of problems, computable at a cost below the search it saves, under which past domains lower V for a new one?* Existence, finding it, and profiting from it are the separate rows above.

## Known work
- Entropy and guessing: Massey 1994, Arikan 1996 (with side information); search summaries only, e.g. through [this paper](https://arxiv.org/abs/1801.01265). Result 1's form with E[log T] is a standard coding argument.
- Trying in order of prior weight, and running searches side by side: Levin search and algorithm portfolios.
- Finite, logarithmic and power-law growth of what the past says about the future: [Bialek, Nemenman and Tishby](https://arxiv.org/abs/physics/0007070) (abstract).
- Cost per task falling to that of knowing the shared representation: [Cao, Liu and Vempala](https://arxiv.org/abs/2110.14098), [Wang and others](https://arxiv.org/abs/2511.01847) (abstracts).
- Growing libraries slow search, and forgetting helps: [Forgetgol](https://arxiv.org/abs/1911.06643) and others in the [X9 note](../../prior_art/X9_HIGHER_ORDER_LIBRARIES.md).
- Links between operators as a prior for finding formulas: [Bartlett and others 2023](https://arxiv.org/abs/2304.06333); operator statistics of physics equations: [2408.11065](https://arxiv.org/abs/2408.11065); a concept library for formula search: [LaSR](https://arxiv.org/abs/2409.09359) (all search summaries). **So "relations learned from known laws help to find others" is known in form.** What we did not find: a charged, longitudinal curve against the available information, with links removed at equal contents and a change of world.
- Named by the reviewer from memory, not looked up: E[log T] ≤ H is Wyner 1972; (D/2) log n is Rissanen and Clarke–Barron 1990; V(K) is of the graph-entropy type (Körner).
