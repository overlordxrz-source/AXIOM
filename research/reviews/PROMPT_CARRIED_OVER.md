# Brief for a fresh reviewer: gate K0 and the ceiling for capability 4
You share none of the author's context. Try to break this. The repository is ~/Projects/AXIOM; git read-only; no network; write only `research/reviews/REVIEW_CARRIED_OVER.md` (at most 1,200 words, plain words, lead with verdicts) and scratch files in a fresh `mktemp -d`. Never overwrite anything in `results/`. Run python as `env OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1 nice -n 19 /opt/homebrew/bin/python3 -W ignore …`. At most one heavy job. Aim for scripts of about a minute. Write the review file early and extend it.

**Read:** `research/foundations/H3/CARRIED_OVER.md`, `experiments/ladder/ceiling.py`, `results/LADDER/ceiling.txt`, `research/assessments/2026-12-23_WHEN_EXPERIENCE_CAN_PAY.md`, `experiments/never/react.cpp`, `k0.py`, `k0b.py`, `k0c.py`, `results/NEVER/k0*.txt`, and as background `research/foundations/H3/COST_OF_EXPERIENCE.md`, `research/designs/CONSTRUCTING_KINDS.md` (top blocks), `research/directives/2026-12-23_FOUR_CAPABILITIES.md`.

**Questions, each with UPHELD / TOO STRONG / WRONG / NOT CHECKED and the evidence:**
1. Are the statements and proofs in sections 2 and 3 of CARRIED_OVER right as written? Hidden assumptions (shared language, charging, checkable solutions, switching costs)? Does "at most ℓ bits over the whole field" say anything about *tries*, and does the note keep the two apart?
2. Is the example in section 4 exact, and is "pays with many short fields" a general conclusion or an artefact of a way of discovering that one solved problem gives away?
3. Section 5: are the numbers right? What does the picture leave out (false steps that are rewarded, cost of reading a growing store, steps that are rewarded only together)?
4. Is the claim "a made-up world cannot speak for the founding idea" right, or does it throw away something a made-up world could decide?
5. Section 7: does each control do what the table says? What is missing? Can the stop rule (40 bits, half of the kinds, shuffled collection) be decided, and can it be gamed by the choice of language?
6. Gate K0: rebuild the reaction method yourself in plain Python for a sample. Are the proofs valid? Do 81 of 110 and 250 of 342 replay? Is "a supplied rule without memory" a fair name? With room for more than 200 classes (the format allows 255), does the count change?
7. Does WHEN_EXPERIENCE_CAN_PAY still claim more than its evidence after its corrections? Is parking the laws of one operation justified?
8. What did the author not notice? What is the cheapest test that could refute the main conclusion?
Paper claims (arXiv numbers) cannot be checked offline: mark them NOT CHECKED.
