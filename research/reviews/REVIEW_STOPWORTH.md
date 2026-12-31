# Review of WORTH_WHEN_STOPPING (31 December 2026)
One fresh agent, not a human expert. Programs and logs: [results/STOPWORTH/review](../../results/STOPWORTH/review/).

**Verdict.** The limit rule survives my attacks. The headline and the main VC conclusion are **false**: a relation that says only how close the call is can save a fixed share.

## What falls
**1. "Saved only by a relation that still names the winner in close calls."** Tell |d| exactly, nothing about the sign (flat f):

|price|10⁻³|10⁻⁵|10⁻⁷|limit|
|---|---|---|---|---|
|tries saved|2.7|20.5|119.2||
|share of bill|13.9%|17.1%|19.4%|about 21%|

Close calls, |d| ~ c^(1/3), carry the bill; there |d| tells whether to quit at once.
- "Is |d| < c^(1/3)?": 6.2% at 10⁻⁶, limit about 6%.
- A *fixed* relation (is |d| in an even or odd factor-8 band?), right 9 in 10: 4.3% at 10⁻⁶, varying with price.

The warning was there: the background note quotes 2.7 and 7.7 for "|d| told exactly", its review 13% for size within a factor 4. Only one *fixed* threshold gives log(1/c).

**2. The table needs two answers, both possible at a tie, and 0 < f(0) < ∞.** "Names the winner for certain with chance .4|d|^k, else silent" saves 2.3, 4.3, 7.2, 11.1 tries (k = 1) and 1.1, 1.9, 2.9, 4.1 (k = 2) at 10⁻³ to 10⁻⁶: no fixed number. For f ~ |d|^β the border is (1-β)/2 (derived, not run).

## What holds
- **Derivation.** 0- is the hardest rival in the limit if every answer keeps a positive, settled chance there. For k > 1/2 close calls add order c^((2k-1)/3), which vanishes, so exchanging the limits is sound here (argued, not proved).
- **Figures.** 45 cells of main.log repeated with my program: all agree to the printed digits.
- **Worth is bill, not tries:** at 10⁻⁵, k = 1 saves .82 tries but loses .17 more.
- **Size with errors arrives**, but like 1/√log(1/c): questions just past the threshold look like those below it. Runs to 10⁻¹⁴⁰ extrapolate to 2.40 and .466 (foretold 2.419, .466).
- **The k = 1/2 reason is right.** Leading correction (1 + Γ(2.5)/√(2 log(1/c)))²: +.76 at 10⁻⁷, exact +.727.
- **k = 2 wavers because tries are whole numbers:** within one tenfold it swings from .08 to .14. One price per tenfold could not test "rising".

## Forecasts
Unchanged since both commits; misses are disclosed. But:
- The stated chances are never scored: four of six bets failed (three growth numbers, peaked k = 1/2, (A), (B)).
- "Held" for k = 1/4 is easy: 15% admits any k from .16 to .36.
- (A) has no close calls, so it does not test the border. With close calls k = 3/4 is above its limit and still rising.

## Sentences to change
1. "A fixed *share* of the work is saved only by …" -> "A fixed *share* is saved by a relation that still names the winner in close calls, or that tells how close the close calls are."
2. Table: head it with the conditions of point 2. "tells only how much is at stake, with errors" -> "tells whether |d| is above one fixed threshold, with errors". Add: "tells |d| at every scale: a fixed share".
3. "only like 1/log(1/c)" -> "like 1/√log(1/c)".
4. Strike "With one preset number of tries, structure could save a share in two ways" through "who stops when sure." -> "Both ways remain: knowing the winner in close calls, or knowing which calls are close. One fixed threshold saves at most about log(1/c) tries."
5. "Over many easy questions that can be most of what is saved." -> "In the limit |d| > 1/2 gives 87% of the saving for k = 2, 49% for k = 1, 28% for k = 3/4; as a share of the bill it all vanishes."
6. HRLR -> "Per question, a doubtful link is worth the average of its evidence over one try's, if finite. A link used often earns this each time, so compare its cost with the sum. If the average is infinite, the worth grows with the stakes." Strike "however large the stakes, unless …".
