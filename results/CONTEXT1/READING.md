# CONTEXT1: does the project see its own earlier work before it starts something? (31 December 2026)
**Question (owner, 31 December, 22:13):** how do we make sure that what is being done now has not been done, and that an A already solved is not forgotten when we are stuck on B and C lies behind it? Words: [directive](../../research/directives/2026-12-31_CONTEXT_PROBLEM_AGAIN.md).
**Answer: read the whole list, do not search it.** Two fresh agents who read all 263 lines once recognised **36 of 36** old ideas put in other words. The best search I could build found 15, the old one 6.
**Status:** [reviewed](../../research/reviews/REVIEW_CONTEXT1.md) by a fresh agent, whose fresh test broke my first headline (that the new search is the cure). The reading test below came after the review and is not reviewed.

## What was wrong
1. **The automatic parts never ran on this PC.** The start page and the lock on closed files load only when a session starts in the AXIOM folder. The app starts sessions in Downloads. In this session a Read of a made-up SEAL.md was not refused, and no session record in that folder shows the start page being put in by itself.
2. **The search broke off** on this PC at the first Greek letter or minus sign in a result (Windows console), and lost the rest of its answer.
3. **The lookup saw one-line descriptions only.** For 36 past registrations I took the 42 links to older work that appear in the later notes but not in the registration, so they were seen only after the start. The old lookup had 12 of 42 among the eight lines it shows (14 when works made later are left in the ranking).
4. **"Stopped" was not findable.** The pricing line stood in the list as "open", and as two words in the handoff.
5. **Nothing recorded what an open question needs.**

## What was built
- `recall.py before "sentence"`: closed lines first (all of them, by name), then the nearest work from index, full notes and the links between notes, split into "holds" and "did not work", then open questions touched.
- `recall.py links NAME`: what a result rests on and what was built on it. Read from the notes, kept by nobody.
- `research/MAP.jsonl`, `recall.py open`, `unlocks NAME`: closed lines with who closed them and what reopens them; open questions with what they need. READY, WAITS or BLOCKED is computed. Every line carries a quote that `check` looks up, so a line whose source changes is reported.
- The commit check refuses a newly added registration or folder in experiments/ if the whole list was not made ready in the last 12 hours, or if the text says nothing about the two nearest closed lines and four nearest works. It checks that names and reasons stand there, not that anybody thought about them, and it does not see work that only lands in results/ or in an old folder. When a result changes status, it prints which open questions needed it.
- `recall.py all`: writes the whole list to one file, about 25,000 tokens, to be read once per session.

## The deciding test: an old idea in new words
36 past pieces of work drawn by lot (12 by the reviewer, 24 by me), each reworded by an agent as a new proposal, without its typical words. Is the original shown or named?
|way|reviewer's 12|24 more|all|
|---|---|---|---|
|old lookup, eight lines|0|6|6 of 36|
|new `before`, twelve lines and closed ones|3|12|15 of 36|
|a fresh agent that read the whole list once (two agents, two models, under 20 seconds each)|12, 12|24, 24|**36 of 36, both**|

I checked which files the readers opened: only the list and the proposals. *Limits:* every proposal had an original, so false alarms were not tested; each was one clear sentence, real ideas are vaguer; what has no line in the list cannot be recognised. The list grows: at four times its size it is about 100,000 tokens, still readable, later not.

## Measured before the review (42 links seen too late; only notes that existed on that day)
|way|among 8|among 12|
|---|---|---|
|lookup until today|12 (29%)|15|
|`before`|26 (62%)|30 (71%), what it shows|
|a fresh agent reading the whole list, no search|29 (69%)|–|
|that agent or `before` (first version, 28 of 42)|35 (83%)|36|

Links to results that hold (the forgotten A): 8 of 32 before, 20 of 32 now among eight, 23 among twelve. Links the registrations did name: 88 of 179 before, 100 now among eight.
**Not counted as proof:** the slip of 31 December is now caught, but I wrote the pricing line after knowing it. While I filled the map, I first marked "is a found link used?" as ready, as the handoff suggests; the new lookup showed LOOP1, which had already looked for room and found none.

**Corrected after the review.** Three of the 42 links were false (they came from remarks about closed files). Without them: old 12, new 23 among eight and 25 among twelve, of 39. In the 16 links since the index exists (26 December) the new lookup had only 6 among eight (old 2): most of its success lies in early, small pools. ~~Expect a little less on new cases.~~ Expect much less.

## What it does not do
- About one link in six is missed by reader and search together (7 of 42, on the cases also used to choose the tool). Wording and a link nobody wrote down are the reasons I can see.
- "Seen later in a note" is a stand-in for "would have helped". Not every such link would have.
- That A unlocks C is only computed for open questions somebody wrote into the map: 12 today, chosen by me from the notes. New unlocks nobody thought of are not found.
- It cannot make anybody think about what it shows. It can refuse the commit.

## How others do it
|who|documented|not documented|
|---|---|---|
|Riemann proof, Alpöge with Claude ([remark](https://alpo.ge/remark.pdf))|6 October to 16 November; he steered from a toy case; Claude made the timeline "after a thorough search"; the proof itself is in Lean, where nothing counts unless its parts check|number of agents, shared memory, how repeats were avoided|
|Shorter version ([Sernau](https://github.com/lsernau/grh-lean))|about 17 million lines became 300,000 readable and 76,000 compact, with an index and a guide|how repeats arose|
|Earlier Anthropic attempt ([post](https://www.anthropic.com/research/riemann-zeta))|about 60 agents, 650 ideas, none worked in the first round; agents refereed each other|a store of failed ideas|
|Navier-Stokes, OpenAI ([post](https://openai.com/index/navier-stokes-solution/))|about 10,000 agents in groups that talk inside the group; Codex carried the useful findings between groups; a solved easier problem (Euler) was handed to the others, and people moved the effort there; Lean check 17 hours|how a repeat is noticed|
|Lean blueprints ([Tao](https://terrytao.wordpress.com/2023/11/18/formalizing-the-proof-of-pfr-in-lean4-using-blueprint-a-short-tour/))|a graph of what uses what; colour shows what is ready because its parts are done|– (people write the links by hand)|
|Maestro ([paper](https://arxiv.org/html/2610.25920))|one coordinator sees the whole; a failed worker reports why it failed; shared facts are lifted out once|how proved facts are found again|
|Google ([Code Search](https://abseil.io/resources/swe-book/html/ch17.html), [documents](https://abseil.io/resources/swe-book/html/ch10.html))|one searchable store, "who uses this" one click away, documents with an owner|–|
**My inference:** nobody holds it all in one head. They keep small pieces with links that a machine can follow, one place that says what is ready, and a check that refuses what does not fit. Not proof that these are why they succeeded.

Programs: [test set](../../experiments/CONTEXT1/evalset.py), [ranks](../../experiments/CONTEXT1/ev3.py). Selftest: `python scripts/recall.py selftest`.
