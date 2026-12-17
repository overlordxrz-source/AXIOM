# Review packet · X1 (symbolic structural transfer, black box)

**Claim.** (Registered) On hidden lights-out dynamics presented through identity, random affine or random nonlinear encodings, a selector holding two supplied mechanisms (GF(2) elimination; meet in the middle over commuting involutions) and two detectors solves the reach-target task with far fewer black-box queries than BFS (0.00038× at k=16, E1), never returns a wrong answer, and falls back correctly; 5 of 6 forecasts hit, X1-b missed. (Exploratory, post hoc) Try-then-verify is cheaper than detect-then-apply in every cell, with no wrong answers.

|Step|File|Claims|Replay|Expected|
|---|---|---|---|---|
|1 Protocol|research/preregistrations/X1.md, research/stamps/X1|signed before run|`sh scripts/verify_stamp.sh research/preregistrations/X1.md research/stamps/X1`|four `Verification: OK`|
|2 Self-test|experiments/x1_transfer.py|controls pass|`.venv/bin/python -m experiments.x1_transfer selftest`|`x1 self-test passed`|
|3 Raw run|results/X1/main/run.jsonl|900 rows, deterministic|`.venv/bin/python -m experiments.x1_transfer full 10 8 4242 > SCRATCH/run.jsonl` (~5 min)|identical except `cpu`|
|4 Score|experiments/x1_score.py|forecast table|`.venv/bin/python -m experiments.x1_score results/X1/main/run.jsonl`|== results/X1/main/score.json|
|5 Exploratory|experiments/x1_try_explore.py|TRY medians|`.venv/bin/python -m experiments.x1_try_explore 10 4242 > SCRATCH/try.jsonl`|== results/X1/explore_try/run.jsonl|

**Premises not proved here.** Query count is the right single cost unit; BFS is a fair direct baseline for an unknown black box; ten instances per cell suffice for medians; random-walk test states are representative; the decoy construction is a fair "near miss"; presentations stand in for "domains".

**Attack points.**
1. Is BFS a strawman (E001's lesson)? Is there a structure-free direct solver much cheaper than BFS here, e.g. bidirectional search, which would shrink the headline ratio?
2. Does the code leak hidden structure to the solver (e.g. `Box` attributes, dec/enc used outside `apply`, start/target choice)? Do the queries counted include every application?
3. Is the TRY route's advantage an artefact: the instance is the same, but does TRY read d only at s, and is LIN verification honestly counted? Is "zero wrong answers" trivial because verification is exact?
4. Is X1-b's miss correctly scored, and is the claimed mechanism (polynomial vs square-root) supported by the medians (e.g. 2·2^{k/2} vs observed)?
5. Do the decoys actually break the group laws (involution/commutation) as well as translation? Is the false-accept rate consistent with (1−ε)^tests given correlated random-walk states?
6. Overclaims in the report's wording: "domains", "automatically", relation to H1 accessibility, relation to D003/E003.
