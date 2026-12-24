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

## 3. Second step, only if the device holds: a system that finds its own way of searching
Rivals to be named in the registration: the best known method without memory at the same total bill (both ends, peeling, plain look-up), stored finds plus editing, and a fresh system given the bill of the practice. **Payback:** cost of finding the better way, divided by the saving per later problem, must be reached inside one life.
