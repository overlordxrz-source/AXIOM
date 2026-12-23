# What makes a remembered proof worth its place? And can the learner notice when memory hurts?
*23 December 2026, written after OWN4's outcome at bundle 64 was read. **Exploratory:** same problems, same engine outcomes. Forecasts written before the run.*

OWN4: a learner's own memory was no better than none, while a memory of *all* provable theorems was far better. The two differ in size and in *kind*: own memory holds only what the learner could already reach.
**Guess to test.** A proof that was in reach of resemblance alone teaches little: next time resemblance finds it again. The value sits in proofs that were *not* in reach.
|arm (orders S, C, L; bundle 64)|remembers|
|---|---|
|within|provable theorems that resemblance alone reaches|
|beyond|provable theorems that it does *not* reach (supplied by a teacher)|
|the larger of the two is thinned at random to the size of the smaller, so that both hold about the same number| |
|effort|own memory, but for *remembering* the learner may practise with a bundle of 256; its score still counts bundle 64 only|

**Noticing.** Per problem choose between "none" and "links" by outcomes on earlier scored problems: (a) both outcomes known each time (costs double), (b) only the outcome of the arm chosen is known, the other is tried on every tenth problem.

**Forecasts.** beyond closes more than within, in both fields .7 · effort beats none in sequences .45, in maps .55 · rule (a) comes within 2% of the better arm in both fields .8, rule (b) .6 · either rule beats *both* arms by 2% in either field .15

## Added after reading the first run (02:32 GMT), before the next
The arm "effort" practised with 256 places and was scored on 64, against "none" with 64 throughout. That is not an equal budget. **Fair rival:** everybody gets 256 (and 128) places on every problem, for remembering and for the score.
Forecasts: own links beat none at 256 in both fields .5, at 128 in both .3. If they do not at 256, "effort" only shows that practice paid for by somebody else is useful.

# OWN6: can the learner find out by itself how much of its memory to use?
*23 December, ~02:35 GMT, written before the run. Exploratory: the same problems a third time.*
Read so far: with fixed equal shares, own memory hurts at small budgets and helps at large ones, and which it is differs by field. Trying both ways on each problem does notice it, but costs twice as much.
**Idea.** When a proof has been found, the learner can *calculate*, without another try, which other mixtures of its orders would have contained the facts it used. So one paid try informs about all mixtures.
**Rule.** Seven mixtures of the places: S; S:C 3:1; S:L 3:1; S:C:L 2:1:1; S:C 1:1; S:L 1:1; S:C:L 1:1:1. On one problem in ten a mixture drawn at random is used, otherwise the one with the most (estimated) closures over the last 500 problems; start with S alone. A found proof counts for every mixture that would have contained it, weighted by one over the chance that it was found at all under the rule. Nothing else is known to the learner. Same places as "none" on every problem, random tries included.
**Arms:** none; the adaptive rule; each fixed mixture with its own memory, to see what the best fixed choice in hindsight would give. Bundles 64, 128, 256.
**Forecasts.** Adaptive at least as good as none (within 1%) in all six cases .5 · above none with its interval: maps at all three sizes .4, sequences at any size .25 · within 5% of the best fixed mixture in all six cases .5 · it uses less memory in sequences than in maps, at every size .8

---
# Outcomes of OWN5 and OWN6 (exploratory, not yet reviewed)
**OWN5** ([sequences](../../results/LOOP3/own5_sequences_64.txt), [maps](../../results/LOOP3/own5_maps_64.txt)), equal shares, bundle 64:
- **At equal numbers, proofs beyond the reach of resemblance are worth more than proofs within reach:** +224 [101, 369] in sequences, +221 [70, 459] in maps. *Corrected after [review](../../research/reviews/REVIEW_LOOP3_R_OWN4.md):* they also hold twice as many facts; matched on file and length the gap is +55 to +126 in sequences, not +224. At equal shares a memory of proofs within reach is no better than none (−69 [−120, −24], +56 [−8, 138]); at a quarter it is (+64 [22, 113]). All these proofs were supplied by a teacher.
- Practising with 256 places while being tested on 64 beats no memory in both (+58 [4, 117], +202 [43, 431]). But that practice was not charged.
- Trying both ways on each problem and following the last 30 outcomes does better than no memory (+24 [3, 47], +56 [6, 127], [figures](../../results/LOOP3/own5_notice.txt)), **but it needs two bundles of 64, and one bundle of 128 without memory closes more** (1,389 against 1,226; 601 against 527). So noticing by trying both does not pay.

**OWN5b, equal budgets.** Own counts minus no memory, equal shares:
|places|32|64|128|256|
|---|---|---|---|---|
|sequences|−142 [−206, −86]|−96 [−141, −53]|−66 [−104, −28]|−33 [−74, 18]|
|maps|−40 [−100, 1]|+56 [−27, 183]|+204 [32, 434]|+391 [118, 773]|

**When memory helps or hurts, as far as seen here:** it hurts when it takes places from an order that would have used them well, and helps when that order has run dry. The larger the budget, the better for memory, in both fields.

**OWN6** ([sequences](../../results/LOOP3/own6_sequences_64.txt), [maps](../../results/LOOP3/own6_maps_64.txt)), bundle 64: the best of seven fixed mixtures *in hindsight* is a quarter of the places for own links, in both. The learner that chooses its share from its own found proofs, before trying: +28 [−5, 64] over none in sequences, +175 [41, 345] in maps; below the best fixed mixture by 4 and 5%.
Confirmation with the share fixed beforehand: [OWN7](OWN7.md).
**Forecasts.** OWN5: beyond above within in both (.7) yes; effort beats none, sequences (.45) yes, maps (.55) yes; noticing with both outcomes within 2% of the better arm (.8) yes; with its own outcome only (.6): not in every window, so no; beating both arms by 2% in either field (.15): yes in maps. OWN5b: own links beat none at 256 in both (.5) no, at 128 in both (.3) no. OWN6, all six cases (first version of this summary had size 64 only):

|own choice|sequences 64|128|256|maps 64|128|256|
|---|---|---|---|---|---|---|
|none|1,203|1,390|1,559|471|601|795|
|own choice|1,231|1,463|1,657|646|986|1,465|
|best fixed mixture in hindsight, always a quarter for links|1,287|1,510|1,670|681|1,117|1,511|
|behind the best|4.4%|3.1%|0.8%|5.1%|11.7%|3.0%|
|share given to memory|26%|17%|21%|16%|19%|23%|

At least as good as none: yes in all six by count. Within 5% of the best mixture: four of six. **Missed and left out of the first version: "less memory in sequences than in maps at every size" (.8). It gave memory *more* room in sequences at 64, where memory helps less.** So its choice does not follow where memory pays. Random choice as a control: [OWN8](OWN8.md).
