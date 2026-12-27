# Review of SLIP1, LOOP1 part 1, CALC1 (fresh agent, 27 December 2026)
*Packet: [PACKET_MORNING.md](PACKET_MORNING.md). IN PROGRESS until this line is removed. My programs and outputs: `/private/tmp/claude-501/s/723110316957/scratchpad/review_morning/`. I began on the texts of commit `21689f0`; at 06:48 (`2b98567`, `dac4e07`) the author changed LOOP1.md and the morning report while I worked. Quotes below are from the texts as they stand after that change.*

## Verdicts
(pending two computations)

## Rows
|row|result|evidence|
|---|---|---|
|S1|**PASS**|`slip1.py read S/slip.npz` (sha256 `8b57ca45f41c300b…`, as stated), 149 s, 1.0 GB. Output byte-identical to `read.txt`: `{'seen': 0.529, 'output': 0.891, 'inside': 0.865} \| step picked in each fifth: [43, 43, 43, 43, 43]`; `inside minus output: -0.027 [-0.058, +0.005]`; `control … 0.135 (must be near .111)`|
|S2|**PASS**|`slip1.py fake`: identical but for the clock line. Hidden inside: `'inside': 0.992`, `+0.466 [+0.427, +0.505]`; not hidden: `'inside': 0.238`, `-0.288 [-0.337, -0.239]`|
|S3|**PASS**|`look.py`: byte-identical. `place of the right digit … {1: 0.051, 2: 0.884, …}`; `lead under 0.9: holds 0.74 of the slips and 0.0352 of the right digits`. `look2.py` also identical|
|L1|**FAIL on the number, PASS on the conclusion**|My own count (`loop.py`): `calls 12 … tries 160 right 156`, `Counter({4: 38, 3: 1, 1: 1})`. **156, not 155.** The author's own table gives it too: 1×1 + 1×3 + 38×4 = 156. The program prints only `right 0.97`; .97 × 160 = 155.2, so 155 looks like a count worked back from a rounded share. Wrong tries: question 21 three times (-30.1 for 30.1), question 44 once (176.2 for 110.1). One question with at most 1 of 4 → fewer than 6 → no room: unchanged|
|C1|**PASS**|`trial tries 11 right 0 \| with an answer 11 \| with a call 2 …` `TRIAL FAILED`; `trial tries 9 right 0 \| with an answer 6 \| with a call 2 …` `TRIAL FAILED`. Identical to both files|

## Attack points
**(1) Is the inner state the one before the digit that was written?** **PASS.**
- **Own recomputation (`mine.py`), 60 slips drawn by lot.** I found the first wrong digit with my own search, cut the input off *before* it, so that nothing later can leak in, and ran the model. The written digit is the likeliest of **all** words in 57 of 60 (3 are not, just as many as in the kept file for these rows); my inner states equal the kept ones at all seven steps (cosine 1.0000 at worst; to another row .58 to .99), scores differ by .25 at most.
- **And the real thing:** I let the model write 14 of these chains anew, word by word from the prompt alone, with my own loop. 14 of 14 give the same text up to the slip and the same wrong digit; the states *at the moment of writing* equal the kept ones (cosine .9989 at worst, at step 43), scores within .5. So the kept states are the ones before the digit that was written. 275 s, 2.8 GB.
- Reading the three repairs (`git diff 2f5559f 22d04b1`): each fixes a real fault, none touches readers, limits or the choice of rows. A **fourth** change to the same function came after the commit (04:56, memory limit, `git diff 22d04b1 01d069f`); it is harmless but SLIP1.md does not mention it.
- "27 of 6,291 places (rounding at near ties)" leaves out that **21 of the 27 are slips**, and in all 21 the right digit comes first. Gaps there are 0 to .75 of a score, scores move in steps of .125 or more, so near ties is right. But it means: in 5% of the slips the model writes the right digit when the same text is computed in one go.

**(2) Is the inside reader handicapped?** (own readers: pending)
- What a yes needed: .891 + .10 = .991, that is 410 of 414. SLIP1.md says so.
- The step picked, 43, is one layer before the end (of 44). It is not "one middle step": the result is about the state just before the output.
- The positive control in `fake` plants the right digit as strongly as the written one, in 400 numbers, with 650 slips. It shows that the program can say yes to a strong signal, not that this reader finds a weak one among 3,072 numbers and 414 slips.

**(3) Is "output .891" more than "take the second choice" (.884)?** No, and both are too low.
- Every reader is told which digit was written. The plain rule with that knowledge, *highest score among the other nine digits*, needs no training and is right in **387 of 414 = .935** (`second.py`). The .884 counts only strict second place and drops the 21 slips in which the right digit stands first.
- **The rival "visible digits" is far stronger than .529.** Plain column arithmetic on exactly the digits given to that reader (two columns and the sign), taking the other carry when its result is the written digit, is right in **409 of 414 = .988** (`seen.py`). .529 is what a *linear* reader makes of those digits, not what the digits give.
- Both corrections make the "no" firmer: against .988 no reader could have led by .10. They also show that the question had no room from the start: once it is known *that* a digit is wrong, the numbers on the page give the right one.

**(4) LOOP1: too easy because the writers knew the law? More said than "these 40"?** PARTIAL.
- The writers had the law and had to produce one number that needs it, without a hint. That gives standard exercises. In the answers the solver names the textbook result for many (coupon collector, Kendall distance, Huffman, Pollaczek-Khinchine, Wick pairings, Fréchet bound). In others it just computes from the situation without any law: 28 (185 k ≤ 15,950), 34 (two linear equations), 11, 38. So part of the ease comes from the questions and not from "knowing the law".
- **The short budget was not short.** The design asks for "a solver on a short budget", "at most 40 words of working". The records of the 12 calls show 66,621 output tokens for 160 tries, 416 a try, of which the shown lines are about 30; thinking blocks are present in all 12, their text is not stored. The author added this at 06:48, before my report; I had found it independently. What it means is not drawn out: "no room" is shown for Haiku *with free hidden thinking*. Whether there is room under a budget that really is short was not tested.
- "No tool used": confirmed from the 12 records (only the hand-back of the answer).
- Kept and dropped questions, seed, order of commits (03:17 rule, 03:23 questions, 03:26 result): PASS.
- The text says more than "these 40" in three sentences, see the list.

**(5) CALC1: early stop allowed? More said than "the trial failed"?** Stop PASS, texts FAIL.
- With 2 calls in 9 tries at most 17 of 24 can call; 18 were needed. Both trials were stopped at or after the ninth try, so stopping could not change the outcome. One repair, wording only, was allowed and made. The rule text does not mention early stopping; that is a remark, not a fault.
- **One sentence is false, and on the very question CALC1 was about.** "Both told tries read by eye (problem 26, first trial) failed in the set-up, not in a sum." Try 26 told 0 has the right set-up and the right formula. It took 35/110 as 1/3 in its head. Its own formula with .3182 gives .068485; the right answer is .0684852 (`told.py`). A second one, 25 told 1 in the second trial, has everything right up to the last line and writes "0.740 − 0.30575 = 0.43425"; without taking the root off twice it is 73.99%, the right answer. So 2 of the 11 told tries failed **only** in arithmetic done in the head, with a calculator at hand.
- "Does not take up a calculator on these problems": all 4 tries with a call are on problem 26 (4 of 8 there), 0 of 12 on 25 and 27. Only 3 of the 6 spare problems were reached and none of the 24.

**(6) Does the morning report claim more than the files?** Yes, in the sentences listed below.

## Sentences that must be changed
|#|file|words as they stand|why|
|---|---|---|---|
|1|CALC1.md, RESULT|"both told tries read by eye (problem 26, first trial) failed in the set-up, not in a sum"|**False.** Try 26 told 0 failed only because 35/110 was taken as 1/3 in the head. And 25 told 1 of the second trial failed only in its last subtraction. Withdraw, and say that 2 of 11 told tries failed in head arithmetic alone|
|2|LOOP1.md (Result), morning report §2, HANDOFF.md line 42, EXPERIMENTS.jsonl (LOOP1), SHELF1_draft.md line 2|"155 of 160"|The raw file and the author's own table give **156**|
|3|Morning report §4|"the visible digits alone give 52.9%"|That is what a linear reader makes of them. Column arithmetic on the same digits gives 98.8%|
|4|SLIP1.md, table|"**output** (best rival) \| .891", "seen (visible digits only) \| .529"|Not the best rival: "highest of the other nine scores" needs no training and gives .935; the visible digits give .988. The registered figures may stay, but as "trained reader of the output / of the digits", with these two beside them|
|5|SLIP1.md, RESULT|"In 27 of 6,291 places the digit written was not the likeliest … (rounding at near ties)" and "the right digit is the output's second choice in **88%**"|Say that 21 of the 27 are slips and that the right digit comes first there. Then the share is 88% second, 5% first, together 93.5%|
|6|SLIP1.md, looked at afterwards|"In 81% the slip is one too many or one too few: a carry."|81% are neighbours; 76% (314 of 414) go the way a wrong carry sends them, 23 neighbours cannot be a carry (`carry.py`). "A carry" is a reading, not a count|
|7|SLIP1.md, RESULT heading; morning report sentence 3|"found nothing inside beyond the output"|(pending: inside plus output against output)|
|8|SLIP1.md, table|"inside (last of the seven steps picked …)"|Add: step 43 of 44, one layer before the output. The result is about that step|
|9|CALC1.md, RESULT|"this small model, in its short form, does not take up a calculator on these problems by itself, neither when told to nor after one worked example"|It did in 4 of 20 tries, all on one of the three problems reached. Fair: "made a call in 4 of 20 tries, on three spare problems; too few for the trial"|
|10|CALC1.md, first trial|"with a long problem before it, it does not"|Length as the cause was not tested, and 2 of 11 did|
|11|CALC1 in EXPERIMENTS.jsonl ("ROOM1's 24 problems …") and morning report §3 ("same problems with a calculator")||No try was made on the 24; the trials used spare problems 25 to 27|
|12|LOOP1.md, teaches 1|"**For science that has been written down, this solver needs no link.**"|Shown for 40 questions written from the law as exercises, with hidden thinking left free. Say that|
|13|LOOP1.md, teaches 1|"It has each law already in the field of the question, also for the 19 laws whose *link* nobody was known to state."|Only **16** of the 19 have a kept question. And "has the law already" is a reading of short shown lines: some answers name the law, others compute from the situation, and the hidden thinking (over nine tenths of what was written) is not stored|
|14|LOOP1.md, teaches 2|"A test on known laws can show finding, never the use of a find."|Too general. Untested: harder questions, another solver, a budget that really is short|
|15|LOOP1.md, teaches 3|"Haiku knows it all"|It answered 156 of 160 of these|
|16|LOOP1 in EXPERIMENTS.jsonl|"about 14 words of working each. Known science cannot show the use of a link with this solver"|The correction of 06:48 (about 420 written tokens a try) has not reached this line; second sentence as 12 and 14|
|17|Morning report, sentence 1|"Claude Haiku had no need of a link (it knew the answers)"|It worked them out, at about 416 tokens a question. "Knew" is not shown|
|18|Morning report, sentence 2 and §2 (CHAIN1)|"Where everything can be tried cheaply, trying beats seeing. Seeing structure earns its keep only in long lists or where each try costs an experiment." / "going through it … beats seeing (CHAIN1: 8 of 8 against 0 and 1)"|CHAIN1 is one made-up world, a program against Haiku. CHAIN1.md itself says that understanding was not measured, that the lead is in going through the whole list, and that it does not show that a link was *seen*. Nothing was run on long lists or costly tries. This is a sensible guess, not a finding|
|19|Morning report, sentence 3|"When the small model writes a wrong digit in a sum"|Holds for the first wrong digit in chains of six 7-digit sums, with right operands and right length: 414 of 717 chains that went wrong|
|20|Morning report §3, WHY1|"told, the method is right in 27 of 63 … alone in 6 of 60. So the rule helps the method"|Leaves out WHY1's own correction: 13 of the 27 count only after a sorter undid a slip; without them 14 of 63 against 6 of 60, p .055|
