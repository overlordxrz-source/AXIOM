# Independent review of the packet NIGHT2: INNER3, INNER4, INNER5, ROOM1, WHY1 (27 December 2026)
*Reviewer: a fresh agent (Opus 5.6) that took no part in the work. No other file was changed. INNER5 was added by the coordinator while the review ran. My programs and outputs are in the scratch folder `review_night2` (temporary). No graphics processor, no model weights, no web, no other agent, no adviser. A first, unfinished version of this file went into commit 66c038b; this one replaces it.*

## Verdict per claim
|claim|verdict|in one sentence|
|---|---|---|
|**INNER4**|**established with caveats**|The order by step 29 is real and beats every rival outside the inner steps that I tried (best: 11.0 tries against 6.0). But the texts mostly do *not* state their law, the middle step is not shown to be special, and only the *nearest* partner lies close.|
|**INNER5**|**established with caveats**|The three limits are met, also for the 110 questions I call free of hints. "Leaving the law out costs almost nothing" is too strong: for those 110 it costs 1.4 times the tries.|
|**INNER3 void**|**established**|Void by its own control; the named cause is right.|
|**ROOM1**|**established with caveats**|"Too hard" stands. The sentence that this solver "does not even profit from the rule" is wrong.|
|**WHY1**|**established with caveats**|The rule in hand does improve the method. The call for a calculator run follows from the rule but is close to its limit.|

## Replay
|row|outcome|verdict|
|---|---|---|
|1a INNER4 score|identical to score.txt: shared words 14.2, step 0 14.3, step 29 6.0; "(1) ... divided by 2.14 (95% 1.74 to 2.62), laws 40 to 6, p 0.00005 -> YES"; "(2) ... 1.81 (1.49 to 2.21), laws 38 to 7 ... -> YES"; "(3) step 29 needs 0.13 of the blind tries -> YES"; "not void"|PASS|
|1b second merger|identical to score_second.txt: 2.10, 1.79, 0.12, three times YES|PASS|
|1c sum of the states|accf7fd0...efe0a, as in states.sha256. States not made again|PASS|
|1d no link|24 own seeds (1-8, 201-216), 48 tests: 3 times "YES" (6 %), never both in one run|PASS|
|2a INNER3|identical: "0.77 of the blind tries (limit .80)", "VOID"|PASS|
|2b cause|both outputs identical (dealt anew .98 words, .83 step 0, .78 step 29, .99 after centring; earlier figures 1.03)|PASS|
|3 ROOM1|identical: "usable 1 of 24", "READING: TOO HARD"; afterwards "told right 6 of 8", "alone right 0 of 8", "useless right 0 of 8"|PASS|
|4 WHY1|identical: "told wrong ... carried out wrongly 27 · METHOD WRONG 36", "alone wrong ... 6 · METHOD WRONG 54", "difference 5 -> A CALCULATOR RUN IS WORTH MAKING"|PASS|
|5a INNER5|identical: shared words 18.6, step 0 13.6, step 29 6.6, name alone 15.0, law text 5.7; 2.24 (1.78 to 2.81); 1.81 (1.53 to 2.14); .14; YES, YES, YES|PASS|
|5b INNER5, second merger|identical: 2.47, 2.01, .13; YES, YES, YES|PASS|

INNER5 has no states.sha256, so its states cannot be tied to the record later. Please add one.

## INNER4
**Main figure with my own code** (only the list of the 553 old texts comes from the repository): 210 questions, 48 laws, 175 to 200 candidates, blind 47.4, step 0 14.3, **step 29 6.0**, ratio to step 0 1.81. Shared words 14.7 (repository 14.2; I average over ties, the repository draws them). First try right in 40 %, within five in 74 %. Share of blind .127 (95 % over laws .095 to .161).

### Point 1: rivals. All that I tried, mean tries (step 29 = 6.0)
|rival|INNER4|INNER5 (step 29 = 6.6)|
|---|---|---|
|shared words, repository weighting|14.7|19.1|
|no stop list; rare words weigh more; word pairs|15.2; 15.2; 14.4|18.1; not tried; 19.1|
|BM25|14.8, 14.9|18.9|
|character pieces|14.5 to 15.6 (4 sizes)|18.1, 17.9|
|only the law part of the text; only the first sentence|22.6; 30.0|not tried|
|text length|46.9|not tried|
|kind of statement (14 hand-made word classes)|24.8|25.7|
|latent topics|14.3 to 17.0 (4 sizes)|15.5 to 18.5 (3 sizes)|
|average of word vectors, several weightings, first components removed|12.1 to 15.9 (18 settings)|13.4 to 16.8 (5 settings)|
|word-by-word soft matching|14.0 to 15.2 (5 settings)|not tried|
|step 0, components removed or whitened|14.4 to 18.9 (7 settings)|not tried|
|mixtures of the above|11.7 to 12.5 (6)|14.2, 12.6|
|step 0 or word vectors, scale learned on the 83 old laws|12.3 to 15.3 (6)|16.1 to 16.9 (3)|
|the same step 0 + shared words|**11.0, best outside the inner steps** (1.69 times more tries, p < .0001)|14.2 to 14.6|
|average of each field removed|11.6 to 16.8 (6)|not tried|
|names, word vectors; + words; + step 0 + words|25.3; 13.7; 11.9|18.3; not tried; **11.7, best outside the inner steps** (1.68 times, p < .0001)|
|step 8, as in the repository|8.1 (1.19, p .002)|8.4 (1.10, p .05)|
|step 8, own scale; field average removed|7.4; 8.0|8.4; not tried|
|**step 8, scale learned on the old laws**|**7.0**, 7.3, 7.4 (1.07 to 1.10, p .16 to .06)|**7.7**, 7.7, 7.9 (1.04 to 1.09, p .23 to .08)|
|step 8, first components removed or whitened|10.1 to 12.2 (7 settings)|not tried|
|other steps as in the repository: 15, 22, 36, 42, 43|9.5, 9.1, 8.8, 9.4, 9.4|10.1, 11.0, 8.5, 9.8, 10.2|
|name alone at an inner step|same names, see right|step 8 27.6, step 29 15.0|
|*step 29 treated otherwise:* components removed or whitened; field average removed; scale learned on old laws|6.7 to 9.5 (7); 6.0; 5.5 to 5.7|not tried; not tried; 6.0 to 6.5|
|*step 29 added to* shared words; half their weight; step 8|6.6; 5.9; 6.5|not tried|

*How to read this.* Picking the best of so many favours the rivals; they still stay near 11 to 12. So nothing on the surface of the texts that I could think of explains the 6 tries. **But an early step does nearly as well as step 29 once its scale is learned on old laws.** "Half-way through" is then not shown to be the special place.
*Limits of my rivals.* The word vectors were recovered from saved step-0 averages (held-out agreement .85), not read from the model. A good modern sentence-likeness model is still missing as a rival; that hole is open. The learned scales also help step 29 a little (last lines of the table).
*Two faults of my own, repaired:* a tie rule that was unfair to word rivals, and two rows of "1.0 tries" that came from an empty name, not from a rival.
**The scale matters.** Plain cosine at step 29 needs 21.4 tries (INNER5: 22.9), worse than shared words. The result needs each component divided by its spread. The spread of the new texts alone does as well (5.7), so no old text is needed.

### Points 2 to 5
|point|finding|verdict|
|---|---|---|
|2 few laws?|The ten best laws hold 46 % of the lead; without them 1.68, p < .0001. Median law 2.26|PASS|
|2 close fields?|Partners and candidates only from another group (matter, life, society, computing): 6.9 against 17.3 words, blind 45.7|PASS|
|2 near relatives among the new laws|Leaving out ten pairs that I call relatives (for example 13 and 17, 9 and 28) changes nothing: 5.9 against 14.4|PASS|
|same collector?|Candidates and partners of one collector only: 4.2 against 9.4, blind 26. *Partner named by the other collector:* only 9 laws, 16.9 against 28.1, blind 61. On the same questions, one partner from the other collector lies 1.18 times further than one from the same entry (p .24). Not shown, not excluded|PARTIAL|
|same writing call?|Partners never share a call. Without candidates of the same call: 5.6. The rule costs step 29 a little, it does not help it|PASS|
|3 second method|Whole laws left out as question *and* candidate (jackknife): words 2.15 (1.76 to 2.63), step 0 1.81 (1.45 to 2.27), step 8 1.19 (1.04 to 1.36). 200 splits into halves with nothing in common: both halves lead every time. Laws dealt anew 500 times: highest lead .36, real lead .77|PASS|
|4 texts state the law?|**No, mostly not.** See below|**FAIL**|
|5 fixed beforehand?|Step 29 is in the program since 00:27 (d381da3), program last changed 00:51, texts 01:11, score 01:13; nothing else changed in between|PASS|

**Point 4, by eye.** I read all 48 laws with all 210 texts, not only 15. *Mine alone, made knowing the aim, so a rough count.* The text states its law in **45** (21 %), points at a part of it in 85, and says something else in **80** (38 %). Examples of "something else": all four texts of law 24 (how far one member can lie from the mean), five of six of law 19 (moving a member raises both averages), all of law 0 ("at least half" appears nowhere). Two texts contradict their law: the peptide text of law 15 says that order matters, the reserve-team text of law 30 prefers the pool. The temperature text of law 31 states law 28.
- Step 29 by my marking of the question's text: states it 3.8 tries, part 5.9, something else 7.7 (words 6.8, 13.3, 20.5).
- Both texts state the law (9 laws): *no lead* over words (2.4 against 2.1). **The lead comes from the pairs that do not both state it.**
- Of 112 pairs found within two tries, 71 share two or more word stems, 28 one, 13 none.
- *Do the situations obey their laws?* Mostly yes. Doubtful to me: hermaphrodites (law 8), scaffold routing (25), soil gases (36). Laws 24, 27, 31, 36, 44, 45 and 47 are inequalities that hold for any suitable numbers, so many "wrong" candidates obey them too. Without these seven: 5.0 against 12.2, blind 40.6.

**A typical partner is not close.** The figure is about the *nearest* of 3.3 partners. The average partner stands at place 24 of about 180 (words 50, step 0 43).

## INNER5
**Own code:** 206 questions, blind 47.4, step 0 13.6, step 29 **6.6**, name alone 15.0, law text 5.7. Share of blind .140 (.099 to .188). First try right 33 %, within five 69 %.
|point|finding|verdict|
|---|---|---|
|1 do the questions give the law away?|I read all 210. By my stricter marking **100** name the mechanism or the very quantity of the law; the checker marked 4 of these 210. It looked for sentences that tell the behaviour, so it did its task, but the task was narrow. Hinting questions 4.2 tries (.09 of blind); **the other 110: 9.4 (.20 of blind)**, words 24.4, step 0 19.7, both p < .0001. All three limits still hold|PARTIAL|
|"costs almost nothing"|Same questions, law text against question text: all 1.14 times (p .045); the 110 free of hints 1.38 times (6.7 to 9.4, p .011)|**FAIL**|
|2 same writer on both sides|Cannot be settled here: there is no second writer. The name alone already gives 15.0 (.32 of blind), and the *names* were chosen by collectors who had the law in hand ("Where two singing birds sound equally loud")|NOT RUN|
|neither side says the law|Question free of hints and partner text that says something else: 30.9 of 75.7 blind (.41), words 50.9 (p .001). Better than words, but above one third. *Fewer partners count here, so this is not the registered measure*|PARTIAL|
|3 rivals|Table above: best outside 11.7; step 8 7.7|PASS|
|4 chosen after the result?|Registered 22f8ba9 01:15, texts 01:17, marks 01:19, score 01:21. Program unchanged, no line of the plan removed. INNER4's result was known when INNER5 was planned, and the plan says so|PASS|
|robustness|Other field group 7.4 (words 21.1); same collector 4.4 (11.5); other collector, 9 laws, 18.9 (34.4), blind 62; jackknife words 2.27 (1.79 to 2.88), step 0 1.81 (1.49 to 2.19), **step 8 1.10 (.96 to 1.26)**|PASS|

## INNER3
Void is right. My code gives the same after-the-fact figures with new candidates only (blind 41.0, step 0 10.0, step 29 5.3). The common mark is visible: likeness among new texts .022, new to old .000. Centring the new texts removes it. The earlier figures pass the same control (1.03). INNER4's texts carry the same mark (.024), and there it can do no harm.

## ROOM1
Own count: 3 right of 192 alone, 17 of 160 told; 1 of 24 usable. On problem 11 the endings of the six right tries show the right set-up; their sums are off by up to 1.8 % and pass by the 2 % rule. "The content helps" holds for this one problem.

## WHY1 (point 6)
- *Problem by problem:* method right more often told in 11 problems, alone in 3, equal in 10 (sign test p .03; sign-flip p .006). Rule as formula 17 of 39 against 3 of 36, rule in words 10 of 24 against 3 of 24. So the comparison holds, and not only where a formula could be copied. **PASS**
- *It leans on the repaired lines.* 13 of the 27 count only after the sorter undid a slip (E2); alone no try got that. Without them it is 14 of 63 against 6 of 60 (p .055). The sorters saw the rule beside each try, and a told try often shows that it had it. **PARTIAL**
- *The trigger is close to its limit.* Both sorters: 5 against 0, limit 4; problem 22 meets its condition exactly, with nothing to spare. By the lines of sorter 1 alone: 4 against 1, so 3, *no run*. Sorter 2 alone: 4 against 0. Sorter 1 is the one that changed two set-ups after the adviser's comment; the drafts are not kept, so the effect cannot be checked. Problem 11 was usable without a calculator already. **PARTIAL**
- "Arithmetic is the bottleneck may not be said" is right: 14 of 63. **PASS**

## Sentences that say more than was shown
|where|sentence|better|
|---|---|---|
|INNER4 (a), and the packet's scope|"The texts state the law"|"The writer was asked to state the law. By one reader's count about a fifth do, two fifths point at a part, two fifths say something else. The likeness is one between descriptions written from names that were chosen for their law."|
|INNER4|"half-way through, an order in which things ... that obey the same law lie close together"|"an order, after dividing each component by its spread, in which the *nearest* of about three partners stands at place 6 on average and a typical one at place 24 of about 180. Step 8 with a learned scale does nearly as well."|
|INNER4, packet|"the first situation that obeys the same law"|"the first situation *collected for* the same law"; seven laws hold for any suitable numbers|
|INNER4, 4|"The reading rival gets weaker"|"On the 19 laws marked 'not widely stated' the lead is as large. Each collector was *told* to bring at least 12 such laws, so the mark is partly made to order. This does not test what the model has read."|
|INNER4|"a piece of the space the owner means by HRLR, found in place"|"a likeness order that such a space would need; whether the model uses it is not tested"|
|INNER5, 2|"Leaving the law out costs almost nothing ... the description of an unsolved situation is enough"|"Leaving out the *sentence* costs 1.14 times the tries; where the question holds no hint, 1.4 times (9.4 against 6.7). The library texts often did not state the law either."|
|INNER5|"law stated on both sides" (table, title line)|"INNER4's texts on both sides"|
|INNER5|"the finding half of HRLR, bringing an unsolved problem to its relatives ..., is present inside a finished model"|"For *solved* problems, named by someone who had the law in mind and described by a model that knows it, the order brings a prepared relative forward among about 190. It does not say when there is none."|
|INNER5|"can be read without training"|add: "but not without the scale; plain cosine needs 23 tries"|
|ROOM1|"a solver that does not even profit from the rule itself"|**wrong:** 17 of 160 told against 3 of 192 alone, and WHY1 finds the method right far more often. "It profits, but far too rarely to be used."|
|WHY1, 1|"told would lead on 5 problems"|add: "limit 4; one of the five exactly at its condition; 3 by the lines of sorter 1 alone"|

## What would raise the trust most
1. Problem texts and names from somebody who does not know the law, or taken from real sources.
2. A second writer for one of the two sides.
3. A good sentence-likeness model as rival (a download: the owner's decision).
4. Step 8 with a learned scale as a fixed second arm in any repeat.
