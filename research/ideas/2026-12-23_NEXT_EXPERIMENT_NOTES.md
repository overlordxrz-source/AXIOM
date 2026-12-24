# Working notes toward the next experiment (23 December 2026, started 11:45 GMT)
*Status: my own thinking, unreviewed, nothing registered, nothing run. Written down so that it can be attacked before anything is built. Literature not yet checked.*

## The question that must not be swapped
Can an intelligence, through accumulated experience, autonomously discover a new representation of a genuinely unfamiliar problem that lowers the total cost of a verified solution, and does it get better at this?

## What the record says about where the savings are
*Corrected at 12:00 GMT after a second model attacked the first wording (struck out below).*
- **Measured savings in cost from a change of description: two, both with the mechanism supplied by us.** Clauses turned into parity equations (E001b: .0034 times the cost at 26 variables) and hidden puzzles solved through their group structure (X1: about 300 times fewer queries than the best search without structure).
- **Suggestive, but not cost:** in physics a supplied rescaling shortens the description of the *already known* formula by about 14 bits (X17). These are bits, not tries. X6 reused a whole pattern under new names, which is reuse, not a change of description. AX24 re-described nothing.
- **Finding facts, links, neighbours or matches by experience** gave little: X8, X17's links, gate C, and LIVE1's own memory against a second word order without memory.
- **Finding a change of description was tested once, small:** [D001](../experiment_reports/D001.md) and [D002](../experiment_reports/D002.md) found new coordinates in 12 of 12 disguised operation tables by searching a supplied grammar. [D003](../experiment_reports/D003.md) charged the finding: at least 45,360 table reads against 3,178 for a direct check of two laws, so it did not pay, and the line was stopped. (Added 11:48 GMT; I had overlooked it. The lesson D003 teaches is rival (b) below: a direct memory-free check can beat discovery.)
- **Experience that changes the description was tested at length, in another form:** X9 to X16 trained a network on many problem families, froze it, and let a fixed simple learner read new problems through it. It helped on kinds of problem it had practised on and gave nothing, or under one point, on new kinds ([X9](../../results/X9/READING.md), [X10](../../results/X10/READING.md), [X11](../../results/X11/READING.md)); it never beat good hand-made features by more than noise and never paid back its cost. That line is closed.

**So the open cell is one of four:**
||without experience|with experience|
|---|---|---|
|description produced in one pass|raw readings, logarithms|X9 to X16: helps on practised kinds only|
|description *searched for* on the new problem, search charged|D001 to D003: found, did not pay|**never tested**|

X8 is the nearest warning for that cell: stored fragments of *solutions* made later search dearer, not cheaper. The hypothesis for the open cell is *untested*, not supported.

~~Never tested: a learner that finds the change of description itself, with the finding charged, and gets better at finding.~~ (First wording. As a sentence true, but it hid the D-series and X9 to X16.)

~~Every large saving in AXIOM came from changing the description of a problem.~~ Too strong, for the reasons above. ~~LIVE1 and LIVE2 are measurements of I(needed representation; experience given the problem) for facts.~~ Wrong: they measure what *one* memory rule yields, with one engine and one bundle size. It is the same slip as the withdrawn "the information is missing" (I-3).

**The strongest argument against the owner's idea that I can see (a hypothesis, not a finding):** the problem itself may say more about how to describe it than experience with other problems does. What would matter is I(needed representation ; experience | whatever can be computed cheaply from the problem). Nobody here has measured it.

## What an admissible world must have (from our own failures)
1. The direct way fails or is dear at the budget; a solver told the representation succeeds (reassessment).
2. Checking an answer is sound and cheap (X5, X8's five accepted wrong rules, E/S).
3. The problems are found, not made by a generator of ours (V1's review, X17).
4. Representations are built, not picked from our list (V1's review: "choosing the order of supplied tests").
5. Thousands of problems and many *independent structures* (gate A, V1: four worlds are four units).
6. The room is counted before a learner is built: at least 40% between the best possible and a learner that only counts.
7. Strongest memory-free method is a rival, not only blind enumeration (gate R: the engine already contained the reductions).
8. Runs on this Mac.

## Candidate: small machines that never stop
**Problem.** A small Turing machine starts on an empty tape. Does it ever stop? The answer must come with a proof.
**Direct way.** Run it. If it stops, done. If it never stops, running it never ends.
**Representation.** A finite automaton that reads the tape and keeps only a few classes ("even or odd number of ones", "last two symbols", "whole blocks of 01"). If the machine's moves, seen only through these classes, form a closed set without the stop state, the machine never stops. So the new description turns an endless question into a small finite one.
**Check.** Finite, exact, cheap: walk through the abstract moves.
**Why it fits.** All 4-state machines can be listed (about a million), 5-state ones sampled. No one planted their structure. Cheap standard methods settle most; a hard tail remains, and unsolved cases exist for larger sizes, so the domain does not end where we stop.

**The owner's directions become exact there**
|idea|in this world|
|---|---|
|what must be preserved|valid automata are closed under refinement, so each machine has *coarsest* valid ones: exactly the distinctions that must be kept|
|complementary pathways (I-2)|two automata that each fail while their product succeeds. Neither voting nor choosing can do that, and the check proves it|
|failure is informative (I-3, ding)|a failed attempt leaves a path to the stop state that the real machine cannot take; it names two situations that were wrongly merged. Compare: using that path against using only the word "failed"|
|composition|every finite automaton is a cascade of elementary ones (Krohn and Rhodes, to be checked in the source)|
|1 + 1 = 2|an automaton found once with much search is later one step, and can be a part of the next one|
|unrelated domains, same relation|word puzzles (rewriting rules), queues and cellular automata also act on words of 0 and 1 and can be settled by the same kind of automaton|

**The five claims, separately testable**
1. *Answer:* stops or never stops, with proof.
2. *Pathway:* cost of the check for a given automaton.
3. *Representation:* does a coarser or different automaton cut that cost, or make the proof possible at all?
4. *Procedure:* total cost until the first valid automaton is found, all failed attempts included.
5. *Improvement:* does that cost fall with experience on **other** machines, for machines whose automaton never occurred before?

**Rival without memory that must be in from the start:** (a) automata in order of size; (b) automata read off the machine's own run (last k symbols), k rising; (c) refinement guided by failures.
**The precise question for the count:** is there anything to learn about *which* representations help, beyond "try the simple ones first" and beyond what the machine's own run shows? If not, experience cannot help here, whatever the learner.

**Ways this can turn out worthless** (to be counted first): the run itself gives the automaton away at once; a handful of automata serve nearly all machines, so counting suffices; or each hard machine needs its own, sharing nothing.

## What is supplied, said openly
The language of automata, its two-sided form (one automaton for the left half of the tape, one for the right) and the check for closure are all supplied by us. **So a pass would show "finds and composes members of a supplied language of descriptions", not "invents a new kind of description".** The kinds themselves (loops, last-k-symbols, block words, automata) were invented by people. Problems made by *translating* these machines into rewriting rules or queues are disguised copies and do not count as a second domain.

## The count that must come first (no learner)
The bill: abstract moves checked over all failed candidates, plus steps run. Cap and average are fixed beforehand, because that choice decided gate L-a.
0. **Checker controls.** No automaton may ever accept a machine that is known to stop. Every refinement of a valid automaton must stay valid (short proof to be written, with the condition for the empty tape). Machines without any finite-automaton proof are reported apart, not as a learner's failure.
1. **Units.** How many distinct structures are left after loops and small last-k-symbols automata? Grouped by *which small automata prove the machine*. Whole branches of the listing are held out, because siblings are near-copies. This number chooses the class of machines, not a wish.
2. **Room.** An oracle that pays one check against the best memory-free method, a constraint solver looking for the automaton included. Under 40%: stop.
3. **Counting.** Stored automata tried in the order of how often they worked in *other* branches. If that closes most of the gap, it is retrieval or ordering: stop.
4. **Construction, the deciding number.** Machines that **no stored automaton proves** (this is the definition of new). How many are proved by the product of two stored automata of which neither suffices alone? Against products of equally large automata drawn blindly, and of last-k-symbols automata, every pair tried being charged. A null stops this form of reuse only, not experience in general.

## Other candidates considered
|world|for|against|
|---|---|---|
|closed forms for repeated operations (adding is repeated counting, multiplying is repeated adding)|the owner's own example; progress can go on without limit|few natural units; I know all the answers; published work on integer sequences does this|
|cellular automata predicted through coarser ones|natural, exact, listed completely|the direct way is only quadratic, not hopeless|
|new definitions that shorten proofs|exponential savings are proven|few natural families, search very dear|
|inventing lemmas in Lean|real mathematics, our engine exists|needs a trained model or much compute; LIVE1's fields are used up|
|puzzles with macro moves|classical|a memory-free algorithm for permutation puzzles already finds the good description|

## First counts in the world of machines that never stop (exploratory, not reviewed, no learner; 23 December, about 14:00 EET)
Code: `experiments/never/` (controls: `test_never.py`, all pass). Outputs: `results/NEVER/`. A "class" is one state of the automaton that reads the left half of the tape; the right half is kept exactly. A "move" is one fact offered to the check.
- **Four states: too easy.** 436,278 problems, 13,959 left after loops, 13,914 of them proved by an automaton with at most 4 classes. Ten automata cover 97.7%. A fixed order learned on other branches closes 91% of the gap between trying small ones first (mean 515 moves) and being told (22).
- **Five states: a natural ladder of difficulty.** 200 of 7,324 whole branches, 2,517,954 problems, 93,020 left after loops. Smallest proof needs 1 to 7 classes for 58,611 / 20,628 / 7,349 / 4,039 / 1,466 / 506 / 173 machines; for 248 none was found up to 7 (57 of them hit the budget). Strong search without memory (`lazy`, agrees with the full listing on 1,171 of 1,171 machines): mean moves 49 / 133 / 486 / 2,576 / 20,135 / 100,115 / 482,780.
- **Stored automata carry over, less so when it is hard.** 766 automata from half of the branches prove 97 / 75 / 43% of held-out machines that need 5 / 6 / 7 classes. In raw order of frequency this was dearer than no memory at 5 classes (median 9,934 against 5,785 moves). Branches do not exclude disguised copies.
- *(Checked on 24 December, because a similar control elsewhere was of unequal size: here it was not. Against blind products with exactly the same numbers of classes: 38% against 70%, −32 per 100 [−45, −21], [output](../../results/NEVER/new2.txt). A handicap remains: these machines are chosen as those the stored automata fail on.)*
- **On machines that no stored automaton proves (255), reuse by products lost to blind parts.** Products of two of the 40 most frequent stored automata prove 38%; products of blind partners of the same sizes 60% and 70% (two draws); "the last 6 symbols" alone 61%. Limits: the set is chosen as what the stored ones fail on, one split, one sample of branches, cost not counted.
- **Forecasts.** #24 no, #25 yes, #26 yes, #29 yes but empty (see the blind partners). #27 was scored "no" on a random-walk sample that over-weights shallow machines; in whole branches the share is 1 in about 1,050, which would make it "yes". #28 yes (98.3%), #30 no (added in the evening).
- **Next here:** #30 (choices ordered by experience inside the same search, on machines nothing stored proves), with blind and shuffled experience as controls, and "last k symbols" as a rival with its cost.

## Second round of counts (exploratory, not reviewed; 23 December, evening)
Outputs in `results/NEVER/`; 800 more branches (`count2_5_2.txt`), so 1,000 in all, half of them held out.
- **#30, ordering by experience: no.** On 306 held-out machines (need 4 to 7) that no stored automaton proves, the same search with a learned order costs 1.03 [1.01, 1.05] and 1.04 [1.01, 1.08] times the best fixed order; random order 1.08, reversed 1.18. Two hand-made tables in one procedure, no more than that. Even the hoped-for 20% would not have repaid the training (about 120 million moves against 112 million for all 306).
- **The rival that was missing: "last k symbols", every failed check charged** (`rival6.txt`). It proves 71% of those 306 at about 950 moves; the best mixture with search costs .25 of search alone. *So "proved by no stored automaton" was not a fair definition of new.*
- **Who is left** (`left7.txt`): 342 held-out machines in 132 branches; 204 have no automaton with up to 7 classes (exhausted), 88 need 5 to 7, for 50 the budget ran out. All were run for 20,000 steps only, so a few may stop later.
- **Told against search:** 61 against 383,817 moves at 7 classes (`told5.txt`). **Copies** between branches: 10 of 306 (`copies.txt`).
- **Nearness of stored automata: hardly a hint** (`near8.txt`). `left7.txt` prints 34 of 38 within two changes against 7 of 38; that counted entries no machine asks for, which are filled with 0 on both sides. On the entries asked for, 6 classes: within one change .53 against .46 for random ones, within two 1.00 against .86.
- **After the [review](../reviews/REVIEW_NEVER_AND_KINDS.md)** (own check: `after_review.txt`). *251* machines have no automaton up to 7 classes, not 204. With 8 classes 83 of them are solved by plain search (budget 50 million moves per side; median about 1 million). The fixed order of count 3 was a weak rival: both sides in step cost .76 [.66, .86] without experience; levels picked on 700 training machines (5 and 7, in step) .53 [.41, .67], in the review (6 and 7) .65 [.55, .75].
