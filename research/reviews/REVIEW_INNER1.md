# Review of INNER1 and of the MATCH1 addendum ("names only")
*Independent reviewer, 26 December 2026. Packet: [PACKET_INNER1](PACKET_INNER1.md). Scripts and logs: `/private/tmp/claude-501/s/723110316957/scratchpad/review_inner1/` (scratch, not kept in the project).*

**In short.** Every number replays. But the reading of claim 1 is wrong: the plain cosine hides what the states hold. Dividing each component by its spread, which uses no link, finds **87** of 158 sides instead of 45, against 58 for shared words. Claim 2 holds, narrowly.

## The table
|row|verdict|evidence|
|---|---|---|
|rule before result|PASS, as far as files can show|registered f642db7 08:40:51; first real states 08:43:14; score 09:12. Since then `inner1.py` changed by one line ("kept"). `inner/fake/` is a dry run with made-up numbers (64 components, 08:40:27). That nobody looked at the three finished files between 08:46 and 09:05 cannot be checked|
|states|PASS|six checksums equal; five texts (bare 0, 101, plain 57, name 200, bare mixed 33) computed again: largest difference 0|
|the pass|PASS|`check_pass.py` replayed: 4.8 as registered, 8.36 / 8.97 / 15.29 / 5.6 for the changed versions, "Paris" .1, "Rome" .1, as in the note (it had no committed log). By reading: loop, norm after each round, turning base 1.2e8, 128 per head, no norm on q/k, no scaling, half-split turning, causal mask, leading space: all as in `modeling_nanbeige.py`|
|score|PASS|replayed on a copy: `score.txt` and `found.json` identical|
|names only|PASS|replayed on a copy: `names.txt` and `found_names.json` identical|

## The attack points
**1. The pass: PASS; its explanation: FAIL.** Two controls of mine through the same `nb.py`: ordinary prose costs 2.90 per token, and asked for Ohm's law in chat form it states the law rightly and coherently (cut off after 50 tokens). The high loss comes from the texts: the first word after the opening token alone costs about 25, then the terse wording. "The model is a chat model" does not explain it: `check_pass.py` prints 4.72 *inside a chat* against 4.8 outside, which the note leaves out. The first token is the chat opener, not an empty one; without it the loss is 4.73 against 5.24 (not quite the same positions).
**2. Very large components: FAIL, this turns the reading of verdict 1.** One component of 3,072 (number 1252) holds 19% of the centred squared length at step 42, 92 to 98% at steps 2, 10 and 24; single early tokens weigh heavily too (text 0: 2,412 against a median of 411). I wrote down eight other measures before computing any (the packet itself names division, ranks and leaving out the largest); none uses a link. Same pools, same test, step 42:
|measure|bare|plain|bare, mixed order|bare against words (58)|bare against mixed order|
|---|---|---|---|---|---|
|registered cosine|45|64|27|10 to 17, p .94|23 to 13, p .066|
|**each component divided by its spread**|**87**|81|68|**26 to 8, p .0015**|17 to 3, p .0013|
|ranks of each component|88|82|69|27 to 8, p .0009|17 to 4, p .0036|
|without the largest 1|67|74|43|18 to 12, p .18|21 to 9, p .021|
|without the largest 3 / 10 / 30|80 / 85 / 86|80 / 80 / 81|62 / 62 / 68|p .012 / .0035 / .0023|p .0085 / .0004 / .0059|
|each text scaled to length 1 first|48|73|31|12 to 17, p .87|23 to 13, p .066|
|times the model's own last norm weight|41|58|24|10 to 20, p .98|22 to 13, p .088|

Five of eight turn verdict 1; the smallest p times eight is .007. Choosing the step again by the registered rule changes none of these answers. The authors' own `score` with only this division put in gives the same (step 41, 87 sides, 27 to 8, p .0009). *Controls:* a bare text finds its own plain text in 201 of 206 (registered 160); a wrong partner by lot 5.2 of 206; links reassigned by lot 3.1 of 158, at most 10 in 500 draws. *It is not only alike names:* on the 57 links whose names are not alike in sense 48 against 28 of 114 (18 to 7, p .022); all 103 links 34 to 10, p .0002. *Not a gift to every space:* step 0 becomes 60, macOS vectors 41 and 43, shared words 54, so the gain sits in the inner steps (step 42 against step 0, both divided: 21 to 3, p .0001). *What the lead is made of:* words in mixed order, divided, already find 68 (two new shuffles: 58 and 56), about as many as shared words; intact order adds 19 to 31 sides. *Caution:* I chose these measures after the failure was known, on the same links. The registered verdict stays "not shown"; mine is a strong exploratory finding that needs fresh links.
**3. Choice of step: PASS for verdict 1, PARTIAL for verdict 2.** Verdict 1: at none of the 45 steps does the registered cosine beat words (best 60 at step 1, p .50). Verdict 2 is below .05 at 13 of 45 steps (18 to 21, 23, 32 to 39), not at the chosen one. Drawing the 24 choosing links again gives step 42 in 72% of draws, 0 in 10%, 1 in 10%, 43 in 8%; none of 5,000 draws turns either verdict.
**4. Main counts: PASS.** Own word weights, ranking, pick reader and sign test: 45, 58, 27, 64, also 53, 50, 21, 27; 10 to 17, 23 to 13, 21 to 13, 29 to 7; reader 98, 103, 115; 21 to 9, 18 to 12.
**5. "p .066" for order: PARTIAL.** The verdict rests on one shuffle. Two new ones, through the same model, at step 42: 23 to 11, p .029, and 21 to 13, p .115; so it turns with the shuffle. As written minus mixed is +11 points (bootstrap over links, another test than the registered one: 95% +2 to +22). The text should say "undecided, leaning to yes". After division all three shuffles give p .0013 or less. Mixed text is also unusual for the model (loss 9.32), so a "yes" would not prove that *relations* are held.
**6. "Says nothing against a trained layer": right, but too soft now.** The test has no trained layer, so it says nothing either way about one. What must be added: a trained map has to beat the *divided* states (87), not 45; otherwise it is credited with what a division does for nothing. The draft of LAYER1 (802b8ae, read only for this point) does divide in both arms. But its reason for *plain* texts, "the model orders plain texts better (64 against 45)", falls: divided it is 81 plain against 87 bare. I would also put the divided states *without* the cut to 64 or 256 directions beside its "untrained" line.
**7. Claim 2: PASS with caveats.** Rule and limit .025 are in 96659db (08:36:10), the answers came at 08:39:32, the score at 08:39:48. The reviewer's list was committed one second before the score, in the same go, and the scoring program only together with the result; order shown, not independence. The question is word for word the same in `find.js` and `find_names.js`. **One short line could undo it:** side 35 ("Steam power station") got only four numbers, names miss it and bare finds it; had a fifth pick been right the count would be 20 to 9, p .031, not shown. Beside: 57 links p .038, all 103 p .066. One reader pass per side: the noise between passes was never measured.
**8. Sentences: see below.** Bare minus names is +10.8 points (95% +2.5 to +19), so "at most a little" is not shown. Of the 115 sides found from bare texts, names find 85, that is 54 points of the 73, not 62; 30 are new, 13 are lost.

## Must change
|where|old|new|
|---|---|---|
|INNER1, title of the result|"both not shown"|"both not shown *by the registered cosine*; the review finds that this measure hides the likeness"|
|INNER1|"the raw averaged states of this model do not sort these known links better than shared words do."|"a plain cosine of the raw averaged states is not shown to sort these links better than shared words (minus 8 points, 95% -18 to +1). After dividing each component by its spread the same states find 87 of 158 against 58 (p = .0015, exploratory, by the reviewer)."|
|INNER1, 2.|"23 to 13, p = .066: **not shown**."|"23 to 13, p = .066: **not shown**, undecided: with two other shuffles p = .029 and .115 (review)."|
|INNER1|"No ready-made space reaches half of the sides."|"With a plain cosine no ready-made space reaches half; the model's states divided by their spread do (87 of 158)."|
|INNER1, limits|"a few very large components may drown the rest"|"a few very large components *do* drown the rest: without the largest three the bare texts find 80, not 45"|
|INNER1, "Withdrawn"|"and 62% of it comes from the names alone."|"and from the names alone that model finds 62% of the sides (54% are sides it also finds from the bare texts)."|
|INNER1|"the first, empty token"|"the first token, `<\|im_start\|>`, which opens a chat turn"|
|INNER1|"*Four of five too hopeful about what the raw states hold.*"|"Four of five events did not happen (two had been given .42 and .40). They concern the plain cosine, not what the states hold."|
|INNER1|"The pass is right; the model is a chat model, and terse text is unusual for it."|"The pass is right (ordinary prose 2.9, review); terse text is unusual for the model, and the first word after the opening token alone costs about 25. Putting the texts inside a chat hardly helps (4.72 against 4.8)."|
|MATCH1 addendum|"The descriptions add at most a little, and only the bare ones measurably."|"The bare descriptions add about 11 points (95% 2 to 19), at the edge of the limit: one line with four instead of five numbers could undo it. Plain ones are not shown to add."|
|MATCH1 addendum|"**So most of what the reader finds, 62 of the 73 in a hundred, it finds from the names alone, by knowing the things.**"|"**Most of what the reader finds from bare texts, 85 of 115 sides, it also finds from the names alone,** probably by knowing the things."|
|HANDOFF|"sort these links no better than shared words (45 against 58 of 158 bare, 64 against 50 plain)"|"are not shown to sort these links better than shared words *by a plain cosine* (45 against 58); divided by their spread they do (87 against 58, exploratory, by the review). Order: not shown (p .066), leaning to yes"|
|HANDOFF, "Next"|"a small trained map on the frozen model"|"a small trained map on the frozen model, with the untrained states divided by their spread as the line to beat, that line fixed beforehand and read on fresh links as the confirmation of the review's finding"|

## Verdicts
**Claim 1: not established as worded.** Established: the frozen rule gives twice "not shown", and all counts are right. Not established, and contradicted by the same files: that the *states* do not bring linked situations together better than shared words. Only the plain cosine fails to.
**Claim 2: established with caveats:** narrow (one line with four numbers could undo it), one reader pass per side, "by knowing the things" is an interpretation.
