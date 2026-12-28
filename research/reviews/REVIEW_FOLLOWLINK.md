# FOLLOWLINK independent review

**Established with caveats.** Under the LINKBILL oracle, the confirmed policy won all 20 reused splits but missed the registered 5% reduction in mean total checks. The best comparator averaged 3343.70 checks and confirmed averaged 3255.50, a saving of 88.20 or 2.64%. This is descriptive evidence on curated artificial data. No claim about independent replications, discovery, or real labor.

## Replays

All runs exited 0 with zero stderr bytes from the repository root. Reviewer scripts, run limits, forecasts and full outputs are local to scratch/linkbill-review/follow/. Stored arrays and logs were left intact.

| Step | Verdict | Evidence |
|---|---|---|
| Archived scores | PASS | Inspected experiments/bridge29/library.py. Ran `python3 -B scratch/linkbill-review/follow/derive.py` on the cited cache, using row-wise selection and SciPy cosine distances. Maximum absolute differences were 4.6629367034256575e−15 for the prior and 4.440892098500626e−15 for the library matrix. Swapping the first two rows gave 0.8818068404171615. The exclusive writer was not rerun. |
| Feedback policies | PASS | `python3 -B experiments/bridge29/follow.py` returned all 28 lines of results/FOLLOWLINK/follow.log byte for byte, including `confirmed mean 3255.5 excess 468.5` and `wins 20 gate False`. A one-byte extension was rejected. |
| Independent implementation | PASS | `python3 -B scratch/linkbill-review/follow/rebuild.py` matched all 100 policy bills and checked every eligible answer, using original negative witnesses, a heap of priorities and manual TF-IDF. Seed 29 in log order after floor gave 3197, 3142, 3403, 3158, 3047. Seed 42 gave 3800, 3873, 3876, 3840, 3745. |
| Synthetic controls | PASS | `python3 -B scratch/linkbill-review/follow/controls.py` checked 729 assignments of three labels to six vertices. All started with the same highest edge. Static paid scores were descending, both reports were correct and support changed 657 transcripts. |
| LINKBILL §2 correction | PASS | The revision explicitly simulates forced or repeated checks for free and stops when the report is forced, before using the deterministic policy argument. This closes the triangle objection. |

## Attacks

1. **PASS, negative closure.** In follow.py lines 21–32, a live component inherits the union of both negative rows and the symmetric column. Dead representatives never return, so stale entries cannot affect live comparisons. The independent implementation searched for original negative witnesses spanning the current blocks. Seed 29 all equal cost 209 and all distinct cost 7524, the number of eligible edges.

2. **PASS, support.** Lines 33–37 only expand after a paid positive. Every library member in the merged component has a paid positive path. Old maxima remain valid as components only grow. The independent implementation inserted priorities for newly connected query and library members across each merge. No score overrides an equality or inequality deduction.

3. **PASS with a convention, guessed anchor and words.** Off-diagonal entries define the normalization and discount. The guessed item remains eligible with its own diagonal score. This boosts all 1100 chosen anchors. The registration does not expressly specify the diagonal convention. As a sensitivity check, retaining the original base score only at each anchor changed 13 split bills and raised the guessed mean from 3414.80 to 3415.35, leaving the decision unchanged. The word arm uses real confirmations, sublinear stem counts and IDF fitted to the split library alone. Both axes of the shuffled matrix use the same permutation.

4. **PASS under input assumptions.** The law array supplies oracle answers and report checks. Neither the priority code nor the eligibility mask reads class membership. Static scores are fixed before any answer. Logical skips can still change the paid subsequence. The archive uses corpus-wide centering, prior scaling and curated low-hint selection. This review assumes the documented underlying states and supplied laws. It does not verify registration timing or blind provenance.

5. **PASS, interpretation.** Mean savings against plain, guessed, shuffled and word were 2.638%, 4.665%, 7.884% and 3.502%. The certificate mean was 2787.0. Excess dropped from 556.7 to 468.5, but the registered threshold concerns the total bill. Mean pairwise question overlap was 27.23 out of 55 across 190 split pairs, all from one archive. Computation is unpriced and the performance of this fixed rule does not bound other adaptive strategies.
