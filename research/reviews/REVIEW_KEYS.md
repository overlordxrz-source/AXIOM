# Review of the KEYS calibration and of section 5 of "Learning what to ask" (24 December 2026)
*Independent reviewer, no stake, own code and new random numbers. Reviewed: [reading](../../results/ASK/READING.md), [design, section 5](../designs/WHAT_TO_ASK.md), [code](../../experiments/ask/keys.py). My scripts are temporary: `/private/tmp/claude-501/s/578582102183/scratchpad/review_keys/`. An automated advisor saw my notes and suggested several checks, among them the arm with equal differences; the numbers are my own runs.*
**In short**
1. **The table is right.** My totals agree in all worlds. No arm sees the answer. (For an all-zero object the code reveals a key the arm could not know: 1 in 4,096, harmless.)
2. **"Every arm without rules needs about 3 times as many" must be narrowed.** The reading itself says at the end "best of three". It is exact for arms that ignore what the names are. An arm that only stores solved cases and uses equal differences needs 1.2 to 1.5 times as many, not 3.
3. **"The later questions were never asked before" is wrong.** Most had been asked before, on earlier objects, and had failed there. This corrects a sentence; ability 2 in the toy survives it (section 1).
4. **The savings left for ability 3 are understated:** if only the *form* of rules carries over, 22 to 29% for lines and about 47% for squares, not "at most 18 to 25%" and 40%. If numbers carry over too, more.
5. **"Ability 2 fits as the working part of HRLR" is overstated.** The authors admit toy, supplied language and given roles. Still, KEYS has one rule in one family of domains. No correspondence between different domains is proposed or tested.
## 1. Replay
Bills averaged exactly over the first "yes" and over ties; 600 lives per run, two runs (first run shown). A separate program that really asks question by question (400 lives) gives 12,134 ±334 (never) and 4,208 ±233 (5 words) in the line world.
|total questions|line: theirs|mine|square: theirs|mine|re-dealt: theirs|mine|
|---|---|---|---|---|---|---|
|fresh start|17,239|17,396 (exact)|17,234|17,396|17,726|17,396|
|stored keys|27,540|27,710|20,501|20,748|21,455|21,142|
|never the same word twice|11,925|12,031 (exact)|36,599|36,373|34,561|34,654|
|up to 5 words|4,140|4,136|15,294|15,438|17,918|17,626|
|up to 7 words|3,783|3,758|5,339|5,374|17,925|17,641|

- **Fresh costs the same in every world;** 17,239 against 17,726 is luck. The loss without a rule is 1.3 to 1.4% (theirs: 1.1%).
- **Ability 1:** stored keys pay only if keys repeat (1,623 where they always do); in the line, square and re-dealt worlds they cost more than a fresh start.
- **Asking policy: right.** A solved domain always reveals the key, so asking the likeliest first is best and no question is asked in order to learn. Hence KEYS tests *guessing in a better order*, not planning what to find out.
- **The weighting does not hand over the answer.** Lines get 6% of the weight, constants 94%. **But the language nearly does:** of the 1,112 functions with up to 5 words, 930 are all the lines and 31 the constants, 86% together. "Straight line is not mentioned" is true and misleading. Also supplied: counting modulo 31, every number as one word, which name belongs to which half, answers without noise, one rule for all domains. The square world with 7 words is better evidence: there squares are 930 of 4,802 functions and hold 0.04% of the weight.
- **"Never asked before":** in domains 4 to 12 the winning question (same key, same position) had been asked earlier in 70 to 75% of lives, the key at some position in about 97%. True is: the key had never *succeeded* before. **Ability 2 as the design defines it is met in the line and square worlds, in the toy:** stored keys, the fresh start and my extra arm all pay more in total, and without the rule the gain is gone. That all 11,532 questions can be listed does not count against it, because "available" means "within the budget". It is still a better order over a known list (capability 2), and by the project's own definition (outside the starting language) not capability 3.
## 2. Arms without rules
- **Arms that ignore the names:** with a secret line the keys never repeat and all unused ones stay equally likely. So 12,031 is the exact best for them, and 2.9 to 3.2 times holds.
- **Arm with equal differences:** if the new name differs from an old one as two other old names differ, propose the key that differs in the same way. It stores cases only, one step, no formula.

|line world|total|against 5 words|against 7 words|
|---|---|---|---|
|learns its trust and the rate of repeats itself|5,650 to 5,800|1.38 [1.36, 1.41]|1.53 [1.51, 1.55]|
|best setting, chosen by me in hindsight|4,780 to 4,900|1.17 [1.15, 1.19]|1.29 [1.27, 1.31]|

- *Fair objection:* equal differences *is* what makes a line a line, so I supplied a relation, as the authors supplied + and ×. With unlimited steps it would be the line rule. It gains nothing for squares, cubes or re-dealt keys. For squares the best arm without rules stays the fresh start, and 7 words win by 3.2 times.
- **Wording that holds:** "3 times fewer than any arm that ignores the names; 1.2 to 1.5 times fewer than stored cases with equal differences; 3.2 times fewer in the square world than the best arm without rules that we tried."
## 3. Calculation
- **Counts confirmed:** 32, 3,072, 589,824 and 141,557,760 expressions; 122, 1,112 and 4,802 functions; 284,652 combinations (26,496 for 5 words). Break-even 1/152 and 1/34,920 confirmed, against the weak rival. Against equal differences: 1/740 to 1/1,700 and 1/142,000 to 1/258,000.
- **The 285,000 combinations are named but never turned into a price:** 3.4 combinations per question saved with 5 words, 35 with 7 (rival: never). The printed 1/0.29 and 1/1.18 leave them out, and say so. One combination compares 31 values. All of them take 0.1 seconds here.
- **Merging is correct** (equal parts can be swapped, counts are kept). "Itself a change of representation" is too grand: it is general bookkeeping, needs no knowledge of the rule and changes no question. It does need a finite list of names.
## 4. Ability 3 on paper
- **9.9 bits per domain and 19.7 per line: right. "At least two dear domains": right as worded, for the form of rules only.** The later "can save at most" drops this condition. If the next rule is one edit from an old one, one domain can do.
- **3,120 is one arm's bill, not a floor.** Told the form, the best possible is 2,933 (line) and about 2,860 (square). Room, form only: 22% and 29% (7 and 5 words), 47% for squares.
- **"Hundreds to thousands" is not derived.** Against 961 lines I get 28 and 296 with merging, 617 and 148,000 without.
- **Builder against editor: half right.** Both ends can be produced at will; so could the KEYS result, and it was still useful as a control. "Only on families not drawn by us" is right for a claim about nature, too strong for "can a system do it at all". Informative comparisons: (a) *a mixture of both*: taking turns costs at most about twice the better one, and in my small toy a weighted mixture stayed within about 0.1% of the better one at both ends; (b) *the share of one-edit rules at which the lead changes*, then that share measured in a natural collection; (c) equal chances, calculation charged. (My toy editor was weak, so its crossover means nothing.) The MAPS1 sentence is quoted correctly.
## 5. HRLR
|the owner's steps (17 December)|in KEYS|
|---|---|
|learn a mechanism in one domain|yes, inside a small supplied language|
|unfamiliar problem in *another* domain|no: names of the same kind, keys of the same kind, the same rule|
|discover the correspondence without being given the mapping|no: the roles are given (the authors say so)|
|transfer; check independently|transfer within one family; the answer checks itself|
|total cost below solving directly|yes in questions; with calculation it depends on the price|
|reject false analogies|only "there is no rule"; no misleading rule was tried|

- **The table of meanings** is a fair translation of "propose, test, reject, reinforce". Missing: stripping the domain's language, *reasoning mechanisms* (not only questions), composition, relations between relations, analogies valid only in part.
- **Partly circular:** a relation is *defined* as what yields better questions, so "relations help asking" cannot fail. A true but useless correspondence, or one better than fresh and worse than the store, has no name. Testable version: state the correspondence *first*, then predict its bill in a new domain against fresh, store and editor.
- **I tried the missing case:** the secret line changes after domain 6. The arm as coded drops the old rule but never learns again: 9,215 questions for domains 7 to 12, fresh 8,698. With a 5% chance of change allowed for: 4,610. So rejecting *and* relearning is cheap, but it had to be added.
- **Too pessimistic:** (a) "silently" (only this word): in the square world the belief of the 5-word arm in "no rule" ends above .99 in 89% of lives (in the rest the rule happens to fit into 5 words). So it does notice that nothing fits. It cannot tell "language too small" from "no rule", as the authors say, but that is because names never repeat *by design*. If a name came back with the same key, that would show a rule without any language (chance 1 in 961). (b) The larger language cost no extra questions, only calculation, so growing it step by step is a real option.
- **Wording that holds:** "Ability 2 gives HRLR a way to score propose, test and reject. Whether it can carry HRLR is open until a rule from one kind of domain pays in another kind, with roles not given and a misleading rule present."
## Not checked
The "900 fresh lives" replay of the earlier review (I saw no output of it); literature; the MAPS1 runs themselves; the best possible arm that may compare names; noise; whether natural worlds like KEYS exist. The forecasts #65 to #67 are in the ledger, dated one minute before their scores; I saw no other proof of the order.
