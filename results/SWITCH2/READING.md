# SWITCH2: reading, corrected after [review](../../research/reviews/REVIEW_SWITCH2.md) (31 December 2026)
**After review: no switch was found, but the test could hardly have found one. "Balance is usual" is withdrawn. This line of tests is closed in this form.**
Registration: [SWITCH2.md](../../research/preregistrations/SWITCH2.md). Raw: [run 1](test.log), [run 2](test2.log). data2.npz (19 MB) is not in the repository; rebuild with `problems.py OUT.npz more`; sha256 94c53dce7018554a190d7c6452a64c68dab455507b3f24a3e105c164d11d13df.

**Run 1: too few usable problems** (4, five needed). No SWITCH. **Run 2, the one registered extension (new questions, same files, same rule):** ~~"balance is usual", no SWITCH and no BORDER in either count of any problem~~ the rule printed "balance is usual" (4 of 7), hanging on one problem at 70.03% against a limit of 70%: no finding. With files drawn again it comes out 49% of the time. No listed influence gave SWITCH or BORDER; the *number* of ones, which I did not list though my own forecast formula uses it, gives BORDER in powers (inner K .79 and .74). Gates passed both times. ~~The theory's forecast, no switch among the ten, was not refuted.~~ No switch in the seven problems that could be judged. Random smooth formulas give none in 200 either, so the theory was hardly tested.

| Problem | Forecast | Run 1 | Run 2 | One influence: far → within 1.7% (count A / B) |
|---|---|---|---|---|
| three tables | BALANCE | counts disagree | BALANCE | .25 → .03 / .24 → .01 |
| many lookups | BALANCE | too few | BALANCE | .54 → .13 / .58 → .02 |
| word list | BALANCE | too few | BALANCE | .62 → -.03 / .69 → .06 |
| list that reorders | NOT SEEN .4, BALANCE .3 | BALANCE | BALANCE | .80 → .01 / .79 → .00 |
| powers | BALANCE | BALANCE | UNCLEAR | .99 → .14 / .96 → .14 |
| code a text | BALANCE | counts disagree | counts disagree | .73 → .09 / not measurable: 0 cases on one side far out |
| sums of stretches | BALANCE | too few | NOT SEEN | .17 → -.01 / .18 → -.04 |
| long numbers | BALANCE | one-sided | one-sided in A | does not count |
| first repeat, shortest ways | BALANCE | too few | too few / left out | do not count |

Three of ten problem forecasts came true in run 2 as BALANCE; the general forecast (no switch) held.

**Reading after review.** In the seven usable problems no single listed influence decides the close calls; in the four balances it knows at most .25 there (upper limits). In powers, length knows .99 far out and .14 within 1.7%, while the number of ones still knows .79. ~~This is what LAW_AT_THE_TIE says about sums of smooth parts.~~ This fits LAW_AT_THE_TIE, as almost any smooth formula would.

**Not shown.** How common switches are elsewhere; influences I did not list; combinations of influences ("all together" still knows .97 in powers and next to nothing in the four balances within 1.7%, with this simple learner); anything for VC.

**Weak points kept in view.** The two counts are not always two tests: they name the same close winner in all cases of powers and about 84% of three tables. At 200 to 600 close calls an influence must be right about nine times in ten to pass. Run 2 used the same files after the verdicts were seen, so it confirms nothing. Count A charges Karatsuba for additions and school multiplication not.

**When to come back.** Only if the theory names in advance problems that *must* be switches (a yes-or-no property times an amount that can be small) beside problems that must not.
