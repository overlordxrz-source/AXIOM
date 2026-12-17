# Review packet · H2 ceiling

Decide whether `research/experiment_reports/H2_ceiling.md` claims more than its evidence. Start from the stamped protocol `research/preregistrations/H2_ceiling.md`, receipts `research/stamps/H2_ceiling`, code `experiments/h2_ceiling.py` (generator from `experiments/ax14_h2.py`), raw `results/H2_ceiling/run.json`, score, pilots, `posthoc.py`.

Commits: registration b736c48, receipts 9b63a11, then raw, then score (`git log -- results/H2_ceiling`).

Please check, with your own code:
1. Order, stamps, hashes, every number and verdict in the report, and whether the registered decision rule was followed.
2. Is *told* really the ceiling? Is (z+u)/2 sufficient given sigma? Is the posterior over arrangements right, in the plain and the logarithmic path? Could any judge with memory beat it? Write your own posterior (for example by sampling or enumeration).
3. Leaks: does *broad* or *scale* see truth, its own future, or anything *fixed* could object to beyond the stated memory? Does wrap-around matter?
4. Is *scale* a fair simple rival, or a weak one? Try a better cheap rule at equal memory (for example scale with a tuned or free weight on u, or one that also learns how many slots are empty). If it matches *broad* on the sparse laws, C9's reading must change.
5. The post hoc explanation (shape, not range). Is it supported? Are three laws enough?
6. Is the win threshold or the law mix doing the work? Try other law seeds, in particular C7 and C9.
7. Did the disclosed forecast changes after reading the law list matter? Anything overstated, missing, or misleading for H2?

Rules: modify no existing file; no state-changing git; no network; at most one heavy process, threads set to 1; scratch only in a fresh `mktemp -d`; write exactly one file, `research/reviews/REVIEW_H2_ceiling.md`, with a verdict per claim (established / established with caveats / not established / refuted), and list your raw scratch files.
