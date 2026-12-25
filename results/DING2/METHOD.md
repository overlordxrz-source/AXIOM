# Does practice choose the method? (24 December 2026)
*Registered part: [METHOD1](../../research/preregistrations/METHOD1.md), 48 new networks, run and scored once ([reader output](method1_read.txt), raw files `method1/` committed unread). Exploratory part: `joins/`. Reviewed by a fresh agent: [report](../../research/reviews/REVIEW_METHOD1.md), [its programs and output](method1_review/). M1 and M2 confirmed; corrections struck through or in italics.*

**Short answer.** Yes, in this small world. Networks that give the same right answers to a*b*c*d get there by different routes, and what they practised beside it decides where the route begins. The price we expected for the longer route did not show.

## How a method is read
The inner state is moved from "this pair's product is g" to "it is g'", and the network goes on. If the answer becomes the right one for g', the product was *used*. On four networks whose order of joining we had built in (left to right, or in pairs) the test is right without exception: 1.00 where the product is used, .00 elsewhere ([lines](joins/)). It also shows that *readable* is not *used*: a left-to-right network still carries ab after its second step (read .98) and no longer uses it (.00).

## Registered result
|practice beside the 4-symbol questions|steps|solved|first join among the solved|
|---|---|---|---|
|left pair ab|3|7 of 12|ab 6, ab and cd together 1|
|middle pair bc|3|9 of 12|**bc 8**, not identified 1|
|left pair ab|2|7 of 12|ab and cd together 6, not identified 1|
|middle pair bc|2|6 of 12|not identified 6|

- *"Not identified" does not mean "not used": the test misses a product that is stored in a form depending on the other symbols.*
- **M1, practice chooses the method: yes.** Middle first in 8 of 9 after middle practice, in 0 of 7 after left practice (p = .0007). After bc, four of the eight attach a next, four attach d; all eight cleanly (1.00). *Without selecting the solved networks it is 8 of 12 against 0 of 12, p = .0007. The reviewer also built the control we lacked, a network that joins bc first by construction; the test names it correctly. The ninth (seed 512) also uses bc (1.00) once a and d are held fixed; none of the seven left networks does (reviewer). "ab first" against "ab and cd together" is a matter of degree; "bc or not" is clear.* **Pairs, added 25 December (Astra's remark, [checked](../../research/reviews/CHECK_ASTRA_25DEC.md); descriptive, chosen after the result):** left and middle practice share their starts, so they can be compared start by start. In all six starts where both networks solved the task, the first join changed with the practice (p = 1/64). Over all 12 starts, nothing selected: middle join only after middle practice in 8, only after left practice in 0, p = 1/256.
- **M2, the middle route needs more steps: not shown** (7 against 6 of 12, p = .50; forecast at 55%, missed). *My reasoning was faulty: one step can join three symbols, which we knew from DEPTH1, so bc first and then a*(bc)*d fits into two steps.* ~~What these networks do is open: bc is readable after the first step (.68 to .97 in five of six) but moving it hardly changes the answer (.02 to .09).~~ *Withdrawn: they do use bc. The registered test moved it by an average over all a and d; with a and d held fixed, moving bc gives the right new answer in .99 to 1.00, in all six solved networks (reviewer). Whether they join bc before anything else is open. The count hangs on the threshold: 7 against 6 at .95, 7 against 8 at .93. It is readable in six of six, not five.*

## Exploratory
- With mixed lengths starting at the left, ~~7 of 8 networks learned (one at .85)~~ *6 of 8 learned by the .95 rule (the others .85 and .11)*; all join ab first; one goes on strictly left to right, one works in pairs, the rest cannot be told after the first step.
- Four-symbol questions alone: 0 of 4 learned in 15,000 updates. ~~The short questions are what makes the long one learnable.~~ *Only four networks and half the updates of the registered run.*

## What it means, and what not
- **Different ~~learning histories~~ *practice* can leave different working methods for one task, at equal accuracy.** *In the registered run the practice went on to the last update, so past and present practice were not separated. The word "histories" rests on the reviewer's exploratory switches: after 15,000 updates of the other practice all 6 networks with a clear first join kept it; a seventh was unclear before and after. A solved network makes almost no errors that could push it off its route, so this is weak pressure.* This is not the renaming of the wave result: turning the order round exchanges left with right, but nothing turns the middle into an end.
- *Not shown:* that one method transfers better or costs less; that a system can choose its own method. *Expected in part:* a network taught bc has bc at hand. What was open is whether it builds the long answer on it although ab with cd was ~~equally~~ possible *(equal ease was not measured). In three-step networks the short and the long question use the same inner product.*
- *Open rival:* the practised pair may simply be the foothold that makes the long question learnable. With both pairs practised from the start, two networks joined ab and cd, one bc, one was unclear (reviewer).
- *Limits:* one group, one size, practice at two places, only solved networks can be judged (16 of 24), and a method that mixes symbols early stays "not identified".
