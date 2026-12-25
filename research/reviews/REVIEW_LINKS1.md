# Review of LINKS1: do authors themselves record enough links between different fields?
*25 December 2026, independent reviewer, no part in the work. Scratch code: `links/review/calc1.py` to `calc4.py` in the session scratchpad. I print no text of removed passages.*

## Verdict: STANDS WITH CAVEATS
The arithmetic is right, and "closed" follows from the frozen rule **for the passages the reserved words left**. I could not make that fall with the lost papers, or with every card I would dispute. What breaks or strains "below 450":
- carrying the result over to the three quarters of passages that were removed unseen: upper end about 860 to 950, **undecided**;
- counting two areas inside one field: 149 to 457, **on the edge**; with the lost papers 206 to 639, undecided;
- removed passages and two areas together: about 980 (558 to 1,706), a lower end *above* 450. This is an extrapolation, before any paper is checked.

So "this source is closed" is too wide a sentence. The part that was looked at is closed.

**Fair sentence:** "Among passages with one of eight fixed phrases and no reserved word, papers whose authors claim an exact sameness between two really different fields are too few: 6 of 98 seen, about 67 in the catalogue, interval 14 to 227, limit 450. About the 310 of 408 passages removed unseen we know nothing; at the same rate the whole would be undecided (about 280, roughly 60 to 950)."

**Yardstick:** the upper end has a reserve of 450 / 227 = 1.98. Any undercount below a factor of 2 leaves the verdict; a larger one breaks it.

## 1. Estimate and interval: PASS
- Accepted by both: 126, 127, 144 (weight 291/70 each), 142 (909/70), 179 (486/70), 201 (2448/70). Sum 67.4. My own Fay and Feuer: 14.1 to 226.9. Same as reported.
- Other methods, upper end: simulated draws without replacement, turned round into an interval, 165 to 205 depending on where the links sit; largest value over 400 random shapes 205; Bayes 245 (Jeffreys prior), 317 (flat prior, which adds one made-up link per phrase). All below 450. The reported interval is on the cautious side.
- If the true number were 450, an estimate of 67 or less would come up in about 1 of 100,000 draws or fewer.
- Weight N / n / times is right for a separate random draw per phrase. Two weak spots in the program, **neither with any effect here**: (a) a paper left under two phrases would be kept once and lose its second weight (3 papers were drawn under two phrases; none was left under both); (b) `times` looks for the exact phrase while the catalogue also finds other word forms (3 papers with several phrases by the exact form, 8 by a loose form; the six accepted papers have one phrase either way).
- One card alone (201, "can be mapped onto") carries 35 of the 67.

## 2. The draw: PARTIAL (true, but the loss is larger than written; the verdict survives)
- Lost are 152 of 560, not 124: 121 without an abstract and without the phrase in the title, and 31 **with** an abstract in which only another word form stands (all 31; 26 of them in the two "analogy" phrases). By the rule's word "exact" these 31 are rightly out, but the note added to the rule does not mention them.
- 3 of the 124 papers without an abstract were kept because the phrase is in the title. Two became cards 178 and 186 with an **empty** passage: they could be judged only by the title.
- If the lost papers hold links as often as the found ones: factor 1.37 (not 1.3), estimate 94, interval 19 to 321. Closed.
- To reach 450 the lost papers would need links about 2.6 times as often as the found ones. Nothing points to that; nothing rules it out.

## 3. The filter: FAIL for "this source is closed", PASS for "closed for what is left"
- 310 of 408 passages (76%) went. Same share of links in them, scaled phrase by phrase: 276 (64 to 858); with one common factor: 280 (59 to 945). With the lost papers as well: about 385 (81 to 1,296). These are extrapolations, not measurements. A less cautious interval also ends at 680 to 700, so "undecided" does not come from the method.
- Is "same share" plausible? By the project's own word list, 42% of the removed passages name words of two or more outside fields, against 36% of those kept. A weak sign, but it does not say the removed part is poorer.
- The rule itself says "every number is for what is left", so nothing was hidden. But in this project a closed idea stays closed. The short form would shut a source of which three quarters were never looked at. Write "closed for the part without reserved words; the rest not examined".

## 4. The judges: PARTIAL (fair by the sheet; the sheet is narrow, and the two judges are hardly two)
**My own reading** (saved before I opened the judges' answers card by card; I had already seen the totals, "6 of 98"):
- I accept 5: 126, 127, 142, 144, 201. I differ on **179** (image compression / entropy): the formula is a tool there, not a problem studied for its own sake. Five cards: 60 (10 to 220).
- Cards where "really different fields, same relation" can be argued, though I would not insist: 112, 114, 156, 162, 163, 195, 207, 208. With all of these *and* 179: 14 cards, 130 (57 to 295). With the lost papers on top: 188 (80 to 427). Still closed, but only just.
- 159 (one judge only): I refuse it too.

**Too strict?** Not by the sheet. But the sheet's list has one "physics", one "engineering" and no astronomy. That is why the planted pipes = circuits card was refused, and why fluid flow = gravitation (195), plasma waves = tunnelling (208) and stars = critical phenomena (207) count as one field. The author planted pipes = circuits as *true*, so his own meaning was wider than what was measured. Judge a also named two different listed fields on 114 and 162 and still gave "one field".

**If two areas inside one field also counted** (both judges: own 1, same, fields 2 or 1; the 4 cards where one side is mathematics or statistics left out: 100, 134, 167, 204): 31 cards, 260 (149 to 457). My own wide list, also 31 cards: 264 (156 to 456). By the rule's interval that is "undecided" by a hair; a less cautious interval ends at 410, and without card 159 the upper end is 420. With the lost papers alike: 206 to 639, undecided. If links to pure mathematics or statistics count too: 35 cards, 339 (201 to 563), undecided. Here the verdict would no longer be fixed before the papers are read. This is not the frozen rule and does not change its verdict; it shows how much hangs on the words "really different".

**How much are two judges worth?** The three marks agree on 92 of 98 cards, the "sure" values differ by .04 on average, and on 34 cards both name the two sides in exactly the same words. They had the same cards and sheet (checked). That looks like one reader asked twice; their agreement is little evidence. Which models they were is not in the files I read.

**Controls:** passed at exactly the minimum (5 of 6). The planted cards are short, clear and written by the author; real abstracts are not. 5 of 6 allows a true hit rate of 36% to 99.6%, and the interval 14 to 227 leaves this out. At 5/6 the upper end is 272, with the lost papers 385: closed. It would break below a hit rate of about 50% (71% with the lost papers), which 5 of 6 does not exclude.

## 5. Other points
- **"67 links": PARTIAL.** What is counted is *papers whose passage claims a sameness*, by the authors' word. Not checked links, not different links: 127 and 201 are both "optimisation = spin system"; 142 names several theories in one paper; 126 and 144 are claims I would not trust unread.
- **"Whatever the papers say": PASS.** The share that holds is at most 1, so it can only lower the upper end.
- **Order of work: PASS.** Rule and judges' sheet committed 23:06:18, practice draw 23:06:41, real draw from 23:07:00, scoring program 23:08:22, answers 23:10:53. The rule's text is unchanged since; only the addition at the end is new. No kept card hits the word list again.
- **A small breach of the rule, no effect.** "One hit and the whole paper goes, unseen", but the program filters each passage, not each paper. The paper of card 184 was drawn under two phrases; one passage was removed, the other was judged. It was not accepted, so the 67 does not change.
- **Clock times in the addition are wrong (minor).** It says "23:14" and "corrected at 23:16"; the commits that contain these words are from 23:11:32 and 23:11:58.
- **Eight English phrases are not "what authors record".** Links in other words ("the same equation as", "isomorphic to") are missed. The rule says so; the short claim should too.

## What I did not check
- The limit of 450 itself. The rule calls it "not reviewed", and I did not open its source. The whole verdict depends on it.
- The papers behind the six cards; whether any link holds.
- Whether the catalogue's counts N and its random draw are what it says (no web).
- What the removed passages say. I only counted.
- I may be the same kind of model as the judges, so my agreement with them is also weaker than that of a person.
