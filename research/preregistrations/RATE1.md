# RATE1: how often do two fields share a rule, if nobody wrote the notes for each other? (registered 27 December 2026, 18:14, before any note was asked for; forecasts #511 to #514)
**Fundamental question:** HRLR and the second half of VC. Both rest on far fields sharing structure. *How often does that happen between two freely chosen rules?* The number says how large a "soup of many areas" must be before it holds a relative, and how sharp a finder has to be.
**Nearest tried:** [BLIND1's pilot](../ideas/2026-12-27_BLIND1.md) (40 blind notes against 38 given rules: 0), [SHELF3](SHELF3.md) (manuals: 1 of 256), LINKS1, PAIRS1 (links stated by people, other material). **Different now:** notes against *each other*: 240 notes make about 28,700 pairs, so a chance of 1 in 5,000 shows.
**Rival explanations it separates:** *nothing to find* (material) from *not found* (finder); *hidden space* from *shared words*.

## Run (program with all prompts: `experiments/rate1/rate1.py`)
1. A small model names 330 fields; 240 by lot. Four writers (Sonnet, Opus; two wordings each, *free* and *mechanism*) write 60 notes each, one exact rule a note. They see no story, no other note, no purpose.
2. Hidden among them: 8 pairs that do share a rule (HOLE1) and 4 notes with a sister rule.
3. Two readers (Sonnet, Opus) read all notes and list the pairs with the same rule.
4. Pool: all pairs of the readers, the first 40 by step 29, by shared words, by step 0 (same background taken off), 40 by lot, the planted ones. Two judges who know no source say SAME, PART or NONE. *Confirmed* = SAME by both.

## Reading
- **Controls:** at least 6 of the 8 planted pairs confirmed, at most 1 of 40 by lot. Otherwise nothing is read.
- **Rate (decides):** confirmed pairs among blind notes. **THICK** 24 or more; **THIN** 6 to 23; **NEARLY EMPTY** 5 or fewer. A lower bound: what no reader and no finder brought is not counted; the share of planted pairs found by a reader is given beside it.
- **Finder:** for confirmed pairs *found by the readers*, the share of all other pairs behind them, step 29 less shared words, range by drawing notes again. **BEYOND WORDS:** lead at least .05, lower end above 0. **NOT BETTER:** upper end below .05. Else NOT SETTLED. Under 10 such pairs: no label. The readers may prefer pairs that look alike in words, which would favour words. Beside it, no label: confirmed pairs among the first 40 of each finder.

|outcome|what changes|
|---|---|
|THICK|a shelf of a few hundred notes holds relatives: solver test with new stories, arms: step 29, shared words, lot, own ideas|
|THIN|a few thousand notes and a finder that lets less than one wrong note in a thousand through; first the finder|
|NEARLY EMPTY|whole relatives are too rare in such notes; the way goes over parts and joint clues, or over collections in which structure is dense (methods, not trades)|

**Limits known now:** the notes are written by Claude models, not by strangers; the same models read and judge; "same rule" is a judgement; the rate belongs to notes of this kind and length.
**Cost:** 1 + 4 + 2 + 4 calls on the owner's plan, the local model once. **Void:** a call with no usable answer is asked once more.

# Result (27 December 2026, read once at 18:25; written 18:26; ~~NOT yet reviewed~~; [reviewed](../reviews/REVIEW_RATE1.md) 18:32, corrections taken in 18:33: **the rate is established with caveats, the finder label is not relied on**)
**Labels as registered:** controls hold (planted 8 of 8 confirmed, by lot 0 of 40, sister rules 0 of 8). **Rate: THIN.** **Finder: BEYOND WORDS, by a hair** (+.116 [+.002, +.261]) **as the registered rule prints it; not robust and not relied on:** the lower end is above 0 with 32 of 40 seeds, and with the reviewer's own word list the label is NOT SETTLED (+.103 [-.014, +.289]). [Output](../../results/RATE1/score.txt), [counted afterwards](../../results/RATE1/after.txt).

**1. Relatives do exist among notes nobody wrote for each other.** 17 pairs of 28,680, about 1 in 1,700; 25 of 240 notes have a partner. Examples: a cheese with small faults and a chip with a broken core are both ~~sold under a lower name~~ sold as a lower grade (the cheese keeps its name and is marked); days in the Schengen area and heat on a coral reef are both summed over a window that moves along; a caver and a light operator both act on the spoken word only, never on what they see.
**2. They are few and lumpy.** The 17 pairs are 11 rules. Six of the pairs are one very general rule ("test; if ready go on, if not wait and test again") in four fields. ~~At least two pairs join neighbouring crafts (vines and apple trees; salted fish and salted cabbage), so the number for *far* fields is lower.~~ **Eight of the 17 join neighbouring crafts** (reviewer's sorting, made before computing). **Between far fields: 9 pairs, 4 rules, 1 in 3,200;** six of the nine are the general rule, the other three are cheese and chip, caver and light operator, Schengen days and coral heat. A lower bound for what the readers missed; both readers found the planted pairs (7 and 8 of 8), but those are cleaner than natural ones: Sonnet found only 12 of the 17, and both missed note 17 (cut crystal), which fits the general rule and would make about 21 pairs. **The number belongs to one strictness:** 11 without the general rule, 27 by Opus alone, which would be THICK. Two Opus notes match in 1 of 650, all others in 1 of 3,600 (by rules not proven): partly one writer's habit.
**3. What a shelf must be:** for an even chance that one new note finds a partner about 1,200 notes of this kind, if partners fell by lot; lumps make it more: roughly 1,900, and for a *far* partner roughly 6,000 (carried on far beyond the sample). On 239 notes 10% find one.
**4. The finder.** The first true partner stands at place 2 of 239 (middle note) by step 29, 9 by shared words, 8 by step 0, about 100 by lot. **But two things weaken the label, both counted afterwards:** (a) counted by the 11 rules and not by notes, the lead over shared words is +.077 [-.023, +.177]: not shown; (b) **step 0, the bare meaning of the single words before the model has read anything, does as well on the registered measure** (.931 against .941; +.010). So what beats shared words may be *kinship of words* (needle and needle, salt and brine, boil and bake), not structure seen by the model's inside. **The review sharpens this:** step 29 is ahead of step 0 among neighbours (7 of 7 rules) and in none of the 4 far rules. Four are too few to call it worse; there is no sign that it is better where HRLR needs it.
**5. Not tested:** whether such a partner helps to solve anything.

Forecasts: controls 75%, came true. NEARLY EMPTY 35%, THICK 20%: neither. BEYOND WORDS 15%: came true, a miss of mine, though a thin one.
**What changes (as registered for THIN):** no solver test on a shelf of a few hundred free notes. First the finder, on a shelf of a few thousand, with step 0 as a rival beside shared words.
**Were the writers blind to the project?** Checked in one writer's full record after the review, words counted in all four: no project instructions, no commit titles, no word of the purpose. They did see the folder's name and the list of installed skills. Not a leak of the rules or of the test.
**What did find far links here:** two large models that *read all 260 notes at once*. No ranking by vectors brought a far pair the readers had missed.
