# Do extra loops add reasoning? And do learning histories leave interchangeable pictures? (24 December 2026)
*Questions: [Astra's, passed on by the owner](../../../research/directives/2026-12-24_ORDER_BLIND_AND_DEPTH.md). What is already published: [note](../../../research/prior_art/DEPTH_AND_HISTORIES.md). **Part 2 is registered** ([DEPTH1](../../../research/preregistrations/DEPTH1.md)); all else is exploratory. **Not yet reviewed.***

**Short answer.** One loop does not lose the order. It sees everything and cannot do enough with it at this width. More steps in a row are the cheap way out, more width a dear one: about ten times the calculation. Loops as such add nothing over ordinary depth.

## 1. The order-blind explanation, computed exactly
A solver that knows the symbols but not their order can reach **2,121,835 of 12,960,000 = .1637** with 4 symbols (.2739 with 3, .5417 with 2), not .0417: the 24 orders give about 15 different products, and symbols repeat ([count](../wait2/order_ceiling.txt), a second way of counting gives .163). Networks with one loop stay **below** that with 4 symbols (.08) and far above it with 3 (.98). Shuffling the symbols changes 87% of their answers; their wrong answers are no more often the product in another order than chance says (.24 against .24). *Control:* a network that only adds the symbols up never changes its answer and stays at its ceiling (.54 with 2 symbols).

## 2. Fair comparison (registered, scored once; 10 new networks per arm, settings frozen beforehand)
|arm|solves 4 symbols|median right|calculation per question|in training|
|---|---|---|---|---|
|one loop|0 of 10|.08|1|1|
|one loop, three times the training|0 of 10|.09|1|3|
|one loop, three times as wide|0 of 10|.34|2.9|2.9|
|three loops, reading the symbols each time|6 of 10|1.00|2.9|2.9|
|three different layers (ordinary depth)|9 of 10|1.00|2.9|2.9|
|**symbols read once, then three loops**|**10 of 10**|1.00|**1.2**|**1.2**|
|marks for the place, one / three loops|0 / 3 of 10|.05 / .82|2.4 / 3.4|2.4 / 3.4|
|A4 x Z5 (order matters, "solvable"), one / three loops|3 / 10 of 10|.86 / 1.00|1 / 2.9|1 / 2.9|

All four rules are met: depth beats width at equal calculation (9 of 10, p = .011), also when nothing can be read again (10 of 10), also without loops (10 of 10), and it is not a lack of training (10 of 10). *All six forecasts hit.*
- **Recover information? No.** Reading once is enough, and is the cheapest and surest arm.
- **Add reasoning? They add steps in a row,** and ordinary depth does so equally well (loops above depth in 1 of 5 networks that differ).
- **Make up for a limit? Yes, and the limit is width, not possibility** (exploratory, one network each): one loop reaches .86 at six times the width and **.99 at twelve times**, with ten times the calculation of the read-once network.
- **It is not only "order matters":** with A4 x Z5 one loop gets .86. *Its settings were not tuned, and a solver that sees only the part where order does not matter already has a floor there.*

## 3. How much depth for longer chains? (exploratory, one network per cell)
Smallest number of steps in a row that reached .95 (read-once network, inner state 64, trained up to that length): **3 symbols: 1, 4: 2, 5: 3, 6: 5** (45,000 updates for 5 and 6). With pairwise joining 2, 2, 3 and 3 would do. *Many curves were still rising, so these are upper limits set by training, not laws.* With a state twice as large, 5 symbols are again solved by 3 steps and 6 not by 4.

**Total work against steps in a row, with the joining order given** ([lines](merge.txt)): the same small joining layer used k - 1 times. Left to right needs k - 1 steps in a row, in pairs only log2 k; the total work is equal. Trained on up to 4 symbols, both are right in .98 to 1.00 on **64 symbols** (three networks each). So the step from "learned to 4" to "works at 64" comes from the *arrangement*, which we supplied. The networks of part 2 have fixed places and cannot even be asked longer questions.

## 4. Learning histories (exploratory)
- **"Practice chooses the wave" stands, and symmetry explains it.** Steps of seven are steps of one with every symbol x renamed 7x; that turns waves 3, 4, 5 into exactly 8, 9, 26. Forecast for a step never tried, 11: waves 11, 5, 21. Seen in four networks: 5, 11, 5, 5.
- **The pictures are interchangeable, after the right renaming only.** The inner state of one network, carried over by a linear map (fitted on five sixths of the symbols, tested on the rest), lets another network go on with its own practised steps. Of 29 renamings the best was the one forecast, the ratio of the practised steps, in **95 of 96** pairs with different practice. Share right .33, as good as between networks with the *same* practice (.35); without renaming .00, untrained donor .01, shuffled donor .01 ([lines](../hist/fresh.txt)). *.33 is far from perfect: ten symbols at a time are new to the map. My first forecast (ratio of the strongest waves) was wrong; the rule was changed after four trial networks and tested on twelve new ones.*
- **Transfer: matching helps, but tuning wins again.** At the old step size a task related to the practice (twice its step) takes 435 updates against 975 from scratch, in 12 of 12 networks; unrelated tasks gain nothing (1,130). With each side at its best step size, from scratch is as fast or faster in 36 of 36 (230 against 425 and 685), practice not even charged. No picture was better everywhere.

## What this says about the larger questions
- *Answer Geometry:* in this world the "different optimal representations" are one representation under different names. That is an exact symmetry of the task, not evidence for the Vagalinski Conjecture, which is about different problems.
- *HRLR:* knowing the renaming makes one network's state usable by another. Finding that renaming cheaply, instead of trying all 29, is a testable question.
- *Not shown:* anything about large models; what the steps compute inside; a law for depth against length.
