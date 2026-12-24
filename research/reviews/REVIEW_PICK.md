# Review of PICK and of section 2b of BLOCKS (25 December 2026)
Independent reviewer, no share in the work. Own group, projectors, learners and translation code; all programs and raw output in the
session scratch folder `review_pick/` (not in git). "Pick" = choose one form or the table by leave-one-out.

## Result
1. **PICK: the numbers stand, the explanation does not.** Pick beats the table as stated. But on the same 40 examples *weighting* the forms is
   far better on A and within .013 on B, and **one form alone, read with a simple curved reader, beats all four forms picked**. So the test does not show that several forms are needed (exact forms).
   It shows that a straight-line reader inside one block is a weak reader.
2. **The stop rule does not fire, also not for a tuned fixed blend** (level with Pick on A, .06 to .11 behind on B). So adapting to the question matters. *Restricting the choice to one form* is what costs: fitted weights do better on A, about the same on B.
3. **2b: the symmetry and the counts stand (5 of 5, 0 of 6). One number is wrong: the range is .47 to 1.00, not .54 to 1.00.**
4. **2b: "the route matters too" must be withdrawn as written.** It rested on one middle network. In 21 new pairs with matched form, same route gives .07 to .82, different route .02 to .71.

## 1. PICK, order of events and numbers
- Design first: consistent with commit (00:52:52), forecasts in the ledger and output (opened the same second, finished 00:53:06); file times alone do not prove it. *Not mentioned:* the committed program
  crashes in the line that scales Smooth; it was repaired five seconds later (harmless). The trained runs and the fair one-form rival came after the first result; the design does not contain them.
- `pick_fair.py` replays line for line; the trained runs were not replayed but agree with my own code (Pick .593, .649 against .596, .654). Own code, fresh draws, 12 question sets, n = 40 (spread between sets .001 to .017):

|reader (all but "as published" keep the seen answers)|A|B|M: mixed blocks|C: shuffled|
|---|---|---|---|---|
|table|.518|.592|.586|.555|
|Pick as published|.690|.695|.580|.545|
|Pick|.696|.713|.607|.562|
|best single form or table (5 on A, 3 on B)|.622|.655|.596|.560|
|fixed blend, tuned on A and B together, other sets|.702|.605|||
|Pick, ridge strength and form chosen by likelihood|.701|.736|.627|.571|
|**blend, weights and ridge chosen by leave-one-out**|**.802**|.700|.630|.575|
|**block 3 alone, curved reader**|**.824**|**.743**|**.656**|.582|

- *Curved reader:* from the seen examples estimate how often two elements share an answer, for each value of their inner product in the form (four numbers), then vote.
  *Proved:* in block 3 the five kinds of pairs have five different inner products (3, -1, 0, 1.618, -.618), so this one form already holds everything the four block readers use.
  *I added it after seeing the results, and its five levels suit this group.* It also wins at 10, 20 and 80 examples. Subgroup search (.93 on A) stays ahead of all.
- M is my family without a built-in winner (random functions over all blocks). There published Pick is no better than the table (.580 against .586).
- Seven natural questions (where does g send point 1, number of fixed points, and so on): table .63, block 4 or table .73, Pick .76, curved block 3 .80, fitted blend .82.

## 2. Is the test fair?
- **A is 7 questions, not 14.** All subgroups of one order are conjugate and the exact forms cannot tell left from right (block shares checked for all 57). Redrawing subgroups tests nothing new.
- **"Several beat one" on A hangs on order 12.** Pick minus (table + block 5) is .074 over the seven orders and .013 without order 12. Questions of order 10 lie wholly in block 5, of order 12 wholly in block 4.
  Taking the seven as a sample of questions, the standard error is about .06. With the straight-line reader blocks 3 and 3' never help on A.
- **B is circular for this claim:** each question is made in one block, so any single form must miss about two thirds. The page says B was made to fit; it should say this decides the comparison.
- **C** controls one thing: a question unrelated to the group gives no gain. It cannot show that *different* forms are needed. The table in PICK.md says "not run" for one form on C; it was run (.54 to .56).
- Handicaps: the block readers forget seen answers (costs Pick .006 on A, .018 on B). "Oracle" leaves out the table and is no bound; hence it falls below Pick at 80 and 160.
  Harmless: the shared mean in leave-one-out and repeated examples (exact version: same scores within .003).
- "For orders 2 and 5 there is none": at order 5 published Pick is *worse* than the table by .02, and even the untuned Smooth beats it by .08.

## 3. Trained forms
- **Mislabelled column:** in the trained rows "all forms blended" (.52, .62) is the blend of the *hand-made* forms. The trained blend: equal weights .54, .60; fitted weights .64, .66.
- The four networks were chosen so that each block occurs once; block 5 needed a prepared start and 30,000 updates. The page should say so.
- **The +.03 is real for straight readers.** Same four networks, 12 fresh sets, against the best single one of each set: +.027 on A (spread .004), only +.010 on B (.005).
  20 other choices, one network per block (from 7, 6, 3 and 2 networks): +.052 on A (.015 to .094), +.030 on B (.002 to .068).
  Control, 20 times four networks of the *same* block: -.001 on A, -.008 on B. So different blocks matter there, not merely more candidates.
- **But one trained network with the curved reader beats all four picked:** network left_509 alone .80 on A and .73 on B, against .61 and .67. Several trained forms *with* curved readers were not tried.

## 4. Wording of "What it means"
"Several truly different forms can be worth more than one" is supported only with the addition *for a straight-line reader that uses one block at a time*. "First positive sign for multiple optimal representations"
should go: the richer reading of one form does more. "Better than any single form" is wrong without that addition.

## 5. Section 2b
- *Recomputed:* exchanging two of the five points is a symmetry of the group table, swaps the two kinds of 5-cycles, swaps 3 and 3', keeps 4 and 5. An even exchange does none of the swapping.
- Own code, own questions, from the saved weights: left_501 from left_509 best 1.00 (page 1.00), mid_501 from left_601 .46 (.47), left_509 from mid_501 .62 (.66), mid_603 from left_509 .02 (.02).
  A second odd renaming works equally (1.00). An even one leaves 3 against 3' at .02 and does not harm a same-block pair (.99).
- New: five more 3/3' pairs, renamed: .71, .51, .21, .18, .16, all above chance (.02). Four new pairs of truly different blocks, two with block 5: at most .03. **The form result holds and is broader now**, though "works" is often weak: 7 of 16 new same-block pairs stay at .31 or less, all five of middle with middle among them. The new 3/3' pairs were not run without renaming.
- The same-block-3' control (1.00) is mid_501 with itself; the page should say so.
- **Route.** On the page all four different-route pairs contain mid_501 and all three same-route pairs are left with left. I retrained four middle networks from their seeds (506, 508, 509, 510; all solve the task, all use bc
  after step 1, blocks 3 and 3') and matched the form. Share right after step 1, trained map:

|pairs|values|
|---|---|
|left with left, new|.82, .51, .48, .18, .07|
|middle with middle (both hold bc)|.18, .16, .14, .13, .13, .13, .10, .07|
|different route, new|.71, .68, .64, .12, .07, .02, .02, .02|

  Middle 506 and 508 share block, first join and second join, and reach only .10 and .13. So a shared route is neither enough nor needed. *What may survive, as a lead:* the least-squares copy after step 1 is .02 in all different-route pairs and .02 to .28 in same-route pairs.
- Not independent: left and middle networks of one seed start from the same numbers (501; also 509, which gives two of the .02 values).

## 6. Kept apart
*Proved:* the five inner products; that A has 7 questions for exact forms (with the check by computer). *Recomputed:* symmetry, block shares, replay. *Measured:* all scores; translation with one training seed and 1,500 batches per map.
*Assumed:* that failure of that training means no good map exists; that the retrained middle networks are typical.
*Not done:* own subgroup search (its published numbers only replayed); own code at 160 examples; other groups. For a few seconds three of my processes ran at once, against the limit of two.
