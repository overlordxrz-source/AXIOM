# AX25 · Independent adversarial review

Evidence reviewed at `15cf031` (branch `axiom/ax22-ax23-f010`), reviewed by an independent agent that did not produce the work. Environment: offline, CPU, repo `.venv` (Torch 2.15.0, NumPy 2.2.6, as in the run headers), one training job at a time, one thread. Scratch, with every script and output named below: `/private/tmp/claude-501/s/351255351757/scratchpad/ax25review`. No existing file was modified; this file is the only one written in the repo.

**Verdict: ESTABLISHED WITH CAVEATS.** The packet replays exactly. P1 before D holds 5/5 in both models, on twins, at every accuracy threshold I tried and on whole-answer accuracy. The design numbers are exact and I reproduced them with my own code. The refutation logic is valid: a property that is equal on P1 and D cannot alone order them. But the report understates how many other properties differ between P1 and D (at least ten more). The cell-selection rule left out the one pool class that controls the remaining rival, best threshold accuracy. In HRLR, that rival was the only property in my table that ordered all twelve AX24+AX25 cells. I trained that class (two members, one seed per model), and it was learned by both models. That refutes best threshold accuracy as sufficient on one seed, and it strengthens the report's leap reading. The wording must still change, as listed at the end.

## Packet rows

|Row|Verdict|Evidence (exact output)|
|---|---|---|
|1 Protocol stamp|PASS|Exit 0; `grep -c "Verification: OK"` = `4`; `Time stamp: Dec 17 01:51:54 2026 GMT` (both authorities). Registration commit `00ddb53` 20:51:53 −0500 (= 01:51:53 GMT) also holds runner, scorer, design, preflight. Run headers' sha256 of `ax25.py`, `ax24.py`, the protocol and `digicert.tsr` equal the current files (`90a9d983…`, `fd739f60…`, `d85fc787…`, `1da80a77…`).|
|2 Design|PASS|`cmp c.json results/AX25/design/candidates.json` → identical (exit 0, empty stderr, 20 s).|
|3 Preflight|PASS|`cmp p.json results/AX25/design/preflight.json` → identical, budget lines included.|
|4 Score|PASS|`cmp score.json results/AX25/score.json` → identical; `selftest` → `scorer self-test passed`.|
|5 Sample retrain|PASS|4/4 runs, only `cpu` differs. `H P1 2401 differing keys: ['cpu'] final 0a4232d6aacd T95 900`; `H D 2402 differing keys: ['cpu'] final 5d55bda58cb1 T95 None held mixed 0.88266`; `T P1 2401 differing keys: ['cpu'] final fbdb7399894d T95 500`; `T D 2402 differing keys: ['cpu'] final 179ecc3b022a T95 3900 held mixed 0.96283`.|

Row 5 shows determinism on this machine, not robustness.

## Own recount from raw curves (key number recomputed)

From `results/AX25/{H,T}.jsonl` by my own code (`recount.py`), using the curve and not the stored T95: 50 runs per model, no non-finite loss, one initial digest per seed across cells.

|Threshold (mixed bits)|P1<D H / T|twins P1<D|D learned H / T|Q1 learned H / T|C<R1 H / T|
|---|---|---|---|---|---|
|90%|5 / 5|5 / 5|2 / **4**|0 / 5|2 / 2|
|95% (registered)|5 / 5|5 / 5|1 / 1|0 / 5|2 / 2|
|97%|5 / 5|5 / 5|1 / 0|0 / 5|3 / 3|
|99%|5 / 5|5 / 5|0 / 0|0 / 4|3 / 3|

P1<D is also 5/5 in both models at whole-answer thresholds of 50, 90 and 95%. Medians at 95% match the report: P1 900/500, P2 1700/800, Q1 4100/2100, R1 800/500, R2 1100/600, C 700/400.

* P1 before D is robust. "D was learned on 1/5" is threshold-dependent: at 90% the transformer reaches it on 4/5 seeds. D's final held mixed accuracy is .86–.97 (H) and .83–.96 (T), above its .75 floor, so D is partly learned, not unlearned.
* HRLR's Q1 final accuracy is .76–.84, still below 95% everywhere.

## Attack 1 · Is P1 matched to D? PASS on the listed items, FAIL on "they differ in leap and slightly in best threshold accuracy"

Exact spectra (own fast Walsh–Hadamard transform, `props.py`; also by hand):

* D: y = a⊕b(c⊕d⊕e) has coefficients {a} ½, {a,b} ½, {a,c,d,e} ½, {a,b,c,d,e} −½.
* P1: y = a⊕[exactly one of b,c,d,e] has coefficients {a} ½, {a,x} −¼ for each of the 4 x, {a + three of b..e} +¼ for each of the 4, {a,b,c,d,e} ½.

The Fourier weight per level is **identical**: ¼ at orders 1, 2, 4 and 5 in both. The per-variable influence vector is also identical (a 1, others ½). So influence, noise sensitivity at **every** rate, and low-order mass at every cutoff are equal. That is a stronger match than the report states. Worst reads (5), missing-one ceiling (.75), mean of h (¼), max and average sensitivity (5, 3), block sensitivity and certificate complexity (5) are equal too.

They still differ, besides leap (1/3) and best threshold accuracy (.84375/.8125), in:

|Property|P1|D|Which looks "easier"|
|---|---|---|---|
|nonzero Fourier coefficients|10|4|D|
|spectral L1 norm|3|2|D|
|Fourier entropy (bits)|3|2|D|
|largest order-2 coefficient|¼|½|D|
|smallest nonzero coefficient|¼|½|D|
|variables appearing at order ≤2|5|2|P1|
|GF(2) degree (ANF terms)|3 (9)|2 (4)|D|
|best GF(2)-quadratic fit|.875|1.0|D|
|average decision-tree depth; minimal leaves|4.25; 22|3.5; 18|D|

Most of these make D look simpler, yet D was the hard cell. That is consistent with leap, but "they differ in leap" must read "they differ in leap and in at least these".

## Attack 2 · Other properties that split learned from unlearned: PARTIAL (rivals exist on the 8 cells; none survives the wider set)

I computed 31 properties of y for the 8 AX25 cells plus AX24's I, A, E, F (`props.out`, `split12.out`). All of influence, noise, low mass and best threshold accuracy agree with the design file. Learned sets at the registered 95% rule:

* H: {C, P1, P2, R1, R2} against {D, G, Q1}.
* T: {C, P1, P2, R1, R2, Q1} against {D, G}.

|Splits the 8 AX25 cells in|Properties|
|---|---|
|both models|Fourier entropy; best GF(2)-quadratic fit (each with a different cutoff per model)|
|HRLR only|**best threshold (LTF) accuracy**|
|transformer only|leap; sparsity; L1 norm; smallest coefficient; weakest clue on the best path; GF(2) degree|
|neither|influence, noise, W1–W5, low mass, Fourier degree, largest order-2 coefficient, variables at order ≤2, ANF terms, mean h, sensitivity, block sensitivity, certificate, decision-tree depth/average/leaves, best affine fit, threshold form of h|

Adding AX24's I, A, F (learned I, A; unlearned F) and E (unlearned in H; 3/5 in T, so left out for T):

* Fourier entropy, quadratic fit, sparsity, L1 and GF(2) degree all **fail**. For example, A = b·c is exactly quadratic and has entropy 2, yet it was learned.
* **Leap** splits all 11 transformer cells.
* **Best LTF accuracy** split all 12 HRLR cells (learned ≥ 27/32, unlearned ≤ 26/32). It was the only property in my table that did, and it also explains Q1's HRLR failure (.75).

The report calls this gap "small … not controlled". In HRLR it was, before my extra runs, the best single-property account of the data. That is the decisive rival (see Attack 3).

Under the 90% threshold, D counts as learned 4/5 in T and leap no longer splits T. These label-based splits are therefore fragile; the pairwise ordering P1<D is not.

## Attack 3 · Selection-rule bias: FAIL for the rule, PASS for the conclusion after extra runs

The pool (leap 1, influence 3, first clue ½ at order 1, h not a threshold gate, five inputs) has 352 functions in exactly **3 NPN classes** (my own enumeration, `pool.out`):

|Class (smallest h)|members|mass ≤2|best LTF|selected|
|---|---|---|---|---|
|278 (P1)|32|.5|.84375|yes|
|360 (P2)|128|.3125|.84375|yes|
|390|**192**|.375|**.8125 (= D)**|**no**|

The rule (smallest truth table, then a new class) picked the two smaller classes. It skipped the largest class, which is also the only one that matches D on best threshold accuracy. That was not deliberate, but it left the one listed rival uncontrolled. My Q-pool check confirms the design's other claims: Q1's class (192 members) is the only leap-1, non-threshold, first-order class at influence 4, and with a ½ clue influence tops out at 3.

**Extra runs** (forecast written first, `predictions_extra.txt`: P(learned, H) = .65, T = .85; flag if unlearned in H). AX24's `train` was unchanged; seed 2401; initial digests equal the AX25 seed-2401 runs (`9ca408ef6bdd` H, `0a0e43ad015a` T). One job at a time, each under 1 minute.

* X390 is the smallest member of class 390.
* X585 is 390 with input b negated (same class). Input negation is not absorbed by the wiring.
* I dropped my first choice, 65145, before running it: it is the bitwise complement of 390, which only flips the target.

|Cell, seed 2401|HRLR T95, held mixed|Transformer T95, held mixed|
|---|---|---|
|X390|**1300**, .9935|**1000**, 1.0|
|X585|**1700**, .9996|**1000**, 1.0|
|(P1, AX25)|900|500|
|(D, AX25)|none, .856|none|

Forecast scored: both hits. Both learned in both models, slower than P1 (lower low-order mass, post hoc). On one seed, this refutes best threshold accuracy as a sufficient ordering property in HRLR: X390 equals D on it (and on influence) at leap 1, and was learned. It also confirms the P1/P2 result is not an artifact of picking small truth tables. After these runs, **no single property in my table orders all HRLR cells**: leap fails on Q1, best LTF on X390.

## Attack 4 · Scorer and validity gate: PASS

* The gate compares initial and final digests, T95, curve and prediction hash for C, D and G, all five seeds, both models, as stated. My stronger check: all 20 shared runs, D twins included, are identical in **every field except cpu** (`replay_extra.out`).
* The `t95` function asserts the stored T95 equals the curve's first crossing; censoring is at 4,100; the margin is ≥200; the K rules match the protocol.
* The self-test covers a tamper case.
* Limits:
  * The gate shows that AX24's code path is undisturbed by adding cells. It does not test the new cells; preflight does that, but only on depends, leap and first clue.
  * The `ax24()` loader does not check headers.
  * The stamp covers the protocol only; scorer and runner are frozen by commit order (`00ddb53` before runs), not by the timestamp.
* Stderr dates the launch at 01:51:59 GMT; the report says "about 01:53".

## Attack 5 · Wording: PARTIAL

"Five of six rivals refuted as sufficient" is logically fine as a single counterexample, provided P1<D is real, which it is (5/5, both models, twins, all thresholds). It needs three qualifiers:

1. The six-property list was not exhaustive (Attack 1).
2. "Refuted as sufficient" means "cannot alone order these cells in this setting". It does not mean those properties have no effect: post hoc, low-order mass tracked speed within leap 1.
3. It rests on one function pair.

## Under-justified premises

1. Leap is computed per mixed output bit; pooled over the 15 outputs it is 1 everywhere (stated in Limits; still the main conceptual gap).
2. The binary "learned" labels depend on the 95% threshold (D is 4/5 in T at 90%).
3. One train/held split; one function pair for the decisive contrast; Q1 is a single class, so "clue size matters" is one cell, in one model.
4. Selection rule as above; best-LTF control now rests on one seed of a reviewer's post hoc run.

## Overclaims and suggested wording

|Now|Suggested|
|---|---|
|"They differ in leap (1 against 3)."|"They differ in leap (1 against 3), and also in spectral sparsity (10/4), L1 norm, Fourier entropy, coefficient sizes, GF(2) degree, decision-tree size and best threshold accuracy; most of these make D look simpler."|
|"Of the review's list, best threshold accuracy (.844 against .8125) still differs. That gap is small, but it was not controlled."|"Best threshold accuracy still differs. In HRLR it alone ordered all twelve AX24+AX25 cells, including Q1. The pool's third class (h = 390, best LTF .8125 = D) was not selected. An independent reviewer's post hoc run (one seed per model, two members) found it learned by both models (HRLR 1,300 and 1,700; transformer 1,000), so best threshold accuracy is not sufficient either."|
|"Five of the AX24 review's six rival properties are refuted as sufficient to order these cells."|"…cannot alone order P1 and D (one function pair, five seeds; the rival list was not exhaustive)."|
|"D on 1/5"|"D reached 95% on 1/5 seeds (4/5 at 90% in the transformer; final accuracy .83–.97)"|
|"Threshold form of h had no visible price."|"No price under the registered 4-of-5 rule; C was faster than R1 on 2/5 seeds at 95% and 3/5 at 97–99% in both models."|
|Headline "leap 1 was learned and leap 3 was not"|Keep, but add "for this pair"; leap does not order HRLR's Q1.|
|"launch about 01:53 GMT"|"launch 01:51:59 GMT (stderr file time)"|

## Overall

**Established with caveats:**

1. P1 before D, 5/5 both models, robust to twins, thresholds and whole-answer accuracy.
2. Equal total influence, noise sensitivity (all rates), low-order mass, missing-one ceiling and single-bit correlation therefore cannot alone order these cells.
3. Best threshold accuracy is also not sufficient (reviewer's post hoc X390/X585 runs, one seed per model; worth registering at five seeds).
4. P1 and D differ in at least ten properties besides leap, so "leap is the difference" is not isolated.
5. Leap is not sufficient (HRLR Q1). No single property tested orders all HRLR cells.
6. Threshold form: no price at the registered rule only.

Propagate after the wording corrections above.
