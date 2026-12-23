# Loop 3, gate C: does matching across things point to the needed facts? (rule written 23 December before any number was seen)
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
