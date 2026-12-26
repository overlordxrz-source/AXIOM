# AXIOM handoff, live
*Kept short on purpose. Before and after any run that may happen only once, change and commit NOW first.*
* `python3 scripts/recall.py check` refuses more than 130 lines. Everything older: [archive](HANDOFF-ARCHIVE.md).*

## TRIED: the four questions
*Shown at every start. Read it before writing "first", "new" or "never". Tried, what came out, never done. More: [HRLR record](research/assessments/hrlr/OWN_RECORD.md) (up to 25 December), [all lines](ROADMAP.md).*

**HRLR** (a hidden space for structure: finds links between far fields itself, rejects false ones, uses them)
- *Links on natural material:* gate C, gate R, X17 A, LIVE2: failed or dropped.
- *Practice with the right pairs supplied:* X12, X14: matching +13 points between made surfaces, mainly for practised items; X16: does not carry to other items.
- *Method supplied by us:* X1, X1c, X7, E001 to E003b: carrying over saves a lot. Where an answer is cheap to check, trying everything beats recognising the structure.
- *Inside the local language model:* INNER1, INNER2, LAYER1: not shown at the fixed step; seen afterwards: middle steps prefer the relative to the look-alike in 71 of 100.
- *Preparation only:* KNOWN1, MATCH1, RECALL1, BARE1, HARD1, STRIP1, LINKS1, OEIS1, ROOM1.
- **Never done: one run in which a system finds the link itself, throws out a false one and solves something with it.**

**VC** (every question has N best ways; shared structure decides which)
- *Best ways exist:* [condition proved](research/foundations/H1/ATTAINED_OPTIMUM.md). F010: one problem solved fully, parked.
- *Structure decides:* F018 (a simplified problem keeps the best cost in 74% of small cases), F026 (no shared simple scale), F028 (only a generic shape crossed fields), SAME_MAP (same laws and goal: same cheapest bills, under conditions), CARRY1 (one look more moves the best start).
- **Never done: problems from different fields in which the outward look and the hidden build point to different best methods.**

**Learning to discover** (wipe test: does the finder stay better after its finds are erased?)
- H2-E1 inconclusive, H2-E2 failed; X8 stored pieces made search dearer; X9 did not pay back; EXTEND1, MAPS1, STRAT1: something was gained, but a simpler rival did as well or better. Seven fields counted for the wipe test, none passed.
- **Never done: the wipe test.** A new design was stopped by a safety filter; not to be asked again in other words.

**Before the Ding** (is the right answer on its way before it shows?)
- *During training:* CROSS1, ORIGIN1 (well tuned, the sudden jump nearly vanishes), METHOD1 (practice chooses the route), DEPTH1, BLOCK1, PICK, ROUTE1, LETTERS1, SIDE1.
- *Inside a small network, before its answer:* [Answer Geometry](research/reviews/REVIEW_ANSWER_GEOMETRY.md): when two questions get the same wrong answer, the hidden state still tells a little better than the output which true answer is larger (76.7 against 72.9; 50 is chance).
- **Never done: one attempt of a language model followed step by step, right path reached and then lost.**

## NOW (26 December 2026, 21:55 EET)
**One writer:** the session "Project AXIOM research initiation" (first account). Any other session: do not write, commit or start programs.
**In force** ([21:46](research/directives/2026-12-26_ACTUAL_ATTEMPTS_AT_DISCOVERY.md), [21:49](research/directives/2026-12-26_LOSING_CONTEXT_BIGGER_CIRCLES.md)): **F010 paper work is stopped**; the owner publishes; Astra's two last wordings and Novak 1995 wait in her `F010-final-review.md`. ROOM1 and WHY1 finish as registered. Then real attempts, no more preparing for preparing. Every piece of work says what we now know about reasoning that we did not know the day before. [Autonomy and its limits](research/directives/2026-12-26_EVERYTHING_YES.md).

|work|state|next step|
|---|---|---|
|**ROOM1** ([rule](research/preregistrations/ROOM1.md))|146 of up to 384 tries saved, none read. Pauses itself below 15% battery on a weak charger, goes on at 30%|at the end: `room.py doubtful`, a fresh agent reads the unclear ones, resume, `room.py read`; then [WHY1](research/preregistrations/WHY1.md) (`why.py pack`, two fresh sorters, `score`), review|
|**Next attempt, one only: BOXES** (HRLR; idea, not registered)|A solver may poke an unknown machine a few times and must say what it does after a million steps. Nobody tells it that a relative in another field exists. A twin looks the same, but its structure is broken in one place. A program scores: solved; false likeness rejected; break named exactly; the rest still used|*Nearest tried:* X1, X1c, where we supplied the methods and the detectors. *Different:* the solver has to bring the link itself, and checking costs as much as solving, so "try everything" cannot win. Small trial first, then register|
|**Course after that**|[draft](research/assessments/2026-12-26_REFOCUS_DRAFT.md), not in force; its TWIN goes back to F010 and is set aside|reassess after ROOM1 and BOXES|
|**OEIS1**|paused, not closed. Judge b's second half was stopped by a safety filter: no third agent, no new wording, I do not judge the cards. **Do not tell the first-half counts to anybody who judges, nor to the owner**|waits for `~/Downloads/answers.json`; steps in the [archive](HANDOFF-ARCHIVE.md)|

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
