# X11: twelve kinds instead of one add less than one point on a kind never met (registered; 6 seeds; verdict FLAT; not yet independently reviewed)

**In one paragraph.** Networks were trained on 1, 3, 6 or 12 kinds of surface and tested on kinds hidden from them. Going from 1 to 12 kinds raised the scored gain by **+0.38 points (95% interval +0.03 to +0.72)**. The registered margin was 1 point, so the verdict is **flat within the margin**.
It is not zero: the interval excludes zero and 5 of 6 seeds are positive. But after twelve kinds the description still does not beat the best conventional method on a hidden kind (−1.08 ± 0.50). Having met the kind gives **+5.85 ± 0.92**. So the test could see help, and variety in this range did not supply it.

[Protocol](../../research/preregistrations/X11.md) · [addendum 1](../../research/preregistrations/X11_ADDENDUM_1.md) (scorer) · [addendum 2](../../research/preregistrations/X11_ADDENDUM_2.md) (machines) · [all scores](score.txt). Raw data committed before scoring (7233204).

## Scored measure: gain over the best conventional arm, hidden kinds with room, 16 answers, beside raw readings
|trained on|gain|description alone|
|---|---|---|
|1 kind, 1/12 of the steps|−1.62 ± 0.60|−3.55 ± 1.24|
|1 kind|−1.46 ± 0.49|−3.28 ± 0.92|
|3 kinds|−1.72 ± 0.81|−2.33 ± 1.21|
|6 kinds|−1.64 ± 0.32|−2.14 ± 0.63|
|12 kinds|−1.08 ± 0.50|−1.41 ± 0.56|
|12 kinds and an endless generator|−0.44 ± 0.53|−0.38 ± 0.73|
|all 16, the hidden kind met (control)|**+5.85 ± 0.92**|+6.74 ± 1.08|

± is a 95% interval over 6 seeds.

## What else it shows
- **The description itself does improve with variety:** +1.87 ± 0.88 from 1 to 12 kinds, 6 of 6 seeds. Beside the raw readings little of that is left.
- **The endless generator adds +0.64 ± 0.43 (6 of 6 seeds)** to twelve kinds. I had given this a probability of .25. The best arm still does not beat the conventional methods (−0.44 ± 0.53).
- So the direction is upwards and small. Nothing here says how it continues. Reading the slope (+0.09 per doubling) as a forecast for hundreds of kinds would be a guess.
- Holding the similarity of the nearest trained kind fixed does not change the slope (+0.11).
- By machine: +0.16 on the Mac (seeds 0, 1), +0.49 on Modal (seeds 2 to 5). Too few seeds to call that a difference. Five practice runs repeated on Modal had matched the Mac to within 0.17 points.

## Forecasts
|id|statement|p|outcome|
|---|---|---|---|
|Q1|rising|.12|no|
|Q2|flat within the margin|.65|**yes**|
|Q3|twelve kinds beat the best conventional arm by 1 point|.12|no|
|Q4|endless adds at least half a point|.25|**yes (missed)**|
|Q5|positive control gains at least 2|.85|yes|
|Q6|the description alone rises by at least 1|.75|yes|
|Q7|no arm reaches half of the control's gain|.85|yes|

Brier score 0.117.

## What follows
**The stopping rule applies:** no further registered test that only adds kinds in this range. This constrains 1 to 12 kinds, plus the endless arm, for this network, these problems and 8,000 steps. **It does not rule out larger-scale diversity.**

## Deviations and limits
- The stamped scorer lacked the "uninformative" line; the written rule was applied through addendum 1. Both give the same verdict here.
- Seeds 2 to 5 ran on rented machines (addendum 2, stamped before any score). Addendum 2 promised the processor model of every run; Modal hides it, so it reads "unknown".
- The 16 kinds were known to the author. The verdict rests on five kinds, three of them time curves. One small network.
- Robustness runs at 32,000 steps (seeds 0 and 1) are under way. They cannot change the verdict.
