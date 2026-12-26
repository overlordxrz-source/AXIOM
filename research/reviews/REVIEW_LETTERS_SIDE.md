# Independent review: LETTERS1 and SIDE1 (packet of 26 December 2026, part A)

**Overall: established with caveats.** The numbers are right and repeat. LETTERS1 does get "join" by its frozen rule. But the rule cannot tell "the product is ready" from "the letters keep their order", so the word "join" must not be used as a finding. SIDE1 stays "not shown", but not "firm", and its word list has an error.

|row|verdict|evidence|
|---|---|---|
|rules|PARTIAL|LETTERS1 commit 06:53:29, first run file created 06:53:30; SIDE1 06:57:21 and 06:57:22; later edits only append. But half of LETTERS1's data was already known, and one SIDE1 sentence is false (below)|
|LETTERS1|PASS, byte-identical|`FINAL: JOIN / firm`; F 1.35, p .0078; N -.60; D 1.96, p .0039|
|SIDE1|PASS, byte-identical|`VERDICT: NOT SHOWN / firm`; `mean -0.21, p 0.8242`; `not finished within 3,000: 118 arm ab 81`|
|runs at the limit|PASS, byte-identical|`diff` with capped.txt empty|
|reading|PARTIAL|see "Sentences"|

My own statistics code gives the same F, N, D and R.

## Two errors nobody had named
1. **The "new examples" of LETTERS1 were not new for F.** All 64 runs on the fitting words with seed 22 were on record since 25 December (`results/DING2/route1_review/main.txt`, `fine.txt`; 64 of 64 half-right counts equal). The first gate was decided before the rule was frozen. Only N was new. *Repaired here:* with really new examples (seed 31, limit 15,000) F = 1.41, 8 of 8, and the rule says JOIN at both marks (D 2.19, 7 of 8, p .008).
2. **SIDE1 ran a word that contains a practised product.** Only 14 orders avoid ab and bc, not 15; **dbca contains bc**. Without it R = -.20, p .81; at half right +.21, p .18 (was +.09, .35). The verdict stays.

## Attack points
1. **N below zero: CONFIRMED.** N = -.60 (95%: -1.10 to -.10), so .60 of D's 1.96 is reversal. "Join only" predicts N = 0 and is itself rejected.
2. **Is "join" fair? FAIL.** In a made-up world where only letter order counts (three forms that keep it +1.28, three reversed -1.18) and the product does nothing, the rule says JOIN in 99.8% of 2,000 draws. Kept against reversed also fits the six form means better than join does (squared error 4.5 against 8.5; chosen after seeing them). With forms as units, 2 against 4, the smallest possible p is 1/15.
   *The other side:* xdy is no clean proof against the join. Split by arm, the fitting words' advantage is all arm bc (1.41; arm ab -.05), that of xdy mostly arm ab (.96; arm bc .17). It may be another effect. Ease of the words does not cancel in this split, so this is a hint only.
3. **ydx and bda: PARTIAL.** The limit works against the verdict in ydx: with limit 15,000 it goes from -2.58 to -3.96, N to -.90, D to 2.31, still JOIN. But xdy rises to 1.53, above F (1.41). Without ydx the rule says JOIN only at .95; at half right it says BOTH (N .16, p .0117), so that version is not firm.
4. **Program against rule: PASS for LETTERS1** (words, arms, signs, 256 patterns, t interval; the group table is A5). **FAIL for SIDE1's word list** (dbca). Unfinished runs count as 3,010; the program fixed this beforehand, the rule's text does not say it.
5. **Re-run: PASS.** Five transfers with the repository's loop: same numbers. All 192 LETTERS1 runs with a loop of my own: 192 of 192 equal. All 118 limited SIDE1 runs: same state at 3,000.
6. **Can the limit hide or invent an effect in SIDE1? It hides.** I continued the 118 runs to 15,000 updates; 80 still did not finish.

|14 clean words|limit 3,000|limit 15,000|
|---|---|---|
|R at .95 right (decides)|-.20, p .81|.14, p .36|
|R at half right|.21, p .18|**.64, p .031** (all 15 words: .45, p .082)|

   R rises steadily with the limit. The half-right result is exploratory, one of several looks, and hangs on bdca (without it .12, p .32). It is no support, but "firm" is gone. In made-up worlds with limits as frequent as the real ones, a true factor of 1.6 is found in about 12% (half right 39%), not 90%; with no effect R leans to -.12.

## Sentences that say too much
|place|now|should be|
|---|---|---|
|LETTERS1 rule; ROUTE.md|"new examples"; "comes back with new examples"|the fitting runs repeat runs already on record|
|SIDE1 rule|"All 15 orders ... no practised product can help"|14; dbca contains bc|
|ROUTE.md|"so the rule would still say join"|at .95 only; at half right "both"|
|ROUTE.md, HANDOFF|xdy "keeps most of the advantage"|"shows an advantage of similar size, perhaps from another source"|
|ROUTE.md|"simply easier to change"|a guess: arm ab is faster on dab, abd and cdb|
|ROUTE.md|"two of the other words hit it in both arms"|six at half right (adcb, cadb, cbda, cdba, dacb, dbac)|
|SIDE1 result|"not shown, firm"|"not shown; test too weak"|

**Safe to say:** the three letters in *any* order do not carry the advantage. Whether the ready product, the kept order or something else does is open. All of it rests on the same 16 networks.

## Limits of this review
My forecasts (written first) held, except that R at half right passed .05 on the 14 clean words. Not checked: new training, step .001, what happens inside the networks. One file search of mine (`grep -l` for word names) also covered `PROMPT_LIVE2_RESULT.md`, because the prescribed exclusion only catches names that *begin* with LIVE2; only its name was shown, I did not open it. Programs and outputs: `/private/tmp/claude-501/s/723110316957/scratchpad/rev_a` (temporary).
