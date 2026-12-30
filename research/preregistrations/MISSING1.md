# MISSING1: does a missing trait foretell when a check of another kind pays?
Registered 31 December 2026 (Windows PC, branch pc2/start), before any deciding world was run on real objects. Question: HRLR (reject false connections cheaply). By Claude.

Nearest tried: [OTHERKIND](../../results/OTHERKIND/READING.md), different now: there one check of another file type was worth 1 to 5 of the same type on average, but over 50 where text lacked bytes over 127. That one case, seen afterwards, gave the idea. Here the idea is a prediction, made from traits listed beforehand, on functions and file types that had no part in finding it.

## Prediction
A **flag** for an ordered pair (home, other): some listed trait was never seen in the home kind and in at least 20% of the other kind. Read from half of the objects without running any function. Predicted: for flagged pairs one check of the other kind refutes more false connections than ten more checks of the home kind; for the others it does not.

## Material ([newworlds.py](../../experiments/MISSING1/newworlds.py))
Four new worlds, 24 or 25 new functions each, 10 to 12 traits each, listed in the program: **words**, **phrases** (words of a line), **pairs** (eight 16-bit numbers), **bits** (48 signs). File types not used before (.pyi, .mof, .adml, .xml, .md, .tcl, .sys, .pyd, .ttf, .nls and others, up to 16 per world; at least 100 objects each, one per file). Traits and functions were written by the same author on the same evening: I tried to list what is visible, not what my functions react to, but I know both.

## Measure ([mjudge.py](../../experiments/MISSING1/mjudge.py))
False connections as in OTHERKIND, proposed after 5 home objects, 14 starts per home. Exact chances over all objects of the other half. Gain = share refuted by one object of the other kind minus share refuted by ten more home objects, averaged over the pairs of kinds. Ranges draw functions and file types again. p: the trait profiles are dealt out to the wrong kinds, 2,000 times.
A world is usable with 8 flagged pairs from 3 homes and 8 not flagged.

**What decides: all usable worlds together, each weighing the same (at least two).**
- **HELD:** gain of the flagged pairs above 0 (95%) and larger than that of the others, p < .05.
- **FAILED:** gain of the flagged pairs below 0 (95%), or no difference to the others (p at least .05, upper limit of the difference under .1).
- else **OPEN**, which counts neither for nor against.

**Second question:** do flags do better than a plain rival, the same number of pairs that differ most in general (how often each sign or byte occurs)? Yes only if the range of the difference is above 0. Reported beside: each world, each flagged pair, worth in home checks.

## Can it tell an effect from chance? Checked first ([made_up.log](../../results/MISSING1/made_up.log))
| Made-up worlds, four judged together, 12 sets each | HELD | OPEN | FAILED | too few |
|---|---|---|---|---|
| functions react to the listed traits, many gaps / fewer gaps | 12 / 11 | 0 / 1 | 0 | 0 |
| listed traits seldom fully missing | 0 | 11 | 0 | 1 |
| functions react to traits nobody listed | 0 | 8 | 4 | 0 |
| listed traits differ but do not matter | 0 | 0 | 12 | 0 |
| no difference between kinds | 0 | 0 | 0 | 12 |

Single worlds find only 12 of 48 with fewer gaps; that is why they do not decide. The rival's strength was not simulated.
**Seen material** ([seen.log](../../results/MISSING1/seen.log)): lines, too few flags; bytes, OPEN, flagged +.47 [-.27, +.69] against -.33. All 16 flagged pairs with text homes gained; the two from traits of order (.cat, .gz against .fon) did not. The rule was not changed after that, except that four worlds are judged together.

## Forecasts
Together: HELD .45, OPEN .30, FAILED .20, too few .05. Flags better than the rival: .35. Single worlds, gain of flagged pairs above 0 as a point value: pairs .7, words .5, phrases .4, bits .4.

## What this cannot show
Traits a tester would not think of; connections between scientific fields; that anybody would know the right traits there. One run; no second list of traits after the result.
