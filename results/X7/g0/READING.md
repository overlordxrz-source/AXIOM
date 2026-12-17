# X7 G0 reading (practice seed 7700; forecasts in research/preregistrations/X7_draft.md, written before the run)

Exit 0. Setup checks passed: rotation readings of q and −q identical (max diff 0.0), cube group order 24, untrained body at chance (built .050, competence .025).

|Forecast|Result|
|---|---|
|G0.1 (.60) SO(3) body competence ≥ .95 within 10,000 steps (pick u·v among 48 candidates 7.5° apart about a random axis)|**MISS**: .406 at 10,000 (plateau ≈ .38–.41 from step 2,500). Mean index error 0.72 of 48 (≈ 5.4°): approximate composition, not 7.5°-precise|
|G0.2 (.60) built: cube's 24 rotations as tokens, frozen body answers ≥ .95 of 576 entries|**HIT**: 1.000|
|G0.3 (.30) align finds codes for a relabelled cube table from 40% of entries, val ≥ .95 in ≥ 1 of 6|**HIT**: start 0 val .961 / test .936; start 2 val .934 / test .887; other 4 starts ≤ .21|

Brier (.60 miss, .60 hit, .30 hit) = .337.

**Stop rule fired as written** ("Stop if 1 or 2 fails"). G0.1 failed its registered threshold. X7 is not registered or continued on this gate.

Interpretation (not a rescoring): G0.1's threshold tests 7.5° precision, which is stricter than the knowledge the cube table needs (≥ 90° separation), and G0.2 shows that knowledge is present at 1.000. Per the draft's Check-4 amendment, G0.2 means the body holds knowledge equivalent to a few lines of rotation code the system was not given. Whether to proceed needs a NEW gate with its forecast written first on a fresh practice seed, e.g. competence at coarser candidate spacing plus angular error in degrees; it does not reverse this miss. Align succeeded in 2 of 6 starts: the search, not the knowledge, is again the weak step (as in X5/X6).
