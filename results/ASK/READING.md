# What the KEYS calibration shows (24 December 2026)
*Toy world, made by the [reviewer](../../research/reviews/REVIEW_WHAT_TO_ASK.md) and extended by me. A **positive control** for the measuring stick, not a finding about intelligence. Forecasts logged before the run (#65 to #67, all came true). [Code](../../experiments/ask/keys.py), [table](keys.txt), 1,200 lives per cell. Reviewer's own figures replayed on 900 fresh lives: they hold.*

> **Corrected after an [independent review](../../research/reviews/REVIEW_KEYS.md), the same day.** All figures in the table were reproduced with other code. Five sentences were too strong and are struck through below. The main one: a rival that forms no rule but compares *stored cases by equal differences* comes much closer than the three I had chosen.

**World.** 12 domains in a row. Each shows two new names. A question helps only if it carries the right key (1 of 961). A secret rule turns names into keys. Every arm uses the same kind of question and pays for all of them, practice included. The rule-forming arms know only a small language (the name, the numbers 0 to 30, plus, minus, times) and how expressions are weighted; ~~"straight line" is not mentioned~~ (true but misleading: of the 1,112 functions that up to 5 words can write, 930 are all the lines and 31 the constants). Also supplied: counting modulo 31, which name belongs to which half of the key, and one rule for all domains.

|total questions, 12 domains|same key everywhere|line a·u+b|square a·u²+b|cube a·u³+b|keys re-dealt|
|---|---|---|---|---|---|
|fresh start|17,241|17,239|17,234|17,221|17,726|
|stored keys, whole or half (ability 1)|1,672|27,540|20,501|15,758|21,455|
|"never the same word twice"|127,517|11,925|36,599|56,193|34,561|
|forms its own rule, up to 3 words|1,656|15,064|17,451|17,348|17,873|
|up to 5 words|1,667|**4,140**|15,294|17,375|17,918|
|up to 7 words|1,662|**3,783**|**5,339**|15,411|17,925|
|told the key|150|150|150|150|150|

95% intervals: 50 to 540 questions ([table](keys.txt)). A fresh start costs the same in every world (exact: 17,396); the differences in that row are luck.

> **Corrected again, later on 24 December** ([check of ChatGPT's bounds](../../research/assessments/2026-12-24_CHATGPT_PROOF_CHECK.md), [review](../../research/reviews/REVIEW_KEYS_BOUNDS.md)). The program and the table stay as they are; four statements change.
> 1. **"Fresh start" was not played at its best.** Asking two bits of every key and then going through the 1,024 strings left costs 1,218 per domain, **14,616** per life instead of about 17,400. Against that, 5 words in the line world need 3.5 times fewer questions (not 4), 7 words in the square world 2.7 times fewer (not 3.2), and with re-dealt keys the rule-formers lose about **21%, not about 1%**. They could use the same shortcut, which was not built. The order of the arms stays.
> 2. **"Exact: 17,396" and 17,424 elsewhere are both right, for different counts.** 17,396 leaves out the all-zero object (1 in 4,096); 17,424 counts it the way this program does.
> 3. **The all-zero object never shows its key,** yet the program hands the key over. Size: about one question per life.
> 4. **A floor for the line world:** without stored rules nobody can average below 2,471 questions per life there. It does not hold in the other worlds.

**Added after review:** stored cases with equal differences, no rule formed: 5,650 to 5,800 in the line world if the arm learns its own trust, 4,780 to 4,900 with the best setting chosen in hindsight ([own check](keys_diff.txt): 4,807 to 4,878). Nothing gained for squares. *The learned version is the fair comparison (1.4 to 1.5 times as many questions as the rule-formers).* The hindsight settings pay for it elsewhere: 44,500 to 57,100 for squares and 33,500 to 39,800 when keys are re-dealt, where a fresh start needs 17,396 and the rule-formers lose about 1%.

**What it shows**
1. **Ability 2 can be formed by the system itself, inside a supplied language.** In the line world it needs about three dear domains (1,514, 1,746, 755 questions), then 12 to 25 each. ~~The later questions were never asked before.~~ Their keys had never *succeeded* before (most of these questions had been asked on earlier objects, and had failed). ~~Every arm without rules needs about 3 times as many in total.~~ Arms that ignore the names need about 3 times as many; stored cases with equal differences 1.4 to 1.5 times (1.2 to 1.3 in hindsight); in the square world the best arm without rules that was tried needs 3.2 times. *By our own list of capabilities this is a better order over a list the language already contains (2), not a representation outside the language (3).*
2. **It vanishes where it should:** keys re-dealt, nothing gained (about 1% lost).
3. *(Corrected 24 December, later:)* ~~**Outside the language it fails** silently.~~ **Beyond the size it searches it fails.** Nothing here is truly outside the language: with +, x and all constants modulo 31 *every* function of the name can be written (as a polynomial), only not briefly. So this world shows "too long", never "inexpressible". The arm with 5 words gains little in the square world, the one with 7 little in the cube world. ~~Nothing tells it that its language is too small.~~ It does notice that nothing fits (belief in "no rule" above .99 in 89% of lives). It cannot tell "the rule is longer than I searched" from "there is no rule".
4. **The price moves into calculation.** Writing out all expressions of up to 7 words takes 142 million per half, 240 times as many as for 5. If each has to be evaluated, forming the rule pays only when one evaluation costs less than 1/35,000 of a question (5 words: 1/150). But the 142 million are only 4,802 *different* functions. Building them up while merging what behaves alike takes about 285,000 combinations. That is 3.4 combinations per question saved for 5 words and 35 for 7, against the arm "never the same word twice"; against equal differences each is dearer. ~~That merging is itself a change of representation, and I supplied it.~~ The merging was supplied; it is general bookkeeping and changes no question.

5. **A changed rule** (reviewer's test: another line after domain 6): the arm as written drops the old rule but never learns the new one (9,215 questions for the last six domains, fresh 8,698). Allowing for a 5% chance of change brings it to 4,610.

**What it does not show.** Ability 3. Transfer between different *kinds* of domain. Rejecting a misleading rule. That a system can find a language, or notice it needs a larger one. Anything about natural domains. "Best arm without rules" means best of three.
