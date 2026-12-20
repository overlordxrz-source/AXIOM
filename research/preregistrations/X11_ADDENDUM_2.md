# X11 addendum 2 (2026-12-20): seeds 2 to 5 move to rented machines

**Written before any X11 score was computed or read.** 32 of 150 runs were finished, all from seeds 0 and 1. No run of seeds 2 to 5 had started.

**Why.** Speed only. The owner asked for X11 within a few hours and approved running it on their Modal account, with a spending limit of $9.

**What changes.** Seeds 2 to 5 (100 runs) run on Modal: Linux, x86 processors, Python 3.14, the same versions of torch (2.11.0, CPU), numpy (2.4.4), scipy (1.17.1) and scikit-learn (1.8.0). Seeds 0 and 1 stay on the Mac (ARM).
**What does not change.** The frozen files, commands, steps, seeds, folds, scoring, thresholds and forecasts. The scorer checks the frozen hashes, and the runner checks them again on the rented machine.

**Why this is fair.** The scored quantity, gain(`k12`) − gain(`k1`), is taken within a seed. Every seed runs entirely on one side, so no comparison mixes the two. The processor model can still differ between rented machines; it is recorded for every run.
Training is not bit-identical across processors: rounding differs and grows during training. It acts like another random start.

**Check before launch.** The five practice (gate) specialists of seed 90, 4,000 steps, never counted, are repeated on Modal and compared with the Mac's committed files. All must hold, otherwise seeds 2 to 5 stay on the Mac:
1. Conventional arms, which do not depend on training: mean absolute difference at most 0.1 point per kind (same tasks).
2. `net+raw`: mean difference over the five kinds within ±2 points, and no kind off by more than 4.
3. A full 8,000-step run is projected to take at most 60 minutes.

**Limits.** All rented work is stopped 95 minutes after launch, whatever is unfinished. If any run of a seed is missing then, that whole seed is run again on the Mac, and its rented outputs are kept aside and reported, not scored. Outputs already on the Mac are never overwritten.
**Reported with the result:** D for seeds 0 and 1 beside D for seeds 2 to 5.
