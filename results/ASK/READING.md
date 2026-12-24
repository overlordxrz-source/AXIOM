# What the KEYS calibration shows (24 December 2026)
*Toy world, made by the [reviewer](../../research/reviews/REVIEW_WHAT_TO_ASK.md) and extended by me. A **positive control** for the measuring stick, not a finding about intelligence. Forecasts logged before the run (#65 to #67, all came true). [Code](../../experiments/ask/keys.py), [table](keys.txt), 1,200 lives per cell. Reviewer's own figures replayed on 900 fresh lives: they hold.*

**World.** 12 domains in a row. Each shows two new names. A question helps only if it carries the right key (1 of 961). A secret rule turns names into keys. Every arm uses the same kind of question and pays for all of them, practice included. The rule-forming arms know only a small language (the name, the numbers 0 to 30, plus, minus, times) and how expressions are weighted; "straight line" is not mentioned.

|total questions, 12 domains|same key everywhere|line a·u+b|square a·u²+b|cube a·u³+b|keys re-dealt|
|---|---|---|---|---|---|
|fresh start|17,241|17,239|17,234|17,221|17,726|
|stored keys, whole or half (ability 1)|1,672|27,540|20,501|15,758|21,455|
|"never the same word twice"|127,517|11,925|36,599|56,193|34,561|
|forms its own rule, up to 3 words|1,656|15,064|17,451|17,348|17,873|
|up to 5 words|1,667|**4,140**|15,294|17,375|17,918|
|up to 7 words|1,662|**3,783**|**5,339**|15,411|17,925|
|told the key|150|150|150|150|150|

95% intervals: 50 to 540 questions ([table](keys.txt)).

**What it shows**
1. **Ability 2 can be formed by the system itself, inside a supplied language.** In the line world it needs about three dear domains (1,514, 1,746, 755 questions), then 12 to 25 each. The later questions were never asked before. Every arm without rules needs about 3 times as many in total.
2. **It vanishes where it should:** keys re-dealt, nothing gained (about 1% lost).
3. **Outside the language it fails silently.** The arm with 5 words gains little in the square world, the one with 7 little in the cube world. Nothing tells it that its language is too small.
4. **The price moves into calculation.** Writing out all expressions of up to 7 words takes 142 million per half, 240 times as many as for 5. If each has to be evaluated, forming the rule pays only when one evaluation costs less than 1/35,000 of a question (5 words: 1/150). But the 142 million are only 4,802 *different* functions. Building them up while merging what behaves alike takes about 285,000 combinations. **That merging is itself a change of representation, and I supplied it.**

**What it does not show.** Ability 3. That a system can find a language, or notice it needs a larger one. Anything about natural domains. "Best arm without rules" means best of three.
