# Packet for one review of SHELF4, LOOK2 and one figure of HOLE1 (27 December 2026)
**Read:** [SHELF4](../preregistrations/SHELF4.md) (registered c93b77ca, result 2cc27fb9, corrected f130ce38), [LOOK2](../preregistrations/LOOK2.md) (registered 93c2741f, result 5a8b3819, corrected f130ce38). Struck sentences are withdrawn already; check that what replaced them holds.

## Claims
**A. SHELF4.** Label FRONT PART ONLY. (1) After centring stories and shelf apart, step 29 of a local model puts a story's own notes far ahead of notes of other kinds (factor .06 [.01, .25]) in a shelf of 4,000 strangers' passages; middle kind at place 116. (2) The note of the missing rule is among the first 100 for 10 of 19 rules (39 of 77 cases). (3) Not shown to be ahead of shared words as registered. (4) Passages in the manuals' own language: a weak hint (2 of 8 among the first 100). (5) On the shelf of 4,000, reading the first 100 is cheaper than reaching the same success by asking again; for the whole shelf not decided.
**B. LOOK2.** Label BUILD DOES NOT DECIDE THE FINE CHOICE at n = 6 and 7. Afterwards: (1) the build of the single puzzle foretells better than the build of its rule; (2) a fixed list is as good as any way of asking if and only if the number of settings is 2 to the power of the shortest list; (3) for sets kept by *majority*, a fixed list is best if and only if the set is also kept by *sum of three*.
**C. HOLE1's finder.** Among 38 far notes step 29 brings the note of the right rule among the first six for .61 of 38 rules, shared words .26 (blind 6/38 = .16).

|step|file|replay, on a copy in scratch|expected|
|---|---|---|---|
|A ranks|`results/SHELF4/rank.txt`|`python3 -B experiments/shelf3/long.py rank` (states at `/private/tmp/claude-501/s/723110316957/scratchpad/shelf3/long_states.npy`, passages.json beside; read only)|as printed|
|A controls|same program|`... rank 1`, `... rank 2`|STYLE OR NOTHING twice|
|A counts|`results/SHELF4/pays.txt`, `pays2.txt`|`python3 -B experiments/shelf3/pays.py`, `pays2.py`|as printed|
|B|`results/LOOK/cheapest6.txt`, `cheapest7.txt`|in `experiments/look`: `python3 -B cheapest.py 6 300 2`, `7 60 3`|as printed (log text is of an older print line)|
|B afterwards|`results/LOOK/cheapest_more.txt`, `power2.txt`|`cheapest_more.py 6 300 2`, `7 60 3`; `power2.py`|as printed|
|C|`results/HOLE1/finder_far.txt`, `far.json`, `far_orders.json`|`experiments/hole/finder.py` (see its head)|.61, .26|

**Not proved, taken over:** the notes were written from the rules by a model; stories chosen by us; one local model; step 29, centring and scaling fixed in SHELF1; HOLE1's outcomes as reviewed.

## Where I would look for a hole
1. A1: does centring the 12 stories on their own mean make "own ahead of other kinds" partly automatic? Try other centrings (leave one story out, the mean of other stories never used here, a permutation of stories against kinds). Is the t-range with 12 kinds fair, given two to four notes a kind?
2. A5: the estimate of what further askings would do rests on chances per rule from few tries. Is any sentence in correction 3 stronger than that allows? Is the price (a fifth for reading) consistent with HOLE1?
3. A4: how likely are such places by chance if the three stories, not the eight passages, are the units?
4. B: are the forecasts honest out of sample (same rules, other networks)? Does *build of the case* or *number of settings* win only by the number of groups? Is the registered label sound?
5. B2, B3: check both proofs line by line, and by your own program on sets that do not come from networks (all subsets for n = 3 or 4).
6. Is any of B2, B3 plainly known? Say so if you know it; do not search the web with anything from this project.
7. C: right note, right count, right chance level? What range does .61 against .26 have with rules or kinds as units?
8. Anything in the two result texts that says more than was shown.
