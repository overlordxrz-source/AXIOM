# PROPOSE2: the best simple rules, found by hand
31 December 2026, a fresh agent; practice worlds only. Rules: [simple.py](../../../experiments/PROPOSE2/rules/simple.py). Chosen on seeds 0-59, confirmed on 60-119, three shuffles. All trials: [tried.log](tried.log), final runs: [confirm.log](confirm.log).

**The queue** (all three rules): by length; within a length terms in x and y only, then those with z; each time those whose letters first appear in the order x, y, z before the rest; one-letter terms last in their group; terms that leave a letter out (z without y ...) are mere renamings and come at the very end. Known terms are passed over.

1. **Queue, deepest parts, sure ones jump:** take the queue, in each group always the term whose parts have been computed deepest. A three-letter term jumps ahead once its three forms with two letters made equal are each known to equal the same form of one sorted term.
2. **Queue, success x deepest parts:** in each group the highest (hits+1)/(tries+2) of its operations-and-brackets, times the depth of its parts.
3. **Queue only**, ties shuffled.

The queue is a long sentence.

| summed bill / random within size | 0-59 | 60-119 |
|---|---|---|
| one line (PROPOSE1) | .98 [.96, .99] | .97 [.95, .98] |
| 1 | **.52** [.50, .55] | **.58** [.53, .64] |
| 2 | .55 [.52, .58] | .59 [.54, .65] |
| 3 | .59 [.55, .62] | .64 [.58, .70] |

All 120: rule 1 = .55 [.52, .58] of random, .56 [.53, .60] of the one line, .97 [.95, .99] of rule 2.

**The bill.** Random: hits 40%, misses 55%, looks 4%. Rule 1: hits 69% (181 steps each), misses 29% (17 each), looks 2%. With hindsight, leaving out every useless term: about .42 in this kind of order, .35 with three letters first (0-59). So a learner of orders has some room.

**No order, same price: a hole in the world.** Two terms without z are fully compared on m² assignments that show each (x, y) once; `sort_terms` makes them pay all m³. Stopping there ([enough.py](../../../experiments/PROPOSE2/rules/enough.py)) costs, 0-59 / 60-119: rule 1 .26 / .29, **rule 2 .23 / .28**, random .90 / .90. That halves the best rule, so a learner under the old drawers would lose to it. Mend this before the gate; the best rule then changes (rule 2 leads).

**Tried:** about 90 rules (all but five on all of 0-59). Most built on the queue lie within 10% of each other, so the choice among them is partly luck; the queue is not.

**Did not help:** big known class first (1.17), small first (1.42), most letters first (1.53), all lengths mixed (1.8), three letters by success or gain per step, two agreeing forms instead of three, one-letter terms first. **Helped little (0-5%):** success by top operation, left or right part, set of operations.

**Not tried:** comparing up to renaming (all six namings of a drawer at once).
