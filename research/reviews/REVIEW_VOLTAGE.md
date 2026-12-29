# Independent review of VOLTAGE

Prediction before replay, conditional on the supplied log. I expect exact agreement on 238 valid panels at n=5 and the rest of the small enumeration (0.98), a cue for physics/0405135 at character 4 (0.9), and rejection of an embedded separator (0.99). Stop endorsement on any unexplained discrepancy. Test both a triangle and its broken path, a deliberately wrong rank assertion, and invalid input to the lookup. No edits to the source or evidence logs.

## Verdicts

**PASS, main theorem** under the exact all-start oracle, finite labelled irreducible jump matrix and common connected symmetric network in the note. **PASS, robust bound** for fixed simple panels and whole-vector Hamming errors. **PASS, finite enumeration** with assertions enabled. **PASS, opt-in paper lookup** for the exercised inputs and present sibling library. No claim about novelty, practical measurement or performance. The source supplies a lead, independent of the mathematical proof.

### Proof attacks

- **PASS, forward map and stationarity** (lines 17–21). A shortest directed path to the boundary has length at most n−1. Taking the smallest path probability over finitely many starts gives a strictly positive block bound. The maximum argument follows directed successors and works even for deterministic cycles. The Cesàro limit step needs only a subsequence and closed support. At a terminal, conditioning after one jump gives a positive chance of reaching the other terminal first by a simple path. Thus each weighted residual spans exactly its signed incidence direction. The diagonal scaling is invertible, and the kernel before scaling is exactly the constants.
- **PASS, restriction and local dimension** (23–25). Every linear combination of nonincident answers is harmonic at i. A constant restriction forces the omitted coordinate by row normalization, even with one-way edges. The isolated coordinate i contributes no edge direction. Removing it leaves n−1−k_i independent directions modulo constants, then the all-ones equation adds one. Every feasible nearby row choice preserves each observed Dirichlet solution, since a boundary row imposes no equation. Positivity gives an open relative neighborhood of dimension sum_i(k_i−1). No openness assertion is needed at zero entries.
- **PASS, network decision and necessity** (27–29). Applying recovery to all pairs forces the network jump matrix, and positive degree ratios give a unique scale on connected support. In the proposed perturbation the signed change of an interior average at i is (δ_a−δ_b)/2, vanishing exactly on same-side pairs. Terminal rows are unused. Between distinct states other than i the weights remain symmetric and positive, so their degrees must agree. Balance to i would then force equal outgoing weights from i. This fails for every stated ε. At n=3 the path with center 2 hides changing row 2 from (1/2,0,1/2) to (2/3,0,1/3) with the other uniform rows fixed. The omitted 1–3 answer at 2 changes from 1/2 to 2/3. The triangle has no such freedom.
- **PASS, minimum and adaptivity** (31). Minimum degree two is necessary, and equality plus connectivity gives a single cycle. Fixing vertex 1 leaves (n−1)! orderings, each cycle counted twice. On the uniform input even a deterministic adaptive algorithm has a specific transcript. A witness for its final insufficient panel preserves every prefix, including any repeated or reversed queries. A cycle achieves n without adaptivity.
- **PASS, distance and decoding** (35–41). Deleting differing positions loses identifiability and hence some surviving vertex deletion leaves a disconnected graph. All original crossing edges for that cut had to differ. The same row witness, now for an arbitrary partition, attains the cut exactly. The yes/no witness also gives the minimum over unequal matrices. Thus the decoding ball is unique at distance at least 2t+1. Deleting ≤t positions still leaves a determining panel. A decoder must reject inconsistent systems as well as invalid chains. Splitting the differing positions works also at zero distance.
- **PASS, degree, vertex cuts and edge cuts** (43–45). Deleting a neighbor then isolating its former neighbor costs degree minus one, so each degree must be at least 2t+2. With n≥2t+3 and at most 2t+1 vertex deletions, at least two vertices survive. Two breaks require at least 2(t+1) deleted vertices in distinct cyclic gaps. For the edge step a complete cut has size at least n−2. Otherwise preserve one nonedge across the cut and remove an endpoint of every crossing edge without removing either chosen vertex. This contradicts the surviving connectivity. At n=2t+3 the circle power is complete, at t=0 it is a cycle, and at n=3 only t=0 is feasible. This argument makes no adaptive robustness assertion.

## Independent count and controls

For n=5 consider the complement. Minimum degree two in G gives maximum degree two there. A disconnected four-vertex deletion in G then requires two pairs, since an isolated vertex would need complement degree three. Its complement therefore contains a four-cycle component. Conversely such a component defeats the panel. Count all labelled path and cycle unions by conditioning on the size j of the component of a specified vertex. The connected counts on j=1,…,5 are 1,1,4,15,72 by ordering paths and cycles up to reversal and cycle rotation. With F(0)=1 and F(m)=sum_j binom(m−1,j−1) c(j) F(m−j), this gives 1,2,8,41,253 for m=1,…,5. Exclude 5×3 four-cycles plus an isolate to get **238**. A separate integer-minor enumeration deleted one column of each uniform incidence matrix after removing i and tested its maximal minors by cofactor expansion. Counts by edge size starting at zero were

```
3 [0, 0, 0, 1] 1
4 [0, 0, 0, 0, 3, 6, 1] 10
5 [0, 0, 0, 0, 0, 12, 70, 100, 45, 10, 1] 238
```

**PASS** for `python3 -B experiments/VOLTAGE/check.py` with SymPy 1.14.0, assertions enabled, exit 0, zero stderr lines. Identical bytes to `results/VOLTAGE/first.log`. The rank loop checks three specific chains, the failed-panel loop uses one witness per failure, and the cut loop uses each partition once by fixing its last vertex outside. Replacing `==len(groups)-1` with `==len(groups)` in memory produced the expected AssertionError in panels(3). The original asserts that removing one design edge ruins the target distance.

```
n 3 panels 8 identify 1 witnesses 7 minimum-size panels 1
n 4 panels 64 identify 10 witnesses 54 minimum-size panels 3
n 5 panels 1024 identify 238 witnesses 786 minimum-size panels 12
n 3 distances by t [1]
n 4 distances by t [1]
n 5 distances by t [1, 3]
n 6 distances by t [1, 3]
n 7 distances by t [1, 3, 5]
n 8 distances by t [1, 3, 5]
n 9 distances by t [1, 3, 5, 7]
n 10 distances by t [1, 3, 5, 7]
cycle corruption collapses the two transcripts by replacing [(1, 2)]
PASS
```

## Source and lookup

**PASS** for `python3 -B scripts/recall.py papers "random walks" "resistor networks"` (exit 0, zero stderr lines). Selected output lines at replay time follow. The experiment index can change after review.

```
AXIOM records from the experiment index
  VOLTAGE [open] Registered, pending exact checks and review.  research/preregistrations/VOLTAGE.md
Author wording, including possible qualifications or denials · unverified leads
  physics/0405135  Random Walks and Effective Resistances on Toroidal and Cylindrical Grids · cue at character 4
Related papers by similarity · unverified leads
  physics/0405135  Random Walks and Effective Resistances on Toroidal and Cylindrical Grids
Read the source. Identify the map, assumptions, preserved answers and a counterexample before relying on a transfer.
```

**PASS** for invalid `python3 -B scripts/recall.py papers "random walks|resistor networks"` (expected exit 1, one diagnostic, zero unexpected errors).

```
Use papers "first concept" ["second concept"] with plain text.
```

All three predictions matched. A subprocess spy on main observed the following calls after the sibling executable. Only the supplied words were passed. A single term uses find, two use bridge, and tried made zero calls. No test of the scientific validity of returned papers or of malformed JSON schemas.

```
['papers', 'random walks'] [['statements', '-n', '3', '--', 'random walks'], ['find', '-n', '3', '--', 'random walks']]
['papers', 'random walks', 'resistor networks'] [['statements', '-n', '3', '--', 'random walks|resistor networks'], ['bridge', '-n', '3', '--', 'random walks|resistor networks']]
['tried', 'random walks'] []
```

### Additional review after the lookup and application changed

The preceding source replay describes the first revision. The author released the stock self-test from this review to avoid indexing directives and changing the shared database. **NOT RUN** by this reviewer. Its existing checks do not exercise papers. I expect the guarded application log to match exactly (0.95), a two-word-group query to invoke statements, bridge and find in that order (0.98), and a corrupted terminal on five labels to be corrected (0.95). Stop endorsement on any unexplained difference.

**PASS, current lookup.** Same papers command, exit 0 and zero stderr lines. The two-concept run added these headings, retaining the physics/0405135 cue at 4.

```
Two-idea similarity · unverified leads
Combined keyword and semantic search · unverified leads
```

The revised subprocess spy observed

```
['papers', 'random walks'] [['statements', '-n', '3', '--', 'random walks'], ['find', '-n', '3', '--', 'random walks']]
['papers', 'random walks', 'resistor networks'] [['statements', '-n', '3', '--', 'random walks|resistor networks'], ['bridge', '-n', '3', '--', 'random walks|resistor networks'], ['find', '-n', '3', '--', 'random walks resistor networks']]
['tried', 'random walks'] []
```

Combined find runs even when earlier searches had hits or returned empty lists. A subprocess failure still aborts the lookup.

**PASS, constructive recovery** with the stated promise of exact values represented as integers or SymPy rationals, valid pair keys, at most t corrupt vectors, and sufficient panel distance. Each size-t skip set leaves a subset of truthful equations missing at most 2t positions from the panel, so its coefficient rank is full. Even a trial containing false equations cannot raise a rank deficiency on these inputs. Some size-t skip contains all corruptions. A consistent trial has the true jump matrix by the retained truthful equations. Interior residuals plus terminal values then locate all wrong pairs by Dirichlet uniqueness. For a finite irreducible chain the stationary nullspace is one-dimensional by the rank of I−P. Normalizing its left vector gives the correct undirected fluxes or a witness to imbalance.

For `python3 -B experiments/VOLTAGE/application.py`, SymPy 1.14.0, NetworkX 3.6.1, exit 0 and zero stderr lines. The interior inverse solves the Dirichlet equations without using the reconstruction code. The six-state ring has six pairs and nine held out. Omitting the three antipodes gives the twelve-pair circle power. The application tries one interior corruption per possible pair per chain. The final output matches `results/VOLTAGE/guarded.log` byte for byte. The earlier unguarded log lacks the three distance rejections.

```
reciprocal pairs 6 held out 9 reproduced flux conflict None
single-vector corruptions located and repaired 12
rejected insufficient independent equations
rejected inconsistent answers
rejected panel lacks the required error distance
unequal pairs 6 held out 9 reproduced flux conflict (0, 1, 7400/178363, 8171/356726)
single-vector corruptions located and repaired 12
rejected insufficient independent equations
rejected inconsistent answers
rejected panel lacks the required error distance
directed ring pairs 6 held out 9 reproduced flux conflict (0, 1, 1/6, 0)
single-vector corruptions located and repaired 12
rejected insufficient independent equations
rejected inconsistent answers
rejected panel lacks the required error distance
```

As a separate check, I used all pairs of the uniform jump chain with interior replies 1/2, setting the first terminal of each indicated pair to −1. I required the exact uniform jump, the listed corruptions, and conductances equal to the jump matrix divided by n. Output gives n, t, corrupted pairs, and verdict.

```
3 0 [] OK
5 1 [] OK
5 1 [(3, 4)] OK
7 2 [] OK
7 2 [(5, 6)] OK
7 2 [(4, 6), (5, 6)] OK
```

All additional predictions matched. No files outside the review and designated scratch changed by this reviewer.
