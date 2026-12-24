# Do different ways of searching complete each other? Outline of a fresh test
*24 December 2026. **Outline only: not registered, nothing run, no download made.** Asked for by the owner ([message](../directives/2026-12-24_THREE_FORMS_OF_COMPLEMENTARITY.md)). It starts from the exploratory pair result of [LIVE2](../../experiments/loop3/LIVE2.md), whose verdict on its own question (dropped) stays as it is. LIVE2 is not rerun or rescored.*

**Which of the owner's four capabilities can this show?** Only 1 and 2: a known store used well, or a better search order. **Not 3, not 4.** It is worth doing because form 2 is a condition for form 3, and form 1 is the cheapest place to see whether the paths differ at all.

## 1. What is known, and the strongest other explanation
- Known: memory with cosine closes 396 of 6,202, the best two word orders 342: +.87 per 100 [.38, 1.35], strict leak filter +.58 [.10, 1.00].
- **Strongest other explanation: any second order that is good and different would do the same.** The rival B3 shares 2.9 of its 8 new facts with cosine, memory only .6. Being *different* is confounded with being *memory*.
- Second: the pair was looked at because it stood out. Expect the true effect to be smaller.

## 2. Three questions, kept apart
|form|question|counts as shown if|
|---|---|---|
|**1a** different problems|does memory + cosine close more than the best equally expensive *pair without memory*?|lead above 0 against each rival pair of section 3|
|**1b** is it the *memory*?|does it still, when the second order without memory is as strong as memory alone and overlaps with cosine as little?|lead above 0 against the matched rival; otherwise "different is enough", which is a result too|
|**2** parts combined|does *one* try with half its facts from each source close problems that **neither source closes with a full try of its own**, more often than the same mixture made from two orders without memory, and more often than either source's own further facts?|lead above 0 in both comparisons, **and** the proof found uses at least one fact from each source that is missing in the other's full list (read off the finished proof)|
|**3** reusable|does what the joint proofs have in common, stored, help in an unfamiliar field?|**not tested here.** Only after 2|

The last condition of form 2 matters: a changed bundle turns some failures into successes by itself. The mixture without memory measures that.

## 3. Arms, all with the same total budget
Every problem first gets the same first try (resemblance). Then each arm gets the *same total number of engine steps*, plus its own preparation charged:
|arm|second and third try|
|---|---|
|M+C|memory; cosine|
|C+B, C+W|cosine with the two best other word orders|
|**C+D**|cosine with the matched rival D: no memory, as strong as memory alone, as little overlap with cosine|
|C+Q|cosine with a **shuffled memory**: same store, same facts, same counts, but votes from randomly chosen solved problems. Separates "what was often useful" from "what was useful for something like this"|
|C long|cosine alone with the double limit, and cosine alone with twice the facts|
|J(M,C), J(C,D)|one mixed try and the rest of the budget as in C|
|H|control: the human's needed facts, small sample|
- **What memory costs is charged:** the solved problems it learns from come from first tries that every arm pays for; building and reading the store is counted as time and shown separately. If memory needs problems solved that a rival would not have needed, those tries go on memory's bill.
- **D is built and frozen beforehand on the old fields,** which are used up as evidence but allowed for construction, using bundles only and no engine tries. Its strength on the new fields is only known afterwards. So several candidates for D are frozen, and the one whose *solo* result is nearest to memory's is compared. This rule is fixed beforehand and does not look at pairs.

## 4. Problems
- **Fresh domains are not available on this Mac.** Numbers, sequences and maps are used up; together they are 41,277 of the 42,131 theorems in our record of the local library. A newer version of the same library has new theorems, but in the same fields.
- Needed: a library that has never been opened here for this purpose. Candidate: the community library Mathlib, tag v4.38.0-rc1, already looked at as a candidate in [loop version 4](HRLR_LOOP_V4.md) (file lists and sizes only: 9,425 files, 105 MB of text; the prebuilt files are several GB). It was on this Mac once for the F010 proof and was deleted on 20 December in the clean-up; its theorems were never used as problems. **It needs a new download, so the owner's yes.** The exact size is stated before asking.
- Version 4 proposed two folders, `Order` and `Algebra`. For this question that is too few: fields are drawn by lot from the top folders with enough problems, *before* any statement is read. At least five fields, at least 300 files: most of the uncertainty comes from differences between files.
- Only facts that stand earlier in the library are allowed. The strict leak filter is the main measure, not a side check.
- No language model takes part, so nobody can remember these proofs.

## 5. Size
From LIVE2's published intervals (error .25 per 100 at 6,202 problems and 317 files, strict .23), for a 90% chance of seeing the effect, if the error shrinks with the number of files:
|true lead per 100|problems that failed the first tries, strict measure|
|---|---|
|.87|about 4,500|
|.60|about 9,500|
|.45|about 17,000|
|.30|about 38,000|

*These errors come from comparing memory + cosine with cosine + B. A matched rival D that overlaps little with cosine will probably disagree with memory on more problems, so question 1b likely needs more than the table says. It is recomputed from the speed test.*

**Plan for .45** (half of what was seen): 17,000 problems, seven to nine tries each, about 140,000 tries. LIVE2 ran 33,000 in 35 minutes on two lanes, so a few hours, free, *if* the engine is as fast on the new library. Mathlib's statements use more abstract structures, so the engine or the word orders may be unsuited there. Both are measured first on 200 problems that are thrown away afterwards.

## 6. Stop rules, before anything is run
1. Control H not above cosine: broken, nothing is read.
2. Upper limit of M+C minus C+D below .3: **memory is not needed;** form 1 stands only as "different orders complete each other".
3. Upper limit of J(M,C)'s problems that neither source closes, minus the same for J(C,D), below .2: form 2 is dropped for this way of combining.
4. In between: undecided, no claim.

**Forecasts of the author** (to be put in the ledger only if the test is registered): 1a above 0: .60 · 1b above 0 against D: .35 · form 2: .15.

## 7. What it could not say
A yes on 1b means: experience of this kind finds proofs that comparing statements does not find, at equal cost. It would *not* mean that discovery gets cheaper the longer one learns, and it would show no new representation. A no closes this form of memory (facts, voted for by similar problems), not experience in general.

## 8. Order of work
Independent review of this outline → build D on the old fields → owner's yes for the download → speed test → registration with a time stamp → one run → one scoring.
