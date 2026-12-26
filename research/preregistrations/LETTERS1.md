# LETTERS1: what carries the advantage in ROUTE1, the first join or the letters held?
*26 December 2026, 06:53. Frozen by the commit that adds this file; no transfer to any of the eight new words has been run on these 16 networks. Permission: [owner](../directives/2026-12-26_EVERYTHING_YES.md). It answers a question about how small networks reason after different practice; it says nothing about VC, HRLR or large models.*

**Where it stands.** [ROUTE1](../../results/DING2/ROUTE.md): twins with equal accuracy that practised ab or bc first learn new three-letter tasks at different speed. Three ideas fit: the network *uses its first join* (it has the product bc ready); it just *holds the letters* of the new task better; or some other trace of its history. **Prior art here:** proposed on 25 December in ROUTE.md, never run.
**Test.** New tasks from the *same* three letters in another order. d·b·c contains the product bc; b·d·c, c·d·b, d·c·b and c·b·d hold the same letters, but bc never occurs in them. If the join does it, the advantage goes; if the letters do it, it stays.
**Run.** The 16 stored networks (8 pairs), 12 words each: the 4 known ones again (dab, dbc, abd, bcd) and 8 new ones (adb, bda, dba, bad against bdc, cdb, dcb, cbd). Step .003, at most 3,000 updates, *new* examples (seed 22; ROUTE1 had 21). 192 short runs. [Program](../../experiments/ding2/letters1.py).
**Number.** As in ROUTE1: for each pair and form, I = how much longer each arm needs for the other arm's word (logarithms, both arms added); ease of a word and of an arm cancel as far as they multiply the time. F = mean I over the 2 fitting forms, N = mean over the 4 forms without the product, D = F − N. Exact one-sided sign-flip test over 8 pairs. Mark: .95 right.
**Verdict.** First F must come back (p ≤ .05), else nothing is read. Then:
- **join:** D > 0 (p ≤ .05), N not, and the upper 95% end of N lies below half of F.
- **letters, or another general trace:** N > 0 (p ≤ .05), D not, and the upper end of D lies below half of F.
- **both:** D and N, each p ≤ .05. - **undecided:** all else.
The same reading at half right stands beside it; if it differs, the verdict is called *not firm* (in ROUTE1 the picture changed with the mark).
**Can it tell?** 200 made-up worlds each: join only → "join" 94%; letters only → "letters" 68%, undecided 27%, wrongly "both" 6%; half and half → "both" 83%; no effect → stopped at the first gate 94%. (Assumed spread .35 per run; the effect of ROUTE1.)
**What it cannot say.** It does not separate the join from what else came with practising that pair first. The networks are the same 16 as before, so F coming back is a repeat of the transfer, not of the training.
**Forecast:** join .30 · letters .15 · both .25 · undecided or not read .30. The two marks agree: .60.

## Review (08:11)
[Established with caveats](../reviews/REVIEW_LETTERS_SIDE.md). The rule says "join", but it cannot tell a ready product from a kept order of the letters, so the word is not used as a finding. The runs behind F were on record before the freeze ("new examples" was wrong for them); with new ones the verdict is the same. Safe: the letters in *any* order do not carry the advantage.

## Result (07:08, not reviewed yet)
**Verdict: join, firm** (D 8 of 8 pairs at both marks), but the four forms without the product are far from zero one by one, so "the product is the whole cause" is not shown. *Added 07:17: in the form that keeps the order and only puts d between (xdy) most of the advantage stays, 1.13 against 1.35; the verdict leans on the reversed forms ([numbers](../../results/DING2/side1/capped.txt)).* [Reading](../../results/DING2/ROUTE.md), last section.
