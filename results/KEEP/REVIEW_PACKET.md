# KEEP independent review packet

Claims and exact assumptions in research/foundations/H1/KEEP.md and registrations KEEP.md, KEEP_RATIO.md. The two original gates failed. The ratio search and proofs are retrospective. Primary evidence committed d9ab40d2. No novelty or semantic automation claim.

| Step under experiments/KEEP, python3 -B | Expected under results/KEEP |
|---|---|
| controls.py | controls2.log exactly |
| find.py | scan.log except seconds, 6414 docs, 33 records, 31 unique |
| ratio.py controls | ratio_controls.log exactly |
| ratio.py | ratio.log except seconds, seven systems |

Attack (1) polynomial degree bounds and Laurent embedding for rational bounds, (2) coordinates and flips, (3) scope of extraction, grouping and sign leakage, (4) independent certificate and sign checks, (5) interpretation from local source contexts especially 2107.10348 prime notation, 2402.17030 equation 20, 2402.09842 equations 89/116/119, 2208.13306 equations 21/22. Recompute key counts independently. Include errors, caveats, claimed versus actual discrepancies. No changes to frozen evidence.

Further post-run checks: §6 sharpens the degree comparison. Check the Laurent embedding at infinity and the degree-two obstruction on (89). Replay python3 -B experiments/KEEP/initial.py against results/KEEP/initial.log. Check initial points, domains and whether both trajectories could share an invariant level. This addresses an issue first noted by the reviewer.
