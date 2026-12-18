# F019 rev 3 design note (2026-12-18, NOT registered): which set-level properties of optimal trajectories are not forced?

**Prior art in the repo.** F018 studied maps *within* one domain (relabel, module, quotient, price transform;
reviewed and corrected). F019 rev 2 (reviewed) closed price perturbation: survival among tied optima is a
random-utility choice set by overlap, and in lattice paths the sign is nearly forced.

**Three candidate designs, each run through the "holds by construction?" gate before any forecast.**
1. *Exact cross-domain reduction* (a bijection between solutions that preserves costs): it carries Opt over
   exactly. **Forced. Excluded.**
2. *Lossy map between domains:* the fraction of Opt that is preserved is set by the map's cost distortion against
   the optimality margin. This is the same random-utility mechanism as rev 2. **Forced in sign; excluded unless it
   is compared with a distortion-margin null.**
3. *Reconfiguration connectivity of Opt under native local moves* (can every optimal trajectory be turned into
   every other by single moves, staying optimal?).
   - In **policy form** (one action per state) Opt is a product of per-state optimal action sets, by Bellman.
     So it is **always connected: forced, excluded**.
   - In **trajectory form** it is not forced. Shortest-path reconfiguration under single-vertex changes is
     PSPACE-complete in general (Bonsma 2013; framework: Ito et al. 2011). Optimal matroid bases are always
     exchange-connected (classical). **Prior art exists for the worst case. The typical case on random instances,
     compared across domains, is what remains.**

**Exploratory count** (seed 777000+, not F019's; [script](../../../experiments/f019_rev3_connect_count.py),
[output](../../../results/F019_rev3_explore/connect_count.out)). Monotone lattice paths, corner-flip moves.
- Forecast, made before running: ≥ 5% of tied instances disconnected, p = .8. **Hit.**
- **51–72% of tied instances are disconnected** (k = 5, 6; W = 2, 3, 5, 9; mean |Opt| 2.3–8.0).
- Controls behaved: all paths together are flip-connected (one component), and a planted far-apart pair gives two
  components.

**Why this is not yet an invariant.** With i.i.d. integer weights, the chance that two trajectories tie depends
mainly on the size of their symmetric difference: fewer differing elements means fewer sums that must balance.
That single **tie-geometry mechanism** sets both the overlap effects of rev 2 and this connectivity rate. So any
rev 3 claim must beat a **tie-geometry null**: Opt resampled with the same size and the same distribution of
pairwise symmetric differences, but with no further structure.

**Proposed rev 3** (to register, with forecasts and stamps, in a later session).
- Domains: lattice paths (corner flips), test trees in trajectory form (the move to be fixed in advance: one
  subtree swap at one node), and spanning trees (edge exchange; must be connected by the matroid theorem — the
  positive control).
- Statistic: connectivity of Opt minus its tie-geometry-null expectation, per domain.
- A cross-domain invariant would be a **sign or ordering of that excess that holds in all three domains and is
  not predicted by the null**. The gate: compute the null first. If it already predicts the observed connectivity
  within noise, stop: everything is tie geometry.
