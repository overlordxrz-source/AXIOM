# Review of ADOPT (1 January 2027, independent reviewer)
**Verdict: stands with caveats.** Both claims fail by their rules and no leak was found. But the score has a fault that dilutes it, and two sentences of the reading go too far. Programs and logs: `experiments/ADOPT/review/` (rules in RULES.md, fixed before the numbers except where marked).

|| point | |
|---|---|---|
|1|numbers, order of commits, leaks|**PASS**|
|2|can the test find a signal; faults|**PARTIAL**|
|3|interval|**PASS**, fragile|
|4|fairer measure (exploratory)|a weak signal shows; nothing beyond habit|
|5|sentences in READING.md|**PARTIAL**: two must change|

## 1. Numbers and leaks: PASS
- Rule and program committed 01:03:44, result 01:05:18; adopt.py did not change in between. Git shows the order of commits, not that nobody looked earlier.
- adopt.py run again: every main number identical. The control moves a little between runs (.006 against .010) although a seed is set, probably because groups are walked in the unordered `set(sg)`.
- My own reader, five new draws of papers: .525 to .529; averaged .529 [.497, .562]. Own recount of the use tables: equal. Methods looked up again in 1/20 of the database: 8,884 papers, 0 differences.
- **Year = first submission** (build.py takes version 1; it equals the year in the arXiv number for 99.7%). Only 287 papers counted as up to 2015 carry a later number.
- Small leaks, none able to rescue or make the result: summaries and categories are probably those of the *latest* version (3,838 of 1.1 million early papers carry a category opened after 2015); `low` and the 500-paper rule use later *totals*, which choose the cells but do not say who ranks higher.
- "Only other groups' papers" goes by first category; some are cross-listed into the scored group. Without those: .529 and .520 (two draws).

## 2. Faults and power: PARTIAL
**The fault: 1,264 of 4,638 pairs (27%) have no later paper with the method on either side.** Later use is (k+.5)/(N+1), so there the "right order" only says which subfield has fewer later papers. No reader of problems could know that; words score .514 there. The same happens to *early* use: 47% of pairs have no early paper on either side. The median cell has **one** later paper.

|judged on|pairs|words|habit|words added|
|---|---|---|---|---|
|registered|4,638|.528 [.496, .560]|.546 [.506, .584]|−.001 [−.030, .027]|
|without the empty pairs*|3,374|.533 [.498, .568]|.580 [.540, .622]|−.011 [−.045, .022]|
|plain rates k/N*|3,374|.521 [.483, .557]|.597 [.553, .643]|−.017 [−.052, .016]|
|like-sized subfields, plain rates*|489|.538 [.472, .602]|.593 [.499, .687]|+.010 [−.063, .077]|

*after seeing results. Repairing the fault does **not** rescue A1 or A2. Plain rates have a size bias of their own: "more early papers" alone scores .606 there.

- **Best reachable score:** a perfect forecaster gets about .75 to .83 (simulated from estimated true rates); half the later papers against the other half .75 (plain rates; .79 the registered way, helped by size). Use in 2016-2020 orders 2021-2026 in .70 (plain). That is between my two limits (.65 too noisy, .80 not too noisy): noise lowers scores but does not explain .528.
- **Planted signal:** a made-up word tied to later use, through the whole program: .709 [.679, .738], adding +.101 to habit. The test can find a strong signal. With a standard error of .016, a true score below about .546 would be missed more than one time in five.
- Subfield mean left in: .534 [.498, .571]; taking it off hid nothing decisive. Every method weighted equally: .522; every method and group equally: .514.
- No few subfields carry it: the ten most frequent are in 29% of pairs; leaving any one out gives .525 to .531.
- Weights fitted instead of equal, held-out subfields: habit .548, with words .546.

## 3. Interval: PASS, fragile
|drawn|range|
|---|---|
|subfields, product weights (as registered)|[.495 to .497, .560]|
|subfields within each group|[.497, .560]|
|delete one subfield|[.499, .557]|
|methods only|[.504, .549]|
|**subfields and methods**|**[.479, .576]**|

The method is sound. The miss is narrow under every way of drawing subfields (about 4% of draws at or below .5), but it is a miss in all of them. If the claim is meant for methods in general, the range is clearly wider.

## 4. Fairer measure, rule fixed first, exploratory
Only pairs whose later rates differ clearly (2 standard errors): 514 pairs, 11%.

|words|habit|words added|shuffled control|
|---|---|---|---|
|**.601 [.515, .687]**|.617 [.530, .703]|−.006 [−.081, .067]|.500; as good in 0 of 1,000|

- By my rule a signal is **seen**; beyond habit is **not**. New draws: .601 to .617.
- Against it: with methods drawn too [.477, .730]; other thresholds .559 to .601, and the two strictest have ranges that include .5; physics alone .56. Size matters here as well (fewer later papers: .693), so this is a hint, not a finding.
- Growth instead of level: .529 [.497, .561], added +.006 [−.021, .034].

## 5. Sentences in READING.md: PARTIAL
|sentence|judgement|
|---|---|
|"By the rules: not shown"|right|
|"no more than habit already tells"|too strong as fact; say "no addition was found": up to +.03 fits the range|
|**"at most about .56"**|**not justified as a limit on the signal.** It is the upper end for this diluted score and these 24 methods; with methods drawn .576; on clear pairs the range reaches .69|
|control's 1% is not a pass|right|
|next to SAMEWAY|the caution is right; add that .66 to .70 and .528 are different scales (this one tops out near .75 to .83, not 1, and 27% of its pairs are empty)|
|**"even own early use tells little (.553), so the yardstick may be too noisy"**|**does not follow.** Early use is .5/(N+1), that is size, in 47% of pairs on both sides. Halves of later use agree in about .75. Say: counts are thin and many pairs are empty|

## 6. Fair sentence
> In one registered test, a plain-word reader trained on other field groups' papers up to 2015 did not reliably foretell which of two subfields would name a method more often in 2016 to 2026 (.528 [.496, .560]; .5 is guessing, a perfect forecaster would reach roughly .75 to .83), and it added nothing measurable to habit (−.001 [−.030, .028]). Over a quarter of the pairs had no later paper on either side. In an exploratory look at the 11% of pairs with clearly different later use the reader scored .60 [.52, .69], again nothing beyond habit.

**May not be said:** that there is no signal; that it is at most .56; that A1 "nearly passed" or that the .60 rescues it; that foresight adds to habit; that the yardstick is too noisy to tell anything; anything for or against VC, or that a method *is better* there (naming is not use, use is not benefit).

## Not checked
Whether papers that name a method use it; other cuts, readers or language models; whether summaries were changed after 2015 (only the latest text is stored, as far as I can see); the 2005 trial run.
## Run after seeing results
r4 (empty pairs, plain rates, simulated ceiling with plain rates, other thresholds), r7 (size). Fixed before: re-run, new draws, first ceiling (.777, half against half .794, both helped by size), planted word, intervals, clear pairs, growth, fitted weights. The cross-listing check and equal method weights were not in the rule file. One slip: for a few minutes two of my programs ran at the same time (up to 6 threads).
