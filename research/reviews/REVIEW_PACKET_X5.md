# Review packet · X5

Decide whether `research/experiment_reports/X5.md` claims more than its evidence. Start from the stamped protocol `research/preregistrations/X5.md`, receipts `research/stamps/X5*`, runner `experiments/x5_run.py` (it imports `x5_pilot`, `x4b_run`, `x4a_run`, `x4_src`, `x2_groups`, `x2_run`), raw `results/X5/main/` (bodies, free symbols `_E`, polished positions `_U`), recount `results/X5/audit.py`, post hoc `results/X5/posthoc.py`, `posthoc2.py`.

Commits: registration e517b52, receipts 3c61c11, raw c3628d4, then the score. `git log -- results/X5 research/preregistrations/X5.md research/stamps` gives the order.

Please check, with your own code:
1. Order of events to the second (receipts' own times against the birth time of `results/X5/main/run0.jsonl`), stamps, code hashes, dropped bodies, every number in the report.
2. Leaks: does any body, relation, symbol, choice or acceptance see a scored entry? Validation picks the checkpoint, the try and the acceptance; does that matter?
3. "Solve laws neither part was trained on": is it fair? Does the body, the relation, or its training on the body's encoder already contain x−y? Could the body alone, or *undo* at a wrong place, do it? Is *half* a fair decoy, or could it never compete?
4. "Every accepted answer found the true correspondence": recompute, including which offsets each law permits, and whether my half-step test is strict enough.
5. Is the rejection claim more than algebra? Is there a plausible false table, at this bar, that would be accepted? If cheap, try a few near misses (for example Z48 with some entries altered, or another group of order 48) with saved bodies and fresh seeds.
6. Are the limits complete and honest? Is 81% as strong as it sounds? Is a stronger, simple baseline missing?
7. Is the title fair?

Rules: modify no existing file; no state-changing git; no network; at most one heavy process, threads set to 1; scratch only in a fresh `mktemp -d`; write exactly one file, `research/reviews/REVIEW_X5.md`, with a verdict per claim (established / established with caveats / not established / refuted), and list your raw scratch files.
