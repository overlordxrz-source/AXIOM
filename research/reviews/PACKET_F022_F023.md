# Review packet: F022 (zoom test on discretised F010) and F023 (zoom procedure on shortest paths with probes)

**Claims.**
- F022: in the discretised F010 with K = 2, the branch-local skip threshold of the discrete optimum converges to the
  continuum parity-reader constant c = 8y/(1+8y) (3/13 for (4,2), 1/5 for (3,2)). On the full t grid
  θ(g) = ⌊c·g⌋/g in 10 of 10 cells (post hoc).
- F023: with independent edge weights and worst-case regret, adaptive probing gives no gain (3 graphs, K = 2 and 3,
  g ≤ 32). With a fixed total weight a gain appears on the bridge graph; with order along each route it does not.

|step|file|replay|expected|
|---|---|---|---|
|F022 prereg|research/preregistrations/F022.md, stamps F022|verify the stamp offline|21:09:13 GMT|
|F022 run|experiments/f022_zoom.py n g grid|n ∈ {3,4}, g ∈ {2…32}, both grids; outputs to scratch|matches results/F022/run.jsonl|
|F023 prereg + amendments|F023.md, F023_AMENDMENT.md, F023_AMENDMENT2.md, stamps|verify the stamps; check order of stamps and runs|as in the reading|
|F023 runs|f023_sp_probe.py, f023_graphs.py, f023_coupled.py|replay into scratch|matches results/F023/*.jsonl|

**Attack points.**
1. F022: is the continuum constant c correctly derived from the manuscript (Lemma 4.2 and Definition 4.3)? Is the
   branch-local comparison the right analogue?
2. F022: is ⌊c·g⌋/g a real match, or forced by how θ is defined (the "rounding law" was listed as automatic in
   F023)? Separate what is automatic from what is content (the value of c).
3. F023: is "no adaptive gain with independent weights" a bug? Recompute A and N for one graph by your own code.
   Is there a simple proof (for example, an adversary answering each probe with an extreme value)?
4. F023 amendment 1 was written after seeing the registered run. Is the disclosure adequate, and are the amended
   forecasts fair?
5. F023 SUM: the g = 16 run is exploratory. Is the 11/13 coincidence remark worded so that it claims nothing?
6. Does either reading claim more than its files show?
