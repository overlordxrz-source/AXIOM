# PURE2: does the far note fail at the finding or at the translating? (registered 27 December 2026, 20:08, before the run)
**Question:** in [PURE1](PURE1.md) a note from another field that names the sort of link did nothing (0 of 8), the link itself everything (8 of 8). Two explanations: (A) knowing the *sort* of link is not enough, the solver cannot find the link even then; (B) the sort would be enough, but the solver does not carry it over from pendulums to tables. **It decides what HRLR's part would have to deliver:** under A the finished link, under B the sort of link *in the words of the problem at hand*.
Nearest tried: [PURE1](PURE1.md) (its far note; its uncounted trial, sort of link in the puzzle's words: true mixtures found in 2 of 2, right 1 of 2, but in one the sentence contained a true number), READER1 (a rule told in another field's words, rewritten: nothing), HOLE1 (such a rule used, 22 of 41), different now: no rule is missing, and the same sort of link is given once in own words and once in foreign ones.
**Set-up:** the same 8 worlds, texts, solver and limits as PURE1, so every world can be compared; fresh solvers. Last paragraph:
1. **own words:** some buttons may leave "so many times the first plus so many times the second" as it is, others another such mixture; in these the question falls into two small ones. No numbers, not said whether it holds here.
2. **far note, translate first:** PURE1's far note and the request to say what in the tables plays the part of each thing in the note, to put it as a statement about the tables and to check that on several entries.
3. **placebo note, translate first:** PURE1's placebo note and the same request.
**Counted first:** worlds in which a *true mixture* is named (finding). Second: right answers (using). Third: written tokens.
**What decides**
- Own words: a true mixture named in at least 5 of 8 (PURE1's far note: 0): **B**; in at most 2: **A**; between: undecided.
- Translating as a step: named in at least 5 worlds more with the far note than with the placebo note: a solver can carry the note over itself if told to; the loop then needs only that step. Otherwise not shown.
- Limits as in PURE1. The worlds are not new to me, only to the solvers. Own words also say it more exactly than the far note does ("so many times the first"): a yes does not separate foreign words from less exact ones.

## Result (20:17; [all tries](../../results/PURE2/run.txt), [mixtures named](../../results/PURE2/named.txt); not reviewed)
|said besides the tables (same 8 worlds)|a true mixture named|right|written tokens, median|
|---|---|---|---|
|*PURE1:* nothing / look / placebo note|0 / 1 / 0|0 / 1 / 1|19,365 / 4,558 / 22,634|
|*PURE1:* far note|0|0|4,587|
|far note, translate first|2|2|4,380|
|placebo note, translate first|0|0|5,180|
|**sort of link in own words, no numbers**|**8**|**7**|40,102|
|*PURE1:* link told|8|8|9,735|

No try used a second command; no false mixture was named.
**By the rule: B.** ~~Knowing the *sort* of link was enough for this solver to find the link itself, in every world, and to use it in seven of eight. The far note, which names the same sort of link, gave nothing: it failed at being carried over.~~ *(Corrected after [review](../reviews/REVIEW_PURE.md))* One sentence that gives the exact form of the link in the terms of the tables, without its numbers, and says that it can be checked on the entries was enough to find the true mixtures in every world and to be right in seven of eight. This far note, less exact and from a field in which motions are linear, gave nothing. **Whether it failed at being carried over, at being vague, or by early giving up is open** ([PURE3](PURE3.md): undecided; pendulum words with the exact arithmetic kept 5 of 8, loose words about the puzzle itself 5 or 6). Being told to translate it first is *not shown* to help (2 against 0; 5 were asked for), but in the two worlds in which the translation succeeded the answer followed.
~~**So in this pure case the work falls into three steps with very different prices:**~~ *(withdrawn: added afterwards, and the prices were not measured apart; three of the six tries that were told to translate and failed state the idea of an untouched mixture rightly and still find none)* which sort of link to look for (the solver never got it by itself: 1 of 32); saying it in terms of the problem at hand (2 of 16 with the far note); finding the link itself (8 of 8 for the model at about 40,000 written tokens; 13 look-ups for a program) and using it (17 of 18 in which both mixtures were known or found).
**Not shown:** that *foreign* words are the cause and not *less exact* ones (own words say "so many times the first plus so many times the second, modulo 19"); anything about other sorts of link, other solvers, or a note that has to be found first. The worlds are the same in all arms, which makes comparing sharp and generalising weak: 8 worlds of one build.
Forecasts: #548, #549 yes, #550 no.

**[Reviewed](../reviews/REVIEW_PURE.md) by a fresh agent (20:24):** own words 8 of 8 *established with caveats*; "fails at being carried over" and the three steps *not established*. Paired exact tests: own words against far note with translation, finding p = .031, right answers p = .125. My commit title of 20:18 says more than was shown.
