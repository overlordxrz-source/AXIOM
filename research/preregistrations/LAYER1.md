# LAYER1: can a small trained map on a frozen model bring together situations of the same law, for laws it never saw?
*DRAFT, 26 December 2026. Not registered. Programs `experiments/layer/{layer1,calib}.py`. No text written, no inner state computed.*


> **14:10, attacked by two fresh agents before registration ([all objections](../../results/LAYER1/check/objections.json), scripts beside it): do not register as written.** The core holds (no leak of tested laws found). To be repaired, all accepted:
> 1. **Cousin laws** left in training give a false yes (3 of 3 made-up worlds; 33 of 71 links have a close cousin). *Whole families held out*, outer and inner folds. Two agents, each alone, list close pairs from [the laws](../../results/LAYER1/laws_for_sorting.txt) before anything is computed; a pair counts if either names it.
> 2. **The broad kind of law** ("an optimum", "a balance") passes for the law (7 of 7 worlds). *The partner is also ranked within its own kind;* "law" may be said only if trained beats untrained there too. Kinds sorted by the same agents, beforehand.
> 3. **Written side by side:** each tested link was written down by one author in one entry (3 of 3 worlds). *Partners from another entry only.*
> 4. **The shuffle was too kind:** wordings of one thing in one field must move together, and one lot per shuffle must serve all folds (gate passed 5 of 12 and 9 to 20 of 100 worlds without law).
> 5. **One verdict, V1.** V2 and V3 can say yes when nothing was learned; they go beside, with the untrained figures.
> 6. *All laws decide,* not only the 71 links, which are too few and were looked at; the 71 are reported beside.
> 7. "Not shown" is never read as "absent": give gain and interval. One control on real states, *law shown* (other members of the tested law stay in training).
> 8. Arms added beside: *reworded* (learns only from pairs of one field), *names only*. Smaller shrinkage .03 added. "About 446 things and 467 law-with-two-fields combinations" goes beside "788 and 2,802". Fields are not new, laws are: a *relative* of arm A+, not A+.
> 9. The header is out of date: the texts exist, and [INNER2](INNER2.md) has scored untrained states of 553 of the 788 on them.

**The owner's question** (26 December): does HRLR have to be in the training, or can a layer be added to an already trained model? **This test answers a first part only:** can the likeness "same law, other field" be *learned* on top of a frozen model from examples of some laws, so that it holds for *other* laws? It is arm A+ of test T3 ([assessment](../assessments/hrlr/ASSESSMENT.md), section 6): an ordinary map, trained **with** supplied pairs.
**It does not test** whether the space must be a *second* one beside the model's own, whether the model can read it and write back, whether such links can be found *without* being told pairs (which is what HRLR asks), or whether a link helps to solve anything.

**Material was already here.** ~~"The wall is pairs to learn from, 103 known"~~ *(HANDOFF and my message to the owner, 26 December, 09:18: wrong. I had counted only the one link per law that was looked up.)* KNOWN1 collected 905 links in 287 laws. Used here: links that *both* mergers call exact, own on both sides, free of reserved fields **and of change over time** (whether that falls under the reserved "time" is open); laws joined when either merger joins them; 14 laws near a reserved field or taken out taken away whole. **Left: 137 laws, 788 situations, 2,802 pairs from different fields.** The grouping is the word of Claude agents; only one link per law was looked up in a source. *Noisy teacher.*
**Test links:** the sourced links of KNOWN1 that are left, 92; **71 decide** (names share no word stem), as in MATCH1 and INNER1.
**Texts.** Claude Haiku describes all 788 anew, from field and name only, the *plain* instruction of MATCH1 word for word, 61 calls of 13, never two of one law in a call. *Plain, not bare: chosen after seeing in INNER1 that the model orders plain texts better (64 against 45). That favours the untrained states as much as the trained ones.*
**Model.** The open 3B model of INNER1, frozen; average inner state at steps 8, 15, 22, 29, 36, 43 (evenly spread, not picked from the INNER1 table) and the word vectors, step 0.
**Map.** Each component divided by its spread, the 64 or 256 strongest directions, then the directions in which *partners from different fields* differ are shrunk (closed form, no random start). Partners of the *same* field teach nothing: they are often one situation in two wordings. Step, size and shrinkage are chosen inside the training laws.
**Held out: whole laws,** five parts, four different divisions. Out of training as well: every situation whose name is half the same as a tested one. Pool of a question: all situations of the held-out laws from other fields, without further members of its own law; 87 to 208, by chance 4% in the first five. *No trained-on situation is in the pool.*

|arm, all on the same texts and pools|what it answers|
|---|---|
|**trained**|the map|
|**shuffled laws**, 99 times|the same map and the same choices, but partners drawn by lot within each field: "any second training helps", "it only removes the field"|
|**untrained**|the same treatment with the spread of all situations instead of partners|
|shared words|the cheap address|
|trained / untrained on step 0|"word vectors are enough"|

**Three separate verdicts,** measured per law (share of its two sides whose partner is among the first five, average of the four divisions), .05 each:
1. **V1, learned and carried over:** trained beats the shuffled maps (place among 99) *and* untrained (sign-flip test over the laws).
2. **V2, better than shared words.**
3. **V3, the inside is needed:** trained inner states beat trained word vectors.

**Reading, fixed now.**
- *V1 yes:* law can be learned on a frozen, already trained model and holds for laws not shown. An ordinary map did it: nothing here calls for a *second* space. Next: the same without being told the pairs, then joined back to the model.
- *V1 no:* with 110 laws to learn from, a map of this simple kind does not carry law over. That is a warning for this material and this kind of map, not a refutation of HRLR.
- *V1 yes, V2 no:* the map learns something, but is no better address than words.
- *V3 no:* what is learned could as well be learned from word vectors.
**Smallest gain that would show** in 8 of 10 cases: about 8 to 11 points (spread per law .25 to .35).
**Controls on made-up states** ([output](../../results/LAYER1/controls.txt); same laws, fields and links, 2 divisions, 19 shuffles): no law in the states: V1 says yes in 0 of 6; weak (.3): 0 of 3; stronger (.45): 2 of 3. *So a small effect will be missed.*
**Limits, known now.** Laws held out can have cousins in training (diffusion, diffusion with loss). One small model. Texts, grouping and links all come from Claude. Known links only.
