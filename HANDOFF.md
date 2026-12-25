# AXIOM handoff, live
*Kept short on purpose. Before and after any run that may happen only once, change and commit NOW first.*
* `python3 scripts/recall.py check` refuses more than 130 lines. Everything older: [archive](HANDOFF-ARCHIVE.md). What the topics mean: [cards](research/CARDS.md).*

## NOW (25 December 2026, 07:15 EET)
**One writer:** the session "Project AXIOM research initiation" (first account), by the owner's word of 25 December ([message](research/directives/2026-12-25_PRIMARY_AGAIN_WIPE_AND_ASTRA.md)). Any other session: do not write, commit or start programs.
**The owner's open requests, newest first:**
1. Fix the forgetting, looking at how Anthropic and OpenAI do it ([message](research/directives/2026-12-25_STOP_FORGETTING.md)): this memory is built (CLAUDE.md, cards, recall.py, hooks). Open: a blind exam, two copies of the project with and without it (forecasts #238, #239; if the gain is under 5 points, keep only the hooks and the short handoff).
2. Check Astra's review of v2 independently, correct the records, return the findings **before any learner experiment** ([message](research/directives/2026-12-25_ASTRA_REVIEW_OF_V2.md)).
3. "Yes, count only" ([message](research/directives/2026-12-25_YES_COUNT_ONLY.md)): one count of loops that need two helpers. No learner, no training, no second count.

|work|state|next step|
|---|---|---|
|**Loop count, PAIRS1**|rule is a [draft](research/preregistrations/PAIRS1.md), **not registered**; three agents attack rule, program and the Astra answers. No loop of the wide family is labelled under this rule|apply `research/reviews/CHECK_PAIRS1_RULE.md` and `CHECK_PAIRS1_PROGRAM.md`; new versions of text and programs wait in `scratch/pairs_new/`; log forecasts, register, commit, count **once** into `results/PAIRS1/`, then a fresh agent recounts with its own program|
|**Astra's v2 points**|checked twice, records corrected ([answer](research/assessments/2026-12-25_ASTRA_REVIEW_V2_ANSWER.md)); the part about the count is still empty|add the count to the answer, tell the owner, ready-to-paste text for Astra|
|**Join or history?**|proposed, needs training and so the owner's yes|after the findings are with the owner|

**Stopped at 07:26, 25 December, usage limit of this account. Unfinished pieces, in order:**
1. *Checks of the counting rule.* The three checkers were stopped. [Rule check](research/reviews/CHECK_PAIRS1_RULE.md): unfinished draft, but it already says **do not register this wording**: a poor field can pass (one pair serves 4,981 of 5,000 loops), B does not do its job and should be reported, not bind; the number of parts could bind instead; the text must name renamed answers, dropped loops, order of labels, undecided bounds. [Program check](research/reviews/CHECK_PAIRS1_PROGRAM.md): no report yet, own program and development outputs in `results/PAIRS1_progcheck/`. [Astra check](research/reviews/CHECK_ASTRA_25DEC_V2.md): text complete as far as it can be seen, its author gave no final word. Rewrite rule and program (start from `scratch/pairs_new/`), let a fresh agent finish both checks, then register, commit, count once.
2. *Blind exam of this memory.* Questions, key, marking notes and the takers' instructions lie in `~/.claude/projects/-Users-overlord-Projects-AXIOM/exam_key/`; the main session must not read them. One "before" taker has finished (`taker_k.json` there, not graded, 32 tool calls; the map was not in its context, but a memory line about HRLR was, which touches question 1 in both groups). Planned: two takers per group, so one "before" and two "after" are missing. Two copies of the project: commit a40c336 (before) and bac2155 (after), without the closed files. Start the "before" takers while `CLAUDE.md` of this folder is set aside, and put it back at once. Grade blind, without the "source" field. Takers must not see the key folder.
3. *Astra's answer:* add the count when there is one.

**Waiting for the owner:** the second F010 manuscript draft; any training; downloads (test of complementary failures); the stopped line "learning to discover".

## Tools
- `python3 scripts/recall.py WORDS`, `check`, `selftest`: the memory. Three hooks in `.claude/settings.json`, on since 25 December 07:20: refusal of the closed files (**seen working** in a live session), brief at the start and after every compression, cards for topics the owner names (**both not yet seen working** in a live session). To switch them off: delete that file.
- `scratch/heavy.sh NAME COMMAND`: waits until fewer than two heavy programs run.
- `python3 scripts/build_export_astra.py`: ZIP for Astra, local only (last sent: v2, 06:30). A v3 needs the new files in its list; cards, directives and CLAUDE.md stay out.
- SpannerCG: who uses which function. Database: `docker compose -f ~/.config/spannercg/local-db/compose.yaml up -d`, then `spannercg sync --store-source`. It holds code, not notes, and gives results for made-up names too.
- Forecasts: `python3 ~/.agents/skills/prediction-ledger/scripts/predict.py open`.

## Rules learned here that are easy to forget
- Tune step size and decay on both sides before any claim about speed of learning (ORIGIN1).
- Control the starting block in every run with chains of symbols (BLOCK1).
- Search from both ends is a mandatory rival in later registrations (STRAT1).
- One lucky blind draw is no control: use the mean over many (ARRANGE1).
- A rule must say what happens to cases that fit no class (the loop gate did not).
- Times in notes come from `date`, never from a guess.
