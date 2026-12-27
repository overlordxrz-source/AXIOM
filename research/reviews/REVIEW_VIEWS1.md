# Review of USEFUL_VIEWS and VIEWS1 (fresh reviewer, 27 December 2026, 20:19 to 20:34)
**Reviewed:** [USEFUL_VIEWS](../foundations/H1/USEFUL_VIEWS.md), [VIEWS1](../preregistrations/VIEWS1.md), `experiments/views/`, `results/VIEWS1/`. **Scratch, programs and outputs:** `results/VIEWS1_review/`. Not read: `research/directives/`, `IDEAS-LEDGER.md`. No other agent, no network. Verdict at the end.

## A. Replay: PASS
- Byte-identical with the author's seeds: `width` (4,3,31,90%) and (5,1,17,80%), seed 5; `views` 31 symbols (seed 1), 53 (seed 2), 101 (seed 3), 42 cells in all, among them every row of the bill; h = 2, 70%, seed 7; `big` (4,3,61,30%), (5,1,31,80%), (5,3,61,30%), seed 11.
- `bill.py` gives `bill.txt` exactly. `read_big.py` gives `big.txt` except the row (5,3,30%), whose last cell was still growing (46 worlds when I looked: exponent .99).
- Numbers in the notes against the outputs: all I checked agree (section 1; both tables; the six border exponents; .92/.91/.65, -.98/-.94/-.70/-.73, .85/.80; 42 rows, one paid). **One slip:** VIEWS1 says "one cell of 32 off by more than .05"; the output has **64** cells with 200 symbols (one of 64 with 4,000 tries).
- Own seeds (77, 78): same picture as the author's for the author's own quantities.

## B1. The bill: FAIL as "whole bill"
1. **The view's own arithmetic is not charged.** `viewsearch` calls `score` for every new place: three sums of three products each. The bill has only the looks of that search and the finder's sums (`views.c`, `n++` is the only counter; `bill.py`, `cost("voted")`). The registration promised "looks and sums ... added one to one". I counted the scored places in the author's own worlds (`viewsX.c`, `bill2.txt`), at 3 (each sum of products as one) and 9 (each product, the unit in which the finder is billed: 3 for a rescaling, 51 for an inversion):

|exceptions, symbols|both ends, author's|bill, author's|+3 a place|+9 a place|
|---|---|---|---|---|
|1 of 12 operations, 31|2,335|497|1,151|2,454|
|1 of 12 operations, 53|5,321|712|1,841|4,089|
|none, 101|37,503|1,560|4,378|10,009|
|30%, 101|3,044|949|2,915|6,834|
|50%, 101|1,961|960|2,960|6,951|

   By the finder's own unit "497 against 2,335" becomes 2,454 against 2,335: no gain. This is a constant factor (about 3.4 or 8 a look), so it moves the size from which the view pays, not the exponents.
2. Told free to the view and not to the rivals: mixing by plain sums and the number of parts (the author says so). The goal is known in full to all ways: fair. The vote's thresholds (2 votes, a lead of 2, 3 to 48 probes) were fixed in the program before the run: fair. Sorting and counting votes is free: small.
3. In the rival's favour: one backward look returns all places that lead there. That is generous.
4. A world without a view from the vote is charged probes, sums and the rival: correct.

## B2. A stronger rival: found; where the author's lead was 2 or more it shrinks to 1.1 to 2.9, and it survives only as long as the view's sums are free
**Both ends, but the next open place is taken by lot instead of oldest first.** It knows nothing of parts, sums or groups. Oldest-first runs into the same places again and again, because steps of different parts can be exchanged; that is a weakness of the queue, not of searching without a view. In the author's own worlds (same seeds; geometric means; `bill2.txt`):

|exceptions, symbols|both ends, author's|**both ends by lot**|bill, author's|lead said|**lead left**|with +3 a place|
|---|---|---|---|---|---|---|
|none, 31 / 53 / 101|2,086 / 10,024 / 37,503|**601 / 1,702 / 3,557**|476 / 855 / 1,560|2.7 / 4.1 / 6.4|**1.3 / 2.0 / 2.3**|.58 / .76 / .81|
|1 of 12 operations, 31 / 53|2,335 / 5,321|**618 / 1,189**|497 / 712|4.7 / 7.5|**1.2 / 1.7**|.54 / .65|
|3 of 12, 31 / 53|1,010 / 2,653|**493 / 1,085**|449 / 634|2.3 / 4.2|**1.1 / 1.7**|.47 / .64|
|10%, 31 / 53 / 101|776 / 1,794 / 5,531|**542 / 916 / 3,492**|427 / 669 / 1,202|1.8 / 2.7 / 3.4|**1.3 / 1.4 / 2.9**|.57 / .52 / .97|
|30%, 31 / 53 / 101|445 / 1,052 / 3,044|**349 / 881 / 1,702**|409 / 521 / 949|1.1 / 2.0 / 3.2|**.85 / 1.7 / 1.8**|.38 / .65 / .58|
|50%, 53 / 101|898 / 1,961|**700 / 1,937**|558 / 960|1.6 / 2.0|**1.3 / 2.0**|.48 / .65|

- In looks plus finder the view still leads at 53 and 101 symbols wherever the author says so, except 6 of 12 operations at 53 (1.5 said, .87 left) and the lock open a tenth (1.1 said, .96 left). **With its arithmetic charged at 3 a place it leads in none of the 42 rows.**
- Own seed (77; 200, 100 and 40 worlds, `rivals*.txt`): 1 of 12 at 101 symbols, not run by the author: 15,662 (oldest first), 2,862 (by lot), 1,276 (bill).
- Other rivals tried: both ends preferring *shown* symbols that agree (31 symbols, clean: 774), newest first (1,155), true groups given free with exchanged orders skipped (1,251), novelty (2,089). By lot is the best or near it. The view, too, gains by taking places by lot within a class (clean 53: 605 to 472), so with both improved the lead is 1,449 against 715 (clean, 53) and 3,445 against 1,135 (clean, 101), 3,255 against 1,186 (1 of 12, 101), again with the view's arithmetic free (`fair.txt`).
- In large worlds the rival by lot is only 1 to 3 times better than the author's (`law.txt`, `law2.txt`, `law3.txt`), with the same exponents, so the *growth* of the lead there (last column of the table in section 2) is not touched.

**The view used from both ends** (forwards by parts right, backwards likewise near the goal, in turn) changes the picture more than any rival:

|view given|one-ended|**view from both ends**|both ends without it|
|---|---|---|---|
|3 parts, 80%, 101 symbols (k = 2 > 1.5)|3,854|**651**|1,883|
|3 parts, 90%, 53 symbols|2,369|**354**|632|
|4 parts, 3 ops, 90%, 121 symbols (k = 2 = g/2)|24,850|**2,427**|25,573|
|5 parts, 1 op, 80%, 121 symbols (k = 3 > 2.5)|430,980|**19,347**|259,765|

At 80% and 101 symbols even the author's bill with this search (1,202) is below the best rival I have (1,499). **So "in large worlds a view beats searching from both ends exactly if k(e) < g/2" is true at most of the one-ended search.** The natural guess is about s^(k/2) at the end, which is below s^(g/2) whenever k < g.

## B3. How the goal is drawn: PASS for the exponents, with one consequence for the theorem
Cell (4,3,90%), 150 worlds a size, seed 91, 31 / 61 / 121 symbols, geometric means (`goal.txt`):
|goal|one-ended view|exponent|both ends|exponent|
|---|---|---|---|---|
|end of a 2,000-step walk (big.c)|1,685 / 7,572 / 27,195|2.04|1,684 / 6,225 / 22,228|1.89|
|reachable place by lot (width.c, views.c)|2,253 / 7,212 / 30,810|1.92|1,591 / 6,296 / 24,414|2.01|

Two sizes of (5,1,80%) with 40 worlds agree within their large noise (`law.txt`, `law3.txt`). Other cells were not compared at more than one size.

A goal at the end of a walk is one with more ways leading to it. That does not change exponents beyond the noise, but the theorem is about a goal fixed beforehand, see B8.

## B4. The law k(e): PARTIAL
*The argument* (branching of usable steps) is sound as a heuristic for worlds with h of 2 or more. It leaves out: how close mu is to 1, the number of ways to choose the k parts, and the length of ways.
Own cells (`bigR.c`, the author's step rule; one-ended search by the given view; geometric means and medians; seeds 77 to 79, 30 to 100 worlds a size, `law*.txt`):
|g, h, e|foretold k|exponent of the one-ended view (medians; means)|symbols|agrees?|view from both ends|
|---|---|---|---|---|---|
|author's cells, my seed 77: 4,3,90%|2|1.97; 2.02|61 to 241|yes|1.23|
|5,1,80%|3|3.11; 3.20 (3 of 40 cut off)|31 to 121|yes|1.81|
|5,2,90%|2|2.16; 1.89|61 to 241|yes|1.26|
|5,3,30%|1|1.05; 1.06|61 to 241|yes|1.14|
|5,3,90%|2|1.82; 1.99|61 to 241|yes|1.33|
|**new:** 8,4,100%, second part by lot at each place|2|1.97; 1.90|9 to 61|**yes**|1.47|
|**new:** 8,4,100%, each operation always the same second part|2|2.05; 1.96|9 to 61|**yes**|1.37|
|**new:** 8,2,100%|3|2.90; 2.72|9 to 91|**yes**|1.93|
|**new:** 6,1,50%|2|1.86; 1.84|31 to 241|**yes**|1.20|
|**new:** 6,2,95%|3|2.05; 2.22|13 to 181|**no**|about 1.7|
|**new:** 3,1,0% (no exceptions)|2|2.19; 2.16, but 2.7; 2.6 from 241 to 961|31 to 961|**no in large worlds**|2.23|

- The uncounted claim ("every operation always moves two parts: k about the root of g/h") **holds where I tried it** (8 parts, 4 and 2 operations). With 8, 4 and 27 symbols the view needs 13,880 looks, both ends 2,171,115 (medians, 12 worlds).
- **(6,2,95%)**: mu is .96 with two parts open, a hair under the stair. Up to 181 symbols the cost still grows like two parts. So the stairs are not sharp: near mu = 1 the "large world" begins beyond anything counted. The formula has no warning of this.
- **(3,1,0%)**: a perfect view with one operation a part. Here nothing branches; ways are long (about s steps), oldest-first looks through a whole cube of them, and the exponent climbs towards 3. The formula counts branching and forgets the length of ways. For h = 1 with few exceptions it should not be used.
- "About s^k looks" hides factors: with 8 parts there are 28 pairs to be open.
- The author's own test: by medians all six cells come out as foretold; the 95% ranges leave the neighbour open in three rows (5,1: to 3.68; 5,2: from 1.21; 5,3,90%: from 1.40). My seed supports the same reading, so together it is reasonably firm.

## B5. "At most twice the cheaper of the two, plus what finding cost": PASS in looks, with three words to add
Alternating look by look the bound is right, and a false view cannot give a false answer. Missing: (1) it is counted in **looks**; a look by the view also costs 3 to 9 products, so the alternation must be by cost, not by looks; (2) with L candidate views it is L + 1 times, not twice; (3) finding should be put into the alternation as well: then the cost is at most twice the smaller of (rival) and (finding + view), and "plus what finding cost" is only paid when the view wins. "Wins a power of s" should be "can win".

## B6. "Finding does not grow with the world": PASS for symbols, FAIL as a general sentence
Own program of the same vote (`find.py`, `find.txt`, 40 worlds a cell). It agrees with the author at 3 parts x 4 operations (36, 36, 44, 103, 378 looks at 0, 30, 50, 70, 90%).
|parts x operations a part|no exceptions|50%|70%|90%|
|---|---|---|---|---|
|3 x 4|36|44|103|378|
|6 x 4|72|99|169|799|
|12 x 4|144|234|439|1,512|
|24 x 4|288|461|1,037|2,592|
|12 x 12|432|432|464|1,447|
|5 x 1|15|73|146|**right in 10%**|
|12 x 1|38|230|410|**right in 3%**|
(31 symbols; 101 the same within noise.) Looks do not grow with symbols; they grow **in proportion to the number of operations**, about 3 to 30 an operation. That is still tiny against s^g. But with one operation a part and 90% the vote fails at its limit of 48 probes; the sums (g products a rescaling, g squared for a change of view) grow faster than the looks.

## B7. "No general connection shown": right verdict, wrong reason
- The rule fixed beforehand asks for a number **measured beforehand**. Visible progress is known only after solving. So: no connection may be claimed. Fair.
- But the notes give as reason that **"locks tear them apart". The counts do not show that.** Visible progress goes with the saving equally well with and without locks (.85 and .88 with 31 symbols, .80 and .80 with 53). What locks break are the two numbers to be had beforehand (.92 to .65, -.98 to -.70). In lock worlds progress is not "high where the view saves nothing": it is at the low end of the range (.72 to .79; range .72 to .87) and the hidden view does save there (1.1 to 3.9). The pair quoted for the wide spread of savings (.2 and 2.8 at .74) are 90% and 50% exceptions, no locks. With the better rival the correlations are .89 and .77.
- Too harsh, then, on visible progress; about right as a decision. The saving also depends on the rival and the size of the world, which no number read off the view alone can know.

## B8. The theorem: PASS with two conditions to be written in
- **Proof.** Right. I checked each step: one clean predecessor by each operation for any rearrangement; (k-1)(s-1) others with chance e/((g-1)(s-1)); together mu whatever the tables; events at different (operation, place) pairs independent, so the mean number of repetition-free ways of n steps is **at most** mu^n (not "there are mu^n": ways that repeat a place drop out); every place that reaches the goal has such a way. The bound follows. Random tables are not even needed, only the independence of the exceptions.
- **Missing condition 1:** the goal must be fixed **independently of the world**. In all counted worlds it is not (a reachable place by lot, or the end of a 2,000-step walk). For such goals the bound is passed (own count, `basinR.txt`, 2,000 worlds; 600 at 101 symbols):

|g, h, e, k; symbols|bound|goal fixed beforehand|goal at the end of a walk|
|---|---|---|---|
|5, 1, 80%, 1; 31|1.25|1.24 ± .01|**1.29 ± .01**|
|5, 1, 80%, 2; 101|5.00|4.41 ± .27|5.72 ± .42|
|8, 1, 90%, 2; 101|1.84|1.79 ± .06|**2.01 ± .07**|

  It stays bounded for k < g (a factor of at most about g/(g - k), my sketch, not checked further), so the message holds, the number does not.
- **Missing condition 2:** it speaks of **one fixed** set K. That is said at the end, but "a view fails for good below its stair" is drawn before. If the open set may change (at most k parts wrong, any parts), I count 343 (11 symbols), 393 (31) and 47 (101) places instead of 4.4 for (5, 1, 80%, k = 2), and 382, 137, 23 instead of 1.8 for (8, 1, 90%, 2). It falls with the size, so the conclusion seems right in the limit; and it is a better reason for the failures in small worlds than "chains that die out are still long enough".
- `basin.py` counts what it says (goal by lot beforehand, fixed set, control above mu = 1). It has no error bars; 5.17 is above the bound of 5.00 and is explained by "± about .25", which is in no output. My own program gives 4.41 ± .27.

## C. Sentences that say more than was shown
|where|as written|wording I would accept|
|---|---|---|
|USEFUL_VIEWS, words|both ends: "the strongest rival that knows no view"|"a common rival that knows no view; taking open places by lot makes it 1 to 10 times cheaper"|
|section 1|"Whole bill, finding included: **497 against 2,335** ... and 712 against 5,321"|"Looks and the finder's sums: 497, against 2,335 for both ends oldest first and 618 for both ends by lot (53 symbols: 712 against 5,321 and 1,189). The sums that turn each new place into the view are not in it; at three a place the bill is 1,151 and 1,841, more than the rival by lot."|
|section 2|"with 4 operations a part a view may be wrong at three quarters of all places and still split the question completely"|"below three quarters one part at a time has a chance; the share of questions split completely is S^(2g): counted 19% at 60% exceptions and 0.5% at 70% (`onego_4000.txt`, 3 parts, 200 symbols)"|
|section 2|"In large worlds a view beats searching from both ends exactly if k(e) < g/2"|"The one-ended search by a given view should overtake both ends for large s if k(e) < g/2 (argument, counted in six cells and in the reviewer's). Used from both ends the view also won where k is g/2 or more."|
|section 2|"So below its stair a view fails for good"|"below its stair a search that keeps one fixed set of k parts open fails for good; with k + 1 open the view goes on working"|
|section 2, theorem|"the mean number of places from which the goal can be reached inside K is at most 1/(1 - mu)"|add: "for a goal fixed independently of the world"; in the proof "on average at most mu^n repetition-free ways"|
|section 2|"All three foretold signs came: the exponent lies nearer to k than to any other whole number in every row"|add: "by the medians; the 95% ranges of rows 3, 4 and 6 reach past the half-way mark (3.68; 1.21; 1.40)". The author's word "only just" stands for the fourth only|
|section 3|"It does not grow with the world"|"It does not grow with the number of symbols (31 to 101). It grows in proportion to the number of operations, and with one operation a part and 90% exceptions the vote fails"|
|section 3|"for each view on a low enough stair there is a size of question from which on finding it pays"|"... from which on it should pay, if the vote finds it and the sort of view is known"; with the view's sums charged that size lies above 101 symbols in every kind counted|
|section 3|"A vote over pairs ... hardly ever paid (once in 42 rows)"|"never against the rival by lot"|
|section 4|"The cost is at most twice the cheaper of the two"; "wins a power of s"|"in looks, with one candidate view"; "can win"|
|section 4|"Practice on easy questions then says nothing about hard ones"|"says less" (-.70 and -.73 are not nothing)|
|section 5, VC|"The best way changes from 'by the view' to 'from both ends' where k crosses g/2"|"of the two ways compared"; the view from both ends is better than either near and past that point|
|section 5|"locks tear them apart"|strike; locks tear the *beforehand* numbers from the saving, not visible progress|
|section 6|"searching with the view from both ends at once was not tried and may be cheaper still"|honest; now tried: at k of 2 or 3 it is 3 to 22 times cheaper in the largest worlds I ran|
|VIEWS1, table of bills|"above 1 the view pays although it had to be found"|"above 1 ... in looks and finder's sums, against both ends oldest first"|
|VIEWS1, #528|"one cell of 32"|"one cell of 64"|

## Overall verdict: ESTABLISHED WITH CAVEATS (what stands), one headline NOT ESTABLISHED
**Stands** (in made-up worlds of this sort):
1. A vote of changes finds a view with exceptions where the old finder failed: 36 to 400 looks at 12 operations, independent of the number of symbols; not when every operation always moves the same two parts.
2. The staircase k(e) as a rule for the exponent of the **one-ended** search by a given view, for h of 2 or more and mu not close to 1: all six of the author's cells (five repeated with my seed), four of six new ones, among them the "every operation moves two parts" case.
3. The theorem, for a fixed open set and a goal fixed independently of the world.
4. The bet of section 4, in looks.

**Stands only with the caveat written in:** the lead over the best rival (against both ends by lot it is 1.1 to 2.9 where it was said to be 2 to 7.5, in looks plus the finder's sums); "finding does not grow" (symbols only); the size of basins used in the counted worlds.

**Not established:**
1. "Whole bill, 497 against 2,335". The rival is weak and the bill leaves out the view's own arithmetic. With it (3 or 9 a place) finding and using the view does not pay in any of the 42 counted rows. By the exponents it must pay in larger worlds; nobody has counted where, with the finder and all sums in the bill.
2. "Beats both ends exactly if k < g/2" for views in general. The same view used from both ends wins past that point.
3. "Locks tear useful view and visible progress apart".

**What I did not do:** worlds with other mixing than plain sums; the finder inside large worlds with 5 or more parts and a full bill; a proof of the second half of the law; the question of novelty (no network).
**Files:** `results/VIEWS1_review/`: `viewsX.c`, `bill2.py`, `bill2.txt` (author's worlds, new rival, sums); `viewsR.c`, `rivals.txt`, `rivals101.txt`, `rivals_lock.txt`, `fair.txt`; `bigR.c`, `law.txt`, `law2.txt`, `law3.txt`, `law4.txt`, `law_e0.txt`, `goal.txt`; `basinR.c`, `basinR.txt`; `find.py`, `find.txt`. My runs were each under 5 minutes and 1 GB; `law.txt` was stopped by me after 6 of 21 cells to order the rest differently (continued in `law3.txt`).

# VIEWS2 and the corrected note (addition by the same reviewer, 27 December 2026, 20:48 to 20:56)
I am no longer a fresh eye here: VIEWS2 uses the rival I proposed. Files: `results/VIEWS1_review/be2.c`, `y_*.txt`, `be_read.py`, `be_price.py`, `be_ci.py`, `be_own241.txt`, `q6.sh` (outputs `be_read.txt`, `be_ci.txt`, `be_price.txt`). At 479 symbols I stopped 50% of places after about 20 worlds and did not run 70%; not cited.

## V1. The program: PASS
- Recompiled `breakeven.c`, seed 11: ten cells (five kinds, 53 and 101 symbols, 200 worlds) and "no exceptions, 479" byte-identical. Inverse check 0 wrong of 4,000 a cell. All 4,500 author lines say "ok 5". `read_breakeven.py` gives `read.txt` exactly.
- Read line by line: the backward look returns all places that lead there and only those; "by lot" draws evenly from the open places of the best class; a look is one operation at one place, on both sides; every new place on either side is scored once. Not scored: the goal itself (3 sums, nothing).
- **My own program at 241 symbols, 30%** (`bigR`, other hash, other seed, 200 worlds; geometric means): both ends by lot 7,049 (author 6,465 [5,872, 7,118]), oldest first 9,294 (9,244), one-ended view oldest first 1,626 (1,511), view from both ends, oldest first 1,471 (by lot 1,321). Agrees.

## V2. The bill and the rival: PARTIAL. A cheaper rival moves the break-even size
**Still a rival's weakness:** by lot, all 12 operations are tried at each place drawn; without exceptions half of those looks lead to known places. **A walk from both ends** (one operation by lot at the newest place, then on from there; step back when all are tried; no knowledge of any view) avoids that. In the author's own worlds:

|exceptions|symbols|both ends by lot|**walk**|lead said (+3)|**lead against the walk [95%]**|
|---|---|---|---|---|---|
|none|101 / 241 / 479 / 967|3,282 / 12,300 / 30,337 / 87,820|**1,557 / 6,062 / 15,349 / 46,518**|.91 / 1.31 / 1.66 / 1.76|**.43 / .64 [.56, .75] / .84 [.71, .98] / .93 [.78, 1.11]**|
|1 of 12 operations|101 / 241 / 479 / 967|3,324 / 10,784 / 26,624 / 78,365|**1,711 / 5,301 / 16,175 / 50,639**|.91 / 1.21 / 1.28 / 1.78|**.47 / .59 [.52, .68] / .78 [.67, .91] / 1.15 [.95, 1.41]**|
|30% of places|101 / 241|1,933 / 6,465|1,563 / 5,902|.82 / 1.20|.67 / 1.10 [.97, 1.24]|
|50% of places|101 / 241|1,600 / 6,023|1,563 / 5,582|.78 / 1.22|.76 / 1.13 [1.00, 1.26]|
|70% of places|101 / 241|1,626 / 6,330|1,554 / 5,966|.63 / 1.07|.60 / 1.03 [.92, 1.15]|

- **So "between 101 and 241 symbols in all five kinds" does not stand.** Against the walk the break-even of the registered bill is 967 for one odd operation, **beyond 967 without exceptions**, still 241 for exceptions at 30 to 70% of places, there at the edge of chance.
- The walk is near the floor for searches that use no structure: two sets of places drawn blindly out of s^3 meet after about 1.5 s^1.5 looks (geometric mean: 1,521 at 101, 5,607 at 241, 15,711 at 479, 45,064 at 967). Without exceptions no blind rival can be much better, so this time I do not expect the next surprise from that side. A rival that uses exchangeable groups is not blind; not tried here.
- **The view is not at its best either.** The vote also tells which operation moves which part. Trying the operations of parts still wrong first costs nothing extra. Same worlds, better of one-ended and from both ends: without exceptions 356, 1,017, 2,393 looks instead of 911, 2,458, 4,834 (101, 241, 479). *Best rival against this better view* (from both ends, +3), five kinds in the order of the table: 101 symbols .68, .77, 1.00, 1.03, .75; 241 symbols 1.02, 1.14, 1.78, 1.67, 1.32; 479 symbols, first two 1.37, 1.45. With both sides improved the break-even is about 100 to 240 symbols again. That is a coincidence of two corrections, found by me afterwards, not a confirmation; it needs its own registration.
- **Charged unfairly to the view:** 9 a place. Once the direction of an operation is known, a clean step is turned into the view by one rescaling and a check (3 products, the finder's own unit); all nine are needed only for exceptions. So the "9" column is an upper bound.
- **Not charged:** the finder's failures (none in 30 worlds at 101 symbols, 1 of 40 at 53 with 70%), its sorting; comparing with the goal; the sort of view. The first three are small. Fair to both: the backward look at price 1.

## V3. The rule: PASS as registered; the sentence on prices: PASS, better with numbers
- Main way, bill, rival and the break-even size are applied as written before the run; five of five are above 1 at 967. With the walk as rival one of five falls below (.93); three kinds I did not run at 967 with the walk, but at 241 it hardly differs from the rival by lot there. So "at least 4 of 5" most likely still holds and the claim need not be withdrawn, but its size does.
- "Depends on the price of a look against the price of a thought" follows from the bill itself. From the geometric means, a look must cost at least this many sums for the author's bill to pay against the best of the rivals: 53 symbols 2.6 to 12.7 (by kind), 101 symbols 1.4 to 4.2, 241 symbols .8 to 2.2.
- "The view saves looks early (from 53 symbols on in every kind)": against the walk .96, .92, 1.40, 1.15, .96 at 53. **From 101 symbols on** in every kind (1.4 to 2.3).

## V4. The corrected USEFUL_VIEWS: nearly; these sentences still say too much
|where|as written|wording I would accept|
|---|---|---|
|section 1|"From what size on it does pay: 241 symbols, not 101"|"Against both ends by lot from 241 symbols on; against a walk from both ends from 241 only with exceptions at 30 to 70% of places, from 967 with one odd operation, not up to 967 without exceptions."|
|section 2|"**Exceptions also help the rival:** they are short cuts, so the goal comes nearer and searching from both ends falls from 2,086 to 359 looks at 50%"|**Strike.** The fall belongs to the oldest-first queue. By lot it is 601 to 327 (31 symbols), for the walk 607 to 574 (53), 1,557 to 1,563 (101), 6,062 to 5,582 (241): next to nothing. Exceptions spare a poor rival its repeated places. "A view can stop paying while it still works" stays true, because the view gets dearer.|
|section 2|"where the rival needs fewer than about 350 looks nothing pays, because finding alone costs about 200"|"with all sums charged nothing paid where the best rival needed fewer than about 5,000 looks"|
|section 2, theorem|"5.17 ± about .25"|give the output for the ± or use the reviewer's 4.41 ± .27|
|section 2|"counted by the reviewer with 8 parts, holds"|"held in the three 8-part cells counted (4 and 2 operations a part)"|
|section 3|"it lies between 101 and 241 symbols in all five kinds tried (... in looks alone at 53 or below)"|as for section 1; "in looks alone at 101 or below"|
|section 4|"(Proof: ... when the other has used as many looks.)"|"... has cost as much", now that turns go by cost|
|section 4|"**Both fail with locks**"|"both are weaker with locks" (with the better rival .79/.70 and -.63/-.62, `bill2.txt`); .92, .98 and the others are measured against the weak rival: say so|
|section 5, VC|"here yes, and by a number, k against g/2"|"between these two ways, yes, in built worlds. Which way is cheapest of all is not known: the best known rival changed twice today, and the view from both ends won on both sides of g/2."|
|section 5, VC|"better still near that point"|"near and beyond it" (k = 3 > 2.5: 19,347 against 259,765)|
|VIEWS2|"Break-even size: between 101 and 241 symbols ... in all five"|add: "against both ends by lot; not against a walk"|
The rest of the corrections were taken in as proposed. The struck headline, the theorem's new condition, the list of failures of the law and the struck "locks tear them apart" are right.

## Verdict on VIEWS2: ESTABLISHED WITH CAVEATS
The counts are right and the rule was kept. Established: against both ends by lot, with one sum a part, a found view pays from 241 symbols on in these worlds, and in large enough worlds a view saves looks by a growing factor. **Not established: the break-even size as a property of the view.** It moves by a factor of 4 and more in symbols with the rival's queue and again with the view's. The honest sentence is: "the exponents (about 1 against 1.5) say that it pays in the end; where depends on the engineering of both sides, in our tries somewhere between 100 and more than 1,000 symbols."
