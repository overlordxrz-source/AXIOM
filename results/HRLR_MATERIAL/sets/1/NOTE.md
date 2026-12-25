# Note (model and forecast written before any run)

## Model (probit, exact in points)
Kind k, arm a: true rate q_ka = 0.45 + lead_a + e_ka. e_ka independent between arms, SD 10/sqrt2 = 7.07 points, `nothing`, `random`, `false`
included, so that EVERY pair of arms has a true lead with SD 10 points over kinds (this is what the sheet says; for differences it is the only
such structure). Leads over `nothing` then correlate 0.5.
Problem i, arm a, draw j: right if  z(q_ka) + sqrt(D) b_i + sqrt(T) u_ia + sqrt(1-D-T) eps_iaj > 0, all standard normal, z = inverse normal.
D = difficulty shared by all arms, T = how the text suits the single problem (stays the same when the question is asked again), rest = luck of the draw.
Because the three parts sum to variance 1, the mean rate is exactly q_ka: no recalibration, leads are true points.
Base: D = 0.6, T = 0.1, luck 0.3; spread 10. Variants: D 0.3 / 0.8; T 0 / 0.3; spread 5 / 20; leads together or not; kinds of unequal difficulty.

## Forecast (before running), kinds for 1 problem 1 answer -> 8 problems 4 answers
A 710 -> 55; B 1590 -> 120; C about 2900 or over 3000 -> 215; D 1020 -> 75; E 700 -> 55; F 1100 -> 85.
Stop where a pass is wanted: under 1% at the answer. Biggest mover: D (shared difficulty) for few problems, spread for many problems.

---
# Results (written after the runs)
Smallest number of kinds for the wanted verdict in 8 of 10 runs, base world, right/wrong answers (6,000 search + 6,000 fresh runs per cell; error about +-3%)

|case|1 answer: 1 / 2 / 4 / 8 problems|4 answers: 1 / 2 / 4 / 8 problems|
|---|---|---|
|A|700 / 361 / 197 / 109|276 / 148 / 87 / 56|
|B|1270 / 652 / 352 / 201|484 / 270 / 157 / 101|
|C|2399 / 1224 / 652 / 371|924 / 507 / 292 / 187|
|D|685 / 357 / 192 / 108|262 / 144 / 84 / 54|
|E|810 / 417 / 226 / 127|311 / 170 / 100 / 65|
|F|1138 / 587 / 315 / 175|437 / 242 / 141 / 91|

- Wrong verdicts at that number: A undecided 17%, open 3%, stop 0.3%. B open 19%, undecided 1%, stop 0.1%. C open 18%, stop 1.3-1.9%. D open 18%, undecided 0.6%, stop 0.
  E and F undecided 19-20%, pass 0.2%, open 0.1%.
- A wrong stop is most likely in case C with FEWER kinds than needed: about 5-6% at roughly half to 70% of the needed number (highest value over a grid, so slightly flattered upward).
  A, B at most about 0.5%, D under 0.1%.
- One number for all six cases is case C's; there A, D, E, F are right in 98.7-100% and B in 97-98%.
- Same number of answers asked: more problems beat more answers (C: 8 problems x 1 answer 371 kinds, 2 problems x 4 answers 507 kinds).

What moves it: see t4_sens_*.out (all 48 cells x 15 worlds). Case C, 1/1 and 8/4 (base 2399 and 187):
D .3: 3179 (over 3000) / 202; D .8: 1728 / 182; D 0 (contradicts the sheet, outer limit): 3921 (over 3000) / 224; T 0: 2392 / 153; T .3: 2392 / 264;
spread 5: 2348 / 125; spread 20: 2558 / 426; leads independent: 2440 / 256; together: 2283 / 128; all bad: 3255 (over 3000) / 481; all good: 1649 / 74.
The three "over 3000" were confirmed with right/wrong runs at exactly 3000 kinds (pass 0.67, 0.77, 0.77).
With 1 answer, T makes no difference at all: one draw cannot tell "the text does not suit this problem" from bad luck.

Checks: t1 (leads 0: 2.5% per comparison; big leads: always pass; package = unpaired: open 97.6%, pass 2.4%; near only: stop), t5_single (formula),
t3 (bell-curve method against right/wrong: ratio 0.98-1.02 in 48 cells), t5_var (81 variant cells: mean 0.800, range 0.787-0.823), t5_shape (other world shapes).

Forecast scored: A 710->700 hit, B 1590->1270 too high, C "2900 or over 3000"->2399 too high, D 1020->685 too high (I forgot that `far` alone is a second way to pass
and both routes help), E 700->810 too low, F 1100->1138 hit. 8/4 column: 55/56, 120/101, 215/187, 75/54, 55/65, 85/91. Biggest mover: as forecast.

Limits: D and T are guesses, not measured. The sensitivity table comes from the bell-curve method; only cases A, C, E at 1/1 and 8/4 were re-run with right/wrong answers there.
Kinds and problems are taken as independent draws. Leads are exactly the sheet's numbers.

## Corrections (2026-12-25), added after a second look, the text above is left as it was
- WRONG above: "Biggest mover: as forecast". Over the ranges tried it is D (shared difficulty) with 1 answer and 1-4 problems, T (text fit) with 4 answers and 1-2 problems,
  spread with 8 problems (and with 4 answers and 4 problems, T close behind). The forecast had missed T. Per cell: t7_rows.out. The ranking depends on the ranges chosen for D, T and spread.
- MISSED forecast, left out above: "wrong stop under 1% at the answer" fails for case C (1.3-1.9%); it holds for A, B, D.
- Error is nearer +-4% in kinds: fresh runs at the chosen numbers gave 0.789 to 0.822. B's wrong stop at the answer is 0.0-0.2%, its peak with fewer kinds 0.6%.
- Planning with the base numbers in a worse world lands in the zone where a wrong stop is likeliest: case C, D 0, 3000 kinds: stop 6.3%.
