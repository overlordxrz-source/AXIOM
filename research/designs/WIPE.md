# The owner's wipe test: does a better way of finding remain after everything found is erased? (design, 25 December 2026)
*Owner's words: "whether a system can retain an improved ability to discover abstractions after every previously discovered abstraction has been removed", all costs charged ([message](../directives/2026-12-24_CROSS_ACCOUNT_CONTINUATION.md)). Earlier: MAPS1 (stored rules plus editing explained the saving; closed, not reopened), STRAT1 part B (withdrawn, peeling won).*

## 1. The point of the design
A gain on a new problem after the wipe can have **four sources**, and only the last is what the owner asks for:
|source|what survived|dies when|
|---|---|---|
|1. leftovers|the old finds, hidden in the kept state|the problem is new|
|2. habits about names|"this building part is used often"|the parts get new names|
|3. shape of the world|"solutions tend to repeat parts", true under any names|the new world has no such shape|
|4. a better way of searching|fewer steps per possibility, or many possibilities ruled out at once|does not die: it needs only that solutions are built from parts|

So the test has four conditions after the wipe: **old** problems again, **new** problems in the same world, **renamed** world (parts exchanged, shape kept), **flat** world (new parts, every solution equally likely).
**Proved, for the flat world:** if the solution is equally likely to be any of M possibilities and each step checks one of them, every order needs (M + 1)/2 steps on average, whatever was learned. *So a gain in the flat world cannot be a better order; it must come from checking more than one possibility per step.*
**Which level is wiped must be said.** If the better way of searching was itself found, it is an abstraction too. Wiping it as well moves the question one level up (what makes finding ways of searching cheaper?), with the same four conditions there. A claim always names the highest level wiped.

## 2. First step: is the measuring device right? (no learner yet)
World: 8 parts, solutions are chains of 6 parts (M = 262,144). Shape: parts drawn with shares proportional to 2^-j. Practice: 12 solved chains, then the wipe. Cost: steps, one per possibility tried in a one-way search (kind to the one-way search).
Systems with a **known** answer: *fresh* (random order); *leftovers* (old chains first, then random); *names* (order by part frequencies learned in practice); *shape* (order by learned share of "how many different parts", names ignored); *finder* (searches from both ends, 8^3 possibilities per side); *names + finder*; *leftovers + finder*.
**Reader, fixed now.** Mean cost of 40 problems per condition, divided by (M + 1)/2; below .7 = gain. Verdict = the last condition in the order old, new, renamed, flat that shows a gain: leftovers, names, shape, finder; no gain = none.
**Stop rule.** 100 lives per system. If any system is named wrongly in more than 5 of 100, the device is not used.
**Forecasts:** all seven right within the rule (.55); the weak point will be *shape* (.6, if any fails).

**Result of version 1: failed, not used** ([output](../../results/WIPE/device.txt), forecast missed). Six of seven systems were named right in 97 to 100 of 100 lives; *names* only in 68, taken for *shape* in 31 and for *finder* in 1. Cause: one renaming per life. In some lives the new names happen to fit the old habits (cost .14 to 1.86 of chance).

### Version 2 (written after version 1, before its own run; the only revision allowed)
*One change:* every problem of the renamed condition gets its **own** renaming, so luck averages out inside a life. Everything else stays: conditions, limit .7, reader, stop rule of 5 in 100. New random draws. Two harder systems are added: *names + shape* (true answer: shape) and *double* (random order, but rules out two possibilities per step: a finder that is only twice as good). If version 2 fails too, the device is dropped.
**Forecasts:** all nine within the rule (.75).

**Result of version 2: failed, the four-way device is dropped** ([output](../../results/WIPE/device2.txt), forecast missed). Eight of nine systems were named right in 97 to 100 lives; *names + shape* only in 46 (54 times "names"). Its habits about names mislead it so much in a renamed world that little of its true knowledge of the shape shows (cost .72 of chance, limit .7). *So one limit cannot take a mixed system apart into its sources.* No version 3.

## 2b. What is left: one yes/no question, resting on the proof
*Is any of the gain a better way of searching, and not a better order?* Ask only in the **flat** world. An order-only system, whatever it has learned, needs (M + 1)/2 steps on average there. Calculated, not tuned: the chance that it falls below .7 of that in the mean of 40 independent problems is given [here](../../results/WIPE/flat_numbers.txt) (about 4.5 in 10,000; with 10 problems already 5 in 100). In version 2 no order-only system did so in 500 lives, and all 400 lives of systems with a better way did, down to a factor of two. *This use was picked after seeing the runs; the proof was written before.*
**Limits.** It proves "more than one possibility ruled out per step", nothing about who found that way. It needs a world in which every solution can be made equally likely, and honest counting of steps: a system that hides work inside one "step" passes falsely.

## 2c. Where our own best system stands (on paper)
Listing 983,396 strategies found the search from both ends ([STRAT1](../../results/STRAT/READING.md), part A, 1.38 billion calculations, in a language that supplied the pieces).
- **Wipe the solved chains, keep the way of searching:** the gain survives in the flat world, by the count above. It pays back after about 10,500 problems with chains of 6 parts, 165 with 8, 3 with 10 (*calculated; assumes one calculation = one step and that the find carries over unchanged to these chains*). This is no triumph over known methods: search from both ends is in every textbook, and whoever has it from the start pays nothing.
- **Wipe the way of searching too:** nothing is left. The listing keeps no memory, so the next search for a way costs the same again. *The owner's question, taken at this level, is answered "no" for everything we have built so far.*

## 3. Second step (not started; the condition "device holds" was not met, only 2b can be used)
Rivals to be named in the registration: the best known method without memory at the same total bill (both ends, peeling, plain look-up), stored finds plus editing, and a fresh system given the bill of the practice. **Payback:** cost of finding the better way, divided by the saving per later problem, must be reached inside one life.
