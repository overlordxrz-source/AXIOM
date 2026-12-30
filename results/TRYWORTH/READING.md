# TRYWORTH: does the help of a relation stay when tries are only a rehearsal?
[Registration](../../research/preregistrations/TRYWORTH.md) (717c28e6, 20:06) · [derivation](../../research/foundations/H1/WORTH_IN_TRIES.md) · by Claude, 30 December 2026 · **[reviewed](../../research/reviews/REVIEW_TRYWORTH.md): the failure stands**

**In one line: the registered test failed.** One of its four conditions, the direct comparison of the two worlds, came out in the foretold direction but not securely. The prediction of point 4 is therefore not shown on real tables.

|registered, slices A, B and C together (4,603 tables)|result|held?|forecast|
|---|---|---|---|
|1. Real world: relations still help with ten tries in hand|HELP(10) = .0092 [.0004, .0164], from .0283 with one try|yes, barely|.80|
|2. Share of the help left: real minus rehearsal, above 0|.282 [**-.044**, .464]|**no**|.80|
|3. Rehearsal world: less than .15 of the help is left|.044 [.015, .077]|yes|.80|
|4. Control: relations of other questions do not help|-.0053 real, -.0004 rehearsal|yes||
|also: each slice alone has more left in the real world|A .25 against .00, B .27 against .03, C .28 against .04; only C's difference is secure, by a hair|yes|.75|

**Names.** In the *rehearsal world* tries 1 to 10 are samples of the very thing asked (tries 11 to 20). In the *real world* a try on visible cells only rehearses the hidden ones; that is the case point 4 calls a rehearsal.

**What is seen without the verdict.** Where a try is the very thing asked, the help of the relations melts in the foretold direction (no sizes were foretold): .044, .024, .014, .006, .002 with 1, 2, 3, 5, 10 tries in hand. In the real world it goes .028, .019, .023, .016, .009. A third is left at ten tries, but the uncertainty is about as large as what is left. At five tries the pooled difference leaves out 0 (.45 [.17, .66]), but in no slice alone (.04, .17, .18); it was not the registered number and rescues nothing.

**Why so uncertain** (partly checked afterwards). Most of the width comes from the real world, where the answer is the loss on a few hidden cells and not a mean over ten tries. That explains part of it; the learner matters too. A tree learner run by the reviewer on the same tables gave .60 [.33, 1.05] for condition 2. That was after the fact, on tables already seen, and changes no verdict. By the registration there is no second version of this test on these tables.

**A weak spot of the design** (reviewer). Tries and answer share the same visible cells in the rehearsal world. With the answer taken from the other hiding, .17 [.07, .29] of the help is left there instead of .04, above the .15 of condition 3.

**Mistakes on the way.** The first start used wrong inputs (242 passages hold two tables, my match mixed them up); stopped before any test output. The run of slice A overwrote the stored redraws of the whole; recomputed, with the same log.
