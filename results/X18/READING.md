# X18, reading (23 December 2026; not yet independently reviewed)
**In one sentence:** on a natural record of 18,765 proof problems relationships were harmful when trusted alone and useful when run beside other orders; a running score of recent outcomes avoided about three quarters of the harm from memory that was damaged file by file; and, *as an exploratory finding only*, none of our signals seen beforehand improved on that score by shifting trust between whole stores.

*Corrected the same day, before review: the first version explained the failed control by signals that "contain almost none" of the information. Further checks (section 3b) show that this was wrong for the control: the signals do recognise damaged memory, and the control could not have been passed even by a rule told the truth. The control was badly designed.*

**Status of the main question: not read, because the positive control failed.** The [registration](../../research/preregistrations/X18.md) says that then the instrument is broken and question 2 has no answer. What follows is the registered description plus a diagnosis made afterwards. It cannot be turned into "X18 showed that foresight is impossible".

## 0. Control: failed
In half of the files the remembered links were replaced by those of random problems. That cost the best track record 8.2% (.114 doublings). The recogniser won back −8% of it, that is, nothing. ([output](badmem_noise.txt)) The hard case, links that agree with each other but on the wrong facts, cost 9.5%; won back −10%. ([output](badmem_coh.txt))
**What did react to the bad memory was the plain running score** (best shares on the last 30 problems). On the *same* 6,305 problems it gave L a share of .306 with clean memory and .107 with bad memory (change −.199, interval −.269 to −.138). With shares fixed in advance the bad links cost these problems .80 doublings; with the running score .22. The coherent but wrong memory: .306 to .099, and .78 against .24. ([output](noticed.txt))

## 1. Do relationships help or hurt here? Both, strongly
|L alone against the better of C and S|all|numbers|sequences|maps|
|---|---|---|---|---|
|at least 3 times cheaper|**12%**|11%|15%|11%|
|at least 3 times dearer|**44%**|40%|42%|48%|

**But beside the others L helps:** the best running mixture needs 134.8 tries typically with L and 173.8 without it, 22% fewer. So "hurts when trusted alone" and "helps when run beside" are true of the same memory. Hindsight per problem would give 72; how much of that is luck cannot be said from this record (in the planted coin world hindsight looks just as good and nothing can be foreseen).

## 2. Few relationships were no better than none, many were better
Last third of the problems, same candidate facts, L built from a random part of the earlier proofs. **The counts and recency used by C always come from *all* earlier proofs**, so the first row means "no relationships", not "no experience". (*Corrected: the first version said "little experience was worse than none".*)
|L built from|L alone, typical tries|running mixture|gain over the row above, doublings|
|---|---|---|---|
|no relationships (then L is C)|2,347|238|–|
|1/16|**3,254**|237|+.005 [−.019, +.021]|
|1/4|2,620|226|+.071 [+.027, +.110]|
|all|**2,008**|205|+.136 [+.041, +.227]|

Trusted alone, a small stock of relationships made problems dearer than none, and only the large one paid. Run beside the others it did no harm, and each fourfold increase added more than the one before ([output](zero.txt)). One record, one random draw of the parts: a description. It is the first place in this project where *more* accumulated relationships make natural problems cheaper step by step. It is about ordering known candidates, not about discovery.

## 3. Why the control failed (after the fact)
How many doublings L is dearer than the better of C and S, predicted by regression on parts of the record not used for fitting ([output](diag2.txt)):
|explained variance|planted world with a real signal|planted world decided by a coin|this record, new files|this record, new families|
|---|---|---|---|---|
|(a) the problem alone|.00|.01|.01|−.01|
|(b) a small look into memory|.62|.01|.02|.00|
|(c) everything seen before the first try|**.89**|.00|**.03**|**−.03**|
|outcomes of the last 30 problems|.00|.00|**.11**|–|

So the tool can see such a signal when there is one. For the question "will L be dearer on this problem?" my seventeen signals contain almost none. Agreement among neighbours, my favourite, included. Even a rule fitted *and* judged on the same problems gained .006 of .9 doublings ([output](diag.txt)).
### 3b. Damaged memory was visible, but seeing it was worth nothing beyond the running score
|([outputs](seen.txt), [told the truth: noise](told_noise.txt), [coherent but wrong](told_coh.txt))|noisy memory|coherent but wrong|
|---|---|---|
|signals tell bad neighbours from good ones (.5 = guessing, 1 = always)|small look .80, full **.95**|small look .52, full **.86**|
|being *told outright* which neighbours are bad explains, of L's disadvantage|1.4%|0.1%|
|gain over the running score of a rule *told outright*|−.001 doublings|−.001|
|hindsight with one set of shares for bad and one for other problems|−.104|−.101|

**So the control could not be passed by a rule of this form, fitted this way.** A quarter of the harm could not be won back, because the running score had already taken what there was, and what remains varies from problem to problem for other reasons. A control has to be passable by an ideal player; I did not check that. *Lesson for the next registration: first run the player who is told the truth.*
**What was not tested:** the only thing the rule could do was shift trust between three whole stores. The natural answer to recognising bad links is to *drop those links* and rebuild the order from the rest. X18 says nothing about that. It belongs in the loop.
**How the damage was planted matters:** by whole file, and the problems come file by file, so the last 30 problems mostly share the damage. Scattered damage would not be caught by a running score in this way.

And: **"is this memory sound?" and "will it help here?" are different questions.** The first was answerable by looking. The second was not.

**Which kind of negative is this?** Not a mathematical limit and not a limit of compute. It is a limit of *these signals on this record with these three stores*. Other signals could do better; outcomes on *similar* earlier problems are the obvious candidate, since outcomes are the only thing that told anything. By the stop rule they may not be tried on this record without a new registration.

## Forecasts
|forecast|result|
|---|---|
|control passes (.7)|**missed**|
|L at least 3 times cheaper on 30% or more (.5)|**missed**, 12%|
|L at least 3 times dearer on 10% or more (.75)|hit, 44%|
|room at least 20% (.9)|hit, 47%, but a weak bar: luck counts as room|
|L gets cheaper at every step (.85)|**missed**: from no relationships to 1/16 it got dearer|
|fusion beats the best track record (.5)|**missed**, 124 against 119 tries on the same problems|
|the same-family recogniser would pass (.5)|**missed**, −.011 doublings|
|question 2 with (a) .07, (b) .2, (c) .4; question 3 .25|not read; the printed gains were −.016, −.019, −.031 and −.013 doublings ([table](policies_clean.txt))|

## What it means for the owner's question
*Exploratory: the registered question 2 was not read. These are after-the-fact readings, to be tested, not cited.*
1. *Before paying anything*, this system could not tell whether relationships would help on the next problem. It could tell, by reading, whether they were damaged. The theory note says when it could: when a relationship makes a prediction about something cheap to look at. Links of the form "problems like this needed that" make almost no such prediction here.
2. *After paying a little*, it can react: a running score of outcomes withdrew trust from bad memory without being told. It beat two *fixed* settings chosen with the truth, and adding the truth to it changed nothing.
3. The protection against harm is not foresight but running beside, at most three times the best store with three stores.
4. So a loop should **store outcomes, not only links**, and earn trust locally.

## Limits
Which facts a finished human proof used is not what a search would need. Names were hidden, but the shared symbols are human design. One record, one engine-free cost model. No proof was searched for.
