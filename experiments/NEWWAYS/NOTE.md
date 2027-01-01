# NEWWAYS (1 January 2027): stopped at the trial, never registered, not reviewed
**Question (HRLR):** can a second space, learned from real papers that share a way of working across fields, bring together papers of far fields that share a way of a KIND it never saw?

**Outcome: no reason to go on.** Learned directions put a little more order into plain text likeness, but a stretch that knows nothing about ways does the same. The second half of the papers was never looked at beyond its totals and stays unspent.

Overlap: repeats the idea of LAYER1 (a map learned on top of ready vectors, from linked pairs, 26 December on the Mac) and is a neighbour of ASTRA_LIBRARY (2,048 themes that link papers); new: about 190 ways named by strangers in real papers instead of 137 laws told by a model, whole kinds of ways held out, themes of Astra's sort imitated as a rival.
**Nearest tried:** [LAYER1](../../research/preregistrations/LAYER1.md), different now: as said above. [SAMEWAY](../../research/preregistrations/SAMEWAY.md) read one known way with a reader trained on that very way.
Also near: INNER2 (likeness in inner steps, nothing learned); INNER3 (likeness in a model's inner steps for laws told by a model, nothing learned); TABLES1 (number tables, which way fits a column, no space of ways); PRICING (closed: nothing is rented or priced here); ASTRA_LIBRARY (themes without a count against a simpler rival; imitated here, not the original); FARCHECK (links word-method, no space learned); ADOPT (later use, no space); SHARED_SCALE (closed: a common scale, not asked here); PRICING and FINDMAP (closed: no translation is looked for or priced); PROPERTY_IN_MADE_WORLDS (closed for made-up worlds; this is a real collection).

## What was done
145,046 arXiv summaries (slices 0 to 7), 61,995 kept: first sentence only, 384 numbers each from a small ready text model. Ways are found by their name in the summary, sorted by hand into 34 kinds before any score; 17 kinds, 95 ways that could be counted, for trying. A question: from 1, 5 or 20 papers of one field that use a way, are papers of *another* field that use it ranked before papers of the same subfield that use nothing of that kind? .50 is guessing. Every map was learned without the kind it was tested on.

|1 paper a question|score|against plain likeness, 95% range over kinds|
|---|---|---|
|plain likeness of the texts|.5472||
|2,048 unlearned themes, two a paper (imitation of Astra's)|.5479|+.001, range not counted|
|field taken out, then learned (best of five)|.5402|below|
|learned, on top of plain likeness|.5565 to .5568|+.009 [+.006, +.013]|
|**the 60 broadest directions stretched, nothing learned about ways**|**.5564**|**+.009 [+.008, +.011]**|
|learned with ways shuffled inside each subfield (3 draws)|.5457 to .5466|−.001|
|a map that did see the tested kind (fitted on the very papers)|.5842|+.037 [+.031, +.046]|

With 5 papers: plain .589, learned .598, broadest .597. With 20: plain .6225, learned .620 to .627, themes .603, saw the kind .664; the broadest directions were not counted there.

## What it says, and what not
- The yardstick can see a gain (last row), though that map was fitted on the tested papers, so .584 is a generous mark.
- The best learned setting was picked among four on the same papers; the plain stretch among two. All of it is exploratory.
- **Not shown:** that shared structure is absent. One sentence a paper, one small text model, straight maps, ways known only by their name. LAYER1's review says the same of its own "no".
- The ways are words found in the summary; habit of a field and shared jargon are in them.
- To open it again: a richer reading of a paper than one sentence, or a teacher other than "same name of a method". More of the same material would not change the last comparison.

Programs: mine.py, fields.py, ways2.py, extract.py, embed.py, core.py, trial.py to trial4.py. Logs: [results/NEWWAYS](../../results/NEWWAYS/).
