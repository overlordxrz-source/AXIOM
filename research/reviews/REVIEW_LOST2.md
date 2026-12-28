# Review of LOST2 (28 December 2026; fresh reviewer)
My code and outputs: `scratch/review_lost2/`.

**Overall: established with caveats.** The registered verdict, "helps, perhaps only with ingredients; not shown that the answer was reached", stands. Three sentences overclaim; the deciding reader is nearly blind on two kinds.

## 1. Rule as registered: PASS
- `inside_rule.py` matches the registration word for word (thresholds, kinds of their own, step 8, steps 22–39, pooling).
- One gap: the same-kind reader is not checked against step 8. It would pass (+.053 [+.046, +.060]).
- The verdict follows. The carried reader fails twice: only digit has a log-loss range above 0, and right answers are +.0025 [−.0015, +.0065], below .01.
- Controls committed 13:37:57; real readings began about 13:38.
- No code changed after registration except score.sh (before the run; SIZE=1.0 as in the committed trial) and last_right.py (labelled extra).

## 2. Own recomputation: PASS
Every cited number reproduces to four decimals:

| reader | right answers | log loss |
|---|---|---|
| carried | +.0025 | +.0031 [+.0014, +.0049]; guessed back +.0003 |
| same-kind, inner step | +.0358 [+.0279, +.0437] | |
| same-kind, last state | +.0357 | |
| inner step against last state | | −.0078 |

The per-kind table and the three controls replicate too.

## 3. Attack: PARTIAL
**(a) The deciding reader is blind where it matters.** My linear probes of the states alone (ridge picked on the scored questions, which flatters both), step 39:

| kind | carried probe, right digit | carried probe, written digit | same-kind probe | commonest digit |
|---|---|---|---|---|
| ratio | .112 | .097 | .868 | .131 |
| rest | .159 | .178 | .301 | .137 |
| digit | .287 | .261 | .625 | .119 |
| count | .287 | .185 | .566 | .123 |

A digit code shared across kinds appears only once the answer is in output form (carried probe at step 44, written digit in ratio: .61). The planted mark was one direction per digit shared by all kinds, which is ideal for the carried reader, so it could not reveal this. The cause is transfer between kinds, not the number of fitting questions or the ridge. For ratio and rest, "not reached" is therefore a limit of the instrument. The empty control puts it at −.0067 right answers; the real run is +.009 above that (not registered).

**(b) "Nothing was lost": FAIL as worded.** "Lost" is tested only after "reached", so the rule is silent here. In right answers nothing shows (pooled +.0001 [−.006, +.006]). In log loss there are traces:
- Carried reader, inner over last state: +.0039 [+.0021, +.0057], recovered by guessing back ("badly said"); left out of the table.
- In count, both "lost" conditions hold within the kind.
- In digit, the same-kind reader at steps 39–41 leads the last state by +.012 to +.017.
- The same-kind guessed-back test is broken (+.064 in the empty control).

**(c) "Most of the gap is in the output already": right; "could add": overclaims.** A closes .81 of the distance from written to the same-kind last-state reader, pooled. But half the fitting questions give a gain of .022 instead of .036, and my last-state probe reads ratio at .970. For ratio, output plus a per-digit prior already gives .828.

**(d) The last state.** Step 44 is the vector the output is read from, yet a per-kind reader finds more there than the model writes (ratio .97 against .556). The reading should say this, and add that it may be ingredients: in ratio the gain is already +.070 at step 8, and my probe reads .743 there.

**(e) Leakage: none.** Distinct texts, none from the pilot, one state per seed, regenerated answers agree.

**(f) Missing.** The count for rival 4 is not given. Same-kind excess +.048 [+.042, +.054]; carried +.0015 [−.004, +.007].

## Sentences to change
- "Nothing was lost." → "Not shown to be lost: the test applies only after 'reached'. In right answers no inner step beats the last state; in log loss there are small traces (carried +.004, recovered by guessing back; digit +.012 to +.017)."
- "No sign that the answer itself sits inside." → "Not shown in a form shared across kinds. At steps 22–39 the deciding reader reads neither the right nor the written ratio digit above chance, while a ratio reader reads .87."
- "…what an inner reader could add" → "…what these readers, fitted on about 2,000 questions, added; this is a floor."
- "before any real right answer was used" → "before the real readings were computed".

## 4. What it answers of the owner's question
For one looped 3B model, four one-digit tasks, a single pass and linear readers, LOST2 finds no right-answer information at steps 22–39, in a form shared across kinds, beyond the output set right. In right answers, nothing found inside is missing at the end. It does not answer three things:
- whether the answer is reached in a form specific to the kind (blind for ratio and rest);
- whether what per-kind readers find in the final state is the answer or its ingredients;
- the owner's "subsequently": written attempts made step by step, never tested.

It shows that the last state holds more than the model writes, not that the answer was reached and lost.
