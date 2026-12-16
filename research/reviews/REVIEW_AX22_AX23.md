# AX22 and AX23 · Independent adversarial review

Evidence reviewed through `9b19be5`. Reviewer did not produce the work. Verdicts:

* **AX22: established with caveats.** Every count, gate and training run reproduces. The wording needs five repairs, and the "9 input bits" dose reading is confounded by the graph weights.
* **AX23: established with caveats.** Every count, gate and training run reproduces and no held-out leak was found. The wiring arm is the native task (confirmed directly), and the HRLR/transformer differences are no larger than differences produced by rounding alone.

Environment: offline, CPU, one thread, packet variables, repo `.venv` (Torch 2.15.0). All scratch output in a fresh `mktemp -d` directory; nothing written to `results/`. An unrelated F010 job shared the machine, which affects timing only.

## Packet rows

|Row|Verdict|Key evidence|
|---|---|---|
|Receipts|PASS|Both `verify.sh` exit 0, every check `Verification: OK`. AX22 signed Dec 15 23:51:50/51 GMT, AX23 23:52:30 (both authorities). AX20 manifest entries all OK.|
|Closing|PASS|AX22 18/18, AX23 20/20 entries OK. Closing stamps Dec 16 23:43:07 (both authorities, AX22) and 23:43:07/10 (AX23).|
|Recounts|PASS|Both `audit.py` exit 0, empty stderr, stdout byte-identical to the archive.|
|Full replay AX22|PASS|Exit 0, 58.3 s. `{'P1': False, 'P2': False, 'P3': True, 'P4': False}`. JSON has zero differences after excluding `cpu`, `elapsed`, `maxrss_mac_bytes`. All six final digests equal (B: `dedd1301645b`, `6c0e663b30d0`).|
|Full replay AX23|PASS|Exit 0, 93.1 s. `{'P1': True, 'P2': True, 'P3': False, 'P4': False, 'P5': True}`. Zero differences after excluding the same fields plus `frozen_at`. All twelve final digests equal. `endpoints.pt` and `endpoints.sha256` byte-identical.|

Replay stderr holds only OpenSSL configuration notices. Bitwise replay shows determinism on this machine, not robustness; see the rounding test below.

## Attack 1 · Protocol against runner

**AX22: PASS, with one PARTIAL clause.** Generator seed+22000, full even 1200×16 matrix then full odd, canonical row order, 16+16 per step, one schedule across arms, whole-answer endpoint, gates, orientation, (operation, lower weight) cells, exact expectation, singleton treatment and all four named controls match the text. The audit rebuilds the schedule exactly.

* PARTIAL: "Verify both receipts". The runner verifies AX22 and AX20's closing receipt, but AX21 (the source of the P1/P2 reference) is only pinned by git diff. I verified AX21's opening and closing receipts and manifest by hand: all OK.
* Unstated choices: the 150-step warm-up is inherited from AX13; "insufficient" on one seed overrides a clear miss on the other, whereas `audit.py` would return a boolean (case not triggered); the tie rule uses row index, equivalent within an operation.

**AX23: PASS on everything that determines the scores, PARTIAL on two reporting clauses.** Schedule generator, 8 rows in each parity × operation cell, 100-step warm-up, AdamW, clipping, 1,000 updates, architecture wiring, ridge objective, 137-row shift, cycle-only probes and gates match. I wired both models from the protocol text using `axiom.hrlr.models` with my own training loop: all four dense endpoints came out bit-identical to the archive.

* PARTIAL: "Keep ... original sources on failures". `experiments/ax23.py` and `results/AX23/test.py` were created 18:40:28 and modified 18:40:49, and `test.exit` was created 18:40:32. An earlier preflight therefore ran, and its source and output are not archived. The report discloses the numpy-to-torch ridge change, but the original is missing. No evidence that it involved registered training.
* PARTIAL: "report oracle undo". The undo is checked inside `setup()` but never reported as a result.
* Unstated choices: the rejection stream (4096×28 int8 blocks, four quotas filled from one stream, orientation as drawn first) is needed to reproduce the data and is not in the protocol; the schedule's draw shape (1000,4,8) and cell order (even/cycle, even/swap, odd/cycle, odd/swap) are also unstated; the runner's direct edge oracle checks only row 5 of each split (I checked every held row); evaluation batches of 512; training-set exact scores are unregistered, as labelled.
* `verify.sh` pins `h3e2_fit.py` and `axiom/` but not `h3e2_orbit.py` or `h3e2_size.py`, which supply `digest` and `h`. Git shows no change to them since the protocol commit.

## Attack 2 · Held-out leak: PASS (none found)

In code order, all twelve models are trained, saved and hashed before any held input reaches a model. Schedules index only the 8,192 training rows. Probe centring and fitting use training rows only. Held arrays do exist earlier for split checks. That ordering is a property of the code; file times (`endpoints.pt` 18:42:10, run end 18:42:31) are consistent with it but are not proof.

Own-code rebuild of the split (no repo imports): data hashes match; 8,192 training rows without twins and 1,024 held rows with twins; equal parity counts; complements adjacent; no duplicates or overlap. Twin status was unchanged in 15,120 random relabel-and-complement checks. As a second argument, a separate isomorphism invariant (closed-walk counts plus vertex profiles) gives 4,001 training and 950 held classes with **zero shared**, so no held graph is isomorphic to a training graph.

Own-code held exact, all twelve models match; for example 2302 native H 1948/2048, 2302 native T 2048/2048, 2303 dense T 0/2048. My own forward pass from the saved endpoints gives identical prediction bytes for all twelve.

## Attack 3 · MAC match: PASS

PyTorch's `FlopCounterMode`, which does not use the runner's formula, counts 2,311,168 for **each** model on one row. That is exactly 2 × (1,153,792 + 1,792). The split differs slightly (H 423,424 in attention products, T 426,880). Scope: matrix multiplications only. Layer norm, GELU, softmax, additions and embeddings are excluded, as is the backward pass. Parameter counts include position rows never used (640 in H, 608 in T).

## Attack 4 · Exchangeability (AX23 limit 2): PASS, argument confirmed

Analytically: position is visible only through the i.i.d. position-embedding rows; attention over memory does not depend on order; slots and output queries do not index inputs; AdamW, weight decay and global-norm clipping commute with permuting rows. T's operation token keeps its own row 28.

Direct test on synthetic parity-balanced graphs with the registered wiring permutation. A native model starts from the wiring model's weights with its position rows permuted to match. Entries are the largest absolute loss difference.

|Model, precision|Matched rows|Unpermuted (control)|Inverse permutation (control)|
|---|---:|---:|---:|
|H, float64, 300 steps|8.7e-14|6.6e-2|1.2e-1|
|T, float64, 300 steps|3.1e-14|1.2e-1|1.2e-1|
|H, float32, first 100 steps|1.8e-7|3.4e-3|2.8e-3|
|T, float32, first 100 steps|2.3e-6|4.5e-2|3.2e-2|

Both controls fail as they should.

**New finding: the final exact score is numerically fragile.** In float32, the matched pairs are the same run up to rounding, yet after 1,000 steps exact scores were 88.2% (wiring) vs 98.4% (native) for H and 90.6% vs 94.5% for T. Loss differences had grown to about 0.06. Rounding alone therefore moved this endpoint by 10 and 4 points (one seed per model, synthetic graphs, so this shows the size of the effect, not its distribution). The reported H/T gaps (0.83 to 9.23 points) and the native/wiring gaps are of the same size and cannot be read as architecture or view effects. P1, P2 and P5 margins are much larger than this and are not threatened.

"Replicate" also needs a qualifier: native and wiring runs on one seed share schedule and non-position weights, so they are dependent draws from the same distribution.

## Attack 5 · F016 read cost: PASS as narrowly stated

On the AX22 support the zero input and all ten unit inputs are legal and have distinct answers, so the whole answer needs ten reads in the worst case for B and C alike. It is correct that this number does not separate them. F016 never claimed to predict learning, and its **single-bit** cost (9 vs 1) orders the arms the same way fit does. "The F016 read-count does not predict this" should name the whole-output count. C also changes the target.

## Attack 6 · AX22 recount and claims

**Own-code recount: PASS.** Rows, actions and decoding rebuilt without repo code. Positive control: A gives 360/1970 and 355/1912. B gives 41/229 and 39/85; C gives 366/2026 and 368/2041.

**Double-error excess: PASS, and it survives a stricter null.** There were no invalid predictions, so "eligible" equals "both wrong". The finer null re-pairs only within the same operation and the same graph isomorphism class. The permutation columns are the reviewer's post hoc check (2,000 shuffles), not a registered test.

|Seed, arm B|Eligible|Observed|Registered null: expected, excess|Finer null: expected, excess|Largest shuffled count, registered / finer|
|---|---:|---:|---|---|---:|
|8221|982|194|37.15, 15.97 pp|42.85, 15.39 pp|57 / 65|
|8222|1,096|123|16.31, 9.73 pp|18.96, 9.49 pp|32 / 36|

The excess is thus not explained by graph type. It shows matched errors across complements, not a mechanism. P4 remains a miss.

**New finding: what balancing removed.** In B, odd graphs arrive fully inverted and even graphs unchanged. Under the natural mix the correlation between a true bit and its own presented bit is −0.695. Under 16+16 batches it is **exactly 0** (largest other single-bit correlation 0.152). Balancing therefore did more than change frequency: it deleted the strongest single-bit cue. This fits the collapse, but AX22 did not isolate it. It is also consistent with AX21: always inverting scores 84.8% on natural rows, above both AX20 B results.

**New finding: the "9 bits" label is confounded.** The support excludes weights 4 and 6, so even graphs have weight 0, 2, 8 or 10. The rule "invert if and only if the presented weight is between 3 and 7" solves 100% of even and 96.1% of odd rows, 98.0% balanced, with no parity computation. Each bit formally depends on nine others, but a simple weight threshold nearly solves the task. AX23 dense has no such excluded weights. The 1 / 9 / 27 ordering therefore compares different kinds of function as well as different sizes. A dose test should use a support without this shortcut and control single-bit correlations.

## Sentences that claim more than the evidence

|Report|Sentence|Suggested wording|
|---|---|---|
|AX22|"The fit AX20 reported for arm B depended on odd graphs dominating the data."|"AX20's arm B fit did not survive parity-balanced batches at the same clock. Balancing changes frequency, gradient noise and single-bit correlations together; the cause is not isolated."|
|AX22|"C − B widened from 31/20 pp (AX20) to 88/92 pp."|The two figures use different metrics. "On equal-parity means, C − B widened from 56/51 pp to 88/92 pp; on all rows, from 31/20 to 88/95 pp."|
|AX22|"The F016 read-count does not predict this."|"F016's worst-case **whole-output** read count does not separate these arms. Its single-bit count (9 vs 1) has the same order as fit."|
|AX22|"It is above chance on both seeds."|"Observed matches exceed the cell-marginal expectation on both seeds; no test was registered."|
|AX22|"the first measure here that overall accuracy cannot produce"|"a measure that overall accuracy does not determine". The reviewer's finer null supports this.|
|AX23|"training loss stayed at ln 2 ≈ 0.693 for all 1,000 updates"|Only every 100th minibatch loss was saved. My bit-identical reruns logged every step: range 0.689 to 0.706, final full-training loss 0.6931 to 0.6932. "At every saved step (each 100th), loss was near ln 2."|
|AX23|"so nothing was learned"|"no fit above chance was detected (training exact 0, training bits 50.0–50.5%)."|
|AX23|"HRLR showed no advantage anywhere"; "T ≥ H in all six cells"|"HRLR's held exact score was lower in four cells and tied at zero in two. Gaps are within the endpoint variation that rounding alone can cause, so no ranking follows."|
|AX23|"P2 ... hit ... Only the exact score carries information."|"The exact half is, by limit 2, another draw of the native task. P2 as a whole is not evidence of discovering hidden wiring."|
|AX23|"The wiring arm is a replicate"|"a dependent replicate (same seed, schedule and other weights)".|
|AX23|"What changes is how many input bits each output bit depends on: 1 ... 9 ... or 27"|Add: "AX22's support lets a weight threshold nearly replace parity, and single-bit correlations also differ, so the 9 and 27 points are not on one scale."|

The AX23 headline "transferred to unseen graph structure" is true only with limit 3 beside it: the target is one fixed rewiring for all graphs. The headline should say so.

## Commit order: PASS for the recorded sequence, PARTIAL for exclusivity

Local times, −0500. Protocols committed and signed Dec 15 18:51:50 to 18:52:30. AX22 runner frozen `d8025af` Dec 16 18:37:41, results `262908d` 18:39:04. AX23 runner frozen `3d97188` 18:40:52, results `6919d08` 18:43:06. Manifests `b6dab36` 18:43:07, closing receipts `18d67e3` 18:43:10, reports `9b19be5` 18:44:37. Archived source, live source and the source hash inside each `run.json` agree.

What this cannot prove:

* That nothing was run or viewed before the freeze commits, or that no unlogged runs exist. Commit and file times are local and unsigned. AX22's `run.json` was created in the same second as its freeze commit.
* Independence of AX23's code from AX22's outcome: the AX23 runner was frozen after AX22's results were committed. Its protocol was signed a day earlier.
* Anything about the reports. They are outside both manifests and postdate the closing stamps. The "Together with AX22" section is post hoc.

## Overall

**AX22: established with caveats.** Training fit only, two seeds, one clock. Safe to propagate: parity-balanced batches reduced B to 11.16% and 7.37% equal-parity exact while C reached 99%; P3 hit, P1, P2 and P4 missed; matched double errors exceed expectation and survive a graph-type null. Not safe: odd-graph dominance as *the* cause, or B as a clean nine-bit parity dose.

**AX23: established with caveats.** Safe to propagate: both models fit and transfer a fixed edge rewiring to twin-containing graphs, both stay at chance under dense parity at this budget, and the hits and misses are as scored. Not safe: any HRLR/transformer ranking, hidden wiring as a harder test or as discovery, or structural reasoning.

Apply the wording changes before propagating either report.
