# X16 gate 2: deviations and incidents

1. **Interruption, 2026-12-20 21:01 to 2026-12-22 (GMT).** The Mac slept for most of this time. Seed 3 `spec` finished (27,046 s by the clock, 16,000 steps). `0 varied_long` (22,000 of 48,000 steps) and `4 spec` (6,000 of 16,000) were lost: the runner and both trainings were gone when checked on 2026-12-22 19:36 GMT. Most likely they ended when the desktop app that had started them was restarted. There is no crash message, and the runner logged no crash, so it was stopped as well. Logs kept in `interrupted_1/`.
   Rerun **unchanged**, from step 0 (the training code keeps no intermediate state), as the registration's rule for crashed trainings says. Nothing was looked at except the training logs, and that `3_spec.pt` loads.
2. **Runner changed, not a registered file.** `run_g2.sh` now runs detached from the app, does the short trainings first, logs exit codes, skips finished evaluations and stops if there are not 18 networks. Registered files are unchanged (hashes checked below).
   - g0.py unchanged
   - train16.py unchanged
   - g2.py unchanged
   - score_g2.py unchanged

3. **Found in review.** The registration says the changed code reproduces X14's networks "bit for bit". `check` compares the two *functions* over 12 steps, not X14's saved networks. The reviewer's replay supports the intent. The registration's hash table omits `x14.py`, `test14.py`, `x12.py`, `align.py`; git shows them unchanged since registration. Hashes of all 18 networks: `../NETWORKS.sha256`, written after scoring.
