# LINKS1: do authors themselves record enough links between problems of different fields?
*25 December 2026, 23:06. Frozen by the commit that adds this file. Known at that moment: one number, 3,440 papers for the stemmed phrase "mathematically equivalent" (seen while testing whether the catalogue answers programs). No abstract has been fetched.*

**Permission.** "Go without her" ([message](../directives/2026-12-25_GO_WITHOUT_ASTRA.md)): go on without Astra. This is reading of search results, at most 2 MB over the wire. No account, no key, no larger download, no training, no model run as a solver, nothing published. The 50 open OEIS cards stay untouched.

**Idea.** All sources seen so far fail because nobody wrote down, by nature and from outside this project, that two problems of different fields are built alike ([SOURCES](../assessments/hrlr/SOURCES.md)). But authors do write it, in their own abstracts: "formally identical to", "can be mapped onto". There the fields are real and the link is somebody else's.
**Prior art here:** none under this idea (recall.py). Differs from CPR (links guessed from citations by a language model), CHIMERA (idea combinations inside AI papers) and SCAR (analogies written for a data set): here the authors claim an exact sameness.
**Question it answers.** Only step 0 of the [HRLR assessment](../assessments/hrlr/ASSESSMENT.md): is there *material*? It says nothing on whether HRLR works, and nothing on the Vagalinski Conjecture.

## The draw
[OpenAlex](https://openalex.org), an open catalogue of papers; its robots.txt lets every program in; free budget without a key. (arXiv's own interface is left out: that host closes itself to programs in robots.txt.) Eight phrases, fixed now, searched in title and abstract:
"mathematically equivalent to" · "mathematically identical to" · "formally identical to" · "formally equivalent to" · "mathematical analogy" · "formal analogy" · "can be mapped onto" · "same mathematical structure".
For each phrase: the number of papers N, and 70 papers drawn at random by the catalogue (seed 20261225). A program rebuilds each abstract, looks for the exact phrase, and keeps the title, the sentence with the phrase and one sentence on each side. A paper without the exact phrase stays in the draw and counts as "no link".
**Reserved fields:** the [word list](../../experiments/oeis/words.py) of OEIS1, unchanged, runs over that passage; one hit and the whole paper goes, unseen. It is broad ("time", "linear", "surface"), so much will go. The loss is counted and reported; the list is not loosened afterwards. Every number is for what is left.

## Who does what
1. **Two fresh judges**, each alone, read every passage left, by the sheet [JUDGE.md](../../results/LINKS1/JUDGE.md). They work in a folder outside the repository and know neither odds nor limits. A link is **accepted** if both say: two different fields, each side has questions of its own (not a thing and its mathematical model), and the authors claim that equations or relations are the *same*, not just similar or borrowed.
2. **A third agent opens the papers** of at most 20 accepted links, drawn at random. A link **holds** if the equations or relations written in the paper are the same after renaming, with at least three pairs "this = that", *and* a question with a computable answer can be posed on one side that the other side's known result answers. It also gives each link a label for its shared build, by the rule of [MERGE.md](../../results/OEIS_LOOK/MERGE.md): same rule after renaming, same label.
**Controls for the judges:** 6 planted true passages (at least 5 accepted by each) and 8 planted false ones: two forms of one theory in one field, a borrowed method, a mere figure of speech, a thing and its own model (at most 1 accepted by each). Broken: no verdict.
If a safety filter stops an agent, its part stays empty: no verdict; no second try in other words; the owner is told.

## Verdict
*Number of links* = for each phrase N / 70 times the accepted links, a paper found by several phrases counted once; interval by Fay and Feuer; both ends times the ends of the 95% interval for the share that holds. Cautious on purpose. Limit: **450**, a planning number for sets with one problem each ([SOURCES](../assessments/hrlr/SOURCES.md), section 3; not reviewed).
- **Closed:** upper end below 450.
- **Worth planning:** lower end at least 450, and three quarters of the checked links that hold have different builds.
- **Otherwise undecided.** The number, the fields and the builds are reported in any case.

## What it cannot say
A link is not yet a set for T1: that needs a problem, a worked far and a worked near relative, and a dictionary by somebody who has not seen the solution. If *we* write the problems out of the papers' equations, the link is somebody else's, but the wording is ours: rival 6 of the assessment comes back in part. Links stated in other words are missed. Authors who claim sameness may oversell; hence step 2. Famous links repeat; hence the labels.

## Forecasts
|#|claim|odds|
|---|---|---|
|1|the reserved words take more than half of the passages with the exact phrase|.65|
|2|both judges pass their controls|.80|
|3|both judges accept fewer than 15% of the passages they read|.70|
|4|at least half of the checked links hold|.60|
|5|verdict "closed"|.35|
|6|verdict "worth planning"|.07|

## Added on 25 December, ~~23:14~~ 23:11, after the judges, before any paper was opened
1. **Judges:** both count (5 of 6 planted true, 0 of 8 planted false, each). Both turned down the same planted true passage, water pipes and electric circuits, because they took both for engineering. By the sheet's own words that is defensible: my plant was poor, not the judges.
2. **Planted passages:** four words in them hit the reserved list and were changed before the cards were built (a practice phrase outside the rule tested the program first).
3. **The verdict is already fixed.** Both judges accept 6 of 98 passages, estimate 67 links, interval 14 to 227. The share that holds can only lower this, so the upper end stays below 450 whatever the papers say. The papers are still opened, for forecast 4 and for what the links are worth.
4. **Not foreseen in the rule:** a paper whose text cannot be reached does not count among the checked ones.
5. **A gap in the rule:** ~~104~~ 124 of the 560 drawn papers (corrected ~~at 23:16~~ right after, I had added up wrongly) have no abstract in the catalogue and count as "no link", though the catalogue found the phrase in them. If they hold links as often as the others, the true number is about 1.3 times the count. *(The reviewer counts 152 lost papers and a factor of 1.37; see the result, point 2.)*

## Result (25 December, 23:25; completed 23:28)
**Verdict by the rule: CLOSED, for the part that was looked at.** The rest was not examined. [Output](../../results/LINKS1/final.txt), [independent review](../reviews/REVIEW_LINKS1.md): stands with caveats, all taken over here.

**What was shown.** Among passages with one of eight fixed phrases and no reserved word, papers whose authors claim an exact sameness between two really different fields are too few: both judges accept 6 of 98 passages, which stands for about 67 papers in the catalogue (14 to 227). Four of the six papers could be read, two of those links hold; so 1 to 212 are left, limit 450.

|card|sides|read|holds?|
|---|---|---|---|
|142|power of a voter = threshold logic in switching circuits|1977 version, parts|**yes.** The author writes the dictionary, and a theorem of circuit theory answers a question about voting: can two different weighted rules give every voter the same number of winning coalitions? No. Own recount for 3, 4 and 5 voters with small weights: no exception; over *all* 168 yes/no rules for 4 voters the same count does find collisions (20 rules), so the check can fail ([program](../../results/LINKS1/check/chow.py), [control](../../results/LINKS1/check/chow_control.txt)). The one collision of a weighted rule is "always passed" with "anybody alone can pass it", and "always passed" is no voting rule|
|201|splitting a network best = lowest energy of a spin system|official supplement, 3 pages|**yes**, exact identity. The result that answers the question is *not* in the pages read: it was added afterwards from two other papers' abstracts, the lowest energy per spin, about .763 ([Dembo, Montanari and Sen](https://arxiv.org/abs/1503.03923), for sparse random networks), and that the limit does not depend on how the couplings are drawn ([Carmona and Hu](https://arxiv.org/abs/math/0403359)). So the best split of a complete network with random +1/-1 weights lies about .38 N^1.5 above half the total weight. The main article was not reached|
|126|human conflict = phase transition|full text|no: asserted; "temperature" gets no social meaning|
|144|supply and demand = field theory|full text, but for one page|no: the lines agree because one side was built for the comparison|
|127|grouping parts of a picture = spin system|abstract only|not shown, not refuted; not counted|
|179|information in an image = entropy|abstract only|not shown, not refuted; not counted|

**What was not shown (the reviewer's points).**
1. *"This source is closed" would be too wide.* The reserved words removed 310 of 408 passages unseen. If links are as frequent there, the whole would hold about 280 (roughly 60 to 950) before any paper is checked: **undecided**. This is an extrapolation, not a measurement.
2. *More papers were lost than I wrote:* 152 of 560, not 124: 121 without an abstract or phrase, 31 with another word form only. Factor 1.37, upper end 321: still closed.
3. *The sheet is narrow.* It has one "physics" and one "engineering", which is why both judges turned down pipes = circuits, which I had planted as true. If two areas inside one field counted as well: 31 cards, 260 (149 to 457), on the edge. That is not the rule and changes nothing in the verdict.
4. *Two judges of one model are hardly two.* Same marks on 92 of 98 cards. They passed the controls at exactly the minimum; below a hit rate of about 50% the verdict would break.
5. *The limit of 450 is still unreviewed.* The verdict hangs on it less than the reviewer thought: it stays "closed" for any limit above 212. *(26 December: the number has since been recounted and rises to about 630, [review](../reviews/REVIEW_T1_SETS.md). A later idea for a coarser look needs only about 75 sets; against that, 1 to 212 would be undecided. The limit frozen here and the verdict stay as they are.)*
6. *A small breach, without effect:* the program filters passages, not whole papers; one paper had one passage removed and another judged (not accepted).

7. *The reading of the six papers was done by one agent and reviewed by nobody,* but for my own count on card 142 and the two sources for card 201.

**Can it be repeated?** The verdict, yes, from the repository alone: `python3 -B score.py ../../results/LINKS1 final` in `experiments/links` reads the [key](../../results/LINKS1/key.json) (numbers and addresses, no titles, no passages). The reviewer's programs are in `results/LINKS1/review/`; they also need the raw answers of the catalogue, which hold removed passages and are not kept.

**Lesson.** An author's own sentence "formally identical" is a lead, not a record: of the four that could be read, two did not survive reading.

|#|forecast|odds|outcome|
|---|---|---|---|
|1|reserved words take more than half|.65|yes, 76%|
|2|both judges pass|.80|yes, at the minimum|
|3|both accept fewer than 15%|.70|yes, 6% and 7%|
|4|at least half of the checked links hold|.60|~~yes~~ unclear: 2 of 4 by addition 4; with the two unread ones it would be 2 of 6. The wording did not say what "checked" means, so by the ledger's rule it is scored **no**|
|5|"closed"|.35|yes|
|6|"worth planning"|.07|no|

**Added on 26 December: card 142 may not be used as test material for now.** The paper is written in the language of "simple games" and "weighted majority games", and *games* is a reserved field. The filter saw only the abstract, which does not use the word. What the reservation covers is written nowhere that may be read, so the link counts as reserved until the owner decides. The verdict does not change. **So one link is left that is free to use:** network split = spin system.
