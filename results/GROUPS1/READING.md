# GROUPS1: result (1 January 2027), [reviewed](../../research/reviews/REVIEW_GROUPS1.md): stands with caveats
[Registration](../../research/preregistrations/GROUPS1.md), one run on the unseen files ([log](fresh.log)), control ([log](fresh_shuffled.log)). 3,000 groups of ten problems from 217 files.

|way of choosing the group|share of needed facts that repeat|
|---|---|
|sees the needed facts|.469|
|**grown by likeness of statements to the whole group**|**.295**|
|next nine in the file|.284|
|likeness to the first problem only|.258|
|by lot from the same file|.146|

|| needed | came out | |
|---|---|---|---|
|G1|share of the room above 0|+.058 [+.015, +.099]|holds|
|G2|at least .10|.058|**fails**|
|control|upper end below .05|−.021 [−.037, −.010]|in order|

**By the rules: yes, but little.** Forecasts: all four right (G1 yes, G2 no, first problem alone below file order, control in order).
**What I read out of it:** natural questions do come in groups: neighbours in a file share far more than problems by lot from the same file (.284 against .146). ~~People's order already holds most of what can be foreseen here. Likeness to *one* question misleads; likeness to the *group* helps a little.~~ *Withdrawn after the review, see below.*
**Not shown:** that a better chooser could not do more; that shared facts save work.

## After the review
**Fair sentence (one library, the Lean core):** neighbouring theorems share many needed facts: .28 of needs repeat in ten neighbours, .15 in ten by lot from the same file. Choosing the ten by likeness to the whole group plus nearness adds about .05 of the room on average, with no gain seen in sequences. A chooser trained on other files got .08, not clearly more.

|the reviewer's test|share of the room|
|---|---|
|all 16,445 unseen starts|+.051 [.017, .082]|
|a better all-knowing chooser as the top|+.050 [.015, .086]|
|no nearly equal statements (.8)|+.033 [−.003, .068]|
|sequences only|+.007 [−.058, .063]|
|learned chooser, one test|+.077 [.049, .103]|
|statements only, no places|level with file order|

- **Withdrawn: "order holds most of what can be foreseen".** No chooser tried got much beyond order; that is no bound on what can be. Statements alone do as well as order.
- **Withdrawn: "likeness to one question misleads".** It is weaker than order, but far better than lot in the same file (+.126 overlap).
- "Likeness to the group helps" only together with nearness.
- A tilt, not a rule: 111 files up, 94 down, the middle group gains nothing.
**Not shown:** that groups save work; anything beyond this library. **Open:** choosers that read the full statement (the record keeps only which symbols occur).
