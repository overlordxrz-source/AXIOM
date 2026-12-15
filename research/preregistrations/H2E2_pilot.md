# H2-E2 pilot · frozen before execution, 2026-12-15

Prior art: [Program 002](../PROGRAM_002.md) proposes learning the judge;
[H2-E1v2](../experiment_reports/H2E1v2.md) tested fixed regrowth (R
inconclusive, M reversed under R2). This tests only a learned ranking at
one common checkpoint. No network, regrowth, consolidation or B5 equivalence.
Keep actual frozen B5 for a later architecture-matched study.

For each of 24 independent seed blocks (0–23), train a new judge using
eight episodes each of signed three-term addition and signed pair product
plus singleton. Then freeze it for four episodes each of signed 2:1
multiplexing and signed five-input majority. Distinct functions by output
range across splits; randomize operand order and signs. Each episode has
a fresh base model. Unseen means new mechanism for the judge, **not**
zero-shot: every arm gets the same local fit and may use local probes.
No test query labels in fit, ranking or weight choice. Repeated draws
within a mechanism are not independent new families.

Shuffle all 64 six-bit ±1 inputs per episode: 16 fit, 12 probe, 36
query, without replacement. Eight modules (six coordinates, products
01 and 23); fit each slope separately as mean x*y. Sum retained outputs
without refit. Keep three by descending score, ties lower index.
Score = (4−a) times probe MSE increase on deleting one from full +
a times squared slope. Select integer a=0…4 minimizing pooled training
query SSE for kept triples; ties prefer lower a. Integer arithmetic in
units of 1/16 prediction, common probe scaling. Compare a=0 fixed ablation,
a=4 magnitude, uniform random triple, full eight and exhaustive best query
triple (infeasible oracle). Random triple reused as deletion control.

Transfer gate T: mean paired query MSE (fixed minus learned) has
lower nominal 95% t bound >0 separately in BOTH unseen mechanisms
(average four episodes within seed; df23, critical 2.069). Mechanism
gate M separately requires the same for MSE deleting learned top three
minus deleting random three from full. Report fixed deletion too.
Nonpositive means in either family contradict the corresponding strict
direction there; otherwise missing a bound is inconclusive. M alone
cannot show better transfer. No multiple-testing or population claims.
Forecast M passes 85%, T passes 35%. No tuning or replacement runs.

Charge meta-training including episode fit, probes and all five candidate
query evaluations; report actual CPU timings and logical module/sample
counts, including deployment ranking vs fixed, separately from evaluation.
No cost-adjusted win claim. Abort on failed controls: planted orthogonal
three-signal recovery, wrong triple rejected, known mixture selection,
split integrity, oracle dominance and independent direct prediction check.
Run once `python3 -B experiments/h2e2_pilot.py > results/H2E2_pilot/run.json`
in a fresh output directory; review to stdout. Standard library, <30 s,
<512 MiB. Record errors/warnings, seed rows and gate outcomes; provisional
pending independent replay.
