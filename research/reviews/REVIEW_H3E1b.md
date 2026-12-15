# Independent agent review of H3-E1b

**Established with caveats** for recorded outcomes conditional on logs. No retraining. Prior art differs from REVIEW_H3E1 by grid, seeds and intervention scoring.

## Row 1 PASS — .venv/bin/python scripts/h3e1b_score.py
~~~
C0 fails 0 mean val 0.9902222222222222 mean CE 0.006684005524311215
C1 fails 5 mean val 0.5003333333333333 mean CE 4.134504632270336
C1 growth [73961.08892601082, 167722.20210132338, 11369.892445915297, 3125.5645368811497, 5401.908596704978, 2590.2499865154978] hits 6
C2 fails 0 mean val 0.9936666666666667 mean CE 0.0043498047647997735
C3 fails 0 mean val 0.9725 mean CE 0.01594220916815102
C4 fails 3 mean val 0.8484444444444444 mean CE 0.11595496786435446
C5 fails 6 mean val 0.48683333333333334 mean CE 52.86809542675416
C6 fails 6 mean val 0.6437222222222222 mean CE 0.22419379760827868
C6 growth [211979.11337673463, 221362.7813436155, 395764.91075752885, 510704.5244225122, 228346.58367201223, 354334.57369019144] hits 6
C7 fails 0 mean val 0.9870555555555556 mean CE 0.007226158525579376
{'N1a': True, 'N1b': True, 'N1c': True, 'N1d': True}
~~~
## Row 2 PASS — independent decimal replay against summary.json

Scratch check.py grouped step 8000 by cell, checked each final value and first crossing, recomputed both primary means and early cosines to 1e-12, tested growth by cross multiplication. Columns are cell, failures, minimum absolute gap to .90, comp, len3, early cosine. Last line gives B1–7 and growth counts.
~~~
C0 0 0.083 0.569111111111111 0.46873623954205185 None
C1 5 0.0293333333333333 0.11733333333333333 0.10215763980625275 0.09095118670827812
C2 0 0.089 0.7273333333333333 0.6558784676354029 0.09535204037092626
C3 0 0.0486666666666667 0.8596666666666666 0.7371202113606342 0.0
C4 3 0.0183333333333333 0.13511111111111113 0.1367239101717305 0.45791004018651116
C5 6 0.1 0.012111111111111112 0.05658300308234258 0.01121151726692915
C6 6 0.2303333333333334 0.5894444444444444 0.563188022897402 -0.12535213699771297
C7 0 0.0433333333333334 0.9824444444444445 0.9414354909731396 None
[True, True, False, False, True, False, False] {'C1': 6, 'C6': 6}
~~~

## Attacks

1. PASS completeness. 192 checkpoints and 180 diagnostics in 48 files. Scratch control.py accepted a full copy and rejected both deletion and duplication of C1 s11 step 250. Scoring and independent replay had zero errors or warnings. Training driver logged 36 tensor conversion warnings (scalar diagnostic logging), zero Error or Traceback matches.
2. PARTIAL provenance. Eleven logged revisions compared with 9cf0088. Training script, H3 config and model unchanged in git. Imported h3e1_hrlr.py adds directory creation in separate cmd_run. Dirty tracked trees C2 s12, C3 s12, C4 s11 and s12 cannot be reconstructed from commit alone. All four passed. Even flipping all to failures gives 1,1,5 respectively, leaving B and N1 decisions unchanged. Exact means remain conditional. Git status ignores untracked files. Data and runtime identity assumed.
3. PASS detach in committed source. experiments/h3e1b_tp.py detaches W before step and computes target under no_grad. All 30 C3 TP encoder norms zero. Zero cosine here is a placeholder. Shared transition and global gradient clipping permit indirect effects. LR .001 is the peak after 500-step warmup.
4. PASS arithmetic. C1 exceeds C0 by five. Only C2 and C3 among interventions have at most one failure. All twelve relevant ratios exceed 100. Logged var_den excludes epsilon. C1 early mean positive over 18 diagnostics.
5. PASS narrow scope. Detach changes multiple pathways, variance growth alone gives neither rank nor causation, and six seeds on one data configuration cannot establish transfer. C3 exploratory means round to .85967 and .73712, with one dirty run scoring 1 on both.

No observed overruns. macOS rejected initial shell memory limit attempts. Used sampled RSS monitoring and timeout for replays. Preliminary psutil import unavailable and an unmatched shell glob were resolved before successful checks.
