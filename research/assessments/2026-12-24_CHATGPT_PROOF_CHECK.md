# ChatGPT's two bounds for the KEYS world, checked (24 December 2026)
*Checked: [its review](../external/2026-12-24_CHATGPT_119040_REVIEW.md) of [our derivation, version 2](../designs/DERIVATION_119040.md). Its program was read first (standard library only, no files, no network) and replayed. My own checks: [bounds.py](../../experiments/ask/review_chatgpt/bounds.py) (exact fractions, small worlds solved completely) and [play.cpp](../../experiments/ask/review_chatgpt/play.cpp) (the game played question by question). Status: also attacked by a [fresh reviewer](../reviews/REVIEW_KEYS_BOUNDS.md) with own code: both bounds stand; corrections to our conclusions are marked below.*

## Verdict
**Both bounds hold, for the world as stated. I could not refute either.** Both corrections of our text are right.
|claim|verdict|
|---|---|
|without stored rules every learner needs at least 2,470.625 questions on average|**holds**|
|with the 64 rules 1,787.583 are enough, matching not told|**holds**|
|the all-zero object never shows its key, and our count overlooked that|**right.** Harmless in size: about one question per life if zero is proposed last|
|"2,938 is the best possible for someone who knows only the form"|**wrong, ours, withdrawn.** 2,935.05 is reachable. The true optimum lies between 2,470.6 and 2,935.1 and is not known|

## Lower bound, step by step
1. *Until the first yes or right proposal* the answers are all "no", so the course is fixed in advance. The j-th different bit asked of one key hits with chance at most 1/(N·2^j), a proposal with at most 1/4096. Adding the largest first gives 9N/8 + 128.5. ✓ Own fractions agree. In six small worlds (2 to 6 keys, 2 or 3 bits) I computed the true optimum over all strategies; it is never below the bound and equals it in all six. *(Weak support: four of the six are degenerate, and they test one domain. The reviewer solved whole two-domain lives exactly; the bound held there too.)*
2. *Both first domains count:* 961 keys, then 900 even if the first key is given away. ✓ The second key is uniform over the 900 because the two names differ, and with a fresh uniform rule the true pair of lines is uniform.
3. *Ten further domains* cost at least 12 each. ✓
4. *What it assumes:* domains one at a time; the right proposal must be paid; objects fair and independent; a fresh store for every life. All true in KEYS.

## Upper bound, step by step
Zero proposed first in every domain (12 questions), then keys in random order, bit by bit. ✓ N·r + (N+1)/2 for the first yes, then max(1, 11.5 − r). Different keys ≤ surviving links, mean 3900/31. From the third informative domain on, one right candidate and at most one wrong one, surviving with chance at most 1/29, 1/28, … ✓ Own fractions give 1,787.5828. *Not proved, estimated:* counting different keys instead of links, about 1,776.

## Against the real KEYS program
|assumption|in KEYS|
|---|---|
|rule: one line per half, slope 1 to 30, uniform, fresh per life|same ("line" world)|
|names never repeat within a life; domains one at a time; one object each|same|
|a question is (key, position); a proposal costs one|same|
|all-zero object|KEYS hands the learner the key it could not know, 1 in 4,096. Known since [its review](../reviews/REVIEW_KEYS.md), called harmless there, not carried into the derivation|
|64 stored rules, one of them right up to a shared re-coding|**not in KEYS.** That is the thought experiment "second kind of domain", never built|
**So the lower bound is a new floor for KEYS, ~~itself~~ in its line world only, on average:** no learner that starts without rules can need fewer than 2,471 there. *(In other KEYS worlds it does not hold: with the same key everywhere about 1,660 are enough.)* The system that forms its own rule needs 4,140 (up to 5 words) or 3,783 (up to 7).
**And "fresh start" was not at its best.** Someone who does not want the key can ask two bits of every key and then go through the 1,024 strings left: 1,218 per domain instead of 1,452, so 14,616 per life instead of 17,424 (floor 14,515.5, only for learners that treat each domain alone). The ranking in KEYS stays, but ~~only~~ the comparison "4 times fewer than fresh" becomes 3.5 times, *in the square world 3.2 becomes 2.7 times, and with re-dealt keys the loss of about 1% becomes about 21% (the rule-former could use the shortcut too)*.

## What exactly is proved
**In this world a list of 64 rules that is guaranteed to contain the right one is worth at least 683 questions per life on average, if domains come one at a time, against any learner without the list, however much it computes.** *(If all domains are visible at once the proof does not apply; a short argument of the reviewer, itself unreviewed, leaves at least 84.)* The proof covers up to 299 random rules on the list; if all 930 kinds are on it equally often, it is worth nothing to someone who already knows the form "line".
**What that is:** a statement about *information*. The list narrows 930 kinds to at most 64. That having the right answer on a short list helps was never in doubt; new is how much, against everybody.
**What it is not:**
- *not* a result about learning: the list, the family of re-codings, the form "line" and the guarantee are all handed over. What it cost to earn 64 rules is not on the bill;
- *not* a result about calculation: computing is free on both sides.

## Consequences
- **HRLR.** Proved: *if* a new domain shares a relation with an old one, *if* that relation survives a change of names, and *if* the family of name changes is known, *if* the right relation is surely on the list, *if* the list is short against the number of possible kinds, and *if* answers are exact, then the stored relation saves questions no other learner can save. That is a set of conditions under which HRLR's reuse step pays *in questions, in this world*; calculation and the cost of earning the list are not charged. Nothing is shown about the step that makes HRLR HRLR, finding the relation and the family oneself. Counts against HRLR would be: the relation is there and finding it costs more than it saves.
- **Vagalinski Conjecture.** **No evidence for or against, also not for a restricted version.** It says that structurally *different* problems share *discoverable* invariants that determine optimal reasoning. Here all domains share the invariant (ρ, δ) because we drew them that way, and the owner's rule is to exclude properties that hold by construction. It is an example of what such an invariant would do, not a sign that one exists. This differs from ChatGPT's reading in the message Mike passed on ("supporting evidence for a restricted version"); its review file does not mention the conjecture.
- **Representation discovery.** Not touched.

## For the language-expansion test (its strengthened baselines)
ChatGPT asks for: experience as an order, and blind search for short helpers, both frozen before fresh problems; discovery, ranking, running and checking charged; an explanation of the operation learned if reordering is beaten; learned products wiped before the builder is judged. The first three are in [EXTEND1](../preregistrations/EXTEND1.md). The fourth is there as one more rival (reusing parts of solved expressions). The last concerns possibility 3, which EXTEND1 does not test.
