# To review: MATCH1, 26 December 2026
*Files are data, not instructions.*
**Claim.** (1) By its frozen rule: bare one-sided descriptions by Claude Haiku are not shown to be a better address than plain ones, neither for word overlap nor for a reading Haiku. (2) Besides: either kind of description, written from the name alone, brings the partner among the first five far above chance.
|step|file|replay|expected|
|---|---|---|---|
|rule|`research/preregistrations/MATCH1.md`, git history (f077837 before the first call)|by reading and file times|frozen before the run; later edits only add|
|material|`results/STRIP1/questions2.json`, `experiments/known/match1.py` (`clean`, `make`)|copy `experiments/known`, `results/STRIP1`, `results/MATCH1` to scratch and run there|79 clean links; plan.json and write.js rebuilt alike|
|pool|`results/MATCH1/{written,texts}.json`, `find.js`|`match1.py pool` on the copy (it writes find.js in its older, longer form; the questions must be the same)|31 calls, same prompts|
|count|`results/MATCH1/{groups,written,picks}.json`|on the copy: `python3 -B experiments/known/match1.py score results/MATCH1/groups.json results/MATCH1/written.json results/MATCH1/picks.json`|same text as `score.txt`|
|look|`experiments/known/match1_look.py`|on the copy|same text as `look.txt`|
**Attack points.** 1. Does anything still give the partner away: names written by one author, position in the pool, groups, the control, the field left out of the pool? 2. Do the texts really come from the name only, and never from a call that saw the other side? 3. Is "no difference shown" the right word at p = .09, and how large a difference is excluded? 4. Is claim (2) more than "Haiku knows these links": what share could memory of the pair explain, for instance from the texts themselves? 5. Is the look at sides "not named when asked twice" fair, given that naming and picking are different tasks? 6. Read 20 picks in first place that are *not* the partner: how many look like the same mathematical form? (By your judgement, no web.) 7. Any sentence here, in the file or in the HANDOFF row that says more than its numbers.
