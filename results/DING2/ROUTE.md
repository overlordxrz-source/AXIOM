# ROUTE1: networks equal in form and accuracy, different in their first join, learn new tasks at different speed (25 December 2026)
*Question A of Astra. [Registered before](../../research/preregistrations/ROUTE1.md) · [design, pilot, tuning](../../research/designs/ROUTE.md) · [score](route1/score.txt) · [side numbers](route1/extra.txt) · raw `route1/`. Run once. **Not yet reviewed.***

**The pairs.** Eight pairs of networks compute a·b·c·d in the group A5 (60 elements, order matters). The two networks of a pair start from the same numbers with their codes in the same form (building block 3) and get the same amount of every kind of practice. Only the order differs: arm *ab* practises the short questions ab first, arm *bc* the questions bc first. The last third is the same for both.
At the end all 16 networks are 1.000 right, .98 to 1.00 of the final form is block 3, and both answer all short questions. But in 8 of 8 pairs arm ab joins ab first and arm bc joins bc first.

**The registered result: rule A1 is met.** New tasks: dab = d·(ab) fits arm ab, dbc = d·(bc) fits arm bc. The number I adds up how much longer each arm needs for the other arm's task; differences in ease between tasks and between arms cancel.
|tasks|I positive|p (exact, one-sided)|factor per arm|
|---|---|---|---|
|**d in front: dab, dbc (registered)**|**8 of 8**|**.0039**|**1.9**|
|d at the end: abd, bcd (exploratory, odds written before)|7 of 8|.0078|1.6|

So with form, start, amount of practice and accuracy held equal, **what a network practised first, visible in its first join, changes how fast it learns something new.**

**The effect is lopsided** (looked at after the result).
|median updates to .95 right|arm ab|arm bc|untrained start|
|---|---|---|---|
|dab|285|540|745|
|dbc|240|**85**|930|
|dac, fits neither|1,075|400|770|
|abd|50|40|–|
|bcd|55|**20**|–|

- Arm bc learns its own task 4 times faster than the other one. Arm ab shows no such difference with d in front (faster in 4 of 8), and a small one with d at the end (1.3 times). "Every route favours its own tasks" is therefore *not* shown for arm ab alone.
- Arm bc is also better at most other new tasks. *A guess, not tested:* its route a·(bc) joins once on the left and once on the right, the route (ab)c·d only ever adds on the right.
- **Old routes persist.** On the task that does not fit, 15 of 16 networks reach .95 without forming the needed product after the first step. They solve the new task along the old route. In arm ab this costs no more time than an untrained start would take (a quarter of it), so an unfitting route is mostly still a head start.
- With step .001 the interaction is the same (factor 2.2, 8 of 8).

**What it does not show.**
1. *That the join causes it.* The arms differ in what they practised first. The first join is the visible trace of that. Other traces of the same history could do the work.
2. *That any of this training is needed.* Both networks answer short questions already. Asked twice in a row, first ab and then d with the answer, they solve dab, dbc and dac at once with no training (1.000, [output](route/call.txt)). A system that may call itself beats every route here.
3. Anything about other groups, other forms, large models, or a system that chooses its own route.

**Forecasts:** #220 A1 (.88) yes; #221 arm bc faster on its own task in at least 6 of 8 (.9) yes, exactly 6; #222 the same for arm ab (.35) no; #223 the unfitting task slower than from an untrained start in both arms (.4) no; #224, #225 mirrored tasks (.8, .45) yes, yes.
