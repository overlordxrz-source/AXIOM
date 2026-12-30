# SWITCH1: reading, corrected after [review](../../research/reviews/REVIEW_SWITCH1.md) (31 December 2026)
**After review: two balances hold, no switch is shown.** "Both kinds occur" was my first reading and falls.
Registration: [SWITCH1.md](../../research/preregistrations/SWITCH1.md). Raw: [test.log](test.log), [practice.log](practice.log).

**Outcome by the rule fixed beforehand: "both kinds occur, neither is the rule".** This is the rule's *otherwise* case, not evidence for switches. Both gates passed (six made-up problems right; no shuffled control showed knowledge). Six of seven problems count.

| Problem | Forecast | Test | One influence: far (74%) → closest (1.7%) |
|---|---|---|---|
| sort: merge / counting | BALANCE | BALANCE | .93 → .05 |
| common part: side by side / gallop | BALANCE | BALANCE | .48 → .03 |
| smallest k: heap / split | SWITCH | SWITCH, narrowly | .68 → .43 (k) |
| find in tree: level by level / deep first | SWITCH | SWITCH | .46 → .45 (depth) |
| find text: naive / skip | SWITCH | **UNDECIDED** (lower limit -.00) | .44 → .28 (first letter) |
| compare: greedy / matches | NOT SEEN | NOT SEEN | .19 → .07 |
| store a set: bitmap / gaps | ONE-SIDED | ONE-SIDED | does not count |

0 = a coin, 1 = always right. Second list (22 dependent pairs, description only): 9 BALANCE, 1 SWITCH, 2 BORDER, 2 MIXED, 3 UNDECIDED, 5 TOO FEW.

**My first reading, withdrawn.** ~~Real choices of both kinds exist in this set. In the balances the best single influence is worth a great deal when the race is clear and nothing when it is close, as LAW_AT_THE_TIE says. In the switches it stays worth about the same. The switches hang on whole numbers with few values (how many are wanted, how deep the thing lies).~~

**Reading after review.** Two choices between textbook methods, with my step charges, are balances. The best single influence tells much (.93) or something (.48) when the race is clear, and nothing detectable within 1.7% (upper limits .17, .11). This fits LAW_AT_THE_TIE; worth in tries was not measured. Two were labelled SWITCH, and neither shows one influence outweighing the rest:
- *Smallest k* comes from my step charge: the split paid for one test per element where it can need two. With the second test charged it is a balance (.61 → .01).
- *Find in tree* comes from the deepest level, 28% of the closest calls, where one method can never lose. Without that level it is a balance in rings of .03 to .1 (at 1.7% one case too few to judge).

The rule itself was too weak: it also says SWITCH to a made-up balance in which one method never wins a quarter of the questions, and to one with 3% hair's-breadth ties. With both corrections it would print "balance is usual" (3 of 5). That was found after looking, so it is a lead and not a result.

**A fair next test:** new problems, the kind forecast from the cost formulas alone; two defensible step charges each, and both must agree; no answers at which a method cannot lose; no ties within a fixed number of steps; inputs ten times larger; the two made-up cases as gates; near-copies of files left out (97 of 756 test files shared over half their pieces with practice).

**Not shown.** How often either kind occurs outside my own choice of problems; anything about unrelated fields sharing structure; anything for VC itself.
