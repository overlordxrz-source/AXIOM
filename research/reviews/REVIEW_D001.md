# D001 independent agent review

Established as stated for the finite pilot. I predicted a byte match at 95% before replay and observed it. No limit kills, interpreter errors or warnings. Used PYTHONDONTWRITEBYTECODE=1 with scratch/review_d001/run.py polling elapsed time and RSS at 60 s and 500000 KiB limits.

## Replay

PASS Toy, packet pytest invocation

    .                                                                        [100%]
    1 passed in 0.02s

PASS Pilot, packet module invocation redirected into scratch/review_d001/run.jsonl. cmp against results/D001/run.jsonl exited 0 with no output. Last line

    {"unique": {"4": 0, "8": 35, "12": 36, "16": 36, "24": 36, "49": 36}, "fixed": 1, "bug": 36, "counts": {"0": 34, "1": 79, "7": 29, "49": 2}}

All five registered thresholds met. Registry at 417df6b used an obsolete direct script invocation, corrected by a43a81a.

## Attacks

1. PASS Gauge. Under t'=ut+v, slopes stay fixed and c'=uc+(1-a-b)v. Each permutation admits a unique normalization since two distinct coordinates have invertible difference. Each orbit has 42 representatives before fixing labels. Independently enumerated permutations as coordinate vectors and all 36 slopes, requiring a singleton set of z-ax-by residues. Seed 8100 with slopes (1,1), shuffled integer labels then intercept then lexicographic pair shuffle. Exact scratch/review_d001/free.py output (prefix, raw, normalized, -1 denotes full final-symbol mutant)

       6 126 3
       7 42 1
       49 42 1
       -1 0 0

   Nested candidate sets prove first uniqueness at seven here.
2. PASS Prefix. JSON parses all rows but filtering exits on the first singleton and every frozen result recurs with the suffix removed. Order starts public. No isolation against malicious code or RNG inference is demonstrated.
3. PASS Mutation. All 36 freeze before row 49 and retain the same prefix under mutation. A valid 49-pair set plus exact predictions is required, so the changed output necessarily fails. Toy rejects duplicate coverage and wrong offset. The frozen learner alone would accept all 36.
4. PASS Counts. Wire coefficients propagate by linearity with one intercept increment. Invertible pivots eliminate each lower entry. Remaining zero rows with nonzero RHS forbid solutions, otherwise each free variable contributes seven possibilities. Surface verifier evaluates every triple independently of coordinates and rejects count+1 on each circuit. Both outcome classes occur.
5. PASS Scope. Only supplied affine family and parser, one draw per slope pair, generated well-formed circuits. No evidence of unrestricted discovery, neural learning, distributional reliability, or speedup. Complete table still required for certification.

Remaining assumptions include Python RNG semantics and faithful generation. The two checks share generated circuit specifications and last-three-wire convention. No external ground truth tested.
