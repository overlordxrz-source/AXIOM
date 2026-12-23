# Can a system see beforehand whether what it has accumulated will help or hurt?
*Section 4 corrected after independent review, 23 December ([review](../reviews/REVIEW_HELP_OR_HURT.md)).*

*Owner's question, 23 December 2026: "whether the system can autonomously recognize when accumulated relationships will help or hurt future discovery, before paying the cost of using them." Theory note, written before any test. Not reviewed. Elementary; parts are known (see the end).*

## 1. What foresight is worth: a ceiling
Several stores of knowledge (one of them may be "no memory") each propose an order of tries. Store a needs T_a tries on the present problem. Give store a the share w_a of the tries (Σ w_a = 1). Then the search ends after about min_a T_a/w_a tries.
**Two stores.** Equal shares cost at most twice the better store, on every problem. So **perfect foresight about "use memory or not" can save at most a factor of two** over running both side by side, in every total and every average. ([Known here since 20 December](../foundations/H3/COST_OF_EXPERIENCE.md), Result 2; this is its other half.)
**k stores.** Perfect foresight saves at most a factor of k over equal shares.
**A signal φ seen beforehand.** Let J be the store that ends the search when shares may depend on φ. The mean saving, in doublings, over the best shares that ignore φ is at most **I(J; φ) ≤ log₂ k**.
*Proof.* Let w^φ be the best shares given φ, r^φ(a) = P(J = a | φ), and r̄ the average of r^φ. Without φ use r̄: on each problem this costs at most T_J/r̄_J. So the saving is at most E[log₂(w^φ_J / r̄_J)] ≤ E[log₂(r^φ_J / r̄_J)] = I(J; φ), since Σ r log w is largest at w = r. ∎
**Reading.**
1. For *one* memory against none, the right protection against harm is not foresight but running both. Foresight is worth at most one doubling.
2. Foresight becomes valuable when there are **many** stored relationships, each useful rarely. Then not knowing which costs up to log₂ k doublings, and k grows with experience. **That is the point at which accumulating knowledge can start to hurt, and at which recognising relevance pays.**
3. What cannot be interrupted is outside this bound: overwriting a learned representation, wrong results accepted as true, the cost of reading the memory. For those, keep a copy, keep the check, and charge the reading.

## 2. What can be seen beforehand, and when
A stored relationship can only be recognised in advance if it **says something about what is cheap to look at**. Let the relationship give the cheap observations D the probability P_m(D), and let P_0(D) be the probability without it. All advance evidence is in the ratio λ = P_m(D)/P_0(D).
- **It cannot be fooled often.** If the relationship does not hold here (D follows P_0), then P(λ ≥ c) ≤ 1/c (Markov). *Corrected: this needs P_0 to be the true distribution of D when the relationship does not hold.* And if k relationships are tested, the chance that some useless one passes is up to k/c, so about log₂ k more doublings of evidence are needed: the same price as in section 1.
- **It is recognised quickly if it is informative:** if it holds, log₂ λ grows on average by the information D carries about it, per observation.
- **A relationship with no cheap consequence is not recognisable before use.** So a memory should keep each relationship *together with its cheapest consequence*, a test.

But *true here* is not *useful here*. In [L1](../../results/LOOP/L1_L2_READING.md) knowing how often a law is true left the bill at 73 times the best order; knowing which laws matter brought it to 1.44. So the estimate must have two parts:

  **expected gain = P(it holds here | cheap evidence) × (what it was worth where it held) − cost of looking.**

The first part comes from the new world, the second from the old ones. Only the second can be accumulated.

## 3. A cheap consequence every web of relationships has: agreement
Relationships of the kind "problems like this one needed that fact" make a prediction before any try: **problems that resemble the present one should agree with each other** about what they needed, more than chance. If the stored links are wrong or irrelevant here, they disagree. This can be seen without solving anything. It is the signal I would test first.

## 4. What the counts said (added 23 December, after this note was written; under independent review)
Sources: [X18](../../results/X18/READING.md), [gate C](../../experiments/loop3/GATE_C.md), [replay](../../experiments/loop3/OWN2.md), all on theorems of the Lean core library.
- **Section 3 was wrong as a guess about usefulness.** Agreement among neighbours recognises *noisy* memory well (.94) and coherent but wrong memory barely (.54 to .62), but says almost nothing about whether relationships will help on the next problem.
- **"Is it sound?" and "will it help here?" are different questions.** Looking answered the first. Recent outcomes said a little about the second (11% of the variance), the signals almost nothing (3%).
- **Running beside has a price that section 1 hides.** A factor of two in tries is harmless when one can go on trying. With a fixed number of places it loses problems: a quarter of the places left empty cost 3 to 6 points, while a second share for an order already present cost nothing. That "run everything" does not scale with many relationships is a conjecture; it was not counted.
- **What a loop remembers of its own is not what a teacher would tell it.** Links from human proofs paid for their places; for links from its own this was open until the counts below.
- **When own memory helps or hurts (OWN4 to OWN7, under independent review).** Two things mattered: *how many places a problem gets* and *how large a share memory takes*. With a third or half of the places, own memory did worst at small budgets and better with every doubling, in both fields where this was counted: in maps it went from harm to help, in sequences only from much harm to little ([table](../../experiments/loop3/OWN5.md)). With **a quarter**, own links helped, confirmed on numbers with the share fixed beforehand: 744 against 638 ([OWN7](../../experiments/loop3/OWN7.md)). Reading: a place is worth what the next fact on that order's list would add. Memory pays when resemblance has run dry and hurts when it pushes resemblance out.
- **Can a learner work out its share before paying for tries? Not shown in general.** *Corrected the same day; the first version said yes.* From each proof it has found it can calculate which other mixtures would have found it too. Choosing that way beat no memory on numbers (+86 [25, 168]). But choosing a mixture *at random* did as well there and in sequences (+1 [−34, 34], +17 [−16, 47]); only in maps was the learner's choice better (+64 [20, 118]). In all fields and sizes counted it closed fewer than a fixed quarter ([OWN8](../../experiments/loop3/OWN8.md)).
- **Which experience is worth keeping.** At equal numbers of the learner's *own* proofs, those that resemblance would not have reached were worth far more than those it would have (+224, +221 problems, exploratory). That holds against other subsets only: a memory of *every* provable theorem was still better (+179, +205). In library order the latest proofs did as well as all of them, but the same is true of a teacher's memory, so that order cannot show whether amount matters. With the problems met in random order amount did matter in numbers and sequences, not in maps ([OWN11](../../experiments/loop3/OWN11.md), exploratory).
- **The nearest signal that works, and why it saves little (OWN12, OWN13, exploratory).** With problems in random order, the similarity to the *nearest remembered problem*, seen before any try, separates help from harm: per 100 problems memory gains −4 to 0 in the farthest fifth and +4 to +17 in the nearest, in all three fields ([OWN12](../../experiments/loop3/OWN12.md)). Acting on it gains nothing over always giving memory a quarter: harm is rare (1 to 3 in 100), and a quarter is the best share nearly everywhere ([OWN13](../../experiments/loop3/OWN13.md)). So in this world: *partly recognisable, not worth acting on.*

## Known work
Learned knowledge that slows a problem solver is the *utility problem* (Minton 1988, explanation-based learning; the remedy was to estimate each rule's saving × frequency − cost of matching, from past use; COMPOSER made it statistical). Choosing a method per problem from features: algorithm selection and portfolios. Seeing negative transfer before training: transferability scores. Finding which stored fact a proof needs: premise selection. I found no statement of the bound in section 1; that is a weak sign, since it is a standard coding argument. Only search summaries were read.
