# MAPS1: can a system tell from its own experience which part of it to carry over?
*Written and committed on 24 December 2026, before any run of `carry.py`. Follows [the check, 4c](../assessments/2026-12-24_OUTSIDE_REVIEW_CHECK.md). Toy, exploratory world, but rules fixed beforehand.*

**Question.** Last night a practised rule-builder carried over two things at once: what to *do* (helped a little in every language) and *when* to do it (mostly harmed). Can the system see that difference itself, using only its own finds, and does that make its whole life cheaper?

**World** ([code](../../experiments/maps/kinds.py), [counts](../../results/MAPS/kinds.txt), known before this text): ten kinds of map rule = number of exits (2, 3, 4) × what must be preserved (shortest way, smallest worst step, widest narrowest step), plus dead ends. In "=" only no rule solves two kinds. Blind luck: 1 draw in 6 to 9 for dead ends, 1 in 2,900 to 4,600 for the others. Every rule was tried, so chances of success are exact.

**One life** = all ten kinds in some order. Draw until a rule works; learn from its words; *wipe the rule*; next kind. **The bill is all draws of the life:** practice is not free and not counted twice. Unit of the statistics: a life. Only draws are charged; checking and choosing strengths are not (they are reported as a limit).

**Arms.** *fresh*; *everything* (all word frequencies, fixed strength); *whole* (one strength for everything, chosen by its own experience); **parts** (a strength per word group, chosen the same way from the same menu); *half* (random half of the groups); *hedge* (half fresh, half everything); *edit* (keeps the stored rules and redraws places in them: capability 1 with editing, the strongest other explanation); *told* (sees the answer, upper limit). "Chosen by its own experience": the strength that best predicts each kind's find from the finds of the *other* kinds. Nothing else is tuned.

**Cells.** 3 languages × 2 ways of bookkeeping (sign and number separate, or one pair) × 4 worlds: random order (main), ordered in blocks by exits, in blocks by goal, and **scrambled** (control: every kind has private names for all words, so nothing is shared). 200 lives each, seeds 0 to 199.

**What counts, fixed now** (ratio of mean bills, lives resampled, 95%)
|question|yes|no|
|---|---|---|
|A. Does experience pay at all, everything charged?|parts / fresh below 1 in all six main cells|not below 1 in three or more|
|**B. Does telling the parts apart pay?**|parts / whole below 1 in all six main cells, and below .95 in at least three|not below 1 in three or more|
|C. Is it more than stored rules, edited?|parts / edit below 1 in all six|not below 1 in three or more|
Anything between: mixed, no claim. **Broken, nothing is read,** if in the scrambled control parts / fresh lies below .95 in any cell.
**Stop:** if B is no, this way of telling parts apart is dropped, not tuned.

**What a yes would not mean.** I built the kinds so that "when" and "what" vary separately; that favours *parts*. The word groups are given, not found. By the four capabilities the learner reorders a search over programs, so at most 2, with an ingredient of 4 (which experience improves the *next* search). One small world.

---
**Added after the run (24 December 2026); nothing above was changed.**
- *Mistake in the registration:* with "=" as the only sign, the two ways of bookkeeping are the same, so there are **five distinct main cells, not six.** The answers are the same counted either way.
- *After [review](../reviews/REVIEW_MAPS1.md):* the arm *edit* was not "the strongest other explanation", as said above. It had to redraw a formula as a whole. An editor that changes single words beats *parts* in all five cells, so C is "yes" only against the registered arm and **no conclusion is drawn from it.**
- *A: yes. B: no, dropped. C: yes as registered.* The rule for "broken" did not fire. It looked at one side only: in the scrambled control the self-chosen strengths made life 3 to 4 times *dearer* than starting fresh. Reading: [the check, 4d](../assessments/2026-12-24_OUTSIDE_REVIEW_CHECK.md).
