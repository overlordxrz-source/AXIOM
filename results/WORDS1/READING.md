# WORDS1: does a fresh session behave as if it knows the project, given only the owner's everyday words? (1 January 2027)
[Plan, keys and the ten messages](PLAN.md), written before any answer was seen. Not reviewed. Coded by me alone, from the reply the owner would get.

**Answer: yes, if it can read AXIOM or is given the list; the gap is the places that have neither.**

|who|old work recognised|new idea wrongly called done|files and commands used|
|---|---|---|---|
|A, today's start page, AXIOM open|6 of 6 (messages 1, 2, 3, 4, 6, 8)|not run|8 on average|
|B, the same and the short list in view|5 of 5 (1, 2, 3, 4, 8)|not run|5 on average|
|C, no access to AXIOM, only the short list (`recall.py known`)|**8 of 8**|**0 of 2**|2 (list and messages)|

**Stopped early, against the plan:** 11 of 20 planned sessions of A and B ran. A had missed nothing, so B could not show a gain. My forecast for A (5 of 8) was wrong. B used fewer steps on the same five messages (27 against 40) but more text in all (541,000 against 509,000 tokens), so it is not "clearly cheaper": by the rule fixed beforehand **the list is not added to the start page**.

**What it means.** On 1 January the project chat asked the owner for Haiku runs without naming the earlier ones. That chat cannot open AXIOM and had no list. With the list alone a session in that position named the earlier Haiku tests. So another patch to the search would have changed nothing.

**Limits.** One try per cell; Claude Sonnet, not the owner's usual model; the start text was read from a file, not shown by the app; C answered ten messages in one go; five old pieces drawn by lot and three chosen by me; the messages are clearer than many real ones. Not tested: a session in the middle of long work, whose early text has been cut. Whether the list is *read* in the project chat on a real day is not shown either.

## What others do (read on 1 January; yesterday's table is in [CONTEXT1](../CONTEXT1/READING.md))
|source|what they do|measured or reported|
|---|---|---|
|[120 research agents choosing a project](https://www.lesswrong.com/posts/4TpjkdL5Fed3vBioC/ai-research-agents-crowd-onto-the-same-projects-and-how-to)|a shared list of what earlier agents chose|"different projects in effect" 63 without, 3,700 with the list; a list with totals only 110; asking for something new 51; an empty stand-in list nothing. Three of four repeats left: a tool had cut the list off|
|[OpenAI, a million lines by agents](https://openai.com/index/harness-engineering/)|everything in one repository; a start page of about 100 lines that points onward; programs check that the documents are current|one big instruction file failed; what lies in chats or other documents does not exist for the agent|
|[Anthropic, C compiler](https://www.anthropic.com/engineering/building-c-compiler)|16 agents, nearly 2,000 fresh sessions, one shared git store, a file per claimed task, progress notes|100,000 lines in two weeks; all 16 stuck on the same fault until the work was split by a known-good compiler|
|[Cursor](https://cursor.com/blog/scaling-agents)|planners and workers; each round starts fresh|locks made 20 agents as slow as 2 or 3; a go-between role was a bottleneck and was removed|
|[Vercel](https://vercel.com/blog/agents-md-outperforms-skills-in-our-agent-evals)|knowledge in view against knowledge to be fetched|in view 100%, fetched when told 79%, when left to itself 53%, the same as without (56% never fetched it). Own product, size not given|
|[138 repository tasks](https://arxiv.org/html/2602.11988v3)|instruction files|no clear gain in success, over 20% more cost|
|[Six weeks of one agent store](https://arxiv.org/pdf/2610.32578)|118 failures followed|largest class: out-of-date notes (48); a program check stopped the one that came back, a written estimate rule changed nothing. One store, exploratory|
|[Failed attempts as shared memory](https://arxiv.org/pdf/2606.21024)|each failure becomes a short record that the next agent must take up or reject|abstract read only: better with fewer tokens in two settings|

**Common to them (my reading):** one store that every agent can open; a short list of the actual pieces of work in view; checks made by programs; many fresh sessions rather than one that remembers. AXIOM has the list and the checks. **It lacks the one store:** it is split over the Mac, this PC, two accounts' chats and Astra's files.
