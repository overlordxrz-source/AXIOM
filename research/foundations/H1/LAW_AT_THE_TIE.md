# Does a yes-or-no law keep its word in close calls? (31 December 2026, 00:17)
**Status: derived by Claude on the second computer; formulas committed before the check was run; NOT REVIEWED.** Checks: [border.py](../../../experiments/TRYWORTH/border.py) ([log](../../../results/TRYWORTH/border.log): four lines missed) and [border2.py](../../../experiments/TRYWORTH/border2.py) ([log](../../../results/TRYWORTH/border2.log): the four explained by predictions that could fail, 31 December 2026, 00:19): one was a coarse grid, three are limits that are right but reached slowly.
Nearest tried: [WORTH_AT_THE_TIE](WORTH_AT_THE_TIE.md), different now: that note says *what* a relation must do at a near-tie to keep its worth; this one asks *which* relations do it, starting from how the difference between the ways is made. The guess to be tested, from CONTINUE_HERE: "a law that holds or does not hold may keep its word at a near-tie; a measured degree fades."
Parts known to me, not looked up: one-sided limits of densities on a level surface (coarea formula), Fisher information of a location family. No claim of novelty.

**Setting, as there.** Two ways, difference d between them (first way better if d > 0), density f of d with f(0) > 0, tries normal with variance s², one preset number n of tries. A relation answers r. Worth = how many more tries make up for not having it.

**The guess is wrong. What counts is not whether the relation is yes-or-no but where its border runs.**

**1. The criterion.** Describe a question by a point z with density ρ, and let d = D(z), smooth, with non-zero gradient on the *tie surface* T = {D = 0}. Let a yes-or-no law hold on a region Ω with a piecewise smooth border. Then, for d falling to 0 from above and from below,

> P(law | 0+) − P(law | 0−) = (1/f(0)) · ∫ over T of (1 just above T − 1 just below T) · ρ/|∇D| dS, and f(0) = ∫ over T of ρ/|∇D| dS.

At a point of T where the border of Ω does not run along T, the law says the same on both sides and adds nothing. So:
- **The border crosses T** (meets it only in a set of zero area): no jump. The law's word fades at the tie. Its worth is s²·J, a fixed number of tries, if P(law|d) is differentiable at 0 and strictly between 0 and 1 there.
- **The border runs along T on a piece of positive area:** there is a jump unless the pieces cancel. Then the worth is a fixed share. With a_r = P(r|0+), b_r = P(r|0−), A(t) = tΦ(t) + φ(t):

> worth/n → 1/Λ − 1, Λ = 2 ∫ Σ_r min(a_r A(t), b_r A(−t)) dt.

- Where part of the border runs along T and part crosses it, worth/n nears its limit only like 1/√n (example: .104, .074, .069, .0678 at n = 10³ to 10⁶, limit .0672).
- **They can cancel:** if the law sits above T on one half and below it on the other, its border *is* the tie surface everywhere and yet it is worth nothing in the limit, until one is also told on which half the question lies.
The same holds for relations with several answers, region by region, and for a measured quantity with an independent error (smooth in z): it has no border and hence no jump *at each point of T*; but see point 2.

**2. In plain words: trade-off or switch.**
- *Trade-off:* d = x + y, several influences add up. Any relation about x alone, yes-or-no or measured, fades: near a tie the unknown y has just cancelled x.
- *Switch:* d = x · w with w ≥ 0. The sign of x decides, w only says how much. If ties come from small w, the law "x > 0" is right at every tie. And here a *measured* x keeps its word too, even with an error, as long as x itself stays away from 0.

**3. In a trade-off a law beats a measurement of the same size.** Let y be normal with spread τ. A law that shifts d by +a or −a (equally often) is worth s²a²/τ⁴ tries in the limit. A normal quantity of spread a, known exactly, that shifts d by its value is worth s²a²/(τ²(a² + τ²)). The law is worth 1 + a²/τ² times as much. Both are fixed numbers.

**4. A worked family.** Three tables are multiplied, sizes p×q, q×t, t×u; (AB)C against A(BC). The difference of the costs divided by p·q·t·u is d = (1/q − 1/p) + (1/u − 1/t), the first cost minus the second: a trade-off. *(First version: 1/t − 1/u, a slip; the figures below do not change, all four being alike.)* Let the four reciprocals be independent and uniform on (0,1). Then x and y are triangular on (−1,1), f(0) = 2/3, and
|relation|kind|worth in the limit|
|---|---|---|
|is q below p? (sign of x)|yes-or-no|9/4 · s²|
|x exactly|measured|3 · s²|
|do both influences point the same way? (yes/no, not which)|yes-or-no|0 with one number for all; but if tries may follow it, the bill falls towards 1/√2 (29% saved), **very slowly**: 5% saved at stakes 10⁴, 22% at 10¹⁰, the gap shrinking like stakes^(−1/10)|
|both point the same way, and which; silent otherwise|a certain law, sometimes|√(8/π) · s · √n: grows|
Four relations from one problem, in three classes of worth. "Yes-or-no" does not tell the class.

**5. A sharp law, read with an error.** Let the law be the sign of d itself, read off d + error of spread σ. Against few tries (n far below (s/σ)²) it looks like a law that decides; in the limit it is worth (2/π)·s²/σ², and the reading itself s²/σ² at every n (for a flat f). An error that is *independent of how close the question is* (a misprint with chance ε) leaves the share: .96 extra tries per try for ε = .1, .12 for ε = .3.

**What it may say about VC (interpretation).** "Hidden structure decides which way is best" holds in close calls exactly where the structure's border is the border between the ways: where the choice hangs on a switch and not on a balance of several influences. Where influences add up, structure gives a head start and no more, however lawful it is. A test on real material should therefore first ask of a pair of ways: trade-off or switch?

**Limits.** Two ways, normal tries, one number for all except where said; T smooth, f(0) positive and finite. In a switch with x near 0 as often as w, f has a logarithmic peak at 0 and the criterion does not apply as it stands. Knowing a law is free here; finding it is not priced.
