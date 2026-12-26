# INNER2: the review's finding on fresh links: does an untouched trained model already bring situations of one law from different fields together?
*Registered 26 December 2026, before any of the texts below was written or any of their inner states computed. Program `experiments/inner/inner2.py`; scoring tried on made-up states only.*

**Why.** [INNER1](INNER1.md) said "not shown" with a plain cosine. Its [review](../reviews/REVIEW_INNER1.md) divided each component by its spread and found 87 of 158 sides against 58 for shared words, *after* the failure was known and on the same links. Here the same measure is fixed beforehand and read once on situations never used before. *(Review: new names only; 43 of the 83 laws had a situation among the old links, and at least 176 of the 553 situations share law and field with one. On the 40 other laws the answers are the same.)* The owner's question behind it: is part of the map HRLR needs already inside a finished model, before any layer is added?

**Material.** Links collected in KNOWN1, as in the draft of [LAYER1](LAYER1.md): both mergers call them exact, free of reserved fields and of change over time, 137 laws, 788 situations. *Fresh* = not among the 206 situations of RECALL1, STRIP1, MATCH1 and INNER1, and no twin of one of them (name half the same): **553 situations.** A question needs a partner: same law, other field, fresh, names without a common word stem: **512 questions in 83 laws.** Which laws belong together is the word of Claude agents; most of these links were never looked up in a source.
**Texts.** Claude Haiku describes all 788 situations from field and name only, 61 calls of 13, never two of one law in a call, the *plain* instruction of MATCH1 word for word. Plain, because an address has to work on the ordinary words of a field; the reason in the LAYER1 draft (64 against 45) fell with the review.
**Measure, fixed.** The open 3B model of INNER1, untouched. Average inner state at step 42 (chosen in INNER1), minus the mean, each component divided by its spread over the 553 texts, cosine. No link and no field is used. Pool: the fresh situations of other fields, without members of the same law that are no valid partner, 446 to 546. Found = a partner among the first five. Average per law, then over the 83 laws; one-sided sign-flip test over laws.

|verdict|limit|
|---|---|
|**(1) decides:** inside beats shared words (stems weighted by rarity, as before)|.05|
|(2) order: as written beats the average of three mixings of the same words|.025|
|(3) the inner step beats the model's word vectors (step 0), treated alike|.025|

**Void** if laws dealt anew within each field are found more than twice as often as by chance, or a mixed text finds its own text among the first five in fewer than nine of ten cases.
**Beside:** plain cosine, names only, the other kept steps, laws with few situations.

**Reading, fixed now.**
- *(1) yes:* a finished, ordinary model already holds more of "same law, other field" than shared words show. Part of the map need not be built, only read. It does **not** show that the model *uses* it, that a second space exists or is needed, that such a link helps to solve anything, or that new links are found: the partners are Claude's list.
- *(1) no:* the review's finding does not carry over to fresh links; INNER1's "not shown" stands.
- *(2) no with (1) yes:* it is the choice of words, not how things are related. *(2) yes* is weaker than it sounds: mixed text is also unusual for the model.
- *(3) no with (1) yes:* likeness of word meaning is enough; the deeper steps add nothing.
**Rivals no arm removes:** the model knows these famous likenesses from its reading; Haiku may describe one law in parallel phrases; one small, altered, rounded model.
**Forecasts:** (1) yes .88; (2) yes .75; (3) yes .82; inside, names only, at least three times the figure for laws dealt anew .60; not void .93.

## Run (26 December 2026)
*12:52, nothing scored yet:* the first computation of the states broke off at 12:50 because the disk was full at that moment (nothing of the states was stored, the scoring stopped at its first line). A file is now only taken as finished once it is whole; nothing else was changed. Started again.

## Result (13:22; not reviewed yet): the review's finding does **not** carry over at the fixed step
**[Reviewed](../reviews/REVIEW_INNER2.md) by a fresh agent, 26 December 16:49: established with caveats;** every registered number replays with its own code, no verdict turns when related laws change sign together. Repairs are marked below.

Controls hold: a mixed text finds its own text in 553 of 553 cases; laws dealt anew .069, chance .065 *(averages over questions; over laws, like the table, .039 and .037)*. ([score](../../results/INNER2/score.txt), [states](../../results/INNER2/states.txt))
|average over 83 laws, a partner among the first five|share|
|---|---|
|**inside, divided, step 42 (fixed beforehand)**|**.358**|
|**shared words**|**.351**|
|word vectors, step 0, divided|.350|
|inside, mixed order, divided (three mixings)|.289|
|inside, plain cosine / names only, divided|.307 / .168|

1. *Inside beats shared words:* +.007 (95% -.059 to +.073), laws 24 to 22, p = .42: **not shown** for a partner among the first five. A lead of more than about 7 to 8 points in this figure is excluded for this material. *(Review, seen afterwards: over the whole ranking step 42 does lead words, .856 against .730.)* **INNER1's "not shown" stands; the 87 of 158 found by the review was not a general fact about step 42.**
2. *Order:* +.069 (+.025 to +.112), laws 42 to 13, p = .001: **yes**, *mixing the words hurts*. ~~The states hold more than the choice of words (mixed text is also unusual for the model).~~ *Not shown at this step:* word vectors, which know no order, reach .350, no worse than the intact text (.358); mixed text falls below them.
3. *Inner step beats word vectors:* +.009, p = .39: **not shown** at step 42.

**Looked at afterwards, decides nothing** ([output](../../results/INNER2/look.txt)): the other kept steps, same measure.
|step|0|8|15|22|**29**|**36**|42|43|words|
|---|---|---|---|---|---|---|---|---|---|
|share|.350|.426|.386|.364|**.495**|**.462**|.358|.357|.351|

Step 29 leads shared words by 14 points (laws 39 to 7, p ~~< .0001~~ .00006; counting eight looks .0002 to .0005; with related laws together .002 to .004) and word vectors by 15. The same region was already the best of four on the *old* links in a file committed before these texts existed ([recheck](../../results/INNER1/recheck_divided.txt), step 30: plain 93, bare 90 against 50 and 58). ~~Choosing the step on four fifths of the laws and reading the last fifth gives .495 again.~~ Choosing the step on four fifths of the laws gives step 29 every time: the choice is stable, the lead was not read a second time. **So the likeness seems to sit in the middle of the second round, not at the end where I had fixed the reading.** That is a *second* finding made after a failure, of the kind that has just failed once; ~~it differs in that two separate sets of links agree.~~ the old links agree in part only: step 30 led step 42 there for plain texts (93 to 81), hardly for bare ones (90 to 87), and the two sets share 43 of 83 laws. It needs a reading fixed beforehand on material not used here.
**My mistake in the design:** I took over step 42, chosen with the measure now known to be bad, although my own recheck showed step 30 ahead before the registration. The registered verdict stays as it is.
**Forecasts:** (1) .88 *no*; (2) .75 yes; (3) .82 *no*; names three times .60 ~~*no* (2.4 times)~~ *yes* (3.2 times over questions, 4.3 over laws; 2.4 mixed the two averages); not void .93 yes. *Far too sure of (1) and (3).*
