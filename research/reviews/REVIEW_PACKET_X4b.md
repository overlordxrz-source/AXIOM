# Review packet · X4b

Decide whether `research/experiment_reports/X4b.md` claims more than its evidence. Start from the stamped protocol `research/preregistrations/X4b.md`, receipts `research/stamps/X4b*`, runner `experiments/x4b_run.py`, raw `results/X4b/main/` (bodies and embeddings saved), recount `results/X4b/audit.py`.

Commits: registration 401d053, receipts e359105; raw output was committed before the score.

Please check, with your own code:
1. Order of events, stamps, code hashes, no invalid or dropped bodies, every number in the report.
2. Leaks: does any body, choice or score see test entries? Is the mirror exclusion sound for the non-symmetric sub table? Is validation ever used twice in a way that matters?
3. Are laws truly the only difference between sets? Seeds, stopping, sensors, competence, training length.
4. Is "the law decides" forced by the design? Try to find an explanation other than the law. If cheap, retrain one body of each law on fresh seeds and see whether the pattern holds.
5. Is 48 of 48 as strong as it sounds? Independence, shared relabelings, margin, listing order, a trivial rule that would choose as well.
6. Attack the post hoc leads, especially the rejection bar.
7. Is anything important missing from the limits?
8. Are the three laws and the isotope isotopic, and is off-diagonal failure forced by the tied embeddings? If cheap, fit a saved sum body to sub (and the isotope) with separate embeddings for the two inputs and the output, beside an untrained-body control, and say what that does to the headline.

Rules: modify no existing file; no state-changing git; no network; at most one heavy process, threads set to 1; scratch only in a fresh `mktemp -d`; write exactly one file, `research/reviews/REVIEW_X4b.md`, with a verdict per claim (established / established with caveats / not established / refuted), and list your raw scratch files.
