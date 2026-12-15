# F009 independent review

**Overall PARTIAL — mathematical result established under the stated model;
hold propagation pending executable replay.** No mathematical discrepancy
found. The log agrees with independent exact arithmetic; its production
and clean exit were not independently reproduced.

## Replay and controls

**NOT RUN — `.venv/bin/python -m experiments.f009`.** The sole process
(`.venv/bin/python -B -S -c` wrapper intended to run the module via
`runpy` and compare stdout bytewise) exited 1 in 222 ms during setup,
before module execution. Setting `RLIMIT_DATA` to 450 MiB failed:

```text
Traceback (most recent call last):
  File "<string>", line 4, in <module>
ValueError: current limit exceeds maximum limit
```

One setup error, zero visible warnings, no experiment stdout. No second
process under the one-process constraint. No training. **NOT RUN** for
runtime controls and output-corruption check. To close, authorize a fresh
bounded replay respecting any lower existing hard limit, disable bytecode
writes, compare stdout with `results/F009/run.jsonl`, and check stderr and exit.

**PASS — static inspection** of `experiments/f009.py` against the plan.
Each world contributes quarter units; normalization is by 4·2^n, then
by n for the uniform label or n! for the permutation mixture. `require`
raises on false. Equal prices give the same cost for every order; in
the unequal case the first label alone has zero regret. For a hand
control at n=2, expected costs are 9/8 for both all-expensive orders,
5/8 cheap-first and 7/8 expensive-first. The latter loses 1/4.

## Independent exact check

**PASS — separate witness.** Pick one of n cyclic shifts of a fixed
circle uniformly. Test its first b entries; on hit run J first, else
run the untested suffix before the prefix. For each fixed J there are b
hits and exactly one miss at each execution rank 1 through m. No
exchangeability of the whole suffix is required.

Moving the cheap bit one slot later, from k to k+1, changes conditional
cost from 5/8 to 7/8 for that pair; continuation cancels. After weighting
by reach, successive increments are 1/4, 1/8, 1/16, 1/32. Thus rank
losses in thirty-seconds are 0, 8, 12, 14, 15; their running sums are
0, 8, 20, 34, 49. Take the last loss and the sum divided by n, respectively.
For example n=5,b=1 gives 14/32 and 34/160 = 17/80. These are the
independently checked log values, **not** captured replay stdout:

```text
status n b worst mixed
PASS   2 0 1/4   1/8
PASS   2 1 0     0
PASS   3 0 3/8   5/24
PASS   3 1 1/4   1/12
PASS   3 2 0     0
PASS   4 0 7/16  17/64
PASS   4 1 3/8   5/32
PASS   4 2 1/4   1/16
PASS   4 3 0     0
PASS   5 0 15/32 49/160
PASS   5 1 7/16  17/80
PASS   5 2 3/8   1/8
PASS   5 3 1/4   1/20
PASS   5 4 0     0
```

## Attacks on the argument

**PASS — adaptive misses.** Freeze the planner's coins. Until a hit,
there is only one negative-answer path. An early stop after t<b misses
leaves n−t≥m candidates; padding with unused queries and ignoring answers
cannot hurt. Thus the text's m/n miss probability applies after padding,
not literally to every early-stopping planner. Among m possible labels
the sorted ranks satisfy r_k≥k. Strictly increasing loss gives both
the last-rank and sum lower bounds; hits cannot contribute negative loss.
The cyclic witness attains both (fix a shift for deterministic worst case).

**PASS — adversary order.** Maximum over labels of seed-averaged regret
dominates the uniform average, which is bounded below for each fixed
seed. The cyclic witness equalizes labels. A seed-aware adversary could
force D instead (already 1/4 vs 1/8 at n=2,b=0); the paper excludes it.

**PASS — reservation.** Removing the last candidate removes its rank
loss divided by n from R, saving MΔ(1−2^(1−m))/n. This decreases with b,
ending at M/(4n) for m=2. At equality adjacent budgets tie. Fixed J,
fresh fair inputs, a reused order and full reservation payment matter:
for b=2 under the cyclic strategy the mean calls until hit or exhaustion
are 2−1/n, not 2.

**PASS — entropy and exact access.** Two remaining candidates need
different first labels, so n−1 singleton misses suffice and are necessary
in the worst case. A binary tree needs n leaves; halving attains the
ceiling of log₂ n, also sufficient for a fixed-length policy index.
Under a uniform posterior a deterministic split of size s reveals
H₂(s/m) bits in expectation (informative singleton means an untested
candidate). Balanced and singleton gains coincide for m=2,3; no strict
gap there. The independent OR is false with probability 2^−n; one true
bit suffices, whereas any untested bit prevents certifying false.

**PASS — geometry.** F001's radius-two square-root sphere gives normalized
inner product 1/√n from uniform to each point mass, including boundary by
continuity. Hence the stated distance is correct. It is neither path
length nor query cost.

**PASS — uniqueness.** Full support and exact reduced execution leave
only the false continuation. Reach probabilities sum to 2(1−2^−n).
The positive adjacent increments force J first, not a unique complete
order except at n=2: all (n−1)! tails tie. No uniqueness of the minimax
mixture follows. These conclusions require fair independent bits for
each J and no execution-time price information or replanning. No
external novelty assessment.

## Authorized retry — final verdict PASS

**PASS — established as stated under the model above.** This supersedes
the initial PARTIAL and NOT RUN statuses. The propagation hold is lifted.

**PASS — executable replay.** One `.venv/bin/python -B -S` process ran
`runpy.run_module("experiments.f009", run_name="__main__", alter_sys=True)`.
Exit 0, empty stderr, zero errors and warnings. Wall time 299 ms including
startup; `getrusage` peak RSS 20,348,928 bytes. The 10 ms monitor checked
512 MiB and 55 s thresholds and was disarmed in `finally`; timer readback
`(0.0, 0.0)`. All 686 stdout bytes matched `results/F009/run.jsonl`,
SHA-256 `e9bd232199b2fd8ad2975f34a268e77fc0739945d1d55f3758f92578143796ee`.
Exact module stdout:

```jsonl
{"n": 2, "b": 0, "worst": "1/4", "mixed": "1/8"}
{"n": 2, "b": 1, "worst": "0", "mixed": "0"}
{"n": 3, "b": 0, "worst": "3/8", "mixed": "5/24"}
{"n": 3, "b": 1, "worst": "1/4", "mixed": "1/12"}
{"n": 3, "b": 2, "worst": "0", "mixed": "0"}
{"n": 4, "b": 0, "worst": "7/16", "mixed": "17/64"}
{"n": 4, "b": 1, "worst": "3/8", "mixed": "5/32"}
{"n": 4, "b": 2, "worst": "1/4", "mixed": "1/16"}
{"n": 4, "b": 3, "worst": "0", "mixed": "0"}
{"n": 5, "b": 0, "worst": "15/32", "mixed": "49/160"}
{"n": 5, "b": 1, "worst": "7/16", "mixed": "17/80"}
{"n": 5, "b": 2, "worst": "3/8", "mixed": "1/8"}
{"n": 5, "b": 3, "worst": "1/4", "mixed": "1/20"}
{"n": 5, "b": 4, "worst": "0", "mixed": "0"}
```

**PASS — controls and independent computation.** Equal-price, cheap-first
and expensive-first runtime checks passed. Separately, exact backward
recursion `C = price + C/2` from zero on the cyclic witness equalized
every fixed label's mean and reproduced both columns for all 14 rows.
The known n=2,b=0 mixed value 1/8 matched; substituting 1/7 in memory
made the comparison fail as intended. No log was modified.
