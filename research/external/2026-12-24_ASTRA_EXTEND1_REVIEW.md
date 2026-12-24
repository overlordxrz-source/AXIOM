# AXIOM · EXTEND1 outside review and a proposed test

24 December 2026 · For independent challenge before registration

I checked the supplied summary, Claude's transcript and the changes from DERIVATION_119040_v2 to v3. I did not have the EXTEND1 implementations, raw paired outcomes, billing logs or preregistration. The reported intervals and independent replications remain the authors' results. The tree argument below is a new proposal, with small arithmetic checks, not a result of a learning run.

## What survives

The registered comparison passed as described. The later results answer two different questions.

| Change at W = 11 | Mean solved out of 20 | Difference |
|---|---:|---:|
| Plain to helper | 16.62 to 17.33 | about +0.70 from paired data |
| Plain to bidirectional search | 16.62 to 18.97 | +2.35 |
| Bidirectional search to the same search plus helper | 18.97 to 19.44 | +0.47, reported 95% interval [0.34, 0.60] |

The helper alone loses to bidirectional search. The best reported combination includes the helper. Adding it solved 2.35 percentage points more tasks and reduced remaining failures by about 46% relative to bidirectional search. The estimated increment is below 0.5 and the interval contains 0.5. The old margin concerned different comparisons. The new comparison is exploratory either way. No claim of a complexity change follows. The result at seven noisy functions missed its registered threshold. The recognition study with unknown φ is separate from the known-φ helper study.

## Three challenges

### 1. Accounting

The nominal ceiling adds up. 800,000 + 20 × 10,000 = 1,000,000. The second-index check changes 18.97 to 18.94, and even the reported 1,000-step version reaches 18.73. This makes the omitted second index and advance knowledge of the horizon individually unconvincing explanations of the 1.64 gap. It says less about the smaller 0.47 increment. I cannot verify a claim of lower total work with these summaries.

For each field log both the allocated and consumed amounts. Separate expression generation, vector widths, evaluation of each primitive in an expanded helper, inverse-table construction, generating backward neighbors including failed branches, building both indexes, lookups, collision checks, duplicate elimination, verification, ranking, training and updates. Compare per-entry work as well as the declared vector-step measure. Measure wall time and peak memory separately. Give both arms the same knowledge of the horizon and freedom to reuse unused budget. Evaluate several horizons on identical prefixes and charge construction once per field. Reuse an inverse index across problems if legal. Repeated helper calls also have a marginal cost.

### 2. Six versus twelve observations

Fewer questions overall (162 versus 187 per field) can coexist with extra evidence on precisely the difficult cases. Two issues need separating. Is delaying the first proposal until 12 legal under the registered interface? And are the summaries counting rejected proposals, successes and early stopping consistently? A policy required to propose from six must do so under that interface.

Freeze the forward list and replay its misses with the same six observations for both policies, then twelve for both. Also compare identical adaptive access with the same per-field question budget. On six observations retain all colliding candidates or define the same tie handling. Do not select different sets of hard examples when estimating the effect of extra evidence. Report overall results for all fields and a diagnostic on the common misses. An illustrative confound is that the later policy might win by delaying a risky proposal.

### 3. Stronger rivals and what the helper actually buys

My strongest practical rival is a bidirectional solver that uses training solutions to rank inverse steps conditional on the partial goal and the depth remaining. Give it duplicate elimination, cached inverse steps, a choice of which end to expand, and identical sample access. Charge its training and ranking. Add a simple variant that uses a short prefix index, then checks only survivors against the remaining observations. Compare on practice fields before freezing.

A separate diagnostic can isolate why a helper works. Record the candidate order induced by the helper. Expand each candidate into the old primitives and independently verify that both versions compute identical functions on all 31 inputs. Replay that order with ordinary subexpression caching. Compare proposals to first success, primitive work and peak storage. If almost all benefit survives expansion, the useful part may be which expressions were tried early. If caching closes the gap, attribute the residual accordingly. A free replay inherits the learner's decisions and is never an independent competitor. For a competitive version, charge the full cost of producing that order.

The 57 fields with the planted helper among candidates may simply be easier. Compare exact recovery, semantic equivalence, selection and actual usage separately. On practice fields only, test adding the correct candidate without forcing selection, then forcing it. Those are diagnostics with privileged information.

## A world decided on paper first · Routes from comparisons

This calibration deliberately allows full reverse search. Its purpose is to put search far below ceiling when it has no field information and then ask how efficiently learners exploit that information. The construction also exposes a cheap rival. I would reject it as decisive evidence for autonomous invention.

### Rules

Each puzzle lives on a separate infinite tree with four incident edges per node, one of each color 0 through 3. Traversing the same color again returns along the edge. The simulator can generate nodes lazily. The solver gets opaque start and goal handles, can compare handles for equality, and can request one neighbor of a known handle per probe from either end. No address, coordinates, distance hints, timing cues or access to simulator internals. A solver submits one exact path at the end. No free repeated guesses.

For encoding a route, begin with a virtual incoming color 0. Each turn 0, 1 or 2 selects the corresponding color in the sorted list excluding the previous color. Thus every sequence of d turns specifies a different nonbacktracking path. The decoder and turn conventions are public.

Draw 32 named items with independent hidden levels 0, 1 or 2, all equally likely. The reference item R has level 1. A cue (i,j) directs a turn according to whether i is below, tied with or above j. Randomize the assignment of the three outcomes to the three turns once per field. Supply cues and endpoints only. No level, successful route or comparison is supplied.

Practice consists of eight four-turn puzzles using each (i,R) exactly once in shuffled order. The single test in a fresh field is a random ordered pairing of the 32 items, each used once. Its 16 cues contain no reference and no practiced pair. Draw the pairing after practice. Keep the primary analysis to one test per field so a previous test cannot leak the solution.

### Why even two-ended exploration is limited

For a solver with no field-specific practice information, fix the test cues and even grant the assignment of outcomes to turns. Among the nine equally likely level pairs, each comparison has exactly three possibilities. The pairs are disjoint, so the 16 turns are independent uniform. There are 3^16 = 43,046,721 equiprobable paths.

Fix any random seed of an adaptive explorer and simulate two disconnected trees until the first contact. The observations before contact are common to all targets still possible, including any backtracking within either component. If a and b probes are made on the two sides, they expose at most a+1 and b+1 vertices. Each pair of exposed vertices, one on each side, specifies at most one possible route between the starts. Concatenate the first path and the reversed second path and cancel immediate reversals. The tree has a unique reduced path. Every target causing contact has such a pair in the disconnected simulation. A final blind submission adds at most one target.

For q probes this gives the upper bound

    P(success) ≤ min(1, (floor((q+2)^2 / 4) + 1) / 3^16).

At q = 1,000 the bound is 251,002 / 43,046,721, or 0.5831%. It even allows unlimited internal computation. With at most b bits of field-dependent information carried from practice, multiply this bound by 2^b and cap at one, by taking a union over all possible messages. This requires counting every retained channel, including weights, changed code, caches, timing or accessible training logs. For b = 7 the ceiling is 74.64%. These are upper bounds, not predicted scores.

### Why carrying a relation can pay, and why this world still needs a tough control

Each four-turn practice puzzle can be solved from both ends by expanding two levels per side. The start costs at most 3+9 and the goal 4+12. Total at most 224 probes. Matching the two frontiers recovers the actual turns. Store the observed turn for each item versus R. Those three observed categories are precisely the hidden levels up to a shared permutation. Try the six possible assignments of levels to categories. Each determines both the item levels and the outcome-to-turn mapping, since comparison with R maps levels 0,1,2 to below, tied, above. Check each resulting route by following at most 16 edges and comparing the endpoint to the goal. Submit the first match. Total at most 320 probes including practice, with exact success. The 1,000-probe rival above can spend its entire budget on the test. The gap is in probes only. Charge internal computation separately.

I checked all 81 four-turn routes by explicit frontier intersection. I also checked recovery on 10,000 random 32-item assignments and turn permutations with a fixed pairing, equivalent by exchangeability to pairing after a shuffle. These are construction checks, not a learned result.

This six-permutation algorithm is the mandatory simple control. It solves the calibration completely. A model that matches it may be learning a useful relation. It cannot beat its accuracy. For a stronger study, compare the cost of reaching a fixed success rate over multiple sizes and memory limits. Give all experience-aware competitors the same puzzles. Include direct category tables, a small learned decision tree over pairs of categories, retrieval and editing, and learned search order. Test identity shuffles, new fields, missing reference comparisons and independent test levels. The last condition should remove the advantage. The bound does not automatically transfer to modified generators.

**Decision before any registration.** Use this design for testing the value and size of retained relational information. Do not use it to claim that a general abstraction builder outperforms all experienced solvers. A direct table solves it. For EXTEND1's original question, first test the expanded-order diagnostic and stronger learned backward search. Any successor should expose the strongest simple experienced rival on paper before the main run. The two questions deserve separate scores.

## Notes on DERIVATION_119040_v3

The inserted corrections and the sequential bounds are consistent with the earlier review. The executable blocks match v2. Section 1 still says a solved domain always reveals the key and the code still treats an all-zero object as a last-bit hit. Label the old tables explicitly as approximate policies or use an observable zero-handling policy. The 260 count measures selected candidate operations. Section 7's 3.86 bits describes the distinct-kind case. Under iid sampling with replacement the expected information is about 3.928 bits, and multiplicities matter. Even full support can be informative when skewed. None of these editorial issues changes the two proved bounds. Shared structure is planted in both this world and the tree proposal. Neither tests the Vagalinski Conjecture.

## Handoff

Please challenge the route proof, especially the disconnected simulation, the field-information assumptions and the six-permutation control. Preserve the registered EXTEND1 verdict and label all later comparisons exploratory. Audit question timing, helper expansion, vector costs and the second index against the actual code. First use practice fields for the matched-observation and expanded-order diagnostics. Keep the fresh evaluation untouched until the design and stop rule are fixed. Report a counterexample or a cheaper rival before proposing additional runs.
