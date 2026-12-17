# Independent review · X4b

**Verdict: the registered result is established with caveats, for the tied adapter only. The unconditional title and first bullet, "serves the table that matches the law it learned, and not the others", are not established.** With separate symbols for rows, columns and answers, the same frozen sum bodies answer x+y, −(x+y), x−y and the isotope at 98.3–100%. That is an existence result, using renamings we supplied. Whether fitting can *find* them is unresolved: my learned test fell short of the bar I set in advance, and so did its positive control.

Reviewer: fresh agent, no share in the work. No existing file was changed and no network was used. Training took about 55 minutes, one job at a time. All reviewer fits are **exploratory**; forecasts were written first and every run is listed. "Score" is accuracy on entries whose mirror was not given.

## Verdict per claim

|Claim|Verdict|
|---|---|
|Numbers, registration, 5 of 7 forecasts, kill not triggered|**Established**|
|With one shared symbol table, the matching law wins on every table|**Established with caveats**: two relabelings, one recipe; failure of an exact wrong-law body is forced by algebra|
|"…and not the others" / "the law decides which table it serves", as a property of the body|**Not established.** It holds for body plus tied adapter; without that condition, part A below is a counterexample|
|"The circle alone is not what transfers"|**Established with caveats**: only under the tied adapter. Untied, these bodies show no demonstrated difference between laws|
|"Short trials identify the matching law", 48 of 48|**Established with caveats**: true, but the task is easy (item 5)|
|Mixed set within 12.7 points of the oracle|**Established with caveats**: hit, but the figure depends on which oracle bodies were used|
|Limit 1, all four tables are Z48 under separate renaming|**Established**, by explicit maps. Its "next test" was tried here and is inconclusive|
|Post hoc bar .134–.156 as noticing that nothing fits|**Not established**; X4a's existing data contradict it for a truly false table|

## Item 8 · separate symbols for the two inputs and the answer

**A. By construction, no fitting.** I retrained the sources; all 12 bodies used equal the saved ones bit for bit. I placed each source encoder's 48 evenly spaced points using the known renamings. Accuracy is over all 2,304 entries.

|Frozen bodies|x+y|−(x+y)|x−y|isotope|
|---|---|---|---|---|
|8 sum, three hand-made maps|.983–1.000|.983–1.000|.983–1.000|.983–1.000|
|8 sum, one natural map (tied)|.983–1.000|.041–.042|.040–.042|.025|
|neg 5200–5201, three maps|1.000|1.000|1.000|1.000|
|diff 5300–5301, three maps|.991–.997|.991–.997|.991–.997|.991–.997|

The four columns are one measurement, the body's competence at its own law, re-indexed by the known isotopy. Given a competent body, the rest is algebra, as limit 1 of the report already implies. It shows that the condition "tied adapter" is essential. It does not show that the renamings can be learned.

**B. Learned from 40% of entries, registered recipe, three separate matrices.** Target 5401, three starts, start chosen by validation; mean over bodies.

|Bodies|x+y|x−y|isotope|−(x+y)|D24|
|---|---|---|---|---|---|
|sum 5100–5103|.198|**.271**|**.367**|.300|.015|
|neg 5200–5201|.300|.359|.322|not run|not run|
|diff 5300–5301|.133|.040|.132|not run|not run|
|untrained 4600–4601|.000|.000|.001|.000|not run|
|midpoint 4300–4301|.010|.018|.012|.008|not run|

Tied sum bodies scored .029 on x−y, and no tied fit on the isotope passed .036 validation. Untied, the best chosen sum fits reach .407 and .755. **Inconclusive.** The positive control failed: untied x+y is .198 against .883 tied, and most starts fail. Differences between tables within a row are noise (next paragraph but one), so .271 and .367 do not mean that x−y or the isotope suits these bodies better than x+y.

**C. The same with 70% known** (added after seeing 24 fits of B; bodies 5100 and 5101). Sum on x−y: **.952, .952**. Sum on the isotope: .973, .328. Controls: untrained .000, .000; midpoint 4300 **.360** on x−y, .070 on the isotope; sum on D24 .280, .091. The controls are not clean here, so C supports data shortage as the cause in B but is not a clean separation.

**What equality across tables does and does not mean.** Untied, the four tables are one problem with rows, columns and answers shuffled. With random starts and random splits the difficulty is equal in distribution for *any* body. So no diagonal can exist untied; that part is algebra. The empirical part is the level: well above untrained and midpoint bodies at 40%.

**Effect on the headline.** The tied adapter is what tells the three presentations of Z48 apart. "The law decides" must carry the words "when one symbol table serves both inputs and the answer", in the title as well as in limit 1.

## Item 4 · is the diagonal forced? Does it repeat?

* **Off-diagonal failure is forced for an exact body.** Checked over all maps k·x+c with k coprime to 48: the matching law fits 100% of its table and a wrong law at most 4.2%. For sum on neg, f(−(x+y)) = f(x)+f(y) leaves f at most two values.
* Diagonal success is *not* forced; untrained and midpoint bodies show that.
* **It repeats.** One new body per law (5180, 5280, 5380) and two new targets (5411, 5412), tied:

|Body|x+y|−(x+y)|x−y|
|---|---|---|---|
|sum|**.690**|.103|.032|
|neg|.045|**.916**|.037|
|diff|.053|.082|**.597**|

Short trials chose the matching body 6 of 6 times. neg scored .916 here against .598 in the report, so differences *between* diagonal cells should not be interpreted.

## Item 5 · how strong is 48 of 48?

* The replay is right: no ties; smallest lead .029 over all 512 combinations; 137 of 144 with one start.
* **A trivial rule does as well with no training.** Among the known entries, ask (a) is T[x,y]=T[y,x]? and (b) does T[x,y]=z imply T[x,z]=y? Yes/no means add, yes/yes neg, no/yes sub, no/no none. It is right on all six targets, on the isotope, and on 200 fresh relabelings of each of the four. With only 200 known entries it is right at least 99.5% of the time. It was written by someone who knows the three laws, so it measures how easy the task is; it is not a rival learner.
* There are six distinct targets, not 48. All tables with the same target seed also share the same known cells and the same three starts.
* The mixed accuracy (.637) equals that of the matching body alone with its own three tries. The oracle has nine matching tries, so the 12.7-point gap measures extra matching tries, not a cost of mixing.
* The oracle uses bodies 1–6 only, as registered. Over all 56 triples of the eight bodies it averages .818, a gap of **18.1** points. Q5 still hits.

## Item 6 · post hoc leads

* **Rejection bar: do not carry it forward.** In X4a's saved curves, wheel bodies with the sum law on Z2×Z24, which is not isotopic to Z48, reached **.462** validation by step 500 (final at most .463). That is far above the proposed .134–.156 bar. Such a bar would accept a truly false analogy. The only table it rejected here, the isotope, is a true one.
* Both edges of the gap, .134 and .156, come from the neg table. On add the edges are .104 and .303, on sub .059 and .215.
* "All nine tries to the end", .680 and 46 of 48 at 17,490 steps: replayed, correct.

## Items 1–3 · order, leaks, fairness

* **Order: pass.** Both signatures verify (11:32:22 and 11:32:23 GMT). run.jsonl was created at 06:32:23 local, the same second as the second receipt, so order within that second is not shown. Raw output was committed at 08:12:08 and the score at 08:12:37. All eight code hashes match; code and protocol are unchanged since 401d053. Two 20-step preflights used the registered targets and starts, on other bodies. That their accuracies were unread is the author's statement.
* **Numbers: pass.** 24 bodies, all valid, none replaced. My own forward pass, tables and splits reproduce all 504 fits on four accuracies each. score.json and audit.stdout replay byte for byte. Three retrained bodies match their logged digests; two refits match the log. I found no wrong number in the report.
* **Leaks: none found** in bodies, choice or score. Validation is used for the stopping step, the start and the early choice, the same for all laws; scored entries are never used.
* **The mirror exclusion is incomplete but harmless here.** −(x+y)=z also gives T[x,z]=y, and x−y=z gives T[x,z]=y. So 87–89% of scored neg entries and 36–38% of scored sub entries follow from another *given* entry by one swap. Matching bodies gain nothing from it: neg .775 against .785 where no such entry is given (target 5401), .415 against .395 (5402); diff .566 against .551 and .528 against .538. Disclose it: "not given, nor its mirror" does not mean "not deducible by symmetry".
* **Fairness: adequate.** Sensors, recipe and stopping are the same. Seeds differ by law, so sensors and starting weights are not paired. Diff bodies trained longer (18,500 steps against 16,000) and are slightly less exact (.983–.996), which may contribute to their lower own-table score.

## Errors and overclaims, by line

No numerical error. Wording:

|Place|Problem|Correction|
|---|---|---|
|`research/experiment_reports/X4b.md:1`, title|"serves the table that matches the law it learned, and not the others" is unconditional|Add "when one symbol table must serve both inputs and the answer"|
|same file, "What it shows", first bullet|"The circle alone is not what transfers"|Add the same condition; untied, the same bodies can serve all four tables|
|same file, second bullet, and title's 48 of 48|Reads as a hard identification|State six targets, and that two symmetry checks on the known entries also name the law every time|
|same file, limit 1|"Decisive next test, not done"|"Tried in review, exploratory, inconclusive: suitable symbols exist by algebra; learning them from 40% is unreliable and the x+y control failed (.198); controls stayed at or below .018"|
|same file, Q5 row|12.7 points without context|Add: oracle has three times the matching tries; 18.1 over all triples|
|same file, first post hoc lead|Suggests registering a bar|Add X4a's .462 on Z2×Z24; withdraw as a rejection rule|
|`experiments/x4b_run.py:82–83`|Oracle uses bodies 1–6 only (registered, not an error), but the report does not say so|Add it beside the number|

**Missing from the limits:** symmetry-deducible entries; unpaired seeds across laws; no table that is truly not Z48 under any renaming was tested in X4b, so nothing here concerns false analogies.

## My forecasts, scored

|Forecast|Result|
|---|---|
|A1 sum untied ≥ .30 on both x−y and isotope (.70)|**miss**: .271, .367|
|A2 sum untied on x+y ≥ .50 (.55)|**miss**: .198. The planned 6,000-step rerun was replaced by C, because fits overfitted early|
|A3 untrained < .10 (.90); A4 midpoint < .25 (.70); A5 D24 < .15 (.93)|all hit|
|A6 neg and diff untied on x+y and isotope ≥ .30 (.60)|**miss**: neg .300 and .322, diff .133 and .132|
|B1 three maps ≥ .95 on all four (.95); B2 natural map serves only x+y (.95)|both hit|
|C1 matching body best on each table (.80); C2 own means ≥ .40 (.60)|both hit (fresh bodies)|
|D symmetry rule right on 6 targets and fresh ones (.95)|hit|
|E swap-deducible entries easier by ≥ 5 points (.50)|**miss**: no gain|
|F1 sum ≥ .80 on both at 70% (.75)|**miss**: .952, .651|
|F2 controls < .15 (.85); F3 D24 < .15 (.90)|**both miss**: midpoint .360 on x−y; D24 .185|

My rule was "if A1 holds and controls stay below .25, the claim is about the adapter". A1 missed, so the learned fits do not meet it. I do not replace that rule with part A after the fact: A supports only the narrower statement that the title needs its condition.

## Recommended next registered test

Untied symbols, more starts, at 40% and 70% known, with untrained and midpoint controls and truly non-isotopic tables (D24, Z2×Z24). Ask whether the correspondence can be *found*, and whether a false table is rejected.

## Raw files

Scratch folder `/private/tmp/claude-501/s/757690537273/scratchpad/x4brev.cy7s` (temporary; the author will preserve it):
lib.py, replay.py/.out (environment check), light.py/.out (recount, symmetry rule, swaps, oracle), check.py/.out (choice, steps, Q7, X4a bar), untied.py/.jsonl, untied_emb.npz (B), construct.py/.out (A), more.py/.jsonl (C), fresh.py/.jsonl (fresh bodies), summ.py/.out (summaries), FORECASTS.txt, HASHES0 (local and unsigned), chain.sh, chain2.sh, and empty .out files for the background jobs.
