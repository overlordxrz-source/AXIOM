# F023 amendment 1 (2026-12-18, written after the registered run and before any amended run)

**What happened.** The registered model (3 × 3 lattice, 12 edges, K = 2) shows no adaptive gain at any g: A = N = 3
for g = 2…32 (`results/F023/run.jsonl`). With 12 unknown edges in [0,1] and 2 probes, the unprobed edges fix the
worst case whatever is probed, so the probe policy has nothing to adapt to (all 8 first probes tie). This is a
design flaw; the registered forecasts are scored as worded in the reading.

**Amended models** (same loss, same closed form; graphs given by edge lists and path lists):
- **G1, two routes:** two disjoint s–t routes of two edges each (4 edges, 2 paths). K = 2 and K = 3.
- **G2, bridge:** top route a1 a2, bottom route b1 b2, and a cross edge c from the middle of the top route to the
  middle of the bottom. Paths a1a2, b1b2, a1 c b2 (5 edges, 3 paths). K = 2 and K = 3.
- Same g = 2, 4, 8, 16, 32. The leaf-loss brute-force check is repeated on each graph at g = 2.

**Forecasts (amended)**
|#|statement|p|
|---|---|---|
|T1|A < N in at least one (graph, K) cell at every g ≥ 4|.85|
|T2|In every gap cell the optimal second probe, as a function of the first probe's value, has exactly one switch at g = 32|.35|
|T3|All switch points are stable: \|c(32) − c(16)\| ≤ 1/16|.75|
|T4|In every gap cell the g = 32 ratio A/N differs from F010's .769 by more than .05|.75|
|T5|Code check: closed form equals brute force on both graphs at g = 2 (all states sampled)|.97|

The automatic-match list of F023 still applies. The reading rule is unchanged.
