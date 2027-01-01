# Review of VIEWPRICE (1 January 2027)
Fresh reviewer, commit 20e57415. No existing file changed, nothing committed. Programs and logs: `experiments/VIEWPRICE/review/`.

**Verdict: stands with caveats.** Every number of the count is right; a different method agrees on all 205 kinds. The caveats concern the meaning. "The usual case" is true only for a list of kinds, not for questions. V3 was almost sure to pass. How much the price matters depends strongly on how extreme the prices may be.

|Point|Judgement|Main number|
|---|---|---|
|1 Registration, restart, recount|PASS (the "not looked at" cannot be checked)|0 disagreements in 205 kinds|
|2 Champion, clash, the 32 undecided|PASS|exactly 44 kinds change view, not 43; 1 of the 32 was missed|
|3 Kinds against by lot|PARTIAL|by lot, exact: champion .283, view changes .332|
|4 V3|PARTIAL: true, nearly empty|blind dealing passes too, every time in 20,000|
|5 What a change of price costs|PARTIAL: not measured in the result|from about nothing to no limit, see table|
|6 Sentences of READING.md|PARTIAL|three changes needed|

## 1. Registration and recount
- Registered 02:10:42 (dd94d96c), results 02:22:37 (20e57415). count.py, read.py and the registration did not change in between. The five-thing results came in with the second commit.
- The program draws nothing by lot except six fixed prices, so a restart cannot change a result. That the first 119 kinds were not looked at, and that they agree, rests on the author's word: that file is not kept.
- **My method** (profiles.py): for every view the full set of non-dominated profiles (undecided worlds after 1 to 4 questions), without any price; prices only afterwards. Own code for the views. Champion, clash by the 17, least values, average price and "same" agree for all 205 kinds.
- The list of kinds is complete: their exact sizes add up to 4,294,967,296 = 2^32.
- Sample of PRICERULE's reviewer, drawn again (seed 7): 28 same, 4 clash, 6 overlap, as recorded. All 28 are champions, all 4 are clashes; in all 6 one view serves every price, but the way inside it changes.

## 2. The criteria
- **Champion: right.** The sum of the least values is reached only by a way that reaches each of them.
- **Clash: right.** No view is best for all 17, so the best view must change. It is also a change of idea: turning a view changes no price.
- All 17 prices are strict (smallest weight 1). No two are equal up to scale, also when the first question is left out.
- **The third group, decided exactly.** The needed profiles are the corners of the whole set. Each corner has a strict price in whole numbers for which it alone is best. If no view holds all corners, the view must change.

||kinds|by lot, exact|
|---|---|---|
|one way best for every rising price|113 (.601)|.283|
|one view best for every price, but the way of asking in it changes|31 (.165)|.385|
|the best view itself changes|44 (.234)|.332|

- So in **all** 75 kinds without a champion the best *way* changes with the price (.717 by lot). "Undecided" is no longer needed. The missed clash: f = 590435085, 13 yes worlds, 44 above the comb.
- The "view serves every price" side rests on a linear program with rounding (error below 1e-9), not on a whole-number proof.

## 3. Weighting
- The 4,000 draws are good enough for the totals: .275 against exactly .283, .321 against .329. They are poor for single kinds: 33 of 188 were never drawn. Exact sizes take a few seconds and should replace them.
- "The usual case" is **not fair** without "among kinds". For a question picked at random it is the exception (.283). The registered rule V1 holds as written; its wording promises more.

## 4. V3 and what decides
- V3 is **nearly trivial**. Deal the 113 champions out blindly: all 10 numbers are mixed in 86% of 20,000 tries, never fewer than 7. The rule (more than 5) could hardly fail. With exact kinds, "something else in the build decides" is also true by definition.
- What can be said: the number of yes worlds explains only about .07 of the spread in champions. All 10 numbers also contain a proven change of view.
- Merging yes and no does no harm: a question and its opposite have the same profiles.
- **EXPLORATORY search for a rule.** Plan written first (build_plan.txt), 94 kinds to choose, 94 held back, scored once. Needed for "useful": .10 above the plain guess.

|Rule|first half|held back|held back by lot|
|---|---|---|---|
|always "yes" (plain guess)|.606|**.596**|.355 (always "no": .645)|
|A and B: more than 26 xor renamings keep the question|.777|**.681**|.684|
|C: best two-step rule (yes worlds, shift, symmetry)|.872|**.670**|.698|
|G: gap to the comb up to 38 (needs the whole search)|.777|**.670**|.611|

- **No rule reached the bar** (.085 above at best; the error on 94 kinds is about .05). What decides is still not found.
- Best leads, as area under the curve, held back (.5 = nothing): shift .78 (how alike the question is to itself after changing a fixed set of things), symmetry .75, constant pieces of 8 worlds .71, top xor .69. Degree .57 and number of xors .51 say almost nothing.
- Symmetry also explains the gap in point 3: symmetric kinds are rare among random questions.

## 5. What does the change cost?
Keep a view that is best on average, then change the price. Loss = how much more it costs than the best view for the new price. "Lucky" = the average-best view that fares best; "unlucky" = the one that fares worst. (A single average-best view does not say which it is.)

|44 kinds whose view changes|lucky, middle|lucky, largest|unlucky, middle|unlucky, largest|
|---|---|---|---|---|
|each question costs half to twice the one before|0%|10%|10%|29%|
|nine plain prices: d^.25 to d^4, and 2^d|0.2%|15%|17%|68%|
|each question costs a tenth to ten times the one before|29%|508%|171%|640%|
|every strict price|no limit in 16 kinds; middle of the other 28: 32%, largest 100%||||

- **With a well-chosen view the change is mostly small for plain prices:** above 1% in 18 kinds (.154 by lot), above 5% in 3 (.028 by lot).
- **The larger danger is a tie.** Several views are best on average, and the wrong one costs more than 5% in 51 of 188 kinds (.529 by lot). That includes kinds where one view would serve every price.
- The change is not made only by odd prices: 35 of the 44 clash already among the nine plain ones, 18 when the price only bends upwards (d, d^1.5, d^2, d^3, d^4, 2^d).

## 6. READING.md
- The numbers in the table and in "seen on the way" (47 kinds up to 24; 56 and 72) are right.
- **Change 1:** V1's "usual case" must say "among kinds, not among questions"; the catch does say it.
- **Change 2:** V3: add that it was almost sure to pass.
- **Change 3:** "often not one thing: it depends on what a question costs" is justified (.717 by lot for the way, .332 for the view). Add the size of the loss, and keep way and view apart.

**Strongest fair sentence:** "For yes/no questions on five yes/no things that need all five, with xor views only and all worlds equal: in 113 of 188 kinds one way of asking is best for every rising price; in 31 one view is, but the way of asking in it changes; in 44 the best view itself changes. Among questions drawn at random the shares are .28, .38 and .33. For plain prices a well-chosen average-best view usually loses little."

**May not be said:** that one best way is usual for a question; that the build feature that decides is known; that V3 is strong evidence; that the price always matters much, or never; anything about more than five things, other views, unequal worlds, or structure shared by fields.

## Not checked
n = 3 and 4; n above 5; other kinds of view; unequal worlds; whole-number proof for the 31 kinds; whether the symmetry lead holds elsewhere (n = 5 has no fresh kinds left); the 119 kinds of the first start; novelty.

## Run after seeing results
- Point 5's price families (factor 2, factor 10, nine plain prices) were my choice, after I had seen the recorded counts and, for the factors, after finding that the loss can have no limit.
- Point 4: I had seen champions by gap and by yes worlds for all kinds, so rule G has no clean held-back half.
- Sample of 38: my first tries used the wrong seed (3) and gave another 38 (24 same, 8 overlap, 6 clash; logs kept). I then found seed 7 by searching for the recorded first example.
- One of my commands contained a text search over the whole repository, which would have gone through `research/directives/`. It was blocked before it ran; I ran the rest without the search. Nothing off limits was opened.
