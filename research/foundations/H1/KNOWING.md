# Which knowledge makes a question easy? A law of gaps (28 December 2026)
**Status.** Theorems 4, 5, 6 and the counts: [reviewed](../../reviews/REVIEW_KNOWING.md), **correct**. Struck through below: one sentence on size, and most of my reading for AXIOM, of which **point 2 is refuted**. Theorems 7 and 8 and the factor 4 were added after the review and are **not reviewed**.
**Question (owner, [28 December](../../directives/2026-12-28_VC_MATHEMATICS_OF_CONNECTING_QUESTIONS.md), 4 and 5, and the last line: the question, the knowledge around it, the least work):** can one foretell which knowledge will help with a question, without solving it?
**Nearest tried.** [F011](F011.md): with one-way rules ("if these facts, then that") *any* pattern of helpful sets can occur, so nothing can be foretold in general. [CLUES_TOGETHER](CLUES_TOGETHER.md): clues worthless alone, decisive together. [INTERACTING_QUESTIONS](INTERACTING_QUESTIONS.md): prices of groups of questions. New: the same question as F011 in the world of exact readings, where the answer turns out the other way.

**World** as in INTERACTING_QUESTIONS: unknown real numbers, a list of readings (weighted sums, price 1 each). One question q; m *facts* x₁…x_m, unknown numbers that may be known beforehand. They can be answers to *other questions*. q and the facts are independent. **h(K) = fewest readings from which q follows if the facts in K are known** (∞ if never). More facts never hurt.
A *pattern* is a family of sets of facts closed under adding facts. **A pattern has a map** if one can give every fact a vector and the question a vector so that K belongs to the pattern exactly when the question's vector is a weighted sum of the vectors of K. (In the literature: a port of a matroid with real vectors.)

## Theorem 4 (gap law)
Let F be a pattern without the empty set, s the number of its smallest sets.
**(a)** If F has a map, there is a world with h = 1 on F and h = ∞ everywhere else.
**(b)** If F has no map, then in *every* world with h ≤ a on F some set outside F has h ≤ min(s, m + 1)·a.
So: *if some knowledge makes a question cheap and all other knowledge leaves it more than m + 1 times dearer, then facts and *this* question have places in one space, and "helps" means "spans".*
*Proof.* (a) W₀ = all combinations of q and facts whose vectors add up to zero. For each smallest set K of F it holds one of the form q − Σ c_i x_i, i in K; take these as the readings. K answers q with one. If a set K' outside F answered q, q would be an element of W₀ plus facts of K', so the question's vector would be a sum of vectors of K'.
(b) For each smallest set K the best plan contains a combination q + u_K, with u_K made of facts of K. All these lie in the space spanned by q and the facts, so at most d = min(s, m + 1) of them span the rest, and d·a readings give the whole span W₀. Let G = sets K for which q lies in W₀ plus facts of K. G has a map (divide by W₀), contains F, and costs at most d·a everywhere. F has no map, so G is larger. ∎
**The factor.** m + 1 is never reached: m has a short proof (review). The reviewer also claims **4, whatever the number of facts**, and that 4 is needed (6 facts); [proof](../../../results/INTERACT/review_knowing/factor4_proof.txt), resting on theorems of Seymour, Tutte and Lehman from memory, not reviewed yet.
**A smallest pattern without a map:** four facts, helpful pairs 12, 23, 34. If each makes q cheap (a), then 13 or 24 costs at most 2a, or 14 at most 3a. Three observed links force a fourth (which one stays open). The 3 is reached (q + x₁ + x₂, q + x₂ + x₃, q + x₃ + x₄: only 14 gets through, with 3).

## Theorem 5 (the worth of knowledge has a short description)
In every world (q not known from facts alone) there are nested patterns G₀, G₁, … *with maps* such that h'(K) = (m + 1)^(j+1), j = the first with K in G_j, satisfies **h ≤ h' < (m + 1)²·h**, and h' = ∞ exactly where h = ∞. If H is the largest finite price, about log H / log(m + 1) + 2 maps are enough.
*Proof.* Use (b) with a = (m + 1)^j: sets of price ≤ a lie in G_j, and G_j costs at most (m + 1)·a. ∎
**What it means.** The number of patterns with a map is at most 2^(c·m³) (they are fixed by which determinants of the vectors vanish; for n = m + 1 ≥ 12 things [Nelson](https://arxiv.org/abs/1605.04288) gives n³/4 in the exponent; read as a summary). *All* patterns: at least 2^C(m, m/2). For 20 facts: at most about 2,300 bits against at least 184,756. ~~So up to a factor (m + 1)² the worth of all 2^m sets of facts, in any such world however large, fits into a few times m³ bits.~~ Each map fits into c·m³ bits; the prices at which one map gives way to the next come on top. (Sharper, by the reviewer: factor m + 1, and at most m + 1 different maps whatever the prices; no chain of maps does better than m − 1 for even m.)

## Can the links be foretold from examples?
If the gap is large, then by the standard counting bound about (c·m³ + log 1/δ)/ε examples "this set helped, that one did not" are enough to foretell new sets from the same source, with share ε of errors and probability 1 − δ, by *any* map that fits the examples, if the examples are drawn independently. ~~**No answer of the question is used.**~~ But each example "this set helped" costs somebody a solution of the question with that knowledge; so this foretells *further* helpers from earlier ones, not the first. With one-way rules as many examples as C(m, m/2) can be needed (all sets of the middle size can be sorted at will). Three limits:
- *Finding* a map that fits may be very much work; not counted, not solved.
- *Every* helpful set exactly: still hopeless in the worst case (q and facts in general position, except that one set of the middle size misses q: only trying that very set shows it).
- *Small numbers of facts gain next to nothing:* with 5 facts and 16 of 31 sets shown, "more never hurts" alone forces .58 of the others, the law .63. The two bounds part only from about 12 facts on.

## The law of two helpers
**Theorem 6.** Let A and B be two smallest sets of price ≤ a that share facts. Then (1) for some shared fact i, A and B together *without* i also help, for ≤ 2a; or (2) the facts not shared are tied: each follows from the others of them for ≤ 2a.
*Proof.* The plans give q + u_A and q + u_B, every fact of A (of B) with a weight that is not 0. If some shared i has different weights, eliminate it: q remains. If all weights agree, the difference speaks only of facts not shared, each with a weight not 0. ∎

## Checks ([program](../../../experiments/interact/knowing.py), [second](../../../experiments/interact/knowing_more.py); [4 facts](../../../results/INTERACT/knowing4.txt), [5](../../../results/INTERACT/knowing5.txt), [more](../../../results/INTERACT/knowing_more.txt))
- Patterns with a map: 4 of 4 (2 facts), 18 of 18 (3), **126 of 166** (4), **1,630 of 7,579** (5; 22%, forecast below 25% at .8). Two ways, matroid rules and vectors by lot, agree.
- (a): the worlds for all 126 patterns have exactly the claimed prices.
- (b): 3,000 worlds by lot, 311 price levels without a map, no violation; most levels (6,041 of 6,352) have a map anyway. Control: price 1 on 12, 23, 34 and 4 elsewhere is refused, 3 is not.
- Theorem 5: 300 worlds, 4,800 sets, no violation. Theorem 6: 1,067 pairs, 1,018 by (1), 49 by (2), none by neither.

## Theorem 7 (one map for all questions; added while the review ran)
Now n things, each a question or a fact as one likes, one number each, independent. f(A | K) = fewest readings that answer all questions in A when the things in K are known. A *relation* is a weighted sum of the n things alone (such as "q₁ minus q₂"). **R_a = the space spanned by all relations that some a readings give.** Then for every A, every K and every a:
**f(A | K) ≤ a ⟹ A follows from R_a and K ⟹ f(A | K) ≤ dim(R_a)·a ≤ n·a.**
*Proof.* First arrow: the plan's readings together with K give q; the part of that sum made of readings is a relation, and lies in R_a. Second: R_a has a basis of relations of price ≤ a each; buy it. ∎
So for *all* questions, groups and states of knowledge at once, up to the factor n, the only thing about the world that matters is **which relations between the questions are cheap**: a growing chain of spaces R₁ ⊂ R_n ⊂ R_{n²} …, each of at most n dimensions. Theorems 4(b) and 5 are the case of one question.
- The factor is needed up to 1 or 2: q + x₁ + x₂, q + x₂ + x₃, … along m facts (m even), ends known: every relation costs 1, q costs m − 1.
- The prices of the questions taken singly do not show the chain, nor do the prices of all pairs: in 800 worlds by lot (4 things) 59 of 411 groups with the same single and pair prices held worlds that differ once something is known.
- *Checked:* 257,075 cases (A, K, a), no violation ([program](../../../experiments/interact/onemap.py), [log](../../../results/INTERACT/onemap.txt)).

## Theorem 8 (big facts escape the law)
Let fact i consist of b_i numbers, B = Σ b_i. **(a)** If b_i is at least the number of smallest sets that contain i, *every* pattern has a world with price 1 on it and ∞ elsewhere. **(b)** Theorems 4 to 7 hold with B in place of m, each fact having a *space* of at most b_i dimensions instead of one vector.
*Proof.* (a) For each smallest set K one reading q + Σ x_{i,K}, with a number of its own from every fact i in K. If K' is outside F, each reading contains a number that is neither known nor in any other reading; so none is of use. (b) The proofs never use that a fact is one number. ∎ Checked for all 184 patterns over 3 and 4 facts; control: with one number per fact none of the 40 patterns without a map works ([log](../../../results/INTERACT/bundles.txt)).
**So the size of the facts decides.** About B³ bits describe the worth of knowledge up to the factor B; arbitrary patterns over m facts need facts so big that B³ is of the order of C(m, m/2).

## What I first read out of it (withdrawn after the review)
1. ~~**HRLR.** The owner's "second space, in which things are linked by how they are built" is not only a picture: in this world it *must* exist as soon as help is all or nothing (gap above m + 1), whatever the readings are about, and its size depends on the number of facts, not of the world. That the world is linear makes a linear space unsurprising; what is not put in is that a gap in *price* alone forces it, and forces it small.~~
2. ~~**Where it fails.** With one-way rules no such space need exist. The dividing line is whether knowledge can be *added and subtracted* (what follows from two helpers can be played off against each other) or only *chained*. So "are there hidden links that can be foretold?" has no single answer; it depends on how facts combine in a field. A test on natural material should ask that first.~~
3. ~~**VC.** "Which way is best" for q, given what is known, is decided up to a factor (m + 1)² by a chain of few maps. Two questions from different fields with the same maps have the same prices up to that factor, for every state of knowledge.~~

## What it says for AXIOM (after the review; not reviewed itself)
1. **HRLR.** That a linear world gives a linear "space of help" is nearly trivial. What is added: clear-cut help in *price* is enough to force it, and Theorem 7 names what it consists of: the cheap relations between the questions. It is no evidence that such a space exists for natural topics.
2. **Where it fails.** ~~The dividing line is adding against chaining.~~ Facts that are *single numbers* obey the law; facts that are bundles escape it even in a linear world (Theorem 8; found by the reviewer too). Natural "facts" are mostly bundles. Whether subtracting matters as well is open.
3. **VC.** Which *relations between questions* are cheap decides how dear every question is in every state of knowledge, up to the number of questions; the prices of the single questions do not. That fixes "how dear", not "which way is best", and the maps here are built from the plans: finding them beforehand is the open problem (hard in general, Theorem 3).
**Limits.** Exact weighted sums, equal prices, list known, thinking not counted. The theory of patterns with maps is old (ports: Lehman, Seymour; the same objects are the "ideal" schemes for sharing a secret among people: Brickell and Davenport; from memory, not read), and there a price gap is known too. Novelty not claimed, not searched beyond one query.
