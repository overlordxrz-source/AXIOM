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
- **Added 16:32, before its count: the same general lemma in two proofs (Lean).** Unit: one lemma cited directly in the proofs of kept theorems from at least 2 fields. Not counted as lemma or as user: pure logic (the "truth values" part), machine-made names, reserved parts. Reported for lemmas with at least 4 and at least 7 symbols. 30 pairs by eye, not 10. Forecast: more than 240 raw .75; at most 2 of 30 good .8; 240 left after the eye .02. Proof *shape* is not counted: an earlier [note](../../designs/STAIRS_COUNT.md) found that it mostly shows how Lean writes things down.

## 2. Answer
**No. There is not enough natural material on this Mac for a fair test.** Asked for: 240 structures that link really different fields and are really built alike.
- **For code and formulas the raw counts are already too small** (51, 67, 12 and 10). That does not depend on my judgement of any pair.
- **Only two raw counts in Lean's core library pass 240:** 713 lemmas used in the proofs of two or more fields, and 475 statement forms if forms of any size count. The lemmas do not survive the eye check (1 of 30 good). The forms were judged from 4 symbols up: 199, 3 of 10 good.
- **No source passes its own check** (7 of 10 good). The best has 3 of 10. The pilot mark of 50 is not met either: at the size limit I first used, Lean gives 13 forms before any eye check.
- **All sources together, after the eye check: roughly 95, plus at most 32 declared laws, of which about 9 are outside Lean.**
- **Best source here: Lean's core library, by number only.** Its "fields" are data types of one programming library by one team, and this project has used it up (LIVE1, LIVE2, gate C). Good for testing instruments, not for HRLR.
- **Nearest to the idea: named algorithms in science packages**, for example best-path tables (dynamic programming) in sequence alignment, in beat tracking and in cutting up a star's light curve. Natural and far apart, but a handful, and textbook-famous.
- **The weaker rule** (400 problems, 20 kinds, no kind over 10%) is missed too: 362 functions in 31 kinds, and those kinds are tools, not builds.

## 3. The count
|source|size, fields|who says "alike"|structures linking 2+ fields|good by eye|left (95% range)|
|---|---|---|---|---|---|
|**Code, same routine called**|18 packages, 27,982 described functions, 13 fields|authors: both call it|**51** (31 after merging near-copies)|0 of 9|0 (0 to 17)|
|**Code, same method named**|the same + sympy physics and number theory, 30,391 functions, 15 fields|authors: both name it|**67** ideas (+ 21 statistics tests and distributions, left out)|1 of 8|8 (0 to 35)|
|**Code, same work cited**|the same|authors|**12** of 1,404 works|not drawn: nearly all statistics twice|about 0|
|**Physics formulas**|SRSD list, 120 formulas, 14 topics|the algebra, after renaming|**10** forms (6 plain products, 4 others)|1 of 10 (all judged)|1|
|**Lean, same statement**|34,504 theorems, 8 fields|the statement, names removed|**199** with 4+ symbols (72 with 5+, 13 with 7+, 475 of any size)|3 of 10|60 (13 to 130)|
|**Lean, same lemma in two proofs**|34,596 theorems, 7 fields|the checked proofs|**713** lemmas with 4+ symbols (138 with 7+)|1 of 30|24 (1 to 123)|
|**Lean, declared law**|as above|authors: "this is associative", "this is a linear order"|**32** laws (18 in 3+ fields)|not drawn|at most 32|

[My judgement of every drawn pair](../../../results/HRLR_MATERIAL/count_a/eye_judgements.txt): one judge, not blind, the same who made the counts. One pair per structure was judged, so a structure with one good pair among many poor ones (dynamic programming) can be missed.
**Good ones:** the rest point of a repeated linear step (start value of a digital filter; labels spreading through a network). Something spreading evenly over a sphere (field of a charge; heat from a point source). Adding the same on both sides keeps the order (lists; whole numbers).
**Others:** a random graph and a curve fit both need the zero of some function. Euler's step for equations and Euler's formula for circles share only a name.
**Looked for and not found:** Mathlib (it was here; the list of Lean projects still names deleted folders), Metamath, Isabelle, Agda, Mizar, Coq (the `.v` files seen are circuit descriptions), Modelica, biology model files, OEIS, collections of programming problems, textbooks. SimFlow and the OpenFOAM folder hold no solver sources for other fields. The equations inside astropy.modeling, brian2 and sympy.physics exist but were not counted as formulas.

## 4. Does the wording give the pair away?
Tell-tale number: how often a true pair shares more words than a random cross-field pair. .5 = words say nothing, 1 = words say everything.
|source|tell-tale|with the shared name taken out|a false partner with at least as many shared words exists for|
|---|---|---|---|
|same routine|.73; .63 against functions that call other routines|.61|49 of 51|
|same method named|.95 (by construction: the name is in the text)|**.80**|59 of 67|
|same work cited|1.00 (the title is in the text)|–|–|
|formulas (shared letters)|.73 (7 pairs, same form); .57 (42 pairs, same outer form)|–|not counted|
|Lean statement / lemma (words in the theorem's name)|.70 / .65|–|190 of 199 / not counted|

**The contrast set is no problem:** pairs with many shared words and no recorded shared structure are plentiful. But "none recorded" is not "none": false pairs need a check by eye as well.

## 5. The traps, measured
1. **Same tool is not same build.** The main finding. A shared routine or lemma says what a problem was *handed to*, not how it is made: 0 of 9, 1 of 30.
2. **One field built out of the other.** In 686 of the 713 lemma cases the lemma belongs to one of the two fields: machine words are made of numbers, maps of lists.
3. **Same field under two names.** Statistics sits in statsmodels, scikit-learn and scipy.stats. Biology, chemistry, neuroscience and mechanics have only 1 or 2 linking routines each.
4. **A few hubs make raw numbers big.** 1,918 routine pairs, 55% of them from four routines. 2.6 million lemma pairs from 713 lemmas.
5. **Short forms agree by accident.** Doppler shift, dielectric and elastic constant share 1/(1 + x) and nothing else.
6. **Mechanical copies.** "Then" for orderings and "and" for truth values have a dozen lemmas with the same text. 43 of the 199 Lean forms carry the same last name in both fields.
7. **Equal units are not equal build** (torque and energy), so units were not counted as a source.
8. **Fame.** What is good here (inverse-square law, dynamic programming) is in every textbook; a ready model probably knows it by heart.

**Controls.** Routines dealt out again at random link 94 instead of 51: real fields keep to their own tools. In Lean, associativity of adding numbers and of joining lists must come out as one form (it does). This control failed at first and exposed a fault in my program, since repaired. Proof bodies could be read for 86,778 of 86,783 theorems, so the lemma count is not blind.

## 6. What each reading of the idea can use
- **(a) map of structures:** no. At most a first look with cases picked by hand, reported as picked by us.
- **(b) layer in a model:** no. It needs more than (a): material to train on and other fields to test on.
- **(c) meeting place:** no. 102 functions join two or more methods, but these are methods, not pieces from different fields, and none comes as a problem with a checkable answer.

## 7. Ready models on this Mac (nothing was run)
|model|size|vectors without training?|
|---|---|---|
|nomic-embed-text v1.5, 4-bit (comes with LM Studio)|84 MB|**yes**, made for it; the llama.cpp program for it is installed|
|Nanbeige 4.3 3B, "uncensored" variant, 4-bit|2.2 GB|yes, from its inner layers; the only general language model file found|
|ModernBERT-large, tuned for another project's decisions|843 MB|yes, but bent by that tuning: weak as an "ordinary" rival|
|macOS NaturalLanguage framework|part of the system|word and sentence vectors according to its interface; not tried|

Not for text: ESM-2 (proteins), Kronos (prices), Maia (chess), voice and image models. No weights: the two 8-bit Nanbeige folders, the Gemma entry in LM Studio, Ollama. One ordinary embedding and one small language model are too few to say what "ordinary embeddings" can do.

## 8. What would change the answer
- **One download with a real chance: Mathlib** (308,129 declarations, 8.4 million links, as reported by a paper, not counted here). Its makers declare which law holds where, across many parts of mathematics. My odds that it reaches 240 after an eye check: .35. Against it: mathematics only, reserved fields inside, copies of one theorem for plus and times, several GB with 20 GB free, and it is the library kept unopened for another test. **It needs the owner's yes.**
- **For physics, chemistry and engineering I know no such source.** The [literature note](LITERATURE.md) names TheoremQA (350 theorems, several sciences) as nearest; that 240 of them serve two fields is very unlikely (.03).
- **So a fair test over far fields needs pairs marked by people outside this project.** That is work, not a download.

## 9. Forecasts scored, and limits
- 240 reached (.08): no. 50 reached (.5): **no** at the first size limit; 60 (13 to 130) at the looser one. Routines 40 to 120: right (51); 4 of 10 good: wrong (0). Formulas 10 to 20 beyond plain products, 7 of 10 good: wrong (4, and 1 of 10). Lean under 50: right at 7 symbols, wrong at 4. Words .65 to .75: half right. Lemmas over 240 raw (.75): yes; at most 2 of 30 good (.8): yes; 240 left (.02): no.
- **Loosened after counts were seen:** the smallest Lean statement went from 7 to 5 to 4 symbols, because the higher limits shut out associativity. "Truth values" was added as an eighth field while the program was written. The verdict does not use either.
- **Taken out late:** the time-series part of statsmodels, a reserved field, was in the first code count (first outputs keep their names; the numbers above are from the files ending in `_no_time_series.txt`). An earlier text of this note gave 57, 69 and 13, and said Lean just passes the pilot mark: **withdrawn.** Three judged pairs had a side there, none good; hence 9 and 8 instead of 10.
- *Not checked:* comments in code; packages outside my list; sources in C, Rust or Fortran; whether a ready model already separates the pairs. The merged routines, the 113 names thrown out as ordinary words and the topic of each formula chapter are my choices, all in the scripts.
- The formula forms were confirmed by [another agent's program](../../../results/HRLR_MATERIAL/crosscheck/formulas_sympy.txt) (6 of 18 and 4 of 74), which used my table of topics. The code and Lean counts were checked by nobody else.
- Rebuild: `places.py`, `code_table.py`, `code_pairs.py`, `named.py`, `named_clean.py`; `formulas_count.py`; `shapes.lean`, `shapes_count.py`; `proofs.lean`, `lemma_count.py`. Large tables and private paths stay outside the repository.
