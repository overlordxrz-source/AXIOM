# SHELF4: does the inner step find a relative in a long shelf of strangers' texts? (registered 27 December 2026, before any inner state of this shelf was made)
**Founding question:** HRLR, the finding of links in a soup of unrelated text. In HOLE1 the finder chose among 38 notes, all written for the purpose. A real shelf is long and mostly about other things. Competing explanation to be removed: the inner step only recognises notes *written in the same manner*, not the same build.
Nearest tried: [HOLE1](HOLE1.md), different now: 4,000 texts by strangers around the notes instead of 37 others of the same make; [INNER5](INNER5.md), different now: there about 190 candidates, all written by models from laws; [SHELF3](SHELF3.md), different now: shared words failed on this shelf.
**Material.** 12 stories with a hole (as in HOLE1, without the observed number); the shelf: 4,000 of the 71,896 manual passages, drawn by lot, HOLE1's 38 far notes (two to four belong to each story's kind), and 8 manual passages that hold a rule of the order, land or fund story (found with search words, named in the program). A sample gives the same *share* as the whole shelf; the whole would take ten hours.
**Finder:** step 29 of the local model, centred and scaled as in SHELF1 and HOLE1, nothing learned, nothing chosen here. Beside it steps 0, 8, 15 and shared words (words have been looked at already: middle place 456 of 4,000, notes of other kinds 418, so words put the notes forward only for their manner).
**Measure.** The place of a story's own notes: how many of the 4,000 lie nearer. For each kind the mean of the logarithms, kinds as clusters (12, t 2.2). *Manner* is measured by the notes of other kinds, written by the same hand in the same way.
**Reading:**
|label|when|what follows|
|---|---|---|
|FINDS|middle kind at place 20 or better, own notes ahead of notes of other kinds and of shared words (both upper ends below 1)|the first 20 *strangers'* passages for each story go to the blind judge of SHELF3: does this finder bring rules nobody planted?|
|FRONT PART ONLY|own notes ahead of the others, place 21 to 200 (or not ahead of words)|a second, cheap reader over a few hundred texts would be needed; count first whether that pays|
|TOO FAR BACK|own notes ahead of the others, beyond place 200|a finished model's inner step is no finder for long shelves; a layer that learns to see build is needed|
|STYLE OR NOTHING|own notes not ahead of notes of other kinds|as above, and HOLE1's finder figure is explained by its short shelf|
**Told beside, decides nothing:** the places of the 8 passages in the manuals' own language, the hardest and most natural case.
**Forecast:** FINDS .30, FRONT PART ONLY .40, TOO FAR BACK .10, STYLE OR NOTHING .20. Middle place of the 8 strangers' passages 400 or better: .40.
**Controls:** made-up states give STYLE OR NOTHING twice (seeds 1 and 2). Sizes and rule fixed here.
**Limits:** planted notes were written from the rules; one model, one step; own notes include sister rules of the same place in the story, as in HOLE1; runs only while fewer than two other heavy programs use the Mac, waits otherwise.

## Result (27 December 2026, 15:47; run and read once as registered, [log](../../results/SHELF4/rank.txt)): **FRONT PART ONLY** (not reviewed yet)
4,058 texts, 378,083 tokens, 29 minutes of reading by the local model (and 16 of waiting for others). Made-up states: STYLE OR NOTHING twice. No error line.
|order of the 4,000 strangers' texts|own notes, middle place|own notes among the first 20|notes of other kinds, middle place|own against other kinds, factor|
|---|---|---|---|---|
|blind|2,000|.005|2,000|1|
|shared words|456|.18|418|.76 [.25, 2.30]|
|word vectors (step 0)|1,493|.08|2,272|.41 [.17, .96]|
|step 8|222|.32|2,491|.11 [.02, .46]|
|**step 29**|**84** (by kinds: 116)|**.39**|2,528|**.06 [.01, .25]**|

1. ~~**The manner of writing is not what the inner step sees:** notes of other kinds, by the same hand, lie at 2,528, no better than blind. Shared words do bring them forward (418), so for words it *is* the manner.~~ *(Wrong, see correction 1.)* **Once the manner is taken out by centring, own notes lead notes of other kinds.**
2. ~~**It is all or nothing by kind.**~~ *(Wrong: inside one kind the places run from 1 to 3,892.)* In 8 of 12 stories at least one own note is among the first 20 of 4,000 (queue, walk, news, stock, land, tank, fund, cut), in 10 among the first 100. *merge* and *offers* are lost (nearest own note at 1,307 and 268).
3. **Not shown to be ahead of shared words** (.29 [.07, 1.13]), and too far back for a finder without a second look: middle kind 116.
4. **In the manuals' own language, the case that counts,** ~~hardly anything~~ **a weak hint, too far back to use:** 2 of 8 are among the first 100, by lot .2 would be; geometric mean 760, as good by lot in 4.5 of 100, but the 8 come from only 3 stories. The 8 passages known to hold a fitting rule lie at 30, 89, 682, 942, 1,522, 2,718, 3,919 and 4,000. Two of the four passages on doubling the waiting time are in front, the other two at the very end; the *all or nothing* of `git apply` is not in front.

**The count that the label asks for** ([log](../../results/SHELF4/pays.txt), made after the result): a second reader that goes through the first 100 of 4,000 would meet an own planted note in 10 of 12 stories, for .4 of the price of asking the solver once more. ~~On the whole shelf (71,896) the same share is 1,800 texts, the price of about 7 more askings; and 7 more askings alone would solve about .73 of the cases of HOLE1 (from its own first and second lists), more than one fitting note did (.54). **So a second reader pays on a short shelf and not on the real one, for this solver and these rules.** A link has a job only where asking again does not help: here 4 of 19 rules (*comes back*, *rolls off*, *double after a gain*, *to the last turn*), each solved in at most one asking of ten.~~ *(Replaced by corrections 2 to 4.)*
**Forecasts:** FINDS .30 no, STYLE OR NOTHING .20 no, strangers' passages at 400 or better .40 no (1,232).
**What this changes:** the finder that was good among 38 notes is a good *first sieve* on a shelf of strangers (it throws away 97% and keeps the note of the missing rule for 10 of 19 rules), no finder. Whether it can see build in texts that were not written for the purpose stays open and looks doubtful.

### Corrected on the record (27 December, 15:55, after an adviser's objections, before any review; [log](../../results/SHELF4/pays2.txt), [program](../../experiments/shelf3/pays2.py)). The registered label is not touched.
1. **Manner is the strongest thing the inner step sees.** Without centring stories and shelf apart, all 38 notes, own and others, stand before all 4,000 strangers' texts (middle place 1 and 1; factor .74 [.60, .91]). Centring takes away by construction what all stories have in common, so the 2,528 of the other kinds says nothing about manner. Shared words treated the same way: own 2,746, other kinds 2,981, factor .64 [.24, 1.69]; step 29 then leads words by .10 [.03, .38] instead of .29 [.07, 1.13]. *So the lead over words depends on whether words get the same treatment.*
2. **Only the note of the missing rule can help,** not any note of the story's kind. Its middle place is 61 (19 rules); it is among the first 100 for **10 of 19 rules, 39 of 77 cases** (shared words 7 and 27).
3. **Note against further askings, on the same 41 cases:** the note solved .54, one more asking .27. As much as the note would take between 3 and 5 more askings by two ways of estimating, more than 8 by a third (chances taken from second lists alone). On the shelf of 4,000 the reading costs .4 of an asking: **there the note is the cheaper way.** For the whole shelf (about 7 askings, *if* there is just one relative however long the shelf) the three estimates say .69, .68 and .49 against .54: **not decided.** All this is calculated beyond what was observed: only one further asking was ever made.
4. **Where a link has a job, as seen:** asking again hardly helped and the note did in three rules: *only a silent one stops him* (1 of 5, with the note 4 of 5), *to the last turn* (0 of 5, 3 of 5), *all or nothing* (1 of 4, 3 of 4); a trace in *rolls off* (0 of 6, 1 of 6). *Comes back* and *cut again*: neither helps. *Double after a gain*: never in view.
