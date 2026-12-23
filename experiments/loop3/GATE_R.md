# Loop 3, gate R: does *reduction* help? (rule written 23 December, ~01:35 GMT, before any number)
**Idea.** Not "which old fact was used" but "which map carries this problem into a field where it is already easy". In the library such maps are visible without names: a symbol φ is
- **faithful** if a known fact says φ(a) = φ(b) → a = b (or the same with "if and only if");
- **structure-preserving** for an operation if a known fact says φ(op(…)) = something about φ of the parts (a *carrying law*), or restates a relation through φ.
Example found by the pattern, not by name: turning a bit vector into a number. This definition of "structure-preserving" is supplied by me; the maps and laws are found in the facts known *before* the problem.
**Development field numbers only** (integers, bit vectors, bounded numbers; old field: natural numbers). Problems: X18's scored problems that have at least one faithful map for one of their rare symbols and at least one carrying law for an operation they contain. No human proof is used as memory by any arm. Real engine, real tries, equal number of tries (2) and facts (64) in every arm.
|arm|a try|
|---|---|
|**A, direct**|the 64 facts that resemble the problem most; second try: the next 64|
|**R, reduction**|apply the faithful map, rewrite with up to 24 carrying laws, then finish with facts that resemble the *translated* problem; second try: the second map|
|**F, flat**|the same facts as R, but no reduction step: facts only|
|**W, wrong laws**|as R, but the carrying laws are those for operations that do *not* occur in the problem|
Every try ends with the same three finishers as before.
**Rule.** Reduction has room if R closes at least 1.25 times as many problems as A, and more than W, both with intervals (files resampled) above 1 and 0. "The step matters, not only the facts" if R also beats F. Also reported: closed by R and not by A, which is what running it beside would add.
**Procedure.** 40 problems to debug (seed 0), never scored; then 240 others (seed 1), once.
**Forecast.** Applicable to at least 40% of number problems: .5. R/A at least 1.25: .4. R beats W: .8. R beats F: .5. R adds at least 5 points to A: .55.
**What a pass would mean.** Moving problems between fields by structure-preserving maps saves real tries here, with maps found by a supplied pattern. It would not show that a learner discovers the idea of such maps, nor progressive gains.

## Changes while debugging (40 problems, seed 0, never scored), before the count
1. A map is applied to an equation only if it starts from the kind of thing the equation is about (found in the statement, not by name). First version also used maps in the wrong direction.
2. Each try is run as three separate finishers with their own limits, because one that runs out of its limit ended the whole chain.
3. `try a; b` had swallowed the rest of the line, so the reduction step had never run. Fixed with brackets.
4. Facts that a finisher cannot take at all (218 of 3,858 for grind) are left out for that finisher, in every arm.
5. The check for outdated names is switched off (it crashed and was slow).
Applicable: 1,876 of 4,205 number problems, 45% (forecast "at least 40%", .5: hit).
**Debugging result (never scored):** 40 problems, direct 23, reduction 27, flat 28, wrong laws 25. Rule, arms and forecasts are left as they are. The finisher `grind` brings built-in procedures for linear arithmetic and rings; this is supplied knowledge, the same in every arm.

## Declared 23 December, 02:02 GMT, while the count runs and before any of its results was looked at
Looking into the 182 closed tries of the *debugging* problems showed: all pass the kernel, but most proofs by `grind` go through its built-in translation of natural and bounded numbers into integer arithmetic (`Nat.ToInt…`, `Int.Internal.Linear…`). **That is itself a reduction through structure-preserving maps, supplied by the engine's authors.** So with `grind` every arm, also "direct" and "wrong laws", already reduces, and the comparison says little.
- **Main reading: unchanged,** all three finishers, by the registered rule.
- **Second reading (declared now): simp and elim only,** the finishers without a built-in reduction. Same rule. Forecast: R/A at least 1.25 there: .6; R beats W: .75; R beats F: .55.
- **Leak filter, both readings:** a closure counts only if its proof passes the kernel and uses no theorem declared at or after the target, apart from `grind`'s own internal theory. Reported before and after the filter.
