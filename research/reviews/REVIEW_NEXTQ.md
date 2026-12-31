# Review of NEXTQ (31 December 2026, fresh reviewer)
Subject: [reading](../../results/NEXTQ/READING.md), [registration](../preregistrations/NEXTQ.md) (fc9d277e), logs, test.json, programs. My programs and outputs: [experiments/NEXTQ/review](../../experiments/NEXTQ/review/).

**Verdict: the numbers and the four registered verdicts stand. The reading must change.** The most important point: a rule *without any learning* beats every trained chooser, also the one trained on the field itself. So the gain from other fields is not needed to come this near to the best way.

|claim|verdict|
|---|---|
|Exact solver, prices, losses|PASS|
|C1 holds|PASS as registered; it says little that is new|
|C2 holds|PASS as registered, with thin margins; its meaning shrinks (section 3)|
|C3 fails|PASS (it does fail); one field decides it|
|C4 "both"|PASS as registered; the number is too unsure for "three quarters"|
|Lead: "one more yes never hurts" makes the difference|PARTIAL: survives my control on four fields, not on fresh rules by lot; name and scope are wrong|
|Reading 1|PARTIAL|
|Reading 2|FAIL|
|Reading 3|PARTIAL|
|Reading 4 and "supplied by us"|PASS, one addition|

## 1. The programs
342 random problems (2 to 5 questions, impossible worlds, up to 5 results), my own recursion against world.py: best price, following a score, by lot, loss, *decides*, *tells* agree to 1e-14. No price in test.json is below the best.
- **No trait contains the best price.** But two of the nine (`look2`, `sett2`) look two questions ahead. The text does not say so.
- **By lot** is a fair floor, and a strict one: it skips questions with *decides* = 0. Among all open questions it would be 87%, not 40%. Where some worlds are impossible, *decides* = 0 does not mean "cannot matter"; this changes little (diagnosis 17.0 against 18.5).
- **"One list made at the start" is not one list.** In every state it puts questions with *decides* above 0 first. A truly fixed order costs 18.0%, not 10.8%.
- **Control:** passed. That it is worse than by lot is no surprise, as by lot skips useless questions.

## 2. The registered verdicts, recomputed
C1 9 of 10; C2 9 of 10 and .401; C3 .709; C4 .745 (the log rounds it to .75; "both" is right).
|resampled 5,000 times|C1 holds|C2 holds|C3 holds|C3, 95%|C4, 95%|C4 at least .75|
|---|---|---|---|---|---|---|
|problems only|100%|80%|9%|.62 to .77|.59 to .86|42%|
|fields and problems|93%|72%|42%|.28 to .94|-.47 to 1.13|51%|

- **C1.** *Tells* alone (information gain, the classic measure for decision trees) gets .80 in **10 of 10** and is cheaper on average than the sum (1.28 against 1.42). Adding *decides* did not help. With the list as floor instead of by lot, the sum gets .80 in only 5 of 10.
- **C2.** Diagnosis counts as a win with 2.71 against 2.74.
- **C3.** Diagnosis is 65% of the gap. Without it C3 is .87; without any other single field .59 to .72. So "the field itself adds little" is true or false depending on one field that could as well have been left out.
- **C4.** An average of opposites: in signposts, game, automaton, diagnosis and puzzle no field does about as well as far fields or better; in board, percolation, jobs, machine and row it is *worse than the simple measures*.
- **Same rules in training and test.** By a fingerprint of the rule (odds ignored), all test rules of board, percolation, machine, row and jobs, and 96% of game, are also among 560 own training problems; percolation has only 3 rules, jobs about 9. The odds differ each time. Own is therefore "the same rule with other odds", a high bar, so C3 is a strict test. It does not explain the failure: that comes from diagnosis.
- **Fields are not ten independent ones.** About half of the jobs rules also occur in board, a quarter of percolation in machine, two thirds of signposts already in the practice problems (small rules).
- **Not registered and not said:** draws with nearly always the same result (97%) are thrown away: 35 for signposts, 24 machine, 86 automaton for 100 kept. Too cheap (registered): 11, 7, puzzle 12. *Said or registered:* one seed; sum30 on 20 problems (the sum on the same 20: 1.29%).

## 3. A rival without learning
*Look:* for each open question, work out what it costs to ask it now and go on by the simple sum afterwards; ask the cheapest. This is the known "rollout" method (Bertsekas). First try, nothing tuned.
|mean extra, %|registered problems|60 new ones for each field|
|---|---|---|
|best simple measure|1.17|1.28|
|far fields|.47|.52|
|own field|.18|not run|
|**look, no learning**|**.13**|**.13**|

It beats far fields in 9 of 10 registered fields (not signposts, .20 against .09); diagnosis .79 against 2.71. *Limit:* here it costs as much computing as the exact answer. The traits are not cheap either, but they look less far.

## 4. The lead
**The name is wrong.** The nine traits do not change when a question is turned round (checked, 1e-15). The nets cannot see "yes helps"; they can only see "**each question pulls one way**".
**Control** ([log](../../experiments/NEXTQ/review/control.log)): the same groups by lot, but every question in every group asks for yes or no by lot ("mixed"); also no field with two results and all worlds possible; also the practice fields split into the three that pull one way (network, vote, rules) and the four others. New problems, three seeds.
|mean extra, %|far|no field|no field, 2 results|mixed|one way|3 one-way fields|4 others|
|---|---|---|---|---|---|---|---|
|the four fields|.17|.41|.33|.34|**.10**|.14|.32|
|the six others|.75|.71|1.43|.94|1.46|1.19|.64|
|fresh rules by lot, one way|.03|.06|.02|.10|.06|.12|.03|
|fresh rules by lot, mixed|.08|.16|.18|.18|1.92|.99|.07|

- **For the lead:** one way against mixed on the four fields: -.24 (95%: -.38 to -.12), in each of the four. So it is not the two results, not "all worlds possible", not the form "one of some groups". The natural fields show the same split. This is the best evidence in the piece, and it held against a control made to break it.
- **Against the full claim:** on fresh one-way rules from no field the one-way chooser has **no** advantage (-.05 against mixed, -.20 to +.08; +.03 against far fields). So the property alone is not enough. Board and jobs are also of the very form of the generator (one of some groups all yes).
- **The harm** sits in problems that do not pull one way: signposts 5.54 there, .01 in its one-way problems.
- **A second property matters:** worlds that cannot occur, and more than two results. Without them in training, diagnosis goes from 2.26 to 5.71 and row from 1.16 to 1.84. This may explain diagnosis; only one practice field (order) has it.
- **Forecasts:** lead.py has *three*, not two. The third (C3 goes above and below .75 with the seed, 50%) failed: .68, .62, .62.

## 5. What it means for the conjecture's second half
Known: greedy asking by influence, with bounds and bad cases, for one-way rules a better bound (Blanc, Lange, Tan, arXiv 1911.07375); near-best greedy asking (Golovin, Krause, arXiv 1003.3967); a net trained on good trees of many data sets that carries over to new ones (MetaTree, arXiv 2402.03774). So "one law nearly decides" and "a learned chooser carries over" are expected. That one-way rules are special is known in theory; the split by this property in training between fields I did not find in three short searches (abstracts only), which is no proof that it is new.
**Too strong:** "three quarters is a general law"; "it is not the field that matters but this property". **Too weak:** nothing says that no learning is needed. **Fair:** the pattern for support is not met; the common form was supplied. There is a small, real sign for the second half (about .2% of the price), found by us and not by the system.

## 6. Exact wording to change
1. Table, C4: "|.745 (the log rounds to .75)|**both**|". Below it: "one list made at the start" → "**a list made at the start, with questions that decide nothing in the present state put last, 10.8% (a truly fixed order: 18.0%)**". "Measure taken from only 30 sampled worlds" → "**Sum taken from 30 worlds drawn afresh in every state: 4.1% (20 problems a field; the full sum on the same ones 1.3%)**".
2. Add after the table: "**A rule without learning (ask what is cheapest if one goes on by the sum) has .13% on the same problems, less than the chooser trained on the field itself (.18%). Found by the review.**"
3. Add: "**How sure:** with fields and problems redrawn, C2 holds in 72%, C3 in 42%; C4 runs from below 0 to above 1. Without diagnosis C3 would be .87. Information gain alone meets C1 in 10 of 10. Draws with nearly always the same result were thrown away, which was not registered."
4. "Which shared property makes the difference? In four new fields … one more yes can never hurt." → "**… each question pulls one way only (yes always helps or always hurts; the traits cannot tell which).**" Use this name everywhere.
5. "Both forecasts came true (65%, 80%)." → "**Two of three forecasts came true (65%, 80%); the third, that C3 crosses .75 with the seed (50%), did not.**"
6. Reading 1, "It needs no knowledge of the field." → "**It needs the full table of the problem, but no experience with the field. Information gain, the classic measure, does as well as our sum.**"
7. Reading 2, whole → "**How the rest splits between a general law and shared structure cannot be said from ten fields: the share .745 is an average of fields where training on no field does as well as training on far fields, and fields where it does worse than the simple measures. No learning is needed to get nearer to the best than any of our choosers.**"
8. Reading 3, whole → "**For four fields we can name a shared property that decides which training helps: each question pulls one way. The review's control (same groups, but questions pulling both ways) does not give the benefit (.34% against .10%). On fresh one-way rules from no field there is no benefit, so the property alone is not enough. Training only on it harms where it is absent. A second property, worlds that cannot occur, probably matters for diagnosis.**"
9. "The traits are computed from the full table" → add "**; two of the nine look two questions ahead**".

## Limits of this review
Same generators, traits and net as the author. My control is itself exploratory, decided after seeing the lead. Three seeds, 60 problems for each field. *Own* was not retrained. The fingerprint can join different rules (it can only overstate overlap) and drew fresh problems without the price filter. Literature: search results and one abstract.
