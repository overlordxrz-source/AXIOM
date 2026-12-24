# AXIOM | Can an editor reach the answer?

24 December 2026 · Independent follow-up to the uploaded HANDOFF.md and 2026-12-24_OUTSIDE_REVIEW_CHECK.md

**Decision.** Keep MAPS1 closed. Keep the 96-case comparison undecided. The small test below catches an unfair editor, but a real dictionary version is too easy to justify training. The strongest useful mathematical result from this check concerns the two-world feedback example in §2.

## A. Smallest rigorous separation

**Proved for this grammar.** A program assembles a string from individual letters. One operation joins two strings. The old grammar consists of binary trees. It may edit any letter, change parentheses or synthesize the best possible new tree from scratch. Every occurrence of a subtree costs its own operations. The alternative can name a result and use it twice. Both must produce exactly the target. For this test we count joins, with unit cost and no extra charge for a reference. This is an execution model, not an end-to-end time measurement.

For the target `abab`, every old tree needs three joins because any binary tree with n leaves has n−1 internal nodes. The new program builds `t = ab`, then `t + t`. Two joins suffice and one cannot produce four letters. This is minimal by output length. For lengths one, two or three, zero, one or two joins respectively are necessary and sufficient in both languages. Even one letter suffices for the separation with `aaaa`. With a binary alphabet and two uniform independent operand draws per step from the letters and available registers, exactly one of 36 programs produces `abab`.

**Attack.** If the old compiler automatically shares equal subexpressions, the separation disappears. If editing permits references, an old rule for `aaaa` reaches `abab` by changing one letter in its first join. The proof establishes a resource separation under a specified language. Supplying the reference mechanism has already supplied the key insight. It cannot certify autonomous discovery.

### A stronger test with the same language on both sides

**Computed.** Among all binary strings through length seven, the first length on which both of my frequency-based greedy routines miss the minimum is seven. There are four such strings at that length. For example, `aaabaab` takes six tree joins, five with either greedy routine, and exactly four with reuse. One valid construction is

    t = a + a
    u = t + b
    v = u + u
    w = a + v

A breadth-first search over available strings independently checked all 254 nonempty binary targets through length seven. The two greedy methods count adjacent token pairs including overlaps, select the most frequent pair, break ties by first or last distinct pair in order of appearance, and substitute nonoverlapping occurrences left to right. When no pair repeats, they concatenate the remaining pieces directly. These are my simple baselines.

**Computed and proved.** Give the editor a four-join seed `aa, tt, uu, vv` with t,u,v naming the previous results. It builds 16 copies of a. A token edit redirects one operand to any letter or earlier result. I enumerated all 14,400 valid four-join programs returning the final result. Exactly four produce `aaabaab`. Zero of 20 one-edit neighbours succeed, one of 170 two-edit neighbours succeeds. The minimum is two. If only an earlier operation changes, the unchanged last doubling guarantees even length. If only one final operand changes, the unchanged operand already has length eight. The construction above achieves two changes. A blind hit probability of 1/3,600 coexists with a two-edit route.

That distance is specific to the seed, grammar, operation cost and target. A smart editor can identify two changes directly. It need not search 170 candidates. Do not equate the size of an edit neighbourhood with a lower bound on computation.

### External pilot and rejection

**Computed, exploratory.** I used the existing English Hunspell dictionary in the review environment. I read the headwords before the slash without expanding affixes, retained distinct lowercase ASCII words of length 4–16, and charged binary joins only. No AXIOM training data or new download was used.

| Screen | Count |
|---|---:|
| Eligible entries | 60,420 |
| Strict reuse advantage over every tree | 5,355 |
| Greedy, first tie order, optimal on those entries | 5,352 |
| Best of the two tie orders, optimal | 5,355 |
| Saving 1 / 2 / 3 / 4 joins | 4,759 / 556 / 36 / 4 |

For the exact optimum, enumerate subsets of substrings with two disjoint occurrences. Every useful shared intermediate in an acyclic concatenation program occurs at disjoint positions in its expanded output. Equal-value intermediates can be merged. Order the selected values by length and build each with its cheapest segmentation into letters and earlier values. A segmentation with k pieces costs k−1 joins. Sum those costs and the final string cost, and minimize over subsets. Any unshared node can be inlined into the containing segmentation with no extra cost. This proves completeness. The script also compares with the independent breadth-first search described above.

**Judgement.** Reject this corpus for a test of better final join count. Trying both greedy methods and checking their program lengths can be done without an oracle, although the two searches must both be charged in a discovery-cost study. This result leaves open improvements in the cost of finding an optimal program. No confidence interval over unseen domains follows. Words supply many instances of the same kind of sharing. They cannot be counted as thousands of independent inventions. The related [smallest grammar literature](https://ieeexplore.ieee.org/abstract/document/1459058) uses other size conventions too. No novelty is claimed.

## B. Rival and decisive controls

**Judgement.** The strongest rival is an ordinary compiler or an editor that recognizes equivalent spellings, extracts common parts, rewires references and tries several easy orderings. Giving only the proposed learner access to references would predetermine a win.

1. For each task, freeze the starting operators, description budget, stored library, legal edits and actual execution costs. Include compiler optimizations in the old language if the implementation already uses them. Allow a fresh start and the best ordinary solver. Charge all attempts.
2. On tiny cases compute the full set of acceptable solutions. Do a multi-source shortest-path search from **every** stored rule and the blank program through the legal edits with their fixed costs. Include the same compilation, simplification and reuse for every arm. If no target is reachable within a budget, retain the exhausted reachable set as a certificate. An exact separation is always relative to these operations and costs. Under unconstrained whole-program replacement, one edit can write any answer.
3. Demand a portable representation artifact with a decoder and verifier. Transplant the artifact into a fresh solver, remove it from the original, and compare with equal-cost search over the same primitives. Distinguish access to a prewritten macro from forming a new abstraction. For capability 4 wipe the artifacts, check for residual encodings and transfer only the builder.
4. Before training, screen the remaining tasks for at least 30 distinct kinds under AXIOM’s cross-use criterion, disjoint held-out families, multiple queries per object, more than one notation and more than one bookkeeping method. If all gains disappear under ordinary compilation, stop. The present example fails this screen.

## C. An independent improvement on the feedback example

**Proved for the two laws in §2.** A single hidden world is drawn with equal prior. Each round a fresh independent answer has probabilities (.4,.1,.25,.25) in world 0 or (.4,.6,0,0) in world 1, in order a,b,c,d. One guess is allowed. Only success or failure is observed. Compare expected cumulative solves with an oracle that knows the world but cannot see the next draw.

Claude’s greedy loss of 400 in 4,000 rounds checks out. I reproduced the optimal finite-horizon expected deficits for 2, 4, 6 and 8 rounds as 0.20, 0.31245, 0.41081 and 0.50506871 by exact rational recursion. The short sequence gives little indication of the eventual scale.

**New deduction for this example.** One simple policy has a prior-averaged expected deficit **below 1.218 for every horizon**, including 4,000. It does not need to know the horizon. This is an upper bound on the best attainable expected deficit. I do not claim optimality. I explored several thresholds before reporting this one.

Let x and y be the probabilities of a live history including the equal prior in worlds 0 and 1. Begin with x = y = 1/2.

- If 3y ≥ x, guess b. On a hit multiply (x,y) by (.1,.6) componentwise, and on a miss by (.9,.4).
- Otherwise guess c. A hit certifies world 0, so guess a forever. A miss multiplies (x,y) by (.75,1).
- No other permanent commitment is made. Rescaling both weights by the same positive factor is harmless.

The action c has a rare but conclusive outcome. Its zero probability in world 1 is essential to this construction. At the outset the policy tries b, which is informative even without a conclusive hit.

### Proof of a finite bound and certification of the number

**Proved.** In world 0 every c attempt hits with probability 1/4. There can therefore be at most four c attempts in expectation, counting the successful attempt, even under adaptive scheduling. Their total expected prior-weighted regret is at most (1/2)×4×.15 = .30. At any later time the same bound on future c regret in world 0 is .6 times the surviving world-0 mass.

For a live history, b incurs regret .30x, bounded by .30√3 √(xy) when 3y ≥ x. The remaining c regret in world 1 is .60y, bounded by .60/√3 √(xy) otherwise. Both are below .60√(xy) when x,y are positive.

Write Aₜ for the sum of √(xy) over live histories after t rounds. Each b branch multiplies this contribution in aggregate by √(.1×.6)+√(.9×.4) ≈ .84495. Each c branch multiplies it by √.75 ≈ .86603. Hence Aₜ ≤ .5(.867)ᵗ. Summing the tail gives, after T rounds,

    total expected regret ≤ regret through T
                         + .6 × live world-0 mass at T
                         + .30 × (.867)^T / (1 − .867).

This already gives a time-uniform bound below 2.56 at T = 0. Grouping histories by numbers of b hits, b misses and c misses makes the recursion small. The future decision and likelihood ratio agree within each group. Using exact fractions through T = 120 gives 1.21749632258 already incurred and an upper bound of 1.21749640607 after adding the full tail, rounded for display. The accompanying script asserts the strict 1.218 bound using rational numbers. The proof holds in expectation averaged over the two worlds. It does not cap the loss of each run.

**Judgement.** This strengthens the review’s exploration point. A policy that commits to the wrong world with small positive probability can have a deficit proportional to time. Here the zero-probability outcome allows permanent commitment in only one direction. The result should not be generalized to noisy confirmations. It shows a way to ask informative questions, with no evidence of representation invention.

## D. Further audit of Claude’s claims

**Computed or checked from the supplied text.** The latest files report MAPS1 results and review summaries. Its raw lives, registered code and reviewer’s simulator were not attached. I did not independently rerun MAPS1 or access the live Mac.

- **§4a, payback.** Dividing setup by per-query saving in the displayed means yields 3.75, 6.46, 11.17 and 44.97. Using those figures the first integer query counts at which joining is cheaper are 4, 7, 12 and 45. The note shows 3.8, 6.7, 11 and 44. A different aggregation could explain it. State whether the estimand is the ratio of mean costs or the mean of per-map payback times. “Never” for one query depends on full preprocessing and the exact operation accounting. It cannot rule out lazy contraction.
- **§4b, notation.** “Less than three” and “exactly two” agree on the restricted degree support only. That makes them equivalent for this test distribution. It does not make them interchangeable after a shift to maps with dead ends. Retain both the equivalence class on test inputs and the distinction on the full domain.
- **§4d, MAPS1.** The displayed ratios support a substantial draw saving over the fresh arm. The fine-grained editor is a strong alternative explanation. Its better performance establishes that editing suffices for these scores. It does not identify what the learned system actually did internally. A selective-transfer rule losing to whole transfer in this setup cannot rule out learning when to transfer. Preserve the registered drop.
- **§4d, costs.** A faster count of draws may coexist with a higher computational bill. A 50/50 fresh fallback guarantees at most twice the expected fresh draw count when the fresh stream can be simulated independently, including its updates, or has fixed per-draw success probability. Check that premise when the two streams share mutable state. A private-word control changes the available vocabulary as well as transfer. Add a matched-frequency relabeling control in a future world.
- **§3, pairs.** 11 exclusive pair wins versus 20 exclusive solo wins gives −9.375 per 100. The interval includes both signs. The reported “pair at least as large” subset still conditions on an outcome of construction and does not restore equal cost. An equal-cost verdict remains open.
- **§1, first discovery.** Equal post-discovery success rates are what permit a survival-optimal policy to maximize solves. The equal-size theorem requires the other assumptions too, including a fixed hidden way, disjoint supports, uniform independent redraws and no extra cues. I agree with the unequal-size counterexample under one try per problem.
- **§2, growing experience.** An unbounded cumulative log advantage against one continuing full-feedback mixture needs an unbounded prior charge. Increasing advantages towards a finite limit can occur under a fixed ceiling. A reset on every field can repay the same prior charge many times. Keep all three claims separate.

## Files and reproduction

Run `python3 check_feedback.py` and `python3 check_words.py` with Python 3.10 or later. Both use the standard library. The second runs the exhaustive synthetic checks by default. To reproduce the external pilot, pass a UTF-8 Hunspell dictionary path as its argument and compare the SHA-256 printed in `words.txt`. My source was `/usr/share/hunspell/en_US.dic` in the review environment. The dictionary is not bundled. The script’s exhaustive subset search is intended for short words with few repeats. This is independent exploratory work. No project registration, verdict or local repository file was changed.
