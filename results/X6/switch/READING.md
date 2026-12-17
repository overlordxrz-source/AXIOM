# X6 switch · reading (exploratory, not timestamped, not reviewed; seeds 6700–6709, 100 tables, 1,144 CPU s, exit 0 twice, code hashes checked)

Numbers: [score.stdout](score.stdout), from [score.py](score.py) committed before the output was read. Near-false controls: [near_false.stdout](near_false.stdout) (practice seeds 6690–6691, run after the count).

| forecast | prob. | outcome | hit? |
|---|---|---|---|
| S1 D24 solved in ≥ 8 | .70 | 10 | yes |
| S2 Z2×Z24 ≥ 8 | .70 | 6 | no |
| S3 Dic12 ≥ 8 | .60 | 8 | yes |
| S4 random switch ≥ 8 | .60 | 10 | yes |
| S5 D24 with 10% wrong given entries ≥ 8 | .45 | 10 | yes |
| S6 clean ≥ 9, with nothing extra | .90 | 10, all with 2 bits | yes |
| S7 isotope and random: validation < .10 in all 20 | .95 | max .026 | yes |
| S8 no wrong account shorter than the true one | .80 | none shorter; 6 failures are longer than the true account | yes |

Brier .157 over eight. Two scoring choices made after the forecast: S6 counts as a hit only if *all ten* clean tables are described with nothing extra (stricter than written); S8 would have counted a shorter account as harmless if it still got the unseen entries right (no such case occurred).

**What was shown.** Given a language of parts (a position per symbol, two hidden groups each way, *undo* on either argument, a shift per block) and a price for each part, a search finds the switch that turns X5's "false" D24 into adder + undo, on fresh relabellings, 10 of 10, also with 10% wrong entries, and also on a switch at random rows that is not a group at all. The account it chooses is the true one wherever it finds one. All 6 failures (Z2×Z24 4, Dic12 2) are **search failures**: the true account is shorter by 300–770 bits and was not reached. Shifts are the hard part: those accounts are first found mostly in the perturbation phase (after try 40,000).

**What was not shown.**
1. *This is search in a language I wrote after seeing the answer* (D24 = adder + undo + switch). It shows the composition can be found when the grammar is given; not that a system invents the grammar.
2. *Refusal cannot tell "outside the language" from "search failed".* On near-false groups the finder stops at Z4×Z12 .904–.906, Z3⋊Z16 .85, Z2×Z2×Z12 .76–.78, Z2×D12 .78–.81, Z8×S3 .77, S4×Z2 .45–.49 of fit entries. Z2×Z24, which *is* expressible, failed at .904–.907. So a .90 account is ambiguous. That these groups are outside the language is not proved; they were simply not reached in two tries.
3. *Solvers as reference point.* An exact completion solver told "this is a group" should complete D24, Z2×Z24 and Dic12 from 40% of entries without any composition (X2b's solver did this for abelian groups; not run here for these). The composition earns something only on tables a group solver refuses: the random switch (not a group) and wrong entries.
4. No network, no training, no reuse across tables yet.

**Consequence for X6.** The finder is a usable *tool* and *reference point*, as the owner's direction asks. The HRLR question it leaves open: can a learner that holds trained mechanisms (X5's adder and *undo*), and is **not** given the grammar, discover such compositions, reject near-false ones, and reuse a discovered composition on a new table faster? A registered X6 needs: distractor parts, the near-false groups above as controls (with their status checked better than here), the finder as ceiling, and a fresh-seed count.
