# Learning what to ask: three abilities, and whether they can carry HRLR
*24 December 2026. Asked for by the owner ([message](../directives/2026-12-24_LEARNING_WHAT_TO_ASK.md)). Definitions, elementary arguments and one proposed count. Nothing counted, registered or built. Status: with a reviewer, before any count.*

**Not new here.** The idea is the owner's parked [C001](../candidates/C001_question_discovery.md) (16 December). A near copy of ability 3, "Names and steps, gate 2", was [withdrawn](../assessments/2026-12-22_REASSESSMENT.md) on 22 December: a general rule for choosing questions was within 1% of the best possible. Its [reviewer's](../reviews/REVIEW_REASSESSMENT_2026-12-22.md) conditions hold here: domains share a *relation*, not only counts; an arm with counts only; an arm that asks optimally; a gap of at least 40% between those two *before* anything is trained; calculation charged.
**In print** (search summaries only): reusing separating questions from earlier systems is known in automata learning ([product lines](https://arxiv.org/abs/2207.04823)), as is a trained network that chooses questions (Huang and others, ICLR 2022). No novelty is claimed for ability 1, nor for 2 within one domain.

## 1. Definitions
A **question** is a cheap test on the object at hand; it has a price and an answer. A **builder** is a rule that makes questions out of smaller parts.
If questions are "any input one could type", all of them are available from the start and ability 2 is empty. So *available* must mean *within the budget*.

|ability|holds only if|taking away|bears on capability|
|---|---|---|---|
|**1. Select**|the useful question is in the store, or one word-edit from it|the store|2|
|**2. Construct**|(a) not in the store, nor one word-edit away; (b) the frozen blind generator would hardly draw it within the budget; (c) its answer does not follow from the answers so far; (d) without it the success is gone|the question|3, **only if the system formed the builder itself**|
|**3. Learn to construct**|store wiped, only the builder kept: in a new domain it beats a fresh start and every rival below, and the bill falls with the number of domains seen|the builder's experience|4|

## 2. What this has to do with representations
**Definition.** A set of questions sorts objects: two objects are alike if all answers agree. That sorting *is* a representation, and a new question can only split its groups further. It is good enough for acting if every group has an action that is best for all its members (as in [F015](../foundations/H1/F015.md)).
1. *A new question matters for acting only if it splits a group that has no common best action.* So "more informative" must be measured by decisions, not by bits.
2. *If its answer follows from earlier answers, it brings no information,* only a lower price or less calculation. This is (c).
3. *A yes/no answer brings at most one bit.* Whoever must tell apart objects with an entropy of H bits needs at least H questions on average.
4. **The strongest rival makes ability 2 look easy.** Give a system a model of which objects are likely and let it pick, among *all* questions, the one that splits them best. It asks questions nobody stored, without any special talent: they follow from the model by calculation. Automata learning (Angluin) even does so without experience, by a rule its author supplied. **So "it asked a new question" is no evidence for a new representation.**
5. *Where that rival stops:* when the answers fit *no* object its model can describe. Then no choice among questions helps; the model itself must grow. **That is the point where a new representation is needed, and where 2 and 3 would have to show themselves.**

**Answer to the owner's question, as far as paper goes.** Questions give a usable *measure* of representations: what is told apart, at what price, for which decisions. They do not by themselves give the *mechanism*. Ability 2 alone is no foundation, because known methods have it with a supplied rule. Ability 3 could be one, if a builder learned in some domains still pays in others where the old model does not fit. That is an open, testable claim.

## 3. Rivals, all with the same questions, the same blind generator and the same total bill (practice, questions, calculation)
1. blind generator; 2. constructor without memory (Angluin's kind); 3. stored questions with one-word edits; **4. the same experience as a model of objects, questions chosen by expected gain (expected to be the strongest);** 5. told the questions (limit). Control: domains whose words are re-dealt at equal frequency.

## 4. A real world for it: text patterns of programming languages
**Object:** a hidden text pattern (say, "how numbers are written in this language"). **Question:** any string; answer yes or no. **Domain:** one of 676 language files that come with the editor Vim on this Mac, about 20,600 patterns, written by many people. No download.
*Supplied to every arm:* the characters, the operators of patterns, one example that fits. *Success:* a proposed pattern equal to the hidden one on all strings; a wrong proposal costs one question and brings only "wrong".
*Known trouble:* files copy from each other (so: remove duplicates by what is matched, unit = language file, files that share a maintainer or include each other count as one). Number patterns of C, Python and Fortran have been seen: they are development data.

**First count, no learner: is there room?** By point 3 above, bits are a floor for questions. Each held-out pattern is written out as words and its length in bits measured under models that saw only *other* languages:
|model|stands for|
|---|---|
|every word equally likely|no experience|
|frequencies of words|experience as counts only|
|stored patterns, whole or with one word changed|ability 1|
|the mixture of the last two|the strongest supplied rival|
|that mixture plus "which word follows which kind of word"|a relation: the simplest learned builder|

**Proposed stop rule** (each part can fail or pass): the world is dropped if (A) at least 60% of the held-out patterns are stored or one word-edit away: selecting is enough; or (B) the best model still needs more than 60 bits for the median remaining pattern: nobody can ask that many; or (C) the relation saves less than 10% of the bits beyond the rival mixture: nothing for a builder to learn. Two ways of splitting patterns into words; each part must hold in both.
*What a pass would not show:* any of the three abilities. It would only say that this world is worth a learner.
