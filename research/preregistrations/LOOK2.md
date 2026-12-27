# LOOK2: does the hidden build foretell the cheapest way of asking better than the look? (registered 27 December 2026, after a first look at the smallest size, before the two sizes that count)
**Founding question:** VC, second half: *which* way is best is decided by hidden structure. For puzzles made of one kind of rule a theorem says that a hidden property (which ways of combining solutions give a solution again) decides whether *any* efficient method exists ([note](../ideas/2026-12-27_VC_LOOK_AGAINST_BUILD.md)). Asked here: does the same property also decide the finer thing VC speaks of, the *cheapest* way for the single puzzle?
Nearest tried: [F003](../foundations/H1/F003.md), different now: there the puzzles were built so that statistics fail, here all rules on three yes/no things are taken; [F024](../../results/F024/READING.md), different now: there another sign was to foretell where free choice pays, and it failed.
**World, exact.** n yes/no things; one rule R (of the 246 that allow two to seven of eight combinations) links certain triples of them, drawn by lot (the network). Someone has picked one of the allowed settings by lot; we ask for single things until the setting is known. By full calculation: the cheapest average number of questions with a fixed list, with a fixed order and stopping, and with free choice after every answer. The *sort* of a case is the simplest of the three that already reaches the least possible cost.
**Foretelling the sort.** Learned on half of the networks (the most frequent sort in a group), scored on the other half. Groups by **build** (which of four combining operations R allows), by **look** (how many combinations R allows and how many ones each has), by the **number of settings** left in the case, and together.
**Seen already (n = 5, 120 networks):** build .48, look .55, number of settings .69, look and settings .78, all three .81, always the most frequent .41. Only one build decides: rules made of sums (equations with even and odd) always do with a fixed list. That one is also proved in a line: the settings form a flat space, a list of independent things names each of them, and no way of asking needs fewer.
**Decides:** n = 6 with 300 new networks, n = 7 with 60.
|label|when, at both sizes|
|---|---|
|BUILD DECIDES|build right in at least .80 of the cases and at least .10 better than look and than number of settings|
|BUILD HELPS|not that, but added to look and settings it brings .05 or more|
|BUILD DOES NOT DECIDE THE FINE CHOICE|build worse than number of settings, and it adds less than .05 to look and settings|
|MIXED|anything else|

**What each changes:** the third is a counterexample to a strong reading of VC's second half (*the structure that decides whether a problem is easy also decides its cheapest method*), in this world. It leaves open that another short description decides. The first would make this the exact test world for HRLR.
**Forecast:** first .02, second .15, third .73, mixed .10.
**Limits:** one puzzle world, not real fields; cost counts questions only, not the work of choosing them; the network is ignored by all of the groupings.

## Result (27 December 2026, 14:45; [n = 6](../../results/LOOK/cheapest6.txt), [n = 7](../../results/LOOK/cheapest7.txt); **not reviewed**)
**Label: BUILD DOES NOT DECIDE THE FINE CHOICE**, at both sizes.
|sort of the cheapest way foretold by|n = 6 (57,405 cases)|n = 7 (11,992 cases)|
|---|---|---|
|always the most frequent|.45|.49|
|build|.56|.62|
|look|.62|.67|
|number of settings left|**.76**|**.73**|
|look and number of settings|.83|.82|
|the same and build|.85|.85|

A second program with plain recursion gives the same costs in 254 of 254 cases ([log](../../results/LOOK/cheapest_check.txt)).
**What is learned.** ~~In this world the hidden property that separates easy from hard families says little about the cheapest way for the single puzzle. A plain count, how many settings are still open, says more.~~ *(Too strong, see the corrections.)* The one exception is exact: rules made of sums always do with a fixed list (666 of 666 cases, and proved in a line). So hidden structure *can* decide the best way completely, ~~and in most rules here it does not~~.
**What it does not show.** That no short description decides: with everything together 15 of 100 cases are still foretold wrongly, and the network was used by no grouping. The stake is small too: free choice saves about 6% against the best fixed order where it is needed. Not real fields.

### Corrected on the record (27 December, 15:51, after an adviser's objections, before any review; [log](../../results/LOOK/cheapest_more.txt), [program](../../experiments/look/cheapest_more.py)). The registered label is not touched; everything here was looked at afterwards.
1. **"Build" was the build of the rule, not of the puzzle.** A property of the rule alone cannot foretell more than .69 (n = 6) here, because the network matters. The build of the *single case*, which combining operations keep its own set of allowed settings, foretells .65 and .70 (rule's build .56 and .62), and added to look and number of settings it brings .07 and .05 (.90 and .87). ~~With this reading of "build" the label would have been BUILD HELPS.~~ With this reading the label would have been MIXED (at n = 7 it adds .0475, asked was .05). *VC speaks of the single problem, so this is the nearer reading.*
2. ~~**The count won partly by being finer.** Put into ten equal groups, as many as the build has, it foretells .67 and .61: level with the build of the case.~~ *(Wrong: cut in the right places three groups do as well as 50, .755 and .727; ten equal groups cut in the wrong ones.)*
3. **The count is not cheap.** Here it comes from listing all settings. In general counting the solutions of such puzzles is hard even where finding one is easy. "A plain count foretells it" hid that cost; it is no recipe.
4. **Why the count works at all, exactly:** *a fixed list is as good as any way of asking if and only if the number of allowed settings is 2 to the power of the length of the shortest list.* Proof: if it is, no way of asking can need fewer on average (each answer halves at best). If it is less, some combination of answers to the list never occurs; follow it to a place where only one of the two answers is still possible: that question can be left out. Checked: 90,576 of 90,576 cases ([log](../../results/LOOK/power2.txt)). Surely known in some form; no search made.
5. **And the build then decides a whole class, exactly:** if the case's own set is kept by *majority*, a fixed list is best if and only if it is also kept by *sum of three* (0 against all, at n = 6 and 7 in the log, at n = 5 by the reviewer, and in all 4,169 such sets with four things). Proof: with fewer than 2^D settings, 4 applies. With exactly 2^D, the list's D things are free and every other thing is a function of them that respects majority; such a function hangs on at most one of them (if turning thing *i* changes it at a setting *a*, then for any *b* the majority of *a*, *a with i turned* and *b* is *a* with its *i* as in *b*, so its value at *b* depends on *i* alone), so the set is made of free things, equalities, opposites and fixed things, which *sum of three* keeps. The other direction is the line above for rules made of sums.

**What stands now:** the build of the *rule*, which decides easy or hard for the family, does not decide the cheapest way for the single puzzle. The build of the *puzzle itself* does so exactly in part (fixed list or not, for everything kept by majority or by sums) and leaves the choice between a fixed order and free choice open.

### Taken in from the review (27 December, 16:02, [review](../reviews/REVIEW_SHELF4_LOOK2.md)): **established with caveats**; 4 and 5 **proved** and checked on every set with three and four things
Label and figures hold with other programs and on fresh networks. What has to be said with them:
1. **BUILD DECIDES could not be won:** no property of the rule alone can foretell more than .69 and .74 here, asked was .80. Its absence teaches nothing.
2. **.83 and .85 hold for rules seen while learning.** For rules never seen: look and number .74 and .72, with build .75 and .74, number alone .74 and .72, build .55 and .61. The order stays.
3. "666 of 666" was n = 5. The theorem mentioned at the top holds if P is not NP, and speaks of *finding* a solution, not of finding out which one was picked.
4. 4 and 5 are easy consequences of known facts (an average number of yes/no questions meets the information bound only if every question splits evenly; what respects majority depends on one thing). No discovery.
