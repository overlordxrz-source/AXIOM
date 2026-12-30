# Review of LAW_AT_THE_TIE (31 December 2026)
**Verdict: the formulas and figures hold and the guess is refuted, as the note says. But the headline, "any relation about x alone fades", "a law beats a measurement" and the VC paragraph go beyond the mathematics, and the criterion of point 1 gives the wrong answer for the note's own switch.**

Own derivation and program: `results/TRYWORTH/review/law/check.py`, output `check.log`. s = 1 unless said.

|item|result|found|
|---|---|---|
|1 jump formula|PARTIAL|Right if ρ is continuous across T (simulated .607, formula .606). False if ρ jumps there: a law crossing T at a right angle, f flat, can be worth .334n|
|1 on the switch|FAIL|For d = xw in the plane (x,w), T is the edge w = 0. No border runs along it, so the criterion says "no jump"; the jump is 1|
|1 "crosses: fixed number"|PARTIAL|True only with its two conditions. Else y > x³ grows like n^(2/3), y > \|x\| like √n; y > e^(−x), never meeting T, x of density (1+x)^(−2), nearly like n/log n.|
|1 positive area|PARTIAL|Necessary and sufficient, apart from cancellation, for continuous ρ > 0 and finitely many pieces. Infinitely many: perhaps no limit|
|1 cancellation, 1/√n, example|PASS|.104 to .0678, limit .0672|
|2 Λ|PASS|3 and 4 answers, unequal a, b: .194 and .253, by formula and from losses. Needs f(0+) = f(0−)|
|3 "about x alone fades"|FAIL|Independence is not stated. Even with it: x = ±1, y uniform on (−1,1): sign x is *always* right. y half uniform, half normal: .212n. y = 0 with chance .3, x normal: .103n.|
|3 rate in a trade-off|PARTIAL|x uniform (−2,2), y uniform (−1,1), "x > 1, x < −1 or between?" grows like .53√n|
|3 measured x in a switch|PASS, conditions missing|2.195n for x in ±(1,2), error 1. An unbalanced x makes f jump at 0. If x passes through 0, worth/n falls slowly to 0|
|4 limits, ratio|PASS for normal y|4.165 and 1.370|
|4 fairness|FAIL as headline|Correction 4|
|5 costs, f(0), four worths|PASS|2/3; 2.25s²; 3s²; 0; 1.596s√n. Bills .950 and .781 need s = .5, price 1. Sign slip: d > 0 here means the first way is *worse*, against the Setting; no figure changes|
|6 reading with error|PASS, normal error|254.65 = (2/π)·400. The reading is worth 400 for every f|
|6 misprints|PASS|.956, .118|
|7 headline, VC|FAIL|Corrections 1, 5|
|formulas committed first|NOT RUN|No git here|

## Corrections
**1. Headline:** "What counts is not whether the relation is yes-or-no, but whether questions just above and just below the tie get different answers from it. If so, it is worth a share. If not, how fast the difference fades, and whether an answer is certain, decides between nothing, a fixed number and growth slower than n." (Two laws in the note's table only cross T: one is worth 9/4·s², one grows like √n.)

**2. Point 1:**
> P(law|0+) − P(law|0−) = (1/f(0)) ∫ over T of [(1_Ω ρ)₊ − (1_Ω ρ)₋]/|∇D| dS, ₊ and ₋ the limits from above and below, f(0+) = f(0−).

Add: "If ρ is continuous and positive across T, only border along T counts. If ρ jumps on T, or T is the edge of the population (a switch at w = 0), a jump needs no border there." Crossing bullet: "If P(law|d) is differentiable at 0 and strictly between 0 and 1 there, the worth is s²·J; otherwise it can grow, more slowly than n."

**3. Point 2:** "*Trade-off:* d = x + y, y independent of x, with a smooth density that is positive wherever −x can lie. A relation about x alone then fades and is worth a fixed number. If y has atoms, or x has atoms and y's density jumps, it can keep its word; if y is bounded, its worth can grow like √n." Switch: "w independent of x, with positive density at 0, and 1/|x| with equal weight on both sides."

**4. Point 3, heading:** "In a trade-off with normal y, what counts is how much x still varies at the ties." For normal y and any exactly known x the worth is s²·Var(x|d=0)/τ⁴: variance a² for the law, a²τ²/(a²+τ²) for the normal quantity. With equal spread *at the ties* both are worth the same. Add:
- Loss saved at equal n has ratio (1+k)^(3/2)·e^(−k/2), k = a²/τ²: below 1 for a > 2.39τ.
- Laplace y: ratio of worths 1 at every a. Cauchy y (scale 1): 1.90 at a = 1, .63 at a = 3: the measurement wins.

**5. VC:** "exactly where" and "a head start and no more, however lawful it is" contradict point 4 (√n growth; 29% if tries may follow) and point 5 of WORTH_AT_THE_TIE. Replace by: "With one preset number of tries, structure saves a fixed share if it still tells the sides apart at a near-tie. A switch does; one of several smooth independent influences does not: its lead is usually a fixed number, sometimes one growing more slowly than the tries. If effort may follow the structure, a balance too can save a share. The two are examples, not a complete division."

**6. Point 5:** say "normal error"; replace "(for a flat f)" by "(for any f: the reading equals s²/σ² tries)". For error density h the sign tends to 4h(0)²s² (Laplace: twice the reading's 400).

**7. Point 4:** state s = .5, price 1; turn the sign of d.
