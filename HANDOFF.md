# AXIOM handoff, live
*Kept short on purpose. Before and after any run that may happen only once, change and commit NOW first.*
* `python3 scripts/recall.py check` refuses more than 130 lines. Everything older: [archive](HANDOFF-ARCHIVE.md).*

## NOW (25 December 2026, 12:46 EET)
**One writer:** the session "Project AXIOM research initiation" (first account), by the owner's word of 25 December ([message](research/directives/2026-12-25_PRIMARY_AGAIN_WIPE_AND_ASTRA.md)). Any other session: do not write, commit or start programs.
**The owner's open requests, newest first:**
0. **The owner restated VC and HRLR and passed on Astra's advice** ([message](research/directives/2026-12-25_VC_AND_HRLR_RESTATED.md), 12:43): place [AXIOM-FOUNDER-INTENT.md](AXIOM-FOUNDER-INTENT.md) at the root and link it (done), correct VC and HRLR wherever they are too small, finish the recount, find out where the 19 building blocks come from (existing tables only, no new count), then **a paper assessment of how HRLR can be tested: a space linking things from really different fields by how they are built, against ordinary learned representations, with the strongest rival explanations. No training.** VC, HRLR and "learning to discover" stay separate; none needs the others.
1. Fix the forgetting ([message](research/directives/2026-12-25_STOP_FORGETTING.md)): **built, examined, cut down.** Gain in the blind exam 4.2 points (95.8 to 100), under the stop rule's 5: topic cards and topic helper dropped; brief, guard, search, short map and short handoff stay ([reading](results/MEMORY_EXAM/READING.md)). To tell the owner.
2. Check Astra's review of v2 independently, correct the records, return the findings **before any learner experiment** ([message](research/directives/2026-12-25_ASTRA_REVIEW_OF_V2.md)).
3. "Yes, count only" ([message](research/directives/2026-12-25_YES_COUNT_ONLY.md)): one count of loops that need two helpers. No learner, no training, no second count.

|work|state|next step|
|---|---|---|
|**Loop count, PAIRS1**|[registered](research/preregistrations/PAIRS1.md) 12:31 (e91b261), **the ONE count has run, 12:32 to 12:34, complete. Never again.** [First reading](results/PAIRS1/reading_first.txt), **preliminary**: A 54 met, C .001 met, D 29% met, N1 140 met, **N2 54 not met (asks 100): outcome 2, no pass, no learner, the owner decides about the field**|a fresh agent recounts with recount.cpp since 12:35 (`research/reviews/REVIEW_PAIRS1.md`); the outcome on its pooled table is the verdict. Then: records (list in this file, below), report to the owner with the question about the field|
|**Astra's v2 points**|checked twice, records corrected ([answer](research/assessments/2026-12-25_ASTRA_REVIEW_V2_ANSWER.md)); the part about the count is still empty|add the count to the answer, tell the owner, ready-to-paste text for Astra|
|**Join or history?**|proposed, needs training and so the owner's yes|after the findings are with the owner|

**Records that wait for the verdict of the count:** the answer to Astra (section "The count"), WIPE section 7 (table), LIFT, ROADMAP, IDEAS-LEDGER, `research/exports/ASTRA_START_HERE.md`, forecasts #243 to #250.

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
