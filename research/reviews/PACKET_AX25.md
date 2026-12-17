# Review packet · AX25 (leap vs influence vs threshold form)

**Claim.** In AX24's frozen setting, a leap-1 mixer P1 matched to AX24's cell D on total influence, 5% noise sensitivity, order-≤2 Fourier mass, first clue, worst-case reads, missing-one ceiling and single-bit correlation was learned on 5/5 seeds by both models, while D was learned on 1/5 (P1 before D, 5/5 both models, robust on twins). Threshold form had no visible price (R1 vs C). Leap is not sufficient: Q1 (leap 1, clue 1/8) was never learned by HRLR.

|Step|File|Claims|Replay|Expected|
|---|---|---|---|---|
|1 Protocol stamp|research/preregistrations/AX25.md, research/stamps/AX25|signed before runs|`sh scripts/verify_stamp.sh research/preregistrations/AX25.md research/stamps/AX25`|four `Verification: OK`|
|2 Design|experiments/ax25_design.py|exact properties, selection rule|`.venv/bin/python -m experiments.ax25_design > SCRATCH/c.json`|== results/AX25/design/candidates.json|
|3 Preflight|experiments/ax25.py|structure agrees with design|`.venv/bin/python -m experiments.ax25 preflight > SCRATCH/p.json`|== results/AX25/design/preflight.json|
|4 Score|experiments/ax25_score.py|gates and validity|`.venv/bin/python -m experiments.ax25_score results/AX25`|== results/AX25/score.json|
|5 Sample retrain|experiments/ax24.train via ax25|determinism|retrain P1 seed 2401 and D seed 2402, both models, into SCRATCH (one at a time)|identical records except cpu|

**Premises not proved here.** The design enumeration's property definitions (influence, noise, low mass, LTF) are correct; AX24's leap definition; T95 as endpoint; five seeds.

**Attack points.**
1. Is P1 really matched to D on everything listed? Recompute the spectra of P1 (h = exactly one of b,c,d,e) and D independently; list every remaining difference (best LTF .844 vs .8125, others?).
2. Is there another simple property (e.g. degree over GF(2), sensitivity, decision-tree size, sparsity of the spectrum, coefficient sizes along the leap path) that also splits {P1,P2,R1,R2,C} from {D}, and also explains Q1's HRLR failure?
3. Does the selection rule (smallest truth table, then new NPN class) bias toward easy functions? Would other leap-1, influence-3 members of the 352-function pool behave the same (argument or a small retrain at one seed)?
4. Scorer correctness and the AX24 replay check: is the validity gate as strong as stated?
5. Report wording: does "five of six rivals refuted as sufficient" overclaim given one function pair and five seeds?
