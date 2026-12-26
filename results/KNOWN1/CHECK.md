# Stage 2: what a checker does with each card
A card says that two things from different fields obey the same rule, what corresponds to what, and which known result of one side answers a question on the other; `hint` is what the writer remembers about who says so. The cards, hints included, were written from memory and may be wrong. "No" is a full answer.

|name|value|
|---|---|
|`card`|number of the card|
|`stated`|1 if you **opened** an outside source (page, paper, book chapter, lecture notes) that itself says these two things, or two things of these same two kinds, obey the same relation, or that carries the formula of one over to the other. 0 if you found none after at most four searches and four opened pages|
|`source`|its address and, in your own words, what it says there (at most 25 words; no copied sentence)|
|`excerpt_only`|1 if only a search excerpt says so and the page would not open; then `stated` is 0|
|`same`|1 if the relations are the same after renaming: write both down as formulas and compare; check every listed correspondence. Also in a stated limit or in the standard idealised description of each side. 0 if only alike or if one side is described wrongly|
|`formulas`|both relations, side by side, in short|
|`answers`|1 if the known result of one side gives a definite number for a concrete question on the other. Make up a tiny example and calculate it|
|`example`|the example and its number, in at most 30 words|
|`why_not`|for every 0: the reason in a few words|

Judge `same` and `answers` yourself, from the standard description of each side; do not take them from the card. Two sources that treat one side each are **not** a source for the link.
