# SWITCH2: does one influence ever decide the close calls? Forecast from the cost formulas alone
Registered 31 December 2026 (Windows PC, branch pc2/start), **before any of these problems was run on a real file**. Only random numbers and made-up cases were used to test the programs. Question: VC, second half. By Claude.

Nearest tried: [SWITCH1](../../results/SWITCH1/READING.md), different now: ten new problems, forecasts from formulas instead of a practice run, two ways of counting that must agree, races within 10 steps left out, a stricter rule for "switch" that my two earlier traps cannot pass, near-copies of files left out. Theory: [LAW_AT_THE_TIE](../foundations/H1/LAW_AT_THE_TIE.md).

## What the theory says beforehand
Costs are sums of parts that grow with several sizes. One influence keeps deciding close calls only if it outweighs all others together **and** close calls still happen. That needs a coincidence: the rest must be able to almost cancel it but never to overturn it. Nothing in the ten formulas arranges this. **Theory forecast: no SWITCH among the ten.** One confirmed SWITCH refutes this sentence.

## Problems ([problems.py](../../experiments/SWITCH2/problems.py)) and forecasts
| Problem, first / second method | Cost formulas, roughly | Count B differs by | Forecast |
|---|---|---|---|
| three tables: (AB)C / A(BC) | pqr+prs / qrs+pqs | zeros skipped | BALANCE .85 |
| sums of stretches: plain / running totals | changes + stretch / 2·asked + changes·(n−place) | writes paid, table built | BALANCE .85 |
| first repeat: each against all before / sort and scan | t²/2 / n log n | moves of the sort | BALANCE .75 |
| long numbers: school / Karatsuba | ab / shorter^.58 · longer + additions | products cost double | BALANCE .7 |
| many lookups: scan / sort, then halve | asked·n·c / (n+asked) log n | moves of the sort | BALANCE .85 |
| code a text: equal lengths / Huffman | n·⌈log₂ letters⌉ / n·H + 8·letters | table half as dear | BALANCE .75 |
| word list: letter tree / sorted list | (w+k)·length / (w+k)·log w·(1+shared letters) | new nodes, moves | BALANCE .75 |
| list that reorders: never / found item to the front | rank by first appearance / rank by last use | one write per move | NOT SEEN .4, BALANCE .3, ONE-SIDED .3 |
| powers: bit by bit / byte by byte | ones among the bits / 254 + bytes not zero | squaring costs .8 | BALANCE .8 |
| shortest ways: list / heap | n²/2 + roads / roads + pushes·log | full scans, pushes | BALANCE .75 |

Overall: no SWITCH in the ten .85. Of the usable problems more than half BALANCE .75. Gates pass .9. At least five usable .85.

## Material and rule ([judge.py](../../experiments/SWITCH2/judge.py))
Installed system files of 8 to 16 KB (FILEWAYS used 64 KB and more, SWITCH1 16 to 64). 30 questions of every problem per file. Learned on one half of the files, judged on the other. A file sharing over 30% of its 16-byte windows with files kept before is left out. One run; no practice look.
- D = log2 of the cost ratio, races within 10 steps left out. ONE-SIDED: one method wins over 70% within |D| ≤ .4. TOO FEW: under 100 close calls (|D| ≤ .025).
- K = 2 × balanced accuracy − 1 of the best single influence, learned afresh per ring. 1,000 draws of whole files.
- **SWITCH**: the influence is right in over .7 of the cases (lower 95% limit) both when it says "first" and when it says "second", within 1.7% and also from 1.7 to 7%; room ≥ .2. BORDER: the same with room < .2. **BALANCE**: inner K below half of outer K (95%) and its lower limit ≤ .1. NOT SEEN: outer K not clearly over .2. Else UNCLEAR.
- A problem gets a verdict only if both counts agree. Usable: neither count ONE-SIDED or TOO FEW. At least five are needed.
- **Reading:** "one influence usually decides" if more than half of the usable are SWITCH; "balance is usual" if more than half are BALANCE; else "neither is the rule". Any SWITCH or BORDER is named.

**Departure from the review of SWITCH1.** It asked that answers at which one method can never lose be left out. A full switch *is* two such answers, one for each method, so that would forbid what is looked for. Instead both calls must be right; one such answer alone no longer passes.

**Gates.** Nine made-up cases ([made_up.log](../../results/SWITCH2/made_up.log)): two switches, one border, two balances and nothing must be named right; two kinds of near-ties by chance and "one way never wins in a quarter of the questions" must not be called SWITCH. No shuffled control may show knowledge. If a gate fails, nothing counts.

## What this cannot show
The problems, methods, counts, sizes and influences are my choice, so shares do not carry over to the world. An influence I did not list can still decide. Agreement supports LAW_AT_THE_TIE on real counts; it is no evidence for VC.

## Addition after run 1, before run 2 (31 December 2026)
**Run 1 did not reach its own floor:** 4 usable problems, 5 needed ([test.log](../../results/SWITCH2/test.log)). It stays "too few problems". Gates passed, no SWITCH in any count. Seen: which verdicts came out. Three problems lacked close calls narrowly in at least one count (sums of stretches 73 and 78, many lookups 67, word list 69; 100 needed).

**Run 2, the only extension:** the same files, halves, counts and judge, not one line of the rule changed; **new questions only**, 90 per file by another seed, run 1's questions not reused. "Shortest ways" is left out (3 and 0 close calls). "First repeat" (1 and 1) stays in and will be too few again. The decision to extend was made on numbers of cases, but after seeing the verdicts, and the files are no longer unseen. Whatever comes out, there is no run 3.

Forecasts: gates pass .9; at least five usable .75; no SWITCH .93; more than half of the usable BALANCE .55 (long numbers and code a text stand in the way).
