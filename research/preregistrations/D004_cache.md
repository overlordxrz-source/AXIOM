# D004 post-hoc stress test (after primary outcomes)
Prior art: the D004 cache always reads the cached answer even when it always equals an input.
As each entry is generated, compare to both input labels. Store a projection when valid, otherwise
use the cached table. Count the same 980 setup operation table reads, then zero or one per term.
Expose label comparisons separately. Test the identical 48 tables by seed. No new empirical
independence or revised primary gate. Forecast A (.95) this cache ties or beats the miner on all
32 clean tables at 256 rounds. Check every evaluation against the oracle, including a deliberately
wrong output. Stop on mismatch. Park scaling on this metric if there are no strict clean wins.
