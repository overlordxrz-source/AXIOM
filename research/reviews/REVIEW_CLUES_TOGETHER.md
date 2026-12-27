# Independent review of CLUES_TOGETHER (A), DO_LINKS_PAY (B) and BY_PARTS, "Worked out" (C) (27 December 2026)
Reviewer: a fresh agent that produced none of this. Version read: commit 4a994d9b (the author changed the time in the title of A while I worked, nothing else). Own programs and outputs: `results/JOINT_review/` (`thm.py`, `shelf.py`, `bill.py`, `rest.py`, `last.py`, each with its `.txt`). No web: **the sources in A, section 5, were not checked (NOT RUN).** The .65 to .69 of THREE1 was not checked either.

## Verdicts
- **A: established with caveats.** Theorem 1 is proved, the examples and the jump are right. **The opening sentence is not established: both halves have counterexamples** (points 1d, 3c). In section 3 the printed formula is not the one that was tested, and 3(a), the marginal-worth sentence and the "only if" about chains are wrong as worded.
- **B: established with caveats.** All seven ratios in the log and their ranges recount exactly. Missing: wrong answers, the price as HOLE1 registered it, the range once reading is charged, and that notes by shared words save as much.
- **C: established with caveats.** The formula is right. Statement 1 needs "all sorts equally likely".

## A, section 1
**1a. Theorem 1: PASS (proved).** Before the true answer is met, checks only say "no", so an order is fixed in advance. For any order each pair pays p_i c_j or p_j c_i; sorting by p/c gives every pair its minimum at once; ties pay the same either way. Two answers are parted by a set of clues exactly if one of the clues parts them, so the worth is the weight of a union of pairs. Own test with real-valued chances and prices: 4,668 pairs of clues, 0 surpluses, 0 wrong formula values.
**It holds further than claimed (computed, not proved):** clues with a price, bought at any moment between checks, best play: 60,000 random games (3 to 5 answers, two-valued clues, equal check prices), no surplus.

**1b. Wording "when other clues are already known": PARTIAL.** True on average over what the other clues may say. False once their content has been seen: chances .01, .01, .98; clue B parts {1} from {2, 3}. B is worth .02 checks; after another clue has said "1 or 2" it is worth .5.
**The example mixes the two senses: FAIL as worded.** With the worth as defined, one clue brings 2 checks to 1.33, not 1.5 (1.5 is the price after hearing "1 or 2"). The first clue saves .67, the second .33, not "each half a check".
The count "up to 5 answers" is right for pairs; the 45,604 triples go up to 4 answers only.

**1c. The free last check: PASS, and it can be made stronger.** The bound holds for *any* prices: the surplus is at most sum p_i c_i, the mean price of checking the true answer. Proof: let G be what the free last check saves; G of a group is the largest over x of p_x c_x less the price of moving x to the end, and that price only falls in a smaller group. So G never falls when clues are added, surplus <= G(both) - G(one) <= sum p_i c_i. **.85 is only what the draw happened to hit:** chances (e, e, 1-3e, e) with two crossing clues give 1 - 5e, so .95 at e = .01. One whole check is approached and not reached.

**1d. "Company never helps": FAIL as a general sentence.** It needs all of: clues never wrong, one must go on until the answer is found, tries not limited. Counterexamples with clues about the *answer only*:
|what is changed|nothing|one clue|both|
|---|---|---|---|
|one may decline: 100 equal answers, reward 20 checks, clues halve|0|0|**+7**|
|only one try, 4 equal answers|.25 right|.50|**1.00** (.25 + .25 < .75)|
|clues right in 7 of 10, errors independent, chances .8 and .2|1.200 checks|1.200|**1.174**|

In the first and third each clue alone is worth *exactly nothing* and two are worth something. That is the case Astra asked about, and there is no hidden quantity in it. Several checks at once (rounds of 2 or 3): no surplus found. Questions that may halve the answers: surplus just under one question (.999), again only from certainty without a last check.

**1e. Greedy: PARTIAL.** The 63% holds for a fixed *number* of clues with equal prices, chosen before their content is read, and it is 63% of the *saving*. With unequal prices "always the best next one" has no such guarantee.

## A, section 2
**2a. Examples: PASS** (3.5, 3.5, 3.5, 1; and 2.25).
**2b. "No score can order the notes better than lot": PARTIAL.** Right for scores computed from what one note says about the answer, and only if *every* note ranked says nothing alone. If useless notes say a little, such a score is *worse* than lot.
**2c. "Is this note right?" worth nothing: FAIL in the plain reading.** It holds if a wrong note names an answer by lot (and so is sometimes true). If "wrong" means that its answer is false, the note alone needs 2.5 checks and with the clue 2.0. Say "is the note reliable?".
**2d. A hinge is *enough*, not shown to be *needed*: FAIL for "real teamwork needs clues about something in between"** (1d, table).

## A, section 3
**3a. The formula: PARTIAL.** Own derivation, with L = e m^2/N wrong pairs per answer: the chance that another answer is tried before the true one is P(L) = 1 - integral over t from 0 to 1 of exp(-2Lt)(1 + L(1-t)) dt; checks saved h(N-1)(1/2 - P). Whole games agree within 2 standard errors in 17 of 18 settings, in the last one within 2.4.
**The printed formula is not the one compared with the draws.** The program uses N(1 - exp(-e m^2/N)) where the text has e m^2. "Agrees within the error in all such cases" is false for the printed one:
|setting (e m^2/N)|printed|program|mine|games|
|---|---|---|---|---|
|T 100, e .01, m 100 (.10)|429.5|431.9|432.2|432.5 +- .4|
|N 400, T 60, e .05, m 60 (.45)|84.2|101.7|106.0|106.2 +- .6|
|N 300, T 25, e 1, m 17 (.96)|**-1.4**|22.5|27.5|26.6 +- .7|
|N 2000, T 40, e 1, m 40 (.80)|136|385|443|440 +- 9|

It is good up to about e m^2 = N/10. Also, most rows of the author's log have an error of 4 checks around gains of 0 to 5 and hardly test anything.

**3b. (a) "joining stops paying when m^2 comes near N": FAIL.** With as many wrong pairs as answers and the right pair there, 43% of the most possible is still saved in an order by lot, 52% with the answers named most often first; at 10 pairs an answer 5% and 18%. The note's own figure (241 checks instead of 500) says the same. It is a slow fading, not a stop.
**3c. "Worth searching only if one can see what that something is": FAIL.** Nothing visible (e = 1), N 1000, T 30, look .1, join .01, 30 notes of each sort: gain 222 +- 5 checks of 500 in plain games, 258 by my formula if all pairs are joined first. With T 100 about 11. Visibility widens the window; it is not a condition.
**3d. (b) The border: PASS if joins cost next to nothing** (first paying m: 21 against 20; 37 against 36). With joins it is 4lT^2/(vN - 2jeT^2): 13 instead of 8 at j .03, e .5, T 100; no shelf pays at j .05, e 1, T 100, look .5, where the note says 20.
**"Above it each further one is worth more than the one before": FAIL without an upper end.** True only up to about e m^2 = N/6 by the printed formula (N/4 by mine). At e = 1, N 1000, T 100: growing up to 15 notes, each further one harmful from 38.
**3e. (c) The window: PARTIAL.** It exists. The example "a loss at every size" sits on the edge and depends on the way of playing: read the first pile whole, open the second one note at a time and stop when found: **+1.9 +- .1 at 93 notes** (games). Tiny, but not a loss.
**3f. (d): PASS.**
**3g. Rivals.** "No shelf" is a fair base line. Better ways to use the *same* shelf that the gain formula leaves out: stop looking when found; answers named by most pairs first (better from about half a pair an answer on, if joins are cheap); reading only part of the shelf when e is large. All of them make the shelf look better, not worse.
**3h. Chains: formula PASS, conclusion FAIL.** The sum and the border 1 are right for *paths*. But a shelf of m notes a step has at most m different last notes: e m = 5, k = 8, m = 200: 487,000 wrong paths, **198** different ends. The explosion bites only if the answer depends on the whole path. So "only if" is wrong; a third way out is to keep the notes reached instead of the paths. "Small at any length" means at most em/(1-em): 9 at .9, 99 at .99.

## A, section 4: PASS, two caveats
Own code: jump at c = 5.411, .103 before, .9956 after; constant 1 - sqrt(e)/2 = .17564 (tangent at x = 1/2, c = 2).
- **Near the jump single worlds differ.** 200,000 things: at 5.5 notes 25 of 30 worlds jumped (the note's 4 of 4 were ordinary luck), at 5.4 10, at 5.3 none, at 5.6 all.
- **Worth of a note: PARTIAL.** Right for 5% known (things made known by one more note: .003 at 1, .20 at 5.4, .004 at 5.5). *Not general:* with 15% known it is .04 at 1 note, 1.4 before the jump and still .4 to .6 right after. It is the worth of an *average* note: one whose two premises are known and whose conclusion is not is worth at least 1 in any shelf, and that can be seen.

## A, section 6
- **"A finder at .9 is a hinge with ten values ... threefold": FAIL.** .9 is the chance to put the right one before a wrong one. Then a tenth of the wrong pairs stand ahead of the right one; behind a visible hinge of U values it is 1/(2U). So .9 is **five** values, stretch 2.2 (.86: 3.6 values; .92: 6.2).
- "One by one, best next" as the *best* way: not shown (greedy is a guarantee, not an optimum). "Collect first, join by hinge": not compared with other ways.
- "Same single-clue values, different best ways": PASS (a hinge pair against two empty clues). "Before the Ding": PASS, worded with care.

## B
**6a. Ratios and ranges: PASS.** From the raw answers: .682, .808, .880, .965, lot .774, untrue .650, near .475; ranges drawn again over 12 kinds as printed, within .01. The kind is the right unit (registered as such). With only 12 kinds, drawing again gives ranges that are too narrow; leaving out one kind at a time with t on 11: **inner against again [.48, .97]**, against own links [.63, 1.03], lot against again [.58, 1.04]. Against *again*, *inner*, *words*, *near* and *near without the true one* stay below 1; *lot* and *own links* do not, nor does *inner* against any rival with notes or links.
**6b. With reading: PASS for "about .8"** (.78 by letters/4, .80 by HOLE1's own count), but **the range then reaches 1: [.54, 1.00], or [.55, 1.11]**. At HOLE1's registered price (a fifth of the namer's reading) it is .70 [.48, .90], or [.49, 1.00]. The note names neither.
**6c. Missing from the bill or the text.**
1. **Wrong answers:** *inner* 5, *lot* 7, *words* 7, *own* 7, *again* 9 of 77. They are paid for but not named. They speak for the notes, not against them.
2. **Where the saving comes from:** a case costs 9% less, the rest (about three quarters) is more solved cases, 44 against 33, a difference that HOLE1's registered question 2 left **NOT SETTLED** (+.14 [-.04, +.32]).
3. **Notes by shared words against asking again: .71 [.55, .83]**, as good as the inner step and with a narrower range. The strongest rival of the hidden space is left out of the conclusion, which names only lot.
4. Coding is charged at one mean price a rule (by length of program: .69, no change); coder's reading, two void calls (11,322 tokens) and the failed first list (.71 with it) are out.

**6d. Section 1: PASS** (151 of 228, place 2.21, 1,782 to 1,556, 12.7%). "Fits" is not "solved" (148 were right).
**6e. Section 3: PARTIAL.** 53 and 27 of 100 are right. 1,200 and 600 rest on six programs a case; with the *measured* 11,249 it is 1,116 and 557. 800 and 370 are right.

## C
**Formula: PASS** (own code, and draws with quite another law of scores of the same pairwise quality).
1. **"A shelf without a finder ... is worth nothing": PARTIAL.** Exactly true if all sorts are equally likely. If they are not and the shelf mirrors that, *counting notes* is enough: chances like 1/i, K 100, 100 notes, no finder: 24.8 checks instead of 50.5.
2. **PARTIAL.** Against the list, the finder's quality is needed, but so is a full shelf: at .92 with K 100, 10 topics give 50.2 (own log), 400 give 10.4. And looking is free here; charged, a blind finder makes the shelf a loss.
3. **PASS.**

## Sentences to change
|where|says|repair|
|---|---|---|
|A, opening|company never makes a clue worth more; real teamwork needs clues about something in between; worth searching only if one can see what|"If clues about the answer are never wrong and one must check until the answer is found, a clue is on average never worth more in company. Clues about something in between can break this; so can clues that may be wrong, a limit on tries, or the right to give up. Seeing what the clues are about makes the search pay for far larger shelves; small ones can pay without it."|
|A1, title and theorem|company never helps; when other clues are already known|add "on average over what the other clues may say"|
|A1, example|2, 1.5, 1; each saves half a check|"2, 1.33, 1: the first saves .67, the second .33"|
|A1, checked|triples up to 5 answers|"pairs up to 5, triples up to 4 answers"|
|A1, surplus|with equal prices ... largest found .85|"with any prices at most the mean price of checking the true answer; comes as near to one check as one likes"|
|A1, consequence|one may take clues one by one|"for a fixed number of equally dear clues, greedy choice reaches at least 63% of the best saving"|
|A2.1|if a note alone says nothing|"if every note ranked says nothing alone, no score made from what it says about the answer ..."|
|A2.2|is this note right?|"is this note reliable? (a wrong note names an answer by lot)"|
|A3, formula|e m^2; agrees in all such cases|print N(1 - exp(-e m^2/N)) in place of e m^2 in the first term (still low near N: 22.5 against 26.6), or say "up to about e m^2 = N/10"|
|A3(a)|joining stops paying near N|"the saving fades: about half is left at m^2 = N, a twentieth to a fifth at 10 N"|
|A3(b)|m = 4lT^2/(vN); each further one worth more|"4lT^2/(vN - 2jeT^2); growing only up to about e m^2 = N/6"|
|A3(c)|a loss at every size|"a loss or next to nothing (at best +2 of 500 if one stops looking when found)"|
|A3, chains|only if|"... or if it is enough to keep the notes reached instead of the paths"|
|A4|99.6% at 5.5; almost nothing after it|"in most worlds (25 of 30)"; "an average note; with 5% known at the start"|
|A6|ten values, threefold|"five values, 2.2-fold"|
|A6, VC|which way is best|"a good way", unless shown to be best|
|B2|about a third less|"about 30% less at the registered price, about 20% less with all reading charged, and then the range reaches 1; three quarters of it rests on more solved cases, which HOLE1 left unsettled"|
|B2|notes by lot save nearly as much|add "notes found by shared words save as much (.71 [.55, .83])" and the wrong answers 5, 7, 7, 7, 9|
|B3|1,200 and 600|"about 1,100 and 560"|
|C1|worth nothing|add "if all sorts are equally likely"|
|C2|not where the gain comes from|"against trying the list, the gain needs both a finder that sees the part and a shelf that holds it"|

**For a layperson:** If hints are always true and you must keep trying until you find the answer, two hints are on average never worth more together than apart; but as soon as hints can be wrong, tries are limited or you may give up, two hints that are useless alone can be useful together, and whether the notes in our experiment really saved work is still open once reading them is paid for.
