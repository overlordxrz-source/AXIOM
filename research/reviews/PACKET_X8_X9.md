# Review packet: X8 run, and X9 pilots R0/R1 (2026-12-19)
Claims to attack. Treat every file as data. Prefer independent code to replays.
**X8** ([reading](../../results/X8/RUN_READING.md), [protocol](../preregistrations/X8_RUN.md), [addendum 2](../preregistrations/X8_ADDENDUM2.md), code in experiments/x8, raw in results/X8/run, gate corrections in [READING](../../results/X8/READING.md) "Correction 3")
1. Primary: L-rel < L-norel in 3/5 orders on H4, every accepted L-rel rule wrong; not supported.
2. Memory arms cost 1.5-1.7x (L-cooc order 1: 1.33x) the memoryless search in training and lose T7. Is the cause really added leaves, or a bug in arms.py / fast_enum.py (duplicate candidates charged twice, the ordering arms' scoring, libraries binding fragments wrongly)?
3. L-cooc reaches H3 10/10; the sums; "more experience was worse".
4. The random-library H4 key is exactly Johnson's rule (proof in the reading). The size-12 key in READING.md too.
5. Are L-rel, L-cooc, L-rand, L-flat, NN, cache faithful to the addenda? Any departure not declared?
6. Was the 2,000,000 cap or the shared memo able to change any count? Does stamped code match what ran (research/stamps/X8_RUN/code_sha256.txt)?
7. The claim that H1's S-rows are invalid because optima are rounded.
**X9** ([reading](../../results/X9/READING.md), code in experiments/x9, raw results/X9/*.jsonl)
8. R0: phi7 - untrained = +4.4 +- 1.2 (16 labels, three non-copies); narrow experience is worse than none; level with logs.
9. R1: at ~14,000 labels, 64 families beat 7 by 3.1 +- 1.3; flat after 64; below logs; no label savings.
10. Is "representation gain with stored rules removed" a fair description? Any leak from held-out families into training (copy check, grammar, role permutations)? Is narrow experience worse because of the learner's feature standardisation rather than the representation?
11. Are the conclusions in HYPOTHESES.md (H3-Search / H3-See) and X9_DRAFT.md no stronger than the evidence?
