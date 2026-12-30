# Independent replay · LINKFORM

Work in AXIOM. No outbound traffic or writes to committed paths. Use your own scratch. Source reads may use ../AXIOM-Library/data locally, not publisher requests. Local article v1 Table 26, 17 labels, 272 directed percentages, no diagonal/overall, roles distinct. Two textbook ballots. Full registration in research/preregistrations/LINKFORM.md. All exploratory.

| Files | Commands from root | Check |
|---|---|---|
| experiments/LINKFORM/data.py, solve.py, run.py | python3 -B experiments/LINKFORM/run.py | compare results/LINKFORM/replay.jsonl objectives. LP witnesses may differ, verify integer feasibility and cancellation |
| check.py | python3 -B experiments/LINKFORM/check.py | check.log, clean and wrong evidence |
| orders.py | python3 -B experiments/LINKFORM/orders.py | orders.jsonl, min K and attainable extrema, group masks may differ |
| predict.py | python3 -B experiments/LINKFORM/predict.py | project.log, initial predict.log is a prefix |

Try to refute the fitted objectives including reciprocal symmetrization, minimum number of rankings, missing-cell bounds, leakage, MAE, chance of overlooking a better order cover and source interpretation. Independent recalculation of a key result, precise output references, any scope problems. Important controls: 3-way conflict, reversed direction, wrong witness. Initial first.err is an earlier programming failure. The integer task has a monotone unknown response f(linear features), one curve except in the per-row opponent model. Minimum error is half the largest label gap that forces contradictory strict order when included. For grouping, each row imposes j before k if y_ik−y_ij>20. Test union acyclicity. Ignoring the hidden cell, predecessors bound its possible printed value below by y−20, successors above by y+20. Check extremal constructions independently where possible. Training-only reuses just companion sets not involving that row.

Last replay: python3 -B experiments/LINKFORM/partial.py should reproduce partial.log. The mathematical arguments are in research/foundations/H1/LINKFORM.md. The procedure in section 2 is a theorem for low-dimensional families, not the table algorithm in partial.py.
