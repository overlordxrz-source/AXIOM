# F010 manuscript (draft, local only; nothing has left the machine)

* `adaptive_reading.tex`: self-contained manuscript of A(n,K) = F(n,K) for all 2 ≤ K < n, with every proof inlined (run formula, no-information value, parity reader, lower bound, prefix-reader corollary). amsart, standard packages. **Not compiled:** tectonic is installed, but it has no local package cache, so compiling needs a download (owner's yes).
* Check script: `experiments/f010_paper_check.py`, output `results/F010_paper/` (exit 0, 10,790 checks, four negative controls fail as they should); forecast `results/F010_paper/FORECAST.md` (P1–P4 hit).
* Status: the proofs restate the two reviewed notes (F010_ADAPTIVE_GENERAL, F010_ADAPTIVE_LOWER). New in this form, so not reviewed before: the K = 2 base step via U, and the lower half of the prefix-reader proposition. **No human has checked it.** An independent review of the manuscript itself is the next step (REVIEW_F010_PAPER.md).
