# What can be known about two unfamiliar representations of the same items? (X14 identifiability note)
Status: elementary arguments, written for X14 on 2026-12-20, **not yet independently reviewed**. Continues [the X12 note](X12_IDENTIFIABILITY.md), which is unchanged. No novelty claimed.

## Setting
A hidden item x is drawn from a population P on a cube in R³. Two surfaces show it as r = g(x) and s = g'(x), both one-to-one. A method gets unlabelled readings from each surface, **taken from different items** (independent pools), and no correspondence. Nobody tells it P, x or any reference surface.
- **Matching:** given one reading r and a list of readings s₁…s_n, which shows the same item?
- **Rule transfer:** given answered comparisons on the first surface ("which of these two goes first?") under an unknown rule, answer new comparisons on the second.

## 1. The frame cancels
Replace x by σ(x) on both surfaces, for any one-to-one σ: the surfaces become g∘σ⁻¹ and g'∘σ⁻¹ with items σ(x). Every reading, every true match and every true answer stays the same. So neither task needs the attributes, their order or their direction. **Only the relation g'∘g⁻¹ matters.** This is why the reference surface can be removed from training *and* from the test.

## 2. With no assumption, matching is hopeless
**Claim.** For every pair (g, g') and every n there is a family of surfaces g'_τ whose unlabelled readings are distributed exactly as those of g', and on which the percentile of the true partner, averaged over the family, is at most 50 + 100/(2n) for any method that scores each reading separately.
**Argument.** As in the X12 note, write x as one number, uniform under P; cut (0,1) into n cells; let τ shuffle the cells at random and shift inside each cell. τ is one-to-one and preserves P. Let g'_τ show item x as g'(τ(x)). Its readings have the same distribution, and pools drawn independently of the test items carry no information on τ. For two items x, y in different cells, (τ(x), τ(y)) and (τ(y), τ(x)) have the same distribution. So a score that compares r = g(x) with g'(τ(x)) and with g'(τ(y)) favours the true partner exactly half the time. Two items share a cell with probability 1/n. ∎
- So success always rests on a preference for some **relations** between surfaces (natural, smooth, like those practised). Training may supply one.
- **This gives an exact check for leaks in matching:** pair a surface with a scrambled twin of another. Any honest method averages 50 there, whatever it has learned.

## 3. Symmetric populations: matching survives, rule transfer does not
Let the surfaces be known except for an unknown relative symmetry h, one of the 48 of the cube, and let P be unchanged by them.
- **Matching can still succeed.** Some features do not change under any of the 48, for example the sorted distances of the three attributes from the centre. They already single out the item, up to probability zero. So a good matching score in the symmetric world is **not** a leak, and X12's check (subtract the average over the 48) must not be applied to matching against a list of shown items.
- **Rule transfer is limited.** The 48 relative symmetries stay equally likely, so no method can beat max(p, 1 − p) per question, p being the share of the 48 under which the first item wins. Accuracy minus its average over the 48 has mean exactly 0 without a leak.
- **Matching is therefore the weaker claim.** It can be reached by features that say nothing about which attribute is which. X14 must show rule transfer as well.

## 4. Lopsided populations
If no symmetry keeps P, the two pools single out the relative symmetry, given the surfaces up to it. Knowing P is not needed: the pools can be compared with each other. Section 2 still applies, so a prior is still needed.

## 5. Showing the same set of items on both sides gives information away
If the method sees the *complete* list of the same n items on both surfaces and may match them jointly, the finite set itself is a clue: 64 random points have no symmetry even when P does. Section 3's limit then fails. So in the scored test each reading is described on its own, with context from independent pools. Joint matching of the full set is a separate, labelled measure for every system.

## 6. What chains of correspondences determine
Surfaces are nodes; an edge means that paired items were shown in training. Let each surface have its own unknown relation to the items.
- Along a path A–B–C, pairs fix the relation A→B and B→C, so also A→C. Going round a closed loop must give the identity.
- **Between parts of the graph that are not connected, the pairs say nothing.** Scramble all surfaces of one part by the same τ: every training pair is unchanged.
- **Agreement round loops is not correctness.** Matchings that are all off in the same way agree perfectly. Composition must be scored against the truth.
- **Chaining is automatic in a shared description space.** If A and B, and B and C, get equal descriptions, so do A and C. A network of this kind needs no reasoning step to compose. What can fail is that descriptions agree only roughly, that errors add up, or that two unconnected parts settle into different spaces.
- **A good score on a never-paired A and C does not show composition.** A network with a good prior matches them anyway, as X12 found for unfamiliar kinds.

**A test that separates them.** Let τ be a fixed symmetry in the quantiles of P (it keeps P exactly, also when P is lopsided). Divide the kinds into two halves. For a training item x, surfaces of the second half show τ(x) instead of x.
- Inside each half nothing can be noticed: all pairs agree, and every surface shows population P.
- Pairs **across** the halves follow τ, which no prior can guess: it is drawn at random.
- If only some kinds are bridged, then for a never-bridged pair the natural prior predicts partner x, and composition predicts partner τ(x). **The two predictions are opposite and both partners can be put in the list.**
- Without any bridge, nothing in the data mentions τ, and no method can prefer τ's partner.

## Known work
Found by short searches on 2026-12-20, read as search summaries only:
- Pairs of modalities never trained together do align when both are tied to a third: [OneProt](https://arxiv.org/abs/2411.04863) (above chance, weaker than trained pairs), [EmergentBridge](https://arxiv.org/abs/2604.11043) (alignment with the anchor does not ensure alignment of the rest), [Che and Eysenbach](https://arxiv.org/abs/2501.11326) (conditions under which it is justified).
- Zero-shot translation between languages never paired is reported to lag behind going through a middle language by 2 to 10 BLEU points (search summary; which of the papers found says this is still to be confirmed, perhaps [this one](https://arxiv.org/abs/1903.07091)); training for [agreement](https://arxiv.org/abs/1904.02338) helps.
- Matching vision and language with no pairs at all, by Gromov-Wasserstein and quadratic assignment: [Schnaus and others](https://arxiv.org/abs/2503.24129).
- So composition through a shared space is expected, imperfect, and not new. Not found: the twist test above, and matching of two families both absent from training. Novelty unconfirmed.
