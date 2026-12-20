# What can be known about an unfamiliar representation without being told? (X12 identifiability note)

Status: elementary proofs, written for X12 (2026-12-19). Independently reviewed before registration ([review](../reviews/REVIEW_X12_PREREG.md)): Results 1 and 2 hold; three repairs, marked below. The ideas are standard (measure-preserving
rearrangements; see "Known work"). No novelty is claimed.

## Setting
A hidden item is x, drawn from a population P on a cube in R^3. A surface shows it as r = g(x), with g one-to-one. A rule is a key κ: of two
items, the one with the smaller κ(x) goes first. The system knows P and κ. It sees any number of unlabelled readings from the new surface
and must say which of two readings goes first. An **interpretation** is a guess at g, that is, at which item each reading stands for.

## Result 1. With no assumption about surfaces, opposite answers always fit equally well
**Statement.** Let P have a density and let κ have a continuous distribution under P, with P conditioned on κ having no atoms. Then for every
surface g there is another one-to-one surface g' (defined up to probability zero) such that
1. readings from g and from g' have exactly the same distribution, and
2. on almost every question, the correct answer under g' is the opposite of the correct answer under g.

So any method, with any computing power and any amount of unlabelled data, has accuracies under g and g' that sum to exactly 1.

**Proof.** Let F be the distribution function of κ(x) and U = F(κ(x)), which is uniform on (0,1). Because P conditioned on U has no atoms, there is a
one-to-one measurable change of variables x ↔ (U, S), with S uniform and independent of U (Rokhlin. Concretely: map R^3 one-to-one and measurably onto an interval, and let S be the distribution function of that single number given U. It is continuous because there are no atoms, and one-to-one outside probability zero.
*Repaired 2026-12-19:* an earlier version took the coordinates one after another, which fails when U fixes a coordinate, for example for κ(x) = x₁). Put τ(U, S) = (1 − U, S). Then τ is one-to-one, preserves P, and U(τ(x)) = 1 − U(x), so τ reverses the order of κ
for almost every pair. Let g' = g∘τ⁻¹. If x has distribution P, so has x' = τ(x), and g'(x') = g(x). The same reading r stands for x under g and for τ(x)
under g'. Distributions of readings agree, and every comparison is reversed. A method sees only readings, so it gives the same (possibly random)
answer in both cases and is right in exactly one. ∎

*Scope:* g' is only shown to be one-to-one and measurable. It is not claimed to be smooth or natural-looking. That is the point: only a preference for
natural-looking surfaces can tell them apart.

**A few examples do not remove this by themselves.** Given k correspondence examples (x_i, g(x_i)), or k answered comparisons, change τ at
finitely many points only: let it fix each x_i and each τ(x_i). Since τ undoes itself, nothing else is affected. τ stays one-to-one and is altered on a set of probability zero, so g' still agrees with every example and still reverses almost every new question.
*Made exact 2026-12-19:* this g' depends on the examples. For every set of examples some reversed surface still fits. It is not one rival fixed in advance: a random example would tell a fixed pair g, g' apart almost surely.

**Several rules at once** *(added 2026-12-19, not reviewed)*. The rival above reverses one given rule. It need not reverse ten rules together. A weaker statement still holds for an average over any list of rules.
Write x as a number in (0,1) that is uniform under P. Cut (0,1) into n equal cells. Let τ shuffle the cells at random and, inside each cell, shift by an independent random amount (wrapping round). Every such τ is one-to-one and preserves P, so
all the surfaces g∘τ⁻¹ give the same distribution of readings. For two items in different cells, the pair (τ(x), τ(y)) has the same distribution as (τ(y), τ(x)). So averaged over τ each rule is answered correctly exactly half the time on such pairs, whatever the method says.
Two items share a cell with probability 1/n. So the average accuracy over these surfaces is at most 1/2 + 1/(2n), for every rule and so for any average over rules. With n as large as we like: no method has a guaranteed average accuracy above 1/2 over all one-to-one surfaces.

**Exactly what is ruled out.** No method can be better than chance on *both* g and g'. So no method has a guaranteed accuracy above 1/2 over all one-to-one surfaces. This is a proof, under the stated assumptions.
**What is not ruled out.** A method may be nearly perfect on the surfaces that actually occur, if its preferences match them. Whether g' ever occurs, or looks natural, is not settled by the proof.
More information (an answer, a correspondence, a smoothness assumption, control over which items are shown) changes the setting, and the limit then has to be worked out again.

**What this means.** Success without examples is never "reading the truth off the data". It always uses an assumption that some surfaces are more
natural than others (smooth, simple, or like the ones met before). A learned prior over surfaces is exactly what training on many
representations could supply. So it is meaningful to ask whether training supplies a useful one, and it cannot be useful for every possible surface.

## Result 2. Exact limits when the surface is known up to a symmetry
Now let the surface be known except for an unknown h among the 48 symmetries of the cube (swap the attributes, reverse some of them), all equally likely.
This is the most generous version: the system can decode everything except which attribute is which and which way each one runs.

**Statement.** If P does not change under the 48 symmetries, unlabelled readings carry no information about h. The best accuracy on a question is
max(p, 1 − p), where p is the share of the 48 interpretations whose answer is "first". No method that gets only unlabelled readings can exceed the average of this.

**Proof.** Readings are g(h(x)), and h(x) has distribution P for every h, so the likelihood of all unlabelled data is the same for all 48. The posterior over
h stays uniform, and a known probability p for a yes/no question gives at best max(p, 1 − p). ∎

*The limit also binds methods that do not know g*, because knowing g only adds information. In the experiment h is drawn uniformly for every
surface, so the condition holds by construction and not by assumption.

**If P is lopsided**, the 48 interpretations predict different populations, so enough unlabelled readings single out h. What remains is
Result 1: the method still needs a good enough prior to undo g.

Both cases are computed in [ceiling.py](../../experiments/x12/ceiling.py), [output](../../results/X12/ceiling.txt).

## How X12 uses this
- **Symmetric population:** a limit no valid method can beat without examples. A score above it means the experiment leaks the answer.
- **Lopsided population:** discovery is possible in principle for a method with the right prior. This is where the main claim is tested.
- Failure in the symmetric world is not a fault of any learner. Failure in the lopsided world means the learner lacks the prior. It does not mean the data lack the information, *given* the surface up to a symmetry.

## Known work
- Two paired views identify a shared hidden variable up to an invertible map, where one view alone does not:
  [Gresele et al. 2019](https://arxiv.org/abs/1905.06642); [more views, partly observed](https://arxiv.org/abs/2311.04056). Both are about the views trained on, not a new view.
- Matching two unpaired populations is ambiguous because of distribution-preserving maps, and matching several sub-populations can remove the ambiguity:
  [Shrestha and Fu 2024](https://arxiv.org/abs/2401.09671).
- Learning to align a new modality quickly from paired data: [Liang et al. 2020](https://arxiv.org/abs/2012.02813).
- Generalising in context instead of memorising can need very many training tasks: [Nguyen and Reddy](https://arxiv.org/abs/2412.00104).
- Not found in a short search: a test of whether practice with correspondences improves finding them, without any, for a new kind of surface. Novelty unconfirmed.
- Read as abstracts and search summaries only, not full papers.
