# AXIOM handoff, live
*Kept short on purpose. Before and after any run that may happen only once, change and commit NOW first.*
* `python3 scripts/recall.py check` refuses more than 130 lines. Everything older: [archive](HANDOFF-ARCHIVE.md).*

## NOW (25 December 2026, 12:31 EET)
**One writer:** the session "Project AXIOM research initiation" (first account), by the owner's word of 25 December ([message](research/directives/2026-12-25_PRIMARY_AGAIN_WIPE_AND_ASTRA.md)). Any other session: do not write, commit or start programs.
**The owner's open requests, newest first:**
1. Fix the forgetting ([message](research/directives/2026-12-25_STOP_FORGETTING.md)): **built, examined, cut down.** Gain in the blind exam 4.2 points (95.8 to 100), under the stop rule's 5: topic cards and topic helper dropped; brief, guard, search, short map and short handoff stay ([reading](results/MEMORY_EXAM/READING.md)). To tell the owner.
2. Check Astra's review of v2 independently, correct the records, return the findings **before any learner experiment** ([message](research/directives/2026-12-25_ASTRA_REVIEW_OF_V2.md)).
3. "Yes, count only" ([message](research/directives/2026-12-25_YES_COUNT_ONLY.md)): one count of loops that need two helpers. No learner, no training, no second count.

|work|state|next step|
|---|---|---|
|**Loop count, PAIRS1**|**[registered](research/preregistrations/PAIRS1.md) 12:31; the ONE count is being started right after this commit.** If `results/PAIRS1/wide_count_0.txt` and `_1.txt` exist, it has been started: never start it a second time (a part without the last line "finished" and without a running program may be started once more, move the broken file aside)|read with `pairs_read.py` (command in the text); that reading is **preliminary**. Then recount.cpp ([commands](research/reviews/CHECK3_PAIRS1.md), section 4), by a fresh agent; the outcome on its `.pooled.txt` files is the verdict|
|**Astra's v2 points**|checked twice, records corrected ([answer](research/assessments/2026-12-25_ASTRA_REVIEW_V2_ANSWER.md)); the part about the count is still empty|add the count to the answer, tell the owner, ready-to-paste text for Astra|
|**Join or history?**|proposed, needs training and so the owner's yes|after the findings are with the owner|

**Waiting for the owner:** the second F010 manuscript draft; any training; downloads (test of complementary failures); the stopped line "learning to discover".

## Tools
- `python3 scripts/recall.py WORDS`, `check`, `selftest`: search over all notes and commit titles. Two hooks in `.claude/settings.json`: refusal of the closed files and the brief at the start and after every compression, **both seen working** in a live session. To switch them off: delete that file.
- `scratch/heavy.sh NAME COMMAND`: waits until fewer than two heavy programs run.
- `python3 scripts/build_export_astra.py`: ZIP for Astra, local only (last sent: v2, 06:30). A v3 needs the new files in its list; directives and CLAUDE.md stay out.
- SpannerCG: who uses which function. Database: `docker compose -f ~/.config/spannercg/local-db/compose.yaml up -d`, then `spannercg sync --store-source`. It holds code, not notes, and gives results for made-up names too.
- Forecasts: `python3 ~/.agents/skills/prediction-ledger/scripts/predict.py open`.

## Rules learned here that are easy to forget
- Tune step size and decay on both sides before any claim about speed of learning (ORIGIN1).
- Control the starting block in every run with chains of symbols (BLOCK1).
- Search from both ends is a mandatory rival in later registrations (STRAT1).
- One lucky blind draw is no control: use the mean over many (ARRANGE1).
- A rule must say what happens to cases that fit no class (the loop gate did not).
- Times in notes come from `date`, never from a guess.
