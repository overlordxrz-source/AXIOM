# X2b · Does the learned mechanism save total cost, and is it needed to recognise the class?

Follows [X2](../experiment_reports/X2.md), whose outcomes are known. X2 reset the optimizer of every target arm each 250 steps, did not measure what direct learning needs, and dropped the symbolic baseline. X2b repairs all three. Transformer only; not HRLR. No novelty claim.

**Neural part** (fresh seeds 3201–3203, new bodies and relabelings, one optimizer per run). Body: Z48, 50% of the table, stop at ≥95% held, then 1,000 more steps, all charged. ALIGN (frozen body, new embeddings, ≤2,000 steps) at 15, 20, 25, 30, 40% on Z48, Z2×Z24, Z4×Z12, and at 40% on D24, commutative isotope, near48. SCRATCH (all weights, weight decay 1, ≤10,000 steps) at 40, 55, 70% on the three abelian groups. One third of each budget is validation; stop at the first checkpoint with validation ≥ .95, else keep the best. Accept: validation ≥ .9. 81 fits.

**Symbolic part** (100 fresh relabelings and samples per cell; 40–691 entries). GROUP treats tokens as unknown elements of an abelian group killed by 48 and predicts only forced entries; it refutes when two tokens are forced equal. ISOTOPE allows separate relabelings of rows, columns and symbols. Also two probes on observed entries: any non-commuting pair, any non-associating triple. These are given the class by hand. The neural body is given one member of it by training. That difference is stated with every comparison.

**Near misses.** near1 and near48 are Z48 with 1 or 48 of 576 disjoint 2×2 subsquares switched (0.17% or 8.3% of entries changed), still Latin squares.

**Cost.** Examples, and example-steps (steps × fitted examples; every arm back-propagates through the whole body, so this is comparable between neural arms). Needed fraction = smallest tested fraction with ≥ 8/9 of abelian fits at ≥ 90% held. Break-even targets = body cost ÷ (SCRATCH cost − ALIGN cost) at the needed fractions.

**Forecasts.**
* B1 (.90) GROUP gets ≥95% of held entries right in ≥95% of trials at 160 entries (7%), all three groups.
* B2 (.95) GROUP refutes D24 and both isotopes in ≥99% of trials at 230 entries.
* B3 (.80) ISOTOPE completes both isotopes (same criterion) and refutes D24 at 460 entries.
* B4 (.75) ALIGN meets the ≥8/9 criterion at 40%.
* B5 (.65) SCRATCH does not at 40%.
* B6 (.55) break-even in examples is at most 4 targets.
* B7 (.90) GROUP needs at most half the examples ALIGN needs.
* B8 (.80) near1 is refuted in at most half of trials at 230 entries, near48 in ≥99%.
* B9 (.60) ALIGN rejects near48 on all seeds.

If SCRATCH succeeds at 40% and ALIGN does not at less, the claim that the learned body saves examples is refuted for this recipe. If B2 and B7 hit, the learned body is **not** needed for recognition or completion on these domains, and any value lies only in not having been told the class. Bodies below 99% held are invalid and removed, not replaced. The symbolic self-test was run on size 12 before registration; nothing of size 48 was run.
x
