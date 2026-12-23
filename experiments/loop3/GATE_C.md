# Loop 3, gate C: does matching across things point to the needed facts? (rule written 23 December before any number was seen)
> **What this measures (added 23 December, [ROOM](ROOM.md)):** whether the facts of the *known* proof are found, not whether the problem is solved. The real engine often solves it with other facts: in maps with 64 facts chosen by resemblance it closes 46%, where the count says 7%. Do not read the figures below as "problems solved".
**Corrected after independent review, 23 December ([review](../../research/reviews/REVIEW_HELP_OR_HURT.md)).** The gate still fails. Withdrawn: "a second share costs 3 to 6 points" (my control left a quarter of the places empty); the sentence on the founding idea was wider than the test.

**Matching:** an earlier theorem j has a statement built like the new one i, but about other symbols. Walk both statements side by side; where both have a symbol, note "old plays the part of new". For each fact f that j needed, look for an earlier fact with the same build whose symbols are the *translated* symbols of f, and propose it. Order M = proposals of the 60 most similarly built earlier theorems, weighted by similarity; ties by C. Memory = human proofs, so this is an upper estimate for a loop with its own proofs.
**Controls:** M-same (f itself, not translated); M-wrong (translation with its targets exchanged at random).
**Measure:** share of problems (copies excluded as in X18) whose needed facts *all* stand in the first 64 (also 16, 32) places of the equal mixture of C, S, L and the fourth order. The engine closes 92, 86 and 78% of closable problems at 16, 32, 64 facts.
**Rule:** passes if adding M lifts the share at 64 by at least 5 points over C, S, L alone, *and* by at least 2.5 points more than the better control. Settings may be changed on numbers only; sequences and maps are read once with the settings frozen.
**Split:** whether a theorem with exactly the same build occurred earlier (then it is translation of a near-copy); and M from *other fields only*, which is the founding idea proper.
**Forecast:** passes in numbers .35, sequences .5, maps .55; other fields only passes anywhere .15.

## Addendum, 23 December, 01:14 GMT: after a third of the number problems, before any number from sequences or maps
**Numbers (1,405 problems): the gate fails.** Adding M lifts the share at 64 by +0.5 points (5 required). At 16 it is +2.6, where the untranslated control loses 1.0 and the wrong translation .8. So translating is real, but too small for the gate. ([output](../../results/LOOP3/gate_c_0.txt))
**What split help from harm:** had a theorem of *exactly the same build* occurred before? If yes, adding M gained 5.1, 5.3, 3.8 points (at 16, 32, 64); if no, −0.2, −1.5, −3.2. This sign costs one look-up and is known before the first try. It was seen after the fact, on this field only.
**Frozen prediction for sequences and maps (one reading, every fourth problem, nothing changed in M):**
- **P1 (main):** at 64 the gain of M is above 0 where the same build was seen, and larger than where it was not, by at least 3 points, in *both* fields, with the 95% interval (files resampled) of the difference above 0. Forecast .65.
- **P2:** "use M only if the same build was seen before" beats C, S, L in both fields at 32 and at 64. Forecast .65.
- **P3 (founding idea proper):** the same rule, but only with neighbours from *other fields* and the same build seen in another field, gains above 0 at 64 in both fields, interval above 0. Forecast .2.
- **P4:** the registered gate (+5 points at 64) passes in at least one of the two. Forecast .25.
**What P1 would mean:** on this record a system can tell beforehand, from one cheap sign, when a *correspondence* will help or hurt. Not covered: own proofs instead of human ones, a real prover, theorems of the same build being near-copies under another name.

## Reading, 23 December (exploratory code, not independently reviewed; the addendum's clock time was a guess, its time stamp says 01:12 GMT)
|field|problems|same build seen before|M added, at 64|untranslated / wrong translation|gain with the sign|without|difference|"only with the sign" at 32 / 64|
|---|---|---|---|---|---|---|---|---|
|numbers (development)|1,405|53%|+0.5|−2.9 / −2.6|+3.8|−3.2|+7.0|not run|
|sequences|1,660|47%|+2.1 [−0.4, 4.6]|+0.7 / −2.5|+3.8 [−0.2, 7.4]|+0.6|**+3.2 [−0.3, 6.8]**|+1.7 [0.1, 3.1] / +1.8 [−0.2, 3.6]|
|maps|1,981|64%|+2.1 [0.5, 3.6]|−0.1 / −1.8|+3.3 [1.4, 5.0]|+0.0|**+3.3 [1.0, 6.0]**|+1.2 [0.4, 2.1] / +2.1 [0.9, 3.1]|

Points of problems whose needed facts all stand in the bundle. Outputs: [numbers](../../results/LOOP3/gate_c_0.txt), [sequences](../../results/LOOP3/gate_c_1.txt), [maps](../../results/LOOP3/gate_c_2.txt).
- **The registered gate fails in all three fields** (5 points required). P4 (.25): miss.
- **P1, the main prediction (.65): missed, narrowly.** With 1,820 further problems scored in review: sequences +2.7 [−0.5, 5.7], maps +3.1 [0.8, 5.5]; still missed. The sign separates help from no help in maps; in sequences the difference has the predicted size but its interval touches 0, and both were required.
- **P2 (.65): hit** as worded (the rule was above C, S, L in both fields at 32 and 64); in sequences at 64 the interval touches 0.
- **P3, correspondences from *other* fields (.2): fails clearly.** Even with the sign they make the bundle worse (−5.5 points in sequences, −0.8 in maps): their proposals take places from better ones.
**What it says.** Translating carries real information: translated proposals beat the same proposals left untranslated in all nine comparisons, at 64 by 3.4 [2.1, 5.1] points in numbers, 1.4 [0.5, 2.3] in sequences, 2.2 [1.0, 4.0] in maps ([paired](../../results/LOOP3/gate_c_pairs_0.txt), [sequences](../../results/LOOP3/gate_c_pairs_1.txt), [maps](../../results/LOOP3/gate_c_pairs_2.txt)). *(Corrected: I first quoted "3 to 5 points", which is the comparison with* wrong *translations.)* A fourth order also takes places from the others: leaving a quarter of the places empty costs 3 to 6 points at 64 (a real second share for L costs nothing: −0.4, +1.9, −0.9). So the net gain over C, S, L is only 0.5 to 2 points, and the shares were equal, never tuned. The gain comes from theorems of the same build *inside* a field; in numbers and sequences, on fresh problems, nothing was gained unless one earlier proof carried over whole. The sign for when to use it held in maps and was not established in sequences. **With this matcher nothing could be carried between numbers, sequences and maps. Between neighbouring directories of the library there is a hint, not a result: translated beat wrongly translated proposals by about 1 point in sequences and maps, but not untranslated ones.**
**Kind of negative:** this way of matching (statement skeleton plus exchange of symbols), this record, equal shares. Not a limit of principle: matching by *role* instead of by build, or learned shares, was not tried.
