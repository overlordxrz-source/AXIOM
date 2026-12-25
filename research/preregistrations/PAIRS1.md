# PAIRS1: how many loops need two extra running values, and how different are those pairs? (DRAFT, 25 December 2026, 07:05; binding only once the line "Registered" below is filled in)
**Permission.** One count, nothing else ([owner's yes](../directives/2026-12-25_YES_COUNT_ONLY.md)). No learner, no second count, no reopening of [WIPE1](../designs/WIPE1.md).
**Why.** The wipe test needs a field with at least 20 really different methods and with something to save. [Gate L1](../designs/LIFT.md) failed on loops that need *one* companion; that fail stays. Three quarters of the loops looked at then were not solved by any single companion ([WIPE, section 7](../designs/WIPE.md)). Nobody has looked at pairs.
**Known before, so no surprise possible:** the wide family holds 23,935 loops by the old way of telling them apart (found again exactly); by the way below 7,595 loops, 167 companions, 13,861 pairs. **No loop of the wide family has been given a label.** The program was developed on another family (items 0 and 1, four words) and on hand-made answers.

## What is counted
- **Loops:** the whole wide family, not a sample, so no luck of the draw. Items -1, 0, 1, 2; words add, max, min, els, mul, eq; a helper updated with at most one word, an answer updated with at most two. Loops with the same answers on every list of 3 to 6 items are one loop.
- **Companion:** a running value of its own (reads neither the loop nor the other companion), at most two words. **It may not grow like a power:** all values it can reach after 64 and after 128 items are listed exactly; none may exceed 4 x 2 x number of items. Plain sums and lengths are allowed, "write the whole list into one number" is not. *Limit:* this is checked at 64 and 128 items, not proved for every length.
- **Pair:** two different companions, order without meaning.
- **Enough:** the answer and the two companions of both pieces decide all three values of the whole. Checked (1) on *all* pieces of 3 to 5 items with every further piece of 3 items behind or in front (lists up to 8), (2) on 7,500 long pieces of 8 to 40 items with 8 further pieces of 3 to 5 items. One contradiction is enough for "no". A "yes" means "no contradiction found", it is not a proof.
- **Pieces have at least 3 items.** *Changed against the draft of 05:56, found while building:* with empty or one-item pieces a flag "is this piece empty?" counts as a companion, and many loops would "need two" only because of it. Shorter pieces can simply be read again.
- **Five labels, every loop has exactly one:** nothing extra; one companion; a pair; no listed pair; answer grows like a power (over 10^12 on some list of 256 items; such a loop carries the list in its own answer). *The fifth is new.* Those loops can never help a pass; they count in the denominator of D.

## The rule: pass only if all four are met
|   |asks|why|
|---|---|---|
|A|at least 20 loops of which no two are served by the same pair|draft of 05:56|
|**B**|**anchor number at least 20:** no set of fewer than 20 companions touches a valid pair of every rescued loop|**new**, before any label was seen. Astra (review of v2, section D) and I found separately that A can be met by one trick: 20 loops that all need the plain sum and one other thing each. In every earlier field two "different kinds" had nothing in common; with pairs, A alone would be easier than that|
|C|a random pair works for a rescued loop with chance below .01 (mean over these loops)|otherwise luck does it|
|D|at least 200 loops rescued by a pair, and at least 10% of (pair + no listed pair + grows)|enough to practise and to test on|

**Fail: the loop field is closed for good.** The verdict without B is printed beside it, so that everybody sees what the draft would have said. It changes nothing.
**What a pass would mean:** there is room for a test in this small language. It would say nothing about better discovery, HRLR or the Vagalinski Conjecture.
**Reported beside, no rule:** how many loops share no companion at all; how often the most useful companion takes part and how often it cannot be missed; tries until the first valid pair, drawn without putting back, averaged over loops (not 1 divided by the mean chance); pairs that fell only on long lists; how many pairs are the same as information.

## Controls (all must hold, otherwise no verdict)
Hand-made answers with known label: sum, largest item (nothing); best sum of a beginning, largest = smallest (one); first = last item, twice the sum = length, largest + smallest = 1 (pair); a bit drawn from the whole list, 20 kinds (no listed pair). Growth: 2v + x refused, v + x let through. 200 planted pairs all found. Short way of searching against trying every pair one by one: same answer (development family). Rule program: Astra's one-helper table must fail on B only; 25 separate pairs must pass; 28 pairs out of 8 companions must fail on B only.
**Program:** `experiments/pairs/pairs.cpp`, `pairs_read.py`, frozen with this text. **One run;** a technical failure is repeated once. **Afterwards:** a fresh agent recounts with its own program.
**Forecasts:** A .75, B .08, C .7, D .6, all four .05; verdict without B .35. *The odds I gave the owner were .3; B lowers them.*
**Registered:** (time, commit)
