# STUDY1: the system finds its structures itself, keeps them, and opens machines of a new kind with them (small, exploratory; 26 December 2026)
*Second half of BOXES, same approval. Fixed at 22:17, before any study try and before the first count of [BOXES](BOXES.md) was read.*

**Nearest tried:** [BOXES](BOXES.md), [X6_reuse](../reviews/REVIEW_X6_reuse.md), [EXTEND1](../../results/EXTEND/READING.md), [MAPS1](MAPS1.md), different now: in BOXES all structures were handed over in notes. X6_reuse: a pattern remembered *whole* cut the tries 13 to 33 fold, but we had put it in, and correct *pieces* were never tried; here pieces are. EXTEND1: the system made its own helper, inside our search language, and a plain rival did better. MAPS1: experience paid, taking stored rules apart did not (there an edited whole rule did as well; so *the layer without combining* is a rival here). New: **no note, no method and no list of ways of looking is supplied**; what the model finds on one machine is checked by a program, kept as a runnable structure, and used on machines *no one has seen in that combination*.
**Which question:** HRLR, and the line in our table "never done: one run in which a system finds the link itself, throws out a false one and solves something with it". **Rival explanations:** the solver would open the new machines without the stored structures (known from BOXES, *bare* and *without*); stored finds help only on machines of exactly the same build (then no link between kinds, just memory).

## Course
1. **Study.** Five machines, one per build of BOXES, fresh constants, no story. All 4,096 strokes are open (charged as 4,096 tests each). Claude Haiku, without project text, up to **three separate tries** per machine, looks for the rule and writes it as look / slots / learn / move. A program accepts it only if it foretells all 4,096 strokes with at most 64 learned entries. Of several accepted ones the first counts.
2. **The space** holds the accepted structures, nothing else.
3. **New machines, 24 tests,** by the layer of BOXES, unchanged: (a) same build, fresh constants; (b) **a way of looking from one studied machine with a way of moving from another**, never seen together; (c) machines with a piece that was not found; (d) broken twins of a and b; (e) lawless. 40 machines per pair.
4. **Rivals:** the layer without combining; the plain model with 24 tests and its own accepted finds as *text* on the shelf, 8 machines of kind b, compared with the layer on the same 8.

**Supplied by us:** the form "a way of looking and a way of moving with few entries", the test by foretelling, a world in which few pieces recur in new combinations. **Not supplied:** any way of looking, any way of moving, any example of one except the toy of the instruction (times five; flip fixed binary digits), which occurs in no machine.

## Reading
- **A first complete loop** (finds, keeps, links across kinds, rejects, solves) if at least two studied machines were found, which give at least one new pair, and on fresh machines: a and b right in at least 80% each, c, d and e refused in at least 90% each, and *without* in BOXES is at most 5 of 10.
- **Found but not carried:** a at 80% and b below. Then a structure was found only up to what its own machine can show (two ways of looking can be equally good for one way of moving and differ for another). That would be a finding of its own: *the best view is fixed only as far as the problem at hand can tell views apart.*
- **Not found:** fewer than two. Then this model does not find structures itself here; nothing follows about HRLR, and a stronger model as finder is the next step.
**Forecasts:** logged in the ledger before the first study try. Exploratory; nothing here is called established before a second, registered run.

## A fairer rival (26 December 2026, added after the hint control of BOXES, before any clean study try was read)
In BOXES the plain model opened 0 of 8 two-note machines without and **7 of 8 with one sentence saying that machines mix two trades**. The layer has that form built in. The text rival of point 4 as first planned would therefore lose for lack of one sentence, and the layer would look better than it is. **It now runs in two arms on the same 8 machines:** (i) its own finds as text, as planned; (ii) the same and the sentence. *The layer counts as adding an ability only if it beats arm (ii) by at least 3 of 8;* otherwise what it adds is the form, a lower price and refusal, and that is what will be said. The rule for "first complete loop" is unchanged. Even if it is met, the form itself was supplied by us, so the open question moves one step up: **can a system find the form itself, "these worlds are put together from pieces that can be exchanged", from several opened machines?**

## Result (26 December 2026, 23:28; not reviewed)
15 clean tries, no call for help, no look at the key or the sources ([finds](../../results/STUDY1/finds.json), [read](../../results/STUDY1/read.txt)). The program accepted 6 of 15 finds: mirror+steady three times, crossings+jump twice, grid+jump once. Heap+belt and street+digits: nothing in three tries each.

|fresh machines, 24 tests|right|UNKNOWN|wrong|limit|
|---|---|---|---|---|
|a same build, fresh constants|80 of 120 (**66.7%**)|40|0|80%: **missed**|
|b new pair (mirror + jump)|40 of 40|0|0|80%: met|
|the same, layer may not combine|0 of 40|40|0||
|c a piece is lacking|-|519 of 520|1|90%: met|
|d twins, e lawless|-|280 of 280|0|90%: met|

**By the rule: "first complete loop" is not met, because of a. It stays not met.** None of the other two named readings fits either (I had not foreseen this case). Looked up afterwards, find by find on 100 fresh machines of the same build: five finds foretell 100 of 100, **the sixth (grid+jump) 0 of 100**. ~~It is not a structure but a memory: its~~ *It is a true structure with 15 constants of its one machine written into the program (review: with these learned instead, it fits 100 of 100 sisters, 32 entries): its* "way of looking" contains a list of 15 numbers read off that one machine (`J = [0, 2, 13, ...]`), so it is right on all 4,096 strokes of the machine it came from and on no sister. My acceptance test let it through: it asked only for few *learned* entries and did not count what was written into the program. The layer did no harm with it (UNKNOWN 40 of 40).
**What may be said:** on two of five builds the model found the true structure itself, and with these two finds alone the layer opened all 80 sister machines and all 40 machines of a combination nobody had shown. *(In that run all three finds were in the space; the reviewer repeated it with the two alone: 200 of 200.)* That is one new pair in a world whose form we supplied; both true finds (reversing binary digits, Gray code) are textbook tricks that the model knows from its training, ~~so "found" means *recognised unasked*, not invented~~ *so "found" means *recognised without being named, after being told that a second numbering exists*, not invented*; the two less usual ones (triangular numbers, up one side and down the other) were not found.
**What it teaches:** fitting one case completely, even all 4,096 points of it, ~~does not tell a structure from a memory; a second case with other constants does.~~ *does not show whether constants of that case were written in; a second case does.* The test for the next version is therefore: ~~*accepted only if it also foretells a sister machine it was not made from.*~~ **a find that fails on a sister machine is first reread with its written-in constants made learnable, and dropped only if that fails too.* The test I had proposed would have thrown away a right idea.* This changes nothing about the result above.

**One thing to disclose:** a street+digits try listed the running processes twice to count its own (`ps aux | grep -c`); it printed only numbers. By the stricter rule of BOXES it would be void; it found nothing. A repeat could not change the reading: with a fourth true find cell a would be 75% at most.

## The text rival, details fixed before it runs (23:33)
STUDY1 gave a single new pair, mirror + jump, and this is **the very pair the plain model also missed with the hint** (BOXES machine 17: UNKNOWN three times out of three). So:
1. A win of the layer here speaks **for this pair only** and is read next to the 7 of 8 of the hint control.
2. A likely cause is known: under *mirror* all numbers below 256 use one and the same entry of the jump table; the model tests small numbers, the layer tests at random and then asks for missing entries. For every failed try `was_it_there.py` says whether its own tests held the form (then it was not seen), and whether entries were missing (then it tested in the wrong place).
3. Shelf in both arms: all three accepted finds, the false one too, in the model's own words (`rule`), not as programs, because the program text shows the form. Fresh machines, 24 tests, the layer on the same eight.

## The text rival (26 December 2026, 23:49; not reviewed)
|the same 8 fresh machines, mirror + jump, 24 tests|right|true pair worked out, but entries missing at the end|wrong|
|---|---|---|---|
|plain model, its own finds in words|2 of 8|1|0|
|the same and the sentence|3 of 8|**5**|0|
|layer v0 with the same finds|**8 of 8** (60 of 60 runs with other seeds, counted by the [review](../reviews/REVIEW_NIGHT1.md); my own 10 have no log)|-|0|

([tries](../../results/STUDY1/rival.txt), commands clean.) **By the rule fixed beforehand the layer leads by at least 3 and so "adds an ability", for this pair only.** What the ability is, is not what the rule had in mind: with the sentence the model worked out the true pair in **8 of 8**, without it in 3 of 8. It then lacked entries, because about half of its tests went to small numbers (~~most~~; 63 of 119 in the five failures, [review](../reviews/REVIEW_NIGHT1.md)), which under *mirror* all use one entry. The layer tests at random and then asks exactly for the missing entries. **So the lead is in what to ask next, not in seeing or joining the structures**, *once the sentence is given; without it the pair was worked out in only 3 of 8.* Telling the plain model to spread its tests was not tried, but would not be enough: 24 random tests hold all needed entries in 3% of cases (computed by the [review](../reviews/REVIEW_NIGHT1.md)); what helps is asking for the missing ones.
(The column "worked out" is my reading of the model's own words, not a program's: it counts when the answer says that in the bit-reversed numbering the step depends on the last hex digit, or on the top four bits of x, which is the same. Counts of this column corrected at 23:49; a first, hasty version said 2, 4 and "7 of 8".)
