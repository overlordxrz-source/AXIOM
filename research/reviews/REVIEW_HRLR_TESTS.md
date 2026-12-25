# Review of the five HRLR tests (25 December 2026)
*Independent reviewer. Sections 2, 5, 6, 7, 9, 10 of [ASSESSMENT](../assessments/hrlr/ASSESSMENT.md) ([version](../../results/HRLR_MATERIAL/review_tests/reviewed_version.txt)). Computed: [power](../../results/HRLR_MATERIAL/review_tests/power.txt), [more](../../results/HRLR_MATERIAL/review_tests/more.txt); the rest is reasoning.*

## Verdict
**Not to the owner yet; yes after the eight "must" points.** T1 passes only with a large lead or many problems and stops too easily, B against A in T3 has no fixed meaning, and T4 can pass by construction.

**Good:** no training first; the near relative as proof that the solver can use examples; "no verdict" as an outcome; "exists" kept apart from "must be added"; false relatives with *more* shared words; the size table, which I reproduce exactly.

## Must change
**1. T1: the size table is not T1's chance.** It shows one comparison. T1 asks for four at once *and* an observed lead of 5. Simulated (one shared difficulty per problem, four equally strong rivals, 20,000 draws, false alarms 2.5% per comparison):

|problems|disagree|T1 passes, true lead 5|7|10|
|---|---|---|---|---|
|235|30%|7%|21%|58%|
|940|30%|21%|69%|99%|

(390 and 1,560 problems at 50% give the same.) With a true lead of exactly 5 it stays near 20% *at any size*: each observed lead falls below 5 half the time. *Add this table and drop the second bar* (nothing is registered yet): with "interval above 0" alone, 940 problems give 56, 93 and 100%; at 235 nothing changes.

**2. T1: the stop is not justified at 235 to 390 problems.** With a true lead of 7 (and a near relative that truly gains 7), about 3 in 4 of the runs in which the near relative visibly helps would still end in a stop. The table says "stops the search for single relatives", the text below it "no large gain, nothing more". *Put:*
- "Pass: the interval against *nothing*, *random* and *false relative* lies above 0 each time. If it also ends below 5: a small gain, shown.
- Stop: not passed, the near relative beats the *random* example (interval above 0), and the far relative's interval against its toughest rival ends below 5.
- Otherwise: undecided."

If the far relative truly adds nothing, a gain of 5 is ruled out in 58% of cases at 235 problems, 97% at 940.

**3. T1: two arms cannot be built, one reading is upside down, one arm is missing.**
- A random or false relative has no correspondence in the outside record, so "its dictionary" cannot come from there. An invented one misleads the solver, and the far relative wins because its rivals were harmed. *Put:* "Random and false relative stay, without dictionary, filled to equal length. The far relative with its dictionary shuffled shows only whether the dictionary's content is used."
- "Dictionary alone must not beat nothing": a solver that knows the other field may need only the pointer. That is *for* the idea, yet T1 fails. *Put:* "Dictionary alone as good as far relative with dictionary, the shuffled one not: the link is enough. Own outcome, not a failure."
- *Add the arm* "the right method in one sentence, no example". If it does as well, the method's name helped, not the relative. It explains a pass; it is no gate.

**4. T1 on OEIS (section 9) can hand over the answer.** If the far relative counts the same numbers, its worked example *contains* "the next numbers", and copying passes. *Put:* "The far example must not contain the asked numbers; a program that only copies from it must score 0."
Nor can the sample of 200 decide: among some hundred thousand entries (my memory), 240 is about 0.1%. One hit passes; no hit drops the source although 1.5% is still possible. *Put:* "Draw only entries whose comments name two fields; fix beforehand the share that stops."

**5. T2: stop and go can both be true, and hand-made addresses are misread.** Reading .80, address .66, 400 questions: 83% as many (stop), yet reading leads by 14 ± 5 points (go). *Put:* "Stop if the interval of the ratio lies above .8, go if below, otherwise undecided."
Address by build and by behaviour are not "ordinary". If they win, storing by build *works* and only the learning is unnecessary. If the answer key is itself "same form" or "same numbers", they win because they *are* the key. *Report them apart, never against a key made the same way.*

**6. T3: B against A is decided by how one reads "same demands".** The text does not say what trains the word address or which part is asked. Made-up vectors, nothing trained (far relative in the first ten, chance .35):

|reading of A|A|B|
|---|---|---|
|all numbers obey only the two build demands|.93|.81|
|words and build share one vector, asked as a whole|.01|.81|
|the same vector, with a read-out that may ignore words|.81|.81|

The sizes depend on my choices; the point does not. A wins by having more room, loses by carrying a contradiction, or can copy B (equal by construction). The last is the fair reading: expect about no difference. *Put:* "A: one vector, the same losses including the word loss, a small read-out per demand. B: the same, read-outs fixed to separate halves. Main question: do the two demands, without pairs, beat ordinary training (A0) and the hand-made codes? Separate place: second question, asked also with supplied pairs."

**7. T3: "no difference" is misread, and the strongest rivals are not in the pass rule.**
- If neither A nor B learns anything, they tie, and the table concludes "training does the work". *Put:* "No verdict unless A or B beats A0."
- The two demands, met perfectly, amount to F1: relations with names off. To break a relation, a program must already have the relations. A learned space can add only *graded* nearness, which neither demand trains. *F1 must be graded too, and passing must include beating F1 and F2.*
- LITERATURE, result 5, names the rival to beat: a trained embedding *plus a model that reads the shortlist*. *Add that arm, cost charged.*
- No seeds, margin or size. *Put:* "at least 5 seeds per arm; interval over seeds and left-out fields."

**8. T4 can pass by construction.** If the address only looks up examples, exchanging it exchanges the examples, and the method follows; any index would pass. *Put:* "T4 counts only if the solver reads the address itself while solving. Added control: exchanging the addresses of two problems of the *same* build from different fields must change nothing."

## Should change
- **Order.** Material first is right. Then a pilot of about 100 problems: nothing, random, near relative, method in one sentence. If neither of the last two helps, a link has nothing to deliver. Cheaper than T1, and it settles more. Then T1 and T2 together.
- **(c) has a cheap first step**, hidden in T5: hand over both pieces, each alone, and a wrong pair. No space needed.
- **T5 selection.** With one try each, a solver that succeeds 30% of the time whatever it sees yields 15% "solved with both, with neither alone". Select on separate, repeated runs. Let the rival search again after its first piece.
- **If T1 stops, T3 cannot pass on *solving*** when finds are handed over as text. Say so.
- **Rejecting is tested only in T5**, which may never run. Let T2 report how often the false relative ranks above the true one.
- **Section 7:** row 10 promises an arm "most common pieces"; no test has it. *Add to T5.* Row 3: Gate C did not count solved problems. *Put:* "Gate C hints at it (bundles of facts, not solved problems)."
- **Kinds.** If the lead differs between kinds by 10 points, 20 kinds see a true lead of 5 in 57% of cases even with endless problems.
- **Drop** D (A already has equal size) and near relative with dictionary. **Add** several tries per problem.

## Odds
They do not fit together: T5 (.15) uses T3's space and is harder than T3 in finding and solving (.08). T1's .25 needs, at 235 problems, a *sure* true lead of 7.5 points over all four rivals; in the cited study even *near* relatives led look-alikes by only 1.6 to 6.7 (random examples by 8.1 to 19.5). For T2 the notes give .26/.81 and .44/.81, far under 80%.

|line|text|mine|
|---|---|---|
|T1 with dictionary, as written|.25|.08 (.15 with 940 problems)|
|T1 without|.10|.04|
|T2, word or embedding address reaches 80%|.30|.12; reading fails too (3B model): .35|
|T3 finding, fair A|.20|.08|
|T3 finding and solving|.08|.03|
|T4 if T3 passes|.50|.9 as look-up (empty), .4 if read inside|
|T5|.15|.03|
|all|.03|under .01|

Mine are judgement. T1 leans on a computation: true lead over the toughest rival believed to be 1 ± 4 points, times the chance to pass.

## Section 10
One cell borrows. **T2** gives the conjecture "a hint: shared build exists". The record put it in; T2 did not find it. *Put:* "nothing". Rows to add:

|outcome|HRLR|Vagalinski Conjecture|learning to discover better|
|---|---|---|---|
|T1 passes|a far relative, handed over, can help here; no space shown|nothing: it helps, not that it is best|nothing|
|T3 passes, T4 idle|(a) supported, (b) not|nothing|nothing|
|VC false, second half|not refuted; the method half of (a) must be tested directly|refuted in that half|untouched|

"Supported" means T1, T3 and T5 in section 9, but T3 to T5 in section 10. Choose one.
