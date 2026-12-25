# How can HRLR be tested? (25 December 2026)
*Proposed by Astra, passed on by the owner ([message](../../directives/2026-12-25_VC_AND_HRLR_RESTATED.md)): a scientific assessment of how to investigate "a relational latent space connecting structurally related concepts across genuinely different domains, including comparisons against ordinary learned representations". What HRLR means is taken from the owner's own words, not from that sentence. Paper only: nothing was trained, no model was run, nothing is registered. Sources: [own record](OWN_RECORD.md), [literature](LITERATURE.md), [material on this Mac](MATERIAL.md). Numbers from papers are second-hand (read through a page reader). Review: section 12.*

## 1. Short answer
1. **HRLR can be tested, in parts.** For one part, *sorting* things from different fields by kinship instead of by topic, others showed in 2026 that ordinary means go a long way: an ordinary embedding, given the right examples, learns to find "ideas usable from another topic", also for areas left out of the training. (That is thinner than "built alike": a cited paper on another topic for which a language model found two matching objects and one shared relation.) Repeating that would be the easier substitute question.
2. **What nobody was found to have joined** is the heart of the idea: links that nobody supplied, between far fields, that are really *used* to solve a checkable problem; pieces from *several* fields; and false links thrown out. The nearest case is a [2026 system for biomedicine](https://arxiv.org/abs/2605.11258): an ordinary prompted model finds the far field itself, and four of its ideas were built and scored on outside tests, some with the best results. It has no step that rejects, and no test that the analogy made the gain.
3. **The first test needs no training:** hand the right far relative over and see whether it helps at all. If it does not, looking for single far relatives is not worth it for that solver and material. The layer (b) and the soup (c) stay open: handing over one relative as text does not test them.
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

**A first, simplest part of it in one line:** *things should be stored under the address of their build, not of their words.* The owner says more than that: *connected*, "how they function between each other", links between links. Lying close is only the simplest kind of link. A hint that this gap is real: in one study a language model that *reads* question and candidate together puts the right far relative into the first ten in .81 of cases, the best ready-made *address* (embedding) in .26, chance .07 ([Cross-Pollination Retrieval](https://arxiv.org/abs/2610.25678)). If a language model first writes down an imagined answer and that text is looked up by plain word overlap, .44 is reached without any training. Reader and address are two different systems, and the labels came from a language model as well. So it does not show that *one* system knows a link it cannot find. That is what test T2 is for. People are reported to be alike: few notice a far analogy without a hint (Gick and Holyoak 1980).

## 3. A real case that looks like the idea, and what it does not prove
In November 2026 a machine-checked proof of the Riemann hypothesis was released; the Lean organisations are reported to have certified it. An objection (some parts are true for trivial reasons) was looked at in an [independent audit](https://arxiv.org/abs/2611.37492): by itself it does not break the proof; the audit says that it is no certification either. By its author's account it descends from an argument in another field, counting points on curves over finite fields. [Banks' exposition](https://arxiv.org/abs/2612.09198) (section 2.2, read by me) prints a *dictionary* of the two sides, calls it an analogy and not part of the proof, and shows two holes in it. Whole numbers have no evident multiplicity: a chain of "theta lifts" takes that part, and by the author's account the length of the chain was suggested by the AI model that worked with them. Curves have one Frobenius map, here every prime has its own: that is met by letting all of them act on one finite set and by a separate correction for each pair. [Another study](https://arxiv.org/abs/2612.00887) looked at 58 steps: in 48 one earlier argument already does the whole inference, in 7 of the other 10 a combination of earlier ones does. It calls the rebuilding of the whole proof from earlier work still conditional; the steps were picked in hindsight and not rated blind. The repeated lifts are one of the 3 steps for which neither was found.
- **For the idea:** the pattern *find the relative, write the dictionary, see where it breaks, repair it, check* is the loop the owner describes, in a hard and real case.
- **Against overreading:** the human author names the analogy as their own, and this kinship was known long before. One success, looked at because it succeeded. The AI model is credited with a key part of a *repair*, not with finding the kinship. Nothing in these papers shows a separate space for structure at work; they do not look inside the model.
- **For the design (my inference, not theirs):** the hard part was probably not finding the relative but repairing the dictionary where it breaks. None of the tests below reaches that. It is the long-range goal.

## 4. What we already know from our own work
- (a) and (c) as meant were **never tested here**; almost every success used links or structure we had supplied ([record](OWN_RECORD.md)).
- **Nearest test of (b): negative at small scale.** In [H3-E1](../../experiment_reports/H3E1.md) a workspace with separate slots for relations was not better than one plain vector (unseen pairs .827 against .990). No word space, no fields, operations supplied. The strong form, a large space added to a language model, stands in [HYPOTHESES](../../../HYPOTHESES.md) as not testable at our scale. T3 and T4 below are a small form; a "no" there would not refute the large one.
- **The one count on natural material is a warning.** [Gate C](../../../experiments/loop3/GATE_C.md) translated facts between theorems of the same build in Lean. Translating carries information, but neighbours from *other* fields made the bundle of helpers worse (-5.5 points in sequences, -0.8 in maps).
- **Links without pairs have a limit that can be proved.** If a structure has a symmetry, two different links fit equally well, and no reader of the structure alone can choose ([X16 note](../../foundations/X16_POPULATIONS.md)). Then only trying the link and checking it can decide. This speaks *for* the owner's version, in which links are tried and rejected.
- In the loop field PAIRS1 few building blocks serve most problems, [largely because the simplest formulas do](../../../results/PAIRS1/blocks/READING.md): the 19 shortest, picked blind, serve 84%, the best 19 serve 97%. A lesson for every test below: *"take the simplest" is a rival of its own.* It has an exact answer key, so it can test *instruments*. It is one field made by us, so it says nothing about HRLR.

## 5. Five tests, in the order in which they can stop the line
"Points" = problems solved per 100, checked by a machine. **Far relative** = other field, few shared words, same build according to someone else's record. **False relative** = many shared words, different build. **Dictionary** = a list of which name here plays the part of which name there, nothing else.

|test|question|what is compared|goes on if|stops or changes the line if|training|
|---|---|---|---|---|---|
|**T1 Handed over**|is there anything to gain?|same solver, equal length, every example checked to be correct. Example: none, random, false relative, near relative (same field, same method), far relative. Each *with* and *without* a dictionary|the far relative with dictionary beats, by at least 5 points and with the interval above 0: nothing, the random example with *its* dictionary, the false relative with *its* dictionary, and the dictionary alone|not, *although the near relative helped*: no gain shown from *one* far relative handed over *as text*, for this solver and material. That stops the search for single relatives, not (b) and not (c). Help only *with* dictionary: the bottleneck is translating, not finding. **If even the near relative does not help, there is no verdict:** the solver cannot use examples|none|
|**T2 Ordinary address**|does an ordinary space already find it?|rank the far relative among false and random ones by: shared words · shared words after the model has written an imagined answer · vectors of ready models (several layers) · two hand-made addresses without learning (build without names; behaviour on small cases) · the *same* model reading each pair (its cost charged)|reading finds clearly more than every address|an ordinary address finds at least 80% as many: for (a) a second space is not needed here. Reading fails as well: this model does not see the kinship; says nothing about larger ones|none|
|**T3 Own space**|does a *separate* space for build, learned *without given pairs*, beat an ordinary one?|section 6|it beats the ordinary space with the same training on fields never seen, in found *and* solved|no difference: training does the work, not the separate place (what the literature suggests)|yes, small|
|**T4 Swap**|does the answer really come through it?|exchange only the build address of two problems with different methods. Controls: only the word address; an empty address of equal size; a wrong link|the chosen method follows the build address, not the word address|nothing changes: the space is idle|none beyond T3|
|**T5 Soup**|can two pieces from two fields be found and joined?|problems solved with both pieces and with neither alone (made sure by handing over). Links against the two best by ordinary address; equal number of tries; false pieces mixed in|links find *and use* both more often|no difference, or false pieces are taken as often as true ones|none beyond T3|

**Why the near relative is a must.** Inside mathematics the comparison has been made: examples with the same solution graph beat look-alikes and random ones (34.3, 27.6 and 18.6% for a very small model; 74.4, 72.8 and 66.3% for a large one, [graph-based retrieval](https://arxiv.org/abs/2411.16454)). In [another study](https://arxiv.org/abs/2606.13680) good examples made a solver *worse* (43.3 to 37.7) until it was trained to use them (47.4). For *far* relatives no such comparison was found, in few searches. That is the gap T1 fills.
**The dictionary can give the answer away.** So: it is made by a fixed program from the outside record, not by a person or a model that knows the solution; it holds names only, no step; every arm gets one of equal length; the arm "dictionary alone" must not beat "nothing".
**Size, and what a small test cannot say.** Counted in independent problems, at 5% error; "disagree" = share of problems that one of the two methods solves and the other does not.
|problems|disagree|half-width of the interval|a true lead of 5 points is seen in|a true lead of 10 points|
|---|---|---|---|---|
|235|30%|7.0 points|29%|81%|
|390|50%|7.0|29%|81%|
|940|30%|3.5|80%|100%|
|1,560|50%|3.5|80%|100%|

So with 235 to 390 problems only a lead of 7 points or more counts, and a true lead of 5 is missed seven times in ten: a "no" of that size means *no large gain*, nothing more. The far relative must also beat several arms at once, which lowers the chance further. *Kinds* of structure count, not pairs: at least 20 kinds, none over 10%, intervals over kinds, which makes them wider still. My judgement, to be fixed in a registration.

## 6. T3: how can a space learn build without being told the pairs?
This is the owner's demand of mid-December ("even if the explicit correspondence between those domains was never taught"). Candidate: the build address is trained by two demands only: *rename everything, the address must stay; break one relation, the address must move.* No pair from two fields is ever shown. **The first demand is not new:** computer code has been treated so since 2020 ([ContraCode](https://arxiv.org/abs/2007.04973)), and school mathematics too, with solving as the measure ([graph-based retrieval](https://arxiv.org/abs/2411.16454): 37.1 with renamed and reworded copies, 33.7 untrained, 39.2 with labels). In ContraCode's own test renaming mattered least of its changes, a warning. What was not found is the use across *far fields*; the search was short.
|arm|what it is|answers the rival|
|---|---|---|
|A|**one** address of the same total size, *same demands, same examples*, same steps|"the separate place does nothing"|
|B|word address + separate build address|the idea|
|A0|one address, ordinary training on the same texts|"ordinary training is enough"|
|C|B with the relations scrambled|"any second training helps"|
|D|B, second address trained on something empty|"more capacity helps"|
|E|A trained *with* supplied pairs|upper mark: how much of it does B reach without them?|
|F1|hand-made code: names off, relations as a graph, no learning|"no learning needed"|
|F2|address by behaviour, see below|the same|

Step size and decay are tuned for every arm in the same way. Whole fields are left out, not single problems.
**Two known weaknesses of B.** Renaming only teaches that names do not matter; two problems with the same idea in different *form* stay apart. If B fails there, that says where the difficulty sits. And one place per problem may be too few, because two problems can agree in one respect and differ in another; "several addresses per problem" is the first change to try, in a new registration.

### A second kind of address, by what a thing does (my proposal)
In one corner of mathematics an address by build exists and works, made by hand. Counting problems from unrelated fields are filed in the [OEIS](https://oeis.org/) under their first numbers instead of their words. Billey and Tenner call this a *fingerprint*: small, independent of language, always written the same way ([2013](https://arxiv.org/abs/1304.3866), search excerpt); users report links found by such a look-up that they had not expected. This is HRLR's address idea without any learning, for problems that can be run on small cases. Three consequences:
- It is one more rival, and the strongest hand-made one: arm **F2, address by behaviour** (run the small cases, file by what comes out). Any learned space must beat it where it applies.
- It contains natural *false* relatives: lists that agree for the first numbers and part later. That is condition 2, given by nature and not by us.
- It says where a *learned* space could be worth its price: for problems without such a fingerprint. How large that part is, nobody here has counted.
Our own record points the same way: on small machines a rule that uses only the machine's behaviour, without experience, built most of the descriptions that plain search missed ([note](../2026-12-23_WHEN_EXPERIENCE_CAN_PAY.md)).

## 7. The strongest rival explanations
|#|rival|met by|
|---|---|---|
|1|**An ordinary space learns the same map once it sees the right examples** (.17 to .69 with 10,573 pairs, no new part)|T3, A and E against B|
|2|**Reading pairs beats having a place** (.81 against .70 for the best trained address; but the reader is a much larger model that needs about 20 calls per question); the difficulty is rejecting, not finding|T2; T5 with false pieces; reading is charged|
|3|**Far relatives do not help to solve.** Gate C points that way. In [one study](https://arxiv.org/abs/2404.12728) of *near* examples written by a model, relevant ones did worse than random ones because they were more often wrong; once corrected they helped on the harder set (44.4 against 40.0) and not on the easier one (75.2 against 75.6)|T1, with checked examples in every arm|
|4|The model already knows the famous analogies|pairs that no textbook lists; ask the model beforehand; report famous ones apart|
|5|Shared words, symbols or habits give the pair away|false relatives with *more* shared words than the true one; names removed|
|6|We made both fields, so they are alike by construction (this undid earlier results here)|structural truth from someone else's record|
|7|More capacity, more training, more tries|arms C and D; equal budgets; all costs on the bill|
|8|The second space is there, but idle|T4|
|9|The dictionary, not the relative, carries the answer|"dictionary alone" in T1|
|10|The simplest or most common pieces serve everything anyway (seen in PAIRS1)|an arm that always takes the most common ones, chosen without looking at the problem|

Two outcomes must be kept apart: *"such a space exists"* and *"such a space must be added"*. If an ordinary model already sorts by build, HRLR is right as a description and unnecessary as a new part.

## 8. Material: is there enough for a fair test?
**No, not on this Mac.** Counted on 25 December, read-only, rule fixed before the count ([MATERIAL](MATERIAL.md)). Asked for: 240 independent structures that link really different fields; 50 for a pilot.
|source|links by the makers' own record|really alike, by eye|left|
|---|---|---|---|
|science packages, both call the same routine|57|0 of 10|about 0|
|science packages, both name the same method|69|1 of 10|about 7|
|120 physics formulas, same form after renaming|10|1 of 10|1|
|Lean core library, same statement without names|199|3 of 10|about 60 (13 to 130), all inside one library|

**What went wrong is a finding of its own: the same tool is not the same build.** Tuning a pitch tracker and drawing random numbers both call the same distribution, and nothing else connects them. A record of "both use X" is therefore a poor answer key, also for the published data sets that rest on such records.
*Checks:* the formula count was repeated by me with another method, same result (6 and 4 linking forms, [output](../../../results/HRLR_MATERIAL/crosscheck/formulas_sympy.txt)). The eye check is one judge, not blind, ten pairs per source.

**Where enough could be found (each needs the owner's yes, because it is a download):**
|source|for|against|my odds for 240|
|---|---|---|---|
|**[OEIS](https://oeis.org/)**, entries with their comments|the same numbers counted in different settings, noted by thousands of outside contributors; a machine can check; false relatives occur by nature (lists that agree at first and part later); "work out the next numbers" is a problem with a sure answer|only things that can be counted, so mostly mathematics, chemistry, physics of lattices, computing; same numbers are not yet the same build; where it applies, the address by behaviour finds the link without learning (so it can feed T1, T2 and T5, less T3); holds reserved fields, needs a blind filter|.35|
|Mathlib, the large Lean library|laws declared by its makers across mathematics|mathematics only; several GB; kept unopened here for another test|.45|
|[TheoremQA](https://huggingface.co/datasets/TIGER-Lab/TheoremQA), 800 questions, 5 MB|solvable, several sciences|350 theorems in all; its page shows no label for theorem or field|.03|
|pairs marked by people outside this project|exactly the thing needed|work of others, not a file|–|

## 9. Odds and recommendation
*My judgement, not computed; each line supposes that enough material is there.*
|test|odds|
|---|---|
|T1: the far relative *with* dictionary helps by at least 5 points, all controls beaten|.25|
|T1: it helps by as much *without* a dictionary|.10|
|T2: an ordinary address without training finds at least 80% of what reading finds|.30|
|T3: a separate space beats one space with the same training, fields never seen, in *finding*|.20|
|T3: the same, in finding *and* solving|.08|
|T4, if T3 passes: the answer follows the build address|.50|
|T5: links find and use two pieces from two fields more often than ordinary addresses|.15|
|all of T1, T3 and T5, so HRLR supported in a small form|about .03|

These are low because each step has a strong rival that others have seen win. They are odds for *this* small form. They say nothing about a large model with such a space.

**Recommendation: material first, no test yet, no training.**
1. *Smallest useful step:* a sample of about 200 OEIS entries, under 2 MB. Count, by a rule fixed beforehand, how many carry two descriptions from different fields that are really built alike. If the share, carried over to the whole collection, does not reach 240 independent structures after the check by eye, this source is dropped. *Needs the owner's yes.*
2. *If it passes:* T1 on it, with a language model that is good enough to use examples at all. The only general one on this Mac is small (3B); a better one is a larger download or paid use, again the owner's decision.
3. *T2 beside it,* since both need no training. T3 to T5 only if T1 or T2 leaves something for a new space to do.
4. *If no source passes:* HRLR in the owner's sense cannot be tested fairly here now. Then that is the result, and the next step is people who mark pairs, not a made-up world.

## 10. Three hypotheses, no borrowing
|outcome|HRLR|Vagalinski Conjecture|learning to discover better|
|---|---|---|---|
|T1 fails|no use of far relatives shown for this solver and material; not refuted elsewhere|nothing|nothing|
|T2: the ordinary space already has the map|sorting half of (a) true as a description; a separate space not needed for it|a hint at most for its second half: shared build exists, not that it decides what is *best*|nothing|
|T3 to T5 succeed|supported in this small form|nothing about N or about best ways|nothing: no wipe, no second round|
|all fail|this small form not supported|nothing|nothing|
|VC false in either half|untouched: links can help without any best way existing|refuted in that half|untouched|

*Withdrawn:* I had told the owner on 25 December that without the Vagalinski Conjecture HRLR would have little to connect. Astra is right, and the [founding brief](../../directives/2026-12-14_FOUNDING_BRIEF.md) already said so.

## 11. Where I do not follow Astra, and what is not covered
- **The loop field as a benchmark for structural reuse:** only as a test bench for instruments (section 4).
- **That the relational architecture across domains is largely untested:** true for AXIOM. Outside, the *sorting* half of (a) has been shown by others; the *method* half, (b) in full and (c) have not. A test that only shows a map would be a repeat.
- **R\* = the cheapest route, N = how many:** right under conditions that must be named (steps with a smallest price, finitely many of them, a bill that adds up), and N also depends on when two routes count as the same. If a bare right answer counts, the cheapest route is to say the stored answer, unless finding, translating and checking are on the bill ([HYPOTHESES, H1](../../../HYPOTHESES.md)).

**Not covered, and part of what the owner means:** whether the way through the other field is *cheaper* than the direct one, everything charged (the tests count problems solved, and price only as a control); whether the problem is then worked on *in another form*; relations between relations; links that grow stronger by reuse (put under H2 here for testing, a choice of ours). **Not covered, further out:** repairing a dictionary where it breaks; large models. The reserved fields are not proposed as test domains (section 3 only reports published work). Nothing here gives leave to train, to download or to open them.

## 12. Review
@REVIEW@
