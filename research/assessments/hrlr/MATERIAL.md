# Natural material for a fair test of HRLR: what is on this Mac, counted (25 December 2026)
*Read-only counts, no download, no training, no model run. Scripts and outputs: [count_a](../../../results/HRLR_MATERIAL/count_a/). Not independently reviewed.*

## 1. Fixed before counting (16:07, no pair counted yet)
- **Unit: one independent structure** (one general routine, one formula form, one lemma) that links at least two fields. Not raw pairs: one popular routine with 50 callers gives over 1,000 pairs that all say the same thing.
- **Enough = 240 structures over at least 5 fields, after the check by eye.** Why: the test is against rivals, not against chance. To see one method beat another by 10 points when they disagree on 30% of the items takes 234 independent items (80% chance to see it, 5% error).
- **Pilot only = 50 structures.** That shows 70% right against 50% by chance (needs 49), or a lead of 20 points over a rival (57). It cannot show a lead of 10.
- *Seen before writing this:* the draft [assessment](ASSESSMENT.md) asks for about 400 problems, at least 20 kinds, no kind over 10%. That weaker rule is reported beside mine, not instead.
- **Contrast set needed:** for every true pair one cross-field pair with at least the same word overlap and no recorded shared structure.
- **By eye:** 10 pairs per source, structure drawn first, then the pair, seed 20261225. "Good" = at least 7 of 10 are really different fields *and* really the same build. The count is multiplied by that share. Ten is few: 7 of 10 is compatible with 35% to 93%.
- **Code, fields by package:** biology Bio · chemistry rdkit, propka, pdb2pqr, meeko · astronomy astropy · neuroscience brian2, neo · plasma physics desc, simsopt · sound librosa, pyloudnorm · images skimage · economics and statistics statsmodels · learning sklearn · networks networkx · mechanics mujoco · signals scipy.signal · probability scipy.stats.
- **Code, link:** two documented functions (at least 8 words of description) of different fields directly call the same *method* routine: scipy optimize, integrate, interpolate, signal, fft, ndimage, stats, cluster, csgraph; networkx algorithms; sklearn; numpy fft, convolve, correlate, interp, trapezoid, polyfit, roots, gradient; heapq, bisect. Special functions (scipy.special) are counted apart. Helpers (asarray, sum ...) are no link. A package's own routine is no link for that package.
- **Left out (reserved fields):** linear algebra routines, scipy.spatial, geometry and coordinate parts, symmetry groups, time parts, text parts, games; in Lean: String, Char, Time.
- **Lean, fields:** numbers · machine words · sequences · maps and sets · optional values · order · program logic. Copies inside one of these (List/Array/Vector, the map family, the word widths) are not counted as links.
- **Forecast:** some source reaches 240: .08. Some source reaches 50: .5. Code: 40 to 120 routines before the eye check, 4 of 10 good. Formulas: 10 to 20 forms that are more than plain products, 7 of 10 good. Lean: under 50 once copies are gone. Shared words alone tell true from random pairs in code with .65 to .75 (.5 = not at all).
- **Added 16:11, after the first code count and its eye check (0 of 10 good), before the counts it describes:** two better labels from the makers' own words. *Named method:* the descriptions of two functions in different fields name the same method, law or model ("Viterbi algorithm", "Newton's method"); the names are collected by pattern, not from a list of mine. *Same source:* two descriptions cite the same paper (same DOI, or same title). Fields added: physics (sympy.physics), number theory (sympy.ntheory).

## 2. Answer
**No. There is not enough natural material on this Mac for a fair test.** Asked for: 240 structures that link really different fields and are really built alike. Found, after the check by eye: about 0 in code by shared routine, about 7 in code by named method, 1 in physics formulas, about 60 in Lean's core library. No source reaches 240 even at the friendly end of its error range (130).
- **Best by number: Lean's core library.** It just passes the pilot mark of 50, but its "fields" are data types of one programming library, written by one team, and this project has already used it up (LIVE1, LIVE2, gate C). Good for testing instruments, not for HRLR.
- **Nearest to the idea: named algorithms in science packages**, for example best-path tables (dynamic programming) in sequence alignment, in beat tracking and in cutting up a star's light curve. Real, natural, far apart, but only a handful, and textbook-famous.
- **The weaker rule** (400 problems, 20 kinds, no kind over 10%) is met on paper by code: 416 functions in 33 kinds. It does not help, because the eye check finds that the kinds are tools, not builds.

## 3. The count
|source|size, fields|who says "alike"|structures linking 2+ fields|good by eye|left (95% range)|
|---|---|---|---|---|---|
|**Code, same routine called**|18 packages, 29,399 described functions, 13 fields|package authors: both call it|**57** of 185 routines (33 after merging near-copies)|0 of 10|0 (0 to 18)|
|**Code, same method named**|the same + sympy physics and number theory, 31,808 functions, 15 fields|package authors: both name it|**69** ideas (+ 21 statistics tests and distributions, left out)|1 of 10|7 (0 to 31)|
|**Code, same work cited**|the same|package authors|13 of 1,432 works|not drawn: nearly all statistics on both sides|about 0|
|**Physics formulas**|SRSD list, 120 formulas, 14 topics|the algebra, after renaming|**10** forms (6 plain products, 4 others)|1 of 10 (all judged)|1|
|**Lean core, same statement**|34,504 of 57,069 theorems kept, 8 fields|the statement itself, names removed|**199** forms (72 with 5+ symbols, 13 with 7+)|3 of 10|60 (13 to 130)|
|**Lean core, declared law**|the same|library authors: "this is associative", "this is a linear order"|**32** laws (18 in 3+ fields)|not drawn|at most 32|

Sheets of drawn pairs and my judgement of each: [eye_judgements](../../../results/HRLR_MATERIAL/count_a/eye_judgements.txt). One judge, not blind, and the same one who made the counts.

**What the good ones look like.** The rest point of a repeated linear step: start value of a digital filter, and spreading labels through a network. Something spreading evenly over a sphere: the field of a charge, and heat from a point source. Adding the same on both sides keeps the order: lists, and whole numbers.
**What the others look like.** Pitch tracking and a random-number routine both draw on the same distribution. A random graph and a curve fit both need the zero of some function. Euler's step for equations and Euler's formula for circles share only a name.

## 4. Does the wording give the pair away?
Tell-tale number: how often a true pair shares more words than a random cross-field pair. .5 = words say nothing, 1 = words say everything.
|source|tell-tale|with the shared name taken out|a false partner with at least as many shared words exists for|
|---|---|---|---|
|same routine|.73; .64 against functions that call other routines|.61|55 of 57|
|same method named|.95 (by construction: the name is in the text)|**.80**|64 of 69|
|same work cited|1.00 (the title is in the text)|–|–|
|formulas (shared letters)|.73 (7 pairs, same form); .57 (42 pairs, same outer form)|–|not counted|
|Lean statement (words in the theorem's name)|.70; 54% of true pairs share no word, random 92%|–|190 of 199|
- **The contrast set is no problem.** Pairs with many shared words and no recorded shared structure are plentiful everywhere.
- But "no recorded shared structure" is not "no shared structure". Two functions can do the same thing without calling the same routine. False pairs need a check by eye as well.

## 5. The traps, measured
1. **Same tool is not same build.** The main finding. A shared routine says what a problem was *handed to*, not how it is made. 0 of 10.
2. **Same field under two names.** Statistics sits in statsmodels, scikit-learn and scipy.stats. 2 of 10 routine pairs and 4 of 10 method pairs were really alike for this reason only. Biology, chemistry, neuroscience and mechanics hardly take part in the routine count (1 or 2 routines each).
3. **A few hubs make the raw numbers big.** 2,306 routine pairs, but four routines hold 54% of them. 43,232 method pairs come from 69 ideas.
4. **Short forms agree by accident.** Doppler shift, dielectric and elastic constant share 1/(1 + x) and nothing else. In Lean the count falls from 199 to 13 when the statement must have 7 symbols instead of 4. No long statement is shared by far-apart fields.
5. **Mechanical copies.** "Then" for orderings and "and" for truth values have a dozen lemmas with the same text. 43 of the 199 Lean forms carry the very same last name in both fields.
6. **Equal units are not equal build** (torque and energy). Units were therefore not counted as a source.
7. **Fame.** Whatever is good here (inverse-square law, dynamic programming) is in every textbook, so a ready model will know it by heart.

**Controls.** Routines dealt out again at random link 98 instead of 57: real fields keep to their own tools. In Lean, associativity of adding numbers and of joining lists must come out as one form (it does), and adding in another order as a different one (it does). That control failed on the first run and exposed a fault in my program; two more slips (an empty class list, a limit that shut out associativity) were found on the way and repaired.

## 6. What each reading of the idea can use
|reading|enough here?|
|---|---|
|(a) map of structures|no; a small pilot at most, on Lean (one library) or a hand-picked handful of algorithms|
|(b) layer in a model|no; it needs more items than (a), for training and for testing on fields left out|
|(c) meeting place|no; 115 functions join two or more methods (85 combinations), but these are methods, not pieces from different fields, and none is a problem with a checkable answer|

## 7. Ready models on this Mac (nothing was run)
|model|size|vectors without training?|
|---|---|---|
|nomic-embed-text v1.5, 4-bit (comes with LM Studio)|84 MB|**yes**, made for it; the llama.cpp program for it is installed|
|Nanbeige 4.3 3B, "uncensored" variant, 4-bit|2.2 GB|yes, from its inner layers (22 layers, 3,072 numbers); also the only general language model here that could try to *solve* something|
|ModernBERT-large, tuned for another project's decisions|843 MB|yes, but bent by that tuning: weak as an "ordinary" rival|
|macOS NaturalLanguage framework|part of the system|word and sentence vectors according to its interface; not tried|
|ESM-2 (proteins), Kronos (prices), Maia (chess), voice and image models|15 MB to 2.2 GB|not for text|

The two 8-bit Nanbeige folders and the Gemma entry in LM Studio hold no weights. Ollama is empty. **One ordinary embedding and one small language model are too few** to say what "ordinary embeddings" can do.

## 8. What would change the answer
- **One download with a real chance: Mathlib**, the large Lean library (308,129 declarations and 8.4 million links, as reported by a paper, not counted here). Its makers declare which law holds where, across many parts of mathematics. My odds that it reaches 240 after an eye check: .45. Against it: mathematics only; it holds reserved fields, which need a blind filter; additive copies of multiplicative theorems must be merged; several GB with 20 GB free; and it is the one library kept unopened for another test. **It needs the owner's yes.**
- **For physics, chemistry and engineering no source of this kind is known to me.** The [literature note](LITERATURE.md) names TheoremQA (350 theorems, several sciences) as nearest. With 350 theorems in all, 240 that serve two fields are very unlikely (.03).
- **So a fair test over far fields needs pairs marked by people outside this project.** That is work, not a download. If only a first look is wanted, 50 hand-picked cases can show a lead of 20 points, not of 10, and must be reported as picked by us.

## 9. Forecasts scored, and limits
- 240 reached (.08): no. 50 reached (.5): just, by Lean only, with a range from 13 to 130. Code 40 to 120 routines: 57, right; 4 of 10 good: wrong, 0. Formulas 10 to 20 beyond plain products, 7 of 10 good: wrong, 4 and 1 of 10. Lean under 50: wrong, 199 before and about 60 after the eye. Words .65 to .75: .64 and .73, half right. **I expected natural material to be better than it is.**
- *Not checked:* same lemma or same proof shape inside proofs; comments in code; packages outside my list of fields; sources in C, Rust or Fortran; whether a ready model already separates the pairs (no model was run). Time-series functions of statsmodels are in the count as economics, although "time" is a reserved word here; I did not look up how that field is meant.
- **Two Lean choices were not fixed beforehand.** The smallest size of a statement was moved from 7 to 5 to 4 symbols after counts were seen (13, 72, 199 forms), because the higher limits shut out associativity. This helps the source; with 7 it misses even the pilot mark. "Truth values" was added as an eighth field while the program was written.
- The merged routines, the 114 names thrown out as ordinary words and the topic of each formula chapter are my choices, all in the scripts. The formula count was confirmed by [another agent's program](../../../results/HRLR_MATERIAL/crosscheck/formulas_sympy.txt) with another method (6 of 18 and 4 of 74 forms). The code and Lean counts were checked by nobody else.
- Rebuild: `places.py`, then `code_table.py`, `code_pairs.py`, `named.py`, `named_clean.py`; `formulas_count.py`; `shapes.lean`, then `shapes_count.py`.
