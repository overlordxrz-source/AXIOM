# Review packet TRYWORTH
**Claims.** (a) [WORTH_IN_TRIES](../../research/foundations/H1/WORTH_IN_TRIES.md), points 1 to 4, in the two settings named there. (b) The registered table test [TRYWORTH](../../research/preregistrations/TRYWORTH.md): does the help of the relations stay when tries are only a rehearsal and fade when they are the very thing asked? *(Corrected after the review: this stood here as if it had passed. The registered test failed.)*

|step|file|replay|expected|
|---|---|---|---|
|theory checks|`experiments/TRYWORTH/theory.py`|`python3 -B experiments/TRYWORTH/theory.py`|17 lines "ok", failures 0|
|single tries|`experiments/TRYWORTH/tries.py`|not needed again (3 minutes on two processes)|its losses equal the stored ones, checked inside lasting.py|
|test|`experiments/TRYWORTH/lasting.py`|see below|logs `ABC_*.log`, `A_*.log`, `B_*.log`, `C_*.log` here|

Test, from `/private/tmp/claude-501/s/723110316957/scratchpad/tables`: `python3 -B .../lasting.py freshc0.pkl,freshc1.pkl,widec0.pkl,widec1.pkl,secondscored.pkl tw/freshc0.pkl,tw/freshc1.pkl,tw/widec0.pkl,tw/widec1.pkl,tw/secondscored.pkl real 1000,1000,1000` and the same with `rehearsal`. It writes a `.npy` next to the first tries file: work on copies.

**Not proved here.** More than two ways with an uncertain relation. That the relation's error is independent of the rehearsal's lasting error in real tables.

**Where I would attack.**
1. Is point 4 what the table test tests? Name another reason why help stays in the real world and fades in the rehearsal world: a different scale of loss, less noise in the averaged target, more columns with room, the learner.
2. The rehearsal answer (tries 11 to 20) and the tries in hand share the same visible cells. Is that a fair "very thing asked" or a leak that makes tries look too good?
3. Relations are measured on all visible cells, tries on four fifths of them. Does that alone keep the help alive in the real world?
4. LEFT is a ratio of two noisy numbers. Does the difference HELP(10) real against rehearsal, each divided by its own HELP(1) or by the room in its world, say the same?
5. Point 1, two states: relations with unequal outcomes, and the overshoot. Point 2: "whatever precision" when the relation alone passes the bar for some outcomes.
6. My own run was started once with wrong inputs (two tables of one passage mixed up), stopped before any test output, and restarted.
