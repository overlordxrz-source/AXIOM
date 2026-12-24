# Review of the two bounds for the KEYS world (24 December 2026)
*Independent reviewer, no stake, own code and random numbers. Reviewed: [ChatGPT's text](../external/2026-12-24_CHATGPT_119040_REVIEW.md), [our check](../assessments/2026-12-24_CHATGPT_PROOF_CHECK.md). Scripts are temporary: `/private/tmp/claude-501/s/578582102183/scratchpad/review_bounds/`. An automated advisor saw my notes and suggested checks and possible wording faults; I verified each one used here.*

**In short.** I could not break either bound. Both hold on average over lives, in the *line* world, with domains one at a time. Several conclusions drawn from them say too much; one attributes to ChatGPT something its text does not contain.

## 1. Lower bound 2,470.625: holds
- **Steps.** Names, matching, zero objects, proposals and carried-over information are all covered, because the proof gives the first key away for free. A learner solving domain 1 by proposal only knows less.
- **Whole life solved exactly** (two domains, every adaptive strategy, one half per key, key 2 different from key 1; the right proposal ends a domain):
|keys, bits|true optimum|bound|
|---|---|---|
|3, 3|9.00|6.75|
|4, 3|9.00|8.25|
|2, 4|10.39|5.19|
|3, 4|12.56|7.63|
|4, 4|14.13|9.88|
- **p = 3 with both halves, 2 bits:** optimum 5.0 = bound 5.0. This says little: with 2 bits, simply listing the 4 strings costs 2.5 per domain and the keys play no part. **Four of the six small worlds in our check are of this kind** (all with 2 bits), so "equals it in all six" is weak support. Only the last two rows have the order of steps of KEYS, and that up to ties.
- **Zero object in keys.py:** the program ends the count at the right key's 12th question, which no learner could notice. That changes only steps far smaller than 1/4096, so the floor stays.
- **It is not tight.** A domain with known key costs exactly 12.5, not 12, because the right proposal is paid. That gives **2,475.6** at once.
- **All domains visible, free interleaving.** The proof does not cover this, as ChatGPT says. *My own short argument, not independently reviewed:* give away key and object of the first domain hit. The questions up to the second hit are then fixed, and each pair of questions is right with chance at most 1/(2·961) · 1/(2·900) (proposals: less). Among t questions there are t(t−1)/2 pairs, so the second hit comes after at least 1,754.6 questions on average. The other ten objects hold 120 bits. A "no" of hit chance h reveals −log2(1−h) bits about them, and (1−h)·(−ln(1−h)) ≤ h, so each of the two stages takes away at most 1/ln 2 bits on average, 2.9 together. **Total at least 1,871, still above 1,787.6: the list keeps a lead of at least 84.** Whether 2,470.6 itself survives is open. Evidence is thin: the one exact, non-trivial world solved (2 keys, 3 bits) gives 8.125 both ways; in models without proposals, interleaved only up to a cap, nothing was gained either.

## 2. Upper bound 1,787.583: holds
- Every step is legal. I played exactly the proved policy (zero first, different keys in random order, no weights), 20,000 lives: **1,778 ± 19**. Counting different keys instead of links explains the small distance (their estimate: 1,776).
- Links left after the first informative domain, equal names included: 125.66 ± 0.25 (formula 125.81). The opposite matching is alive on entering informative domains 3, 4, 5 in 9.8%, 0.31%, 0.03% of lives (allowed: 100%, 3.4%, 0.12%). Skipped zero objects do not disturb this.
- Told only the form: 2,939 ± 26 (bound 2,935.05). Our withdrawal of "best possible" is right.

## 3. The conclusions
|sentence|verdict|
|---|---|
|"covers up to 299 rules"|Right for *independently drawn random* rules, on average over lists. It is where this proof stops, not where the benefit stops: with 299 rules the policy needs 2,249 ± 38. If the other entries may be anything, but the right rule is still a fresh uniform draw for the rival, the same argument gives at most 1,970 for 64 rules and covers up to 150|
|"worth nothing if all 930 kinds are listed equally often"|Right against a rival told "line". Against a fresh start such a list still carries the form|
|"at least 683 per life"|Add "on average" and "domains one at a time"|
|"valid floor for KEYS itself: no learner without rules can need fewer than 2,471"|**Too wide.** Only the line world. With the same key everywhere KEYS itself reports about 1,660|
|"14,616 for a fresh start, floor 14,515.5"|Arithmetic right (played: 1,224 ± 12 and 1,218 ± 22 per domain, exact 1,218). The floor holds only for learners that treat every domain alone; "never the same word twice" needs about 12,000|
|"No verdict of KEYS changes"|The rankings of the rule-formers stay, but more figures move than "4 becomes 3.5". Squares: 3.2 times becomes 2.7. Re-dealt keys: "about 1% lost" becomes about 21% against this better fresh start (the rule-former could use the shortcut too). REVIEW_KEYS calls 12,031 "the exact best" for arms that ignore names; the shortcut beats it in the last domain (587 against 611)|
|fresh start 17,424 here, "exact: 17,396" in READING|Two "exact" values. The formula of keys.py gives 17,424.4|
|"a condition under which HRLR's reuse step must pay"|**Too much.** The three "ifs" are not enough: with all 930 kinds listed they hold and nothing is saved. Also needed: the right relation is surely on the list, the list is short against the possible kinds, answers are exact. Calculation and the cost of earning the list are not charged, so "must pay" is shown in *questions* only, in this world|
|"no evidence for or against the Vagalinski Conjecture"|**Fair.** The roadmap asks for *structurally different* problems and *discoverable* invariants; here one kind of problem shares an invariant put in by hand, which the owner excludes. Nor do the bounds determine optimal reasoning: neither optimum is known|
|"This differs from ChatGPT's reading"|**Unsupported.** The stored text mentions neither the conjecture nor HRLR. Cite the source or strike it|
|"The first three are in EXTEND1"|Yes: reordering rival, blind helper search, charging. The demand to *explain the operation learned* is met only in part, by the rule on wording (effect against effect_part)|

**Fair to ChatGPT?** Otherwise yes. Its text states the limits itself (averages, one domain at a time, calculation free, no optimum claimed).
**Not checked:** p = 3 with two halves and more than 2 bits (too large); a second reading of my interleaving argument; whether the exact optimum lies near 2,476 or near 2,935; ChatGPT's own program.
