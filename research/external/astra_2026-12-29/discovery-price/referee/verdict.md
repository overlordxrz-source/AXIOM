# Independent agent review

**PASS — budget theorem and objective.** Inputs must be fixed before private randomness, both classes require exact answers, and one known rule covers the batch. The earlier test draft’s lower bound of nine failed. Shuffling gives eight even at the worst fixed singleton.

**PASS — deterministic, interleaving and global cost.** On all-off zeros, each single data change is legal and changes the answer. Switching on an unread flag preserves every observation and forces all 3T data queries. Switching on the last queried flag when all are read forces H in search costs. Each b or c change on linked zeros remains legal, forcing at least 2T data queries overall. Early answers and interleaving preserve these arguments. The all-off case alone gives global optimum 3T by comparison with skipping search.

**PASS — randomization and endpoints.** Fix a common random tape, excluding at most a finite union of null sets if necessary. Given K distinct flags queried on all-off zeros, a uniform singleton on zeros is hit with probability K/N. Its average search bill is at least KM/N + λK(N−K)/(2N). A miss forces 3T data queries, a hit at least 2T. Averaging over tapes bounds the mean saving over fixed locations, hence the minimum. The adversary never sees the tape. The budget gives λ E[K] ≤ L. The extra term vanishes for K in {0,N}, explaining the optimal mix. For L=0 or T≤M skip search. For L≥H and T>M search fully. For N=1 both thresholds agree.

**PASS — independent table and controls.** `python3 -B referee/scratch/independent.py` checked answers and counted individual queries on 960 legal inputs × 18 equiprobable draws × 5 policies. Worst pairs (linked, unlinked) in table order were (9,9), (9,12), (8,12), (9,10), (26/3,10). Moving a singleton gave fixed costs 7,8,9 and shuffled cost 8 throughout. One-flag truncation fails to match the mixture at the same overhead. Replacing 2N−K+1 by 2N−K+2 in a scratch copy triggered the expected assertion.

**PASS — replay.** `python3 -B check.py small` and `python3 -B check.py` reproduced [small.log](../small.log) and [check.log](../check.log) byte for byte. Both and the independent check exited zero with empty stderr. The prediction in scratch was met. The 18 deterministic frontiers and 27 sets of four weighted objectives check finite instances. The proof supplies the general bound.

**PASS — corrected [break-even corollary](../break-even.md).** The initial endpoint explanation failed for π=1, N=3, λ=1, T=1. The bound ties at both endpoints, yet full search costs 4 versus 3 for skipping. The revised proof handles T≤M first and removes repeated queries. For T>M the weighted bound reaches its maximum at 0 or H, both attainable. The example’s gain is max(0,4π−3), giving strict improvement exactly above 75%.

**NOT RUN — external attribution and priority.** Outside the review scope.
