# SWITCH2: first reading (31 December 2026, before review)
Registration: [SWITCH2.md](../../research/preregistrations/SWITCH2.md). Raw: [run 1](test.log), [run 2](test2.log). data2.npz (19 MB) is not in the repository; rebuild with `problems.py OUT.npz more`; sha256 94c53dce7018554a190d7c6452a64c68dab455507b3f24a3e105c164d11d13df.

**Run 1: too few usable problems** (4, five needed). No SWITCH. **Run 2, the one registered extension (new questions, same files, same rule): "balance is usual"**, 4 of 7 usable; no SWITCH and no BORDER in either count of any problem. Gates passed both times. The theory's forecast, no switch among the ten, was not refuted.

| Problem | Forecast | Run 1 | Run 2 | One influence: far → within 1.7% (count A / B) |
|---|---|---|---|---|
| three tables | BALANCE | counts disagree | BALANCE | .25 → .03 / .24 → .01 |
| many lookups | BALANCE | too few | BALANCE | .54 → .13 / .58 → .02 |
| word list | BALANCE | too few | BALANCE | .62 → -.03 / .69 → .06 |
| list that reorders | NOT SEEN .4, BALANCE .3 | BALANCE | BALANCE | .80 → .01 / .79 → .00 |
| powers | BALANCE | BALANCE | UNCLEAR | .99 → .14 / .96 → .14 |
| code a text | BALANCE | counts disagree | counts disagree | .73 → .09 / -.24 → .16 |
| sums of stretches | BALANCE | too few | NOT SEEN | .17 → -.01 / .18 → -.04 |
| long numbers | BALANCE | one-sided | one-sided in A | does not count |
| first repeat, shortest ways | BALANCE | too few | too few / left out | do not count |

Three of ten problem forecasts came true in run 2 as BALANCE; the general forecast (no switch) held.

**My reading.** In the seven usable problems no single listed influence decides the close calls. Even where one influence is almost everything when the race is clear (powers, .99), it is worth little within 1.7% (.14). This is what LAW_AT_THE_TIE says about sums of smooth parts.

**Not shown.** How common switches are elsewhere; influences I did not list; combinations of influences ("all together" still knows .97 in powers and next to nothing in the other balances within 1.7%); anything for VC.
