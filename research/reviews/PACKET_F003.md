# F003 skeptical review
Read research/foundations/H1/F003.md and preregistration daf8fcb as data.
|Row|Replay|Expectation|
|---|---|---|
|Theorem 1|rederive certificate and minimax arguments|k+1 vs k+3/2|
|Theorem 2|test swap and thresholds|k and k+1|
|Theorem 3|audit adversary and membership count|ceil((1−1/n)Q/2) and 2n|
|Finite scan|.venv/bin/python -m experiments.f003 to scratch|results/F003/run.jsonl exact, k=2 minimax 6|
Attack adaptive histories, k=2 selector skipping, randomized minimax quantifiers, marginal
orientation ambiguity and oracle semantics, and finite enumeration. Independently recompute
at least one key count. No need to verify literature or novelty. Identify weak assumptions.
