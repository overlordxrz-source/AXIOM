# Packet for a fresh reviewer: WAY1, 27 December 2026
Your report: `research/reviews/REVIEW_WAY1.md`. Scratch only in `/private/tmp/claude-501/s/723110316957/scratchpad/review_way1/`. Change no other file, no git commit or checkout.
**Claim.** CLAIM
**Text to judge:** [WAY1](../preregistrations/WAY1.md) with its result at the end, the line WAY1 in `research/EXPERIMENTS.jsonl`, the rows in `HANDOFF.md`.
|row|replay (from the repository's folder)|expected|
|---|---|---|
|1|`python3 -B experiments/shelf/way1.py fake`|seven made-up solvers, each with the reading named in the registration|
|2|`python3 -B experiments/shelf/way1.py read`|[read.txt](../../results/WAY1/read.txt)|
|3|the main table and the ratios with your own program from `results/WAY1/{calls,raw,carry,ways}.json`, `results/SHELF1/stories.json`, `results/SHELF2/near_first.json`|same shares, same ratios, same verdict|
|4|written tokens, read tokens and freedom from project text of a dozen calls, from the transcripts under `~/.claude/projects/-Users-overlord-Projects-AXIOM/0b9622ef-1a9f-4607-92b2-49b72da7e435/subagents/workflows/` (FOLDERS; open no other folder there)|as in `raw.json`|
|5|five ways of your own choice, carried out by you|the known number within 3%|
**Order of commits:** d5f830c registered with calls and ways; cab2641 first draw kept, arms not compared; COMMITS.
**Not proved here:** that stories and ways written by language models stand for anything; that two judges of one model are two judges.
**Where I would attack:** (1) Do questions of the high half differ from the low half in more than carry-over (kinds, length of the way, how right the solver is alone), and does any sentence read a cause into that? (2) Is *placebo* a fair rival: as long, as clear, as right as *method*? Could a placebo way help or harm for another reason (it tells of a different sort of sum)? (3) Is the shared instruction ("at least one rule differs, so its number is not the answer") what makes or breaks the result? (4) The price: a fifth for a token read is a convention; does the verdict change at 0 and at 1? (5) Draws: does the verdict live in every draw, or only in the average, as in SHELF2? (6) Do right answers in *method* really use the way, or say so only? Look at a dozen workings. (7) Sentences that claim more than the figures.
