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
**What is learned.** In this world the hidden property that separates easy from hard families says little about the cheapest way for the single puzzle. A plain count, how many settings are still open, says more. The one exception is exact: rules made of sums always do with a fixed list (666 of 666 cases, and proved in a line). So hidden structure *can* decide the best way completely, and in most rules here it does not.
**What it does not show.** That no short description decides: with everything together 15 of 100 cases are still foretold wrongly, and the network was used by no grouping. The stake is small too: free choice saves about 6% against the best fixed order where it is needed. Not real fields.
