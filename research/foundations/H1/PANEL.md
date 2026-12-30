# How to inspect a proposed common order

[PANEL registration](../../preregistrations/PANEL.md) · [measurements](../../../results/PANEL/READING.md) · [review](../../reviews/REVIEW_PANEL.md)

## 1. A shortest refutation

Fix an m by n table of arbitrary real numbers, m,n ≥ 2. A proposed explanation is one order of the columns, with each row separately nondecreasing along it after moving each cell by at most r > 0. No extra constraints. An inspection reveals one exact cell. We require zero false rejection on **every** compatible input. Silence is allowed. All costs here are cell counts.

For every row draw j → k whenever both cells are observed and the value at k exceeds that at j by strictly more than 2r. As in [LINKFORM](LINKFORM.md), the observed data admit a compatible completion exactly when this graph is acyclic. Every arrow forces its direction. Conversely take a topological ordering. Along each row keep the running maximum of observed lower endpoints (value minus r). It never exceeds an observed upper endpoint, since an earlier lower endpoint above it would force the reverse order. Use this fit for unseen values too, extending the first fitted value backwards and using zero in an empty row. This constructs a possible compatible input with exactly the same observations. Thus even a strategy that adapts to values needs a cycle to reject.

**Claim.** If the full graph has shortest directed cycle length L, the smallest refutation has exactly 2L cells.

Take a shortest simple cycle. Choose one witnessing row for each edge. A single row cannot witness opposite edges, and consecutive edges in one row would give a shortcut by transitivity. For two nonadjacent edges a → b and c → d witnessed in one row, compare the entries at a and c. If a is no larger, that row forces a → d. Otherwise it forces c → b. Each shortcut closes a strictly shorter cycle. This argument needs only the cells used by those two edges. Thus all L witnessing rows are distinct and their 2L endpoints suffice. Apply the same reasoning to a shortest cycle in any refuting transcript. Its length is at least L, proving necessity.

Every L from 2 to min(m,n) occurs. Choose L distinct columns in a ring and L distinct rows, one per forward edge. Put 0 at each tail and 4r at each head in its row, filling everything else with 2r. Only the ring edges are forced, each in exactly one row. Missing even one endpoint destroys the only cycle. For L=3 this refutes any attempt to infer global consistency from agreement on every rectangle.

## 2. Exact worst case with a four-cell witness

Choose at most b cells before reading their values. Randomization and stopping early after rejection are allowed. The adversary fixes an input before the random draw. Measure the minimum probability of rejection over inputs containing at least one pair of rows that force opposite directions on a pair of columns. Correctness on compatible inputs still applies.

Let T = C(m,2) C(n,2), with C the binomial coefficient. Let R(b) be the largest number of whole rectangles in b cells. **The optimal guarantee is R(b)/T.** Randomly permute the rows and columns independently and uniformly on a maximizing shape. Any particular witness is covered with this probability by symmetry. Conversely plant the L=2 construction on a uniform random rectangle. A panel must contain all four cells to reject. Averaging over that placement gives at most R(b)/T, hence some fixed placement is at least that hard. No prior over actual tables is assumed.

For any budget 0 ≤ b ≤ mn, sort the row sizes d₁ ≥ ... ≥ dₘ, each at most n, summing to b. Rows i < j have at most dⱼ common columns. Taking the first dᵢ columns of every row attains these bounds simultaneously. Thus

    R(b) = max Σⱼ (j−1) C(dⱼ,2)

over those lists. The [calculation](../../../experiments/PANEL/rectangles.py) maximizes recursively over the next size given the previous cap and remaining budget. This gives one optimizer even when many tie.

**Square budgets.** For b=t² with 2 ≤ t ≤ min(m,n), exactly the complete t by t blocks maximize the rectangle count. For a chosen cell of row degree d and column degree e, the number of rectangles through it is at most both

    (d−1)(e−1)     and     b−d−e+1.

The first counts choices of adjacent corners, the second choices of opposite corner. For d+e ≤ 2t the first is at most (t−1)² by the arithmetic-geometric mean inequality. For d+e > 2t the second is strictly smaller. Sum over cells and divide by four to obtain C(t,2)², attained by a square. Equality requires d=e=t at every chosen cell and every adjacent pair completed by its opposite corner. Already one such cell forces a full t by t block using the whole budget.

There are C(m,t) C(n,t) maximizing shapes and one up to relabeling. A worst-case optimal random plan must use only these shapes and cover every rectangle with equal probability. Otherwise the average or minimum in the planted argument falls short. Balanced sampling together with rejection on a cycle suffices. A single fixed square gives zero guarantee if it omits a cell.

## 3. Unknown witness length (extension after registration)

Drop the reversal promise. Regard a panel S as a bipartite graph with rows and columns as vertices and inspected cells as edges. Let q_L(S) be the fraction of all simple undirected cycles of length 2L in the complete bipartite graph lying inside S. The number in the denominator is (m)ₗ (n)ₗ / (2L), using falling factorials, since an alternating listing starting on a row has L starting rows and two directions. For any b, the exact nonadaptive guarantee against **all** incompatible inputs is

    max over probability distributions p on b-cell shapes
        min over L = 2,...,min(m,n)   Σ_S p(S) q_L(S).

Indeed a shortest refutation has distinct rows and columns as in §1, hence is such a bipartite cycle. Randomly relabel each drawn shape. All cycles of the same length are equivalent under relabeling, so covering that one witness gives the lower bound. Conversely any such cycle can be the sole witness by orienting the column ring and using the construction in §1. Average separately over a uniform hidden cycle at each length, then take the worst length. This proves the matching upper bound even without assuming the candidate strategy symmetric. Unused budget may be padded. The formula is a finite linear program, with no claim of efficient enumeration.

Consequences. A positive guarantee is possible exactly from 2 min(m,n) inspections onward. Below it a longest planted ring defeats even adaptive probing. At or above it uniform random cells have positive probability of covering any shortest certificate. In particular a t by t block with t < min(m,n) can miss every witness even when a positive guarantee is available.

**A forced mixture.** In a 3 by 3 table with six reads, a six-cycle uses all six cells and contains no rectangle. There are six such cycles and nine rectangles. Every other shape covers zero six-cycles and at most three rectangles by §2, attained by two full rows. With probability p on six-cycles the guarantee is at most min(p/6,(1−p)/3). Randomly relabeled six-cycles with probability 2/3 and two full rows otherwise attain 1/9. Neither kind alone guarantees anything. Knowing that a reversal exists would instead give 1/3.

These bounds concern finding a refutation in a supplied model. They neither identify a true physical mechanism nor give the adaptive optimum. The table study measures frequencies on fixed data, a separate question from a worst-case guarantee.
