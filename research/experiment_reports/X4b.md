# X4b · When one symbol table must serve both inputs and the answer, a wheel body serves the table matching its law and not the others; 500-step trials found the match on all six targets, 48 of 48 choices — numeric, [reviewed with caveats](../reviews/REVIEW_X4b.md)

*Withdrawn after review: the unconditional title "serves the table that matches the law it learned, and not the others". Given suitable separate symbols, the same frozen sum bodies answer all four tables.*

**5 of 7 forecasts hit (Q3 and Q7 missed); the kill did not trigger.** [Signed protocol with code hashes](../preregistrations/X4b.md) · [runner and frozen scorer](../../experiments/x4b_run.py) · [score](../../results/X4b/main/score.json) · [recount from saved bodies and embeddings, 504 of 504 fits equal](../../results/X4b/audit.stdout). One-layer transformer, **not HRLR**.

Three sets of eight bodies learned from a rotating wheel with the same sensors and recipe. Only the law differed. Each was then frozen and given new symbols for opaque mod-48 tables, 40% of entries known. Score: entries not given whose mirror was not given either; chance is 2.1%.

|Wheel law learned|x+y|−(x+y)|x−y|
|---|---|---|---|
|sum, u+v|**88.3%**|13.6%|2.9%|
|negated sum, −(u+v)|11.0%|**59.8%**|3.6%|
|difference, u−v|8.6%|8.3%|**54.5%**|

Means over eight bodies, best of three starts by validation. On every table each matching body beat every body of the other two laws, so each of the six tests gives the smallest possible p, 1/12,870.

|Forecast|Result|
|---|---|
|Q1 (.65) matching law wins on add and neg, p ≤ .01, ≥ 20 points|hit, by 46 points or more|
|Q2 (.45) same on sub|hit, by 51 points|
|Q3 (.65) matching bodies ≥ .60 on both add and neg|**missed**: neg .598. A miss by .002 is a miss|
|Q4 (.35) choice has the matching law in ≥ 90% of 48|hit, 48 of 48. I was too pessimistic|
|Q5 (.60) mixed set within 25 points of the oracle|hit, 12.7 points (63.7% against 76.4%). The oracle has nine matching tries against three and uses only bodies 1–6, as registered; over all triples of the eight bodies the gap is 18.1. It measures extra matching tries, not a cost of mixing|
|Q6 (.93) nothing accepted on the isotope|hit|
|Q7 (.75) one dominant frequency coprime to 48 gives ≥ .90 in 90% of cases|**missed**: 26 of 30. The four others scored .886, .886, .896, .899|

## What it shows

* **With one shared symbol table, the circle alone is not enough.** All three sets live on the same circle and read the same sensors. Within this design, where one symbol table must serve both inputs and the answer, the law a body learned decides which table it serves (see limit 1). This replaces the reviewer's four-body exploratory test of X4a with a registered one. It also repeats X4a: single starts of sum bodies on add average 48.3% here, 48.5% there, on fresh bodies and relabelings.
* **Short trials identify the matching law.** The rule saw three mechanisms and the known entries of the table, not the law's name. **The identification is easy:** there are only six distinct targets, and two symmetry questions about the known entries (is T[x,y]=T[y,x]? does T[x,y]=z give T[x,z]=y?) name the law every time with no training ([checked](../../results/X4b/check_review.stdout)).

## What limits it

1. **The three laws are one structure written three ways.** u−v is u+(−v); −(u+v) is addition with the answer renamed. The isotope is addition with rows, columns and answers each shuffled. [Checked by computation](../../results/X4b/audit.stdout): all four tables turn into Z48 if rows, columns and answers may be renamed *separately*. Our adapter cannot do that: one embedding is used in both input slots and the output. So the sum body fails on x−y because the adapter has no way to express the correspondence, not because the analogy is false. "The law decides" holds only up to the renamings the adapter allows. **By construction** ([checked by us too](../../results/X4b/check_review.stdout)): with three hand-made symbol maps all eight frozen sum bodies answer all four tables at 98.3–100%; with one shared map, only x+y. Given a competent body that is algebra. **Whether the symbols can be learned was tried in review (exploratory) and is inconclusive:** from 40% of entries, sum bodies reached .271 on x−y and .367 on the isotope, controls at most .018, but the x+y positive control also failed, .198. From 70%, .952 and .952 on x−y, .973 and .328 on the isotope, with one midpoint control at .360.
2. **Recognised is not the same as solved.** The right law was chosen every time, but the chosen fit averaged 88.6% on add, 54.5% on neg and 47.9% on sub; 26 of 48 choices ended below .9 validation, so the system's own check would not accept them (post hoc). No fit on sub reached 90%. The bottleneck is now finding what the symbols mean, not picking the mechanism.
3. **The 48 cases are not 48 independent trials.** There are 8 sets, 3 tables and 2 relabelings shared by all sets. Post hoc, all 512 ways of combining the bodies also choose correctly; the smallest lead is .029. With one start per body it is 137 of 144; at step 250, 47 of 48.
4. **Failure off the diagonal is forced for a body that applies its law exactly.** The finding is that learned bodies are exact enough for this to show. They are not fully exact: wrong-law fits reached 27%.
5. **The library was tiny, clean and supplied by us**, with one matching member per table. We chose laws, tables, and the plan of reusing a body with new symbols. Nothing here is a proposal made by the system.
6. **No saving is shown.** Average target steps: 5,578 for the mixed set, 5,438 for the oracle, 1,830 for one fit. Source training came on top: 16,000, 17,000 and 18,500 steps for the eight sum, neg and diff bodies, or 6,438 for one set of three (batches of 256, so not the same unit as target steps). The bodies took about 209 of the run's 5,972 seconds. An exact solver told the class needs far fewer entries (X2b). No arm learned these tables from scratch here.
7. **No false analogy was tested.** Every table here is Z48 under some renaming.
8. "Not given, nor its mirror" does not mean "not deducible": 87–89% of scored neg entries and 36–38% of scored sub entries follow from a given entry by swapping a column with the answer. Matching bodies gain nothing measurable from it.
9. Seeds are not paired across laws, so sensors and starting weights differ too. In the reviewer's one fresh body per law, neg scored .916, so differences between the bold cells should not be interpreted.
10. One recipe and size; the number 48 enters the source stopping rule.

## Post hoc leads, not results

* **Withdrawn: a validation bar of .134–.156 to notice that nothing fits.** X4a's own curves contradict it: wheel bodies on Z2×Z24, which is not Z48 under any renaming, reached .463 early validation. (Z2×Z24 does contain a true smaller copy: ignoring the Z2 part leaves Z24, which would cap accuracy at 50%. So it may be a *partly* true analogy; conjecture, not examined.)
* Running all nine tries to the end gave 68.0% at 17,490 steps and picked a matching body 46 times of 48, so stopping early costs about 4 points.
