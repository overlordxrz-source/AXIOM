# KNOWN1: how many different builds with a known link between two fields can be named?
*26 December 2026, 00:34. Frozen by the commit that adds this file. Nothing has been collected.*

**Why.** Writing a set is cheap ([sample set](../assessments/hrlr/sample_set/RESULT.md)); different builds are what is missing. [LINKS1](LINKS1.md) drew papers by lot and found few links. Here the known ones are collected on purpose. A draw says how *frequent* links are; a collection says how many can be *had*.
**Prior art here:** none under this idea; the families of [SOURCES](../assessments/hrlr/SOURCES.md) were collections of *problems*.
**Question it answers.** Only step 0 of the assessment, material, for the [coarse look](../assessments/hrlr/COARSE_LOOK.md) (about 75 kinds; a draft). Nothing about HRLR or the Vagalinski Conjecture. No solver, no training, no download.

## Stage 1: names from memory, no web
**Three collectors,** each alone, same task, different starting side: physics, chemistry, engineering · living things, brain, ecology, earth · economics, society, computing. Each writes down links between two things of different fields that obey the same rule exactly, with at least three pairs "this = that" and the rule in at most 15 words without names of things. No upper number; a collector stops after 15 tries in a row that bring no new *rule*.
**One merger,** who knows no number that is aimed at, gives every entry: a label for its rule (same rule after renaming, same label; an extra condition imposed alike on both sides, another field, size or name is no new rule; in doubt "same"); the two fields from the list of [JUDGE.md](../../results/LINKS1/JUDGE.md); whether each side is studied for its own sake; whether the likeness is exact; whether the rule *needs change over time*; whether it touches a reserved field in meaning.
**An entry counts** if the fields are really different, neither side is only mathematics or statistics, both sides stand for themselves, the likeness is exact and no reserved field is touched. **Reserved, in meaning:** time and calendars, games, geometry, records, text and language, symmetry, clocks, linear algebra. Voting = threshold logic (LINKS1, card 142) is out.
**"Time" is not settled.** Nobody has written down whether it means calendars and series or everything that changes. So two counts are made: *strict*, without every rule that needs change over time, and *wide*, with them. **The strict count decides.**
**Controls for the merger:** 14 planted entries ([file](../../results/KNOWN1/planted.json)): five pairs with the same rule in other words (at least four must get one label) and four look-alikes with another rule (at most one may be joined to its look-alike: L1 with S1, L2 with S2, L3 with S3, L4 with S5). Broken: no verdict. Planted entries are not counted.
**Verdict of stage 1:** fewer than 75 builds in the strict count: **too few named**; no source is opened. If the wide count reaches 75 and the strict one does not, that is said beside it, and the meaning of "time" becomes a question for the owner. 75 or more in the strict count: stage 2.

## Stage 2: do they hold? (only then; web reading)
Builds in an order drawn by lot (seed 20261226); for each one entry. A fresh checker opens an outside source and asks: does it state the link? Are the relations the same after renaming? Does the known result of one side answer a question with a number on the other? **Holds** = three times yes. A few false links are planted. It stops when 75 hold (**enough**) or when held plus unchecked falls below 75 (**too few**).

## What it cannot say
"Too few named" is not "too few exist": three agents of one model remember alike. Famous links may be known to the solver, too; then no gain can be seen. The exercises would still be ours. No size of the whole pool is estimated from the overlap: different starting sides make it look too big, shared memory too small, and nobody knows which is stronger.

## Forecasts
|#|claim|odds|
|---|---|---|
|1|the merger passes its controls|.80|
|2|merging leaves fewer than half as many builds as counting entries (wide count)|.60|
|3|strict count at least 75|.20|
|4|wide count at least 75|.40|
|5|more than a third of the builds need change over time|.60|

## Added on 26 December, 02:10: the lists are in, nothing is merged or counted yet
**What came in:** 269, 344 and 278 entries, 891 in all; by their own count the collectors see 209, 252 and 203 different rules. I have seen their form, their reports and these totals, not the entries. That is far more than I expected; forecast 3 was probably far too low. Nothing in the verdict is changed for it.
**Deviations.**
1. *Not purely from memory.* Collectors 1 and 3 asked the stronger adviser model that belongs to this setup. Collector 3 got a list of candidate links from it before starting (66 of its 278 entries); collector 1 got headings and later deletions. So "alone" was not kept.
2. *"Known" is weaker than the title says.* In ~~about 200~~ about 270 entries (78, 96 and 96) the collector is not sure who states the link; for 68 of these collector 3 recalls nobody who does: they are its own pairings. The frozen rule for an entry does not ask for a source; that is stage 2's first question. So a high count here says "can be named", **not** "is known".
**Two things beside the verdict, without a vote.**
- *A second merger* with the same task, alone, on the same mixed list in another order. The first one decides, as frozen. If the two fall on different sides of 75, that is said, and the first verdict is called fragile.
- *A narrower count:* builds with at least one counting entry whose collector had no doubt about who states the link (no "not sure", "no statement", "not recalled" in that field).

## Stage 2 in detail (26 December, 02:12; written while the mergers work, before any merge was read; void if stage 1 says "too few named")
- **Which entry stands for a build:** among its entries that count and do not need change over time, first those whose collector was sure of the source, then the highest "sure", then by lot. This favours finding, on purpose: the question is what can be *had*.
- **Cards** go out in the drawn order of builds, 16 to a checker, with two false and two true links planted among them ([planted](../../results/KNOWN1/check_planted.json): eight false, six true). At most four checkers at once. [Sheet](../../results/KNOWN1/CHECK.md).
- **A checker counts** if it lets none of its false links hold and at least one of its true ones. Otherwise a fresh one repeats its cards once; if that fails, too, there is no verdict.
- **Holds** = stated, same, answers: three times 1. An excerpt alone is no opened source; such cards are listed beside.
- **Stop:** when 75 hold (**enough**) or when held plus unchecked falls below 75 (**too few**). Only web pages, no larger download; searches carry nothing of the project.

|#|claim, if stage 2 is run|odds|
|---|---|---|
|6|75 builds hold|.45|
|7|fewer than half of the checked builds hold|.50|
|8|the most frequent reason for failing is that no opened source states the link|.80|
