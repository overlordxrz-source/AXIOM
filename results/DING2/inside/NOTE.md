# What is inside the CROSS1 networks (24 December 2026, exploratory, after scoring; nothing here was registered)
Each of the 48 networks of CROSS1 was replayed on question set 11, order 0 (same update of the jump as in the raw files: checked) and looked at every 50 updates. **All of this uses the hidden circle, which an outsider does not know.** "Wave f" = a pattern that goes round f times along the circle; waves 1 to 29 are all there are.

1. **~~Practice decides which representation is found.~~ This one kind of practice decides which representation is found** *(only steps of one were tried; other kinds are the next test)*. After practice in steps of one, *one* wave carries 75 to 96% of the answer pattern, and it is wave 3, 4 or 5 in 24 of 24 networks. The same 24 starting networks without practice end with 3 to 7 waves from anywhere (wave 3, 4 or 5 strongest in 2 of 24). ([table](waves.txt))
2. **A trace is there before the first direct question.** At the end of practice, when the two-loop network answers no unseen question, the read-out table already has the later winner as its strongest wave in 22 of 24 networks ("always say 4" would be right in ~~14~~ 15). It is faint: about 3 to 4 times the average wave. Without practice the later strongest wave is the strongest in the product of the three tables in 9 of 24 (chance 1 in 29): the known lottery of starting weights. ([table](trace.txt))
3. **The "slow" practised networks are not in the dark.** 211 and 212 answer half of the unseen questions by update 750 and 2,500 ~~and then stay at 70 to 90% for thousands of updates. About 90% of their wrong answers are the right answer's next neighbour on the circle.~~ and reach 95% only at 3,350 and 4,300. *Counted directly:* when half of the answers are right, 81 and 92% of their wrong answers are the right answer's next neighbour on the circle, one step off. Over all practised networks 46% are one step off and another 48% are at most two steps off on the winning wave, together 94% (blind guessing: 10%); without practice 5 and 15%. **A practised network that fails is nearly right.** ([table](near.txt)) So the 95% mark measures, after practice, how long the last sharpening takes, and without practice how long the whole climb takes. **The two arms of CROSS1 do not time the same thing.**
4. **"Jump" is too strong a word here.** Without practice accuracy climbs from 10% to 95% over about 1,700 updates.
5. **No hidden full answer found.** Making the rows of the read-out table equally long, or keeping only its best plane, uncovers nothing in a stuck network and spoils a good one ([211](rep211.txt), [203](rep203.txt)).
6. ~~**Rounding matters.** The same start, practice, questions and order, computed with another rounding, gave network 211 its 95% at about 1,900 instead of 3,350. So "same start" does not fix the time of the slow networks.~~ *Withdrawn as written: "about 1,900" was never measured (only 86% at 1,500 and 97% at 2,000 were seen), and the program was a different one.* What was then checked with the program of CROSS1 itself: see 7.
7. **The time is made during practice, out of nothing visible.** Checked with the program of CROSS1 itself ([grow.py](../../../experiments/ding2/grow.py), raw lines in [noise/](noise) and [twins/](twins); question set 11, order 0). Random noise of one part in a million was put on all weights either *after* practice or *before* it. Everything else (start, circle, practice, questions, order) stayed the same.

|network|time in CROSS1|noise after practice|noise before practice|
|---|---|---|---|
|203|550|550, 550|500, 500|
|204|800|800|650|
|206|1,650|1,600|3,600, 1,150|
|211|3,350|3,100, 3,400|6,050, 850, 6,000|
|212|4,300|4,000, 4,200|600, 600, 650, 650, 550, 1,800, none, none, none (within 4,000, where these runs were cut)|

   So the state at the end of practice fixes the time, and that state cannot be foreseen from the start: practice enlarges a difference of one millionth until it decides between 600 and more than 4,000 updates. **For CROSS1 this means: "the network's share .80" is not the share of the starting weights.** It also holds these accidents of practice. How much is start and how much is accident needs fresh starts and repeated practice (next test). *Limits: five starts, picked because they were already known, two of them for being slow.*
8. **Practice picks the family, the start picks the member.** In the starting weights, before any practice, networks that end with wave 4 already have more of wave 4 than of wave 3 than those that end with wave 3 (ranking .85, chance .50, p = .003; after practice .97). ([table](family.txt))
9. **A slow network is not simply one in which two waves tie.** Idea: two nearly equal waves in the tables block each other, and that makes the network slow. Not seen. Over the 24 practised networks a larger gap between the strongest two goes, if anything, with a *longer* time (rank correlation .28 to .39, p .06 to .18), and among the nine twins of 212 the ratio of wave 3 to wave 4 is 1.00 to 1.13 in the fast ones and 1.01 to 1.12 in the slow ones. What separates fast from slow twins is therefore elsewhere (body, table of the step numbers, memory of the optimiser) or not visible in these sums. ([table](tie.txt))

# Added in the evening: when does a nudge matter, and does it fade? (exploratory, ten used starts 401 to 410, `nudge.py`)
10. **Jolts.** While a network practises, its training jolts every 200 to 400 updates (the remembered squared gradients more than double within ten updates). The nudge of one part in a million shifts when the jolts come. ([lines](origin/nudge_time.txt))
11. **No single sensitive moment was seen.** Two nudges per start at each moment, compared with no nudge:

|nudge put on at update|change of the memory at the end (log2)|change of the time (log2, mean)|time changed at least twofold|
|---|---|---|---|
|0|2.18|.42|3 of 20|
|100|1.71|.35|3|
|300|1.50|.09|0|
|500|1.15|.33|4|
|700|.87|.12|1|
|end of practice|.00|.00|0|

   The effect on the memory falls steadily, as it must if a nudge needs time to grow. The times are too few to rank the moments. *Forecast "300 matters as much as 0" missed.*
12. **When practice goes on for 1,000 updates more, the jolts stay just as sensitive (1.68) but it hardly matters any more:** no time changed twofold, 0 of 30 runs were slow ([lines](origin/nudge_late.txt)). ~~Even with the memory wiped, ten of ten networks were faster than without the extra practice, 8 instead of 6 within 1,500. So something in the weights does settle with longer practice, after every answer in practice is already right.~~ *Corrected the same evening:* with the memory wiped, nine of ten were faster and one never got there in either case; 8 instead of 6 within 1,500 (`origin/late_wiped_*.txt`). A third arm, left out at first, had the memory shrunk to size 0: 3 of 10 slow. **So longer practice makes the outcome robust when the network keeps its own memory; whether the weights themselves settle is open.** In 5 of 10 starts the nudge at update 1,000 came before practice had met its stop rule, so this was not a nudge to a finished network. *What settles was not looked at. The extra practice costs calculation too: 1,000 practice updates count as about 190 direct ones.*
13. **Slow networks were mostly stopped long after the last jolt:** 20 of 38 states stopped more than 300 updates after it were slow, 13 of 92 stopped earlier. (States of the same start are not independent.)
14. **Double precision:** see [the reading](../READING.md); the jolts stay, but changing the precision shifts them just as a nudge does. *Forecast (an even bet that they vanish) missed.*
15. **Limit of all items above:** they hold for step size .001 and decay 1. With well-chosen settings this world is learned in about 70 updates with hardly any wait, so they describe a badly set training, not learning in general.
