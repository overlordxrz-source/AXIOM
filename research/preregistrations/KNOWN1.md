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

## Result of stage 1 (26 December, 02:36)
**169 builds in the strict count; the line was 75. Stage 2 follows.** ([score](../../results/KNOWN1/stage1.txt), [side counts](../../results/KNOWN1/beside.txt), lists, merges and rules beside them)

||first merger (decides)|second merger (check)|
|---|---|---|
|controls: same rule recognised / look-alikes joined|5 of 5 / 0 of 4|5 of 5 / 0 of 4|
|entries that count, of 891|809|816|
|builds, **strict** (no change over time)|**169**|165|
|builds, wide|258|263|
|strict, with a link whose source the collector was sure of|140|134|

Smallest reading (an entry counts only if both let it count, two entries are one build if either joins them): 149. The two agree on 83% of all joined pairs.
**What this shows:** three agents of one model can *name* 169 different rules that, by the word of two more agents of that model, hold alike in two different fields without change over time. **What it does not show:** that any of it is true or stated anywhere; nothing has been looked up. Two mergers of one model share their mistakes.
**Caveats.** (1) *The mergers were not fully blind.* The start-up text of this setup shows every agent the last commit titles; the second merger also saw my forecasts after its memory was compacted, and made its last nine joins (293 to 284 rules) after that. Whether the first one saw them it does not say. The distance to 75 is large, so the verdict does not hang on it, but "blind" is the wrong word. (2) ~~Both kept a rule apart when a term is missing and the behaviour changes, and both say that a stricter reader would find fewer rules.~~ Both kept a rule apart when a term is missing and the behaviour changes. The *second* says that a stricter reader would find fewer rules; the first names places where a stricter one would split and find more (corrected the same night). (3) 89 builds were named by one collector only: the pool is not used up. (4) About a third of the wide count needs change over time (89 of 258), so the open question what "time" means costs a third of the material, not all of it.
**Forecasts:** 1 yes (.80), 2 yes (.60), **3 yes, and I had given it .20**, 4 yes (.40), 5 yes (.60, 34.5%, barely). I had taken LINKS1's poor yield for a sign of how many there are. That was the mistake: a draw by lot from papers says how *often* links are written down, not how many exist.

## Changes to stage 2 before any checker has started (26 December, 02:38)
All make it stricter or say how a mishap counts. The cards in `cards/` were never sent; [`cards2/`](../../results/KNOWN1/cards2/) are the ones used (same draw, same numbers).
1. **The false links were no test.** Nobody publishes a false link, so a checker who calls *everything* the same would still have passed. Now **both false cards must get `same` = 0.** The scoring program was tried on such a checker; it is sent back.
2. **False link X3 was nearly true** (radiated heat is about proportional to a *small* difference). Now a white-hot plate and an ice-cold one.
3. **Four cards are taken out and count as not held:** 191, 044, 041, 199 (chain reaction, separating isotopes, neutrons, splitting nuclei). Plain textbook physics, but a safety filter could stop a checker over them and cost the whole batch. Checkers save after every card; cards not reached count as not held.
4. **Hints:** each card shows what the collector remembered about who states the link. It saves searching; the source must still be opened and say it.
5. **Near a reserved field,** marked now: 121, 106, 117, 161, 110 (linear algebra), 151 (symmetry), 074 (games), 072, 203, 058 (geometry). **"Enough" needs 75 without them.** If 75 are reached only with them, that is said.
6. **Beside the verdict:** the count with cards for which only a search excerpt could be seen. If only that one reaches 75, access decided it, not the links.
7. **Pace:** one batch first, to see what it costs. If eleven of them do not fit the plan's limit, a Sonnet agent looks for the sources and an Opus agent judges `same` and `answers` without the web; batch 1 is not repeated for that.
8. **Blindness:** each checker says whether its memory was compacted and what it saw of our expectations.

## Stage 2, batch 1, and an audit fixed before the other batches (26 December, 02:52)
**Batch 1: 14 of 16 builds hold;** both false links refused as "not the same", both true ones held. The two that fail are the same by formula, but no opened page states the link. Cost: 157,000 tokens, 13 minutes, about 6% of a five-hour limit; so batches go on with Opus, up to four at once.
**Two weaknesses seen in it.** (1) The checker reads pages through a tool in which a small model answers questions about the page; "stated" rests on that. (2) Some yeses are generous: a page on residence time that speaks of oceans and of supply chains; a page that names turbo codes where the card says sparse check codes. It also stored one unread PDF by accident, and it broke the order "judge first, search after" on one card.
**Audit.** When the count stops, a fresh agent gets 24 cards that hold, drawn by lot (seed 20261227), with the source given, and tries to *refute* "stated" and "same". It is told only that each claim may be wrong. Mixed in are four cards whose source is swapped for that of another card: it must refuse at least three of them, or it does not count. The share it upholds times the number that hold gives the **audited number**. If that is below 75 while builds are left, checking goes on until it reaches 75 or the cards run out. "Enough" is only said if the audited number, too, is at least 75.

## Stage 2 after batches 2 to 5 (26 December, 03:09; not finished)
Checked 80 builds: **58 hold** (56 without the arguable ones), 20 fail, 2 were taken out before. All ten false links were refused as not the same, all ten true ones held. **All 20 failures have the same reason: the two sides agree by the checker's own calculation, but no opened page states the link.** Four of them were seen in search excerpts only. Batches 6 and 7 follow; then, when the count stops, the audit.
**On the record.**
- *A filter in the search tool* refused two searches of one checker (card 082, small particles in a centrifuge). It searched once more without the biological words, before I could say that this is not wanted. The card counts as not held in any case. From batch 6 on the task says: if a search or page is refused by a safety filter, do not rephrase, mark the card "not found", go on, report it.
- The page tool stored about eight PDF files by itself in its own folder; nobody opened them. Not intended.
- Every checker saw the project's start-up text (what the project hopes for in general, and that some cards are planted). None saw numbers, none was compacted.

## Stage 2, the count stops (26 December, 03:27)
After batches 6 and 7: checked 107 builds, **80 hold, 75 of them without the arguable cards.** By the frozen rule the count stops here with "enough"; by the addition above it is only said if the audit agrees. All controls right in all seven batches (14 false refused, 14 true held). All 25 failures: no opened page states the link. Two more cards of batch 7 hold but come after the stop in the drawn order; the audit draws from all 82. *To reach 75 it would have to uphold 22 of 24 or more; I expect fewer (generous yeses, see batch 1), so that batches 8 to 11 will be needed.*
**One harder control added before the audit starts (03:28):** a page about something else is easily refused. So four more claims come with a page that treats only *one side* of the link (cards 055, 012, 107, 093, whose checkers found no source). At least three of these must be refused, too, or the auditor does not count.

## Audit (26 December, 03:37): the auditor counts; "enough" is not said yet
It refused all four swapped sources and all four one-sided pages. **Of the 24 drawn cards it upholds 22** (95% interval of the share: 74% to 98%). It refuses 100 (the page names DNA fragments, not markers on a chromosome) and 026 (Shannon's formula applied to a fly's eye, no telephone line named); both for the source, not for the rule. ([score](../../results/KNOWN1/audit/score.txt))
**The audited number depends on what it is applied to,** and my rule did not say: 75.2 on the 82 cards the sample came from, 73.3 on the 80 up to the stop, 70.6 on the 77 without arguable cards. *Taking the 82 because it just passes would be choosing the reading by its result.* The strictest one holds: **without the arguable cards, 71, below 75. So checking goes on.**
**Fixed now for the rest:** batches 8 to 11 (60 builds) are all checked, once the plan's limit is reset. "Enough" is said if the cards that hold *without the arguable ones*, times 22/24, reach 75; and it is called *firm* only if they reach 75 also with the lower end of the interval, 74%.
**Weak points of the audit.** "Same" came out 1 for all 32 claims, judged without calculation: it tests nothing there (in the batches the false links test it: 14 of 14 refused). The auditor read through the same summarising tool, and says itself that some of its questions named both sides.
**Forecasts:** auditor counts, yes (.93); at least 22 upheld, yes (I gave .25: too gloomy again); at least 17, yes (.75).


## Result of stage 2, all eleven batches (26 December 2026, 07:14; not reviewed yet)
**Enough, by the rule fixed at 03:37.** All 169 builds are done: 165 checked, 4 taken out beforehand. **111 hold, 103 of them without the arguable cards.** Times 22/24 (audit): **94**, at least 75. ([count](../../results/KNOWN1/stage2_full.txt), [answers](../../results/KNOWN1/answers))
**[Reviewed](../reviews/REVIEW_KNOWN1.md) (07:31): established with caveats. "At least 75" holds; "firm" is dropped; the better number of *different* rules is 100, at least about 98 (about 90 to 92 after the factor); "94" is one point in a range of 74 to 110.** "Holds" means: a page was found that links the two *kinds* of things, and the relation is the same, usually under an idealisation. In 12 later links drawn by lot by the reviewer the relation was right in all 12; 9 pages name both fields, 3 only the general kinds.
~~**"Firm" by the letter, by a hair.**~~ *(dropped, see the line above)* Times .74 the number is 76.2; 75 were needed. With the second merger's grouping (three pairs of rules joined, 100 instead of 103) it is 74.0. *Do not build on the word "firm".*
**Controls:** in all eleven batches every planted false link was refused (22 of 22) and every planted true one held (22 of 22). *Added 07:17: these are showings; the different links behind them are 8 false and 6 true ones (one false link, the drag of a lorry, was shown six times). So "same" is tested only weakly, and each set built later needs its own check by program.*
**What failed:** 54 of 165; in 53 no opened page states the link (within four searches), in one the known result gives a bound and not a number. No unplanted link was called wrong.
*A simpler reason for "enough":* the audited part alone, batches 1 to 7, gives 70.6; of the 26 later links without arguable cards only 5 need to be good.
**How far to trust it** ([side numbers](../../results/KNOWN1/stage2_robust.txt), looked at after the result):
- *The checkers differ.* Batches 1 to 7: 82 of 110 hold (75%). Batches 8 to 11: 29 of 55 (53%). The order was drawn by lot, so the links are no worse; a gap this large by chance has p = .008. If all had been as strict as the last four, 78 would hold without the arguable cards, times 22/24 is 71.5: **not enough.** With checkers drawn again and the audit's share uncertain: 74 to 110, at least 75 in 97%.
- *The audit saw only batches 1 to 7,* one auditor, who read through the same summarising tool as the checkers.
- *All links were named from memory by Claude agents,* 70 of the 103 by at least two of three. **So a Claude model that is to solve the problems probably knows most of these links already.** For a test of "does the far relative help" that is a handicap, for "does the system find the link itself" it may be a disqualification.
**What it means.** About ~~75~~ 74 to 110 different, sourced ~~, exactly matching~~ links between two fields can be had. *(07:17: "exactly" was too strong. ~~On at least seven cards, 156, 157, 170, 183, 188, 190 and 206, the checkers accepted the match only under an idealisation;~~ *wrong list, the reviewer found: five of these are not among the 103. At least 17 that are among them, such as 156, 206, 006, 010, 056, 094, 104, 111, 150, 153, 171 and 181, match only under an idealisation; that is the normal case.* and some accepted pages do not name one of the two fields, such as 168 and 196, the ground on which the auditor refused two others.)* That is the size of the [coarse look](../assessments/hrlr/COARSE_LOOK.md) (75 sets, shows only a large gain), far from the 630 sets for a lead of 7. It says **nothing** about whether problems on them are hard enough ([BARE1](BARE1.md): the one tried was not), and nothing for or against HRLR or VC.
**Forecasts:** 75 hold (.45): yes. Fewer than half hold (.50): no, 67% hold. Most frequent reason for failing is that no source was opened that states it (.80): yes.
*Departures of the checkers, by their own report:* most sent the first search together with the worked example, so "judge first, then search" was not strictly kept; the page tool stored four PDFs by itself, unopened; no safety filter refused anything in these four batches.
