# SIDE1: is it the *side* on which a letter was first used?
*26 December 2026, 06:57. Frozen by the commit that adds this file; none of these 15 words has been run on the 16 networks. Permission: [owner](../directives/2026-12-26_EVERYTHING_YES.md). About small networks only.*

**Why.** [LETTERS1](LETTERS1.md) gave its verdict "join", and firmly. But the average hides something: in the four forms *without* the product the numbers are not near zero, they are +1.1, -2.6, +.4 and -1.4. **Seen afterwards:** the words that favour arm bc most are those that begin with b (bda, bdc, bad, bcd: 3 to 8 times faster than arm ab); all others together hardly favour it (1.2 times). [Numbers](../../results/DING2/letters1/look.txt), 8 of 8 pairs.
**Guess.** In a·b·c·d arm ab joins ab first, so it takes b on the *right* side of a product. Arm bc takes b on the *left* side (of bc). For all other letters the arms do not differ: a stands left, c and d right. A new word that begins with b needs b on the left. So the first join leaves behind not only a ready product but a *side* for each letter.
**Test on new words.** All 15 orders of the four letters in which neither ab nor bc stands, so no practised product can help: four begin with b (bacd, badc, bdac, bdca), eleven do not. For each network pair: R = mean of log(time arm ab / time arm bc) over the four, minus the same over the eleven. Step .003, at most 3,000 updates, new examples (seed 23), 240 runs. [Program](../../experiments/ding2/side1.py).
**Verdict.** R > 0 with p ≤ .05 (exact one-sided sign-flip test, 8 pairs) at .95 right: **supported on new words.** Else: **not shown.** *Firm* if half right says the same. Made-up worlds: no effect passes in 4.5%, a factor of 1.6 in 90%.
**Rivals it leaves open.** (1) Words with b first might just be hard, and hardness might stretch the ratio; printed beside: the same for words that begin with a, c and d. (2) The same 16 networks: that *training* leaves a side behind is not repeated, only the transfer. (3) What inside the network carries the side is not looked at.
**Forecast:** supported .80; firm, if supported, .85.

## Review (08:11)
[The verdict "not shown" stands, "firm" does not](../reviews/REVIEW_LETTERS_SIDE.md): the test was too weak (about 12% for a factor of 1.6, not 90%). "All 15 orders" was wrong: 14; dbca contains bc.

## Result (07:08, not reviewed yet)
**Verdict: not shown, firm** (R = -.21, p = .82; half right +.09, p = .35). ~~The guess is dropped.~~ 118 of 240 runs hit the limit of 3,000 updates. *Corrected 07:17: the limit bends both marks, so this is "not supported", not "refuted" ([numbers](../../results/DING2/side1/capped.txt)).* [Reading](../../results/DING2/ROUTE.md), last section.
