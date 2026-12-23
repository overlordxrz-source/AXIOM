# Review: do accumulated relationships help or hurt? (X18, gate C, replay with own proofs)
*Independent reviewer, no shared context, 23 December 2026. State reviewed: commit 145736d. Prompt: [PROMPT_HELP_OR_HURT](PROMPT_HELP_OR_HURT.md). Own code and scratch outside the repository; no project file changed except this one. Intervals: 95%, files resampled. "Doublings" as in X18.*

## Verdicts
|part|verdict|
|---|---|
|1 leaks|**none in orders, counts, signals or fitted rules.** With everything after theorem 16,000 deleted, the author's code gives identical places and signals (548 problems X18, 171 gate C). The withdrawn replay's leak is gone from `own2.py`. Two faults at the engine: "strict" is not strict (finding 2), and some closures use library facts stated *later* than the theorem (finding 6)|
|2 X18|**control and stop: confirmed.** The bill is computed as registered. "The control could not be passed" survives a harder test. **Three descriptive claims need changing:** "harmful alone" is true of every order, not of relationships; "few relationships were no better than none" comes from a fixed number of neighbours; "three quarters of the harm" does not survive scattered damage|
|3 gate C|**gate fails, P1 missed narrowly: confirmed**, also with 2,520 problems the author never scored. Scored as worded. One control is mislabelled. Whether the sign is more than a near-copy detector is open in numbers and sequences; in maps it is more. "Nothing from other fields" is right only for three broad groups and this matcher|
|4 replay|**the verdict "own links do not pay for their places" does not stand.** It depends on charging a fact twice when two orders propose it. The opposite is not established either. The explanation offered is half right: remembering only what was in reach does cost the lead, but it seems to act through *how much* is remembered, not through a worse selection|
|5 engine|**"closed" means a valid proof** (all 2,192 scored closures have a proof the kernel accepts), **but not "from the listed facts only"**. 1.4% of the counted closures, and 26% of those "with no facts", have only proofs that use the theorem itself|
|6 claims|21 numbered changes, below|

## Findings by severity

**1. The replay compares bundles of unequal size (changes a verdict).** `own2.py` gives each of K orders B/K places and does not refund a fact proposed twice. A "bundle of 64" held on average 61.7 different facts for own counts and 53.6 for own counts and links. With 64 *different* facts for every arm (orders take turns, duplicates skipped):
|own links over own counts|64|32|16|
|---|---|---|---|
|as published|+46 [−7, 100]|−10 [−45, 19]|−14 [−36, 5]|
|same rule, my code|+46 [−8, 98]|−10 [−44, 19]|−14 [−36, 5]|
|**64/32/16 different facts**|**+66 [12, 122]**|**+71 [27, 122]**|**+31 [10, 54]**|
|the same, circular closures left out|+59 [1, 116]|+71 [27, 122]|+31 [10, 54]|
|the same, closures that lean on library facts not handed over also left out|+40 [−10, 87]|+51 [18, 91]|+24 [5, 45]|
|the same, truly strict memory (finding 2)|−3 [−31, 19]|+26 [0, 57]|+16 [2, 33]|

*("Left out" means left out of the score. Such closures stayed in the memories, and the problems set aside as free because of a circular proof were not put back.)*

Over the dummy, own links win in every version at 64 (+134 [54, 251] with different facts). By the registered rule the main version now passes at 64, narrowly. **I do not claim "own links help":** I chose this rule after seeing the published result, the margin at 64 is thin and goes when the last filter is added, and the strict version does not pass there. What is established is that the published "no" hangs on the way places are counted. It needs one run with the rule for places fixed beforehand.

**2. "Strict" is not strict.** `allnum2.py` tried the 4,284 further theorems only *with* facts, so `i in none` is never true for them. I ran the missing 3,389: **1,758 close with no facts** and were stored all the same. Corrected, at 64 with the author's rule: own links over own counts **−29 [−73, 6]** (published +8), against +46 in the main version. The forecast "strict and main agree on all signs" is therefore a miss.

**3. "Harmful when trusted alone" is not a property of relationships.** At least 3 times dearer than the better of the other two:
|contents C|resemblance S|relationships L|
|---|---|---|
|46%|40%|44%|

Any single order loses this comparison, because it is made with the better of two in hindsight. L alone is the *cheapest* single order (544 tries; C 619, S 688).

**4. "Few relationships were no better than none" is an artefact.** L always takes 100 neighbours. In a memory cut to 1/16 these reach much further away. With the number of neighbours cut in proportion, three random draws each:
|L built from|neighbours|L alone (none: 2,347)|mixture, gain over none|
|---|---|---|---|
|1/16|100|3,320 to 3,416|+.015 to +.037|
|1/16|**6**|2,401 to 2,421|**+.063 to +.099**, all intervals above 0|
|1/4|100|2,580 to 2,673|+.085 to +.121|
|1/4|**25**|2,347 to 2,387|**+.134 to +.169**, all intervals above 0|

"All" gives +.21. The gain then grows by about the same amount per fourfold increase, not faster and faster. Also, this last third is **97% maps**, which the text does not say.

**5. The running score and scattered damage** (harm in doublings on the damaged problems; memory recomputed):
|damage|fixed shares, best for sound memory|equal shares|running shares of the sound world, no reaction|running score|avoided against column 1 / column 3|
|---|---|---|---|---|---|
|by file (X18)|.80|.30|.69|.22|73% / 68%|
|**every second proof, scattered**|.26|.14|.21|.18|**31% / 16%**|
|every proof|1.36|.53|1.08|.30|78% / 72%|

"Three quarters" is right against shares tuned to sound memory, which are the most exposed ones. Plain equal shares lose only .30, without noticing anything. The running score is still clearly the best of the three with damage by file: on the damaged problems it needs 185 tries, equal shares 258, the fixed ones 304. With scattered damage it does react (share of L from .29 to .17) but wins back little; how much could have been won back was not computed.

**6. "Closed" and the listed facts.** Every closing proof was rebuilt and passed to the kernel: 2,669 of 2,671 accepted. The other two (`solve_by_elim`) left open holes, and another engine closes both problems. Negative control: 2,190 of 2,190 proofs were rejected for a different theorem's statement. No `sorryAx`, only the three standard axioms. (Rows where the same theorem followed itself were no control; there the proof was accepted, as it must be.) But:
|best proof found|needed facts, not closable without (1,154)|no facts (1,038)|
|---|---|---|
|uses the theorem itself, directly or through a library lemma|16 (1.4%)|**268 (26%)**|
|not circular, but uses library facts not handed over|327 (28%)|485 (47%)|
|besides handed facts only the solver's own lemmas|131|126|
|no other fact *of the store*|680 (59%)|159|

**Later theorems.** In 350 of the 1,154 (30%) and 607 of the 1,038 every proof found uses a fact of the store that stands later in the library than the theorem; without the solver's own lemmas 39 (3%) and 231. Such closures also feed the own memories. Lemmas outside Init.Data and Std.Data were not counted at all.

Causes: instance search finds the theorem as a registered instance; `simp_all only` uses `@[congr]` theorems; `grind only` brings its own lemmas on integers and bit vectors. The split between rows 2 and 3 is by name and approximate. In 447 of the 1,154 problems every proof found leaves out at least one handed fact, so "own proof" in the replay is the *human* list of facts, not what the engine used. The comparisons between arms keep their signs when circular closures are removed.

**7. "Self-narrowing": the condition matters, the reason given is not shown.** The own memory and "all closable human number proofs" differ in one thing only: the own memory keeps a proof only if its facts all stood in the bundle, that is, if it was already in reach. Lead over resemblance by thirds, author's rule:
|bundle|own (in reach)|all closable, no reach condition|difference in the last third|
|---|---|---|---|
|64|56, 58, 3|80, 95, 97|+94 [23, 190]|
|32|56, 27, −29|86, 87, 51|+80 [12, 173]|
|16|57, 45, −24|86, 91, 19|+43 [7, 92]|

So remembering only what was in reach does cost the lead. The author's practical point (a loop needs a reason to spend effort where it does not yet succeed) is *supported*. But "narrows" suggests a skewed selection. Against that, last third at 64:
|memory|proofs remembered|lead|
|---|---|---|
|own|2,305|+3 [−9, 19]|
|random closable human proofs, same number at every moment (3 draws)|2,305|−37 [−109, 4]|
|random human number proofs, same number (3 draws)|2,305|−49 [−126, −5]|
|all closable human number proofs|5,335|+97 [20, 198]|

A random choice of the same size is no better than the learner's own. It seems to act through *how much* is remembered. (Not a clean test: the random proofs come from the whole past and are less recent.)
Two cautions. (a) Time and field are confounded: the first two thirds are Nat, Int, Fin, Rat and some BitVec, the last is 88% BitVec, UInt and SInt. In the one file that spans the cut (BitVec.Lemmas) own memory led by 5 of 410 before it and by 1 of 390 after. (b) "With human memory the lead stays" holds at 64; it is 86, 77, 44 at 32 and 79, 82, 10 at 16. The fall of the own lead is robust (halves 104, 13; quarters 32, 72, 11, 2; last third minus mean of the first two −54 [−106, −16]).
**Size and fields of human memory do not explain its own result:** cut to number theorems it closes 652 instead of 653. Cut to the *size* of own memory it loses its advantage (397 to 402 against own 517).

**8. Gate C: "giving L a second share costs 3 to 6 points" is wrong.** `last([C, S, L, L])` charges every order 4 times its place and gives L nothing back, so a quarter of the bundle stays *empty*. A real second share for L costs −0.4 [−2.1, 1.4], +1.9 [0.1, 3.5] and −0.9 [−2.1, 0.1] points at 64. The theory note builds on the wrong reading.

**9. Is the sign more than a near-copy detector? Open in numbers and sequences, yes in maps.** Gain of M at 64 where the sign is present, split in two ways:
|field|last name seen earlier|last name new|(fresh problems) whole proof translates|(fresh problems) it does not|
|---|---|---|---|---|
|numbers|+4.7 [−1.4, 9.6]|+3.6 [−1.3, 9.0]|+18.1 (n=83)|0.0 [−2.5, 3.7]|
|sequences|+5.6 [0.0, 12.0]|+2.6 [−3.1, 7.1]|+23.2 (n=56)|−2.6 [−7.1, 1.5]|
|maps|+1.8 [0.0, 3.5]|**+7.1 [3.9, 10.5]**|+16.1 (n=56)|**+1.9 [0.6, 4.1]**|

The first split is known beforehand, uses the author's problems, and shows no concentration on parallel theorems of the same name. The second (an earlier theorem of the same build whose *whole* proof, translated, contains all needed facts) looks at the answer. It is nearly the definition of M succeeding, so its left column proves little; one may as well call it successful transfer. Its right column says that in numbers and sequences nothing is gained unless one earlier proof carries over whole.
**P1 on fresh problems** (700, 830, 990): difference made by the sign +3.6 [−0.5, 8.3], +1.7 [−3.6, 6.0], +2.6 [0.2, 5.3]. Pooled with the author's: sequences +2.7 [−0.5, 5.7], maps +3.1 [0.8, 5.5]. The same picture as published. M added gives +2.4, +0.1, +2.2 at 64: the gate fails again, also with 64 different facts (+1.4, +0.7, +3.0).
Translated beats untranslated in all nine comparisons on fresh problems too (at 64: +3.9, +1.4, +2.0).

**10. "Nothing from other fields".** Between the three broad groups, translated proposals are no better than the same ones untranslated or wrongly translated (author's rule for places: every difference at 64 is 0.1 points or less). That is a real null for this matcher. With "field" taken as library directory (List, Array, HashMap, ...), at 64:
|translated minus|numbers|sequences|maps|
|---|---|---|---|
|wrongly translated|+0.6 [−0.2, 1.8]|+1.2 [0.3, 2.1]|+1.0 [0.2, 1.8]|
|untranslated|+1.3 [0.3, 2.9]|+0.2 [−0.4, 1.0]|+0.1 [−0.3, 0.5]|

No field beats both controls with the author's rule for places; sequences does with 64 different facts (+1.6 [0.7, 2.5] and +1.0 [0.1, 2.0]). So transfer even between near structures is hinted at, not established, and there is no positive control showing that this matcher *would* see transfer between fields if it were there. The sentence about "the founding idea in its strong form" is wider than the test.

**11. "22% fewer" compares two kinds of running score** (last 30 problems with L, all history without). Like for like: 134.8 against 163.8, **18%** (gain .28 [.21, .35] doublings); all history both, 16%.

**12. Registered but not reported in the reading:** L re-dealt within a file (never computed), the price of reading and its break-even, the bill as a sum, the run without earlier last names. From the stored data: sum 221 with L against 269 without; no earlier last name (9,439 problems) 100 against 124; break-even price .0018 tries per entry (on the arithmetic mean bill), against the registered .001. At the registered price the full reading costs 34 tries per problem on average, but most of these entries are also read by S.

**13. The theory note credits the wrong signal.** Agreement among neighbours alone recognises *noisy* memory (.94 on new files) but not *coherent but wrong* memory (.54 on new files, .62 raw; .5 is a guess). There the work is done by how much the proposals resemble the problem (.80).

## What was attacked and held
- **The control was not passable.** Told the truth, with the best shifts of shares picked by grid on the very problems they are judged on (no optimiser, no shrinkage, four starting points): at best 0% of the harm. An informed player of another form, separate running scores for good and bad memory over the last 15, 30, 60 or 120 problems: −18% to +2%. A quarter was required.
- **Published numbers reproduce.** Places of L identical for all 18,765 problems; replay arms S 400, own 471 and 517, human 603 and 653 with the same thirds; gate C sign equal on 415 of 415 problems, bundles differing on at most 2.
- **Time stamps.** The gate C stamp matches the committed file (01:12:30 GMT) and precedes the first output on sequences by 20 seconds. The X18 stamp matches too. The rule in OWN2 has a commit but no outside stamp, and was written after the first replay on the same problems.
- **Room counts** (46 / 25 / 52%, 35 to 37% against 1 to 5%, 92 / 86 / 78% of 116) are correct as counts of the engine's word.

## Exact changes
**results/X18/READING.md**
1. Old: "relationships were harmful when trusted alone and useful when run beside other orders; a running score of recent outcomes avoided about three quarters of the harm from memory that was damaged file by file;" → New: "every single order was often much dearer than the best of the others, relationships (44%) no more than contents (46%) or resemblance (40%), and relationships were useful when run beside the others; a running score of recent outcomes avoided about three quarters of the harm that fixed shares suffer from memory damaged file by file, but only a third when the damage was scattered over single proofs;"
2. Old: "So "hurts when trusted alone" and "helps when run beside" are true of the same memory." → New: "Trusting any one order alone is dear: C is at least 3 times dearer than the better of the other two on 46% of problems, S on 40%, L on 44%, and L alone is the cheapest of the three. So this is no harm peculiar to relationships."
3. Old: "the best running mixture needs 134.8 tries typically with L and 173.8 without it, 22% fewer." → New: "a running score over the last 30 problems needs 134.8 tries typically with L and 163.8 without it, 18% fewer."
4. Old: "## 2. Few relationships were no better than none, many were better" → New: "## 2. More relationships were better (97% of these problems are maps)"
5. Old: "Trusted alone, a small stock of relationships made problems dearer than none, and only the large one paid. Run beside the others it did no harm, and each fourfold increase added more than the one before" → New: "With always 100 neighbours a small stock made L alone dearer than none and added next to nothing to the mixture (.02 to .04). That is an effect of the fixed 100: with 6 neighbours at 1/16 and 25 at 1/4 the mixture gains .06 to .10 and .13 to .17 doublings over no relationships (three draws each), and L alone is about as dear as none"
6. Old: "With shares fixed in advance the bad links cost these problems .80 doublings; with the running score .22." → New: "With the fixed shares that are best in hindsight for sound memory the bad links cost these problems .80 doublings, with equal shares .30, with the running score .22 (185 tries typically, against 258 and 304)."
7. Old: "Scattered damage would not be caught by a running score in this way." → New: "Scattered damage (every second remembered proof) is caught much less: the running score lowers the share of L from .29 to .17 but avoids only 31% of the harm, and 16% against the same shares without reaction."
8. Old (forecast row): "**missed**: from no relationships to 1/16 it got dearer" → New: "**missed** as registered (100 neighbours); with neighbours in proportion L alone at 1/16 is still 2 to 3% dearer than none"
9. Add under Limits: "Registered but not done or not reported: L re-dealt within a file; price of reading; bill as a sum; the run without earlier last names (see the review, finding 12)."

**experiments/loop3/GATE_C.md**

10. Old: "giving L a second share, which adds no information, costs 3 to 6 points at 64." → New: "leaving a quarter of the places empty costs 3 to 6 points at 64 (a real second share for L costs nothing: −0.4, +1.9, −0.9)."
11. Old: "The gain comes from theorems of the same build *inside* a field." → New: "The gain comes from theorems of the same build *inside* a field; in numbers and sequences, on fresh problems, nothing was gained unless one earlier proof carried over whole."
12. Old: "**The founding idea in its strong form, structure carried from one field to another, shows nothing here.**" → New: "**With this matcher nothing could be carried between numbers, sequences and maps. Between neighbouring directories of the library there is a hint, not a result: translated beat wrongly translated proposals by about 1 point in sequences and maps, but not untranslated ones.**"
13. Old: "**P1, the main prediction (.65): missed, narrowly.**" → Keep, and add: "With 1,820 further problems scored in review: sequences +2.7 [−0.5, 5.7], maps +3.1 [0.8, 5.5]; still missed."

**experiments/loop3/OWN2.md**

14. Old: "Own links *carry information, not enough to pay for their places*. Not "links add nothing", as the faulty version said." → New: "Own links *carry information*. Whether they pay for their places is open: not if a fact proposed by two orders takes two places (+46 [−7, 100]), narrowly yes if the bundle holds 64 different facts (+66 [12, 122]), not shown with a memory that is really strict (−3 [−31, 19])."
15. Old: "Strict version: nothing is stored for problems that also close with no facts." → New: "Strict version: nothing is stored for *scored* problems that also close with no facts. *(Fault found in review: the further theorems were never tried without facts; 1,758 of them close with none and were stored.)*"
16. Old: "Strict and main agree on all signs (.7): hit at 64, the only size run strictly." → New: "Strict and main agree on all signs (.7): missed once strict is strict (own links over own counts −29 [−73, 6] against +46)."
17. Old: "With human memory the lead stays: 85, 86, 82. *After the fact, a guess to test:* a learner that remembers only what it could already reach narrows its own memory; the teacher's proofs do not. If true, a loop needs a reason to spend effort where it does *not* yet succeed." → New: "With human memory the lead stays at 64 (85, 86, 82) but not at 32 (86, 77, 44) or 16 (79, 82, 10). The last third is mostly BitVec, UInt and SInt, so time and field cannot be separated. Tested in review: if the learner may also remember closable proofs that were *not* in reach, the lead in the last third returns (+97 at 64, +51 at 32, +19 at 16). So a loop does need a reason to spend effort where it does *not* yet succeed. But a random choice of as many closable human proofs does no better than its own: it seems to be how much is remembered, not a narrower choice."
18. Old: ""Closed" is the tactic's own word with exactly the needed facts;" → New: ""Closed" is a proof the kernel accepts, but in 41% of the counted problems every proof found also uses facts of the store that were not handed over (the solver's own lemmas included), in 1.4% the theorem itself; what is remembered is the human list of facts, not the facts the engine used;"

**research/designs/HRLR_LOOP_V3.md**

19. Status table and heading.
    - Heading, old: "two ways of using relationships failed their counts" → new: "matching failed its count, own links are undecided".
    - Links row, old: "**informative, but they do not pay for their places:**" → new: "**informative; whether they pay for their places depends on how places are counted (+46 [−7, 100] or +66 [12, 122]):**".
    - Matching row, old: "nothing from other fields" → new: "nothing between numbers, sequences and maps with this matcher".
    - Experience row, old: "**no:** own experience" → new: "**not shown** (field and time are confounded): own experience".
    - Old: ""Closed" is the tactic's own word throughout; no finished proof was passed to the kernel yet." → new: "All scored closures in numbers have a proof the kernel accepts (review); some use library facts stated later than the theorem. Of the 1,038 "with no facts", 268 only have proofs that use the theorem itself."
    - Old: "may use *only* the facts it is handed; the library's own hints are switched off." → new: "is handed a list of facts; the default simp set is off, but instances, congruence theorems and the solver's own lemmas stay available."
    - Old: "a running score (X18: the only thing that noticed bad memory)" → new: "a running score (X18: the signals recognised bad memory too, but only reacting to outcomes saved tries)".

**research/ideas/WILL_MEMORY_HELP.md, section 4**

20. Four changes.
    - Old: "Agreement among neighbours recognises *damaged* memory well," → new: "Agreement among neighbours recognises *noisy* memory well (.94) and coherent but wrong memory barely (.54 to .62),".
    - Old: "a second share for an order that adds nothing cost 3 to 6 points. So with many relationships and a small budget, knowing which to use is worth more than section 1 suggests, and the protection "run everything" does not scale." → new: "a quarter of the places left empty cost 3 to 6 points, while a second share for an order already present cost nothing. That "run everything" does not scale with many relationships is a conjecture; it was not counted."
    - Old: "Links from human proofs paid for their places, links from its own did not." → new: "Links from human proofs paid for their places; for links from its own this is open."
    - Old: "Only outcomes said something about the second." → new: "Recent outcomes said a little about the second (11% of the variance), the signals almost nothing (3%)."

**ROADMAP.md**

21. Old: "but own links do not pay for their places and matching fails its gate" → New: "but matching fails its gate and whether own links pay for their places is undecided". Old: "Damage to a memory can be seen beforehand; usefulness could not." → New: "Damage to a memory can be seen beforehand; usefulness could not be seen with these signals on this record."

## For the next replay
1. Fix the rule for places beforehand: B *different* facts for every arm.
2. Remember the facts the engine *used*.
3. Reject closures whose proof depends on the theorem itself; test this in the "no facts" run first.
4. Try every remembered theorem without facts too.
5. Keep a random memory of the same size as a control, and separate field from time.
6. Import only what stands before the theorem, so that instances and solver lemmas cannot bring in later facts.

## Not checked, and limits of this review
- The different-facts rule, the copy split, the directory split and the proportional neighbours were all chosen after seeing the published results. They show that a conclusion is fragile. They are not registered findings.
- As in the original, a problem counts as closed when the engine closes it with exactly the needed facts. What it loses among 64 facts (22% in the author's sample) is charged to no arm.
- While I worked the author committed gate R and a second correction on bundle size (one finisher refuses a bundle containing a fact it has no pattern for). Neither was reviewed.
- Circular "no facts" closures still count as free here, as in the original, also in my strict version. Putting those problems back could move the counts at 64.
- The kernel check covers all scored number closures, 30 of the further theorems and a few dozen from the other fields, not all further theorems.
- Whether a non-linear rule in the seventeen signals could foresee more than 3%; whether outcomes on *similar* problems would.
- The planted worlds were read, not rerun. The extraction scripts in Lean were read, not rerun; I relied on `raw.tsv` and `trees.tsv`.
- "Own" arms still get the human list of facts; how the result changes with the engine's own list was not computed.
- **Breach to report:** one early `grep -r` over the repository's `.md` files only *hid* matches from X16, SEAL and blind instead of skipping those files. The program opened them; nothing from them was displayed or used. `git status` also showed file names in `results/X16`.
