# Review of INNER2
*Independent reviewer, 26 December 2026. Packet: [PACKET_INNER2](PACKET_INNER2.md). Scripts and logs: `/private/tmp/claude-501/s/723110316957/scratchpad/review_inner2/` (scratch, not kept in the project).*

**In short.** Every registered number replays, also with my own code, and no verdict turns when related laws change sign together. The registered answer stands: at step 42 and *among the first five*, no lead over shared words is shown. Three wordings go too far: "fresh" (43 of the 83 laws were already among the old links), "the states hold more than the choice of words" (words without any order do as well as the intact text at that step), and "not above shared words" without naming the figure (over the whole ranking step 42 does lead, seen afterwards). The lead at step 29 is sturdier than the note says, but it was seen afterwards and needs its own test. One line of `look.txt` is mislabelled.

*Disclosure:* the commit list and the INNER2 lines of HANDOFF.md showed me the headline of the later test LAYER1 before I started. It is not used here. The Result section of LAYER1.md and its score.txt were not opened. Everything marked "mine", "afterwards" or "beside" was chosen after I knew the result, so it decides nothing.

## The table
|row|verdict|evidence|
|---|---|---|
|rule before result|PASS, as far as files can show|The note only gained text after e658f1e (12:28:41). Before the score the program changed in one line (how a file is stored); the change of 14:37 (names at all steps) came after the result and touches no scored arm. The texts were committed 12:40, the first state file is of 13:01, the last of 13:22:07, the result commit 13:23. The broken-off run stopped while storing the first file. The writing calls existed at 12:18; that no text was *written* before 12:28 cannot be read from files. The author's own look at step 30 on the old links was committed at 12:25:34, three minutes before the registration; the note says so|
|texts|PASS|Read from the prompts in `write.js` themselves: 61 calls, 788 situations, no name differs from the plan, no call holds two of one law, and all 788 texts equal the answers|
|states|PASS|Five checksums equal. Five texts (0, 101, 333, 560, 787) through my own loop, one by one: largest difference .0001 where the largest value is 1,626. The first mixing, all 788 texts at step 42: largest difference .00003. (The model is loaded by their `nb.py`; the other two mixings and the names were not computed again)|
|score, look|PASS for the numbers, **one label FAILS**|Both programs print the committed files again, byte for byte. But the last line of `look.txt`, "found by step 29 only / words only / both / none: 119 36 151 206", is **step 36**: the program takes column 5, and step 29 is column 4. Right for step 29: **114, 27, 160, 211**. The note does not quote that line|

## The attack points
**1. Own recomputation: PASS.** Own stems, word weights, ranking and choice of the 553 situations, no function of the repository: 553 situations, 512 questions, 83 laws, pools 446 to 546; **.358, .351, .495**, also .350, .307, .168, .289 (.274, .294, .301), .462, .426. Ties between words do not matter (.3513 with 20 different tie-breaks). Taking the spread over all 788 texts gives .356 and .496.

**2. Fresh? PARTIAL. Independent enough? PASS.**
*Fresh:* no name was used before, but **43 of the 83 laws** have a situation among the old links (92 of the 103 old cards are placed by `plan.json`, the other 11 I placed by their entry: one more law), and **at least 176 of the 553** situations share law *and* field with an old one. Many are the same thing in other words, which the rule "half the name" misses: "Fish gill with blood and water in opposite directions" and the old "Oxygen passing into blood in fish gills"; "Programs blocking each other by held locks" and "Programs each waiting for a resource another holds". In a sample of 22 I call about 10 the same thing. It does not change the answer:
|laws or questions|questions, laws|words|step 42|step 29|29 against words|
|---|---|---|---|---|---|
|laws with an old link|297, 43|.389|.341|.452|+.063, p .088|
|laws without any old link|215, 40|.311|.376|.542|**+.231, p .0001** (relatives together .010)|
|both sides new in law and field (92 placed cards)|335, 59|.277|.328 (p .078)|.451|p < .0001|

So the lead at 29 is not confined to laws seen before. That it is *larger* on the others (+.168, p .02 two-sided, labels dealt anew over laws) is only suggested.

*Independent:* of the 83 laws only 3 have no relative; chained together the pairs make one group of 76, so chains cannot be a unit (six groups, 64 sign patterns: nothing reaches .05 there, not even step 29 with p .25). I let related laws change sign together in three other ways and also put the listed pairs into the variance:
|question|single laws|10 parts of relatives|9 / 10 broad kinds|pairs in the variance (both / either)|
|---|---|---|---|---|
|(1) 42 against words|.42|.41|.41 / .42|.42 / .42|
|(2) as written against mixed|.001|.001|.016 / .008|.006 / .011|
|(3) 42 against step 0|.40|.39|.39 / .38|.38 / .38|
|29 against words, afterwards|.00006|.003|.004 / .002|.003 / .004|
|36 against words, afterwards|.002|.012|.023 / .012|.015 / .019|

The differences of related laws hardly go together (correlation -.05 to +.06), so the intervals keep their width; the upper end for (1) stays between +.068 and +.076. The limits .05 and .025 hold everywhere for (2). By single mixings (2) is p .0001, .023, .014 (kinds: .003 to .053): the average of three carries it.

**3. The lead of steps 29 and 36: PASS as "seen afterwards, needs its own test"; the choice of step does not explain it.** The largest lead of the eight steps, a law's sign changed for all eight at once: p .0002 by single laws, .003 by parts, .004 and .002 by kinds. Step chosen on one half of the laws and read on the other: +.136 (5 to 95%: +.068 to +.198). Laws drawn again: step 29 is best in 91%, 36 in 8%. *But* the note's "choosing on four fifths gives .495 again" is no second reading: 29 was chosen in all 100 cases, so the number is the same one by construction.
*Step 29 against the others:* against 42 +.137 (36 laws to 4, p < .0001), against step 8 +.070 (p .009), against 36 +.034 (p .09). So "a middle region" is fair, "29" is not singled out from 36.
*The old links agree only in part.* All 45 steps recomputed there: plain texts 93 at steps 29 to 31 against 81 at 42 (p .01) and 50 for words; **bare texts 87 and 87, no difference**; and step 36 lies *below* 42 in both (75 against 87, 74 against 81). On the old links nearly every step leads words. That the end of the pass does no better than words is new here, and unexplained.
*Same kind of agent:* not removable with this material. Both link lists, the grouping, the sorting into kinds and all texts come from Claude models. One thing the note should add: the writing instruction asks for the situation "**and then the law**: how the quantities depend on each other". So the texts *state* the law in words, and what is measured is likeness of such statements, not of bare situations. Names alone, without any written text, reach .219 at step 29 (by lot about .04; from `i2_names.npy`, a file made later for LAYER1 and not among INNER2's checksums), so most of the .495 needs the written texts.

**4. Where the lead at 29 comes from: neither a few laws, nor phrases, nor the kind alone.**
*Few laws:* 39 laws gain, 7 lose; without the five best +.097, without ten +.068, without fifteen +.037. The 114 questions found only by step 29 lie in 42 laws. Copies do not carry it: every law-and-field cell counted once gives .496 against .358.
*Phrases* (mine): stronger surface measures reach .371 (words and pairs of words), .378 (stems and pairs), .375 (letter groups); step 29 leads each by .117 to .125, p .001 or less (stems with pairs and letter groups with relatives together: .001 to .011). I read 14 questions drawn by lot from those found only by step 29: all are sensible links, most in different words (two drugs acting alone and the yield of a many-step synthesis share no stem); in about four the texts also share a turn of phrase ("falls with distance ... set by the balance between"). Likeness of phrasing that no word count sees is not excluded.
*The rule "names without a common stem"* does not make the lead: without it words .438, step 29 .596, step 42 .459.
*Kind* (mine): with wrong answers from the law's own broad kind only (median 55 to 58), a partner is among the first five in .705 and .749 against .583 and .619 for words (p .0003, .0001; with relatives together .003 to .012). So it is finer than the broad kind. Part is kind: 31% and 28% of the best wrong picks are of the own kind, 11 to 12% by chance.

**5. "Word order counts": FAIL as a name, PASS as a number.** What was compared is intact text with the same words mixed, at step 42. Both ways of counting without any order do as well as the intact text there: shared words .351, word vectors .350, intact .358. Mixed text falls *below* the word vectors (.289; one-sided p .02). So at this step, by this figure, mixing *hurts*; that order *adds* something to the choice of words is not shown. I ran one mixing (their first) through all kept steps, one mixing only, afterwards:
|step|0|8|15|22|29|36|42|43|
|---|---|---|---|---|---|---|---|---|
|as written|.350|.426|.386|.364|.495|.462|.358|.357|
|same words mixed|.350|.263|.151|.176|.272|.185|.274|.283|

Mixing hurts at every inner step and mixed text never passes the word vectors, so mixed text is a disturbed input, not a clean "words only" line. Where the idea does have support is **step 29: intact text beats both** the mixed text (+.223, p < .0001) and the word vectors (+.146, p .00002; both .001 to .003 with relatives together). Over the whole ranking it holds at step 42 too (.856 against .782 for mixed text and .775 for word vectors). Both seen afterwards. "More than the words alone" would be the right claim there, still not "relations are held".

**6. Sentences:** next table. *Beside, and new:* the answer to claim 1 depends on "first five". Over the whole ranking (share of wrong ones that lie behind a right one) step 42 has .856 against .730 for shared words, .740 for letter groups and .775 for step 0, each p < .0001 (relatives together .001 to .004); among the first 20 it is .637 against .533 (p .003; together .002 to .020). Part of this is that words are silent on 58% of the pairs, which share no stem; step 0 and letter groups are not silent and lose too. Adding step 42 to words lifts them from .351 to .400 (p .004; together .026 to .035); adding mixed step 42 or step 0 does not (.353, .362). So step 42 holds something shared words lack; it just does not place more partners at the very top. Seen by me afterwards, on the same texts.

## Must change
|where|old|new|
|---|---|---|
|INNER2, result (2)|"**yes.** The states hold more than the choice of words (mixed text is also unusual for the model)."|"**yes:** intact text does better than the same words mixed. This does not show that the states at step 42 hold more than the choice of words: the word vectors, which know no order, reach .350, no worse than the intact text (.358), and mixed text falls below them (.289, one-sided p .02). Mixing may simply disturb the model."|
|INNER2, result (1)|"*Inside beats shared words:* ... **not shown.** A lead of more than about 7 points at this step is excluded for this material."|"... **not shown** for a partner among the first five. A lead of more than about 7 to 8 points *in this figure* is excluded for this material. (Over the whole ranking step 42 does lead words, .856 against .730: review, seen afterwards.)"|
|INNER2, result (1)|"the 87 of 158 found by the review was not a general fact about step 42"|"the lead of 87 against 58 found by the review at step 42 was not met again on these situations"|
|INNER2, Material|"on situations never used before"; "*Fresh* = not among the 206 situations ... **553 situations**"|add: "Fresh in name only: 43 of the 83 laws had a situation among the old links, at least 176 of the 553 share law and field with one, and many of these are the same thing in other words. On the 40 laws without an old link the answers are the same (step 42 .376 against .311, p .09; step 29 .542)."|
|INNER2, afterwards|"(laws 39 to 7, p < .0001, also after counting eight looks)"|"(laws 39 to 7, p .00006; counting eight looks .0002 to .0005; with related laws together .002 to .004)"|
|INNER2, afterwards|"Choosing the step on four fifths of the laws and reading the last fifth gives .495 again."|"Choosing the step on four fifths of the laws gives step 29 every time, so the figure is the same one; it shows that the choice is stable, not that the lead was read a second time."|
|INNER2, afterwards|"it differs in that two separate sets of links agree"|"it differs in that the old links agree in part: for plain texts step 30 was ahead of 42 there (93 against 81), for bare texts hardly (90 against 87), and step 36 lay below 42 in both. The two sets share 43 of the 83 laws, but the lead is not confined to those: on the other 40 it is .542 against .311."|
|INNER2, controls|"laws dealt anew .069, chance .065" beside a table "average over 83 laws"|"laws dealt anew .039, chance .037, averaged over laws like the table (.069 and .065 are averages over questions)"|
|INNER2, forecasts|"names three times .60 *no* (2.4 times)"|"names three times .60 *yes*: like against like it is .221 against .070 over questions, 3.2 times, or .168 against .039 over laws, 4.3 times. The 2.4 divided an average over laws by one over questions."|
|`results/INNER2/look.txt`, last line|"found by step 29 only / words only / both / none: 119 36 151 206"|that is step 36; for step 29 it is 114, 27, 160, 211 (add a note beside the log, do not overwrite it)|
|HANDOFF|"the same line on 553 fresh situations in 83 laws, ... **not shown** at the fixed step 42 (.358 against .351 for words)"|"the same line on 512 questions in 83 laws (553 situations with new names; 43 of the laws had old links), ... **not shown** at the fixed step 42 for a partner among the first five (.358 against .351 for words)"|
|HANDOFF|"word order does count (p .001)"|"intact text does better than the same words mixed (p .001), but no better than word vectors without order"|
|HANDOFF|"steps 29 and 36 lead words (.495 and .462), as step 30 did on the old links"|"steps 29 and 36 lead words (.495 and .462); on the old links step 30 led too, but there so did step 42 and nearly every other step"|
|PACKET, claim 2|"Word order counts at that step"|"Mixing the words hurts at that step"|

## Verdicts
**Claim 1: established with caveats.** Shown: at the fixed step, by the fixed figure (first five), no lead over shared words, and a lead above about 7 to 8 points is excluded, also with relatives together. Not shown: that the states are no better by any figure; over the whole ranking they are (exploratory).
**Claim 2: the number is established, its name is not.** Shown: intact text finds partners more often than the same words mixed (+.069; p .001, with relatives together .001 to .016). Not shown: that order adds anything to what word meanings alone give at that step.
**Claim 3: fairly labelled.** Suggested strongly: the lead survives choice of step, relatives, better word measures, the broad kind and the removal of single laws, and is not confined to laws with old links. Not excluded: that the writer states laws in like terms, that model and link lists know the same textbook likenesses, that another set of texts or another model puts the best step elsewhere. It needs its own reading fixed beforehand.
**Not checked:** whether the links are true; a second writing of the texts (one draw only, so the noise of the writer is unknown); any other model; whether anything was looked at between 13:01 and 13:22; the grouping into laws.
