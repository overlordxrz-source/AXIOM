# Review of two theory notes: X16_POPULATIONS.md and H3/COST_OF_EXPERIENCE.md
2026-12-20. Independent adversarial review at commit 26a29a5, no shared context. No existing file was changed. My scripts and outputs stayed in a temporary directory.

## Verdicts
|statement|verdict|
|---|---|
|Note 1, Result 1.1 and 1.2|correct with repairs; the converses hold too, so both are "if and only if"|
|Note 1, Result 1.3, with the "well defined" step|correct with repairs (sets of probability zero)|
|Note 1, Result 2, both bullets and "differ only if"|correct, wording repairs|
|Note 1, Result 3, the 48 symmetries|correct with repairs: distributions with gaps; reversals missing from the proof|
|Note 1, Result 3, "no ceiling below 100 even here"|**wrong as stated**, correct under a stronger assumption|
|Note 1, opening claim ("false, except in one specific case")|misleading: the named exception is not narrow once bends are limited (finding 1)|
|Note 1, third bullet of "What this says" (worry withdrawn)|**wrong**: counterexample in the note's own setting (finding 1)|
|Note 1, table and both examples|reproduced exactly with my own code; examples confirmed|
|Note 2, Result 1|correct for E[log₂ T]; heading and "consequence" claim more than that|
|Note 2, Result 2 (factor 2, share ε, rounding)|correct, counted in tries only|
|Note 2, Result 3|formula and sum correct; rate needs conditions; **"fast at first" is wrong in general**|
|Note 2, relational information|identity correct; "keeps everything else" is not true of the simulation|
|Note 2, optimal-set paragraph|inequality correct; **"needs only that past domains lower the uncertainty" is wrong**|
|Note 2, table and replay numbers|match the output exactly; three readings of them do not hold (findings 3, 4, 7)|

## Findings, most serious first
**1. Note 1: the "trap" is real when bends are limited, which the note itself calls the practical case (bold sentence after Result 3).** By Result 3, strong enough bends turn any attribute into any other. If many small bends can add up to a strong one, every independent lopsided population has hidden symmetries in Γ that are not one step. So the note's condition for an exception is met in the normal case. Whether the loss then occurs depends on 𝒫 containing a suitable loop, and such loops exist.
*Counterexample.* Bends act on (−1,1) by x ↦ −|x|^exp(s) for x<0 and x^exp(t) for x≥0, with |s|,|t| ≤ .05; all 48 turns are allowed. Attribute j has the law of a uniform number bent by a shape f_j. Take f₁ = (.5+.3cos θ, −.5+.3sin θ), f₂ = (.5−.3cos θ, −.5−.3sin θ), f₃ = (−1, 1.6), θ = 0°, 18°, …, 162°: ten populations. Checked over all 48 turns: each population alone is unambiguous (4.8 times more bend would be needed), and no two are joined by more than one admissible map. So a reader who knows P succeeds, and so does a two-surface reader. But neighbours are linked, and once round the loop attributes 1 and 2 have changed places. By Result 1.3 **no one-surface reader can be right on all ten.** This is the one-surface ceiling that the X16 draft conjectured. Its other conjecture (practice on many populations lowers the score on the practised one) follows only weakly: a reader perfect on any one of the ten alone must make errors on some of them once all ten are asked for.
Limits: I did not check whether X14's surfaces and populations contain such a loop. This concerns exact matching and rule transfer, not matching in a list (finding 2). The size of the loss is not shown; errors can be confined to one cut of the loop, so it may be small. With one shape parameter and two attributes it does not happen: sorting works (300 random controls).
*Replace the bold sentence of "Why this note" and the one after it by:* "In the ideal limit the conjecture is false when every composite of steps is itself one step (Result 2). It is true in general when bends are limited: there are families of lopsided populations, each unambiguous when known, on which a two-surface reader succeeds and no one-surface reader can always tell which attribute is which. Matching in a list of independent items is not affected if surfaces are known up to bends and the 48 symmetries."
*Replace the third bullet of "What this says" by:* "Varied practice can lower the ceiling of a one-surface reader for rule transfer, if the practised populations form a loop that exchanges two attributes by small steps. By how much is open. The X16 draft's worry stands in this form."
*Replace "The exception is real, but needs hidden symmetry." by:* "The exception needs hidden symmetry, and limited bends supply it for every independent population whenever small bends add up to any bend. It also needs a loop of populations in 𝒫."

**2. Note 1 uses "matching" in two senses.** Result 1 demands that *all* items be kept apart. The X14 note and the experiments ask for the partner in a list of independent items. Under Result 3 the first is impossible (Result 1.1), yet the note says matching has no ceiling. X14 section 3 says that matching survives symmetry, which contradicts Result 1.1 as worded.
- Even "either reader" in 1.1 fails for lists. Items on a circle, P uniform and known, two surfaces: x and x+α with α irrational. A one-surface description must satisfy d(x)=d(x+α), so it is constant up to probability zero. A two-surface reader accepts s−r ∈ {0, α, −α}, and independent items never fit: 100%.
- Result 3 assumes only that 𝒢 is *closed* under bends and turns. The set of all one-to-one maps is closed too, and there matching is hopeless (X14 section 2).
- *In Setting, rename the notion "exact matching" and add:* "List matching asks only that the partner be found among independently drawn items. For populations without atoms, a one-surface reader has no ceiling if at every P the closed chains form a finite group; a two-surface reader has none if at every P the maps σ′⁻¹σ (σ, σ′ admissible from P to the same P′) are countably many."
- *Replace the last sentence of Result 3 by:* "If 𝒢 is one surface composed with all bends and the 48 symmetries, a map in Γ that preserves P is fixed, up to probability zero, by its signed permutation. So there are at most 48, for dependent attributes too, and list matching has no ceiling below 100. For independent attributes exact matching is impossible, by Result 1."
- *First bullet of "What this says": add* "in a list, provided the surfaces are known up to bends and the 48 symmetries. For unfamiliar families that is an assumption."

**3. Note 2: "speed-up" holds for the typical number of tries, not for the total cost X8 and X17 charge.** E[log₂ T] is a geometric mean. The arithmetic mean can move far more or far less than I(S;K).
- More: one candidate has probability .999, the rest is spread over 10⁶. Knowing S is worth .031 bits, yet E[T] falls from 501 to 1.
- Less: I counted real tries in the note's worlds by ranking all N⁴ chains. With 20 mechanisms and 7 domains, links save 1.2 to 1.3 bits and 1.8 to 1.9 doublings of typical tries, but only .4 doublings (about a quarter) of total tries.
- The slack log₂(1+ln N) is 3.4 to 4.0 in these worlds, as large as the savings, so Result 1 alone does not turn "1 bit" into "half the search".
- *Heading:* "The saving in typical tries is bounded by information, up to log₂(1 + ln N)". *Add to Consequence:* "This compares best orders with and without K, in the geometric mean. Total tries follow another entropy (Arikan: Rényi order ½) and can change by much more or much less. X17 must count them." *Table head:* drop "(half the search)".
- *Proof, add:* candidates are not repeated and a random order is covered by conditioning on the learner's own random numbers. Ties do no harm. "No information, no help" is exact, against the best memoryless order.

**4. Note 2: "links are worth ≥ 1 bit (half the search) from" is neither of the two thresholds X17 needs.** It is a difference between two upper bounds. In bits, "contents" even looks worse than no memory (20 mechanisms: 17.83 and 17.62 at 3 and 7 domains against 17.29; 40 mechanisms: up to 30 domains). In tries it is better everywhere I looked (20 mechanisms: 14.8 to 15.0 against 15.85 at 3 domains), so that is an artifact of the code length.
*Replace the column by two, counted in tries against contents (20 to 80 worlds, so rough):*
|world|typical tries halved from|total tries halved from|
|---|---|---|
|10 mechanisms|3 domains or fewer|7 to 10|
|20 mechanisms|about 4|20 to 25|
|40 mechanisms|10 to 15|30 to 60|
|20, links nearly empty|about 250 (.6 doublings against re-dealt)|not by 250 (.6; .3 against re-dealt)|
- So "never" holds only for 1 bit within 1,000 domains. "Tens to hundreds, not seven" is right for total tries with 20 mechanisms or more; the note's own column (3 and 7) does not show it, and in the X8-like world about seven domains nearly suffice. The bits themselves are stable over three more seeds.
- X17 gate A ("links save less than 1 bit beyond contents") inherits this. *Replace by* ranks of the true solution in the learner's order, typical and total, against contents *and* against re-dealt links (by sampling where the candidates cannot all be listed).

**5. Note 2, optimal sets: information about the set is not what counts.** A is {1} or {1,2}, equally likely. Learning which is worth 1 bit about the optimal set and saves nothing: T = 1 either way. So "It needs only that past domains lower the uncertainty about which actions are optimal" is false. The correct analogue is short:
*Replacement:* "Let V(K) be the mean over K of the minimum over π of E[log₂ 1/π(A) | K]. Then V(K) − log₂(1 + ln N) ≤ E[log₂ T] for every order, and some order reaches E[log₂ T] ≤ V(K). Proof: give the candidate at place t the weight q(t) of Result 1; then π(A) ≥ q(T). For the second part draw from the best π; leaving out repeats only helps, and some fixed order is as good as the average. What past domains must do is lower V, that is, put more weight on the set." (Checked on 150 small cases over all orders.)

**6. Note 2, Result 3: conditions and shape.**
- H(S|θ) as a fixed floor needs the domains to be *identically* distributed given θ, not only independent. The rate needs a smooth, identifiable family with θ inside its range and a positive prior density, and k much larger than D. The step from the sum to "excess at domain k" is valid because the excess never rises in the identical case; say so. With D = 399 (20 mechanisms) the formula gives 9.6 bits at k = 30, more than the 7.7 bits there are. So it says nothing about the range X17 plans.
- "Fast at first" is false even in the smooth case. One draw per domain from 400 outcomes with unknown probabilities (uniform prior, D = 399): the exact excess is .61, .60, .57, .50 bits at k = 1, 10, 30, 100, nearly steady. Outside the smooth case it can be sudden: if each domain shows a random a and the parity of a with a hidden 20-bit θ, the excess stays near 1 bit to domain 15, then collapses (.61 at 20, .13 at 23). *Replace by:* "Once k is much larger than D, progress slows like 1/k and saturates. Before that it can be slow, steady or sudden." *Add a third reading of a flat curve:* "or too few domains have been seen".
- The excess is in bits of uncertainty, not tries; finding 3's slack applies.

**7. Replay of X8: numbers right, accounting not stated.** 1.28, 1.39 to 1.44, 30, and 25 or 26 all reproduce.
- Every failed search is charged 200,000, but plain search on T5 stopped by itself at about 163,800. With recorded evaluations the ratios are **1.47 instead of 1.56 to 1.63**, in line with X8's published 1.5 to 1.7. (Here plain search is charged at its own stopping point, and side by side still at 200,000 when both fail.)
- The 26th find is the wrong T7 rule (277 of 300 on audit). With audits required every arm keeps 25. `good` is defined in the script but never used. "Every memory arm" is not true: the script looks for `random`, the arm is called `L-random`. Its result is the same (1.28, 25).
- The held-out replay is left out: side by side 1.01 to 1.04 (1.06 to 1.09 recorded). For L-cooc it is *dearer* than memory alone (8.48 against 8.23 million). Families found, audits required: 10, 10 and 10 (no memory, L-cooc alone, side by side).
- T7 survives because twice 77,000 is below the budget. *Add:* "the factor of two needs twice the budget". *Replacement:* "The bill is 1.28 times the memoryless one instead of 1.39 to 1.44 if failures are charged at the full budget, and 1.47 instead of 1.56 to 1.63 in recorded evaluations. Memory alone kept 25 correct rules."

**8. Note 1, Result 3: hypotheses.** Continuous is not enough. If attribute 1 is uniform on [0,1]∪[2,3] and attribute 2 on [0,3], a map carrying 1 to 2 must be constant on [1,2]. So if bends must be strictly increasing on the whole range, the exchange is not admissible, and the gap tells the attributes apart. (If bends need only be one-to-one where items occur, the claim stands; say which.) *Replace* "independent with continuous distributions" *by* "independent, each with a continuous and strictly increasing distribution function on the attribute's whole range" (X16's beta laws satisfy this). Say "closed under composition on the item side". Proof: *add* "for a reversed rank use Q_j(1 − F_k(x_k)): a reflection, which is one of the 48, then an increasing change." The 48 are 24 turns and 24 reflections.

**9. Note 1, Result 1: say "if and only if" in 1 and 2.** Result 2 and the table's word "suffices" already use the converses. *Add:* "Converse of 2: if (g, g′, P) and (h, h′, P′) give the same two laws and g(x) = h(y), then y = σx, and σ′ = h′⁻¹g′ is admissible from P to P′ as well. So σ = σ′ and h′(y) = g′(x)."

**10. Note 1: small missing hypotheses.**
- Items of weight zero: X = {0,1,2}, P = (1,0,0), surfaces identity and swap(1,2). A non-identity map is admissible, yet matching is right up to probability zero. *Add:* "Maps are compared up to probability zero."
- A pair must be allowed to show the same surface twice. With two surfaces that differ by a swap of two equally likely items and only distinct pairs, the two-surface reader succeeds although 1.1 forbids it.
- Converse of 3 with uncountably many (g, P): *replace* "for any (g, P) with that law" *by* "for one chosen (g, P) per law". Then exceptions stay of probability zero. Γ is a group only if all surfaces have the same image. Otherwise use chains only. In bullet 2 of Result 2 *write* "every element of Γ has the form h⁻¹g".

**11. Note 2, smaller points.**
- Result 2's heading: "Memory never has to cost more than a factor of two *in tries*; building and reading the memory come on top."
- "Removes it and keeps everything else": re-dealt links still save up to .57 bits. My extra learner with only start frequencies added recovers most of that. Links against re-dealt: 3.4/4.2, 3.0/4.9, 1.9/4.9, .1/.4 bits. In a real learner false links can also do harm, so real minus re-dealt can overstate; keep an arm without links.
- "Bounded from below by the best predictor found" holds only if H(S) is known. A difference of two predictors can exceed the information if the baseline is poor, as in finding 4.
- A world A that shares only its *form* with B still shares information. "Better way of learning" is then knowledge of θ at a higher level, not a separate case.

**12. Note 1, what can be strengthened.** (a) Three items never separate the readers, whatever the positive weights: an admissible map keeps the list of weights, and I checked all 64,449 combinations. (b) Q2 can be answered for finite sets: optimal sets can be kept apart if and only if every closed chain preserves them; to *act* from the description, every single step must preserve them (30,000 cases, no exception). (c) The table needs `chains.py 150000`, not the default, and no output is committed.

## Credit
Nothing is claimed as new, which is fair. From memory, to be checked: *Note 1*: Result 1.3 is the standard fact that a groupoid whose closed loops are all the identity is trivial; maps carrying one prior to another are the "indeterminacies" of Xi and Bloem-Reddy (2022); Result 3 is the probability integral transform, as in nonlinear ICA (Hyvärinen and Pajunen 1999). *Note 2*: E[log T] ≤ H is Wyner (1972); (D/2)log n is Rissanen and Clarke–Barron (1990), not only Bialek and others; V(K) in finding 5 is of the graph-entropy type (Körner).

## What I ran, and what I could not check
My own brute force on Results 1 and 2: all 11,025 and 64,449 three-item cases, the same 150,000 four-item cases (1,895 and 139 reproduced), 20,000 with zero weights compared everywhere and 40,000 compared only where items occur, 15,000 with five items. No violation in the final runs. (A first run on zero weights showed 314 for Result 2, bullet 2: my check compared maps on items of weight zero.) `chains.py 150000`, `x17_cost.py` (output identical) and `replay_x8.py`, with variants. The loop, the real numbers of tries, three more seeds, exact checks for Results 1 to 3 of note 2.
Not checked: any cited paper (no network); joint measurability in Result 1.3; how large the loop effect is for trained networks or X14's populations; results/X16 (not opened).
