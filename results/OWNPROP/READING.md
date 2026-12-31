# OWNPROP: can a system find by itself the property that decides which experience helps? Stopped at the check for room (31 December 2026)
**Status:** check for room failed by the rule fixed and committed before training (2bcd6226); the test itself was not registered and not run. Not reviewed. **Belongs to:** the second half of the Vagalinski Conjecture (shared structure decides) and to HRLR (finds the link itself). Answers neither.

**Nearest tried:** [NEXTQ](../NEXTQ/READING.md) (same question, no room: one unlearned measure was already nearly best), [TABLES1](../../research/preregistrations/TABLES1.md) (relations among visible cells, chooser from other fields). **Different here:** the field is new and only 8 examples of it are seen, so knowing the sort of regularity could save a lot.

## Set-up
A state is 20 yes/no things. The learner sees 8 states of a new arrangement, then finds out another: 1 for each question, 5 for each wrong guess. Asking everything costs 20. Twelve made-up fields, four for each of three sorts of regularity: one thing implies another; exactly one of a group; sums that are always even. One net build, same steps, one training seed, two of four planned folds, 300 new arrangements a field. [Program](../../experiments/OWNPROP/room.py), logs [0](room_0.log), [1](room_1.log), [verdict](verdict.log).

## Result (price of a state)
|field held out|trained on the same sort (told)|on all others (told nothing)|on the other sorts|best without stock|knows the arrangement|
|---|---|---|---|---|---|
|scales (implies)|15.13|17.91|19.98|17.74|8.96|
|skills (implies)|14.71|14.69|19.69|18.48|8.77|
|jobs (one of)|15.52|17.45|19.49|19.26|7.77|
|slots (one of)|16.15|16.69|19.66|19.10|10.35|
|lamps (even sums)|20.07|20.01|26.71|20 (ask everything)|7.00|
|code (even sums)|19.95|20.01|30.13|20 (ask everything)|7.00|

**Rule:** told at most .85 of the other sorts *and* at most .85 of the best without stock, in 4 of 6. **Came out: 3 of 6. No room by the rule, stop.** Scales missed by .853 against .85; that stays a miss, and the other two folds were not run after seeing it.

Forecasts: room 65%: **no**. Told 13, came 16.9; told nothing 14, came 17.8; other sorts 19, came 22.6; best without stock 18.5, came 19.1 (20.0 for the best single way); knows 8.5, came 8.3. Even sums as the weak place (50%): yes.

## What it shows and what not
- Even sums: this net did not learn to use them even when trained on nothing else. It asks nearly everything, which is right for something that cannot see the regularity. So there telling the sort helps nobody, and nothing can be said about finding it.
- After the result, on the four other fields only: the net told nothing gets .70 of what telling the sort gains over training on other sorts (16.7; told 15.4, other sorts 19.7). A hint that a net may sort its experience by itself, **not a finding**: one seed, fields picked after the result, and the net told nothing had fields of the same sort in its stock, while the "other sorts" net had none.
- The sorts also differ in plain ways, for instance how often the answer is yes (about .2 to .25 in every "one of" field). Part of the gain from the same sort may be no more than that.
- The fields were made by us, three sorts of them, each clean. Nets that pick up a new table from a few examples are known in the literature; nothing here is claimed as new.

## If it is taken up again
As a new check with a new name, new fields and its own rule, not as a rerun of this one: a learner that demonstrably can use every sort when told; the share of yes and the look of the examples made equal between sorts; several seeds. Then a control in which the net's own sorting is mixed up between fields.

*A first start crashed before any price (one generator drew too few states); mended, rule unchanged, crash logs kept.*
