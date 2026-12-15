# AX6 independent review · 2026-12-15

Packet rows 1–3 PASS within their stated scopes. Propagate the local theorem,
the retrospective decomposition and the pilot gate outcomes only. T FAIL is
an experimental outcome, not a failed replay. No H3 review or training.

One `.venv/bin/python -B` process (3.12.11), 1.47 s, peak 24.28125 MiB,
exit 0, zero interpreter errors/warnings. Used runpy with stdout captured
in memory for `experiments.ax6` and `experiments/h2e2_pilot.py`, both as
`__main__`. Prediction of agreement (.90) hit. Exact output references:
AX6 stdout byte-identical to `results/AX6/run.jsonl` (all 14 lines);
pilot `controls`, `records`, `summary`, `gates` identical as parsed to
`results/H2E2_pilot/run.json`, including `"controls": "passed"` and
`"gates": {"T": false, "M": true}`. NOT RUN: separate system 3.14.7
interpreter, provenance/history audit or external checks. Timings not invariants.

## 1 · F006 PASS — established in the F004 model

**Truncation PASS.** Subtracting backup-first cost from prefix cost
gives `qa+(1−q)(a+e−V)−rc`; zero-success nonempty prefixes lose.
For r>0 divide by qr to obtain `b+(1/q−1)h−c/q`. Finitely many trees,
h≥0 and an optimal completion give the two limiting minima. Cutting before
the first z on each path leaves either no success or all xy successes
(mass 3/16): no other observation differentiates those worlds. First x
costs at least u+3v/4 for success, first y at least v+u/4. Even with
zero truncated successes, restoring mass p costs ≥9p for ≤p extra
successes. The y-first ratio 20/3 < 9 wins at center.

**Continuity PASS.** Forced standalone x,y,z cost 109/16, 113/16, ≥9;
after x succeeds the y,z order costs 31/4 versus 19/2. Thus only the
optimal tree's positive truncations matter at zero regret, 28/3 vs
218/15. All strict inequalities persist locally. The scaled endpoint
map has determinant `(16/3)^2(−13/16)`. A price between unequal
thresholds distinguishes summaries even if ties are arbitrary. Restrict
an assumed continuous injection to a small circle: both arcs between
extrema realize the midpoint value. Inversion suffices in two dimensions;
this argument excludes neither discontinuous coding nor restricted queries.

**Crossing and ties PASS.** World weights are multiples of 1/32, so
positive regret implies h≥1/32. At low q, 20/3+99/32>28/3; at high q
the y prefix has h=(1/4)/(3/16)=4/3, giving ≤20/3+4/297.
Independent DP partitioned sets of complete worlds by each splitting
coordinate, charging price times node mass plus both unnormalized child
costs. All 20 costs and minimizing sets matched lines 1–10. At price 8:

    {"q": "1/100", "price": 8, "A": ["10919/1600", [3]], "B": ["101/25", [0, 1]]}
    {"q": "99/100", "price": 8, "A": ["12389/1600", [1]], "B": ["199/25", [0, 1]]}

The deliberately reversed A cutoff fails twice. At low q price 9 only A
admits d; at high q price 7 only B does. This excludes fixed-order,
same-direction cutoffs, not arbitrary context-dependent decoders.

**Induction and sharing PASS.** Deleting a failed chain leaves other
ratios unchanged. Fix their tie order in both branches. The block before
the successful suffix is also first on failure, possibly empty, including
immediate success. Moving it first saves the forced probe when the block
succeeds and otherwise reproduces both continuations. Sorting inside the
now contiguous chain preserves its success probability; sorting chains
then cannot hurt. Empty/solved cases terminate. The world DP matched
sorted costs for all 256 two-by-two chain cases with each p in {1/3,2/3}
and cost in {1,2}. Sharing x invalidates the move: true probability 15/32
versus 1−(13/16)(5/8)=63/128 with independent copies. The envelope is
sufficient for backup membership only; root argmins also need the empty
prefix and action-specific costs. Fixed-history information cannot see
price changes.

## 2 · Timing PASS — established descriptively

**Labels and controls PASS.** Checked all 20 B0/B5 logs, identities,
checkpoints, terminal flags, final baseline, ten random drops, top pairs
from sorted utility keys, B5 marked against consolidated events and B0
against top. `h2e1_modvec.py` computes base minus ablated accuracy at
final weights. All same-set drops agree; the replay rejects a 1/3000
perturbation. Random pair identities and original weights are not
reconstructed; authentic logs are a premise.

**Pairing, units and sensitivity PASS.** Converted each drop to integer
items (3000 tests), formed 10×selected minus sum of ten random counts.
Exact independent rows below: seed, overlap, selection, residual, registered
(last three divide by 30000 for fractions, 300 for percentage points).

    1  1    40  -642  -602
    2  1 -1470 -2222 -3692
    3  2     0 -2460 -2460
    4  1  -170  -887 -1057
    5  2     0  -362  -362
    6  1 -1790  2605   815
    7  2     0   225   225
    8  0   -50 -7283 -7333
    9  1  -480  -856 -1336
    10 1 -1460 -2134 -3594

Seven changes, mean −5380/(7×300) points. Recomputed using sums and
squares and critical values 2.262/2.306. Means and limits in fractions
matched within 1e−12; omitted seeds yielding negative upper bounds:

    selection  −.01793333 [−.03546473,−.00040194]  1,3,5,7,8
    residual   −.04672000 [−.10716526,+.01372526]  6
    registered −.06465333 [−.12243932,−.00686735]  1,4,5,6,7,8,9

**Interpretation PASS.** Seed 1 actually gains on selection, seed 8
dominates the negative residual, and deleting seed 6 flips the residual
interval classification. Neither a zero residual nor a causal effect of
staleness follows. Earlier B0 choices are unavailable.

## 3 · H2-E2 PASS — established for the specified draws

**Families, randomness and labels PASS.** Regenerated 384 fit episodes
and 192 test episodes from keyed streams, direct uniform sign draws,
the mux polynomial `(b+c+a(b−c))/2` and majority threshold. Every
permutation covered the cube once; used slices 16/12/36. Training ranges
include ±3 or 0, impossible for either test target. This separates whole
functions, not inputs or shared features. Frozen weight uses only training
queries; test queries enter evaluation/oracle only. Random triples use a
separate keyed draw reused for deletion. Same PRNG is a dependency, not
a proof of independence; repeated target laws within family are possible.

**Controls and estimand PASS.** Orthogonal slopes are 1,1,1 then zeros;
replacing signal 2 by 3 costs 16×256=4096 instead of 0. The canned tie
selects index 2; alone this tests argmin, not interior mixture arithmetic.
Independently expanded deletion SSE as `12w_i²−2Σ residual·w_i x_i`
in scaled units; multiplying the squared-slope term by 12 puts it on
the same scale. Reconstructed every candidate training total, selected
weight, test pick, kept/deleted SSE and 56-way oracle without scorer
functions. All matched. Lower-index ties retained. Weights 0/1/2 occurred
16/6/2 times; only 17/192 learned sets differed from fixed.

**Intervals PASS.** All reported MSEs matched. Sum scaled paired SSE
differences below divided by 884736 (=96×36×256) gives the mean.
Used four-episode block means and 2.069×sample SD/√24, not 96 replicates.

    mux       T         5680   .006420 [−.005313,.018153]
    majority  T        −1616  −.001827 [−.010340,.006687]
    mux       M       240704   .272063 [ .192115,.352012]
    majority  M       124256   .140444 [ .095151,.185737]
    mux       fixed_M 233136   .263509 [ .179846,.347172]
    majority  fixed_M 124224   .140408 [ .094961,.185855]

**Cost PASS.** 16×8 fit terms, 12×8 probe and 36×8 query outputs;
12×(8+8×7)=768 probe and 36×5×3=540 candidate contributions.
Recorded CPU 158.085+22.125=180.210 ms vs 21.839 ms; replay
163.075+23.021 vs 22.889 ms. Common deployment fit/evaluation excluded.
These are logical counts and noisy ranking timings, not end-to-end speed.

**T FAIL; M PASS.** Both T intervals include zero; majority's negative
mean contradicts the predicted direction in sample only. Both deletion
intervals exclude zero, also for fixed. This supports sensitivity relative
to random deletion, not an advantage attributable to learning or transfer
to an architecture or population. Registration chronology and absence of
other runs are assumed, not inferable from matching outputs.
