# H3-E2 sizing pilot · validation only

Prior art: H3-E2 smoke checked four steps, no validation. H3-E1b C0 used the free-scale
H arm without prediction. Here isolate the proposed change before a factorial experiment.
Two H arms, no TP. Use unchanged H3-E1b sizes and OPS-1 training and validation draws
(data seed 0, 30000 train, 3000 val, n_test=0). Fresh seed 212, identical initial parameters
and minibatches, AdamW .001, warmup 500, batch 128, global gradient clipping 1, four threads,
4000 steps per arm. Alternate model updates within one process. H-free and H-fixed differ
only in the already checked per-item projection at encode and each step. Log validation
exact and CE at 1000, 2000, 4000. No change to earlier registration and no test splits.

P1 (.9) free-scale control ≥.90 exact at 4000. P2 (.75) fixed arm ≥.90 then.
P3 (.6) fixed minus free ≥−.03 at 4000. If P1 fails, mark P2 and P3 descriptive only.
Proceed to design review only if all three hit. No causal or generalization claim on one seed.
Require fixed RMS checks on nonzero vectors at initialization and matched weights. Negative
control: multiply the projected states by five and require RMS gate rejection. Nonfinite
loss/parameters or control failure stops the pilot. No retries on outcomes.

Single detached job after H2 launches B5 seed 10 and there is a free slot. Cap at 6 GiB
RSS and 1500 s, log watchdog, abort if first 50 training steps project above the limit.
No model export. Reject existing logs. Estimated 5–9 minutes alongside one H2 process.
