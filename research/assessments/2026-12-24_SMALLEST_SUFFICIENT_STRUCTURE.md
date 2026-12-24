# "The smallest sufficient relational structure": does it say what the founding statements say? (24 December 2026)
*My assessment, asked for in section 4 of [the assignment](../directives/2026-12-24_LATENT_REASONING_AND_BEFORE_THE_DING_II.md). Not reviewed. Worked case from [STRAT, practice](../../results/STRAT/STATE.md); price formulas below are mine, exact for this made world.*

**Verdict.** The sentence is a good question about *one* part of the vision and not a replacement for it. Two repairs are needed. "Smallest" has no meaning until one says what is scarce. And the sentence loses the owner's own centre: the *same* structure carrying over between *different* kinds of problem.

## 1. A worked case: one problem, three sufficient structures
Find x and y among N functions so that PROBLEM(x, y) = t, for T questions about the same N functions. All three always give a right answer.

|strategy|size of the program|what must be stored|calculations, order of size|longest chain of steps that must wait for each other|
|---|---|---|---|---|
|try all pairs|**4**|**nothing**|N² per question|**shortest: every pair can be tried at once**|
|one table of all pairs|9|N² entries|N² once, then almost nothing|build, look up|
|search from both ends|16|961 value entries + N|**961 once, then N per question**|build, look up, look up|

- **Same information, different work.** Each question asks for the same 2·log₂N bits in all three. The amount of information needed does not tell the amount of work.
- **Smallest program ≠ least work ≠ shortest chain.** The first row wins on size, storage and waiting time, and loses on work.
- **The winner changes with the situation:** all pairs for 8 functions and 1 question, one table for 30 and 200, both ends for 200 and 4 (practice, one seed each; [fresh run registered](../preregistrations/STRAT1.md)).
- **A smaller structure can be cheaper to store and dearer to use:** the table M over single values can always be rebuilt from the short formula. Whether M belongs to the "smallest sufficient structure" depends on whether calculation is charged.

## 2. This also answers "how do we tell systems A, B and C apart?" in one world
A = all pairs one after another. B = all pairs at once. C = both ends. **A and B do the same work in different time. B and C may take similar time with different work.** So neither time nor visible steps tells B from C. *Growth of the total work with N does:* N² against N. And taking away the value table M destroys C and leaves A and B untouched. That is the pattern to look for in a network: growth, then removal.

## 3. "One problem has an amount of optimal ways to be represented" (owner)
Among all 983,396 strategies up to size 16, on one practice problem, **exactly 8 share the lowest price.** They are one idea written in 2 × 2 × 2 ways: swap the two names, swap the order of the keys, swap the order of the two tables. The next 8 are its mirror image, a little dearer. So in this case the owner's sentence holds literally, and the number of best ways is the number of ways to rename the same thing. *Shown for one problem. That ties are always renamings is a conjecture, and false in general:* two different ideas cost the same wherever their price curves cross.

## 4. Which quantities belong together
|quantity|related to|parts company when|
|---|---|---|
|least information|a lower bound on questions asked|work is charged: same bits, N² or N|
|least structure|depends on the *set of questions* to be answered and on the memory limit|a new question arrives; tree world at 1,000 probes and full success ([review](../reviews/REVIEW_ASTRA_TREE_WORLD.md)): full table 51 bits, 47 proved enough, a 40-bit code found but its worst case only searched, proven floor 14, truth undecided; with more probes fewer bits suffice, so it is a curve, not one structure|
|least work and least waiting time|equal for one processor|many processors: all pairs wins time, loses work|
|size of the description|cost of finding it by blind listing, at most about 2^size times the cost of a test|experience changes the order in which things are tried|
|cost of finding|must be shared over later uses|few uses: the first find cost about 1.3 billion calculations and saves about 23,000 per question at N = 200, so about 58,000 questions to earn it back; with larger N far fewer, because the saving grows with N² and the finding does not|
|cost of checking|enters every other row|without a cheap check, blind listing finds nothing|

**Can they be unified?** *As a bill, yes:* each strategy has a price list, and prices for memory, work, waiting, questions and finding turn it into one number. *As one number belonging to the problem itself, no:* in the table above two of the strategies change places when only N and T change. So any single measure that names the best strategy must also be told the situation. This is a counterexample to one universal ranking, not to every unifying principle.
**What could be a unifying principle (conjecture, mine):** what stays the same across problems is not the best structure but the *map of borders* between best structures as the prices change. Two problems from different fields would then be "the same" if their maps agree after renaming and rescaling. That is testable without any scalar, and it is closer to the Vagalinski Conjecture, which asks whether structurally different problems share invariants that determine optimal reasoning.

## 5. Against the founding statements
|founding words|kept by the new sentence?|
|---|---|
|"one or more optimal trajectories"|partly: "smallest" suggests one; there were 8|
|lowest achievable cost, representations that minimise reasoning cost|only if "smallest" is replaced by a stated bill|
|invariants across different domains, translating between them|**lost.** A smallest structure may be purely local|
|recursively improve these processes|kept|
|how few constituents are needed (24 December)|kept, and it is the heart of it|

**Wording I propose to the owner, not adopted:** *Can a system, facing unfamiliar problems, find by itself the structures that make them cheapest to solve, all costs of finding included; do the same structures reappear across different fields; and does each round of finding get cheaper because of the last?* Three questions, each able to fail alone.
