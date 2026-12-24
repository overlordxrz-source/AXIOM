# The outside review checked, and its map experiment put to a first test (24 December 2026)
*Asked for by the owner ([message](../directives/2026-12-24_OUTSIDE_REVIEW_HANDOFF.md)). Checks [the review](../external/2026-12-24_limit_review/AXIOM-LIMIT-review.md) with own code; its scripts were read, not used. Exploratory, small worlds, no learner registered. **[Reviewed](../reviews/REVIEW_OUTSIDE_CHECK.md) by a fresh agent the same night: 1 to 3 upheld, one table in 4a wrong, 4b too strong; corrected below, and the main points recomputed with committed code. A second fresh check of the corrected text found one more counting error in 4b; corrected too.***

**In short**
1. **The exact first-success formula holds.** I could not break it. With ways of unequal *size* (number of candidates), the plan that finds the first solution soonest need not be the plan that solves most.
2. **"Zero gap on what is observed, yet a growing deficit" is right, but it is a fault of the greedy newcomer,** not of having to find things by oneself. One that first tests the informative candidate loses roughly 5 to 12 solves in 4,000 problems, the greedy one 400.
3. **Our sentence "more of one source does at least as well as the pair, at equal size" is withdrawn.** In the only comparison of similar size it is undecided; in the others the single source was larger (much larger in two, about a quarter in the third).
4. **The map experiment cannot show capability 3 as proposed.** With one question per map the new representation never pays (with many it does), and how hard the "invention" is, is decided by whoever writes the language.
5. **A first small test of "keep the builder, wipe what it built": experience carried over a useful part and a misleading part together.** What was practised about *actions* helped about 1.4 times in all three languages. What was practised about *conditions* helped 1.8 times at best, for one rule in one language, and harmed more than 10 times in the others. With practice charged nothing was gained.

## 1. First success (priority 1)
[Code](../../experiments/ladder/outside_check.py), [output](../../results/LADDER/outside_check.txt). The solver there knows nothing of blocks or schedules: it goes through *every set of candidates* and every state of belief, in exact fractions.
|claim of the review|verdict|evidence|
|---|---|---|
|mean first success N/q − (N−1)/2; most solves 1 − S_n + q(n − ΣS_t)|**confirmed** (proof read step by step; computed exactly)|91 of 91 small cases equal, splitting included; a formula changed by a thousandth is caught. 90 ways, 72 of 720 tries: 855.5 and 8.385|
|splitting the budget over ways could help|**no**|the same 91 cases|
|same plan is best for first success and for all solves|**if all ways have equally many candidates** (weights may differ: 160 of 160 settings, reviewer)|unequal sizes: can differ, 44 settings. Smallest: 1 and 2 candidates, weights 1 to 3, two problems: 13/16 against 7/8. The review said this case "needs its own argument"; the answer is no|
|with overlap, the most probable candidate first can lose|**confirmed**|25/9 against 21/8. The best plan for a *limited* number of problems is slightly better than b and c in turn (2.270 against 2.285 at four)|
|fresh draw per problem is needed|**confirmed**|same target every time, 2 ways of 2: 2.5 instead of 3.5|
|"the way is known after 11,800 problems" needs a criterion|**accepted**|first find, posterior threshold and error at most δ are different end points|
Not checked: the general bounds for recognition (their proof reads right, nothing computed), the sources cited, budgets above V that are not whole multiples.

## 2. What the information limit says (priority 2)
- **Zero gap, growing deficit: confirmed, scope added.** Worlds (.4, .1, .25, .25) and (.4, .6, 0, 0): always trying the most probable candidate gives the same observations in both, and loses .1 solves per problem on average over the two worlds (.2 in the second). But the best newcomer's deficit grows ever more slowly (.20, .31, .41, .51 after 2, 4, 6, 8 problems), and a simple one that tests first lost 7.5 in 4,000 in one run, 9.2 ± 2.7 in the reviewer's. (It settles on the wrong world in about 1% of lives, so its small deficit still grows in proportion.) So *good prediction of what one happens to see* is worthless as a measure of discovery; *choosing what to see* closes the gap. **Improved the same day by ChatGPT, [checked](2026-12-24_FOLLOWUP_CHECK.md):** a strategy that loses less than 1.218 solves in all, for ever, and nothing can do noticeably better. It needs one answer to be *impossible* in one world.
- **From surprise to misses and tries, answers shown: confirmed.** Proof read; 0 of 3,000 random cases above either limit; a limit cut to a quarter is broken 123 times. The limits are loose: the closest case reached .36. For 90 ways the bound "about 60 lost solves" stands against a true loss below 1.
- **The one-bit register: right, but it does not hit our sentence where it stood.** The register receives fresh private advice every round. In CARRIED_OVER a way of discovering sees only the solutions of the field, so nothing can be advised. What it does show: *final memory size is not the measure*; everything the system is told on the way counts. And our sentence "progressively cheaper needs a kept part that keeps growing" holds for surprise per fresh field, not for tries: with two ways and growing V, one bit saves V/B − 1/2 problems, without limit. Amended.
- **Control in `observed.py`:** the weight was 10⁻³⁰, not zero, so passing 6.492 bits is allowed (its own limit is 99.6). Label corrected in the note.

## 3. Pairs and controls (priority 3)
[Code](../../experiments/never/outside_pairs.py), [output](../../results/NEVER/outside_pairs.txt). Own join of the stored rows, 954 machines; all counts of the review match.
|both parts fail on|only the pair|only exits at two places|difference per 100, branches resampled|classes, median|
|---|---|---|---|---|
|not selected, last 3 (167)|10|42|−19.2 [−31.0, −8.5]|35 / 57|
|**not selected, last 4 (96)**|**11**|**20**|**−9.4 [−25.3, 6.4]: undecided**|**54 / 56**|
|hard, last 3 (228)|4|53|−21.5 [−28.3, −14.8]|39 / 77|
|hard, last 4 (228)|10|44|−14.9 [−23.0, −6.7]|60 / 77|

Where the pair is at least as large as its rival the counts are 7 to 4, 4 to 5, 0 to 1 and 0 to 0. **So whether complementary parts beat more of one source at equal size is open, not answered against the owner's idea.** Generating and checking cost was never matched. Earlier verdicts (LIVE2 dropped, the stop rule on the small machines) are unchanged; nothing was rerun.
The requested changes to the outline are accepted and entered in [the outline](../designs/COMPLEMENTARITY_CONFIRMATION.md). Nothing was launched or downloaded.

## 4. Can experience make a new representation discoverable? (priority 4)
### 4a. The proposed map experiment
[Code](../../experiments/maps/first_counts.py), [output](../../results/MAPS/first_counts.txt). Joining corridors was written by us; everything it does is charged, reading the map is not.
|maps 40 × 40|corridor cells|bill per question: plain / from both ends / joined map, from both ends|joining the map|pays back after (median over maps)|
|---|---|---|---|---|
|no loops|80%|2,705 / 2,473 / 738|6,498|3.8 questions|
|few loops|75%|2,566 / 1,583 / 537|6,760|6.7|
|more loops|57%|2,837 / 1,605 / 904|7,833|11 (~~101~~)|
|many loops|25%|3,197 / 1,962 / 1,731|10,388|44 (~~never~~)|

*Corrected after review: in the first version the rival searched from both ends and the joined map only from one.*
- **One question per map: joining lost in all 8,000 cases,** and must: joining the whole map first looks at every cell and every exit, and plain search does no more than that. (Joining along the way was not tested.) The strong rival is search from both ends, not plain search.
- **Blind luck.** Share of blindly drawn rules that keep all distances and remove at least a fifth of the cells:
|language|removing dead ends|joining corridors at cells with two exits|
|---|---|---|
|coarse (30 rules in all)|6 of 30|1 of 30|
|fine (steps and formulas spelled out)|1 in 18|27 of 400,000, about 1 in 15,000|

The world is the same in both rows. **The difficulty of the "invention" is set by the language as much as by the world.** So "blind luck must fail" (requirement 8) can always be met by choosing a finer language, and proves nothing by itself.
*Slip found on the way:* the first version accepted rules that eat nearly the whole map (152 of 155 finds). Some of the finds at cells with three exits are only right because all steps have length 1.

### 4b. Keep the builder, wipe what it built
[Code](../../experiments/maps/builder.py), [runs](../../results/MAPS/builder.txt), [reading](../../results/MAPS/builder_read.txt). *Builder:* how often each word of the fine language is used. *Practice:* 4,000 blind draws on ordinary maps; successes, nearly all "remove dead ends", move the frequencies. *Then every rule is wiped.* *Test:* maps without dead ends, where that kind of rule does nothing.
**First result** (8 fresh seeds): the two-exit corridor rule 160 finds against 28 for a fresh builder, 5.7 times [3.6, 10.2]; in a language without "<" and ">" 13 against 91, .14 times [.07, .21]. ~~So the gain was spelling, not insight.~~ **Too strong, withdrawn after review:** the change of language was not clean, and the builder's own bookkeeping flips the sign as well.

**Taken apart after the review** ([code](../../experiments/maps/builder_grid.py), [output](../../results/MAPS/builder_grid_read.txt); 8 new seeds, 40,000 draws per cell; finds against a fresh builder):
|what is kept from practice|full language|"at most / at least" instead of "< / >" (same base rate)|only "="|
|---|---|---|---|
|*two-exit rule, both spellings:* every word on its own|**2.5** [1.9, 3.6]|**.22** [.09, .38]|**.15** [.05, .26]|
|condition and number as one pair|**.07** [.02, .14]|.04 [.00, .12]|.08 [.02, .14]|
|words of the *condition* only|1.8 [1.4, 2.3]|.07 [.02, .14]|.03 [.00, .09]|
|words of the *actions* only|1.35 [.8, 2.2]|1.5 [1.0, 2.3]|1.4 [1.1, 1.8]|
|*all sound rules:* every word on its own|1.23 [1.00, 1.46]|.24 [.14, .35]|.14 [.08, .19]|
|condition and number as one pair|.10 [.06, .16]|.08 [.03, .14]|.07 [.04, .10]|
|words of the *condition* only|.84 [.67, 1.03]|.10 [.03, .20]|.07 [.04, .10]|
|**words of the *actions* only**|**1.45 [1.07, 1.92]**|**1.41 [1.17, 1.72]**|**1.38 [1.23, 1.60]**|

> **Error found by a second check (24 December, morning), corrected here.** The two-exit rule had been counted only when spelled "exactly 2 exits". On the test maps no cell has fewer than 2, so "fewer than 3" is the same rule. Practice mostly *moved finds from one spelling to the other*. Withdrawn: ~~6.3 times~~ (2.5), ~~conditions help 4.5 times~~ (1.8), ~~2.7 times cheaper with practice charged~~ (about break-even). The 5.7 of the first result has the same fault; that run was not recounted. The 27 of 400,000 in 4a also counts one spelling; with both it is about 1 in 7,400.

- **What was learned about *when* to act** (condition) helps only for one rule in one language, by accident: a dead end can be spelled "fewer than **2** exits", corridors are "exactly **2**", and the builder treats sign and number as independent. Change either and it does harm. Over all sound rules it helps nowhere.
- **What was learned about *what* to do** (actions) helps by about 1.4 in every language tried, over all sound rules. Both kinds of rule end in taking the cell out. Whether that is content or just the shared word "drop" is open.
- **Reading.** Experience came as a bundle: one part that the two kinds of problem share, one part that belongs to the old kind and misleads. The builder kept both. So the useful question is *whether a system can tell which part of its experience to carry over.* That is close to the owner's ideas I-4 and I-5.
- **The bill.** Practice costs 4,000 draws. Until the first two-exit find: 6,900 draws against 7,400 in the full language, about break-even, and a loss in the other two. For all sound rules it never pays here (5,200 to 6,300 for the actions against 1,600 to 3,300 for a fresh start).
- **Limits.** The sizes depend on how many made-up uses each word starts with (reviewer: 20 instead of 5 give 4.1 and .33 where 5 give 4.9 and .08), and the pair builder starts with other numbers than the word builder, so only directions are safe; with "=" only the two are the same builder. One toy, three small test maps shared by all seeds (so the intervals do not cover other maps), one simple builder, one direction, words chosen by the author. The two-exit rule was singled out after the first four seeds. By the four capabilities this reorders a search over programs: at most 2. No evidence for or against the owner's idea.
- **Forecasts.** #51 (all sound rules, practised above fresh) was scored a hit on four seeds, 1.39 [1.08, 1.66]; the repeat, 1.28 [.99, 1.65], meets its own stop condition, so it is not established. #52, #53, #57 yes; **#58 no** (actions alone help the *two-exit* rule in each language: only one interval of three is clearly above 1).

### 4c. What a decisive test needs, and the cheapest next step
Added to the [list of requirements](../designs/CONSTRUCTING_KINDS.md): **(11)** at least two languages *and* two ways of bookkeeping, frozen before training; a gain must hold in each; **(12)** several questions per object, with the break-even number stated first.
**Next step, about a minute per run:** practise on *two* kinds of rule and carry over only what helped in both; test on a third. Rivals: carry over everything; carry over a random half; fresh with the same total number of draws. Fails if keeping the shared part does not beat both keeping everything and the fresh start with practice charged. It needs a third and fourth kind of rule on maps first, so count those before building.

### 4d. Can a system tell which part of its experience to carry over? (MAPS1)
**Not in this test. Carrying over experience did pay for itself, practice included. But keeping the old rules and changing single words in them does at least as well, so nothing beyond capability 1 with editing is shown.** [Design and rules, committed before the run](../preregistrations/MAPS1.md), [figures](../../results/MAPS/carry.txt), [where the bill arises](../../results/MAPS/carry_where.txt), [every life](../../results/MAPS/carry_raw.txt.gz), [check of the arithmetic against real drawing](../../experiments/maps/test_carry.py). *Status: [reviewed by a fresh agent](../reviews/REVIEW_MAPS1.md) with own code and 400 new lives per cell; table confirmed, five sentences corrected below, one conclusion withdrawn.*

Ten kinds of rule in some order; each rule is wiped after it is found; the bill is every draw of the whole life. 200 lives per cell, main cells (random order), ratios of mean bills:
|language, bookkeeping|parts / fresh|parts / whole|parts / edit|
|---|---|---|---|
|"=" (both ways identical)|.34 [.33, .35]|.97 [.95, 1.00]|.88 [.84, .92]|
|full, words|.31 [.30, .32]|1.01 [.98, 1.05]|.86 [.82, .91]|
|full, pair|.33 [.32, .34]|1.03 [1.00, 1.06]|.81 [.76, .85]|
|wide, words|.29 [.28, .30]|1.01 [.98, 1.03]|.90 [.87, .94]|
|wide, pair|.30 [.29, .32]|1.02 [.99, 1.05]|.84 [.80, .88]|

*Whole*: one strength for all of its experience; *parts*: its own strength for each group of words; both chosen by the system from its own finds. *Edit*: keeps the old rules and changes places in them; a whole formula counts as *one* place (a handicap, see 4). The cells share seeds and orders, so they are not five independent repeats.

1. **Experience pays (A, yes).** ~~About 38,500~~ 35,400 to 38,600 draws fresh, 10,400 to 13,300 with *parts* (*whole*: 10,300 to 13,600). Two thirds to four fifths of that bill is the first three kinds, partly because both arms ignore a single find. ~~The later ones become 10 to 30 times cheaper~~: true for the last three kinds; kinds 4 to 10 together 7 to 11 times. ~~Last night nothing was gained because there was only one kind to earn the practice back~~: not supported. One earlier kind already saves 40 to 46% on the next, unless it was dead ends, and dead ends were last night's practice. The wrong kind of practice is likelier; not tested.
2. **Telling the parts apart does not pay (B, no).** By the rule fixed beforehand this method is dropped, not tuned. When the kinds come in blocks with the same goal it is *worse* than one strength (1.10 to 1.19): after three finds with one goal it trusts the operation most strongly in 99% of cases, after three mixed ones in 5 to 8%. In blocks by exits it wins once (.95) and loses twice (1.04, 1.08).
3. **It cannot tell when to carry over nothing.** Control with private word names for each kind, so nothing is shared: *parts* costs 3 to 4 times as much as starting fresh (a typical life 2.2 to 2.9 times). *Whole* costs 2.5 to 4 times on average, but that comes from a few disasters; a typical life is 1.07 to 1.08 times fresh. Half fresh, half *everything* costs only 1.07 there, and 33 to 35% more than *everything* in the main cells. Half fresh, half *whole* would give up only 15 to 19%.
4. ~~**More than edited old rules, in random order (C, yes).**~~ **Withdrawn after review.** "Yes" holds for the registered rival only, and I had built that one weak: to turn a + b into max(a, b) it had to redraw the whole formula, while *parts* learns every word separately. If it may change one word at a time, it beats *parts* in all five cells: parts / word-level edit 1.12 [1.09, 1.16], 1.04 [1.01, 1.08], 1.09 [1.04, 1.13], 1.04 [1.01, 1.07], 1.08 [1.05, 1.11] ([reviewer's figures](../../results/MAPS/review_maps1/readsim.txt), [code](../../experiments/maps/review_maps1/sim.py)). With an equal mix of strengths from the first find on, for both sides, word frequencies are 1.42 to 1.49 times as dear. **Stored rules, edited, explain the whole saving here.** (The coarse rival also won in blocks: "=", by exits, 1.26 [1.23, 1.30].)
5. **The room above is not known.** *Told* is about twice as cheap again, but it sees the answer; even in the control, where nothing can be learned, it halves the bill.

**What this does not show.** Only draws are charged. I made the world: nine of the ten kinds are three numbers of exits times three goals, so later kinds are mostly new *combinations* of parts already seen (12% of cases at kind 3, 86% at kind 8). The word groups are given. So this is reordering a search over a fixed language: capability 2 at most, no new representation, and by point 4 no evidence for more than capability 1 with editing. Every life has the same ten kinds; the intervals cover order and luck only.

**Added after ChatGPT's [follow-up](2026-12-24_FOLLOWUP_CHECK.md):** editing *suffices* for these scores; that does not show what the learner did inside, and dropping this one method does not rule out learning *when* to transfer.

**What follows.** (a) A learner that chooses its trust from two or three finds needs a floor under the damage. A mixture with a fresh start gives one by arithmetic (at most twice the *expected* draws). (b) Every later test needs the word-level editor as its rival ([requirement 13](../designs/CONSTRUCTING_KINDS.md)). (c) This toy is closed: whatever is practised here, stored rules are the simpler explanation. For the north star the open point stays the same: ~~a world in which the language itself cannot say the answer within the size allowed~~ (not enough by itself, [GATES1](../../results/GATES/READING.md)) a world in which experience can teach what to ask.
