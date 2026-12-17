# X5 pilot 3, scored (exploratory; two throwaway bodies, one target seed, start chosen by free validation)

Accuracy on unmirrored entries, two bodies:

|Table, relation|free|snapped|polished|
|---|---|---|---|
|x−y, undo|.926, .938|.621, .780|**1.000, 1.000**|
|−(x+y), undo|.908, .926|.728, .773|**1.000, 1.000**|
|x−y, half / quarter (wrong)|.597, .542 / .682, .456|≤ .028|≤ .046|
|−(x+y), half / quarter (wrong)|.743, .260 / .642, .550|≤ .030|≤ .023|
|x+y, none|.363, .357|.473, .501|.384, .501|
|D24, none / undo|.204, .060 / .075, .046|≤ .119|≤ .119|
|Z2×Z24, none|.281, .096|.368, .248|.410, .197|

* a, b, c, d, f, g hit (d at .70). e **miss**: no x+y start was good enough to begin with.
* All 5 free fits with undo at ≥ .95 or .94 validation became exact; none below .5 did. Polishing finishes good fits and does not rescue poor ones.
* Z2×Z24 stays below .5, as expected if only its Z24 part is carried. D24 reached .12, cause not examined.
* Decision, as written beforehand: register X5.
