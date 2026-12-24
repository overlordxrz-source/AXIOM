# The outside review checked, and its map experiment put to a first test (24 December 2026)
*Asked for by the owner ([message](../directives/2026-12-24_OUTSIDE_REVIEW_HANDOFF.md)). Checks [the review](../external/2026-12-24_limit_review/AXIOM-LIMIT-review.md) with own code; its scripts were read, not used. Exploratory, small worlds, no learner registered. **REVIEWSTATUS***

**In short**
1. **The exact first-success formula holds.** I could not break it. It is a statement about equal ways only: with ways of unequal size, the plan that finds the first solution soonest is *not* the plan that solves most.
2. **"Zero gap on what is observed, yet a growing deficit" is right, but it is a fault of the greedy newcomer,** not of having to find things by oneself. One that first tests the informative candidate loses about 8 solves in 4,000 problems, the greedy one 400.
3. **Our sentence "more of one source does at least as well as the pair, at equal size" is withdrawn.** In the only comparison of similar size it is undecided; in the other three the single source was much larger.
4. **The map experiment cannot show capability 3 as proposed.** With one question per map the new representation never pays, and how hard the "invention" is, is decided by whoever writes the language.
5. **A first small test of "keep the builder, wipe what it built" gave a large gain that turned out to be spelling.** Practice made a new rule 5.7 times easier to find. With one change to the language, the same practice made it 7 times harder. A test of capability 4 therefore needs at least two languages written independently.

## 1. First success (priority 1)
[Code](../../experiments/ladder/outside_check.py), [output](../../results/LADDER/outside_check.txt). The solver there knows nothing of blocks or schedules: it goes through *every set of candidates* and every state of belief, in exact fractions.
|claim of the review|verdict|evidence|
|---|---|---|
|mean first success N/q − (N−1)/2; most solves 1 − S_n + q(n − ΣS_t)|**confirmed** (proof read step by step; computed exactly)|91 of 91 small cases equal, splitting included; a formula changed by a thousandth is caught. 90 ways, 72 of 720 tries: 855.5 and 8.385|
|splitting the budget over ways could help|**no**|the same 91 cases|
|same plan is best for first success and for all solves|**only for equal ways**|unequal sizes: differs in 44 settings. Smallest: 1 and 2 candidates, weights 1 to 3, two problems: 13/16 against 7/8. The review said this case "needs its own argument"; the answer is no|
|with overlap, the most probable candidate first can lose|**confirmed**|25/9 against 21/8. The best plan for a *limited* number of problems is slightly better than b and c in turn (2.270 against 2.285 at four)|
|fresh draw per problem is needed|**confirmed**|same target every time, 2 ways of 2: 2.5 instead of 3.5|
|"the way is known after 11,800 problems" needs a criterion|**accepted**|first find, posterior threshold and error at most δ are different end points|
Not checked: the general bounds for recognition (their proof reads right, nothing computed), the sources cited, budgets above V that are not whole multiples.

## 2. What the information limit says (priority 2)
- **Zero gap, growing deficit: confirmed, scope added.** Worlds (.4, .1, .25, .25) and (.4, .6, 0, 0): always trying the most probable candidate gives the same observations in both, and loses .1 solves per problem on average over the two worlds (.2 in the second). But the best newcomer's deficit grows ever more slowly (.20, .31, .41, .51 after 2, 4, 6, 8 problems), and a simple one that tests first loses 7.5 in 4,000. So *good prediction of what one happens to see* is worthless as a measure of discovery; *choosing what to see* closes the gap.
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
|maps 40 × 40|corridor cells|bill per question: plain / from both ends / joined map|joining the map|pays back after|
|---|---|---|---|---|
|no loops|80%|2,705 / 2,473 / 767|6,498|3.8 questions|
|few loops|75%|2,566 / 1,583 / 758|6,760|8.6|
|more loops|57%|2,837 / 1,605 / 1,534|7,833|101|
|many loops|25%|3,197 / 1,962 / 2,962|10,388|never|
- **One question per map: joining lost in all 8,000 cases,** and must on almost any map: it has to look at every corridor once, plain search looks at each at most once. The strong rival is search from both ends, not plain search.
- **Blind luck.** Share of blindly drawn rules that keep all distances and remove at least a fifth of the cells:
|language|removing dead ends|joining corridors at cells with two exits|
|---|---|---|
|coarse (30 rules in all)|5 of 30|1 of 30|
|fine (steps and formulas spelled out)|1 in 18|27 of 400,000, about 1 in 15,000|

The world is the same in both rows. **The difficulty of the "invention" is set by the language, not by the world.** This holds for any world, so "blind luck must fail" (requirement 8) can always be met by choosing a finer language, and proves nothing by itself.
*Slip found on the way:* the first version accepted rules that eat nearly the whole map (152 of 155 finds). Some of the finds at cells with three exits are only right because all steps have length 1.

### 4b. Keep the builder, wipe what it built
[Code](../../experiments/maps/builder.py), [runs](../../results/MAPS/builder.txt), [reading](../../results/MAPS/builder_read.txt). *Builder:* how often each word of the fine language is used. *Practice:* 4,000 blind draws on ordinary maps; successes, nearly all "remove dead ends", move the frequencies. *Then every rule is wiped.* *Test:* maps without dead ends, where that kind of rule does nothing. Eight fresh seeds, 60,000 draws per arm and seed.
|finds against a fresh builder|full language|language without "<" and ">"|
|---|---|---|
|**two-exit corridor rule, practised**|**160 : 28 = 5.7 [3.6, 10.2]**|**13 : 91 = .14 [.07, .21]**|
|same, frequencies moved by luck only|18 : 28 = .64 [.31, 1.18]|66 : 91 = .73 [.59, .88]|
|same, told (trained on the right rule)|1,441 : 28 = 51|2,053 : 91 = 23|
|any sound rule, practised|181 : 141 = 1.28 [.99, 1.65]|30 : 263 = .11 [.07, .16]|

- **Why.** In the full language a dead end can be spelled "fewer than **2** exits". Practice made the word 2 common, and corridors are "exactly **2** exits". Take that spelling away and practice teaches the word 1 instead, which leads away from corridors.
- **What it means.** Counted naively, the left column passes the reviewer's fifth step: builder kept, products wiped, a different rule found sooner, equal draws. It is still not insight. It is a bias that happens to point the right way.
- **What it does not mean.** One toy, one very simple builder (word frequencies), one direction. It does not show that experience can only help through spelling, and it is no evidence against the owner's idea. By the four capabilities this builder only reorders a search over programs, so at most 2.
- The two-exit rule was singled out after the first four seeds; the eight seeds and forecasts #52, #53 were fixed before the repeat.

### 4c. What a decisive test needs, and the cheapest next step
Added to the [list of requirements](../designs/CONSTRUCTING_KINDS.md): **(11)** at least two languages, written independently and frozen before training, and the gain must hold in each; **(12)** several questions per object, with the break-even number stated first.
**Next step, minutes, no learner to design:** the same swap with a builder that keeps *pieces* (whole sub-rules that worked) instead of word frequencies, in both languages, practice charged. If its gain also changes sign with the spelling, then what is carried over is bound to notation, and the owner's question becomes: *can a system find the notation in which its own experience transfers?* That is a sharper form of capability 4, and testable here.
