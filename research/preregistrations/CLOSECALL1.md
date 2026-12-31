# CLOSECALL1: do real problems show which close calls are hopeless?
Registered 31 December 2026 (Windows PC, branch pc2/start), before any deciding file was read. Question: VC. By Claude.

Nearest tried: [FILEWAYS](../../results/FILEWAYS/READING.md), different now: that test asked "which calls are close?" of one pair of ways and failed on one-sided files, a rival who could not stop early, and a leaking control. Here: six pairs, each with a handicap that makes the whole material even, a rival who stops when sure, exact bills, other file kinds, and controls run first. [STOPWORTH](../foundations/H1/WORTH_WHEN_STOPPING.md) gave the reason to ask: on paper, knowing only how close the ways lie saves 14 to 19% of the bill. SWITCH1 and SWITCH2 stay closed: they asked who wins close calls.

## The race ([races.py](../../experiments/CLOSECALL1/races.py))
A question: on which of two ways do most pieces of this file go better? Six pairs on 512-byte pieces: **pack** (by repeats / by letter counts), **sort** (insertion moves / fixed number of tests), **guess** the next letter (by the one before / by the commonest), **reorder** (list in order of arrival / move to front), **store** numbers (as they are / as steps), **repeat** (scan for the first repeat / sort first). The handicap is the median over the deciding material, each kind weighing the same. d = share of pieces for one way minus share for the other, over 200 places. A try shows the winner on one piece drawn by lot and costs c; stop at any time; the worse way costs |d|.
Deciding: 15 file kinds not used in practice (bytecode, certificates, language, headers, setup, scripts, icons, fonts, letters, licences, descriptions, test tables, pictures, packs, policies), up to 100 files each.

## The judge ([closejudge.py](../../experiments/CLOSECALL1/closejudge.py))
Best plan by exact backward calculation; nothing is simulated. A relation changes only the belief before the first try. The rival believes the mix of all files he learned from. The *look* reads 25 traits from four other places of the file and sorts files into eight classes by foretold |d|; **only the size of d is told, not the side.** Free in the main figure.

**What decides, price c = 10⁻³, average over six races, ranges draw kinds and files again:**
1. **Other kinds:** learned on 14 kinds, used on the 15th. HELD if it saves at least 1%, lower limit above 0, and also something in close files (|d| ≤ .1). FAILED if the upper limit is below 1%, or nothing is saved in close files. Else OPEN.
2. **Own kind known:** learned on half of every kind, used on the other half; the rival learned from the same files. Same rule.
3. **Hopeless calls**, within question 2: saving in close files at least 1% of the bill, lower limit above 0: HELD; upper limit below 1%: FAILED; else OPEN.
Only question 1 bears on VC ("structure shared by unrelated fields"). Reported beside: prices 10⁻² and 10⁻⁴, look with side, text or not, kind alone, |d| known exactly.

## Can it come out either way? Checked first
[Made-up worlds](../../results/CLOSECALL1/made_up.log): traits foretell closeness alike in all kinds: question 1 HELD 9 of 9, questions 2 and 3 HELD 3 of 3. Weakly / differently in each kind / not at all / only the side: question 1 never HELD in 33, all FAILED; there questions 2 and 3 never HELD in 9 each. Of traits that differ from kind to kind the judge finds little even when the kind is known (.3 to .7%): **question 2 is a weak test there.**
[Practice files](../../results/CLOSECALL1/practice.log), 6 kinds, with a planted trait that tells |d|: error .05 HELD (+5.3%), .15 OPEN (+1.4%), .4 FAILED (-.6%). So only a fairly sharp sign of closeness is seen.
Practice without planting: 1 FAILED (+.1%), 2 HELD (+1.5%), 3 FAILED (+.4%). |d| known exactly: +20.9%.
**Changed on practice before this registration:** eight classes instead of four, a second learner beside the nearest files, the bar from 2% to 1%, and a fair rival in question 2 (without it the saving looked like 9.2%). First versions of the logs are kept.

## Forecasts
1: FAILED .75, OPEN .18, HELD .07. 2: HELD .40, OPEN .35, FAILED .25. 3: FAILED .68, OPEN .20, HELD .12. |d| known exactly saves 17 to 23%: .7.

## What it cannot show
Other traits, better learners, dearer looks; races whose tries are not alike; problems beyond files. One run, no new traits, learners or bars on this material afterwards.
