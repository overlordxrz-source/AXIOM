# Near-ties between two ways of packing a file: does structure help there?
[Registration](../../research/preregistrations/FILEWAYS.md) · [registered log](test_knn.log) · [second learner](test_krr.log) · [afterwards](after.log) · by Claude, 31 December 2026, 00:01

**Status: reviewed by a fresh agent ([review](REVIEW.md)); its seven corrections are in (31 December 2026, 00:12). Point 1 failed. Point 2 reached its line, but the control failed, so by the registration nothing counts.** The test is over: no second pair, learner or cut on this material.

**In one line:** the material did not contain the contest I had registered. In the eight unopened file kinds one way wins in 0 to 7% of the files and the other in the rest, so naming the usual winner without a look or a try has the lowest average loss over the fields of everything in the plan. **For the Vagalinski Conjecture: no support.** Point 1 failed on this pair; the material is too one-sided to say more. ~~No evidence for it and none against it.~~ (too mild: a prediction failed)

|registered|result|verdict|
|---|---|---|
|1. Build names the better way in the closest tenth, above one half and above the usual winner|.773 [.709, .838]; usual winner .843; difference −.069 [−.131, −.010]|**failed**: worse than the usual winner. "Above one half" comes from one field: outside tables (32 files) build is right in .38, the usual winner in .66|
|2. Tries allotted by build's guess of closeness beat equal tries|77% less loss [74, 80]; fields drawn too [41, 93]|reached its line, **does not count**|
|3. Control: descriptions of other files give neither|allotment by wrong descriptions: 7.6% less loss [2.2, 13.5]|**failed**|

**Why the control came out** (seen afterwards; two causes, the second found by the reviewer). *First:* The rival "equal tries" was weak. With 0 or 1 try it leans on the usual winner and loses .074 (thousandths of a bit per byte, all eight fields). With 2 to 8 tries it starts to believe the tries (at 2 and 3 only in packs and fonts) and loses 2.1 to 5.2, because how far to trust them had been learned on other fields, and single chunks of a file mislead. A plan that gives many files only one try, for whatever reason, leaves them with the usual winner and looks clever. Allotment by build loses .61, by look .22, by the tries themselves .89, by wrong descriptions 1.92. A lottery between two numbers of tries picked afterwards on the test fields would lose about .11; one planned on the other fields, as registered, picks 8 for everyone and saves nothing. *Second:* the shuffled control was not empty. Each training field is predicted from the other fields, so with useless descriptions the guess is about the mean of the *others*, high where the field itself is low (correlation −.93 to −.96). The control thus knew the field, upside down. With each field's own mean taken out the saving is gone; without that, 15 of 16 new shuffles save, .04 to .13. **So nothing here beats not trying at all**, and the 77% measures the weakness of my rival.

**What went wrong in the design.**
1. I chose the pair because each way won about half of the practice files. That came from two practice fields against two others; I did not ask what happens if the new fields are one-sided, and set no rule for it. 95 of the 127 closest files come from one field (tables), where one way wins 93% anyway.
2. The rival had to be allowed to use fewer tries than it is given. A bill for tries does that; a fixed average does not.
3. **A shuffled control inside leave-one-field-out training is not free of signal.** Take each field's own mean out of the predictions first. Whether older tests here with the same build of control are touched was not checked.
4. One chunk is a poor try: the sizes of single chunks have long tails, far from the normal noise that WORTH_AT_THE_TIE assumes.

**What may be kept, as a remark and no result:** on real files the usual winner of *other* kinds of files was right in 98% of the files, more often than any chooser that read the file; but the same rule was right in only 23% (source) and 19% (web) of those practice files. That is a property of this pair and these kinds.

**Forecasts:** point 1 .25, no. Point 2 .12, no (does not count). Control .92, **no: my worst miss**. Self-allotting tries beat equal tries .90, yes, against the same weak rival. They beat the allotment by build .90, no.
