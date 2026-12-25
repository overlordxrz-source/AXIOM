# How can HRLR be tested? (25 December 2026)
*Proposed by Astra, passed on by the owner ([message](../../directives/2026-12-25_VC_AND_HRLR_RESTATED.md)): a scientific assessment of how to investigate "a relational latent space connecting structurally related concepts across genuinely different domains, including comparisons against ordinary learned representations". What HRLR means is taken from the owner's own words, not from that sentence. Paper only: nothing was trained, no model was run, nothing is registered. Sources: [own record](OWN_RECORD.md), [literature](LITERATURE.md), [material on this Mac](MATERIAL.md). Numbers from papers are second-hand (read through a page reader). Review: section 12.*

## 1. Short answer
1. **HRLR can be tested, in parts.** For one part, *sorting* things from different fields by kinship instead of by topic, others showed in 2026 that ordinary means go a long way: an ordinary embedding, given the right examples, learns to find "ideas usable from another topic", also for areas left out of the training. (That is thinner than "built alike": a cited paper on another topic for which a language model found two matching objects and one shared relation.) Repeating that would be the easier substitute question.
2. **What nobody was found to have joined** is the heart of the idea: links that nobody supplied, between far fields, that are really *used* to solve a checkable problem; pieces from *several* fields; and false links thrown out. The nearest case is a [2026 system for biomedicine](https://arxiv.org/abs/2605.11258): an ordinary prompted model finds the far field itself, and four of its ideas were built and scored on outside tests, some with the best results. It has no step that rejects, and no test that the analogy made the gain.
3. **The first tests need no training:** hand the right far relative over and see whether it helps at all. If it does not, handing over single far relatives *everywhere* is not worth it for that solver and material; picking where one helps stays open. The layer (b) and the soup (c) stay open: handing over one relative as text does not test them.
4. **There is not enough natural material on this Mac for a fair test** (section 8). The first step is therefore neither a model nor training but finding problems from different fields that really are built alike, marked by someone else.

## 2. The claim, taken apart so that each part can fail alone
The owner's picture: a space for topics and structures, on top of or below the space for words, in which everything is linked by how it functions, so that a problem can be seen in the form in which it is easiest and the answer found from a soup of many fields. Three readings ([ledger](../../../IDEAS-LEDGER.md)) and two conditions that hold for each:
|part|says|
|---|---|
|**(a) map**|problems with the same build lie together although their fields and words differ, *and* neighbours share a working method|
|**(b) layer**|the map stands beside the word space of a model, is read and written, and the answer really comes through it|
|**(c) soup**|an answer is put together from pieces of several fields, found by their links|
|condition 1|the system finds the links itself; nobody gives it the pairs|
|condition 2|it rejects links that only look right|

**A first, simplest part of it in one line:** *things should be stored under the address of their build, not of their words.* The owner says more than that: *connected*, "how they function between each other", links between links. Lying close is only the simplest kind of link. A hint that this gap is real: in one study a language model that *reads* question and candidate together puts the right paper from another topic into the first ten in .81 of cases, the best ready-made *address* (embedding) in .26, chance .07 ([Cross-Pollination Retrieval](https://arxiv.org/abs/2610.25678)). If a language model first writes down an imagined answer and that text is looked up by plain word overlap, .44 is reached without any training. Reader and address are two different systems, and the labels came from a language model as well. So it does not show that *one* system knows a link it cannot find. That is what test T2 is for. People are reported to be alike: few notice a far analogy without a hint (Gick and Holyoak 1980).

## 3. A real case that looks like the idea, and what it does not prove
In November 2026 a machine-checked proof of the Riemann hypothesis was released; the Lean organisations are reported to have checked it (their kernel accepts it). An objection (some parts are true for trivial reasons) was looked at in an [independent audit](https://arxiv.org/abs/2611.37492): by itself it does not break the proof; the audit says that it is no certification either. By its author's account it descends from an argument in another field, counting points on curves over finite fields. [Banks' exposition](https://arxiv.org/abs/2612.09198) (section 2.2, read by me) prints a *dictionary* of the two sides, calls it an analogy and not part of the proof, and shows two holes in it. Whole numbers have no evident multiplicity: a chain of "theta lifts" takes that part, and by the author's account the length of the chain was suggested by the AI model that worked with them. Curves have one Frobenius map, here every prime has its own: that is met by letting all of them act on one finite set and by a separate correction for each pair. [Another study](https://arxiv.org/abs/2612.00887) looked at 58 steps: in 48 one earlier argument already does the whole inference, in 7 of the other 10 a combination of earlier ones does. It calls the rebuilding of the whole proof from earlier work still conditional; the steps were picked in hindsight and not rated blind. The repeated lifts are one of the 3 steps for which neither was found.
- **For the idea:** the pattern *find the relative, write the dictionary, see where it breaks, repair it, check* is the loop the owner describes, in a hard and real case.
- **Against overreading:** the human author names the analogy as their own, and this kinship was known long before. One success, looked at because it succeeded. The AI model is credited with suggesting the *length* of the chain, not with finding the kinship; to call that part of the repair is my reading. Nothing in these papers shows a separate space for structure at work; they do not look inside the model.
- **For the design (my inference, not theirs):** the hard part was probably not finding the relative but repairing the dictionary where it breaks. None of the tests below reaches that. It is the long-range goal.

## 4. What we already know from our own work
- (a) and (c) as meant were **never tested here**; almost every success used links or structure we had supplied ([record](OWN_RECORD.md)).
- **Nearest test of (b): negative at small scale.** In [H3-E1](../../experiment_reports/H3E1.md) a workspace with separate slots for relations was not better than one plain vector (unseen pairs .827 against .990). No word space, no fields, operations supplied. The strong form, a large space added to a language model, stands in [HYPOTHESES](../../../HYPOTHESES.md) as not testable at our scale. T3 and T4 below are a small form; a "no" there would not refute the large one.
- **The one count on natural material is a warning.** [Gate C](../../../experiments/loop3/GATE_C.md) translated facts between theorems of the same build in Lean. Translating carries information, but neighbours from *other* fields made the bundle of helpers worse (-5.5 points in sequences, -0.8 in maps).
- **Links without pairs have a limit that can be proved.** If a structure has a symmetry, two different links fit equally well, and no reader of the structure alone can choose ([X16 note](../../foundations/X16_POPULATIONS.md)). Then only trying the link and checking it can decide. This speaks *for* the owner's version, in which links are tried and rejected.
- In the loop field PAIRS1 few building blocks serve most problems, [largely because the simplest formulas do](../../../results/PAIRS1/blocks/READING.md): the 19 shortest, picked blind, serve 84%, the best 19 serve 97%. A lesson for every test below: *"take the simplest" is a rival of its own.* It has an exact answer key, so it can test *instruments*. It is one field made by us, so it says nothing about HRLR.

## 5. The tests, in the order in which they can stop the line
*Fourth version, 25 December, night. The third one was attacked by two fresh agents, one on the [logic of the rules](../../reviews/REVIEW_HRLR_TESTS_V3_LOGIC.md), one on [size and cost](../../reviews/REVIEW_HRLR_TESTS_V3_SIZE.md): 14 and 9 changes, nearly all taken over. Where they pull against each other, section 12 says what I chose. Third version: commit b2cc7cc. A third fresh agent then [attacked the fourth](../../reviews/REVIEW_HRLR_TESTS_V4.md); its twelve changes are in the text below (before them: commit 49df6ac). Paper only.*

**Words.** "Points" = problems solved, or true relatives found, per 100 questions, checked by a machine. **Far relative** = other field, few shared words, same build according to someone else's record. **False relative** = many shared words, different build. **Near relative** = same field, same method. **Dictionary** = a list of which thing here plays the part of which thing there. *It is written by someone who has not seen the solution, names all quantities and no method.* "**Above 0**" = the whole 95% interval of the difference. "**Below 5**" = not above 0, and its upper end is under 5 points. Intervals run over *kinds of build*, never over single problems, and where something is trained over kinds and starts together, both sources of chance added. "**Beats**" = above 0. What is neither pass nor stop nor named otherwise is **undecided**.

**Step 0, material** (section 8). **Step 1, a pilot with about 100 problems:** nothing · random example · near relative · the right method named in one sentence. **Yes, this solver uses examples** = the near relative beats the random one: a true gain of 15 points is seen in 6 to 8 of 10 cases, one of 7 points in about 1 of 5. So 100 problems cannot say *no*. A second pilot can, with 120 kinds of ordinary problems and 8 of each, judged alone: it ends *this solver* (not the idea) if the near relative and the method sentence both end below 5 against the random example, which happens in 3 of 4 cases when nothing helps. It needs no far relatives. Without a yes: another solver or other material first; no verdict on HRLR.

**What a stop ends.** *T1:* only handing over single far relatives everywhere. *T2:* only the claim that a second space is needed for *finding*, for this material and this size of pool; T3 can still be run, but passes only if A finds more than that address; rejecting has its own verdict. *T3:* the learned arms; not storing by build, if a hand-made code did as well. T4 and the second part of T5 run only after T3 has passed; the first part of T5 waits for none. After *undecided*, *open pass* or *no verdict*: more material or another solver first.

### T1 · Handed over: is there anything to gain? (no training)
*Same solver, equal length, every example correct:* nothing · random · false relative · far relative · far with dictionary (the **package**) · package with both lists of things, each in an order drawn by lot, no pairs (the **unpaired** one) · dictionary alone · method in one sentence · near relative.
- **Pass:** the far relative alone beats nothing, random and false relative; **or** the package beats all three *and* the unpaired one. **Open pass:** the package beats all three, but neither of these holds: *any extra text about the problem might do the same (a list of its quantities, for example), and it counts for nothing in section 10.*
- **Stop:** no pass of either sort, the near relative beats the random example, *and* each of three forms (package, far relative alone, dictionary alone) ends below 5 against the best of nothing, random and false relative.
- **Read, but decides nothing.** *Only after a pass:* package minus dictionary alone above 0: the example itself adds something. Below 5, and the dictionary alone beats all three: **the link is enough**, a result of its own. *Method in one sentence:* if the package ends below 5 against it, the name of the method would have done as well.
- **A pass** says that a far relative *or its dictionary*, handed over, can help this solver. It shows no space. **A stop** says that single far relatives gain on average less than 5 points more than the best of nothing, a random and a false example. The gain over nothing is reported beside it and can be large: then any example helps as much. A system that picks *where* a relative helps can still gain. (b) and (c) stay open.
- *The far example must not hold the answer:* a program that only copies from it must score 0.

### T2 · Ordinary address: does an ordinary space already find it? (no training)
*Find the far relative in a pool by:* shared words · shared words after the model has written an imagined answer · vectors of ready models · the *same* model reading each pair, its cost charged. Reported apart: hand-made addresses, by build and by behaviour.
- **Fixed beforehand on other questions:** the *one* ordinary address that is judged (the best there), the length of the list (the first ten) and each way's threshold for "none". **Found** = the true one is among the first ten, counted on questions that have one and before any "none".
- **The pool:** 150 candidates, all from fields other than the question's, alike in length and way of writing; the random ones also match the true one in shared words. Every pool holds false relatives; how many is fixed beforehand. Pool and list are fixed because the verdict hangs on them: with the same instruments the first ten give "pass" and the first thirty "stop". How finding falls off in larger pools is reported.
- **Rejecting:** in a fifth of the questions the true one is taken out. Every way may answer "none". Wrong acceptances are reported.
- **Chance** = the better of drawing lots and the blind rule "fewest shared words". **No verdict** unless the whole interval of reading lies at least 20 points above chance: a weak reader sees nothing that an address could miss. Else E = (address − chance) − .8 × (reading − chance).
- **Pass:** the interval of E lies below 0: the ordinary address misses much of what the model sees when it reads. **Stop:** it lies above 0, the address itself finds more than half (whole interval above 50), and no hand-made address beats it (one made like the answer key is left out): for *finding*, no second space is needed here. **A hand-made address wins** (same exception): E lies above 0, but it beats the ordinary address: storing by build finds more; whether it can be learned is T3's question.

### T3 · Learned without pairs (small training; needs the owner's yes)
Arms in section 6. *Can demands without any pair give an address that finds and helps on fields left out of the training?* Pool, list and blind rule as in T2. For solving, the first of the list is handed over. *(My choice; its price, computed by the reviewer: if the first is the right one in 25 instead of 60 of 100 questions, a useful A passes in solving in 62 instead of 100%.)* Every field is left out in turn.
- **Asked first: does anybody find?** An address is credited (A in *pass* and *map*; the address or code in the last two stops) only if it lies at least 20 points above chance, whole interval. If no arm does: **no verdict, nobody finds**, whatever else holds.
- **Pass:** *in finding* A beats A0, the ordinary address judged in T2, C and each hand-made code; *in solving* it beats handing over nothing *and* handing over a random example. It is called **holds for these fields**. *Holds for fields never seen* needs an interval over fields above 0 as well.
- **A map without shown use:** all beaten in finding, but no gain over both shown in solving. Neither pass nor stop.
- *Reported, no gate:* A's lead in *solving* over the other arms, beside the lead one must expect (lead in finding × worth of a right relative in T1). With 15 points in finding and a relative worth 10, that is 1.5 points, too little to be seen. So a pass does **not** say that the better finding is what solves more.
- **Stop, in finding,** with different meanings; if several hold, all are named: *the demands without pairs fail*, if A+ beats A0, A and the rule "fewest shared words", and A − A0 ends below 5 · *any second training does it*, if A beats A0 and A − C ends below 5 · *a ready-made address does it*, if A beats A0 and ends below 5 against the address of T2 · *learning is unnecessary*, if A beats A0 and ends below 5 against a hand-made code.
- **Ordinary training is enough,** if neither A nor A+ beats A0 and A0 finds more than 80 (whole interval). **No verdict** if neither beats A0 otherwise.
- **Rejecting holds** if, with thresholds at which every arm keeps a true link in 40 of 100 questions that have one (an arm that finds fewer counts as always accepting), A accepts fewer false ones than A0 and than the address of T2, and one in fewer than half of the questions that have none (whole intervals). Otherwise that part of HRLR stays open, whatever else passes.
- Second question, reported apart: must it be a separate place (B against A)? Also apart: kinds of build that occur in the training fields, and kinds that do not.

### T4 · Swap: does the answer come through it, and what travels? (training of a solver that reads the address; needs the owner's yes)
*Only for a solver that reads the address itself while solving; handed-over examples stay the same in every swap. Run with arm B, and with a control address that holds only the method's name. Every share is taken minus the share found when the same problem is simply run again;* follows *and* holds *must also lie above the same share after the address of a random third problem with another method is put in (else a solver that is merely thrown off would pass). The solver is run so that a rerun changes at most 5 of 100 answers; otherwise more pairs. Only if B, too, passes T3's rule in finding; else no verdict.*
1. Exchange the build address of two problems with different methods. **Follows** = the share that takes over the other method lies above 0.
2. Exchange it between two problems of the *same* build from different fields, whose relations are renamings of each other (a program checks this; section 8 found few). **Still** = the share that changes ends under 5.
3. Same method, same question, **one relation turned round, so that no renaming undoes it** (a program checks this). **Holds** = the share with the *predicted* intermediate step lies above 0.
- **No verdict,** asked first and shutting out the others, if the solver follows neither this address nor the control address, also with the word address emptied: then it reads none.
- **Pass, (b) in a small form, shown for exact renamings only:** follows, still, holds. **A method label travels:** follows, still, and 3 ends below 5; one bit of address can do that. **Stop, idle:** it neither follows nor holds, and the changes in all three swaps end under 5, also with the word address emptied. **Spare:** the same, but it follows once the word address is emptied; no pass.

### T5 · Soup: can pieces from two fields be joined?
*All problems for which someone else's record names two pieces from two fields. None is picked by its result: picking builds the pass in, and a useless soup would never collect its material.*
- **First part, no space, no training:** both pieces · the first alone · the second alone · the first with a wrong partner · the second with a wrong partner · nothing; two tries each, solved = either try is right. **Helps:** both pieces beat all the others, *and* their gain over nothing is larger than the two single gains added (above 0). *Without the second half:* **two single helps**; each piece may serve other problems, and it counts for nothing in section 10. **Stop:** both pieces do not beat all the others and end below 5 against the best of them, and the near relative beat the random example for this solver (pilot or T1).
- **Second part, only after T3 has passed:** links (the address that passed) against the best ordinary address (which may search again after its first piece), each hand-made code and "always the most common pieces"; equal number of tries, false pieces mixed in. *Found* = both pieces among the first ten. **Pass:** links beat each of them in finding, and handing over nothing *and* a random example in solving; leads in solving are reported as in T3. **Stop:** not so, and the lead in finding ends below 5 against one of them.
- Where a machine can vary a piece, a sample is crossed (two versions of each piece): the right answer must change with either. Reported, no gate.

### Why the near relative is a must
Inside mathematics the comparison has been made: examples with the same solution graph beat look-alikes and random ones (34.3, 27.6 and 18.6% for a very small model; 74.4, 72.8 and 66.3% for a large one, [graph-based retrieval](https://arxiv.org/abs/2411.16454)). In [another study](https://arxiv.org/abs/2606.13680) good examples made a solver *worse* (43.3 to 37.7) until it was trained to use them (47.4). For *far* relatives no such comparison was found, in few searches. That is the gap T1 fills.

### Size and cost
*Computed in models by the [size reviewer](../../reviews/REVIEW_HRLR_TESTS_V3_SIZE.md); the first two rows agree with the earlier checker's model. Assumed: the gain differs between kinds by 10 points. A pilot of 100 problems cannot show whether that is so. T1 therefore begins with 60 kinds; only the* width *of its intervals is read, never the lead, and the final number of kinds follows from it.*
|T1|a true lead of 5 points passes|a useless relative is stopped|
|---|---|---|
|20 kinds, 940 problems, one answer each|21 to 24%|16 to 37%|
|120 kinds × 8 problems, one answer each|51 to 55% (7 points: about 90%)|73 to 78%|
|**120 kinds × 8 problems, four answers each**|**about 81%**|**92 to 94%**|
|if kinds differ by 20 points|260 kinds with four answers, or 350 with one|the same|

The second half of T1's pass rule is newer than this table. In [a made-up model of mine](../../../results/HRLR_MATERIAL/rules_v4/grid.txt) it ~~costs 2 to 4 points~~ costs 2 to 4 points if the control package is worth nothing. *If it keeps the 2 to 3 points of the bare example inside it, a lead of 5 passes in only 33 to 54%, one of 7 in about 83% ([reviewer](../../reviews/REVIEW_HRLR_TESTS_V4.md)).* So 120 kinds are enough for a lead of 7, not of 5. A useless relative is stopped in 97 to 98%.

|test|needed for about 8 of 10 right verdicts (T1 at a lead of 7, T3 at 7, T4 when nothing is idle)|computing time on this Mac (speeds assumed)|
|---|---|---|
|pilot|100 problems|1 to 5 hours|
|T1|120 kinds × 8, four answers|48 to 320 hours (one answer: 12 to 80)|
|T2|60 kinds × 10 questions|about 10 hours|
|T3, finding|200 kinds × 8 questions in 8 fields, 5 starts per arm and left-out field; 10 to 24 fields for "fields never seen"|31 to 184 hours|
|T4|60 kinds × 4 pairs, 5 starts|40 to 80 hours, at the limit of 16 GB|
|T5, first part|160 kinds × 8, no picking|15 to 95 hours|

So computing is not the wall. **Material is:** T1, T3 and T5 need between 120 and 200 different kinds of build with 8 problems each (more kinds if each has fewer), and this Mac holds about nine good structures (section 8). ~~At least 20 kinds~~ and ~~the size table with every problem as independent~~ ([output](../../../results/HRLR_MATERIAL/crosscheck/t1_rule.txt), kept) are withdrawn.

## 6. T3: how can a space learn build without being told the pairs?
This is the owner's demand of mid-December ("even if the explicit correspondence between those domains was never taught"). Candidate: the build address is trained by three demands: *rename everything, the address must stay; break one relation, the address must move; two problems of one field that no renaming turns into each other must lie apart.* "Everything" = the words for things *and* for relations, replaced by lot, anew each time, from one list used for all fields; how well the field can still be guessed afterwards is reported. *Break* = leave a relation out, turn it round or give it another word, and only if no renaming undoes the change; a program checks this (without the check 26% of new words and 21% of turned relations were undone by a renaming in 1,280 small cases). Who writes down the relations of each problem has to be fixed before anything is registered. (If renaming stays inside each field, both demands can be met while the fields lie shifted against each other: Astra's example.) No pair from two fields is ever shown. **What the demands do not say** is how near two *different* builds should lie. On exact renamings the learned address can at best equal the hand-made code F1, so T3 is judged on relatives that are *not* exact renamings; exact ones are reported apart. The third demand may also push unknown relatives apart; that is a risk of the design. **The first demand is not new:** computer code has been treated so since 2020 ([ContraCode](https://arxiv.org/abs/2007.04973)), and school mathematics too, with solving as the measure ([graph-based retrieval](https://arxiv.org/abs/2411.16454): 37.1 with renamed and reworded copies, 33.7 untrained, 39.2 with labels). In ContraCode's own test renaming mattered least of its changes, a warning. What was not found is the use across *far fields*; the search was short.
**The main question is the demands, not the place.** "One address against two" has no fixed meaning until it is said what trains the word part and which part is asked. With made-up vectors the reviewer got any result wanted: one address better (.93 against .81), much worse (.01) or equal (.81), depending only on that reading. So:
|arm|what it is|answers|
|---|---|---|
|A0|one address, ordinary training on the same texts|"ordinary training is enough"|
|A|one address, *all* demands including the ordinary one, a small read-out for each demand|**first question: do the demands, without pairs, beat A0?**|
|B|the same demands and total size, the read-outs fixed to two separate halves: word address and build address|second question: must it be a separate place? *I expect no difference*|
|C|A with the relations scrambled, in training only|"any second training helps"|
|A+, B+|A and B trained *with* supplied pairs, from the training fields only|upper mark, and the second question once more|
|F1|hand-made code: names off, relations as a graph, compared by degree of likeness, no learning|"no learning needed". ~~Perfectly trained, the two demands only rebuild F1.~~ *Wrong (checker):* one bit, "is the number of relations odd?", meets both demands when breaking means leaving one relation out, and then many different builds share an address. The third demand was added for that|
|F2|address by behaviour, see below|the same|
|F1 + F2|both hand-made codes joined|the strongest hand-made one|
|G|ordinary address trained on supplied pairs, then a model that reads the shortlist, cost charged|the strongest rival in the literature notes; an upper mark, *because a reader is otherwise given to every arm or to none:* a poorer address with a reader beats a better one without. Its address *without* the reader is reported too: ordinary training plus pairs|

5 starts per arm and left-out field (10 if starts differ by more than 5 points in tuning), intervals as in section 5, step size and decay tuned for every arm in the same way. Whole fields are left out, not single problems. *Not on OEIS:* there the address by behaviour is the answer key.
**Hand-made addresses are not "ordinary".** If F1 or F2 wins, storing by build *works* and only the learning is unnecessary: that supports (a) and speaks against a learned space. They are never judged against an answer key made in the same way ("same form", "same numbers"), because then they *are* the key.
**Known weaknesses of the demands.** Renaming only teaches that names do not matter; two problems with the same idea in different *form* stay apart. If the learned address fails there, that says where the difficulty sits. And one place per problem may be too few, because two problems can agree in one respect and differ in another; "several addresses per problem" is the first change to try, in a new registration.

### A second kind of address, by what a thing does (my proposal)
In one corner of mathematics an address by build exists and works, made by hand. Counting problems from unrelated fields are filed in the [OEIS](https://oeis.org/) under their first numbers instead of their words. Billey and Tenner call this a *fingerprint*: small, independent of language, always written the same way ([2013](https://arxiv.org/abs/1304.3866), search excerpt); users report links found by such a look-up that they had not expected. This is HRLR's address idea without any learning, for problems that can be run on small cases. Three consequences:
- It is one more rival, and the strongest hand-made one: arm **F2, address by behaviour** (run the small cases, file by what comes out). Any learned space must beat it where it applies.
- It contains natural *false* relatives: lists that agree for the first numbers and part later. That is condition 2, given by nature and not by us.
- It says where a *learned* space could be worth its price: for problems without such a fingerprint. How large that part is, nobody here has counted.
Our own record points the same way: on small machines a rule that uses only the machine's behaviour, without experience, built most of the descriptions that plain search missed ([note](../2026-12-23_WHEN_EXPERIENCE_CAN_PAY.md)).

## 7. The strongest rival explanations
|#|rival|met by|
|---|---|---|
|1|**An ordinary space learns the same map once it sees the right examples** (.17 to .69 with 10,573 pairs, no new part)|T3, arms A0, A+ and G|
|2|**Reading pairs beats having a place** (.81 against .70 for the best trained address; but the reader is a different, general language model that needs about 20 calls per question); the difficulty is rejecting, not finding|T2; T5 with false pieces; reading is charged|
|3|**Far relatives do not help to solve.** Gate C hints at it: far neighbours made the bundle of facts worse (it did not count solved problems). In [one study](https://arxiv.org/abs/2404.12728) of *near* examples written by a model, relevant ones did worse than random ones because they were more often wrong; once corrected they helped on the harder set (44.4 against 40.0) and not on the easier one (75.2 against 75.6). Checked random *biology* examples did as well there as checked random maths ones (56.4 and 56.3)|T1, with checked examples in every arm|
|4|The model already knows the famous analogies|ask the model beforehand; report known pairs apart. *Pulls against row 6: a pair in someone's record is often a known one*|
|5|Shared words, symbols or habits give the pair away|false relatives with *more* shared words than the true one; names removed|
|6|We made both fields, so they are alike by construction (this undid earlier results here)|structural truth from someone else's record|
|7|More capacity, more training, more tries|equal size in all arms, arm C; equal budgets; all costs on the bill|
|8|The second space is there, but idle|T4|
|9|The dictionary, not the relative, carries the answer|"dictionary alone" and the shuffled dictionary in T1|
|10|The simplest or most common pieces serve everything anyway (seen in PAIRS1)|the arm "always the most common pieces" in T5|
|11|Naming the right method is enough, no relative needed|the arm "method in one sentence" in the pilot and in T1|

Two outcomes must be kept apart: *"such a space exists"* and *"such a space must be added"*. If an ordinary model already sorts by build, HRLR is right as a description and unnecessary as a new part.

## 8. Material: is there enough for a fair test?
**No, not on this Mac.** Counted on 25 December, read-only, rule fixed before the count ([MATERIAL](MATERIAL.md)). Asked for: 240 independent structures that link really different fields; 50 for a first look. *(240 was sized for one rival. By the later rule of section 5 a fair T1 needs at least 120 different* kinds *of build and about 1,000 problems. So the gap is larger still.)*
|source|links by the makers' own record|really alike, by eye|left (95% range)|
|---|---|---|---|
|science packages, both call the same routine|51|0 of 9|0 (0 to 17)|
|science packages, both name the same method|67|1 of 8|8 (0 to 35)|
|120 physics formulas, same form after renaming|10|1 of 10|1|
|Lean core library, same statement without names|199|3 of 10|60 (13 to 130)|
|Lean core library, same lemma used in two proofs|713|1 of 30|24 (1 to 123)|

The Lean rows sit inside one library, and its "fields" are data types. Outside Lean about 9 structures remain.

**Asked for since the fourth version of section 5:** for T1 at least 120 different *kinds* with 8 solvable problems each, for T3 200 kinds in at least 8 fields. Counting that needs no model at all, and it is the cheapest step that can still end the line honestly, with "cannot be tested fairly here". It is counted beside the frozen rule of OEIS1, which stays as it is. *Fewer problems per kind also work if there are more kinds:* ~~about 450 kinds with one problem each~~ *recounted on 26 December: about 630 kinds with one problem each for a lead of 7, about 1,150 for a lead of 5, four answers each, every kind with a worked far, a worked near and a false relative and a dictionary ([table](SOURCES.md), section 3; [checked](../../reviews/REVIEW_T1_SETS.md)). A large lead of 20 points would show with about 75 (section 6 there, not reviewed). To be written into T1 before it is registered: "the best of nothing, random and false" is the one with the highest mean in the run; read otherwise, a stop needs twice the kinds.*

**Searched since (25 December, night, web pages only):** six families of published problem collections, checked by a third agent. **None documents even one kind with solvable problems from really different fields and a record of the build** ([SOURCES](SOURCES.md)). They have costumes around one template, or labels for a tool, or no trustworthy field, or one field only.

**A seventh family, the same night:** links that authors state themselves in their abstracts ([LINKS1](../../preregistrations/LINKS1.md)). Closed for the part looked at: 6 of 98 passages, about 67 papers (14 to 227); two links with a solvable question bear reading. The reserved words removed three quarters unseen, so the source as a whole is undecided.

**What went wrong is a finding of its own: the same tool is not the same build.** A random network and a curve fit both call a routine that finds where a function is zero, and nothing else connects them. A record of "both use X" is therefore a poor answer key, also for the published data sets that rest on such records.
*Checks:* the formula count was repeated by me with another method, same result (6 and 4 linking forms, [output](../../../results/HRLR_MATERIAL/crosscheck/formulas_sympy.txt)). The eye check is one judge, not blind, and the same agent who counted; the code and Lean counts were checked by nobody else.

**Where enough could be found (each needs the owner's yes, because it is a download):**
|source|for|against|my odds for 240 structures|
|---|---|---|---|
|**[OEIS](https://oeis.org/)**, entries with their comments|the same numbers counted in different settings, noted by many outside contributors; a machine can check; false relatives occur by nature (lists that agree at first and part later); "work out the next numbers" is a problem with a sure answer|only things that can be counted, so mostly mathematics, chemistry, physics of lattices, computing; same numbers are not yet the same build; where it applies, the address by behaviour finds the link without learning (so it can feed T1, T2 and T5, not T3); holds reserved fields, needs a blind filter|.35|
|Mathlib, the large Lean library|laws declared by its makers across mathematics|mathematics only; several GB; kept unopened here for another test|.35|
|[TheoremQA](https://huggingface.co/datasets/TIGER-Lab/TheoremQA), 800 questions, 5 MB|solvable, several sciences|350 theorems in all; its page shows no label for theorem or field|.03|
|pairs marked by people outside this project|exactly the thing needed|work of others, not a file|–|

## 9. Odds and recommendation
*Judgement, not computed; each line supposes that enough material is there. The reviewer found my first odds too high and not fitting together; I follow them most of the way.*
|test|my first odds|reviewer|mine now|
|---|---|---|---|
|T1 passes with about 1,000 problems|.25|.15 (.08 with 235)|.15|
|T2 stops: an ordinary address finds four fifths of what reading finds beyond chance, and more than half in all|.30|.12|.10 with a strong reader; with the 3B model .25, and .4 for "no verdict"|
|T3, first question: the demands without pairs beat ordinary training, the ready-made address and the hand-made codes, in *finding*|–|–|.12 for "these fields", .05 for "fields never seen"|
|T3, second question: the separate place beats one place with the same demands, in finding|.20|.08|.07|
|T3 passes: in finding, and better than nothing and a random example in solving|.08|.03|.03|
|T4, if T3 passes and the solver reads the address itself|.50|.40|.40 for "a method label travels" or more, .15 for a pass|
|T5, second part: both pieces found by links, and useful|.15|.03|.01|
|all, T1, T3, T4 and both parts of T5, with rejecting: "HRLR supported in this small form"|.03 *(without T4)*|under .01 *(without T4)*|under .01|

These are low because each step has a strong rival that others have seen win. *Changed on 25 December, night, after the size reviewer: T1 stays at .15 (that reviewer computes .19 to .26); T3 and T5 went down.* They are odds for *this* small form. They say nothing about a large model with such a space, and nothing about whether far relatives matter to people.

**Recommendation: material first, no test yet, no training.**
1. *Smallest useful step:* look into OEIS. **Allowed by the owner on 25 December, 17:13; tried, and *paused without a verdict*: an automatic safety filter stopped one judging agent twice (Opus, then Sonnet). Half of one judge's cards are still unread; no partial numbers are given here, so that whoever reads them stays unbiased. Whether OEIS holds enough is still unknown: [OEIS1](../../preregistrations/OEIS1.md).** ~~The site's own search says how many entries name two fields~~ (closed to programs by the site's rules; a random draw is used instead).
2. *If it passes:* the pilot, then T1 and T2 together, with a language model that is good enough to use examples at all. The only general one on this Mac is small (3B); a better one is a larger download or paid use, again the owner's decision.
3. On OEIS the far example must not hold the asked numbers (section 5). T3 to T5: see "What a stop ends" in section 5.
4. *If no source passes (OEIS is undecided, the others found so far do not):* HRLR in the owner's sense cannot be tested fairly here now. Then that is the result, and the next step is people who mark pairs, not a made-up world.

## 10. Three hypotheses, no borrowing
|outcome|HRLR|Vagalinski Conjecture|learning to discover better|
|---|---|---|---|
|T1 stops|an average gain of 5 points or more beyond what any example gives is ruled out, for this solver and material; not refuted elsewhere|nothing|nothing|
|T1 passes|a far relative or its dictionary, handed over, can help here; no space shown|nothing: it helps, not that it is *best*|nothing|
|T1, open pass|nothing: any text about the problem might do it|nothing|nothing|
|T2 passes|room for a better address is shown, not that HRLR fills it|nothing|nothing|
|T2 stops: the ordinary space already has the map|sorting half of (a) true as a description; a separate space not needed for finding|nothing: the record put the shared build in, T2 did not find it|nothing|
|T2: a hand-made address wins|storing by build finds more than words; not that it can be learned|nothing|nothing|
|T3: ordinary training is enough|map half of (a) true as a description here; no second space needed for finding|nothing|nothing|
|T3 stops: learning unnecessary, or a ready-made address does it|the map half of (a) supported as a way to store; a *learned* second space not|nothing|nothing|
|T3 stops: the demands fail, or any second training does it|this way of learning (a) without pairs not supported|nothing|nothing|
|T3: a map without shown use|the map half of (a) supported for these fields; its use open|nothing|nothing|
|T3 passes, T4 idle, spare or only a method label travels|(a) supported for these fields, (b) not|nothing|nothing|
|T3 passes, T4 open|(a) supported for these fields, (b) open|nothing|nothing|
|T3 and T4 pass, not all the rest|(a), and (b) in a small reading form, supported for these fields; the rest open|nothing|nothing|
|T5, first part helps|pieces from two fields can be joined by this solver; no space shown|nothing|nothing|
|T5, first part stops|joining gains under 5 points for this solver|nothing|nothing|
|T5, second part passes, not all the rest|(c) supported in a small form for these fields|nothing|nothing|
|T5, second part stops|these links find both pieces less than 5 points more often than a rival|nothing|nothing|
|T1, T3, T4 and both parts of T5 pass, and rejecting holds in T3|supported in this small form; as a *second, separate* space only if B also beats A|nothing about N or about best ways|nothing: no wipe, no second round|
|T1, T3 and the first part of T5 stop (undecided and no verdict count as neither)|this *learned* small form not supported; the map half of (a) stands if a code or ready-made address did as well|nothing|nothing|
|anything undecided or without verdict|nothing|nothing|nothing|
|VC false, first half (no best way)|untouched: links can help without any best way existing|refuted in that half|untouched|
|VC false, second half (shared structure does not decide what is best)|not refuted; but neighbours need not share a *best* method, so the method half of (a) must be tested directly|refuted in that half|untouched|

*Withdrawn:* I had told the owner on 25 December that without the Vagalinski Conjecture HRLR would have little to connect. Astra is right, and the [founding brief](../../directives/2026-12-14_FOUNDING_BRIEF.md) already said so.

## 11. Where I do not follow Astra, and what is not covered
- **The loop field as a benchmark for structural reuse:** only as a test bench for instruments (section 4).
- **That the relational architecture across domains is largely untested:** true for AXIOM. Outside, the *sorting* half of (a) has been shown by others; the *method* half, (b) in full and (c) have not. A test that only shows a map would be a repeat.
- **R\* = the cheapest route, N = how many:** right under conditions that must be named ([exact condition with proof](../../foundations/H1/ATTAINED_OPTIMUM.md): no endless descent among the prices, no free step, no price shared by endlessly many steps, a bill that adds up), and N also depends on when two routes count as the same. If a bare right answer counts, the cheapest route is to say the stored answer, unless finding, translating and checking are on the bill ([HYPOTHESES, H1](../../../HYPOTHESES.md)).

**Not covered, and part of what the owner means:** whether the way through the other field is *cheaper* than the direct one, everything charged (the tests count problems solved, and price only as a control); whether the problem is then worked on *in another form*; relations between relations; that experience *reshapes how a problem is seen*, not only what is looked up ([19 December](../../directives/2026-12-19_to_20_OWNER_MESSAGES.md)); links that grow stronger by reuse (put under H2 here for testing, a choice of ours). That the *layer is written to* while a problem is worked on: T4 tests only reading. **Not covered, further out:** repairing a dictionary where it breaks; large models. The reserved fields are not proposed as test domains (section 3 only reports published work). Nothing here gives leave to train, to download or to open them.

## 12. Review
|who|what|file|outcome|
|---|---|---|---|
|fresh reviewer 1|numbers and sentences against the papers themselves|[citations](../../reviews/REVIEW_HRLR_CITATIONS.md)|one number wrong, one source that said nearly the opposite, several readings too strong; corrected|
|fresh reviewer 2|definitions against the owner's words, the paragraph on N, the building blocks|[texts](../../reviews/REVIEW_VC_HRLR_TEXTS_AND_BLOCKS.md)|Astra's sentence had been given as the owner's; T1 could have stopped the line too early; corrected|
|fresh reviewer 3|test designs, sizes, odds|[tests](../../reviews/REVIEW_HRLR_TESTS.md)|eight points that had to change; taken over in sections 5, 6, 9 and 10, two of them wrongly at first (see below)|

**What changed in the tests:** a pilot before T1; T1 passes by intervals instead of a 5-point bar and has a third outcome, "undecided"; the two arms that could not be built (random and false relative *with* a dictionary) are gone, a shuffled dictionary is added as an explanation only; "method in one sentence" added; T2's stop and pass can no longer both be true; T3 asks first about the two demands and only then about the separate place, with graded hand-made codes and a reading model as rivals; T4 only counts if the address itself is read; T5 begins with a part that needs no space.
**Corrected once more before the report (an adviser's reading):** the shuffled dictionary had been made a rival, so that T1 could stop although the far relative helps; T3's stop and "no verdict" overlapped; T4 needs training of its own; T5 lacked the separate picking of problems; "supported" had two meanings. *My own find in the same pass:* a pilot of 100 problems cannot say that a solver is unable to use examples.
**Third version (25 December, 17:30), after Astra's review of the package v3 and its [check](../../reviews/CHECK_ASTRA_25DEC_V3.md)** (18 points: 9 right, 7 partly right, 2 already in our text). *From Astra:* T1 names the form that may stop the line; "T3 cannot pass on solving" withdrawn; T2 lets every way answer "none"; "not shown to be better" is no longer read as "equally good" in T3; T4 separates a method label from structure; T5 compares with two separate tries. *Found by the checker, missed by Astra and me:* kinds, not problems, decide the size of T1 (20 are far too few); the two demands of T3 do not rebuild F1; T2's verdict hangs on the size of the pool; T3 never compared with handing over nothing; nobody had said who writes the dictionaries. *Not followed:* a crossing of both pieces as a gate in T5 and balanced words among true links in T2 (it contradicts what a far relative is).
**Fourth version (25 December, night), after two fresh agents attacked the third:** [logic](../../reviews/REVIEW_HRLR_TESTS_V3_LOGIC.md) (14 changes) and [size](../../reviews/REVIEW_HRLR_TESTS_V3_SIZE.md) (9 changes). *Worst faults found:* T1 could pass because any list of the problem's quantities helps, and could stop although the relative is 10 points better than nothing; T2 could say "no second space needed" when reader and address were equally poor; T3's gate in solving could hardly be passed even by a truly better address; T4 had no numbers, and its "exchange of two roles" was a renaming, which the address is trained to ignore; T5's picking of problems built the pass in; nothing made a system reject false links before it was called supported; and four answers per problem are needed in T1.
*Where the two reviews pull against each other, my choice:* (1) T3, solving: the logic reviewer asks A to beat every arm in solving too, the size reviewer shows that a true advantage would not be seen. I ask for a gain over nothing, report the rest, and say in T3 what a pass then does *not* show. The same in the second part of T5. (2) T3, intervals: over kinds and starts for "these fields", over fields as well for "fields never seen". (3) T5: no picking at all, with the six arms of the logic reviewer. (4) T4: the logic reviewer's rules with the size reviewer's numbers. *My own additions:* the outcome "ordinary training is enough" with its limit of 80, and a second, larger pilot of ordinary problems that can end a solver. The limits 5, 20, 50, 80, "first ten" and "9 of 10" are choices, not results.
**The fourth version, repaired (25 December, 22:31), after a [third fresh agent](../../reviews/REVIEW_HRLR_TESTS_V4.md)** (twelve changes, all taken over word for word or nearly). *Worst faults:* three passes could be earned by something useless: T4 by a solver that a strange address merely throws off (86%), T5's first part when each piece serves *other* problems (88%), T3 in solving when any example helps (100%). Two of the three came from my joining of the two earlier reviews. The demand for rejecting could not be met even by a good address. My sentence that T1's new half costs only 2 to 4 points was too friendly. My [grid program](../../../results/HRLR_MATERIAL/rules_v4/grid.py) had hidden an overlap in T4 by its order of asking; the reviewer's [new grid](../../../results/HRLR_MATERIAL/review_v4/newrules_out.txt) holds for the words above.
**Open:** nobody has checked the reviewer's words afresh except that grid. Before a test is registered, its own rule gets one more fresh check; until material exists, the text is left alone. The eye check of the material is one judge. No human expert has seen any of it.
