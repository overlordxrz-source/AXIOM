# The smallest complete HRLR loop, version 3: proving real theorems (23 December 2026)
**Corrected after independent review, 23 December ([review](../reviews/REVIEW_HELP_OR_HURT.md)).** Whether own links pay for their places is open, not decided against them. The design stays "not to be built as written".

*Written 23 December 2026. Replaces [version 2](HRLR_LOOP_V1.md), withdrawn after [review](../reviews/REVIEW_LOOP_DESIGN.md). Owner's request: [22 December, point 3](../directives/2026-12-22_ROADMAP_APPROVED.md) and [23 December](../directives/2026-12-23_RANDOM_READS_AND_HELP_OR_HURT.md).*

## Status: NOT TO BE BUILT AS WRITTEN. The world stays, matching failed its count, own links are undecided (23 December)
|count, before building anything|result|
|---|---|
|is there room for the right facts?|**yes.** Numbers, all 4,205 problems: closed with the needed facts 46%, with no facts 25%, with either 52%. Sample of the other fields: 35 to 37% against 1 to 5% ([numbers](../../results/LOOP3/numbers_engine.tsv), [sample](../../results/LOOP3/room300.tsv))|
|*added 23 December:* room against a good **rival**, not against no facts ([ROOM](../../experiments/loop3/ROOM.md))|**little at 64 places:** the needed facts close 5.5, 8.5 and 4.0 more in 100 than resemblance (numbers, sequences, maps). At 16 places 15, 15 and 8. The first line of this table compared with *no* facts, which was the wrong question|
|how large may a bundle be?|**larger than I wrote.** On the same 116 problems the engine closes 92% with 16 facts, 86% with 32, 78% with 64 ([full count](../../results/LOOP3/distract_full.tsv)). *Corrected: my first count was cut off by its own time limit and made it look as if 64 and 160 facts fail* *Second correction, 01:35 GMT: one of the three finishers (grind) refuses the whole bundle if a single fact has no usable pattern, and about 6% of facts have none (218 of 3,858). So the drop from 92 to 78% is partly this quirk; the true loss from larger bundles is smaller. The replay's rule "all needed facts in the bundle" is not affected*|
|**links, memory of its *own* proofs** ([corrected replay](../../experiments/loop3/OWN2.md), numbers, bundle 64, free closures left out)|**informative; whether they pay for their places depends on how places are counted (+46 [−7, 100] or +66 [12, 122]):** +127 [55, 216] problems over a dummy, +46 [−7, 100] over own use counts. With all human proofs as memory links do help: +50 [22, 84] over use counts. *(A first replay said "add nothing"; it was faulty and is withdrawn.)*|
|**matching** (gate C)|**fails** in all three fields; nothing between numbers, sequences and maps with this matcher ([rule, prediction and reading](../../experiments/loop3/GATE_C.md))|
|does experience pay more and more?|**not shown** (field and time are confounded): own experience is ahead of no experience by 56, 58 and 3 problems in the three thirds of the stream. With human memory the lead stays (85, 86, 82)|

Forecasts are scored in the replay's own file.
All scored closures in numbers have a proof the kernel accepts (review); some use library facts stated later than the theorem. Of the 1,038 "with no facts", 268 only have proofs that use the theorem itself.
**Not in version 3 at all, and never counted: reduction** (turning a new problem into one already solved). The reviewer of version 2 recommended exactly that as the thing to be learned. So the loop idea as a whole has *not* been tested; two ways of using relationships as *pointers* have. **Next count, gate R:** how many problems of a field close when they are first rewritten through bridging facts (facts that mention symbols of both fields) and then handed the matching theorem of the older field, against the same bundle without the bridge and against wrong bridges.
The replay is generous: a problem counts as closed when all needed facts stand in one bundle and the engine can close it with exactly those facts. One bundle per problem, equal shares, no real proof search.
**Kind of negative:** these forms of relationship ("problems like this needed that", "same build, other symbols"), this engine, this library. No limit of principle.
*Everything below is the design as first written; its numbers on bundles and room are superseded by this table.*

## The question
**Does a learner that keeps its own experience prove genuinely new theorems at a lower and lower total price, also in a field it has never worked in, when gathering, storing, searching and checking are all charged?**

## Why this world
The reviewer showed that in physics, once good reductions are supplied, experience has almost nothing left to save. The core library of the proof system Lean, already on this Mac, is different:
|needed by the loop|here|
|---|---|
|real problems nobody here made up|18,765 theorems that need two or more earlier facts and are not copies|
|unfamiliar fields|numbers, sequences, maps; each brings new symbols|
|accumulating knowledge|every proved theorem is a fact that later ones may use|
|execution and checking|the proof checker's kernel. A wrong proof cannot pass|
|a price|tries and computing steps, counted by the system itself|

**Room, counted** ([sample of 300](../../results/LOOP3/room300.tsv), [bundles](../../results/LOOP3/distract.tsv), [orders](../../results/LOOP3/bundle.txt)). A small engine (three standard tactics: simplify, chain facts backwards, congruence closure) is handed a list of facts; the default simp set is off, but instances, congruence theorems and the solver's own lemmas stay available.
|facts handed over|problems closed|
|---|---|
|none|19 of 300 (6%)|
|as many popular facts|7 of 300 (2%)|
|**the needed ones**|**116 of 300 (39%)**|
|the needed ones hidden among 16 similar facts|107 of those 116|

A try takes about .15 seconds with 16 facts. With 160 facts the engine fails. **So the whole task of a memory is to put the right facts into a bundle of about 16.** The best order from [X18](../../results/X18/READING.md) does that for 16% of the problems. Between 16% and 100% lies the room.
*Not in the room:* 60% of the problems are out of reach for this engine even with the right facts (induction, new constructions). That is a limit of the engine, not of memory.

## The loop
|step|what it does|exists?|
|---|---|---|
|1 acquire|try to prove the next theorem of the library|engine written and tested|
|2 remember|its **own** proofs: which symbols the statement had, which facts the found proof really used; and every failed try with its price|to build|
|3 represent|a statement as its symbols, and as its *shape* (the statement with symbols replaced by blanks)|symbols yes, shapes to build|
|4 match|find an earlier statement of the same or a similar shape in another field; read off which symbol plays which part; carry its facts over|**to build; the core of the founding idea**|
|5 synthesise|choose bundle and tactic|to build|
|6 execute|run it under a fixed limit of steps|yes|
|7 verify|kernel check of the finished proof|to add (at present the tactic's own word)|
|8 correct|lower the trust in an order or link that led to failures; raise it after success|a running score (X18: the signals recognised bad memory too, but only reacting to outcomes saved tries)|
|9 reuse|the next theorem|–|

**Supplied, openly:** the three tactics, the form of memory (statement → facts used), the notion of shape, the size of a bundle, the limit of steps. **Learned:** which facts, which links, which correspondences, what to trust where.
**Not used:** names (all symbols are numbers), human proofs (only in one arm, marked), any pretrained model.

## Arms (each part switched off alone)
|arm|resemblance|own frequencies|own links|matching|running trust|
|---|---|---|---|---|---|
|1 no experience|yes|–|–|–|–|
|2 frequencies|yes|yes|–|–|yes|
|3 links|yes|yes|yes|–|yes|
|4 full loop|yes|yes|yes|yes|yes|
|5 full, trust off (equal shares)|yes|yes|yes|yes|–|
|6 links re-dealt|yes|yes|wrong|–|yes|
|7 human proofs instead of its own (a ceiling, not a rival)|yes|yes|human|yes|yes|
|8 the right facts (ceiling)|||||

**Rivals:** arm 1; arm 2; fusion of orders (the usual cheap method); the library's own built-in automation with all its human hints (reported, it starts with years of human experience).
**Same budget:** 12 tries per problem, the same limit of steps per try; bill = steps of the engine + entries read, both reported.

## Measures
1. **Solved within budget**, and the **bill per solved problem**, along the stream.
2. **Progressively?** The learner with experience against the *same learner started empty* at that point: at the start of each field and later in it.
3. **Unfamiliar field (main):** the first 200 problems of a new field: experience from other fields against starting empty. Only this speaks to the founding idea; gains inside one field are ordinary learning.
4. **Help or hurt:** share of problems lost and won through links and through matching, and whether the running trust sees it.
5. Total bill with everything charged, and the point from which the loop is cheaper for good.

## Traps and controls
- **Disguised copies:** the library has many parallel theorems (List, Array, Vector). Copies are not scored. Results are split by whether a statement of the same shape occurred before. A gain only there is *translation*, reported as that.
- **Leakage:** the order of the library is respected; a theorem is never handed over as its own fact; memory holds only the loop's own proofs. The library's statements are human work and were chosen to fit together: the loop learns *to use* a human library, it does not invent one.
- **Memorisation:** nothing to memorise, each theorem occurs once.
- **Development and sealed parts:** numbers for building; sequences and maps are not run through the engine until the registration is stamped. (Their needed facts were counted in X18, and 243 of the 300 sampled problems were tried with needed, no or popular facts.)

## Gates
|gate|question|stop if|forecast|
|---|---|---|---|
|**A, room**|done|–|room threefold|
|**B, pilot in numbers**|does the loop run, does it solve more with its own links than without?|arm 3 solves no more than arm 2, or the engine makes too few proofs to learn from (under 5%)|arm 2 over 1: .7; arm 3 over 2: .5|
|**C, matching, a count**|how often does an earlier theorem of the same or similar shape point to the needed facts, copies excluded?|under 5% of problems beyond C, S, L|passes .5|
|**D, registered test**|measure 3 in sequences and maps|–|experience from other fields helps in the first 200 problems by 10% or more in both: .2|

## What would count against the founding idea
If D fails while B and C pass: experience gathered in one field, kept as links and correspondences of these kinds, did not make another field cheaper for this engine. That is evidence about these kinds of relationship here. It is not a proof that none exists.

## Prior work
Choosing facts for automatic provers (premise selection, hammers) and learning from one's own proofs in a growing library are established (MaLARea, Sledgehammer/MaSh, TacticToe, Tactician, Graph2Tac for new definitions). Transporting proofs by aligned concepts between libraries has been studied (concept alignment). **A pass would therefore not be a new method.** What could be new is the charged measurement of progress across fields, with own experience only, and of when relationships hurt. From memory; to be checked by a literature pass before registration.
