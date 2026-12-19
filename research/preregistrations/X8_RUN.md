# X8 run protocol (2026-12-19), fixed before any library, transfer or cache arm touches a held-out family

It implements [X8_DESIGN](X8_DESIGN.md), [X8_ADDENDUM](X8_ADDENDUM.md) and [X8_ADDENDUM2](X8_ADDENDUM2.md). Those files are unchanged.

**Code:** [arms.py](../../experiments/x8/arms.py), [run_arms.py](../../experiments/x8/run_arms.py), [run_conventional.py](../../experiments/x8/run_conventional.py), all at the commit stamped with this file. The DSL, training families and held-out families are the frozen files.

## Already known before this protocol (disclosed)
- The expressibility gate, and plain (no-library) searches at other seeds: H3 found at 35,891 evaluations, H4 nothing exact up to size 8, H6 nothing up to size 10, T7 found at 77,096, T5 not found up to size 11.
- The told-library count: T5's and T7's reference fragments together reach H3 in 20,179 evaluations, under a different size cap.
- One training-only dry run in the order T1 T2 T7 T3 T4 T6 T5 ([output](../../results/X8/counts/dev_arms_training.txt)). After T1 and T2, every library arm failed on T7 within 200,000 evaluations, while plain search needed 77,220.
- Held-out results for the library, nearest-source, flat and cache arms are **not** known, except the told and G1 counts above (size ≤ 7).

## Settings
- Budget 200,000 evaluations per family and arm. This is the engine's default, set before the held-out families existed. Size cap 10, chosen from training only, because T7 needs 10.
- Validation: 5 instances at n = 7. **New:** a candidate that passes is confirmed on 30 more instances (n = 5–7). All of these evaluations are charged, and a failure counts as a false accept and the search goes on. The reason is the false accepts found at the gate. It applies to every arm.
- Audit, invisible to all arms: 300 fresh instances at n = 8–15 (H5: 40 at n = 8–9) against the textbook optimum.
- 5 curriculum orders, seeds fixed in the code. Held-out families are tested at checkpoints 4 and 7. Checkpoint 0 is the plain arm.
- Ordered arms score at most 2,000,000 candidates per size level. Any level that hits this is flagged.

## Arms
plain · L-norel · L-rel · L-cooc · L-rand · L-random (random fragments of the same sizes) · L-flat (whole stored rules plus one edit) · NN (nearest source plus one edit) · cache (same signature, renaming only) · S-train · R-feat · S-full · HiGHS and told rule (separate script).
- L-rel scores a candidate by learned (parent, slot) → child counts, with derived-from links at half weight. L-cooc uses the same counts without parent or slot. L-rand permutes the children over the edges.
- **Deviations from the addenda, declared now.** L-flat cannot hold "the same number of entries", because only as many whole rules exist as families were solved. L-flat, NN and cache do not search. Their full cost is their tries plus plain search when they fail.

## Measures
- **Primary (addendum 2):** total evaluations to the first verified program on held-out families that are expressible and not disguised copies, L-rel against L-norel. After the gate this is **H4 only**. A family where both arms run out of budget is a tie and supports nothing.
- **Secondary, reported separately and never added to the primary:** the same contrast on H3. Addendum 2 excludes H3 as a disguised copy. Correction 1 in the reading says it is a copy for S-train only, and a recombination for DSL arms. Its plain cost was seen before this protocol.
- **Longitudinal:** cumulative training evaluations for each arm against plain, with failures charged what they spent; cost of the k-th family; families found.
- Maintenance operations, candidates scored, false accepts and audits, each reported on its own.

## Forecasts
|#|statement|p|
|---|---|---|
|F1|no DSL arm finds H4 in any order or checkpoint, so the primary contrast is empty|.95|
|F2|no DSL arm finds H2, H5 or H6|.97|
|F3|plain search finds H3 in 5/5 orders|.9|
|F4|L-norel at checkpoint 7 finds H3 within budget in at least 3/5 orders|.25|
|F5|L-rel uses strictly fewer evaluations than L-norel on H3 at checkpoint 7 in at least 4/5 orders|.2|
|F6|S-train solves H3 in 5/5 orders for under 100 evaluations|.95|
|F7|**experience makes discovery dearer**: L-norel's cumulative training evaluations exceed plain's in at least 4/5 orders|.8|
|F8|L-rel's cumulative training evaluations are strictly below L-norel's in at least 4/5 orders|.3|
|F9|every order in which L-norel knows T2 before meeting T7 ends with T7 not found by L-norel|.85|
|F10|no library, NN, flat or cache arm solves any held-out family that S-train does not|.93|
|F11|some accepted program fails its audit|.1|

## What each outcome means
- If L-rel does not beat L-norel in at least 4/5 orders (primary), "the relations themselves add intelligence" is **not supported in X8**.
- If F7 holds, X8 shows that storing more knowledge, with no model of when it applies, raises the cost of later discovery. That is a negative for this form of HRLR memory, and it would motivate X9. It says nothing about better forms.
- A tie at the budget is never reported as evidence that a family cannot be expressed or learned.
