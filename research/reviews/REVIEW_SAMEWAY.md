# Review of SAMEWAY (1 January 2027, independent, own code)
**Verdict: stands with caveats.** The measured effect is real, and same topic under another label explains only a minor part of it. The wording claims more than was measured: a modest likeness of descriptions, not a shown structure, and nothing about the best way.

Programs and logs: [experiments/SAMEWAY/review](../../experiments/SAMEWAY/review/). [RULES.md](../../experiments/SAMEWAY/review/RULES.md) was written before the scores it governs; F and G were added after A was seen, before any other review score of B to G.
Score = how often a paper with the method stands before one without it, pairs of one subfield; .5 is guessing. Ranges draw whole methods.

| point | | main numbers |
|---|---|---|
|1 rules and leaks|PASS|own reader and own pair count: .695 [.672, .719], all 92 cases within .0005 of their log|
|2 labels|PARTIAL|38 of 60 papers really use the method; score on "used" papers .668|
|3 first sentence gives it away|PARTIAL|35% carry some method's jargon; without them .655|
|4 topic instead of structure|PASS for near topics, open for "structure"|79 to 83% of the signal is left with far topics only|
|5 cheap explanations|PASS, except the .84 share|style and year .559; the share is .75 where the own field has enough papers|
|6 wording|FAIL as written|see the fair sentence|

## 1. Rules
Registration commit 4be273fd (00:06:05) comes before the result commit 8c13f9ee (00:13:31), the vectors (00:08) and the logs. The run program is unchanged since. Git shows order, not that nobody looked earlier; the file with the unseen papers was written at 23:59, before registration, as the text says ("only counted").
No paper twice, none in both slices, no wrong group, no method named in a first sentence. 400 sentences embedded again on the processor: cosine 1.0000 with the stored vectors, so the order is right. Near-duplicates across groups: 8 of 30,426 above .95, 34 above .9. 46 "first sentences" are only "Context." or "Aims."; harmless.

## 2. Labels (60 random papers, one reader: me)
| | papers |
|---|---|
|used, wholly or as a part|38 (63%)|
|mention, rival, baseline or contrast|12|
|the subject itself|7|
|another sense (Wasserstein as a mere distance, homological perturbation, message-passing networks)|3|

| set | score | cases above .55 |
|---|---|---|
|wording says "used" (rough rule, 48% of papers)|.668 [.647, .690]|96%|
|11 methods whose name is unambiguous, others removed|.688 [.658, .723]|98%|
|unambiguous, used, no jargon|.640 [.609, .673]|87%|

## 3. Jargon in the first sentence
Own method's jargon in 14% of papers (game theory 45%, Kalman 26%), any method's in 35%. Dropping only the tested method's jargon: .670 [.649, .692]. Dropping all jargon papers: .655 [.637, .675]. About a fifth of the excess over .5 leans on such sentences. My list is hand-made and broad ("phase transition", "spectrum"), so some honest problem words were dropped too.

## 4. The main doubt
| test | all other fields | far only | random training of the same size | left of the signal |
|---|---|---|---|---|
|A: nearest subfields dropped until half the training papers are left (nearness from cross-listings in the whole library, no text)|.694|.660 [.639, .685]|.687|.83 [.78, .87]|
|B: 20 topic clusters; own and nearest dropped, pairs inside one subfield and one cluster|.664|.629 [.611, .648]|.662|.79 [.74, .83]|
|G: A and no jargon papers|.653|.614 [.599, .629]|not run|.75|

By my rule (two thirds or more left) the doubt "same topic, other label" is mostly answered. Even G meets the registered S1 (76 of 91 cases above .55), but barely.
It does not show structure. "Far" is the farther half, not unrelated. What travels can be the kind of task (estimate, optimise, track), shared vocabulary, or habit.

**F, real rivals.** Most pairs in the registered score compare methods for different jobs. Among methods that could do the same job (optimise; infer; take signals apart):
| reader | other fields | own field |
|---|---|---|
|as registered|.615 [.586, .656]|.721|
|trained on the family only|.663 [.632, .699]|.721|
|family only, used, no jargon|.621 [.591, .656]|.640|

So it is not only the kind of task. This is the number nearest to the conjecture. It is uneven: Kalman filter .80, message passing .77, Monte Carlo chain .58.

## 5. Other cheap explanations
| check | score |
|---|---|
|length, digits, formulas, wording style|.546|
|year / style and year|.533 / .559|
|pairs from the same three years only|.693|
|cap 200 instead of 600|.695|
|simplest reader (difference of means)|.678|
|every subfield counting the same|.684|
|without the best five methods|.673|
|range by drawing field groups instead|[.678, .720]|

**S3 is weaker than it looks.** The own-field reader learns from half of one group, sometimes 15 papers with the method. Share by papers in the own field: 30 to 99: .97; 100 to 399: .84; 400 and more: **.75 [.69, .79]**. S3 still holds, but .84 should not be quoted as "how much is shared". (Looked at after seeing results.)
**S2** is small (+.032) and compares a pretrained model with bare word counts. The model has read such papers; "beyond the words" may be its knowledge of synonyms.

## 6. Wording
**Strongest fair sentence:** "From the first sentence of a summary, a reader trained only on other fields orders papers with and without a given method correctly in about 70% of pairs from one subfield (50% is guessing); about 66% when nearby fields are left out, and about 62 to 66% among methods that could do the same job. So the methods authors name go together with something in how problems are described that carries across fields."

**Not to be said:** that hidden structure was found or decides anything; that the fields are "unrelated"; that the chosen method is the best one; that 84% is shared; that people "choose" by it (a third of the labels are not choices). For the conjecture: it passed a test it could have failed; weak support, and habit or kind of task would give the same picture.

## Not checked
Whether authors chose well. Whether the language model's own knowledge carries the signal (needs a reader without pretraining stronger than word counts). Papers naming two methods, or none. Whether the 24 methods or the unit were tuned beyond what the pilot logs show. A second reader for the 60 labels. No control of G with the same training size.
