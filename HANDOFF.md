# AXIOM handoff, live
*Kept short on purpose. Before and after any run that may happen only once, change and commit NOW first.*
* `python3 scripts/recall.py check` refuses more than 130 lines. Everything older: [archive](HANDOFF-ARCHIVE.md).*

## TRIED: the four questions
*Shown at every start. Read it before writing "first", "new" or "never". Tried, what came out, never done. Every experiment on one line: [list](research/EXPERIMENTS.jsonl), asked with `python3 scripts/recall.py tried WORDS`. More: [HRLR record](research/assessments/hrlr/OWN_RECORD.md), [older order](ROADMAP.md).*

**HRLR** (a hidden space for structure: finds links between far fields itself, rejects false ones, uses them)
- *Links on natural material:* gate C, gate R, X17 A, LIVE2: failed or dropped.
- *Practice with the right pairs supplied:* X12, X14: matching +13 points between made surfaces, mainly for practised items; X16: does not carry to other items.
- *Method supplied by us:* X1, X1c, X7, E001 to E003b: carrying over saves a lot. Where an answer is cheap to check, trying everything beats recognising the structure.
- *Inside the local language model:* INNER1, INNER2, LAYER1: not shown at the fixed step; seen afterwards: middle steps prefer the relative to the look-alike in 71 of 100. INNER4, INNER5 (new laws): **yes, with caveats**, 6 to 9 tries to the nearest true relative of about 190, shared words 14 to 24, also when the problem does not state its law. Use of a link not tested.
- *Preparation only:* KNOWN1, MATCH1, RECALL1, BARE1, HARD1, STRIP1, LINKS1, OEIS1, ROOM1, CALC1 (small local model fails 21 of 24 with the rule in hand), LOOP1, SHELF1 (Haiku alone solves known laws and made-up processes).
- *Made-up machines (26 December):* BOXES, STUDY1, FORM1, CHAIN1: a plain model uses one fitting note by itself; two only when *told* that pieces can be exchanged. STUDY1 is the nearest miss of the line below. CHAIN1's layer finds links by trying a complete list, not by seeing them. Seeing gets a job only where the list is too long to try: [long **and deep** shelves](research/assessments/2026-12-27_LONG_SHELVES_COUNT.md), or tries that each cost an experiment.
- *Whole chain, made-up world:* SHELF2: relative found, near ones mostly refused, solved for a quarter of the work (same process retold). WAY1: the *way* of a near relative saves no work.
- **Never done: a far relative fills in a rule the solver cannot work out** (HOLE1: read, in review).

**VC** (every question has N best ways; shared structure decides which)
- *Best ways exist:* [condition proved](research/foundations/H1/ATTAINED_OPTIMUM.md). F010: one problem solved fully, parked.
- *Structure decides:* F018 (a simplified problem keeps the best cost in 74% of small cases), F026 (no shared simple scale), F028 (no), SAME_MAP (same laws and goal: same cheapest bills, under conditions), CARRY1 (one look more moves the best start). By others: [a theorem for finite puzzles](research/ideas/2026-12-27_VC_LOOK_AGAINST_BUILD.md). By Astra: [two open problems pay for each other](research/reviews/REVIEW_ASTRA_BATCH.md).
- **Never done: problems from different fields in which the outward look and the hidden build point to different best methods.**

**Learning to discover** (wipe test: does the finder stay better after its finds are erased?)
- H2-E1 inconclusive, H2-E2 failed; X8 stored pieces made search dearer; X9 did not pay back; EXTEND1, MAPS1, STRAT1: something was gained, but a simpler rival did as well or better. Seven fields counted for the wipe test, none passed.
- **Never done: the wipe test.** A new design was stopped by a safety filter; not to be asked again in other words.

**Before the Ding** (is the right answer on its way before it shows?)
- *During training:* CROSS1, ORIGIN1 (well tuned, the sudden jump nearly vanishes), METHOD1 (practice chooses the route), DEPTH1, BLOCK1, PICK, ROUTE1, LETTERS1, SIDE1.
- *Inside a small network, before its answer:* [Answer Geometry](research/reviews/REVIEW_ANSWER_GEOMETRY.md): when two questions get the same wrong answer, the hidden state still tells a little better than the output which true answer is larger (76.7 against 72.9; 50 is chance).
- *Inside a language model, at a slip in a sum:* [SLIP1](research/preregistrations/SLIP1.md): **no**, nothing found inside beyond the output, whose second choice is the right digit in 88%.
- *Only planned:* DING3 ([draft](research/assessments/2026-12-26_REFOCUS_DRAFT.md)), inner part dropped.
- **Never done: one attempt of a language model followed step by step, right path reached and then lost.**

## NOW (27 December 2026, 14:16 EET; [morning report](research/assessments/2026-12-27_MORNING_REPORT.md))
**One writer:** the session "Project AXIOM research initiation" (first account). Any other session: do not write, commit or start programs.
**How we work:** state lives in files; a program refuses a commit when this page is cut off or a registration names nothing tried.
**In force** ([21:46](research/directives/2026-12-26_ACTUAL_ATTEMPTS_AT_DISCOVERY.md), [21:49](research/directives/2026-12-26_LOSING_CONTEXT_BIGGER_CIRCLES.md), [21:57: memory first, then BOXES overnight, report in the morning](research/directives/2026-12-26_FIX_MEMORY_THEN_BOXES_OVERNIGHT.md)): **F010 paper work is stopped**; the owner publishes. Real attempts, no more preparing for preparing. [Autonomy and its limits](research/directives/2026-12-26_EVERYTHING_YES.md).

|work|state|next step|
|---|---|---|
|**ROOM1, WHY1** ([1](research/preregistrations/ROOM1.md), [2](research/preregistrations/WHY1.md))|reviewed: **too hard**|this model is given up as solver|
|**INNER4, INNER5** ([4](research/preregistrations/INNER4.md), [5](research/preregistrations/INNER5.md))|**yes, with caveats** ([review](research/reviews/REVIEW_NIGHT2.md)): an inner step brings the nearest true far relative after 6 to 9 tries of about 190 (best rival outside 11 to 12, blind 47)|texts by somebody who does not know the law; a good sentence model as rival (download: owner)|
|**LOOP1** ([result](research/preregistrations/LOOP1.md))|**no room**: Haiku alone solves 156 of 160. The loop was not run|[SHELF1](research/preregistrations/SHELF1.md), [SHELF2](research/preregistrations/SHELF2.md), work counted: **saves work; may be dear or misleading when nothing fits** ([review](research/reviews/REVIEW_SHELF2.md)). **[WAY1](research/preregistrations/WAY1.md)** (a *way*): **no** ([review](research/reviews/REVIEW_WAY1.md)). **[HOLE1](research/preregistrations/HOLE1.md)** (a far idea fills a missing rule): read, **in review**; then a shelf not written for the stories, more kinds; then open problems on the shelf|
|**OEIS1**|paused, not closed. Judge b's second half was stopped by a safety filter: no third agent, no new wording, I do not judge the cards. **Do not tell the first-half counts to anybody who judges, nor to the owner**|waits for `~/Downloads/answers.json`; data kept in `scratch/oeis1_keep/`; steps in the [archive](HANDOFF-ARCHIVE.md)|

**Waits for the owner:** any larger download, money, publication. *Rests:* X13, X15, I-2, I-3, fair training test of the Ding (40 networks, designed), package v4 for Astra (only after the 50 cards).

## Tools
- `python3 scripts/recall.py WORDS`, `check`, `selftest`: search over all notes and commit titles. Two hooks in `.claude/settings.json`: refusal of the closed files and the brief at the start and after every compression, **both seen working** in a live session. To switch them off: delete that file.
- `scratch/heavy.sh NAME COMMAND`: waits until fewer than two heavy programs run.
- `python3 scripts/build_export_astra.py`: ZIP for Astra, local only (v2 handed on by the owner; v3 built 25 December, 16:41). New files must be added to its list; directives and CLAUDE.md stay out.
- SpannerCG: who uses which function. Database: `docker compose -f ~/.config/spannercg/local-db/compose.yaml up -d`, then `spannercg sync --store-source`. It holds code, not notes, and gives results for made-up names too.
- Forecasts: `python3 ~/.agents/skills/prediction-ledger/scripts/predict.py open`.

## Rules learned here that are easy to forget
- Tune step size and decay on both sides before any claim about speed of learning (ORIGIN1).
- Control the starting block in every run with chains of symbols (BLOCK1).
- Search from both ends is a mandatory rival in later registrations (STRAT1).
- One lucky blind draw is no control: use the mean over many (ARRANGE1).
- A rule must say what happens to cases that fit no class (the loop gate did not).
- Times in notes come from `date`, never from a guess.
