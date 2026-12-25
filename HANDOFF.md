# AXIOM handoff, live
*Kept short on purpose. Before and after any run that may happen only once, change and commit NOW first.*
* `python3 scripts/recall.py check` refuses more than 130 lines. Everything older: [archive](HANDOFF-ARCHIVE.md).*

## NOW (25 December 2026, 21:59 EET)
**One writer:** the session "Project AXIOM research initiation" (first account), by the owner's word of 25 December ([message](research/directives/2026-12-25_PRIMARY_AGAIN_WIPE_AND_ASTRA.md)). Any other session: do not write, commit or start programs.
**The owner's open requests, newest first:**
0. **Yes to both questions, passed on as Astra's draft** ([message](research/directives/2026-12-25_YES_TO_OEIS_AND_CLOSING.md), 17:13): loop field closed for the wipe test; look into OEIS, read-only, a few megabytes, about 200 entries, reserved fields respected; four levels kept apart (same numbers, same build, method carries over, best method carries over); when does a cheapest route exist; VC as two separate propositions; prepare for independent review. **No training.** Astra's [review of v3](research/external/astra_2026-12-25_v3/AXIOM-v3-outside-review.md) of the five HRLR tests.
1. VC and HRLR restated ([message](research/directives/2026-12-25_VC_AND_HRLR_RESTATED.md), 12:43): done, see the table. Older requests of 25 December (stop forgetting, Astra's v2, count only): done and told.

|work|state|next step|
|---|---|---|
|**Loop count, PAIRS1**|**final:** [recounted by a fresh agent](research/reviews/REVIEW_PAIRS1.md). A 54, C .10%, D 29.0%, N1 138 met; **N2 52 of 100, not met: outcome 2, no pass, no learner.** Never run the count again. [Where the 19 blocks come from](results/PAIRS1/blocks/READING.md): largely the simplest formulas of our language; whether that is the language or nature is open|**closed for good for the wipe test** (17:13). Table kept as a [test bench for instruments](results/PAIRS1/BENCHMARK.md)|
|**HRLR**|[assessment](research/assessments/hrlr/ASSESSMENT.md), fourth version of the five tests, after Astra's review of v3 ([check](research/reviews/CHECK_ASTRA_25DEC_V3.md), [answer](research/assessments/2026-12-25_ASTRA_REVIEW_V3_ANSWER.md)) and two fresh attacks ([logic](research/reviews/REVIEW_HRLR_TESTS_V3_LOGIC.md), [size](research/reviews/REVIEW_HRLR_TESTS_V3_SIZE.md)); [rules run over every outcome](results/HRLR_MATERIAL/rules_v4/grid.txt); [own record](research/assessments/hrlr/OWN_RECORD.md), [literature](research/assessments/hrlr/LITERATURE.md), [material](research/assessments/hrlr/MATERIAL.md)|tests are finished on paper; the fourth version has not been reviewed afresh (do it before anything is registered). **Computing is payable, material is missing:** T1 needs 120 kinds of build × 8 problems, T3 200 kinds in 8 fields; about 9 good structures are on this Mac. Next: fresh review of the fourth version; package v4 for Astra; look for another source of linked problems by reading only. No training|
|**OEIS1**|**paused, not closed** (the owner, 25 December, about 22:00: ["dont close"](research/directives/2026-12-25_DONT_CLOSE_OEIS.md)). The safety filter stopped the missing half of judge b twice (Opus, Sonnet). [Rule, deviations 3 to 6](research/preregistrations/OEIS1.md). In the half two judges read, both saw a link to something outside mathematics on 6 of 38 drawn cards, unchecked: **do not tell these counts to whoever judges the rest**|**the owner decides who judges the 50 cards.** Ready to hand on: `~/Downloads/OEIS_50_CARDS.zip` (sheet, cards, start text; proposed: a fresh chat with Astra, *before* Astra gets package v4). Answers go to `results/OEIS_LOOK/judge_b_2.json`, then `score.py` exchange, pile, sort, final. The author does not judge the cards; no third agent and no new wording without the owner|
|**When does a best way exist?**|[exact condition with proof](research/foundations/H1/ATTAINED_OPTIMUM.md); my earlier short sentence to the owner was wrong|proof done twice, the second time by a [fresh agent](research/reviews/REVIEW_ATTAINED_OPTIMUM.md); nothing open|
|**Join or history?**|proposed (128 short transfers), needs training and so the owner's yes|after the owner's answer on the above|

**Waiting for the owner:** who judges the 50 missing OEIS cards; the second F010 manuscript draft; any training; any download; the stopped line "learning to discover" (safety filter; not to be asked again in other words).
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
