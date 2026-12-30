# PANEL independent review packet

Claim and assumptions in research/foundations/H1/PANEL.md §§1–3, registered scope in research/preregistrations/PANEL.md. Sections 1–2 were forecast. Section 3 is a subsequent deduction. Exact readings, complete real tables, unrestricted missing entries, one common column order, strict gaps, zero false rejections, oblivious adversary. No inference beyond the four fixed source tables or priority claim.

Run from repository root with python3 -B. Each script under experiments/PANEL/. Compare to results/PANEL/ logs.

| Step | File and argument | Expected |
|---|---|---|
| Controls | control.py | controls.log, lengths 2 through 8, PASS |
| Optima | rectangles.py | rectangles.log, all masks through 4x4, 225 at 36/144, PASS |
| Replay | run.py | trials.log, 4 source hashes, 252 trial lines identical except final seconds column, PASS |
| Aggregates | summary.py results/PANEL/trials.log | summary.log, 653 True, 654 False, PASS |

Attack (1) completion and necessity of distinct rows on partial transcripts, (2) planted adversary, square uniqueness and equality conditions, (3) longer cycles and the 3 by 3 mixed optimum, (4) access order, cap and threshold on each source, (5) empirical aggregation and baseline fairness. Recompute key counts independently, including 3 by 3. Report exact discrepancies and timing exceptions. No code change or scoring after observation.
