# Is it worth holding several forms of one solution? (25 December 2026, exploratory)
*[Design and stop rule](../../research/designs/PICK.md), fixed before the first run. [Program](../../experiments/ding2/pick.py); output [hand-made](pick.txt), [trained](pick_trained.txt), [fair single-form rival](pick_fair.txt), [same, trained](pick_fair_trained.txt). Reviewed by a fresh agent: [report](../../research/reviews/REVIEW_PICK.md), [its programs](pick_review/). Numbers confirmed, explanation withdrawn.*

**Short answer after review.** Not shown. **One form with a better (curved) reader does better than all four forms with a straight-line reader:** block 3 alone .82 on A and .74 on B, against .70 and .71. A blend whose weights are fitted on the same examples does as well or better too (.80, .70). So the test showed that our straight-line reader was weak, not that several forms are needed. *(The curved reader was tried after the results were known.)* The line stops here.

~~**First version.** Yes, in a small and limited way. If a new question comes with few examples, a learner that holds all basic forms of the group and picks one by checking itself on the same examples does better than a look-up table and better than any single form, without being told which form fits. A learner that may search the group's structure directly is much better on questions that have such a structure.~~

Share right over all 60 elements, 40 random examples (guessing the seen ones alone gives about half):
|questions|table|one form + table (best)|**all forms, picked**|all forms blended|search over subgroups|
|---|---|---|---|---|---|
|A: classes of a random subgroup (14 questions)|.52|.62|**.69**|.52|**.93**|
|B: made inside one block, no subgroup (12)|.59|.64|**.70**|.61|.59|
|C: shuffled, control (4)|.56|.54 to .56|.55|.57|.56|
|A, forms taken from four trained networks|.52|.57|**.60**|~~.52~~ .54|.93|
|B, same|.60|.64|**.65**|~~.62~~ .60|.60|

*The struck values had blended the hand-made forms by mistake; the new ones are the reviewer's, equal weights (.64 and .66 with fitted weights). "Blended" had fixed, untuned weights everywhere. For the exact forms A is really 7 different questions, left and right count the same. The committed program stopped on one line and was repaired before the first output; the trained and the single-form runs were added after the first result.*

- Stop rule (table beaten by .10 on A and on B): not triggered, +.17 and +.11. With trained forms +.08 and +.06, **below** the .10 I had forecast.
- The gain on A comes almost only from orders 4, 10 and 12, whose answers lie in few blocks. For order 2 there is hardly any, for order 5 picking is slightly worse. *The gain of several forms over the best single one hangs on order 12: .074 with it, .013 without.*
- *Trained forms* are the mean inner state per own answer over 24,000 questions: that costs runs, no labels. They are rougher than the exact ones. The best single form on A changes the gain to only +.03.

~~**What it means.** Several truly different forms of one solution can be worth more than one, because an unknown question may fit any of them. This is the first positive sign here for "multiple optimal representations".~~ *Withdrawn: form 3 alone determines the others, a curved reader can get them out of it.* *Limits:* B was built block by block, which decides one form against several in advance; one group; g known without error; the gain disappears with more examples (.96 against .94 at 160); choosing among representations by held-out examples is a standard method; the rule search shows that knowing the right *kind* of structure beats holding forms.
