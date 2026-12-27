# Idea: half links as raw material (27 December 2026). Not registered, worked out by formula only; [reviewed](../reviews/REVIEW_CLUES_TOGETHER.md) 17:26: holds with caveats
**In one sentence:** do not look for *the* relative of a problem, but for a relative of each missing part, and build the answer from several half-fitting ones ("an answer from a soup of many areas").

**Count.** A problem has P parts, each of one of K sorts, all equally likely; the shelf holds m topics by lot. A whole relative is there with chance 1 - (1 - K^-P)^m, a relative for every part with chance (1 - (1 - 1/K)^m)^P. K = 20, P = 3, m = 100: **1.2% against 98%.** ~~A small shelf is then nearly always enough for parts and nearly never for wholes.~~ **Misleading, found on advice the same hour:** with these numbers the shelf holds 99% of all sorts of a part, so it simply *is* the complete list, and trying the list needs no shelf at all. With K = m = 100 all three parts are there in 25% only.

**Where it breaks.** Each part must be checkable by itself. If only the whole answer can be checked, the tries multiply (c candidates for each part: c^P instead of c·P). So the question for a test is not *can parts be combined* but **how much of a part can be checked before the others are there**. In [the partner family](../foundations/H1/WHO_IS_THE_PARTNER.md) parts can be: 100 problems with 10 different second parts cost 430 readings instead of 700, once it is known which belong together.

**Nearest tried.** CHAIN1 (two notes are combined only when the model is *told* that pieces can be exchanged; the layer tried a complete list), STUDY1 and BOXES (pieces kept and combined, 40 of 40 for two pieces truly found), X5 (two parts joined). *Different now:* the search goes by what is **missing** in the problem, part by part, and the price of a check on a part is the thing varied.

~~**Cheapest test.** No language model: puzzles by lot with P parts, the share s of a part that can be checked alone as the dial.~~ Not needed: the formula below answers it.

## Worked out (17:06, [table](../../results/BY_PARTS/parts.txt), `experiments/skip/by_parts.py`; formula and draws by lot agree; not reviewed)
Checks for one part that can be checked by itself, until the right sort is found. Finder quality = chance that it puts the right sort before a wrong one (.5 = guessing). Looking itself is not charged.
|sorts K|topics on the shelf|part is on the shelf|no shelf, try the list|finder .5|.69|.92|
|---|---|---|---|---|---|---|
|20|100|.99|10.5|10.5|6.9|2.6|
|100|100|.63|50.5|50.5|43.0|33.8|
|100|400|.98|50.5|50.5|32.4|10.4|

1. **A shelf without a finder that sees the part is worth nothing** against simply trying the list, however many half links it holds, *if all sorts are equally likely* (if not, counting how often a sort occurs on the shelf already helps).
2. So combining parts is not where the gain comes from. It comes from *how well the finder ranks for one part*, on a shelf that holds the part. THREE1 is a warning: which rule holds was seen at .65 to .69, the kind at .92.
3. **Not covered:** sorts that nobody can list beforehand. There the shelf would *supply* candidates instead of ordering them. That is the case closest to what the owner means, and the one worth testing.

**Next test, not registered:** a problem with one part missing and no list of possible sorts; notes ranked for that part; rivals: notes by lot, the solver's own ideas. Everything in the bill.
