# The same loop test for two different questions

[Registration](../../preregistrations/BALANCE.md) · [Small exact check](../../../results/BALANCE/check.log)

The [Coriolis example](DEPEND.md) suggests a family of idealized motions where every link can be activated separately. This note gives a human-derived bridge to a second field. Its cycle test is classical. See [Zukerman on Kolmogorov's criterion for continuous-time chains](https://classes.engineering.wustl.edu/cse538-online/images/b/b2/Zukerman-Teletraffic.pdf#page=181). The framework and the class of possible links were chosen after seeing the example. No historical priority claim.

### 1. Two models on the same input

Take a finite connected simple undirected graph on n ≥ 2 labelled vertices with positive numbers a_ij and a_ji on the two directions of each edge.

- For motion choose an orientation i to j on each edge. Its contribution is x_i′ = h_e(t) a_ij x_j and x_j′ = −h_e(t) a_ji x_i. Sum all contributions. The real continuous drives h_e can be chosen independently, including just one active edge. Require preservation for all initial states and drives.
- For a continuous-time random walk use jump rates a_ij and diagonal rates minus the outgoing sums. Ask for strictly positive probability weights π with π_i a_ij = π_j a_ji. This is detailed balance and implies stationarity by summing at each vertex. The mapping works both ways for positive rates on bidirectional edges. It identifies the algebraic question, not the physical trajectories.

Define r_ij=a_ij/a_ji, so r_ji=1/r_ij. The following are equivalent.

1. The motion has any nonconstant globally defined continuously differentiable real-valued invariant.
2. There is a preserved weighted sum of squares Q=Σ π_i x_i² with π positive, normalized to sum to one.
3. The chain satisfies detailed balance.
4. Every simple cycle has directed ratio product one.

In the positive case the normalized weights are unique and every such invariant is a function of Q.

**Proof.** Detailed balance requires π_j/π_i=r_ij, which implies the cycle condition by cancellation. Conversely give one vertex weight one, propagate weights on a spanning tree and normalize. Each extra edge agrees by the simple cycle formed with the tree path. Only one common scale was free. In the motion the edge contributes 2 h_e x_i x_j (π_i a_ij−π_j a_ji) to Q′, proving preservation.

For any invariant H activate one edge at a time and differentiate at time zero. At each point where no coordinate vanishes put w_i=(∂H/∂x_i)/x_i. The resulting equation is w_j=r_ij w_i. One bad cycle forces w=0 there by propagation, so continuity gives zero gradient everywhere and H constant. In the balanced case the gradient is parallel to the gradient of Q on this dense set. The pairwise minors expressing parallelism vanish everywhere by continuity. Away from the origin each level set of Q is a connected smooth ellipsoid, and H has zero derivative along every tangent. H is therefore constant on each level, including the singleton at zero. This proves the claim without requiring the outer function to be differentiable at zero.

**Boundary.** The ability to isolate edges matters. Orient a four-cycle 0→1→2→3→0. All reverse rates are one and all forward rates are one except a_01=2. The cycle product is two. If the drives must all be the same h, then x_1′=h(−x_0+x_2) and x_3′=h(−x_2+x_0). Thus x_1+x_3 survives despite failed balance. This is a different observation model. The equivalence above also does not address isolated conserved trajectories.

### 2. Knowing, constructing and refuting

The graph is given. One query reveals the exact positive ratio on one specified edge. Arbitrary positive completions are legal, with no bounded list or promise of balance. Charge queries only. Work with deterministic exact procedures. Write m for edge count and b for the number of bridges, edges whose removal disconnects the graph.

**Deciding existence costs exactly m−b in the worst case, and on every balanced input.** Only cycle edges matter, so reading all nonbridges suffices. On a balanced input any unread nonbridge can be changed alone to spoil a cycle while giving the same answers. Adaptation cannot help on that input.

**Returning the normalized weight vector or reporting failure costs exactly m on every balanced input and in the worst case.** All nonbridges are still necessary. Changing any unread bridge can preserve all cycle products but changes the required relative scale between the two sides. After normalization the answer differs. Reading everything suffices. On a tree this separates zero reads from n−1. If existence is promised in advance, n−1 reads instead suffice and are necessary for the vector on any connected graph. Fewer leave disconnected read components that can be rescaled independently before normalization and completion.

**On a negative input the shortest possible certificate is a shortest cycle with product different from one.** A partial assignment with no such observed cycle always extends to a positive solution. Build weights per observed component by the same tree argument, choose the remaining scales, then assign unread ratios from the weights. This counts evidence once found. It need not be the search cost.

**Three nodes.** On a path 1–2–3 existence is guaranteed immediately. With ratios 2 then 3 the weights are proportional to (1,2,6). Reading only the first ratio cannot distinguish those from (1,2,8) if the second ratio is 4. Close the loop by adding 1–3. Its ratio must now be 6 for the first vector. A ratio of 5 rules out every nonconstant global C¹ invariant under independent drives. No two edges of the triangle suffice to show this.

### 3. Exact small check

[Enumeration](../../../experiments/BALANCE/check.py) covers all connected labelled simple graphs on two through four vertices with each forward ratio (lower to higher label) 1 or 2. It considers every subset size in increasing order until certificates are found. Completions remain unrestricted. For read log ratios the consistent log weights have dimension d modulo global shift. Their differences on unread edges form an affine subspace of the same dimension, since the full graph is connected. All completions are balanced exactly if d equals the number of unread edges. If in addition d is zero, the normalized vector is determined. Inconsistency forces rejection. The enumeration compares these ranks to direct cycle products. It separately solves the full symmetric quadratic invariance equations, including cross terms.

All 646 labelled rate assignments passed, including a nonuniform balanced triangle and a one-edge mutation. This finite check concerns the algebraic and certificate calculations. The global differentiability argument is deductive.
