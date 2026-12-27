# Idea: half links as raw material (27 December 2026). Not registered, not tested, not reviewed
**In one sentence:** do not look for *the* relative of a problem, but for a relative of each missing part, and build the answer from several half-fitting ones ("an answer from a soup of many areas").

**Count.** A problem has P parts, each of one of K sorts, all equally likely; the shelf holds m topics by lot. A whole relative is there with chance 1 - (1 - K^-P)^m, a relative for every part with chance (1 - (1 - 1/K)^m)^P. K = 20, P = 3, m = 100: **1.2% against 98%.** A small shelf is then nearly always enough for parts and nearly never for wholes.

**Where it breaks.** Each part must be checkable by itself. If only the whole answer can be checked, the tries multiply (c candidates for each part: c^P instead of c·P). So the question for a test is not *can parts be combined* but **how much of a part can be checked before the others are there**. In [the partner family](../foundations/H1/WHO_IS_THE_PARTNER.md) parts can be: 100 problems with 10 different second parts cost 430 readings instead of 700, once it is known which belong together.

**Nearest tried.** CHAIN1 (two notes are combined only when the model is *told* that pieces can be exchanged; the layer tried a complete list), STUDY1 and BOXES (pieces kept and combined, 40 of 40 for two pieces truly found), X5 (two parts joined). *Different now:* the search goes by what is **missing** in the problem, part by part, and the price of a check on a part is the thing varied.

**Cheapest test.** No language model: puzzles by lot with P parts, the share s of a part that can be checked alone as the dial; whole bill for whole relatives, for parts, and for no shelf. **Stop** if parts win only at s near 1. Astra's rule applies: strangers, half and misleading notes must be on the shelf.
