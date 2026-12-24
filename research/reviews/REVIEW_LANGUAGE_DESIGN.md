# Review of the language-expansion design and of the 119,040-link derivation (24 December 2026)
*Independent reviewer, no stake, own code in `/private/tmp/claude-501/s/578582102183/scratchpad/review_lang/` (temporary). Reviewed: [design](../designs/LANGUAGE_EXPANSION.md), [derivation](../designs/DERIVATION_119040.md). An automated advisor saw my notes and suggested many of the checks; the numbers are my own runs.*
**In short**
1. **Derivation: the main result holds** (1,839 ±14 questions, 1,500 lives; form-only 2,937.6 exact). Four explanations around it need correcting, and the calculation bill is about 450 times too high.
2. **EXTEND1 should not run as written.** The bill charges the same calculation again for every task, and the stop rule hangs on that; trying every helper blindly finds the secret one where it is used often, and no such rival is present; the new word is often a bad one.
3. The paper results on *reach* are right. Those on *cost* need changes.

## B1. Derivation
|point|verdict|evidence|
|---|---|---|
|lemma, survivors (section 4), section 6|holds|125.4 left against 125.8 by formula; 1.16 after domain 2|
|section 2 costs|holds|12.50; 1,452.03; 1,360.56|
|first domain "about 1,452"|slightly high: 1,435 ±14|the right key is a little heavier than average, and equal names (1 in 31) are cheaper. The spread of n_k is 2.83, not 2: both matchings of a rule miss the same 31 keys. The level-by-level argument survives|
|second domain|holds: 278.5 ±2.3 (estimate 290)|the sum 1/8 and "4 places first" are right|
|total 1,870 / 1,866|inside its error, on the high side: **1,839 ±14**|their program with other seeds: 1,839 ±33|
|form-only 2,937.6|holds, and it is **the best possible for someone who knows only that each half is a line**|a shared re-coding of two free lines gives every pair of lines equally often, so knowing "one re-coding" adds nothing (their open point 3)|
|2.86 bits|wrong by one bit|their form-only arm is *told* which name belongs to which half; the list is not. Like for like it is 3.86 bits. In questions only about 1.5 (2,939)|
|"more than half of the gain is the form"|**only for 64 rules against the 5-word system**|form 1,200 to 1,340, numbers 1,100. Against the project's 7-word system (3,783) the form gives 845, the numbers 1,099. With 1 old rule the numbers give 1,414. Say "roughly half each, depending on the rival"|
|gap at 465 rules|the explanation is half wrong|see below|
|119,175 evaluations, "110 per question"|**far too high**|see below|

- **465 rules.** Pairs of lines *with* the matching number 2 × 930², so this list can cover at most half; drawn at random it covers 39%. Without weight on "no link" it costs 2,311; 465 *different* kinds of rule 2,525; all 930 kinds 2,939, exactly form-only. Half the weight on "no link" makes the list *dearer* (+180), it does not explain why it is cheaper. Form-only with the same doubt costs 2,971, so the fair gap is 2,971 against 2,491.
- **Calculation.** Search domain 1 without looking at the list (+17 questions). Then each rule and matching gives its one re-coding by solving two equations: 128 solves instead of 119,040 evaluations. Same survivors in 400 of 400 lives, about 266 evaluations in all, 1,858 ±5 questions. That is 0.25 per question saved, not 110. Form-only gets as cheap in the same way.
- **Is the policy best over a whole life (open point 5)?** Yes if domains come one at a time: every solved domain reveals the same thing (its key), and inside a domain the likeliest question first is best at every moment. **Not if all 12 are visible at once:** in a third of lives some domain shows two equal names, and in those lives solving it first instead of last saves 130 ±42 questions at 64 rules and 1,235 at 1 rule. State the assumption.

## A1. Paper results
|claim|verdict|
|---|---|
|reach = 961 lines|holds (sums of lines are lines; each line can be built)|
|239,506 = "full saturation"|wrong number: the program stops after two empty sizes. Full closure needs all 462,241 pairs|
|1/31 at three cases, 1/961 at four|holds|
|table of causes|mostly holds. "Too long: only by finding it" contradicts result 3, which proves membership without finding. The lucky-fit bound holds for noise, not for tasks sharing a structure (A2, point 5)|
|helpers, compression, simplification, edits never leave the reach|holds for abbreviations and edits in old words. A helper with a loop would be a new way to combine|
|any non-line table makes everything expressible|proof holds, for a prime. "Cheap to cure" holds for reach only; most functions stay far too long|
|81%, about 45%|81% holds; the file says **48%**. "One word: never or barely" is right at 9 and 10 words, wrong at 7 and 8 (88%, 82%). A second *random* table stood in for a helper|
|"breadth is paid on every task"|**wrong in this world.** The enumeration never looks at the task, so one kept list serves all 30. The shares in point 4 come from repeating the work|
|constant factor against exponential|holds for one fixed helper. A chain h₂ = h₁(h₁(x)), h₃ = h₂(h₂(x)) uses its argument once and still doubles each time, so repeating is not the only way|
|ceiling for possibility 3|**wrong as a ceiling:** a better mechanism also finds *better or earlier* helpers and saves later search. The ceiling is the arm *told*. "At most a factor k" holds if success can be checked|

## A2. EXTEND1 (my counts: φ random, half of the leaves are u; the design does not say how expressions are drawn, and it matters)
1. **Blind luck finds h where h is used often (requirement 8), and this rival (requirement 14) is missing.** φ given; an arm tries *every* helper once on five solved tasks and keeps the best. Knowing the recipe (4 to 6 words, x twice, no line) it has 135 candidates; without the hint, 1,310 (all non-lines up to 6 words). It picked the secret one, with hint / without: q = 1: 30 of 30 / 24 of 24; .75: 24 of 30 / 19 of 24; .5: 16 of 30 / 11 of 24; .25: 5 of 30 / 3 of 24.
   *Bill per field at q = 1, thousand combinations, a task not found charged 531:* repeated search: *word* 6,000 to 7,300, *store all* 2,400 to 4,800, blind 1,100 to 1,600 / 3,800 to 4,200, *told* 18. **List kept: *word* 531, blind about 820 / 3,300, *told* 1 to 2.** So with repeated search a helper-finder beats *word* at q = 1 almost by construction. With the list kept, *word* can never cost more than one cap, and the helper's gain is the 9 to 12 tasks *word* leaves unsolved, that is, questions. The verdict then hangs on the price of a question, which the stop rule leaves out.
2. **The word decides, not the helper.** Given φ, all other tasks without h are found within 10 words (they have at most 8). With the first failed task as the word: 20%; best of five: 53%. With 80% of leaves u: 6% and 20%. (Fields without h; with h the first failure may be a wrapped h.) If the word is bad every helper arm fails, and the rule would drop helpers for the wrong reason.
3. **Tasks with h are longer, not just "with h".** 34 to 40% have no expression over φ within 10 words, so they are lost for *word* by construction. 9 to 13% of secret helpers are plain lines.
4. **The editor is handicapped.** Two-place edits cost up to 118,300 combinations per stored expression of 8 words, *before* searching; the whole plain search to 8 words costs 51,831.
5. **Acceptance.** Wrong accepts, φ given: 0.7% without h, 2.5 to 3.2% with h, not 0.1%. Noise: 8 in 6,000. The bound is per look and assumes unrelated functions. Harmless if a wrong prediction means "go on asking" and not "failed".
6. **Stop rule.** Ten chances to pass (2 arms, 5 shares), no margin, questions ignored. With repeated search it can hardly fail at q = 1, unless both finders miss h or the editor (not built by me) keeps up; with the list kept it is open, and turns on whether h is found before one task has driven the search to the cap.
7. **Cap not stated.** All lines are found by 224,596 combinations, those up to 53 words by 169,664. With a cap of that size the control "too long" is empty or nearly so.
8. **Unfair or missing.** *Longer search* gets no new word, against the design's own rule. No arm uses experience only as an *order*. Simplification needs one sentence: merging already does it.
9. **Size.** Feasible (all arms I ran: 1 to 3 s per field and share) if *cost* chooses once per field; recounting after every solved task would take days (estimate).

**Smallest change.** (a) Two parts: *part 1*, which failed task makes a good word, no helpers; *part 2*, φ given to all, helpers only. (b) One kept enumeration per language, each combination charged once; report the repeated bill beside it. (c) Add the blind definer and the order-only arm; give *longer search* the new word; drop *random helper*. (d) Editor: one-place edits first, two-place edits in turn with plain search. (e) Same shortest length over φ for tasks with and without h; no lines; state the drawing rule and the cap, and draw the "too long" lines only from lengths that cap does not reach. (f) Pass only if *compress* or *cost* beats blind definer, editor, order-only and *word* at one share and by a margin named beforehand, in *one* total: combinations plus questions at a price named beforehand, 31 questions for a task not solved. (g) Count first: if the blind definer still finds h, take longer helpers or do not run part 2.

## A3. Does it answer the owner?
- **Recognising an inadequate language: barely tested.** After the first new word everything is expressible, so the certificate can work once per field. Better: before each outcome the system must say "outside", "too long" or "nothing found", scored against the truth in mixed fields.
- **Constructing an extension:** yes for words (part 1); for helpers only once blind luck fails. **Possibility 3** is measured, not tested; say so.
- **Rivals and bill:** close to the list, with the gaps above. *Compress* is an own version, not Stitch; the text says so. Look-ups in the kept list must be charged too.
- **Separately falsifiable:** the text only says that a pass means nothing for the Vagalinski Conjecture or HRLR. Add one line for each: which result, in which test, would count against it.

**Not checked:** *compress*, *cost* and the editor were not built; literature; the 4,140 to 4,280 runs; other ways of drawing expressions beyond two. Three of my jobs ran somewhat over the minute allowed. One early file-name search of mine ran over all `.md` files, the sealed ones included; it printed names only, none of them sealed.
