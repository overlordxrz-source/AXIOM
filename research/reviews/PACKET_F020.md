# Review packet: F020, three sources of adaptive advantage

**Claim.** On small Boolean query problems (n=3 exhaustive, n=4 random sample), under the preregistered definitions:
1. gaps explained only by predictability skips (a/a′) and only by irrelevance skips (b) both exist;
2. a remainder unexplained by any fixed-priority-list reader with these skips is 0 at n=3 and positive at n=4
   (9.3% of total gap, K=2, BY);
3. P_impl is falsified (40 instances; example mask 39652, f index 105).

|step|file|replay|expected|
|---|---|---|---|
|prereg|research/preregistrations/F020.md, stamp research/stamps/F020|verify stamp; check the run postdates it|17:49:13 GMT|
|controls|experiments/f020_mechanisms.py controls|run into scratch|matches results/F020/controls.jsonl|
|R1|… r1 then experiments/f020_summarise.py|into scratch|matches r1_summary.txt|
|R2|… r2 20260218 20000|into scratch (about 2 min)|matches r2_summary.txt|

**Attack points.**
1. Is the skip classifier (a, a′, b) a faithful implementation of the definitions? In particular, the fibre
   construction when read coordinates are included in the projection.
2. Is A, the best adaptive reader, computed correctly (early stop when the leaf is pure; reads that leave one child)?
   Is N correct?
3. Restricted readers: the scan restarts from the top of π at every node, so a coordinate skipped earlier can be
   read later. Does this match the preregistered definition, and does it bias the remainder?
4. Remainder = min over four rules − A. Could a reasonable alternative definition (for example, a skip rule chosen
   per node) make the remainder vanish? If so, is the "order switching" mechanism an artefact of the fixed-list
   class?
5. The n=3 symmetry argument for remainder 0: is it correct and complete?
6. Reading item 1 says the union is "the factoring condition by definition". Is anything claimed beyond that?
