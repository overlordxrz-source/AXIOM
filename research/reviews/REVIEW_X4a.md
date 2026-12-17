# Independent review · X4a

**Verdict: established with caveats.**

* **Established (registered, numeric):** under this one recipe and on these two relabelled targets, rotor bodies support learning Z48 better than midpoint and untrained bodies. Every packet row replays and I could not break this.
* **Suggested, not established (my exploratory test, four bodies per rival):** it is the law and not only the circle. Wheel bodies trained on two wrong laws did not serve addition. Those trained on −(u+v) served their own table as well as rotor bodies serve addition; those trained on u−v served theirs only partly (mean .367, no fit ≥ .90).

Caveats are listed at the end.

Reviewer: fresh agent with no share in the work. CPU, one single-threaded training job at a time; light analysis scripts ran beside it. Existing files unchanged; all runs together took about 24 minutes. Scripts, forecasts and raw output are in a temporary scratch folder, so the numbers below are the record and the appendix gives the code needed to repeat point (1). All reviewer training is **exploratory**, with forecasts written first. "Score" means accuracy on entries whose mirror was not given either, as in the protocol.

## Packet rows

|Item|Verdict|Evidence|
|---|---|---|
|Receipt|PASS|Both authorities verify; 09:46:34 and 09:46:35 GMT|
|Code hashes|PASS|All four match the protocol|
|Score|PASS|Byte-identical to `score.json`|
|Recount|PASS|Byte-identical; 224 fits, 0 mismatches|
|Body replay|PASS|Registered code path: 4102 gives `66eb09994599`, 4307 gives `fbedc212b973`|
|Map|PASS|All 24 lines byte-identical|

## (1) Circle rival — PASS: the rival failed for both laws tested

I changed only the law. Sensors, seeds (4100–4103), recipe, stopping rule, targets, splits and starting embeddings equal those of the registered rotor bodies. My wrapper, given the rotor law, reproduces rotor 4102 digit for digit, and my own alignment code reproduces its .941.

* **diff**: w = u − v (mod 1).
* **neg**: w = −(u + v) (mod 1). This is the fairer rival: circular, commutative, and as easy as addition.

All eight bodies were competent (.986 to 1.000). Mean score over four bodies, two targets each:

|Body|x+y|x−y|−(x+y)|
|---|---|---|---|
|rotor|**.748** (registered fits, same four bodies)|.024|.088|
|diff|.059|**.367**|not run|
|neg|.098|not run|**.749**|

Body means on x+y: diff .041, .035, .129, .032; neg .032, .118, .083, .159. The best rival fit on addition was .242. Fits ≥ .90: neg on its own table 6 of 8; diff on its own 0 of 8 (best .738); every off-diagonal cell 0. Four against four, exact p = .014 for rotor over each rival on addition, the smallest value that design allows, but those are the stronger half of the rotor arm. With all eight rotor bodies, p = .006 against diff and **.024 against neg**, which would miss a p ≤ .01 bar.

**What this implies.** Being trained on circular states is not enough: rotor and neg bodies differ only in their law, and each serves its own cyclic table and not the other's. Among these cyclic tables the learned law matters. This does not show that bodies carry their law exactly or exclusively (next points).

**Limits.**

* **For a body that applied its law exactly, every off-diagonal failure would be forced.** Operands and answers share one embedding f. Serving x+y with −(u+v) needs f(x+y) = −f(x)−f(y); setting y = 0 gives 2f(x) = −f(0), so f takes at most two values. Similar arguments cover the other off-diagonal cells, and the midpoint and line laws on Z48.
* **But the bodies are not law-exact.** The same algebra forbids an exact rotor body on a midpoint table (x = y gives f(x) = 2f(x)), yet rotor bodies reached .40 to .71 there, see (2). So the failures above are informative, and the law is not an exclusive filter.
* diff's own-table score is modest, so its failure on addition is weaker evidence than neg's.
* Four bodies per rival, on the same two targets. The eight-body rotor mean is .485, not .748.

## (2) Were midpoint and line handicapped? — PARTIAL

* **Midpoint can be re-used.** On an opaque table of exact midpoints (48 symbols, only pairs with even sum, so no rounding), bodies 4300–4303 scored .847, .890, .890, .890. Untrained bodies scored 0. So midpoint's failure on Z48 is not a general inability to take new symbols.
* Rotor bodies 4100–4103 scored .547, .399, .493, .709 on that same midpoint table. A body can therefore partly serve a table whose law it did not learn. This is not general flexibility of wheel bodies: neg bodies averaged .266 there and diff bodies .078 (competence again ≥ .986).
* **More target steps do not rescue it.** Bodies 4303 and 4307 on target 4502 with 8,000 steps instead of 2,000: .196 → .210 and .355 → .459.
* **More attempts do not rescue it.** Nine new starts for midpoint's best cell (4307, target 4502): best by validation .365, none ≥ .90.
* Midpoint had no less source training (2,000 to 4,500 steps; every rotor stopped at 2,000). Body norms are similar (rotor 10.2, mid 13.0, line 14.0).
* **Line has a real handicap.** Its operands use only the lower half of the sensor range, while answers use all of it. Body 4202 passed at .956 after 5,000 steps. I did not test line on its own law's table, so P4 is the least protected comparison.

## (3) Leakage into source bodies — PARTIAL

No target table, token or relabelling reaches a source body. But "No token, table or **modulus** exists" is not quite true: the stopping and validity rule scores competence among **48** evenly spaced candidates, and the pilots used the same measure. Effect on the claim: none visible. Every rotor stopped at the first permitted checkpoint and none was rejected, so the rule selected nothing in that arm. It did set the training length of some midpoint and line bodies.

## (4) Mirror-excluded measure — PASS

My recomputation gives 836 and 833 entries of 1,383, including 30 and 29 diagonal ones. Conclusions do not depend on it:

|Measure|rotor|mid|untrained|Z48|p over mid|P2 ratio|
|---|---|---|---|---|---|---|
|registered|.485|.078|.000|.926|.0025|.524|
|no diagonal|.486|.079|.000|.927|.0026|.524|
|all held entries|.544|.100|.141|.946|.0005|.575|

* **"0.0%" for untrained bodies is below chance (2.1%), not a neutral floor.** In a Latin square the right answer to an unseen entry never appears among the known answers in its row or column. Every untrained prediction on these entries was an answer already ruled out that way. The comparison with midpoint carries the weight.
* Validation still contains mirrored entries. The rule is the same for every arm.

## (5) Frequency reading and restarts — PASS, with corrected wording

Nine new starting embeddings each, chosen by validation only:

|Body, target|Registered|Fits ≥ .90|Chosen fit|Frequencies of fits ≥ .90|
|---|---|---|---|---|
|4104, 4501|.011|3 of 9|.949|1, 5, 5|
|4104, 4502|.192|3 of 9|.980|7, 7, 19|
|4105, 4501|.074|3 of 9|.934|1, 1, 1|

* Restarts do fix failures, including the worst one: **3 of 3 cells** with nine tries. This was a prediction in the report, now supported on two bodies.
* **"A few restarts should nearly always succeed" is too strong.** The rate was 9 of 27, 33%. At that rate three tries succeed about 70% of the time and nine about 97%.
* All 9 successes, and a tenth fit at .868 (frequency 7), had one dominant frequency coprime to 48 with 85–88% of the power. Frequencies coprime to 48 are 8 of the 24 possible, which is also one third. That fits a near-random choice of frequency, but does not prove it.
* **Circular or real?** Half arithmetic: if one frequency carries the code and shares a factor g with 48, symbols coincide in groups of g, so failure must follow. The observed part is that rotor fits settle on a single frequency. Coprime is not sufficient: 4104 on 4502 had top frequency 23, share .28, and scored .142. It does not describe the ceiling arm: Z48 body 4401 scored .976 with top frequency 14.

## (6) Independence — PARTIAL

All eight bodies share two relabellings, two splits and two starting embeddings. The permutation test is valid for "these bodies on these two targets", not for new targets. Rotor over mid holds on each target alone:

|Target|rotor|mid|p|rotor fits ≥ .90|
|---|---|---|---|---|
|4501|.311|.028|.0040|2 of 8|
|4502|.659|.128|.0032|5 of 8|

The targets differ by a factor of two, and the restarts show the starting embedding alone moves a fit from .01 to .95. **P2 is close to a coin toss**: resampling bodies gives a ratio of .524 with 95% interval .29 to .78, above .5 in 58% of draws.

## Registration against code

Gates recomputed with my own code: **P1–P5 all hit, not void, kill not triggered.** p = .00249 (mid), .00008 (untrained); ratio .524; gaps .361 and .463; highest validation on D24 or the isotope .280, by a Z48 body.

|Registered sentence|Code|
|---|---|
|Sources piloted on "seeds 9001–9007"|**Discrepancy**: archived pilots cover only 9001–9004|
|"No token, table or modulus exists"|**Inaccurate** in the stopping and validity rule, see (3)|
|16 readings, new map per seed; 256 candidates|As written|
|Stop from 2,000 to 5,000 at ≥ .98; valid ≥ .95|As written|
|Z48 body, "X3 recipe", ≥ .99 held|As written: 3,000 steps, weight decay 1, half the table. Its held entries include mirrored ones|
|Replacement, 16 seeds, void rule|As written; never used|
|Targets: 40%, a third validation, two relabellings; D24 and isotope, first four bodies|As written; order, commutativity and Latin property checked|
|Frozen body, tied embeddings, one start, 2,000 steps, earliest best checkpoint, stop at ≥ .95|As written|
|Mirror rule, body as unit, exact one-sided test|As written|
|P1–P5, kill|As written|

Unstated choices: validation every 250 steps; AdamW at .001 with no weight decay on target embeddings; untrained bodies counted valid automatically; line operands limited to half the sensor range; weight decay 1 kept although .1 was also piloted; D24 and isotope on one relabelling, so P5 rests on 48 fits of two tables.

## Commit order — PASS, within limits

Registration 04:46:34 EST; receipts 04:46:34–35; output file created 04:46:35, ended 05:49:48 (3,793 s by file times, 3,792 s in the log); raw commit 05:50:17; report 05:54:51. The signed protocol contains all four code hashes, which fixes a weakness noted for X2b.

What the times cannot prove:

* That no target run preceded registration. The draft commit at 04:36:34 has no midpoint or line source, so a full 63-minute run of this code did not fit before registration if local clocks are trusted. A partial run cannot be excluded.
* "Its accuracies were not read" (preflight) is the authors' statement. They are 20-step fits near chance.
* `score.json` was created in the same second as the raw commit. "Before scoring" rests on the commit not containing it.
* Git and file times are the local clock, and there is no remote.

## Overclaims and suggested wording

|Report text|Suggested wording|
|---|---|
|Title: "bodies trained on the wrong law never did"|"none of the 40 control fits reached 90% (post hoc threshold). Controls: midpoint, line, maximum"|
|"served modular arithmetic"|"supported learning opaque Z48 tables once new symbol embeddings were trained on 40% of the entries"|
|Column "Single fits ≥ 90%"|Label it post hoc; the registered measure is the body mean|
|"The best rotor body pair of fits reached 43%"|**Error.** "The best single rotor fit reached 43%; the best body mean was 26%"|
|"untrained 0.0%"|Add: "below chance, because memorised answers are always wrong on these entries"|
|P2 "hit, barely"|Add: "58% of body resamples exceed .5; do not cite as half the ceiling"|
|"a few restarts should nearly always succeed. Not tested"|"In review, nine restarts fixed 3 of 3 failed cells on two bodies; about one try in three succeeds"|
|"the search … seems to go wrong, not the mechanism"|Supported for bodies 4104 and 4105 on Z48 only|
|"This would also explain why Z2×Z24 was never solved"|Keep as conjecture; no Z2×Z24 fit was examined|
|"No arm has a wheel with the wrong law"|Add: "An exploratory review test ran two (u−v and −(u+v)). Both failed on addition, means .06 and .10"|
|Protocol and packet: no modulus in the source|"No target table or token; the stopping rule used 48 evenly spaced candidates"|

## My forecasts, scored

|Forecast|Result|
|---|---|
|diff on addition: all < .20 (.92)|hit|
|neg on addition: all < .20 (.90)|**miss**: one fit at .242|
|Own-table means ≥ .30: diff (.65), neg (.70)|both hit|
|Rotor on x−y and −(x+y): all < .20 (.88)|**miss**: one fit at .228|
|Mid on midpoint table ≥ .5 (.50); rotor there < .20 (.90)|hit; **miss** (.40 to .71)|
|4104/4501: at least one restart ≥ .90 (.90); successes coprime (.90)|both hit|
|4104/4502 and 4105/4501: chosen fit ≥ .90 (.85 each)|both hit|
|Mid 4307 restarts: chosen < .6 (.80), none ≥ .90 (.90)|both hit|
|diff and neg means on the midpoint table both .30 to .75 (.60)|**miss**: .078 and .266|
|Untrained on midpoint table < .30 (.80)|hit|
|Mid at 8,000 steps < .6 (.85)|hit|

The rule set in advance, that a rival mean of .24 or more on addition breaks the law claim, was not met. The last three forecasts were added after the rival results, each before its own run. Planned restarts of body 4106 were replaced by the midpoint restarts before any run.

## Caveats on the verdict

1. Scope: one transformer recipe, two targets, one start per fit. "7 of 16" mixes body quality with luck of the start.
2. "The law transfers" rests on an exploratory test with four bodies per rival. Register it on fresh seeds and fresh targets, with −(u+v) beside u−v, own-table cells as the positive control, and equal restarts per arm.
3. P2 is not stable. P4 compares against a partly handicapped line arm.
4. Correct the 43% sentence, the pilot seed range and the modulus sentence on the record.
5. The report's own limits stand: correspondence supplied by the authors, no cost advantage, no novelty claim, not HRLR.

## Appendix · repeating point (1)

Scratch folder: `/private/tmp/claude-501/s/757690537273/scratchpad/x4arev.Qkgz`. Before the first output (05:58:59 EST) the sha256 prefixes were FORECASTS.txt `b1e8ad070c8d196d`, lib.py `e92219058b9fa6bd`, rival.py `edb6264993b22f54`, more.py `08df9a7a49fcdbb3`. FORECASTS.txt was appended to later, as noted above. The hashes are local and unsigned.

```python
LAW = dict(rotor=lambda u,v:(u+v)%1, diff=lambda u,v:(u-v)%1, neg=lambda u,v:(-(u+v))%1)
S.Sensors.compose = lambda self,u,v: LAW[law](u,v)       # S = experiments.x4_src; restore afterwards
q = S.train('rotor', seed, 5000, stop=.98)               # seeds 4100-4103; copy q.net body into G.Net(48), freeze
RAW = dict(add=(I[:,None]+I)%48, sub=(I[:,None]-I)%48, neg=-(I[:,None]+I)%48)    # I = np.arange(48)
p = np.random.default_rng(s*10).permutation(48); T = np.empty((48,48),int); T[np.ix_(p,p)] = p[RAW[k]]   # s = 4501, 4502
experiments.x4a_run.align(m, T, s)                       # 'unmirrored' is the score; restarts use init seed s+5+1000j, j=1..9
```

Midpoint table: `(I[:,None]+I)//2`, s = 4501, with fitting, validation and scoring restricted to pairs whose sum is even. I used my own copy of `align`, which matched the registered one on rotor 4102.
