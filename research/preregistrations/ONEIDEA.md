# ONEIDEA: of the N best ways to answer a question, how many are truly different? (31 December 2026)
**Asks:** the first half of the Vagalinski Conjecture ("any question has some number N of best ways"). Not the second half, not HRLR.
Nearest tried: [the eight cheapest strategies](../assessments/2026-12-24_SMALLEST_SUFFICIENT_STRUCTURE.md), different now: that note of 24 December found 8 cheapest among 983,396 strategies, "one idea written in 2 × 2 × 2 ways", and left "ties are always renamings" as a loose conjecture, false in general. Here "the same idea" gets an exact meaning, there is a theorem on when only one idea is left, and N and the ideas are counted exactly over whole families of small problems. Also near: [ATTAINED](../foundations/H1/ATTAINED_OPTIMUM.md) (when N is at least 1 and finite); F015, F017, F019 (what tied best trees share, which tied tree survives a change of prices).
**Published nearby** (two searches, summaries only): all ways to multiply 2×2 matrices with 7 products are one way up to symmetry (de Groote 1978); complete laws for rewriting decision trees (Zantema 1998). The swap law is probably known there; we claim no priority. No count of ideas among best decision trees was found.

## Setting
Finitely many possible **worlds** w with weights μ(w) > 0; **questions** t with prices c(t) > 0, each with a fixed answer in each world; a goal f(w) to be found out. A **way** is a decision tree that never asks what is already settled. Its **bill** is the average total price. N = number of ways with the least bill. For a way T let Q_T(w) = the *set* of questions it asks in world w.
**Swap:** where a way asks s and then, after every answer, t: ask t first and then s after every answer; what follows stays.
**Local symmetry:** at any point of the way, a renaming of the still open questions, their answers, the remaining worlds and the results that leaves the remaining problem (weights and prices too) as it is, applied to the rest of the way.
**Same idea:** one way becomes the other by swaps and local symmetries. **D** = number of ideas among the N best ways.

## Statements, proved on paper before the count (proofs go into the note)
1. Two best ways have the same Q exactly if swaps alone turn one into the other, through best ways only.
2. For all weights and prices outside finitely many thin exceptional sets (each the zero set of a non-zero polynomial), all best ways have the same Q. So without coincidences N counts only orders of one idea.
3. Open, to be counted: if weights and prices are free of coincidences *except those the problem's own symmetry forces*, is D = 1?

## Count (exact, whole numbers, no measuring)
- **Logic:** all functions of 3 and of 4 yes/no things that use every thing, one per class under renaming things, answers and results (expected: 10 and 208 classes).
  *(U)* equal weights and prices. *(S)* weights and prices drawn by lot, equal only where a symmetry of the function forces it; 5 draws near equality (10⁶ + 0…10³) and 5 wide draws (1…10⁶) for each class. *(G)* all drawn freely, 2 draws: control for statement 2, must give one Q everywhere.
- **Other fields**, equal weights and prices: sorting 3 and 4 things; largest of 4; second largest of 4; largest and smallest of 4; middle of 3; finding a place in an ordered row of 4, 5, 6, 7, 8; finding one marked thing among 5 by asking about any group; for a network on 4 points, asking line by line: is it connected, does it hold a triangle, has it a lone point, has it a cycle.
- **Control of the program:** for 3 things all best trees are listed one by one and joined by brute force; N, number of Q and D must agree.

## Rules, fixed now
- **"Mostly one idea"** at equal prices holds if D = 1 in more than half of the 208 classes *and* in more than half of those other problems that have N > 1.
- **Statement 3** is refuted by a single example confirmed by listing its best ways; otherwise it stays open ("held in all classes tried").
- If the brute-force control disagrees anywhere, nothing counts until the fault is found and named.

## Forecasts
|what|forecast|
|---|---|
|share of the 208 classes with D = 1, equal prices|.45 (.25 to .65)|
|"mostly one idea" holds|25%|
|S: D = 1 in at least 95% of the classes, all ten draws|75%|
|S: D = 1 everywhere|35%|
|sorting 4: D = 1|30%|
|largest of 4: D = 1|10%|
|every control passes at the first run|70%|

**What it could mean.** If D is mostly 1, "N best ways" is mostly one idea and its copies. If D is often larger at equal prices but 1 without coincidences, then several truly different best ways live only on ties of the prices, and N is not a fixed property of a question's structure alone. Both are statements about asking questions with known worlds, not about every kind of problem.
