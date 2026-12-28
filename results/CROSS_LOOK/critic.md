# Critic on NATURAL and "theory"
*28 December 2026. Exploratory; programs and outputs in `critic/`.*

**Build neither first.** NATURAL's own "do not run" is right, for stronger reasons than it gives. "Theory" arrived as `null`: nothing to judge.

## NATURAL
**Replay: exact.** All 108 cases and the reading came out identical. Own method: I rewrote all 27 conditions and listed every subset of 10 things; in 324 instances no condition, optimum or width was wrong. My own neighbour code also gives .72. The numbers are sound; three readings are not.

**Wrong or unsupported steps**
1. *"At 14 yes: .38, .34, .23"* and *"the sign flips"*. Both come from having three draws per case. "Right in 90%" then means three out of three, which best first often reaches by luck. With 12 fresh draws, 30 of 108 winners change.

|outside the theorem cases|structure|most frequent|small run|best first wins|
|---|---|---|---|---|
|14 things, 3 draws (theirs)|.31|.28|.49|21 of 88|
|14 things, 12 fresh draws|.64|.64|.60|4 of 88|
|20 things, 12 draws (theirs and 6 fresh)|.78|.70|.52|4 of 87|

 Structure minus small run at 14 is then +.03 [-.11, +.18], so there is no flip. Structure minus most frequent is .00 [-.11, +.12] at 14 and +.08 [-.03, +.22] at 20. Only two methods win at least a fifth of these cases (table, cutting off); the project's own note asks for three.

2. *"Readable? Yes."* The bar was structure dealt at random (.41), which is worse than always guessing "table" (.57). At 14 their own data fail even that bar (.40; 95% of random deals lie below .42), unreported. With 12 draws it passes, but without theorem cases it only equals the constant guess.

3. *"Measuring 1,385 ... solving one full case 1,722."* 1,385 is the bill for one small example, but each forecast averages up to six. As used, the median is 8,310 for measuring and 17,174 for the small run. For one instance outside the theorem cases, structure costs 4.4 times the winner, always using the table 1.7 times, and the three exact methods side by side 3.2 times. Measuring pays back only after 5 to 10 instances of one case.

**Could it have come out either way?** Mostly not.
- *Look against structure: fixed.* The program says "Methods never see the field": trap 1. I wiped the field from the 15 problems made of pairwise clashes, keeping only who clashes with whom at price 1: 58 of 60 winners stayed.
- *Exchange: fixed* where it always holds (Rado, Edmonds).
- *Width: nearly fixed.* It counts the table's own rows at the middle cut.
- *Width is not a property of the problem.* It depends on the listing order, which was chosen by hand. Shuffling that too changed 8 of 60 winners.
- *Open:* only whether table or cutting off wins, and whether size 10 foretells size 20.

**Already answered by**
- Best first: Rado, Edmonds; for partial exchange, worst-case bounds by Jenkyns and by [Korte and Hausmann](https://web.vu.lt/mif/s.jukna/EC_Book_2nd/Korte-Hausmann.pdf).
- Width: [boolean-width](https://www-npa.lip6.fr/~buixuan/files/BTV_boolw.pdf) (Bui-Xuan, Telle, Vatshelle) counts the situations across a cut and bounds the table's cost for clash problems.
- Small run: [landmarking](https://ml.cms.waikato.ac.nz/publications/2000/landmarking_icml2000.pdf) (2000).

 (Search summaries and memory; papers not read.)

**Cheapest change that would make it decisive.** Do not add 80 problems. Keep the 15 clash problems, where what the table must remember is the same one line for all, so the only hidden structure left is the *order*. Hide the hand-made order. Let a program learn how to find a good order in some fields, freeze it, and use it in a field left out. Score the total bill, finding included, over 1, 10 and 100 instances, with at least 12 draws. Rivals: random order, a standard ordering rule from the literature, the three exact methods side by side.
- **For:** the learned order beats all three in the left-out fields at 10 instances.
- **Against:** the standard rule does as well.

My odds for "for": .07 (a guess).

## Which first?
Neither. NATURAL at 80 problems would mostly re-measure two known facts. First check the order test on paper against published ordering rules; build it only if a gap remains. None of this counts against VC itself: the test could not reach it.
