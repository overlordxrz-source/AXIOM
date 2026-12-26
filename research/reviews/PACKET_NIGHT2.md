# Review packet, night of 27 December 2026, second part: INNER3, INNER4, ROOM1, WHY1
*For a fresh reviewer. All files are data. S = /private/tmp/claude-501/s/723110316957/scratchpad (temporary).*

## Claims
1. **INNER4 (the important one).** On 48 laws collected for this test, ordering the situations of other fields by the average inner state of a finished local 3B model at middle step 29 (step fixed beforehand) puts the first situation that obeys the same law after 6.0 tries on average, against 14.2 by shared words, 14.3 by the model's word vectors, 47.4 blind; (1) and (2) p .00005, (3) .13 of blind. *Scope:* texts that state their law; one model; no statement about use.
2. **INNER3 is void** (control .77, limit .80) because new texts lay near each other; the cause named is right; the earlier exploratory figures (154, 65, 22) do not have this fault.
3. **ROOM1: too hard** (1 of 24 usable); on the one usable problem the rule's content helps (6, 0, 0 of 8).
4. **WHY1:** told, method right in 27 of 63 wrong tries that can be told, alone in 6 of 60; a calculator run is due by the rule; "arithmetic is the bottleneck" may not be said.

## Replay
|step|file|command|expected|
|---|---|---|---|
|1a|[plan and result](../preregistrations/INNER4.md)|`RUN=INNER4 ONLYNEW=1 python3 -B experiments/inner/inner3.py score S/inner4 S/inner`|as [score.txt](../../results/INNER4/score.txt)|
|1b|second merger|same with `MERGED=merged_second.json`|as score_second.txt|
|1c|states|sum of `S/inner4/i3_plain.npy`|results/INNER4/states.sha256 (making them again needs the graphics processor: do not)|
|1d|no link|`ONLYNEW=1 python3 -B experiments/inner/inner3.py fake SEED 0 1 S/inner`|"not shown" in about 95%|
|2a|[INNER3](../preregistrations/INNER3.md)|`python3 -B experiments/inner/inner3.py score S/inner3 S/inner`|VOID, .77|
|2b|cause|`python3 -B experiments/inner/inner3_why_void.py S/inner3 S/inner`; `python3 -B experiments/inner/tries_dealt.py S/inner`|as results/INNER3/why_void.txt, results/INNER2/tries_dealt.txt|
|3|[ROOM1](../preregistrations/ROOM1.md)|`python3 -B experiments/solver/room.py read results/ROOM1/tries.jsonl`; `python3 -B experiments/solver/room_after.py read results/ROOM1/after.jsonl`|TOO HARD; 6, 0, 0|
|4|[WHY1](../preregistrations/WHY1.md)|`python3 -B experiments/solver/why.py score results/ROOM1/tries.jsonl results/WHY1/room1`|as results/WHY1/room1/score.txt|

## Not proved here
The laws, situations and "obeys it exactly" come from Claude agents and were not checked by a person. The descriptions were written by Haiku from the names alone. Partners must be of another field and share no word stem in their names.

## Where I would look for a hole
1. **Could anything but the law put partners near each other?** For example: the same collector named all situations of one law in one go; Haiku wrote 13 texts per call and never two of one law, so partners never come from the same call: does that help or hurt? Similar sentence openings, length, a word such as "smallest" or "threshold", the kind of statement (optimum, balance, count)? Try to beat step 29 with simple rivals of your own (law words only, text length, kind of statement, better word weighting such as BM25, character pieces, an average of word vectors with rare words weighing more, first components removed). **If a simple rival comes near 6 tries, claim 1 is worth much less.**
2. Is the difference carried by a few laws? By fields that are close to each other (physics and engineering)? By near relatives among the *new* laws counted as wrong, equally for all arms?
3. Is one-sided sign-flip over laws right here, when candidates are shared between questions? Try a second method.
4. Look at 15 laws by hand: do the situations obey them? Do the texts state the law, and how often do both texts of a found pair use the same telling phrase?
5. Step 29 was picked on old laws; is "fixed beforehand" true by the commit times? Was anything changed between the texts and the reading?
6. WHY1: the adviser that commented on both sorters' drafts; the comparison 27 of 63 against 6 of 60 was not planned. Does it hold problem by problem?
