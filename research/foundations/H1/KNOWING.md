# Which knowledge makes a question easy? A law of gaps (28 December 2026; draft, NOT REVIEWED)
**Question (owner, [28 December](../../directives/2026-12-28_VC_MATHEMATICS_OF_CONNECTING_QUESTIONS.md), 4 and 5, and the last line: the question, the knowledge around it, the least work):** can one foretell which knowledge will help with a question, without solving it?
**Nearest tried.** [F011](F011.md): with one-way rules ("if these facts, then that") *any* pattern of helpful sets can occur, so nothing can be foretold in general. [CLUES_TOGETHER](CLUES_TOGETHER.md): clues worthless alone, decisive together. [INTERACTING_QUESTIONS](INTERACTING_QUESTIONS.md): prices of groups of questions. New: the same question as F011 in the world of exact readings, where the answer turns out the other way.

**World** as in INTERACTING_QUESTIONS: unknown real numbers, a list of readings (weighted sums, price 1 each). One question q; m *facts* x₁…x_m, unknown numbers that may be known beforehand. They can be answers to *other questions*. q and the facts are independent. **h(K) = fewest readings from which q follows if the facts in K are known** (∞ if never). More facts never hurt.
A *pattern* is a family of sets of facts closed under adding facts. **A pattern has a map** if one can give every fact a vector and the question a vector so that K belongs to the pattern exactly when the question's vector is a weighted sum of the vectors of K. (In the literature: a port of a matroid with real vectors.)

## Theorem 4 (gap law)
Let F be a pattern without the empty set, s the number of its smallest sets.
**(a)** If F has a map, there is a world with h = 1 on F and h = ∞ everywhere else.
**(b)** If F has no map, then in *every* world with h ≤ a on F some set outside F has h ≤ min(s, m + 1)·a.
So: *if some knowledge makes a question cheap and all other knowledge leaves it more than m + 1 times dearer, then facts and question have places in a common space of at most m dimensions, and "helps" means "spans".*
*Proof.* (a) W₀ = all combinations of q and facts whose vectors add up to zero. For each smallest set K of F it holds one of the form q − Σ c_i x_i, i in K; take these as the readings. K answers q with one. If a set K' outside F answered q, q would be an element of W₀ plus facts of K', so the question's vector would be a sum of vectors of K'.
(b) For each smallest set K the best plan contains a combination q + u_K, with u_K made of facts of K. All these lie in the space spanned by q and the facts, so at most d = min(s, m + 1) of them span the rest, and d·a readings give the whole span W₀. Let G = sets K for which q lies in W₀ plus facts of K. G has a map (divide by W₀), contains F, and costs at most d·a everywhere. F has no map, so G is larger. ∎
**Smallest pattern without a map:** four facts, helpful pairs 12, 23, 34. If each makes q cheap (a), then 13 or 24 costs at most 2a, or 14 at most 3a. Three observed links force a fourth. The 3 is reached (q + x₁ + x₂, q + x₂ + x₃, q + x₃ + x₄: only 14 gets through, with 3).

## Theorem 5 (the worth of knowledge has a short description)
In every world (q not known from facts alone) there are nested patterns G₀, G₁, … *with maps* such that h'(K) = (m + 1)^(j+1), j = the first with K in G_j, satisfies **h ≤ h' < (m + 1)²·h**, and h' = ∞ exactly where h = ∞. If H is the largest finite price, about log H / log(m + 1) + 2 maps are enough.
*Proof.* Use (b) with a = (m + 1)^j: sets of price ≤ a lie in G_j, and G_j costs at most (m + 1)·a. ∎
**What it means.** The number of patterns with a map is at most 2^(c·m³) (they are fixed by which determinants of the vectors vanish; for n = m + 1 ≥ 12 things [Nelson](https://arxiv.org/abs/1605.04288) gives n³/4 in the exponent; read as a summary). *All* patterns: at least 2^C(m, m/2). For 20 facts: at most about 2,300 bits against at least 184,756. So up to a factor (m + 1)² the worth of all 2^m sets of facts, in any such world however large, fits into a few times m³ bits.

## Can the links be foretold from examples?
If the gap is large, then by the standard counting bound about (c·m³ + log 1/δ)/ε examples "this set helped, that one did not" are enough to foretell new sets from the same source, with share ε of errors, by *any* map that fits the examples. **No answer of the question is used.** With one-way rules as many examples as C(m, m/2) can be needed (all sets of the middle size can be sorted at will). Three limits:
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

## What it says for AXIOM (mine, open to attack)
1. **HRLR.** The owner's "second space, in which things are linked by how they are built" is not only a picture: in this world it *must* exist as soon as help is all or nothing (gap above m + 1), whatever the readings are about, and its size depends on the number of facts, not of the world. That the world is linear makes a linear space unsurprising; what is not put in is that a gap in *price* alone forces it, and forces it small.
2. **Where it fails.** With one-way rules no such space need exist. The dividing line is whether knowledge can be *added and subtracted* (what follows from two helpers can be played off against each other) or only *chained*. So "are there hidden links that can be foretold?" has no single answer; it depends on how facts combine in a field. A test on natural material should ask that first.
3. **VC.** "Which way is best" for q, given what is known, is decided up to a factor (m + 1)² by a chain of few maps. Two questions from different fields with the same maps have the same prices up to that factor, for every state of knowledge.
**Limits.** Exact weighted sums, equal prices, list known, thinking not counted. The factor m + 1 is an upper bound; how small it can be is open. The theory of patterns with maps is old (ports: Lehman, Seymour; the same objects are the "ideal" schemes for sharing a secret among people: Brickell and Davenport; from memory, not read), and there a price gap is known too. Novelty not claimed, not searched beyond one query.
