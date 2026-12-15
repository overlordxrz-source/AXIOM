# Independent results review · AX6 H3-E2 · 2026-12-15

**Overall: established with caveats as a failed-fit diagnostic only.** Propagate the observed scores and failed gate together. Do not count P2 as a confirmed prediction, infer transfer or reject an architecture. Both full cells scored zero on every final validation domain and seed, but even free-off failed its training prerequisite by 35.61 percentage points.

## Replay and attacks

**PASS — provenance and completeness, conditional on authentic logs.** `results/H3E2_orbit/run.jsonl` identifies `98eb592`, tracked dirty flag false, sizes 2464/1760 and split control passed. Local history places AX6 before the scoring freeze; no differences in relevant sources versus this revision. This is not an environment fingerprint or check of untracked files. Three distinct initialization digests; exactly 36 checkpoint records (221–223 × 600/1200 × six cells), six distinct cumulative batch hashes, one shared per seed/checkpoint, final completion marker. These are six matched blocks, not 36 independent replicates. Code draws one shared batch per round and verifies each copy against its base; hashes alone would not prove consumption.

**PASS — scorer and controls.** `PYTHONDONTWRITEBYTECODE=1 .venv/bin/python -m scripts.orbit_score` exited 0; exact final lines:

    interaction [0.1419642857142857, 0.033035714285714286, 0.019345238095238092] 0.06478174603174602
    P1 False floor False P2-5 descriptive True False False False

In memory, removing one checkpoint raised `grid`; changing only its batch digest raised `unpaired`. Synthetic all-one training with all-zero validation triggered floor and descriptive status; raising validation to exactly .05 cleared floor and enabled scoring. Zero training with perfect validation still disabled scoring. Replay and independent arithmetic exited 0, zero unexpected errors or warnings; no files rewritten.

**PASS — structural separation.** In `axiom/universe/ops.py` the four bijections preserve weight and edge count, including after transformation. Thus no permutation orbit crosses the split. Of 32 bit states, C(5,2)+C(5,3)=20 held out; of 1024 graphs, 2 C(10,4)=420 held out. Four operations per state give the denominators below. `experiments/h3e2_orbit.py` binds both decoded streams and the answer to the actual operation, requires vertex tokens, and rejects injected overlap. This closes the two residual static audit gaps in DESIGN_orbit. I rely on that review for exhaustive token inspection. Edge count is not a complete graph orbit identifier; disjoint orbits do not imply independent rows or statistically independent orbit samples. One e1 draw, no unseen operation, independent test draw or new domain. Pooled training samples bits only 48/2464 of the time in expectation; evaluation gives them half the weight.

**PASS — gradient and matching gates, by source plus completion.** H d32/ff64/K10/two encoder layers, 1200 pooled replacement batches of 32 per seed, AdamW .001, decay .01, warmup 150, norm clip 1. Both projections and both loss paths computed even when gated off; target under no-grad. First-step raw prediction encoder gradient must vanish for detached and be positive otherwise, transition positive throughout. Off multiplies raw prediction loss by zero for the total backward pass. Finite checks and first-step gates precede completion; norms not saved here. Global clipping can still change the effective supervised update. Matching dense operation schedules does not equalize gradients or latency.

**PASS — observed resource budget. PARTIAL — launch procedure.** Three projections 720.77, 875.91, 963.58 s below 3600; 36 increasing progress times, last 859.93 s before final scoring. `rss.log`: 429 samples, worker PID 79064, peak sampled 333136 KiB below 6 GiB, last sample 861.80 s, `exit 0`; empty stderr. One training worker plus supervisor. Four intra-op threads configured; no runtime thread census, continuous RSS bound or independent evidence here of the required successful prelaunch deadline dummy. DESIGN_orbit records a permission-blocked attempt. Do not claim the dummy passed from normal termination.

**NOT RUN** — training, hardware replay, deadline dummy, regeneration or new gradient measurements. No inference about omitted runs or tuning outside the supplied evidence.

## Independent arithmetic

**PASS — all 144 domain scores round-trip** as integer hits divided by expected row counts. Below, each triple is bits:graph hits in seed order 221/222/223, then equal-domain mean over seeds. Denominators train 48:2416, validation 80:1680. These reconstruct the logged accuracies, not individual predictions. F = free, X = fixed, D = detach.

    step cell     train                          validation
     600 F-off    8:27 8:134 8:17       .095613  1:7 4:59 0:8        .017758
         F-full   4:4 8:8 4:8           .056935  0:0 0:0 0:0         .000000
         F-D      8:15 8:18 8:10        .086300  0:4 0:7 1:2         .003373
         X-off    8:184 8:275 8:37      .117550  0:49 3:113 0:14     .023710
         X-full   8:8 8:8 8:9           .085058  1:0 0:0 0:0         .002083
         X-D      8:46 8:26 8:11        .089059  2:25 0:8 0:2        .007639
    1200 F-off    12:1543 8:602 9:1380  .343865  2:818 4:342 2:746   .205754
         F-full   4:4 4:4 4:4           .042494  0:0 0:0 0:0         .000000
         F-D      8:24 8:12 8:21        .087265  1:5 1:6 3:7         .012202
         X-off    9:1640 8:696 11:1710  .376334  0:951 0:354 1:1037  .234425
         X-full   8:8 8:8 8:10          .085127  0:0 0:0 0:0         .000000
         X-D      8:917 8:320 9:260     .190075  1:482 1:117 2:93    .076984

**PASS — paired contrasts.** Applied signed coefficients to rational hit rates within each seed/domain, then averaged. Final validation differences in accuracy units:

    contrast         bits      graph      macro      seed macros 221/222/223
    F full-off      -.033333  -.378175   -.205754   -.255952 -.126786 -.234524
    F D-full        +.020833  +.003571   +.012202   +.007738 +.008036 +.020833
    X full-off      -.004167  -.464683   -.234425   -.283036 -.105357 -.314881
    X D-full        +.016667  +.137302   +.076984   +.149702 +.041071 +.040179
    X-F off         -.029167  +.086508   +.028671   +.027083 -.021429 +.080357
    X-F full         .000000   .000000    .000000    .000000  .000000  .000000
    X-F D           -.004167  +.133730   +.064782   +.141964 +.033036 +.019345
    (X-F)(D-full)   -.004167  +.133730   +.064782   +.141964 +.033036 +.019345

**FAIL — P1:** (29/144 + 3525/7248)/2 = .343865 < .70. **PASS — floor check:** maximum cell-domain mean .464683 (fixed-off graph), not all below .05, despite all bit means below .05. **NOT RUN — formal P2–5 scoring** under AX6. Descriptive thresholds only: P2 meets ≤−.03; P3 and P4 miss ≥+.03; P5 misses ≤−.03 with the opposite sign in every seed. Both full baselines being zero makes interaction equal to the detached scale difference. Graph gains mask a small bit loss; neither detached cell recovers its off baseline.

**PASS — CPU balance.** Cumulative process seconds at 1200 only (600 already included), updates including controls, excluding scoring and shared sampling. Rotating order. Three-seed totals span a factor of 1.00339; sum 1309.916 CPU s, not elapsed time.

    cell       221      222      223       total     mean
    F-off     74.614   72.528   71.421    218.562   72.854
    F-full    74.545   72.665   71.567    218.777   72.926
    F-D       74.520   72.283   71.294    218.097   72.699
    X-off     74.628   72.213   71.197    218.038   72.679
    X-full    74.650   72.340   71.295    218.284   72.761
    X-D       74.588   72.183   71.388    218.158   72.719
