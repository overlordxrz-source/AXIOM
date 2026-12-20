P1 (before any run) Reproduction: all means within 0.005 of the published ones (p=0.9). Axis 67.3, mean 64.2 +-0.5.
(23:05, before any fresh training or analysis) 40 fresh seeds (1000-1039), fresh panel per seed, arithmetic; 20 fresh scrambled tables.
P2 PC1 minus softmax mean stays positive on average, +0.03, CI excludes 0 (p=0.75); PC1 wins in ~75% of seeds.
P3a ridge h->number (one-move fit) beats PC1 (p=0.7). P3b a linear read of the raw output scores (fit or just sum k*logit_k) ties or beats PC1 within 0.01 (p=0.75) => "hidden" means "not in the softmax mean", not "not in the output scores".
P3c calibrated temperature (one-move NLL) is degenerate (T->small, 100% accuracy). High-T mean > T=1 mean (p=0.75).
P4a starting number alone orders pairs at 0.55-0.60 (p=0.6). start+sum of moves = truth exactly by definition, 100%.
P4b hidden read-out is a leaky total: R2 on start+6 moves > 0.8 with later moves weighted more (p=0.75).
P4c order-free matching test in scrambled world: 50-53% (p=0.7), so the control still reads as chance when asked fairly.
P5 adding a hidden read-out to the output order saves < 0.2 attempts per mistake after equal calibration (p=0.8).
P6 no real jump in free six-move accuracy on this toy; hidden measures add < 0.03 R2 over output+time to forecasts (p=0.7).
STOP: if on fresh seeds PC1-mean CI includes 0, call the headline not distinguishable.
(about 23:06, before analysis) Panels: rng [18021,d,seed,tag], so each seed has its own questions. Unit of uncertainty = seed (bootstrap over seeds).
P3d best-case T chosen with six-move labels ("oracle T", an unfair help to the output): mean reaches within 0.01 of PC1 or passes it (p=0.65).
P6 target fixed now: A = first checkpoint where free six-move accuracy >= half its final value (mean of last 3), forecast from features at step 15 and 20; B = gain in six-move accuracy over the next 15 steps, at steps 10..60, after removing the per-step average of the training seeds.
   Output features: six-move accuracy, top-2 margin, p(right), loss; one/two-move accuracy, training loss, rank corr of output mean with truth.
   Hidden features: |rho| PC1-answer on one-move states, PC1 variance share, centre-distance rho, rho of PC1 and of one-move ridge with six-move truth, nearest-centre accuracy.
   Ridge, penalty by CV inside training seeds, 20 train / 20 test seeds, 50 random splits. Hidden helps only if median test R2 gain > 0.03 and positive in >75% of splits.
(23:10, after the main analysis, before these) 
C1 harness check: my code on the author's seeds 0-4 and author's panel must give 0.6734/0.6420 exactly (p=0.95). On fresh panels those seeds stay near 0.67 (p=0.8): the drop to 0.63 is initialisations, not questions.
C2 nonlinear (kernel) probe with 1500 six-move labels: hidden state still beats output scores by >0.01 (p=0.7). Expect both higher than linear.
(23:15, after seeing Ding + probes; these are follow-ups chosen after results)
C3 the extra six-move-label information in the hidden state over the scores is mostly "which move came last": giving both probes the last move closes >half of the +0.035 gap (p=0.6).
C4 the only sharp rise is accuracy WITH feedback (steps 25-60). Forecast time to 50% from steps 10-25: hidden adds nothing over output (p=0.7). Planted-signal positive control must be detected.
(23:19) C5 uncentred scores (adds the common shift) stay within 0.005 of centred, gap to hidden state remains >0.03 (p=0.75).
