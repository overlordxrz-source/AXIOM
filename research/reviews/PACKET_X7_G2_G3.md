# Review packet: X7 G2 (untold baselines) and G3 (told ceiling)

**Claims.**
1. **G2.** On the cube group O (order 24, relabelled), z3 decides group-uniqueness of the completion at f ≈ .06–.075
   (8/10 and 10/10 unique), ahead of G1 deduction (3/10 and 8/10 complete). It times out at .04 (10/10, 240 s).
   Sample-and-complete repair recovers 10%-wrong givens (10/10) and fails at 20% (0/10). There are no wrong outputs.
2. **G3.** Exact counting under "the table is isomorphic to O" makes the completion unique at about
   .04–.05 (grid: 10/20 and 16/20).
3. **Joint, the main claim.** On all 36 paired instances where z3 decided, told and untold agree. So "which group"
   added no *information* there, only speed where z3 timed out.

**Dependency chain**
|step|file|claims|replay|expected|
|---|---|---|---|---|
|1|research/preregistrations/X7_G2.md, X7_G3.md + research/stamps/X7_G2*, X7_G3*|protocols before runs|verify stamps offline; check commit order|stamps 03:38:41 and 04:18:38 GMT, before the result commits|
|2|experiments/x7_smt.py (registered 82a591db…, commit f8ad8e5)|SMT encoding: all ground associativity equations, Latin rows/cols, givens; block and re-solve|read; run on a few instances in **scratch**|sound|
|3|results/X7/g2/run.jsonl|G2 numbers|rerun a subset (e.g. f = .06, .075) into scratch: copy the script, point it at scratch|same statuses|
|4|experiments/x7_told.py, x7_g3_told.py|exact told counter; #tables = #σ/24|rerun G3 fully into scratch (about 4 min)|identical to results/X7/g3/run.jsonl apart from secs|
|5|results/X7/g2/READING.md, g3/READING.md|scoring, deviations, reading|recompute from jsonl|same|

**Attack points**
1. **The SMT encoding.** Is "Latin + all ground associativity equations" exactly "group table"? An associative
   quasigroup is a group: check it. Could the blocking clause or `get-value` parsing make "unique" wrong?
2. **The told counter.** Is the #σ/|Aut(O)| argument right: every consistent σ gives a group table isomorphic to O,
   and σ and α∘σ give the same table only for automorphisms α? Is the propagation sound (LEFTDIV/RIGHTDIV), and is
   `cap = 2·24` enough to tell unique from multiple? Test on a hand-made case.
3. **The joint claim (36/36).** Is "told multiple ⇒ group multiple" automatic (any O-table is a group table, so told
   multiple implies untold multiple), and is "untold unique ⇒ told unique" automatic too? If both directions are
   forced by logic, the 36/36 agreement is by construction for decided cases. Then the real content is only the
   timeout instances, and the reading must say so. **This is the attack point I am least sure of.**
4. **Compute contamination:** G2's timeouts versus concurrent jobs (READING lists them). Does a rerun of f = .04
   with no concurrent load change any timeout to a verdict?
5. **Repair at 20%:** is the failure due to the sample size (7.5% of cells), not to the problem? Estimate the clean-
   subset probability.
6. **Independent recomputation:** decide one .04 instance that G2 timed out on by your OWN method (for example
   enumerate the groups of order 24 you can construct, or extend the told counter to other groups), and report
   whether it is unique as a group.

**Author's note added before launch:** attack point 3 was confirmed by the author. The direction "untold unique ⇒
told unique" is forced, so 32 of the 36 agreements are by construction, and the G3 reading is corrected (commit
6509fa8). Check the correction, and check whether the remaining 4 "multiple" agreements are also forced (they should
not be).

**After review (2026-12-18):** Claim 3 is not established as argued. Its conclusion for f ≥ .04 is established by the reviewer's own classification computation (identical solution sets, 0/90 non-O fits); see REVIEW_X7_G2_G3 and the G3 reading.
