# Which relations keep their worth? What counts is the near-tie (30 December 2026, 21:56)
**Status: derived by Claude, checked by exact integrals ([program](../../../experiments/TRYWORTH/tie.py), [log](../../../results/TRYWORTH/tie.log)). NOT REVIEWED.** Nearest tried: [WORTH_IN_TRIES](WORTH_IN_TRIES.md), different now: the difference between the ways varies from question to question and can be as small as you like, the relation may have any form, and there may be more than two ways. That note left the last point open. Parts known to me from memory, not looked up: the margin condition of Tsybakov in classification, expected losses that fall like 1/n through near-ties, the Fisher information as second-order gain. No claim of novelty.

**Setting.** Two ways; the difference d between them varies over the questions with a smooth density f, f(0) > 0. A try gives d plus noise of variance s²; the n tries are fixed in advance. The loss is |d| when the worse way is taken. The relation is anything known about the question, with chances p(r|d). *Worth at n* = how many more tries make up for not having it.

**1. Only near-ties count.** With n tries, only questions with |d| about s/√n or less are still decided wrongly, and the expected loss is f(0) s²/(2n) to first order. So what a relation says about clear cases loses its worth, however much it explains.

**2. The law.** Let the relation name the better way, right with chance (1 + g(|d|))/2, where g(x) behaves like c·(x/D)^k near a tie. The worth at n tends to

> **(E|Z|^(1+k))² · c² · (s/D)^(2k) · n^(1-k)**, Z standard normal, for 0 < k ≤ 1 (k = 1: a constant); for k > 1 it goes to 0.

|how the relation behaves at a near-tie|worth|
|---|---|
|still right with chance q above one half (k = 0)|**a fixed share** of all tries, at every precision: 2.6% for q = .6, 12% for .7, 96% for .9|
|reliability fades in proportion to the difference (k = 1)|**a fixed number** of tries, s² times the relation's Fisher information about d at d = 0|
|fades slower (k between)|grows like n^(1-k)|
|fades faster, or tells only *how much* is at stake and not *who leads*|**nothing** in the end|

*Derivation.* Put d = √v·u, v = s²/n. For each answer r of the relation the best rule switches at one point; the loss is v·∫ min(A_r, B_r), with A_r and B_r the weights of the two mistakes. Terms linear in p(r|d) add up over r to the loss without the relation. The first term that stays comes from the shifted switching point and is quadratic: a relative gain of (E|Z|^(1+k))²·c²·(v/D²)^k. A loss lower by that share is worth that share of n. For k = 0 the integral is done exactly: worth/n = 1/(2K(q)) - 1, K(q) = 2∫ min(q·a(t), (1-q)·a(-t)) dt, a(t) = tΦ(t) + φ(t). For a smooth p(r|d) of any form the same step gives s²·J(0).

**3. When it pays.** Let a try cost c and buy the best number of tries for stakes w. The least total bill (tries and losses) is 2√(w·c·f(0)s²/2). A relation of the fixed-number kind lowers it by the price of that number, whatever the stakes. One of the fixed-share kind lowers it by a share, at any stakes: 5% for q = .7, 29% for q = .9. **So above some stakes only a relation that still knows the winner at a near-tie pays back a price that grows with the stakes.**

**4. More than two ways, everything normal.** One try tests every way, noise covariance S; the relation adds information R (a matrix). (a) At every n and for every loss, the worth lies between the smallest and the largest ratio of R to the information of one try. (b) For the expected loss it tends to

> **Σ t_ij · e_ij'S R S e_ij / Σ t_ij · e_ij'S e_ij**, e_ij = way i minus way j, t_ij = density of questions in which i and j tie *and both beat all others*.

Proof of (b): the expected best guess changes by ½ Σ t_ij·(change in the variance of the difference i-j), an identity for normal vectors; expand that variance in 1/n. Example in the log: a relation that explains 97% of all variation, but about a way that never leads, is worth .02 tries. One that explains .06%, about the two leaders, is worth 1.

**What it says about VC (an interpretation, not a result).** "Structure decides which way is best" can mean two things. If structure tells *how far* the ways lie apart, it is a head start and trying overtakes it. If it settles *which side* a question is on, also when the two sides are nearly equal, it saves a share of all work for ever. Only the second deserves the word *decides*. A test of VC should therefore look at the near-ties and not at the average gain. TABLES1 looked at the average.

**Limits.** Tries fixed in advance and the same for every question; a solver that spreads tries over many questions can also use a relation about the size of d. f must be positive and smooth at 0: if near-ties do not occur, the two-state rule of WORTH_IN_TRIES applies. Point 4 needs normal errors. Rehearsals with a lasting error are not treated here.
