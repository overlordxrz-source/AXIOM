# Review: price maps (BORDERS), ways of searching (WIPE 4), laws of one operation (WIPE 6)
*Independent reviewer, 25 December 2026. Programs and outputs: [results/BORDERS/review/](../../results/BORDERS/review/). Labels: proved, recomputed (their figure), measured (mine), read, assumed.*

|claim|verdict|numbers|rule followed|conclusion|
|---|---|---|---|---|
|(a) price maps: 28%, .9%|**PASS**, wording to change|pass|pass|the stop is safer than stated|
|(b) 3 kinds in 50 settings|**PARTIAL**|pass|pass|"no learner in this language" stands; the 3 says little about how many ways exist|
|(c) N = 10, or 33|**PARTIAL**|pass|pass|stop stands; "33", "10 to 33" and "small tables" are wrong as worded|

No output is older than the commit that fixed its rule (read: file times).

## (a) Price maps
- **Recomputed:** output replays exactly. My own program (each region cut out as a polygon) gives 28.4% for three winners, .86% for six.
- **Proved:** three winners allow only 4 shapes. The borders meet in one inner point (2 shapes) or do not (2 shapes). Two tables from the same source therefore agree in at least 1/4 of pairs, whatever the spread or correlation. (Ties and zero costs excluded.)
- **Measured, eight cost models:** six winners .5% to 3.3%, five winners 2.5% to 12.6%. The highest come from strict trade-offs, where a saving in one resource is paid in the others. So "about six" is well chosen, but .9% belongs to one model. (Two extreme models dropped: my program is not exact enough there.)
- **Is renaming resources right?** Doubtful: work is work in both problems. With fixed names there are 13 shapes, so at least 7.7% (proved); measured 9% to 19%. The stop holds either way. Five winners would then do (.5% to 2.5%).
- **Gaps:** "same map exactly" was never tested. "Our made world has three winners" counts winners across problem sizes when only work is priced. No file computes that world's map over three prices.

## (b) Ways of searching
- **Recomputed:** all 50 listings read again: 28, 14, 8. One rerun is identical. `ways_read.txt` has no committed program.
- **The gate was out of reach.** Up to size 16 the language holds 14 families (23 if table order and stored letter count). In five setups only **5** families solve both practice worlds, even at ten times the price of all pairs. Two of these are the pair table plus a useless extra table. Split by order and letter that is at most 12. The floor was 20.
- **Are strategies for one form removed by construction? Yes, three times:** both worlds must be solved; the family rule erases the keys; size 16 is exactly the size of search from both ends.
- **Measured, same form in both worlds, size 17:** with 100 functions and 4 questions a strategy written for `g(f(x),y)` wins (.099 against .111). With 30 and 4 such a strategy beats trying all pairs (.85); up to size 16 nothing does. New texts, same family. For `f(g(x,y))` nothing new wins.
- **Measured:** without the word PROBLEM, eight forms give eight groups of strategies, each solving only its own form. The author's rule calls them one family. So the family count is **not** an upper bound for "neither solves the other's problems".
- **For the author:** at 100/4 the general strategy is only 12% dearer for `g(f(x),y)` and not dearer for `f(g(x,y))`. Knowing the form buys little there.
- **Forms hardly varied (recomputed):** world 1 is `g(x,y)` in all 50, world 2 one of six forms with one `f` added.
- So "3" is a finding about sizes, for one kind of problem. All 14 both-ends winners with last-entry tables miss questions in some new worlds.

## (c) Laws of one operation
- **Recomputed**, own program: U = N = 10, remainder 2,232, no contradiction. The registered program agrees.
- **The flaw is real:** the merge rule joins 23 files named after different laws.
- **33 is mislabelled.** Hand-made proofs kept apart give **30**. 33 also splits `Confluence1` to `4`, which the rule meant to merge.
- **The 332 missing pairs are mirror images** (operation read backwards) of refuted pairs, all of them. Added, they settle all 22,028,942 pairs, and N becomes **8** (28 with hand-made proofs apart). So they do not matter for the stop.
- **"Small tables" are not small.** Of 941 tables in `All4x4Tables`, 330 have more than 4 places, the largest 197. FinitePoly and FinSearch, counted as ways, use 2 to 5 places. With "small" meaning at most 4, 5 or 8 places in any folder, N is 7 to 9. The stop holds.
- **Finite or infinite:** 3 of 10 ways are marked finite: FinitePoly, FinSearch, LinearOps (sizes not in the file). "Not marked" alone does not prove that infinite tables are needed. But with mirror images 820 pairs have no finite refutation in the file, and the [project's paper](https://arxiv.org/html/2512.07087v2) reports 820 or 822 pairs that hold in all finite tables (read through a page reader). So the pairs only the other 7 ways refute need infinite tables. **A system that builds and tests finite tables can use 3 of the 10 ways** (3 of 33 unmerged). How the larger tables were found is not recorded.

## Sentences to change (mark beside the old text)
|where|now|replace by|
|---|---|---|
|BORDERS 2|"agreement in shape is no evidence there"|"agreement is weak evidence there: it can raise the odds at most about 3.6 times"|
|BORDERS 2|"our made world has three winners"|"our made world has three winners across problem sizes when only work is priced; its map over three prices was not computed"|
|BORDERS 2|"other spreads were not tried"|"three winners: at least 25% for any spread (proved in review); six: .5% to 3.3% over eight cost models. 'Same map exactly' was not tested"|
|WIPE 4|"This is an upper bound for the stricter rule…"|"This is no upper bound for the stricter rule: one family can hold strategies that each solve only one form"|
|WIPE 4|"The form of the problem varies only between the two practice worlds"|"World 1 is always g(x,y); world 2 adds one f"|
|WIPE 4, result|"3 families, stop"|"3 families, stop. The gate was out of reach: only 5 families solve both worlds at all in the setups checked"|
|WIPE 6|"332 missing, cause not looked up"|"332 missing: mirror images, which the program does not add; with them N = 8"|
|WIPE 6|"Small tables refute…"|"The folders counted as small, with tables of up to 197 places, refute…"|
|WIPE 6|"N = 33. The truth lies somewhere from 10 to 33"|"N = 30 with hand-made proofs apart, 33 with no merging. The number of methods is unknown and may lie outside 10 to 33: files can share a method, a folder can hold several"|
|WIPE 6|"so a way once found is hardly used again"|"(per file: median 4 pairs; whether a method is reused cannot be seen)"|
|ROADMAP 8, ASTRA_START_HERE 28|"worthless", "would mean nothing"|"weak evidence (at least 25% by chance)"|
|ROADMAP 12, HANDOFF 15, ASTRA_START_HERE 23|"33 without merging", "33 if hand-made proofs are not merged"|"30 with hand-made proofs apart; only 3 ways use finite tables"|

**Not checked:** other seeds; sizes above 17; the project's proofs; the paper's figure in its own text. **Slip of mine:** for some minutes two of my programs ran at once; the limit was one.
