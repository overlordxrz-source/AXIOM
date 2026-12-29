# ASKSHELF independent agent review

**Established as stated for the simulated costs and fixed policies. The registered gate fails.** At 57d9d913e9559adff7edeabb8facfb0abb1c2141 the local prior won on 4 of 20 splits against the four required comparators, short of 16. The four-step mean saved three more checks across 840 jobs. The largest observed local success count came from the secondary graph diagnostic. All of these splits reuse one constructed archive.

## Packet row

**PASS, scores.** From repository root `python3 -B experiments/translate29/shelf.py` reproduced all 35 lines and 1,177 bytes of `results/ASKSHELF/first.log`. Adding a newline broke equality. The independent reimplementation matched every one of 180 split-by-method entries. The replay and both independent checks exited zero with zero stderr bytes, errors and warnings.

## Attacks

1. **PASS, truth and selection.** The law defines the 42 groups, admissible source pairs, checks, evaluation truth and oracle. Every one of 110 low-hint queries has an eligible other-field, disjoint-name-stem partner. The 84 selected records were distinct on every split. Law labels do not enter the ordinary scores or remove any of the 42 candidates at ranking. The one-to-one promise and existence of a match are consequences of construction. The old corpus-wide scaling and centering and the selected texts remain assumptions. I used the archived arrays as reviewed in REVIEW_FARORDER and REVIEW_FOLLOWLINK, without regenerating model states. The FARORDER scores SHA-256 matches that review. The library SHA-256 is `cfe55679137350bd6749110a7831fa4255c98f86e3544a07a1a41dbf90bd25cb`.

2. **PASS, early exits and off-support.** If the negative left lies among the first 41, its selected right label goes last and all other labels remain queried until the last can be inferred. Otherwise the final left remains last and saves one check automatically. Thus each local success total includes 20 automatic saves. The prior picked 142 correct partners among 820 charged queries, for 162 total saves. With one check remaining, zero or one observed negatives force its sign and two or more require checking. Directly exercised `job` on all 248 feasible eight-edge patterns and every fixed target. Every report, visited row, score count and excess agreed. On negatives {0,4}, changing target 0 to target 1 raised excess from zero to one with four scores both times.

3. **PASS, comparators and charges.** Under independent uniform side shuffles, with positions only and fresh histories, each cross pair has probability 1/1764. A tree can capture at most 83 such pairs and a bipartite spanning tree attains 83. Hence the unaided expected excess is 1681/1764, a distributional benchmark rather than an empirical solver fitted to the 20 seeds. The log charges 42 returned scores on 41 of 42 jobs per split, hence 41 on average, even for the blend. The entire offline matrix is computed for simulation. Hidden-state production, index construction, neighbor graph, sorting and computation are unpriced. The word arm uses a library-only vocabulary and IDF, sublinear frequencies and first-index ties. Four queried word rows had exact top ties. Oracle and shuffled success differ by 802/840, clearing the 50-point control. The prior's mean priced advantages over word, zero, blend and unaided are respectively 1/15, 3/56, −1/280 and 46219/441000. Only the last clears 0.10. A negative price ceiling for shuffled indicates a loss even at zero charge.

4. **PASS, tree extension.** Shifting scores makes all bipartite edge weights strictly positive while preserving the optimum over equal-size trees. Negation makes a minimum tree maximize scores. Adding the maximum shifted weight to each matched edge makes every such edge outrank all other edges. These disjoint edges form a forest, so Kruskal accepts them all. Contracting them and growing a tree from a single component reproduced every forced-tree count independently. LINKBILL §2 realizes the tree by a child-before-parent policy. The 236 and 241 captures are references for these policies. Neither is an upper bound on the number of true matches other retrieval methods could find.

5. **PASS, conditional reuse.** Uncached prior excess is 678/840 + 0.041. The two full policies have mean excess 604/840 + 1.764/T and 599/840 + 1.764/T for T jobs per unchanged catalogue. Solving gives strict thresholds T > 37044/2711 and T > 9261/709, both first winning at 14. These are averages over catalogues at equal reuse, with fixed policies, no local row cache, no learning the map from checks and no charge beyond the specified scores and checks. Cached local retrieval, joint adaptation, unequal reuse and measured elapsed time are outside the comparison.

## Independent outputs

Scratch directory `scratch/translate29/audit/shelf/`. Run `python3 -B scratch/translate29/audit/shelf/independent.py` to reconstruct the catalogues, count saves directly, compute word vectors manually, smooth by individually sorted neighbors, solve a general graph weighted matching and grow trees by Prim with or without contraction. No project imports. Counts follow the archived method order. Run `python3 -B scratch/translate29/audit/shelf/controls.py` for the arbitrary-target checks on the actual simulator.

```
laws 42 usable 110
totals [162, 106, 117, 165, 172, 38, 840, 236, 241] ties Counter({1: 4})
wins [136, 138, 147, 148] gaps ['1/15', '3/56', '-1/280', '46219/441000']
threshold 37044/2711
threshold 9261/709
different entries 0
992 reports with arbitrary target checked
target 0 negatives 0,4 excess and work (0, 4)
target 1 negatives 0,4 excess and work (1, 4)
```

## Replay

```
seed and final checks saved of 42: prior word zero blend smooth shuffled oracle tree assign
129 6 4 6 7 7 3 42 11 9
130 8 8 5 7 9 1 42 12 13
131 11 10 5 11 10 2 42 14 13
132 5 7 4 3 9 3 42 8 9
133 7 5 3 7 9 1 42 11 10
134 8 6 7 8 9 1 42 11 13
135 8 4 5 8 9 2 42 10 10
136 7 3 5 6 8 1 42 10 12
137 8 8 8 8 10 3 42 11 13
138 9 3 2 6 8 1 42 16 17
139 10 5 5 10 9 1 42 14 12
140 7 4 6 10 10 2 42 12 12
141 7 5 8 11 9 2 42 12 12
142 8 8 9 9 5 2 42 11 12
143 9 4 4 9 9 5 42 15 16
144 8 6 9 10 10 1 42 12 14
145 7 1 4 7 7 1 42 11 9
146 8 4 7 9 6 2 42 8 8
147 11 5 8 10 10 2 42 16 16
148 10 6 7 9 9 2 42 11 11
unaided excess 0.952948
method success | scores | priced excess | price ceiling vs unaided
prior 0.192857 41 0.848143 0.0035562
word 0.12619 41 0.91481 0.0019302
zero 0.139286 41 0.901714 0.0022496
blend 0.196429 41 0.844571 0.0036433
smooth 0.204762 41 0.836238 0.0038466
shuffled 0.045238 41 0.995762 -4.42e-05
oracle 1.0 41 0.041 0.0232426
tree 0.280952 1764 2.483048 0.0001326
assign 0.286905 1764 2.477095 0.000136
wins 4 gaps [ 0.06667  0.05357 -0.00357  0.1048 ] gate False
tree reuse beats uncached local above 13.6643
assign reuse beats uncached local above 13.0621
```
