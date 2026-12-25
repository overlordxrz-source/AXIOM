# AXIOM handoff, live
*Kept short on purpose. Before and after any run that may happen only once, change and commit NOW first.*
* `python3 scripts/recall.py check` refuses more than 130 lines. Everything older: [archive](HANDOFF-ARCHIVE.md).*

## NOW (25 December 2026, 16:40 EET)
**One writer:** the session "Project AXIOM research initiation" (first account), by the owner's word of 25 December ([message](research/directives/2026-12-25_PRIMARY_AGAIN_WIPE_AND_ASTRA.md)). Any other session: do not write, commit or start programs.
**The owner's open requests, newest first:**
0. **VC and HRLR restated, Astra's advice passed on** ([message](research/directives/2026-12-25_VC_AND_HRLR_RESTATED.md), 12:43). Done: [AXIOM-FOUNDER-INTENT.md](AXIOM-FOUNDER-INTENT.md) at the root and linked, definitions corrected, count finished, origin of the 19 building blocks examined, [HRLR assessment on paper](research/assessments/hrlr/ASSESSMENT.md) with rivals and odds. VC, HRLR and "learning to discover" stay separate; none needs the others. **No training before the owner says so.**
1. Fix the forgetting ([message](research/directives/2026-12-25_STOP_FORGETTING.md)): built, examined, cut down, told ([reading](results/MEMORY_EXAM/READING.md)). Search, guard, brief and short handoff stay.
2. Astra's review of v2 ([message](research/directives/2026-12-25_ASTRA_REVIEW_OF_V2.md)): checked, records corrected, [answer](research/assessments/2026-12-25_ASTRA_REVIEW_V2_ANSWER.md) complete, with the count.
3. "Yes, count only" ([message](research/directives/2026-12-25_YES_COUNT_ONLY.md)): done, see below. No learner, no training, no second count.

|work|state|next step|
|---|---|---|
|**Loop count, PAIRS1**|**final:** [recounted by a fresh agent](research/reviews/REVIEW_PAIRS1.md). A 54, C .10%, D 29.0%, N1 138 met; **N2 52 of 100, not met: outcome 2, no pass, no learner.** Never run the count again. [Where the 19 blocks come from](results/PAIRS1/blocks/READING.md): largely the simplest formulas of our language; whether that is the language or nature is open|**the owner decides** whether the loop field closes for good for the wipe test (my advice: yes; keep the table as a test bench for instruments)|
|**HRLR**|[assessment](research/assessments/hrlr/ASSESSMENT.md), [own record](research/assessments/hrlr/OWN_RECORD.md), [literature](research/assessments/hrlr/LITERATURE.md), [material](research/assessments/hrlr/MATERIAL.md); reviews: [citations](research/reviews/REVIEW_HRLR_CITATIONS.md), [definitions, N, blocks](research/reviews/REVIEW_VC_HRLR_TEXTS_AND_BLOCKS.md), [test design](research/reviews/REVIEW_HRLR_TESTS.md)|first version attacked by three fresh agents, tests rewritten, rule errors of the rewrite corrected (section 12); **not enough natural material on this Mac** (about 9 good structures outside Lean by one judge, 240 asked, about 1,000 problems for a fair T1). Next: with the owner's yes, look into OEIS (section 9: fix field words first, count, read 200 entries). No training. The rewritten tests have not been reviewed afresh: do that before anything is registered|
|**Join or history?**|proposed (128 short transfers), needs training and so the owner's yes|after the owner's answer on the above|

**Waiting for the owner:** the loop field (above); a look into OEIS, a few megabytes (HRLR, first step); the second F010 manuscript draft; any training; any download; the stopped line "learning to discover" (safety filter; not to be asked again in other words).
**Kept alive, not started:** fair test of Before the Ding, I-2 and I-3; X13 and X15 paused; the package for Astra, v3, is built (`~/Downloads/AXIOM_FOR_ASTRA_2026-12-25_v3.zip`, rebuild with `scripts/build_export_astra.py`); only the owner hands it on.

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
