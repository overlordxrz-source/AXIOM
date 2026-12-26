# INNER2: the review's finding on fresh links: does an untouched trained model already bring situations of one law from different fields together?
*Registered 26 December 2026, before any of the texts below was written or any of their inner states computed. Program `experiments/inner/inner2.py`; scoring tried on made-up states only.*

**Why.** [INNER1](INNER1.md) said "not shown" with a plain cosine. Its [review](../reviews/REVIEW_INNER1.md) divided each component by its spread and found 87 of 158 sides against 58 for shared words, *after* the failure was known and on the same links. Here the same measure is fixed beforehand and read once on situations never used before. The owner's question behind it: is part of the map HRLR needs already inside a finished model, before any layer is added?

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
