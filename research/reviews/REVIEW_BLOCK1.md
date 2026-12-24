# Review of BLOCK1 (25 December 2026)

Independent reviewer, no share in the work. Programs and raw output of the review: session scratch folder `review_block/` (not kept in git).

## Result
1. **The registered result stands:** after abcd, block-4 networks learn 5pt faster than block-3 networks (B1a, p = .00002).
2. **The headline does not.** "The form decided whether a new question was learned **at all**" is an artefact of the recipe (step .001,
   stop at 3,000). With step .0001, 6 of 7 block-3 networks learned 5pt (7,000 to 17,600 updates; the seventh stood at .90 after 20,000). What survives is **much slower**, not **never**.
3. **The look-up rival, tested as a learned layer, holds:** a small layer behind the network's old 60 answer scores learns 5pt in 10 updates in every block-3 and block-4 network.
   On the inner state itself the difference stays: with a small curved layer there, block 3 (702, 704) is still 3 to 14 times slower.
4. **Linear translation: the measured failure after steps 0 to 2 stands**, but on few independent pairs, and Schur's lemma covers less of it than the page suggests.

## 1. Registration and numbers (recomputed: all right)
- Registration 23:35:06, reader with the rank test 23:35:25, first output file opened 23:35:30. The change before the run brought the reader in line with
  the registered test (it had used another test). The change after the run touches one loading line. No rule changed.
- Seeds 701 to 712 do not occur earlier in this family (the same search does find them in the registration).
- All counts and update numbers follow from the 36 raw lines (own reader). Rank test by full enumeration: 1 of 50,388. Block 3 against 5 in learning abcd: p = .00017.
- Replayed 3:702, 4:702, 3:710: identical (none / 90 / none on 5pt; 490 / 1,120 / none on 6pt).
- Two of the 12 "0 of 12" (701, 710) stood at .75 and .83 when the cap came. They were cut off, not stuck.
- Small gap: the registration's "4 of 4" block-4 networks and "once 1,560" rest on a fourth network found only in `scratch/ding2/b1_try.txt`. The committed files hold three.

## 2. The block measurement (checked exactly by computer)
- The projector is right. Built from left and from right multiplication it is the same matrix, so the convention cannot matter.
- An odd rearrangement of the five points keeps the group table, swaps 3 and 3', and keeps 4 and 5. One such symmetry also keeps both new questions. 3, 4 and 5 differ in size, so no symmetry can swap them.
- **"One block" is true of the class means only.** In five replayed networks and one earlier block-5 network, g explains just .30 to .44 of the final state's variance; the rest is
  leftovers of a, b, c, d. Among 18 earlier solved networks, 2 are mixed (.41/.58 and .56/.44).

## 3. Is "block 3 does not learn 5pt" about the form or about the recipe? Both, in different parts
Updates until .95 on 5pt, one retraining seed. "-" = not within the cap (3,000 for the first three rows and the row "ReLU layer on the state, all weights", otherwise 10,000).

|recipe (new linear output unless stated)|block 3: 702 / 704 / 710|block 4: 702 / 704|
|---|---|---|
|registered (.001, decay .1)|- / - / - (.20, .20, .83)|90 / 50|
|decay 0|- / - / -|90 / 50|
|random output start|- / - / - (all about .60)|210 / 170|
|step .0003|- / **5,000** / - (.89)|210 / 140|
|step .0003, decay 0|- / **4,390** / - (.90)|210 / 140|
|step .0001|**9,420** / **9,680** / - (.83)|590 / 360|
|step .0001, decay 0|**8,860** / **9,560** / - (.84)|590 / 360|
|shared layer and output only, .0003|- / **6,320** / - (.86)|- (.88) / 170|
|half short 5pt questions, .001|- (.60) / - (.92) / - (.60)|130 / 90|
|ReLU layer on the state, all weights, .001|**920** / **550** / - (.80)|90 / 40|
|ReLU layer on the state, all weights, .0003|**690** / **790** / **2,160**|210 / 80|
|ReLU layer on the state, network frozen|**1,230** / **1,270** / **2,330**|220 / 110|
|ReLU layer on the old 60 scores, network frozen|**10** / **10** / **10**|10 / 10|

- Same cap for the rest, step .0001, decay 0, 20,000 updates: four more block-3 networks 7,750, 17,590, 6,980, 16,210; 3:710 not (.90). Two more block-4 networks: 60 and 3,880.
- Block-3 networks that succeeded with a linear output still had .94 to .98 of their class means in block 3. Which small part they used was not measured.
- Control: the untrained network learns 5pt with none of the five added-layer recipes.
- **Speed claim:** in the pairs with the same start number (702, 704) block 4 was ahead under every recipe with a new linear output, 15 to 37 times faster where both arrived. One overlap across numbers: with only the shared layer trained, 4:702 failed (.88) while 3:704 needed 6,320.
- Run but not in the table: fast output layer (3:702 none, 4:702 720); shared layer at .001 (none, 9,470); short questions at .0003 (block 3 none, .85 to .89; block 4 290 and 230).
- **Collapse is real but not the whole cause.** Under the registered recipe the old answers of 3:702 fall to .36 after 10 updates and .02 after 300. On 6pt they fall too (.07 after 300), yet 6pt is learned.
- **Likely reason (block arithmetic proved; its role in training assumed):** products of two block-3 codes contain blocks 1, 3 and 5; block 4 first appears with three. So 5pt lies further from
  block 3 than 6pt does. That predicts slower, not impossible. A new *linear* output alone, on a pure block-3 code, can do no better than guessing in loss (Schur).

## 4. Networks trained directly on 5pt, from the same starts (step .001 unless stated)
- Without short questions: block 4 learned it in 7,650 and 6,900 updates, one not in 30,000. Block 3: 0 of 2 in 30,000.
- With half short questions: none within 10,000 (steps .001 and .003, two starts per block; .0003, one start). Block 4 sat at .40, block 3 at .19 to .25.
- At step .0001 without short questions, 20,000 updates, one start each: block 3 .20, block 4 .70 and rising.
- So **earlier learning helps a lot** (block 4: 50 to 90 instead of about 7,000; block 3 at step .0001: learned, against no sign from scratch). But **the starting codes alone already favour block 4**, without any earlier
  solution. In the raw lines 3 of 5 block-4 networks that had *not* solved abcd also learned 5pt. The effect is not purely one of "the form of a finished solution".

## 5. Translation
- The 14 pairs are ordered pairs of only 6 networks (12 different pairs, none with block 5). Only 3 have the same block, and one of those is weak (.21, .07, .09).
- **Schur, exactly:** for exactly pure, different blocks the *least-squares* map after the last step is zero, and no linear map there beats guessing in *loss* (*accuracy* is not covered). Measured there: 0 to .04 of the
  receiver's state predicted. The page's maps sit after steps 0 to 2, where nothing is forced: .02 to .16 was predicted (an untrained donor gives as much), answers at chance. The maps trained on answers are not covered at all; their failure is only measured.
- My own linear maps trained on answers (4,000 batches), different blocks, after step 2: .03 to .11. Same block: 1.00. So the contrast there is real.
- **Maps that succeed between different blocks prove nothing about shared form.** A curved map after step 2 gave .99 to 1.00 and a linear one after step 3 .72 to .96 (four ordered pairs), **but an untrained receiver does about as well** (.99 to 1.00, and .74 to .83):
  the added map does the work. After step 3 it lives on impurities: with the receiver's output layer made exactly pure it falls to guessing. A 60-entry table gives 1.00 and carries only the answer.
- After step 0 my test says nothing, since even the same block gave only .35.

## 6. Wording to change in BLOCKS.md
- Short answer: "the form decided whether ... learned at all" becomes "the form decided **how fast** a new question was learned with a new linear output; at the registered step size block 3 did not get there within 3,000 updates, at a ten times smaller step 6 of 7 did".
- "A linear translation ... did not work": add "after steps 0 to 2, in 11 ordered pairs from 6 networks". "Forced by mathematics" holds only for the least-squares map after the last step with exactly pure blocks. "A curved translator should work" is true but empty: it also works into an untrained network.
- "Every network had the information needed" becomes "each solved network's own answer, passed through a table of 60 entries, gives the new answer". The table reads the answer, not the inner form, and the raw symbols hold the information as well.
- "The form decides what can be learned next" (section 5) becomes "how easily, for a given way of retraining". "Lies in one block" needs "the class means of".

**Not checked:** 6pt and block 5 under other recipes; more retraining seeds; the abcd learning rates (12, 7, 3) at other step sizes; the METHOD1 retraining behind section 4 of the page; the literature. The variants are exploratory, on few networks, and chosen after seeing the result.
