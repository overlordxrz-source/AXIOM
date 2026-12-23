# Review: small machines that never stop, constructing kinds, reconciliation
*Fresh reviewer, 23 December 2026. I read commit 3aa607a. The author corrected both papers at 20:35 (31340be) while I worked; I read that only after most of my computations. "Already corrected" marks points it covers. All exploratory. Intervals: 95%, branches resampled.*

## 1. Are the proofs sound? UPHELD
- I rewrote windows and blocks in plain Python (sets, no bit packing). No disagreement on "proved". All 200 window and 110 block proofs confirmed.
- `closure()`: 30,000 comparisons with my own textbook pushdown reachability, no difference.
- **Are 79 and 172 enough?** For gross faults, yes: they caught all seven checkers I broke on purpose. But they are shallow (median of the 172: 30 steps; longest 86) and ran at smaller caps than the real runs (5,000 against 20,000; 1,000 against 3,000). At the real caps I found 0 wrong proofs: windows on 5,139 stopping machines (61 to 18,039 steps, plus the champion with 47,176,870), blocks on the 1,500 latest of them.

## 2. Leftovers and gates: numbers UPHELD, meaning TOO STRONG
- All files replay exactly. My own code gives the same 342 machines, the 204 and the 88 minimum sizes. The code justifies "none up to 7": 0 is returned only when both sides and all levels are finished, and the right half is exact.
- With a larger budget, 47 of the 50 "budget" cases also have none up to 7 (one needs 6, two need 7). So **251, not 204**.
- **Both human kinds are ordinary automata, only larger.** I built the automaton for all 310 machines; the author's `closure()` accepts 309, mine all 310. They are often barely larger: the author's own search, allowed **8** classes, opens 84 of the 251 (median 53,364 moves, mean 3.0 million), two of which neither human kind opens. With 9 classes it opened 87 of the 178 I had time for.
- "Last k symbols" with k from 9 to 14 opens at least 53 of the 342. (The rival stopped at 8.)
- *Use:* "For 251 no automaton with up to 7 classes exists. For a third of them one more class is enough. A kind is here a quicker way to larger automata, not a way out of the language." As a control for a missing kind it holds only with a size: 140 of the 223 that the human kinds open have none up to 8 either.

## 3. Does learned order save nothing? UPHELD for the two tables (the author claims no more); the baseline is WEAK
- 1.03 and 1.04 replay. The test set holds only machines the fixed order solved within budget. I added the 159 excluded ones with ten times the budget: no change (8.52 million moves fixed, 8.56 and 8.49 learned).
- **The fixed order was not chosen fairly.** It is the best of six orders *inside* a level. The order of levels and sides (1 to 7, left side first) was never varied. Running both sides in step at every level, with no experience, already costs **.76 [.66, .87]**.
- **A simple learner does save more than 20%.** It picks which levels to visit, and whether both sides run in step, on training branches only:

|trained on|picks|cost against the author's fixed order, 306 new machines|
|---|---|---|
|ordinary training machines|levels 6 and 7, in step|**.65 [.55, .75]** (.85 of the better baseline)|
|402 training machines that other folds' automata do not prove|only level 7, in step|**.44 [.32, .58]** (.57)|

- Limits: this is capability 2, and a fixed rule can do the same. The .44 comes wholly from machines that need 7 classes (.33; at 6 it is .99, at 5 1.56), and 7 is where the test set was cut. With the 159 added (3 million cap per search) it is .70 [.67, .73].
- *Use:* "Two tables for choices inside a level saved nothing. The order of levels and sides matters more; learned, it saves 35% or more against our fixed order, much of which a better fixed order also saves."

## 4. Gate 2: UPHELD; "above 20% excluded" holds for this mixture only
- Three other mixtures do not beat the own run: learned first tries, then own run .97 [.91, 1.05] (1.01 to 1.09 on four other splits); greedy choice from both 1.20; alternating 1.07.
- The author's simple mix over eight splits (the author's and seven of mine): .89 to 1.01, average **.95 [.83, 1.07]**; single splits reach down to .79. *Use:* "No gain shown. For this mixture above 20% is excluded on average over splits; 10 to 15% is open."
- The logistic mixture (2.40) is worse than both its parts: a poor learner.
- Fair to experience? Mostly. The 2,000 steps are charged in both arms that use them. Typical machines favour experience (median 2,052 against 4,214), the mean does not; and it is capability 2 only (both already corrected).

## 5. The argument in CONSTRUCTING_KINDS
- **Four levels: useful, but relative to a chosen language, not a fact about the world. TOO STRONG.** "Repeated blocks" is level 3 if the language stops at 7 classes and ordinary search if it stops at 12.
- **"Fetching at one level is constructing at the level below": half right.** A fetched rule does construct. But blind search constructs too, with no fetched rule. "Capabilities 1 and 3 are the same act" also contradicts definition (d), which demands a kind the system formed itself. *Use:* "Applying a stored rule constructs a description. That counts as capability 3 only if the system formed the rule."
- **20 to 31 kinds: arithmetic right (19.7 and 31.4), assumption half stated.** It holds only if the *same* kind is measured with and without experience and the factor 3 to 4 is the scatter of that paired ratio. For separate groups it is 39 to 63 per group. Kinds used for learning come on top, and one learning sequence is one unit. So 30 is a floor, not a target.
- **Dropping this world.** For capability 4: upheld in practice, though "three or four kinds" is a count by hand without a rule. For capability 3: withdrawing the drop was right, since gate 2 tested capability 2. But methods without memory open 310 of 342, and 32 machines in 28 branches remain (larger settings opened 7 more). By definition (b) that is too little to build for, unless far more branches are drawn.
- **Definitions.** (a) testable once "same description" is defined (unasked entries are filled with 0). (b) needs a named, frozen list of rivals. (c) now carries a size, but item 2 shows how little a small size means: require failure at a size where plain search costs more than the whole budget. (d) needs a test: remove the formed kind and the success must vanish. Capability 4 needs a check that the kept part does not smuggle kinds along.
- **Gates.** K2 cannot be decided as written: nothing says when two kinds differ, so the count can be made to pass or fail. Fix the rule first, for example "no kind on the list solves the other's laws at ten times the budget". K3 with hand-made features can show that a law gives its kind away, not that it does not. K0: charge the compressor. With K2 undefined, "1 in 6" cannot be scored.

## 6. The reconciliation
**Numbers.** Matching their files: +1.63 and +0.24 [−0.86, 1.09]; +0.11, 157 / 150, +0.87 [0.38, 1.35], +0.58; 91%; 1.03 / 1.04; 71% and .25 (the untuned ladder gives .25 too); 61 against 383,817; 342 in 132; 10 of 306; .53 against .46 and 1.00 against .86.

|sentence|verdict|use instead|
|---|---|---|
|stored descriptions prove 97 / 75 / 43%|right for its store (766, from 200 branches), out of date|"With 2,079 stored: 99.7 / 92.5 / 65%"|
|construction from experience, *searched for*: "never tested"|**refuted by the project's own notes**: products of two stored automata prove 38% of the new machines, products of blind parts 60 and 70% (`new1.txt`, replays)|"One small test, negative: parts from experience did worse than blind parts. Cost not counted."|
|D001/D002 found new coordinates|too strong for capability 3|"…inside a family of formulas we supplied; at least 14 times the table reads of a direct check"|
|cheaper on repeats: "true"|too strong. Stored against search, median moves: 9,934 / 5,785 at 5 classes, 30,270 / 38,206 at 6, 33,728 / 200,049 at 7|"true where search is dear, false where it is cheap"|
|no translation can beat the best direct method, all costs charged|upheld, but true by definition, and only where a best method exists|add both|
|"it can do so for every problem": false *once translation is charged (section 4)*|right answer, wrong reason. Section 4 does not show that any problem is hard|"False: some solvable problems are provably costly for every method (time hierarchy theorem), so for any translation too."|
|every problem has a best method: false (Blum)|upheld, with limits|"Some functions with infinitely many inputs have no fastest program: each can be beaten on almost all inputs. This says nothing about a single finite problem."|
|every finite problem has a best path|true but empty for one question: the best program prints the answer|say so|

## 7. What the author did not notice
1. How near the "impossible" machines are: one or two classes more.
2. The savings in count 3 lie in the order of levels and sides, which no arm touched.
3. The reconciliation leaves out the project's own negative test of construction.
4. Coverage rises steadily with experience. Same held-out half, store from 50 / 200 / 487 branches: 17 / 47 / 65% at 7 classes. It is capability 1, but the clearest effect of experience here, and it is reported as a constant.

## Not checked
The papers behind the links (so 6,005,142 / 6,577 / 40 / 13 and "all 22,028,942 settled"; the product 4,694 × 4,693 is right); section 6 of the design; LIVE1, LIVE2 and D-series beyond their reports and reviews; X9 to X16; the loop detector and the listing of machines; `copies.py`, `told5.py` and `near8.py` beyond reading their output.

## The five most important changes
1. Say "none up to 7 classes (251 machines); a third need only 8", and tie "missing kind" to a size and a budget.
2. Replace the fixed baseline of count 3 (both sides in step: .76) and add the learned order of levels (.65).
3. Report the negative product test where the reconciliation says "never tested".
4. Before K1, define when two kinds differ, and treat 30 as a floor for paired measurement, learning kinds not included.
5. Correct two reasons in section 6: hardness comes from lower bounds, not from charging translation; Blum concerns infinite families only.
