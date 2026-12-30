# Review of FILEWAYS
By a fresh reviewer (Claude), 31 December 2026. Own program, on the stored .npz files: [review_check.py](review_check.py).

**Verdict: the decision stands (point 1 failed, control failed, nothing counts). The figures reproduce. The explanation of the control is half right: the control itself carried a signal, which the author missed. Some sentences are too strong.**

|item|result|what I found|
|---|---|---|
|1. Key figures|PASS|First way wins 0 to 6.7% per test field. Usual winner .843 of the 127 closest files, .982 of all; 95 of 127 from tables. Loss of naming it .0742. Equal tries at 8: 2.128 (author 2.103). Build in close calls .77.|
|2. Frozen programs, leaks|PASS|Since 1503aa80 only after.py was added. By reading the code: no judged field in training, weights, cuts or plan. No duplicate hashes. File times fit a measurement begun just after the commit.|
|3a. Verdict|PASS|Point 1 fails on its own. For point 2 the strict reading is right, though the registration did not say which interval binds the control (fields redrawn, it includes 0).|
|3b. Why the control came out|PARTIAL|See below. No bug found in allotment or averaging.|
|4. "No evidence for and none against"|PARTIAL|"None against" hides a failed prediction.|
|5. Other sentences|PARTIAL|See corrections.|

**Right in the explanation.** With no plan below 4 tries allowed, the control's saving vanishes (−.00 to .01) and build's falls from .72–.78 to .10–.27. Build's plans with bins drawn by lot save .75, as much as build itself: the 77% comes from the plan, not from reading the file. With the weight chosen on the judged field, equal tries never lose more than .074, so poor transfer of the weight is the cause. Packs alone make up 84% of the rival's loss at 8.

**Missing.** A true lottery, its plan learned on the other fields as registered, chooses 8 tries for everyone in all eight cases and saves 0. The .11 lottery picks its two numbers on the test fields, in hindsight.

The shuffled control finds the one-try plan because its training predictions are not empty. Each training field is predicted from the others, so with useless descriptions the prediction is about the mean of the *others*: high where the field itself is low. Over training fields, predicted and true closeness correlate at −.93 to −.96. The bins reveal the field, upside down; hence plans like [1, 1, 16, 12] against build's [16, 12, 1, 1]. Taking each field's own mean out of the predictions removes the saving (−.01 to .01, no interval above 0). With it, 16 fresh shuffles save .04 to .13, interval above 0 in 15, touching 0 in one. So the failure is systematic, not an unlucky shuffle, and needs both causes: the weak rival and the leak of field identity.

**Point 1 is weaker than it looks.** In tables, build, look and the usual winner all score .905. In the 32 closest files outside tables build scores .38, the usual winner .66, the second learner's build .67. "Above one half" comes from tables alone.

**Corrections asked for**
1. Add the second cause to "Why the control came out" and "What went wrong": a shuffled control with leave-one-field-out predictions is not free of signal.
2. Lottery sentence: say its numbers were chosen on the test fields afterwards, and that a lottery planned as registered saves 0.
3. Replace "no evidence for … and none against it" by: "No support. Point 1 failed on this pair; the material is too one-sided to say more."
4. "Beats everything else here": add "in average loss over the fields". In resources, 16 or more equal tries lose less (.22 against .32); in close calls the second learner's build ties (.845 against .843).
5. "With 2 to 8 tries it starts to believe the tries": at 2 and 3 tries only in packs and fonts.
6. Point 1 row: add .38 outside tables.
7. The 98% remark: add that the same rule was right in only 23% (source) and 19% (web) of those practice files.

**Limits.** Ten shuffles read 16 random chunks a file, six all 64. Control runs took 73 to 80 seconds, slightly over budget.
