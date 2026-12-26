# Inspection of the eight-page F010 preprint (26 December 2026)
Checked: `F010.tex`, sha256 `4e7725cd…`, written by Astra; **left untouched**. The owner handles publication. Nothing here is a human review.

**Frozen on 26 December 2026, 21:46, by the owner's word:** no further work on the paper here. Astra's final review (same evening) approves the mathematics of this version and leaves two wordings and one citation (Novak 1995) to put in; they are **not** in the files below and stand ready to paste in her `F010-final-review.md`.

|file|what it is|
|---|---|
|[F010_suggested.tex](F010_suggested.tex), [pdf](F010_suggested.pdf)|**the present suggested version**, ten pages (sha256 `f8baa5b5…`)|
|[CHANGES.txt](CHANGES.txt), [patch.py](patch.py)|every change as one entry: 23 changes, six of them in Astra's revised form, then 19 small editorial repairs after the referee (most are one letter). `patch.py noexact` leaves out the two-price proof, `patch.py noreferee` the last round|
|[OWN.md](OWN.md)|my reading of the original|
|[FRESH_CHECK.md](FRESH_CHECK.md)|first fresh agent on the original: no mathematical error, 13 remarks|
|[ATTACK_ON_CHANGES.md](ATTACK_ON_CHANGES.md)|second fresh agent on the first 20 changes: mathematics right, one sentence of mine wrong (out)|
|[Astra's review](../../../../results/F010_preprint_check/astra_review/F010-review.md)|17 of 23 accepted, six revised, one gap in my proof closed. [Her program replayed](../../../../results/F010_preprint_check/astra_review/replay.txt), [my check of her repair](../../../../results/F010_preprint_check/astra_review/own_check.txt)|
|[REFEREE_2.md](REFEREE_2.md)|third fresh agent on the **whole** manuscript with Astra's revisions: **no mathematical error, no gap in a proof**; can be passed on after small edits. All edits are in|

**Two choices of mine that differ from Astra's text:** the paragraph on the adversary who learns the query policy now stands after Theorem 5.1, where random queries exist (the referee's point); "exactly two rounds are necessary and sufficient" became "one round cannot attain the minimax regret, and two rounds can".
**Sources.** Krieg, Novak and Ullrich 2: Theorem 1.1 read (27n, rank at most 2n-1, affine, no symmetry needed). Novak 1992: the author's own copy read in the places we cite: the class with fixed end values, Kiefer's trapezoidal rule with error 1/(2n+2), Theorem 1 (nonadaptive, at least 1/(8n)), Theorems 2 and 3 (adaptive, order n^(-3/2) from both sides). **Kiefer 1957 itself: read by nobody here**; the text says "attributes to".
**Open before anybody submits it:** human review; novelty; whether to cite E. Novak, *The adaption problem for nonsymmetric convex sets*, J. Approx. Theory 82 (1995), 123-134 (exists, seen only through search results; it treats the class our sorted lists belong to); the wording of the last round of repairs has been read by me only.
