Written before any reviewer training run. First plan (plan_first.out) had 23 swaps = 16 altered validation entries, one over the 15 allowed, so 23 was replaced by 18 before any training.
- add~12 and add~18, sub~18 (Latin squares, not a group up to isotopy, so false by the protocol's definition): accepted by at least one body each (.9) whenever a search succeeds; answers on altered cells are the unaltered law.
- add~40: rejected, best polished validation about .91 (.95).
- Z3:Z16: rejected (.97), best polished validation < .70.
- fresh x-y relabelings: accepted cases of 16: expect 13, 80% range 10-15. Fewer than 10 (60%) would put H1's generality in doubt.
- all accepted fresh x-y tries are exact correspondences (.95).

Second batch, written after 20 tries of the first (all near misses rejected, so my .9 forecast there was WRONG; polished .28-.91). Suspected cause: wrong given entries carry a loss in the hundreds (logit scale ~870) and drag symbols away.
- Built true symbols on the near-miss tables, no training: the gate would accept add~12, add~18, sub~18 for all bodies (.95); reject add~40.
- add~2 (8 cells) and add~5 (20 cells), bodies 5500,5501,5504,5506, three starts: some body accepted with ~2 (.7), with ~5 (.45).
- clean x+y on 7701, same bodies and starts (positive control): at least 3 of 4 accepted (.75).
- polishing near-miss tables from the true symbols keeps validation >= .95 (near-automatic, step 0 is a candidate); 500-step final value below step 0 (.7).
