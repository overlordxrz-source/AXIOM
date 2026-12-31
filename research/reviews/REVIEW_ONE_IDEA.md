# Review of ONE_IDEA (31 December 2026, fresh reviewer)
Subject: [ONE_IDEA](../foundations/H1/ONE_IDEA.md), registration b5ef2b7b, programs, outputs. My own program, written without importing `ideas.py`: [own.py](../../experiments/ONEIDEA/review/own.py); it allows any number of answers, finds symmetries by moving worlds instead of questions, and keeps classes for each state. Outputs: check1 to check5 (.txt) beside it.

**Verdict: the three theorems and every count I repeated stand. The reading must change in three places.** The most important: "D = 1 when prices are equal only where symmetry forces it" is a fact about rules on 4 things. **On 5 things it is false**, and a further idea can even *appear* when a coincidence is removed.

|claim|verdict|
|---|---|
|Theorem 1|PASS; one step of the proof needs a sentence|
|Theorem 2|PASS|
|Theorem 3 and its last sentence|PASS; one premise is missing in the wording|
|Limit: worst case|PASS|
|Counts of N, Q, D|PASS, all repeated ones agree|
|Rules and forecasts applied as registered|PASS; small omissions|
|"11 of 14" as evidence for "mostly one idea"|PARTIAL: rule kept, but the number hangs on the list|
|"Every second idea was a coincidence" (4 things)|PASS, now with a better reason than ten draws|
|The same as a general picture (reading, point 2)|FAIL: counterexample|
|Reading, points 1 and 3|PARTIAL: true, but near to trivial, and said too widely|

## 1. The theorems
**Theorem 1.** I looked for a gap in each step. More than two answers, questions that depend on each other, and two questions that say the same thing: no harm. *s is open after each answer b of t:* right; U asks s in every world of V_b, at a place inside V_b where s has two answers. *A swap keeps a legal way:* true between best ways (if s were settled after some b, leaving it out would be cheaper); for ways that are not best it can fail, which the statement does not need. *A gap in the wording:* U_a, as defined, may go on asking after f is settled on V_a, so it is not yet known to be a "way". The price argument repairs this. Test: 3,000 random problems with 2 to 4 answers, dependent questions and many ties: number of Q = number of swap classes in all.
**Theorem 2.** Right. It is the usual fact that a least sum with general coefficients is reached by one set of terms only; the content is in Theorem 1.
**Theorem 3.** Right, last sentence too (two best ways must share the table; a way with the same table has the same bill). It holds for any grouping into kinds, not only one made by symmetry. *Missing premise:* the note defines a symmetry as keeping prices and weights. Here it must be a symmetry of the problem *without* prices and weights, otherwise the definition runs in a circle.
**Largest of 4.** 54 ways, three ideas of 6, 24 and 24 ways: confirmed by hand and by listing. The third is only "cup on one side, chain on the other". D counts such mixtures as ideas of their own, so part of its growth is mixing. The note should say so.
**Worst case.** Right: 2 ways, both cost c(y) + c(z), different Q, no swap possible.

## 2. The counts
"Local symmetry" is implemented as defined: all renamings are found (nothing is cut off that could still succeed), and prices, weights and results are kept. Carrying classes through standard states is sound. I found neither a wrong nor a missed join.
|problem|my N, D|same as the note|
|---|---|---|
|10 rules on 3 things; **all 208** on 4 things (every best way listed, also those with N up to 576)|N 1 to 12, D 1; D = 1, 2, 3 in 183, 23, 2|yes|
|largest, second largest, largest and smallest of 4; sort 3; middle of 3 (listed)|54, 3; 6, 1; 96, 1; 12, 1; 12, 1|yes|
|sort 4; largest of 5; sort 5 (not listed)|27,744, 3; 29,160, 20; 2,418,647,040, 1|yes|
|row of 3 to 32|all 30 pairs, e.g. 6: 6, 2; 10: 28, 3; 24: 12,870, 35|yes|
|marked thing; four network questions|7,680, 1; 6,635,520, 1 (twice); 1,536, 1 (twice)|yes|

Not repeated: the samples drawn by lot on 4, 5 and 6 things. "Without a visible bound" can be said more strongly: in a row of 3·2^(k-1) places, the 2^(k-1) extra questions can be shared between the two halves in 2^(k-2) + 1 truly different ways, so D has no bound.

## 3. Rules, reporting, reading
**Rules.** Both halves of "mostly one idea" were applied as fixed. Statement 3 was refuted as the rule asks (one example, listed). The crash log shows no numbers, as the note says.
**Not said in the note:** Theorem 3 and the worst-case limit are not in the registration; listing sort 4 one by one was stopped after almost 10 minutes ([log](../../results/ONEIDEA/size_stopped.log)); the listing control on 4 things took only cases with N up to 40; 100 random rules on 5 things with symmetric prices also gave D = 1 (such rules seldom have any symmetry, so this says little).
**"11 of 14".** The rule was kept, but the author chose the list, and the result turns on it. With rows of 5 to 32 instead of 5 to 8 it would be 15 of 36, and the rule would have failed.
**Ten draws.** Alone they do not justify "every". A forced second idea can show in few draws: for one ring rule below it showed in about one draw in eight, so ten draws miss it about one time in four. For the 4-thing rules I checked it without draws: I sorted all best ways at equal prices by their table of counts. In 207 classes no table holds two ideas. In one class (number 5805, D = 1 at equal prices) a table does, but it is the exact middle of two others, so it is never best without a coincidence. So for *small* changes the claim is proved by computer. For large changes there are only draws: 40 more for each class on very uneven scales, D = 1 in 8,320 of 8,320.
**Counterexample on 5 things.** Five yes/no things in a ring. True if none is on, or two that are not neighbours, or three in a row, or any four. Prices equal; weights equal only for worlds that a symmetry exchanges (4 kinds). At fully equal weights N = 38,720 and **D = 1**. With weights near equality but free within the symmetry, 111 of 200 draws gave N = 1,280 and **D = 3** (ideas of 320, 320 and 640 ways, all listed, one table of counts); the other 89 gave D = 1. The author's own program also says 3. Among all 254 rules that turning the ring leaves alone, at least 6 have a forced second idea, and 4 of these have D = 1 at equal prices.
So (a) forced further ideas are not special to comparing things; (b) D at equal prices is no upper limit: a coincidence of prices can also *join* ideas.
**Reading, point 1.** With finitely many ways a cheapest one always exists. That N is a number of at least 1 is built into the model and is no evidence for the conjecture. (HYPOTHESES.md says this already.)
**Reading, point 3.** Only for this model, average bills and prices without any coincidence. "Prices equal by symmetry", a common case, is not covered by it.

## 4. Known before
- The swap law is published word for word: equation 2 of the four laws in [Zantema 1998](https://ics-archive.science.uu.nl/research/techreps/repo/CS-1998/1998-14.pdf), p(q(x,y),q(z,w)) = q(p(x,z),p(y,w)); four laws together give all trees with the same results. "Probably known" can become "known".
- Counting all cheapest decision trees by the same step-by-step method is known: Alkhalid, Chikalov and Moshkov (2010); Chikalov, Hussain and Moshkov (2016). I saw summaries only. This belongs in the note.
- I found neither Theorem 1 for best ways nor a count of ideas in this sense. Four short searches; that proves nothing.

## 5. Exact replacements
1. *Proof of Theorem 1*, "Let U_a be U on V_a with every question left out that is settled there (s among them)." → "Let U_a be U on V_a with every question left out that is settled there (s among them) or comes after f is settled."
2. *Theorem 3, first sentence* → "Call two worlds, or two questions, of the same *kind* if a renaming exchanges them that leaves the problem as it is, prices and weights not looked at."
3. *After "All 54 were listed one by one."* add: "D counts such mixtures as ideas of their own; without the mixture there are two."
4. *"By the rule fixed beforehand, 'mostly one idea' **holds**: 183 of 208, and 11 of the 14 other problems with N > 1."* add: "The second number depends on our list: with rows of 5 to 32 instead of 5 to 8 it would be 15 of 36, and the rule would have failed."
5. *"In an ordered row D grows without a visible bound"* → "In an ordered row D grows without bound".
6. *"So among rules on 4 things every second idea at equal prices was a coincidence of prices; in 'largest of 4' and 'sort 4' it is forced."* → "So among rules on 4 things every further idea at equal prices hangs on a coincidence (the review checked this for all small changes of price and weight; for large ones there are only draws). This does not carry over to 5 things: for a rule on five things in a ring the review found one idea at equal prices and three when weights are equal only where symmetry forces it. In 'largest of 4' and 'sort 4' the further ideas are forced too."
7. *Reading 1* → "In this model a number N of best ways always exists, because there are only finitely many ways; that is built in and is no evidence. What the count adds: N is mostly orders and mirror images; billions of ways can be one idea."
8. *Reading 2* → "Truly different best ways exist, and there are two sorts of tie. Some hang on a coincidence and vanish with almost every small change of price or weight. Others are forced by symmetry: such ways stay equal in price as long as the symmetry stays, though another way may become cheaper than all of them. A coincidence can also hide a difference: removing it can raise D from 1 to 3."
9. *Reading 3* → "In this model, with average bills and prices and weights without any coincidence, exactly one idea is left. Where symmetry makes prices or weights equal, this is not promised."
10. *Reading 4*, "What all symmetry-proof best ways share" → "What all best ways share when only symmetry makes prices and weights equal".
11. *"One marked thing among 5, any group may be asked about"* → "..., any group of one or two may be asked about (a larger group asks the same as the rest)"; N would be larger if both were counted.
12. *Controls*, add: "On 4 things only cases with N up to 40 were listed; the review listed all 208 classes at equal prices. Listing sort 4 was stopped after almost 10 minutes." *Status*, add: "Theorem 3, the worst-case limit and the size check came after the registration."
13. Add the two sources of section 4.

## Limits of this review
Sort 4, sort 5, largest of 5, the marked thing and the networks were checked by my quotient program, not by listing. The ring rules were tried with six draws each, so "at least 6" is a lower limit. Of rules on 6 things with symmetry only small parts were tried. For the 2010 and 2016 papers I read search summaries, not the papers. I read no directives and no ideas ledger.
