# Review of OTHERKIND (31 December 2026, independent reviewer)
Programs and logs: `results/OTHERKIND/review/`. The registered program reran with the same output. My own judge uses exact chances over all other objects; only starts are drawn.

**Verdict: the figures are right, the headline is too strong. "Refuted" holds on average for lines and orderings after 5 checks. Bytes is open and hides two opposite cases; tables say nothing.**

## What falls
1. **"Never clearly more than ten" is false inside bytes.** After 5 checks, homes .py and .json: one object of another kind minus ten home objects +.52 ± .12, worth over 50 (top of the scale). The seven binary homes: -.37 ± .14, worth 2.1. The 4.5 is a mixture. Weighted per pair, bytes beats ten after 30 (+.49 ± .13; after 5 open). Types merged into text and binary: text home over 50, binary home 0.7.
2. **The bytes result is nearly one fact.** 134 pairs hold on all text objects, and every object refuting them has a byte over 127. Most involve `cap` or `signed`. The 7,436 pairs after 30 are about 148 different pairs counted repeatedly.
3. **The rule counts silence as refutation.** Bytes (open) and tables (too few) both count against the statement.
4. **The ranges are too narrow.** They redraw chains and starts, not functions, file types or objects. With those left out in turn, lines after 5 is roughly 2.4 [1.2, 4.6], still below ten. Lines after 30 is no longer clearly below ten (-.03 ± .08); without .inf its worth falls from 5.9 to 2.6.
5. **C was tested bluntly.** One drawn object per start adds noise, and "ranges apart" ignores shared starts. On the same chains and starts, worth grows from 5 to 30 by 2.5 [2.1, 3.1] in lines, 1.6 [1.2, 3.4] in orderings (few pairs), 3.3 [1.0, 17] in bytes. So C is testable, and growth is visible for these file types. Not secured for others (lines: uncertain by a factor 3.6 across types), and found after the fact: C stays "not shown".
6. **Power was shown for easier worlds:** 300 chains, 60 independent traits, homes all alike. With 60 chains, medium difference, after 30, the judge finds BEATS TEN in 4 of 8.

## What holds
- Functions, coding, merging: 60 chains per world recomputed, no error. With kinds shuffled my worth is 1.0 wherever pairs survive: the measure is fair. (The registered gate had only four usable tests of eight.)
- Main figures after 5, mine (theirs): lines 2.4 (2.3), bytes 3.8 (4.5), orderings 1.1 (1.1), whole numbers 1.0 (1.0).
- Lines and orderings after 5 stay below ten whatever I changed: weights, one pair per chain, duplicates merged, rare failures dropped, any function or type left out; also with starts of 3 or 10.
- Registration was committed before the run and followed.

## A chosen other kind
Best kind picked on half of the chains, judged on the other half (same objects), after 5: lines 4.2 (by lot 2.4), bytes 11.9, splits 6.5 to 50 (4.3), orderings 1.5 (1.1). Lines after 30: 13.7 (5.9).

## Sentences to change in READING.md
- "is refuted for these worlds": write "is refuted by the registered rule; in substance, on average, for lines and orderings after 5 checks. Bytes is open, tables silent. For text homes in bytes, one binary object beats fifty more text objects."
- "There it is worth about two to five checks, not 'many'": write "On average two to five after 5 checks; in bytes this mixes about two (binary homes) with over fifty (text homes)."
- "only where the kinds really differ in what matters": add "(my explanation, not tested)". Strike "or orderings": .mui homes reach 3.0 there.
- "13.9 [2.6, 50]": write "13.9 [2.6, over 50], about 148 different pairs, 134 of them one fact".
- "growth not shown": add "by a blunt test; see review".

## One next step
List simple traits beforehand (byte over 127, leading space, ties). Predict: a new kind with a trait the home lacks is worth over ten, otherwise about one. Use new functions and file types; count home-trait cases, not pairs.
