# INNER5: does the finder still work when the problem does not state its law? (27 December 2026)
*Fixed at 01:15 by the commit that adds this file. No question text written.*
**Nearest tried:** [INNER4](INNER4.md) (yes: step 29 puts the first true far relative after 6 tries, shared words 14, blind 47). **Its gap, and what is different now:** there *both* texts said how the quantities depend on each other. Somebody with an unsolved problem has no such text. Now the problem side only says what is there, what acts on what, and what one would like to know. The library side stays as it is. Also near: [NONE_LOOK](../../results/INNER2/NONE_LOOK.md) (a likeness score cannot tell that *no* relative is there).
**Which question:** HRLR: can a problem be brought to its relatives *before* it is solved? **Rival explanations:** (1) INNER4 only recognised the same law in two wordings; (2) shared words or word meaning do as well.
**What the outcome changes.** *Yes* → the finding part can stand at the start of a full loop (unsolved problem, find, try, reject, solve), and that loop is built next. *No* → this kind of finder only sorts what is already understood; it is no help for discovery in this form, and the loop needs another way in (for example from measured behaviour, as in CHAIN1).

**Material.** INNER4's 48 laws and 210 situations; its law texts are the library. *New:* Haiku describes each situation by name only, "as somebody who has met it but has not yet worked out how it behaves", ending with a question, told not to say how quantities depend on each other or what is largest or smallest ([wording](../../experiments/inner/inner5.py)). **Check of that:** a fresh agent that does not know the aim marks every text that already tells how it behaves; 12 law texts are planted, at least 10 must be marked, otherwise a fresh one repeats once. Marked questions are left out.
**Measure** as in INNER4: step 29, tries until the first situation of another field with the same law, no common word stem in the names, logarithm, average per law, one-sided sign-flip over laws. Each side is centred on itself, spread from the 553 old texts.
|verdict|limit|
|---|---|
|(1) fewer tries by step 29 than by shared words|p at most .05|
|(2) fewer than by the model's word vectors (step 0)|p at most .05|
|(3) average tries at most one third of blind order|no test|
**Yes** = all three. *(1), (2) yes, (3) no:* the inside knows something, too little for a finder. *(1) no:* no gain over words. **Void:** fewer than 20 laws or 100 questions, or laws dealt anew below .80 of blind.
**Beside, no gate:** the name alone in place of the question text; other steps; INNER4's figure on the same situations; widely stated or not.
**Made-up data:** no link: "not shown" twice; a trace of .15 of the law text in the question side: yes, 15 tries.
**What a yes would not say:** Haiku knows these laws and may let them shine through although no sentence tells them; the checker sees sentences, not hints. And nothing is solved yet.
**Forecasts** (ledger): (1) .80; (2) .75; (3) .55; void .05; name alone does as well as or better than the question text (mean tries by step 29) .35.
