# X5 pilot, scored (exploratory; two bodies, one target seed, best of three starts by validation)

|Table|none|half-turn, linear (wrong)|undo, linear|undo, mlp|
|---|---|---|---|---|
|x−y|.030, .053|.292, .113|.432, .046|**.926, .938**|
|−(x+y)|.099, .137|**.909, .932**|.953, .936|.908, .926|

x+y without a relation: .363, .357, a poor draw.

* a **miss** on one part: linear undo gives only .842 and .904 on −(x+y) by construction. mlp passes; half ≤ .05 as expected.
* b hit (.932 against .042 and .203), **but confounded**: the winner is an mlp and the wrong relation was only run linear. Linear undo (.239) is about as good as linear half (.203).
* c **miss**: the wrong relation does as well as the right one on −(x+y).
* d **miss**: mlp is better on both tables.

**Wrong argument, withdrawn:** "half should fail on −(x+y) by algebra". That holds only if symbols stay on the encoder's circle. Free 128-dimensional symbols need not, and any relation that changes the code between slots partly unties them. So success with a relation is not evidence that the relation is *used as meant* unless an equally flexible wrong relation fails. X4b's off-diagonal argument had the same proviso ("for an exact body").
