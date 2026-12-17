# Review packet · X1c (transfer when checking costs as much as solving)

**Claim.** In X1's black box, predicting the state after 4,096 random actions: REDUCE (the group mechanism) is exact on every clean instance in all presentations at a median of 6 queries; unchecked transfer on ε-decoys is wrong 45–52.5% of the time (≈1/2, predicted from the parity argument before running); detection reduces decoy errors but costs 150–1,700 queries; 5/6 forecasts hit, C-f missed. Post hoc: detect-first routes minimise queries + λ·wrong only for 2.4L < λ < 7.2L.

|Step|File|Replay|Expected|
|---|---|---|---|
|1 Stamp|research/preregistrations/X1c.md, research/stamps/X1c|`sh scripts/verify_stamp.sh research/preregistrations/X1c.md research/stamps/X1c`|four `Verification: OK`|
|2 Self-test|experiments/x1c_predict.py|`.venv/bin/python -m experiments.x1c_predict selftest`|`x1c self-test passed`|
|3 Raw|results/X1c/main/run.jsonl|`.venv/bin/python -m experiments.x1c_predict full 10 4096 5151 > SCRATCH/run.jsonl`|identical|
|4 Score|experiments/x1c_score.py|`.venv/bin/python -m experiments.x1c_score results/X1c/main/run.jsonl`|== score.json|
|5 Envelope|experiments/x1c_envelope.py|`.venv/bin/python experiments/x1c_envelope.py results/X1c/main/run.jsonl`|== envelope_posthoc.json|

**Premises.** Truth by `hidden_run` equals real dynamics; the parity argument for decoy errors; FRESH states are nearly independent; the 50% decoy prior.

**Attack points.**
1. Is the parity argument right? Derive P(wrong) for TRY and REDUCE on a decoy independently; check whether the observed .45–.525 fits, per k and m.
2. Leakage: does any route touch hidden state or count queries wrongly? Is `hidden_run` identical to `Box.apply`'s dynamics?
3. Is C-c's "FRESH better" real at n = 80 decoys per generator, or noise? Compare per query spent.
4. Is the envelope computed correctly, and how sensitive is the band to the decoy prior (e.g. 10% decoys)?
5. Report wording: "accessibility depends on the task", "coin flip", "worse than a confidently wrong one".
