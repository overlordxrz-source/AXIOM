# Changing course buys a sharp factor of 3/2

[Registration](../../preregistrations/PANEL_TURN.md) · [PANEL §3](PANEL.md) · [exhaustion](../../../results/PANEL/turn.log)

Use the same common-order problem on a 3 by 3 table with six cell reads. In the **comparison feedback** model each read reveals only the forced directions (including absence of a direction) against previously read cells in that row. No individual magnitude or cross-row information is returned. A strategy may remember its complete transcript and randomize. Rejection must be impossible on every compatible table.

**Theorem.** Against an arbitrary fixed incompatible table the best guaranteed detection probability is 1/6 with adaptive reads, versus 1/9 for a panel chosen in advance. The adaptive lower bound works with numeric readings as well. The adaptive upper bound below needs the feedback restriction.

### Policy

Permute rows and columns uniformly and independently. Call the columns a,b,c.

1. Inspect a,b in the first row. If neither direction is forced, inspect a,b in both remaining rows.
2. Otherwise inspect b,c in the second row. If the arrows form a directed path through b in either direction, inspect c,a in the last row.
3. In the remaining case use both spare reads to complete the first two rows.

Reject exactly on an observed cycle. A six-cell ring can no longer be completed on the proposed route when its first edge is absent or its first two arrows do not connect. The policy spends the remaining reads looking for a reversal instead. Soundness follows from PANEL §1. The fixed-panel proof there uses only the same comparisons and holds even with numeric readings.

### Guarantee

If a directed triangle exists, fix three distinct rows witnessing its edges when available. With no reversal such a triangle necessarily exists on an incompatible input, and the rows are distinct by the shortest-cycle argument. Of 36 permutations, for each ordering of the rows exactly one ordering of the columns places the chosen edges at ab, bc, ca. The policy follows the path and closes the triangle in all six cases.

If there is a reversal, fix its column pair. First consider any two rows A and B opposing each other on that pair. Count the permutations putting these rows first in either order that lead to completing both of them by step 3. Let s,t count their arrows. Let C count choices of one arrow per row on different column pairs that together form a directed path. With A first there are 2s ways to have the initial arrow, and C of these continue a path. Each such pair determines b as the common vertex, and a,c as the remaining endpoints in row order. With B first the count is 2t−C. Thus at least four permutations finish the opposing rows if C ≤ s+t−2.

To see the inequality, partition the six possible arrows by the two cyclic orientations of the triangle. A directed path uses two different arrows in the same part. A row of size one has part sizes (1,0) up to exchange. Size two has (1,1) by transitivity, and size three has (2,1) by acyclicity. So C is at most the dot product of the two size vectors, less any identical arrows. For unordered sizes (1,1), (1,2), (1,3), (2,2), (2,3), (3,3) the respective bounds are 0,1,2,2,3,4. The first uses opposition. In the last, if the two larger parts coincide, each row uses two of their three arrows, so at least one identical arrow must be subtracted from five.

The third row either opposes one of the first two on the fixed pair, giving four more permutations with a different first pair of rows, or is neutral there. In the latter case put it first and inspect that pair first. Both orderings of the columns in that pair and both orders of remaining rows succeed by step 1. This gives at least 8 of 36 for a reversal. One isolated opposing pair with all other comparisons neutral attains eight.

### No comparison-only policy can do better in the worst case

Plant a uniform six-cycle as in PANEL §1 with independently uniform direction. Equivalently assign the three unordered column pairs to rows by a random bijection, then orient them as a uniformly random directed triangle. All six extremes are necessary, even for an adaptive solver, by compatible completion if any is missed. Fix the solver's coins. Until the first second read in a row there is no feedback. That row's two cells must be exactly its assigned pair, probability 1/3. Even knowing the resulting direction, the remaining two pairs are still assigned to the remaining rows by a fair coin. Before the next second read in a different row, singletons give no comparisons. A third read in any row or any repeated cell already makes success impossible. Thus the next pair can match with probability at most 1/2 conditional on the first match. Partial commitments made earlier cannot improve either bound. Averaging over solver coins gives at most 1/6 on this distribution, hence on some fixed table.

### Exact check

[Enumeration](../../../experiments/PANEL/turn.py) generates all strict transitive relations and checks that every type is realized by a row over 0 through 6 at r=1. There are 19 row types. Among 19³ triples, 1,675 compatible triples have no false rejections, 5,172 with reversals have at least eight hits, and the 12 remaining triples have exactly six, each out of 36. Ground truth tries all column permutations. The policy checks its revealed graph separately. No statistical sampling is involved. The size-three proof does not imply a gain for the heuristic on the four data tables.
