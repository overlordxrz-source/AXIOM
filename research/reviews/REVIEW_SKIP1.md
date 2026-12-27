# Review of SKIP1, SKIP_REASONS and HINT_WORTH (27 December 2026)
Independent reviewer, no shared context, no web, no `research/directives/`. Own scripts and outputs: `results/SKIP1_review/` (names in brackets below). Nothing else was changed.

|subject|verdict|
|---|---|
|**A** SKIP1|**established with caveats.** The label NO JOB FOR A RECOGNISER was read as registered and holds. "A cheap habit comes so close" is not what was measured|
|**B** SKIP_REASONS|**established with caveats.** Four statements, their proofs and the cheap test hold. The ceiling holds under more assumptions than are listed, and does not explain X1, X1c, E001|
|**C** HINT_WORTH|**points 2 and 3 with the number table: established** (here for every r). **Point 1: too wide. Point 4, first sentence: not established, wrong for r = 3. "Judge" row of the last table: wrong when a failed check costs something**|

## A. SKIP1
|point|verdict|evidence|
|---|---|---|
|A1 registered before the run|PASS|Text and `score.py` in 9089c20f; only the sizes in `bill.py` changed in 9b9a826f (six seconds later), to those of the text; `score.py` unchanged since. Run times (348 to 502 s) fit the file times|
|A2 are the logs true|PASS|All puzzles with 12 things rebuilt from their seeds and compared with the list of all 4,096 settings: 37,848 questions, 0 disagreements in follows, seen by following, by probing, by sums (`a_logs.txt`). 805 puzzles of all sizes replayed with the original program (the dearest at 192 things left out): 805 the same (`a_replay.txt`)|
|A3 main table|PASS|Own scoring from the text gives every number of the table (`a_score.txt`)|
|A4 label|PASS|Largest blind/build 1.024, largest blind/look 1.048, both under 1.10|
|A5 the *build* chooser as registered|PARTIAL, harmless|Text: "which of the four operations keep it" (10 different sets occur). Program: four coarse sorts. With the registered key blind/build is 1.001, 1.011, 1.015, 1.020, 1.016. Same label|
|A6 is a job hidden between the prices|PASS|12 further prices from 2 to 60,000: blind/build at most 1.052 (price 5), blind/look at most 1.059 (price 7) (`a_prices.txt`)|
|A7 is a job hidden by averaging over sizes and densities|PASS with a caveat|Mean per size: at most 1.050 (12 things, price 10). But at price 10,000 it grows with size: 1.002, 1.007, 1.036; single corners reach 1.12 at the registered prices and 1.20 at price 5 (192 things). Nothing is shown beyond 192 things|
|A8 averaging over kinds|PARTIAL|The blind chooser's dearest kind pays 1.42, 1.28, 1.40, 1.33 at prices 10 to 10,000; at price 10, 29 of 78 kinds pay more than 1.10. Not reported|
|A9 the intervals|PARTIAL|Swapping yes and no everywhere gives the same puzzle by lot, so there are 44 different kinds, not 78. Drawn that way, blind/build is [0.990, 1.054] at price 10 and [0.998, 1.042] at 1,000. blind/look at 100 and 1,000 includes 1 even in the author's own log|
|A10 the all-knowing solver as yardstick|PARTIAL|It follows conditions either for the whole puzzle or not at all, and pays for all of it. It does not know "which question is worth a thought" for following. Against a floor of one look per skip (perhaps not reachable) it pays 2.1 to 2.5 times at price 10 and 1.4 to 1.7 times at 100. That room was not examined; a way tailored to the build could sit there|
|A11 the list of ways|PARTIAL|Two tailored ways of SKIP_REASONS are missing (table of pairs for *majority*; assuming only one of the two values for *smaller* and *larger*). Finding hidden equations in the rule is free, and that way costs nothing where there are none: a part of the recognition is already inside the list|
|A12 capped searches|PASS, one wrong number|104 capped, harmless for the bills. But searches begun are **174,780**, not "about 80,000"|
|A13 unit of cost|PASS|Recognising is free for the choosers, which favours the recogniser, so NO JOB is the safer for it. Choosing where to branch is not charged|
|A14 "a cheap habit comes so close"|**FAIL**|The fixed habit in the author's own `score_more.txt` (ask; follow; probe) pays **1.20** at price 10,000, dearest kind **8.14**, 10 of 78 kinds above 1.10. This is not in the result. What comes close is a table by size, density and price, learnt on the other kinds, which uses *complete search* in 625 of 1,170 cells at 10,000 and equations in 163. With only asking, following and probing to choose from, blind pays 1.203|
|A15 "recognising has nothing left to earn"|**FAIL as worded**|True for the build in four sorts and for the number of combinations. Knowing the best listed way *for the exact rule* (chosen on the same puzzles, so flattering) brings 1.108 down to 1.006 at price 10|
|A16 the exception|PASS, narrower|The "2 of 78 kinds" are 000 011 101 110 and its mirror image: **one** rule, odd or even. Its build chooser learnt on the twin, so it knew the rule, not only the sort|
|A17 reason given for the missed forecast|PARTIAL|Unlimited following explains 14 at price 1. It does not explain 7.36 at 10,000 (following 4,065 of a bill of 69,435): there *budget* spends a full question on equations **before** a cheap search, one after the other. The ceiling argument needs them side by side. "Never above 3" fails at four of the five prices|

## B. SKIP_REASONS
|point|verdict|evidence|
|---|---|---|
|B1 four statements|PASS|Own code, all 255 and all 65,535 sets: 0 disagreements; "none of them" and "none of the patterns" agree too. Constant things, empty reasons and sets with one setting are included and make no trouble (`b.txt`)|
|B2 proofs|PASS|*Majority, smaller, larger:* a shortest clause that contains q = v, with the rest as known answers, is a shortest reason, and the other way round; the known answers can occur, or the clause would not be shortest. *Sum of three:* K is the same for all answers because a skip depends only on what was asked, so all 2^D answers occur; one thing taken away changes g always or never; so g is a sum. Correct. Sharper: for *smaller* the first half alone ("a yes follows from yeses alone") is already "if and only if"; the second half alone is not (11,972 exceptions with four things)|
|B3 cheap test, proof|PASS|*Smaller:* the smallest values left form an allowed combination in every condition. *Majority:* the three cases (both places fixed, one, none) each give an allowed pair, and allowed pairs are enough. Both correct|
|B4 cheap test, the 56 others|PASS|Own search: a miss for 56 of 56, each checked against the list of all settings. The 198: 64,518 skips, none missed|
|B5 "following single conditions, during the asking" for *smaller* and *larger*|**FAIL as worded**|For *smaller*, following alone sees every yes (16,734 of 16,734) but not every no (2,965 of 27,654 unseen). A no needs the opposite to be assumed first|
|B6 the ceiling|PASS under assumptions, PARTIAL as stated|The arithmetic is right, and m + 1 is reached. Needed and not said: ways run side by side, can be stopped and resumed without loss. The third limit ("one-off work per puzzle not shared between puzzles") hides the case that matters, one-off work shared between the *questions* of one puzzle, as for sums and for the table of pairs. If unfinished work is thrown away the ratio is unbounded (example: 200 against a claimed 2). If it is kept, the ceiling seems to hold again (my short argument: charge each question's (m + 1)·c to the c of progress made on the one-off work; not reviewed)|
|B7 "a reason for what X1, X1c and E001 showed"|**FAIL**|The ceiling bounds the *loss* from not recognising, by 7 for six ways. It does not say that trying wins. X1c tested the opposite case (no cheap check), and by its own review detecting paid in a middle range of the price of an error|
|B8 known results, one search|NOT RUN|No web. The equivalence with "almost affine" follows from the proof. It belongs to the *second* line of the table, not the third|

## C. HINT_WORTH
|point|verdict|evidence|
|---|---|---|
|C1 "a finder that can err is worth nothing" if every answer must be right|PARTIAL|Right if it can call a stranger a partner (f above 0). A finder that only *misses* partners (f = 0, h below 1) also errs and is worth p·h·r - t at any price of an error|
|C2 border e(L - r) < r, nothing in between|PASS, for every r|Own exact solver (written from the text, arithmetic mod a prime), r = 2 and 3: 0 of 64 cases differ (`c_exact.txt`). For every r: a plan that answers rightly with a partner either shows a stranger (then at least 3r + 2, and 4r + 2 with a stranger, by the reviewed table) or does not (then at least 2r + 2, and wrong with a stranger). A plan that is wrong with a partner costs more, since L is above 4r + 2|
|C3 earning, number table|PASS|All nine numbers right. Exact best use of the finder's word equals the formula in 330 of 330 cases, r = 2 and 3, **read as: never less than -t** (a hint not worth trusting is ignored)|
|C4 "half partners push the border down further"|**FAIL**|Largest share of false pairs at which trusting is still best, L = 50. r = 2: strangers .042, either half .040, all three kinds .060. **r = 3: .064, .080, .096: up, not down.** Only a *known* half pushes it down (.020 and .040), because checking is cheaper there. The two examples show nothing: with strangers alone the decision is the same at 3 and at 10 in 100|
|C5 "then 3r + 1 readings are certain"|PARTIAL|Only if strangers are excluded and the finder never names the wrong half. Otherwise 3r + 2|
|C6 row *sieve*|PASS|Counted pair by pair: agrees (`c_bill.txt`). Needs s above k as well, and must also beat checking nothing|
|C7 row *judge*|**FAIL when k' is above 0**|A trusted stranger also saves the failed check. Right: p·h·k - (1 - p)·f·(damage - k') - t, damage counted against having no link. Example p = .1, h = 1, f = .1, k = 1, k' = 10, damage 10.5: note -.85, counted +.05. In the family of the note k' = 0, so points 2 and 3 are untouched|
|C8 (a) ".8 is a good sieve and useless as a judge, in the same world"|**FAIL as worded**|Nowhere shown. In the note's own family a sieve earns nothing (failed checks are free), and at r = 3, L = 20, p = .8 such a judge earns +1.36 per pair|
|C9 (b) "the pattern already seen in X1, X1c and SHELF1"|PARTIAL|X1c: see B7. SHELF1 not checked|
|C10 (c) "naming the shared part is worth more than a higher score"|**FAIL**|No comparison was made. A perfect score gives 2r + 2, naming the half 3r + 1 at best|

## Sentences that say more than was shown
|where|sentence|repaired|
|---|---|---|
|A, result|"7,894 puzzles, 78 kinds"|7,794 puzzles of 78 kinds, and 100 of the kind that forbids nothing|
|A|"pays 1 to 11% more than one that knows in advance which question is worth a thought"|on average, at the five prices, pays 1 to 11% more than one that knows in advance for which *open* questions probing, search or equations pay; both pay for following in full. Single kinds pay up to 42% more|
|A|"Both effects are real and too small to matter"|both are below the registered 10%; whether they differ from nothing is clear only at some prices (build: 10,000; look: 10 and 10,000)|
|A|"So dear thinking is mostly in vain, whatever the kind"|mostly in vain for all sorts, least for the odd/even rule, where 33 to 39% of the open questions can be skipped|
|A|"Seeing the build is worth a quarter of the bill there"|for one rule (odd/even, and its mirror image) it is worth 20 to 24% of the bill at prices from 100 up, 9% at 10, nothing at 1|
|A|"104 searches of about 80,000"|104 of about 175,000|
|A|"Reason: in my budget way following itself was never limited"|add: and equations were paid before search instead of side by side, which gives the 7.36 at price 10,000|
|A, also commit cf9e781a|"with a short list of known ways a cheap habit comes so close that recognising has nothing left to earn"|with these seven ways, in puzzles by lot up to 192 things, a choice by size, density and price, learnt from other rules, comes within 11% on average, and knowing the sort of build or the number of combinations improves it by less than 5%. One fixed cheap habit does *not* do it when a question is very dear (20% on average, 8 times for the worst kind)|
|B, table|*smaller*: "following single conditions, during the asking"|assume the opposite, then follow single conditions; for a yes following alone is enough (*larger*: for a no)|
|B|"the hidden build of a puzzle ... is the same thing as the shape of the reasons"|for these four builds, and for the set of all settings of the puzzle (not for its rule), being kept is equivalent to a shape of the reasons|
|B|"the third line is the statement that almost affine ..."|the second line (sum of three)|
|B|"It never pays more than m + 1 times"|add: if the ways run side by side, can be paused without loss, and work on one question does not help another (or unfinished work is kept)|
|B|"This is a reason ... for what X1, X1c and E001 showed"|it limits what recognising could have saved there to a factor; it does not explain why trying won. Take X1c out|
|B|"hardly any of this room is there (at most 2.4% for the build)"|add: on average; for the odd/even rule up to a quarter|
|C1|"a finder that can err is worth nothing here"|a finder that can call a stranger a partner is worth nothing here; one that only misses partners is worth p·h·r - t|
|C3|the formula|add: if it is below -t the hint is ignored and costs t|
|C4|"they push the border down further, because nothing in the cheap plan shows them"|withdraw. In its place: if either half may be shared, checking is dearer, and trusting stays best up to a *larger* share of false pairs from r = 3 on; if it is known which half, up to a smaller one|
|C4|"then 3r + 1 readings are certain"|if strangers are excluded and the named half is certain; with strangers 3r + 2|
|C, table|judge: "(1 - p)·f·(damage)"|(1 - p)·f·(damage - k')|
|C (a)|"can be a good sieve and is useless as a judge, in the same world"|can be useful as a sieve and useless as a judge, or the reverse, depending on p, k' and the damage|
|C (c)|"naming the shared part is worth more than a higher score"|naming the shared part saves r readings (r - 1 if strangers are possible) compared with only knowing that some half may be shared; it was not compared with a better score|

**For a layperson:** In puzzles made by lot, a solver that looks only at how big the puzzle is and how dear a question is does nearly as well as one that also knows what sort of rule is behind it, but this says nothing yet about real puzzles, and one lazy habit for everything can still be very expensive.
