# When the chance of a connection is known

This is an optional assumption on top of [the budget result](discovery-price.md). Let π be the known chance that at least one flag is on for the **whole batch**. Do not assign probabilities to the inputs within each class. Evaluate each policy by its worst expected cost within each class, then weight those two costs with π and 1−π. Equivalently, a worst input for each class is fixed before the solver makes any random draws.

**Example.** With three flags and three jobs at one check per flag, the safe strategy costs nine. The shuffled search costs at most eight in expectation when linked and twelve when unlinked. Each bound is attained. Its weighted worst cost is

    8π + 12(1−π) = 12 − 4π.

It beats nine precisely when π > 3/4. At equality the two strategies tie. The result below rules out any always-correct policy doing better than both under this criterion.

**General case.** Write H = Nλ and M = (N+1)λ/2 as in the main note. The greatest net improvement over 3T with randomization allowed is

    max(0, π(T−M) − (1−π)H).

To see this, first remove repeated queries by remembering their results. This cannot increase cost and leaves only finitely many distinct checks. Let L be the actual maximum expected excess above 3T on unlinked inputs. It is nonnegative by the all-zero example. The main result bounds the net improvement by

    π min(1,L/H) max(0,T−M) − (1−π)L.

If T ≤ M, skipping search is optimal. For T > M the displayed bound is linear in L for 0 ≤ L ≤ H and cannot increase beyond H. Skipping search and running the full shuffled search attain the bounds at 0 and H respectively. Taking the better of these policies proves the formula.

The 75% threshold attaches only to the three-flag, three-job example with these costs and this objective. A known distribution of where the positive clues occur, recognition errors, a cost for planning, or a changing relation between jobs would require their own analysis. No empirical frequency estimate has been made.
