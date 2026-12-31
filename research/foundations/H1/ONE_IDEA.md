# Of the N best ways to answer a question, how many are truly different? (31 December 2026)
**Status:** [reviewed](../../reviews/REVIEW_ONE_IDEA.md): theorems and counts stand, the reading was corrected (old words struck through). Setting, rules and forecasts were committed first: [registration](../../preregistrations/ONEIDEA.md) (b5ef2b7b); Theorem 3, the worst-case limit and the size check came after the registration. Programs: [ideas](../../../experiments/ONEIDEA/ideas.py), [count](../../../experiments/ONEIDEA/count.py), [control](../../../experiments/ONEIDEA/control.py), [size](../../../experiments/ONEIDEA/size.py); outputs in [results/ONEIDEA](../../../results/ONEIDEA/).
**Answers:** a part of the first half of the Vagalinski Conjecture, for one kind of problem: finding out f by asking questions with fixed prices, all possible worlds and their weights known, bill = average price. Not the second half, not HRLR.

## Setting
Finitely many worlds w, weights μ(w) > 0; questions t, prices c(t) > 0, each with a fixed answer in each world; goal f(w). A *way* T is a decision tree that asks nothing whose answer is already settled and stops when f is. Q_T(w) = the set of questions T asks in world w. Bill(T) = Σ_w μ(w) Σ_{t in Q_T(w)} c(t). *Best* = least bill; N = number of best ways.
*Swap:* s is asked, then t after every answer to s; ask t first, then s after every answer to t. *Local symmetry:* a renaming (questions, answers, worlds, results) that leaves the remaining problem at some point of the way as it is, prices and weights included, applied to the rest of the way. **Same idea:** joined by swaps and local symmetries. **D** = number of ideas among the best ways.

## Theorem 1 (same questions everywhere = same way up to order)
Two best ways T, U have Q_T = Q_U exactly if swaps turn one into the other, all steps between being best ways.
*Proof.* A swap changes no Q, so no bill. For the other direction, induction on the number of worlds. Let s be the first question of T and t that of U; both are asked in every world. If s = t, the parts after each answer are best for their smaller sets of worlds and have the same Q there; induct. If s ≠ t, take an answer a of s and the worlds V_a that give it. Let U_a be U on V_a with every question left out that is settled there (s among them) or comes after f is settled. It finds out f on V_a, and Q_{U_a}(w) lies inside Q_U(w) without s, which is Q_{T_a}(w), T_a being the part of T after a. T_a is best on V_a and prices are positive, so the two sets are equal and U_a is best too. So nothing but s was left out, and U_a starts with t. V_a is smaller than the whole, because s was open; so swaps turn T_a into U_a. Do this for every a: now t follows s after every answer. Swap: t first, then s. (s is still open after each answer b of t: U asks it in every world of V_b, at places where it is open.) The new way starts with t like U and has the same Q; first case. ∎

## Theorem 2 (without coincidences only one idea is left)
For all weights and prices outside finitely many thin sets (zero sets of non-zero polynomials), all best ways have the same Q; so they differ only in order, D = 1, and N is the number of orders.
*Proof.* Bill(T) − Bill(U) = Σ μ(w)c(t)·([t in Q_T(w)] − [t in Q_U(w)]) is a polynomial in the μ(w) and c(t); its terms μ(w)c(t) are all different, so it is zero only if Q_T = Q_U. There are finitely many pairs. Use Theorem 1. ∎

## Theorem 3 (which ties a problem's own symmetry forces)
Call two worlds, or two questions, of the same *kind* if a renaming exchanges them that leaves the whole problem as it is, prices and weights not looked at. Let weights and prices be equal within each kind and otherwise free. Then T and U have the same bill for *all* such weights and prices exactly if, for each kind of world and each kind of question, both ask equally many questions of this kind in the worlds of this kind, added up. Outside finitely many thin sets the best ways are exactly the ways that share this one table of counts with a best way.
*Proof.* As before; the terms are now the products (weight of a kind of world)·(price of a kind of question), and their factors are the counts. ∎
**So symmetry can force ties between truly different ideas.** Whether it does was the open question 3 of the registration, asked as "is D = 1 then?". **No:** largest of 4 things by comparing two at a time. All 24 orders are of one kind, all 6 comparisons are of one kind, so symmetry makes all weights and all prices equal. There are 54 best ways (three comparisons, always) and three ideas: the *cup* (a:b, c:d, then the winners), the *chain* (the winner so far meets the next), and the mixture that goes on as a cup after one answer and as a chain after the other. All 54 were listed one by one. D counts such mixtures as ideas of their own; without the mixture there are two.

## A limit: the worst case instead of the average
With bill = largest price over all worlds, Theorem 2 fails. "Are y and z both true?": asking y first or z first costs c(y) + c(z) at worst, whatever the prices. The Q differ, and with unequal prices no symmetry exchanges y and z: two ideas at all unequal prices.

## Counts at equal prices ([output](../../../results/ONEIDEA/count.log))
|problem|N best ways|ideas D|
|---|---|---|
|all 10 kinds of rule on 3 yes/no things|1 to 12|1 in all 10|
|all 208 kinds of rule on 4 yes/no things|1 to 576|**1 in 183 (.88)**, 2 in 23, 3 in 2|
|sort 3; middle of 3|12; 12|1; 1|
|sort 4|27,744|3|
|largest of 4|54|3|
|second largest of 4; largest and smallest of 4|6; 96|1; 1|
|place in an ordered row of 4, 5, 6, 7, 8|1, 4, 6, 4, 1|1, 1, **2**, 1, 1|
|one marked thing among 5, any group of one or two may be asked about (a larger group asks the same as the rest)|7,680|1|
|network on 4 points: connected; has a cycle|6,635,520 each|1 each|
|network on 4 points: has a triangle; has a lone point|1,536 each|1 each|

By the rule fixed beforehand, "mostly one idea" **holds**: 183 of 208, and 11 of the 14 other problems with N > 1. The second number depends on our list: with rows of 5 to 32 instead of 5 to 8 it would be 15 of 36, and the rule would have failed. **It is a matter of size, though** (exploratory, after the count; [output](../../../results/ONEIDEA/size.log), [6 things](../../../results/ONEIDEA/size6.log)):
|yes/no things, rules drawn by lot|4|5|6|
|---|---|---|---|
|rules drawn|400|300|100|
|one idea|.87|.54|.30|
|middle N|10|96|2,496|
|largest D|3|8|32|

In an ordered row D grows without bound (proof in the review) (row of 24: N = 12,870, D = 35) and falls to 1 at 16 and 32. Largest of 5: N = 29,160, D = 20. Yet sorting 5 has 2,418,647,040 best ways and one idea.
**Prices equal only where symmetry forces it:** D = 1 in all 208 classes, ten draws each (2,080 of 2,080). So among rules on 4 things every further idea at equal prices hangs on a coincidence (the review checked this for all small changes of price and weight; for large ones there are only draws). **This does not carry over to 5 things:** for a rule on five things in a ring the review found one idea at equal prices and three when weights are equal only where symmetry forces it. In "largest of 4" and "sort 4" the further ideas are forced too.
**Controls.** Free prices: one Q in 416 of 416 draws, as Theorem 2 says. Listing every best way one by one agrees with the program in N, Q and D in 1,368 of 1,368 cases ([output](../../../results/ONEIDEA/control.log)). The first run stopped on a fault (finished branches with unequal weights, [log](../../../results/ONEIDEA/count_crashed.log)); it was mended before any number was seen. On 4 things only cases with N up to 40 were listed; the review listed all 208 classes at equal prices. Listing sort 4 was stopped after almost 10 minutes ([log](../../../results/ONEIDEA/size_stopped.log)).

## Forecasts
Share with D = 1 .45 (.25 to .65): **missed**, .88. "Mostly one idea" 25%: missed. S in at least 95% of the classes 75%: yes. S everywhere 35%: yes. Sorting 4 one idea 30%: no. Largest of 4 one idea 10%: no. Every control at the first run 70%: no. Afterwards: 5 things .55, came .54; 6 things .10, came .30; sort 5 more than 10 ideas: wrong, one.

## What it says about the conjecture (my reading)
1. ~~"Some number N of best ways" is literally right here.~~ In this model a number N of best ways always exists, because there are only finitely many ways; that is built in and is no evidence. What the count adds: N is mostly orders and mirror images; billions of ways can be one idea.
2. Truly different best ways exist, and there are two sorts of tie. Some hang on a coincidence and vanish with almost every small change of price or weight. Others are forced by symmetry: such ways stay equal in price as long as the symmetry stays, though another way may become cheaper than all of them. A coincidence can also hide a difference: removing it can raise D from 1 to 3.
3. ~~Prices without coincidences leave exactly one idea, whatever the question.~~ In this model, with average bills and prices and weights without any coincidence, exactly one idea is left. Where symmetry makes prices or weights equal, this is not promised.
4. What all best ways share when only symmetry makes prices and weights equal is not a way but one table of counts (Theorem 3).
*Supplied by us:* the model, the meaning of "same idea", the list of problems. *Not covered:* unknown worlds, answers with errors, thinking costs, worst-case bills, proofs, representations.

## Known before (from the review)
The swap law is published: equation 2 of four laws in [Zantema 1998](https://ics-archive.science.uu.nl/research/techreps/repo/CS-1998/1998-14.pdf). Counting all cheapest decision trees step by step is known too (Alkhalid, Chikalov and Moshkov 2010; Chikalov, Hussain and Moshkov 2016; summaries only). Neither Theorem 1 for best ways nor a count of ideas in this sense was found in a few short searches.
