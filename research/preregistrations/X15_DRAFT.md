# X15 (future, not registered, nothing built): does more training teach relations across ever-new representations?
Recorded on the owner's instruction, 2026-12-20. Separate from X14, which it does not change.

## The lead (exploratory, one seed)
In X14's pilots a network had to tell which of two hidden relations ("twists") connects two surfaces, with a **new instance of each surface at every draw** and every pair trained.

|training steps|own relation nearer (50 = chance)|
|---|---|
|4,000|49|
|16,000|72.9|

The second figure **missed the bar of 75% set beforehand**, so X14 uses fixed surfaces. With fixed surfaces the same network reached 99% after 4,000 steps.
([4,000 steps](../../results/X14/dev/twist/P1b_eval.txt), [16,000 steps](../../results/X14/dev/twist/P6_eval.txt), [fixed](../../results/X14/dev/twist/P4_eval.txt), [notes](X14_NOTES.md))

**What this does not show.** One seed, two points. The learning-rate schedule is stretched with the length, so the longer run also spent more steps at a high rate. Nothing says whether the rise goes on.

## Questions
1. Does more training keep improving it, and does it **saturate** below the level reached with fixed surfaces?
2. How does the training needed grow with **representational complexity**: number of kinds, number of attributes, curvature of the surfaces, number of relations?
3. Once the relation is learned over new instances, does it **compose** over links never paired? (X14 asks this only for fixed, familiar surfaces.)

## What the design must have
- Several lengths (for example 4, 8, 16, 32, 64 thousand steps), several seeds, and one factor changed at a time.
- Length separated from the schedule: the same schedule stretched, and a constant rate, side by side.
- Step count separated from the number of *different* instances seen: new instances against a fixed pool at equal steps. This is X13's question in another task, so the two must be planned together.
- Saturation defined beforehand, for example less than 2 points for a doubling, with its interval.
- The fixed-surface network as ceiling, a wrong-relation control, and a conventional method given the same data.
- A reading by charter rule 5a: a flat curve at this size would leave architecture and size open.

## Stop
If the first doubling beyond 16,000 steps, over at least 4 seeds, gives less than 2 points, the lead is reported as saturated at this size and no longer runs are bought.
