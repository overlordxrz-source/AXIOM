# AX24 · Independent adversarial review

Evidence reviewed at `450d552`. The reviewer did not produce the work.

**Verdict: ESTABLISHED WITH CAVEATS.** The measurements, gates and structure table reproduce exactly. Input count and worst-case reads do not order learnability here. The positive reading, that the *jump (leap)* is what orders it, is **not** established: at least five other properties split the cells exactly as leap does, and the report neither names nor excludes them.

Environment: offline, CPU, one thread per process, repo `.venv` (Torch 2.15.0, NumPy 2.2.6, same as the run header). Scratch: `/private/tmp/claude-501/s/757690537273/scratchpad/ax24.BSiw`.
**Reviewer's deviation:** my analysis script ran at the same time as the sample retraining for about two minutes, against the one-job-at-a-time instruction. The retraining was still bit-identical. The first version of that script was stopped (its joint-leap search was exponential) and rerun with a faster closure algorithm, which agrees with the exhaustive search on all seven cells.

## Packet rows

|Row|Verdict|Evidence|
|---|---|---|
|Opening receipts|PASS|Exit 0, four `Verification: OK`; both authorities Dec 17 00:15:30 2026 GMT|
|Closing|PASS|48/48 manifest entries OK; four `Verification: OK`; both 01:18:32 GMT|
|Preflight|PASS|Exit 0, empty stderr; only the two timing lines differ|
|Scores|PASS|Byte-identical to `score.json`|
|Recount|PASS|Byte-identical to `audit.stdout`, 102 runs|
|Sample retraining|PASS|4/4 runs identical in every field except `cpu`: initial, batches, full curve, loss, final, T95, held, train fit, prediction hash|

|Retrained, seed 2401|final digest|T95|held mixed / exact|
|---|---|---|---|
|H C|`dee2c001b443`|600|1.0 / 1.0|
|H E|`b79b0a9383b8`|none|.80211 / .12317|
|T C|`4c29a516b740`|400|1.0 / 1.0|
|T E|`9d06c839841f`|none|.84286 / .28271|

This shows determinism on this machine, not robustness. The other 98 runs were recounted from predictions, not retrained.

## Attack 1 · Structure and the definition of leap: PASS for one mixed bit, PARTIAL for the task

My own code (Fourier transform, exact search over orderings, decision trees) reproduces every value in the table:

| |I|A|C|D|G|E|F|
|---|---|---|---|---|---|---|---|
|depends|1|3|5|5|5|3|5|
|first order (size)|1 (1)|1 (½)|1 (½)|1 (½)|3 (½)|3 (1)|5 (1)|
|leap|1|1|1|3|3|3|5|
|worst / average reads|1 / 1|3 / 2.5|5 / 3.25|5 / 3.5|5 / 4.5|3 / 3|5 / 5|

The greedy rule equals the minimum over orderings. This matches the scalar definition as I know it; I was offline and did not check the papers, and the authors state they read only summaries.

**Unstated choice.** Leap is computed for one mixed bit in isolation. The network has 15 outputs, a shared trunk, and an operation input.

* Per *output token*, with the operation as an input, some tokens in D, G and E have leap 2, and some in F have leap 4, because the other operation sends an untouched bit to that position. Example, seed 2401, cell D: five tokens at 2, seven at 3. All I, A, C tokens stay at 1.
* *Pooled over all 15 outputs*, leap is **1 in every cell and seed**: the untouched outputs already reveal b, c, d, e at order 1. Under that reading leap would predict no difference. I do not claim this is the right reading for these networks, but the report must say which one it uses.

## Attack 2 · Shared conditions within a seed: PASS

All cells and twins of a seed and model have one initial digest. My own regeneration of the batch rows matches the logged hash for all five seeds. Inputs, split and wiring are generated without reference to the cell. Two limits: the log hashes the rows but not the operation draws (shared by code reading only), and **one train/held split serves all seeds**. Also, each cell is a single function, so seeds do not replicate over functions with the same leap.

## Attack 3 · Rival explanations: FAIL (rivals remain, report does not exclude them)

"Splits" means it separates {I,A,C} from {D,E,G,F} with no overlap. Last columns: absolute Spearman correlation with median T95. With seven cells and heavy ties, differences between these correlations mean little.

|Property of a mixed bit|I|A|C|D|G|E|F|Splits|H|T|
|---|---|---|---|---|---|---|---|---|---|---|
|**leap**|1|1|1|3|3|3|5|**yes**|.90|.89|
|**total influence (mean Fourier degree)**|1|2|2.25|3|4|3|5|**yes**|.91|.93|
|**noise sensitivity, 5% flips**|.050|.094|.103|.130|.171|.136|.205|**yes**|.90|.88|
|**Fourier mass at order ≤2**|1|.75|.69|.5|0|0|0|**yes**|.93|.84|
|**best linear-threshold accuracy**|1|.875|.875|.8125|.719|.75|.6875|**yes**|.91|.89|
|**mixer h is one threshold gate**|y|y|y|n|n|n|n|**yes**|.97|.91|
|average reads|1|2.5|3.25|3.5|4.5|3|5|no, only E|.78|.90|
|first order|1|1|1|1|3|3|5|no, only D|.70|.63|
|mean of h|0|¼|¼|¼|½|½|½|no, only D|.84|.73|
|maximum sensitivity|1|3|4|5|5|3|5|no|.75|.91|
|input count; worst reads|1|3|5|5|5|3|5|no|.60|.75|
|algebraic degree over GF(2)|1|2|3|2|2|1|1|no|.13|0|
|best degree-2 GF(2) predictor|1|1|.875|1|1|1|1|no|.34|.32|

Trivially excluded: output balance (½ everywhere), entropy of the physical distribution (15 bits everywhere, bijections), and pairwise correlation of mixed outputs (exactly 0 in every cell and seed).

* Total influence also fits *inside* the hard group. It ranks D and E below G below F, as final accuracy does in both models. Leap ties D, E and G, which the report itself calls incomplete. This is post hoc, and D's accuracy floor is .75 against .5 for E, G and F.
* "The higher-order structure alone separates them" (C and D) is therefore loose. C and D also differ in influence (2.25 / 3), threshold form, linear approximation, low-order mass, average reads (3.25 / 3.5) and best accuracy with one input missing (.875 / .75). "Still differ in nonlinearity" in Limits does not tell a reader that these fit equally well.
* **This is testable in the same design.** I enumerated all 65,536 mixers h(b,c,d,e) in exact integer arithmetic (Parseval exact on every row; the seven cells reproduce the table; 1,882 threshold functions, the known count). Among those with five inputs and leap 1, influence runs from 1.5 to 4.5; 31,072 have influence ≥3, and none of these is a threshold gate. Another 17,600 have influence below 3 and are not threshold gates. Training a few of each would separate leap from influence and from threshold form. Leap 3 always has influence ≥3 here, so the leap-1, high-influence cells are the decisive ones.

## Attack 4 · Thresholds and whole answers: PASS

C before E and C before D are **5/5 in both models, main and twin runs**, at mixed-bit thresholds of 90, 95, 97 and 99%, and at whole-answer thresholds of 50, 90, 95 and 99%.

|Seeds learned, mixed bits (H / T)|90%|95%|97%|99%|
|---|---|---|---|---|
|D|2 / 4|1 / 1|1 / 0|0 / 0|
|G|0 / 1|0 / 0|0 / 0|0 / 0|
|E|0 / 4|0 / 3|0 / 3|0 / 3|

* P4 (D before G) misses at every threshold, but reaches 4/5 in T at 90% (2/5 in H). Final accuracy is higher in D than G on 5/5 and 4/5 seeds. The miss is largely censoring, not evidence that D and G are equal.
* Whether D or E is harder depends on model and threshold. Only the contrast with leap-1 cells is stable.

## Attack 5 · Read cost: PARTIAL

* Worst-case single-bit reads do not order the cells: PASS.
* Average reads: "the opposite order" is true for C against E, the pair in the headline, by only 3.25 to 3; it is not true in general. For C against D average reads predict the **observed** order, and E is the only cell out of place. The same correction applies to input count, which ties C with D.
* Whole-answer reads are 15 in every cell, so they predict no difference. The report omits this, though the protocol states it.
* F016 already says its separation "is not a lower bound on the full-vector training objective". AX24 agrees with that caveat; it does not refute F016.

## Attack 6 · Pilot, order, timestamps: PASS on the record, with limits

* Pilot files hold only cells I and A, seed 9401. Both models reached 95% on A at step 500, so the committed rule gives 4,000. Between pilot and registration the runner changed only in evaluation interval (250 to 100) and one dead expression. I found no trace of other AX24 runs in this repo's tree, `scratch/` or the reflog; the stale old copy named in HANDOFF was not searched.
* Local order: pilot rule 19:11:59, pilot done 19:14:37, registration 19:15:30, receipts 19:15:31, runs from 19:15:39 to 20:17:20, raw commit and `score.json` both 20:17:28, report 20:18:31.
* Externally proved: the protocol text existed by 00:15:30 GMT, and the evidence files by 01:18:32 GMT.
* **Not proved:** (a) that no AX24 training happened before the opening stamp; (b) that runner and scorer were frozen then, since the opening stamp covers only the protocol, which names the scorer without a hash; (c) that there were no discarded runs; (d) blindness before scoring. The runner printed T95 live and T finished 11 minutes before the raw commit, so "committed before scoring" is commit order only.

## Protocol against runner and scorer: PASS, with notes

Task, split, wiring, cells, optimizer, warm-up, clipping, budget, run grid, twins, control, censoring, margin and all six gates match the text. Notes:

1. **The report exceeds its registered conclusion.** The protocol says that if P2 hits, "conclude only that at this size and budget input count and worst-case read cost do not order learnability". The title and headline credit the jump, and average reads were added afterwards (disclosed as post hoc).
2. T95 uses the first 1,024 held states; final accuracy uses all 4,096. Stated in the protocol, not in the report.
3. The handoff required equal single-bit correlations across doses. That holds for C and D but not for C and E, the decisive pair. The report gives the clue difference but not the departure from the requirement.
4. Wall time is reported as about 75 minutes. File times suggest about 62 (19:15:39 to 20:17:20); I cannot see what the authors timed.

Checked and correct: held and training mixed accuracy agree within .7 points; equal medians for A and C; twin shifts up to 1,000 steps; P6 = .939 with ties; control 50.4 / 50.3% and 0 exact.

## Attack 7 · Overclaims and suggested wording

|Now|Suggested|
|---|---|
|Title: "The largest jump between clues, not the number of inputs"|"Neither input count nor worst-case read cost orders learnability; leap is one of several properties that do"|
|"Input count and read cost, worst-case or average, predict the opposite order." (True for the headline's C against E pair, but reads as general)|"For C against E, input count and read cost (average only narrowly, 3.25 to 3) predict the opposite order. For C against D, count and worst-case reads predict a tie; average reads predict the observed order."|
|"Read cost does not order learnability here."|"Worst-case single-bit read cost does not order learnability here. Average reads misplace only cell E. Whole-answer read cost is 15 in every cell."|
|"The higher-order structure alone separates them."|"They differ in leap, and also in total influence, noise sensitivity, low-order Fourier mass, linear approximability and whether h is a threshold gate. AX24 cannot tell these apart."|
|"gives no clue until all three are combined"|Add: "for that output bit alone; other outputs reveal b and c directly"|
|"Leap is not a complete description ... Clue size is a candidate"|Add total influence as a candidate: D and E 3, G 4, F 5|
|"candidate for the transferable invariant"|"The easy/hard split appeared in both models; which property causes it is open"|
|"replication" of leap complexity|"consistent with leap complexity, computed per output bit; not a test against rival measures"|
|"Wall time was about 75 minutes"|State what was timed; file times suggest about 62 minutes|

## Overall

**Established with caveats:**

1. C before E and C before D, in both models, 5/5 seeds, robust to rounding and to every threshold tried. Input count and worst-case single-bit reads fail to order these seven cells at this size and budget.
2. Not established: that leap, rather than influence, noise sensitivity, low-order mass, linear approximability or threshold form, is the cause.
3. Leap is per output bit; pooled over outputs it is 1 everywhere.
4. One function per cell, one split, one budget, one optimizer.

Propagate only the first item until the headline, the average-read sentence and the C/D sentence are corrected. The next experiment should cross leap with influence as described in Attack 3.
