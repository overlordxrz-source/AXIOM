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
