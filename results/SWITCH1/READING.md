# SWITCH1: first reading (31 December 2026, before review)
Registration: [SWITCH1.md](../../research/preregistrations/SWITCH1.md). Raw: [test.log](test.log), [practice.log](practice.log).

**Outcome by the rule fixed beforehand: "both kinds occur, neither is the rule".** Both gates passed (six made-up problems right; no shuffled control showed knowledge). Six of seven problems count.

| Problem | Forecast | Test | One influence: far (74%) → closest (1.7%) |
|---|---|---|---|
| sort: merge / counting | BALANCE | BALANCE | .93 → .05 |
| common part: side by side / gallop | BALANCE | BALANCE | .48 → .03 |
| smallest k: heap / split | SWITCH | SWITCH, narrowly | .68 → .43 (k) |
| find in tree: level by level / deep first | SWITCH | SWITCH | .46 → .45 (depth) |
| find text: naive / skip | SWITCH | **UNDECIDED** (lower limit -.00) | .44 → .28 (first letter) |
| compare: greedy / matches | NOT SEEN | NOT SEEN | .19 → .07 |
| store a set: bitmap / gaps | ONE-SIDED | ONE-SIDED | does not count |

0 = a coin, 1 = always right. Second list (22 dependent pairs, description only): 9 BALANCE, 1 SWITCH, 2 BORDER, 2 MIXED, 3 UNDECIDED, 5 TOO FEW.

**My reading.** Real choices of both kinds exist in this set. In the balances the best single influence is worth a great deal when the race is clear and nothing when it is close, as LAW_AT_THE_TIE says. In the switches it stays worth about the same. The switches hang on whole numbers with few values (how many are wanted, how deep the thing lies). That last sentence was noticed after looking.

**Not shown.** How often either kind occurs outside my own choice of problems; anything about unrelated fields sharing structure; anything for VC itself.
