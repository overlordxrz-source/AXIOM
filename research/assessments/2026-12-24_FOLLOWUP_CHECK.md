# ChatGPT's follow-up of 24 December, checked
*Sent by the owner. [Their text and scripts](../external/2026-12-24_followup/AXIOM-followup.md) (read, not used). Own code: [feedback.py](../../experiments/followup/feedback.py), [strings.py](../../experiments/followup/strings.py); output [feedback](../../results/FOLLOWUP/feedback.txt), [strings](../../results/FOLLOWUP/strings.txt). Their results are now computed twice by separate programs. What I add (marked **new**) is not reviewed.*

**In short.** All of its results hold. Its strategy is better than ours by a factor of six to eight, and **new:** nearly the best possible. Its word example is rightly rejected. Its warnings on our text are accepted. No registered verdict changes.

## 1. Two worlds, only right or wrong seen: loss under 1.218 for ever
|loss against someone who knows the world|value|
|---|---|
|our greedy newcomer / our exploring one, 4,000 problems|400 / 7.5 to 9.2|
|**their strategy, any number of problems**|**below 1.218: confirmed.** Exact fractions to 120 problems, 1.21749632; the rest at most 10⁻⁸ by my own version of their tail argument. Simulated, 20,000 lives: 1.216 ± .011|
|**new: the best any strategy can do**|1.21740 at 120 problems, so from there on theirs is within .0001 of the best|

Their idea: test the informative candidate b while in doubt; if world 1 has become unlikely, try c, because one hit on c *proves* world 0. Ours never used that proof.
- **It is an average.** World 0 alone costs 1.90, world 1 alone .53; the worst of 20,000 lives lost 15.6.
- **"For ever" hangs on the impossible answer** (they say so). **New, numeric:** if c is not impossible in world 1 but merely rare, 1 in 100, the best possible loss keeps growing, slowly: 1.61, 1.77, 1.97 after 1,000, 4,000, 16,000 problems. With 1 in 1,000: 1.30, 1.45, 1.55.
- **For AXIOM:** it strengthens "choosing what to see closes the gap": asking well costs about one solution in all, asking badly one in ten for ever. It is about asking, not about inventing descriptions.

**Extended the same day.** ChatGPT, through the owner: from 240 problems on, its strategy is within about 2.165 · 10⁻⁷ of the best. **Confirmed:** at most 2.1645 · 10⁻⁷ ([code](../../experiments/followup/horizon.py), [output](../../results/FOLLOWUP/horizon.txt)). The strategy's loss is exact, the best possible is floating point. It holds for every later horizon because the best possible loss never falls as problems are added. Closed; no more digits needed.

## 2. The four-letter example and the word test
- **Confirmed:** abab takes three joins as a tree, two with a named part. All 254 two-letter strings up to length 7 agree with a second method. For aaabaab: 4 joins against 5 for both simple greedy orders; 4 of 14,400 programs, none with one changed word, one with two.
- **Word test:** their dictionary is not on this Mac. On another list that is, 206,176 words of 4 to 16 letters: 25,425 become shorter by sharing, and the better of two greedy orders is best on **all 25,425.** Same verdict: **rejected.**
- **New:** the reason is that words repeat little, not that sharing is easy. On two-letter strings both greedy orders miss the best more and more often: 8% at length 8, 18% at length 12. This does not reopen the world: whoever is allowed to name parts is searching in a fixed language (with nothing but right or wrong to go by; same obstacle in [GATES1](../../results/GATES/READING.md)).

## 3. Their remarks on our text
|remark|answer|
|---|---|
|payback: 3.75, 6.46, 11.17, 44.97 from the averages, we print 3.8, 6.7, 11, 44|**both right.** Ours is the *median over maps* of each map's own number (it stood only in the output's heading). Label added|
|"never" for one question depends on doing all the joining first|accepted; the text already limits it to that|
|"less than three exits" = "exactly two" only on maps without dead ends|accepted: equal on the maps tested, not in general|
|MAPS1: editing *suffices* for the scores; it does not show what the learner did inside; whole beating parts does not rule out learning *when* to transfer|accepted. The registered drop stands and covers this one method|
|"at most twice the draws" needs a fresh stream that is independent|holds in MAPS1, where the fresh chance per draw does not depend on the past; condition added for later use|
|pairs at equal size still not at equal cost|agreed, open|
|a control with re-dealt names at equal frequency|good; for the next world|
|MAPS1's raw records were not attached|they are in `results/MAPS/` (`carry_raw.txt.gz`, 0.9 MB, and the reviewer's `review_maps1/`); the owner decides whether to send them|

## 4. Not checked
The older literature it cites; its dictionary count on its own file; the numeric rows with a rare answer have no error bound (a grid twice as fine gives the same four digits at 4,000).
